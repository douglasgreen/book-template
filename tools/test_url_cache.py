#!/usr/bin/env python3
"""Tests for scripts/url_cache.py.

Run with:
    python3 -m unittest discover -s tools -p 'test_*.py'
"""

from __future__ import annotations

import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import url_cache  # noqa: E402


class NormalizeUrlTest(unittest.TestCase):
    def test_fragment_is_removed(self) -> None:
        self.assertEqual(
            "https://example.com/page",
            url_cache.normalize_url("https://example.com/page#section"),
        )

    def test_bare_host_gets_https(self) -> None:
        self.assertEqual(
            "https://example.com/docs",
            url_cache.normalize_url("example.com/docs"),
        )

    def test_empty_path_gets_slash(self) -> None:
        self.assertEqual(
            "https://example.com/",
            url_cache.normalize_url("HTTPS://Example.COM"),
        )

    def test_query_is_preserved(self) -> None:
        self.assertEqual(
            "https://example.com/search?q=one",
            url_cache.normalize_url("https://example.com/search?q=one#top"),
        )

    def test_non_http_scheme_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            url_cache.normalize_url("file:///etc/passwd")

    def test_empty_url_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            url_cache.normalize_url("   ")

    def test_host_with_spaces_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            url_cache.normalize_url("not a url with spaces")


class FilenameTest(unittest.TestCase):
    def test_same_normalized_url_gets_same_name(self) -> None:
        one = url_cache.normalize_url("https://example.com/page#a")
        two = url_cache.normalize_url("https://example.com/page#b")
        self.assertEqual(
            url_cache.url_to_filename(one),
            url_cache.url_to_filename(two),
        )

    def test_query_changes_the_name(self) -> None:
        one = url_cache.normalize_url("https://example.com/search?q=one")
        two = url_cache.normalize_url("https://example.com/search?q=two")
        self.assertNotEqual(
            url_cache.url_to_filename(one),
            url_cache.url_to_filename(two),
        )

    def test_name_has_a_readable_slug(self) -> None:
        name = url_cache.url_to_filename(
            url_cache.normalize_url("https://example.com/a/b")
        )
        self.assertTrue(name.endswith(".md"))
        self.assertIn("example.com-a-b", name)


class CleanerTest(unittest.TestCase):
    def test_boilerplate_is_removed(self) -> None:
        html = (
            "<html><head><title> Example Title </title></head><body>"
            "<nav>Menu</nav><script>bad()</script>"
            "<p>Hello &amp; goodbye.</p><footer>Footer</footer></body></html>"
        )
        cleaner = url_cache.HTMLCleaner()
        cleaner.feed(html)
        cleaner.close()
        self.assertEqual("Example Title", cleaner.title)
        self.assertIn("<p>Hello &amp; goodbye.</p>", cleaner.cleaned_html)
        self.assertNotIn("Menu", cleaner.cleaned_html)
        self.assertNotIn("bad()", cleaner.cleaned_html)
        self.assertNotIn("Footer", cleaner.cleaned_html)


class ConversionTest(unittest.TestCase):
    @unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
    def test_html_conversion(self) -> None:
        text, title, converter = url_cache.convert_to_markdown(
            "https://example.com/",
            b"<html><head><title>Sample</title></head>"
            b"<body><nav>nope</nav><h1>Heading</h1><p>Body text.</p></body></html>",
            "text/html",
        )
        self.assertEqual("Sample", title)
        self.assertEqual("pandoc-html", converter)
        self.assertIn("Heading", text)
        self.assertIn("Body text.", text)
        self.assertNotIn("nope", text)

    def test_markdown_is_passed_through(self) -> None:
        text, title, converter = url_cache.convert_to_markdown(
            "https://example.com/readme.md",
            b"# Raw\n\nBody.\n",
            "text/markdown",
        )
        self.assertEqual("# Raw\n\nBody.\n", text)
        self.assertEqual("", title)
        self.assertEqual("raw-markdown", converter)

    def test_pdf_magic_is_detected(self) -> None:
        self.assertEqual(
            "pdf",
            url_cache.detect_kind("https://example.com/download", "", b"%PDF-1.7"),
        )

    def test_doc_magic_is_detected(self) -> None:
        self.assertEqual(
            "doc",
            url_cache.detect_kind(
                "https://example.com/download", "", b"\xd0\xcf\x11\xe0rest"
            ),
        )


class CacheTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.env = patch.dict(
            os.environ,
            {"URL_CACHE_DIR": self.temp_dir.name},
            clear=False,
        )
        self.env.start()
        self.addCleanup(self.env.stop)

    def run_main(self, *args: str) -> tuple[int, str, str]:
        stdout = io.StringIO()
        stderr = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            status = url_cache.main(list(args))
        return status, stdout.getvalue(), stderr.getvalue()

    def test_put_get_list_rm(self) -> None:
        content_file = Path(self.temp_dir.name) / "input.md"
        content_file.write_text("# Saved\n\nBody.\n", encoding="utf-8")
        url = "https://example.com/page#fragment"

        status, output, _ = self.run_main(
            "put", url, "--file", str(content_file), "--title", "Saved Page"
        )
        self.assertEqual(0, status)
        path = Path(output.strip())
        self.assertTrue(path.exists())
        self.assertIn("# Saved Page", path.read_text(encoding="utf-8"))

        status, output, _ = self.run_main("get", url, "--content")
        self.assertEqual(0, status)
        self.assertIn("# Saved", output)

        status, output, _ = self.run_main("get", "https://example.com/page#other")
        self.assertEqual(0, status)
        self.assertEqual(str(path), output.strip())

        status, output, _ = self.run_main("list", "--json")
        self.assertEqual(0, status)
        manifest = json.loads(output)
        self.assertIn("https://example.com/page", manifest["entries"])

        status, _, _ = self.run_main("rm", url)
        self.assertEqual(0, status)
        self.assertFalse(path.exists())

        status, _, stderr = self.run_main("get", url)
        self.assertEqual(1, status)
        self.assertIn("MISS", stderr)

    def test_put_rejects_empty_content(self) -> None:
        empty = Path(self.temp_dir.name) / "empty.md"
        empty.write_text("", encoding="utf-8")
        status, _, stderr = self.run_main(
            "put", "https://example.com/empty", "--file", str(empty)
        )
        self.assertEqual(1, status)
        self.assertIn("empty content", stderr)

    def test_max_age_rejects_old_entry(self) -> None:
        entry = url_cache.store_entry(
            "https://example.com/old",
            "Body.\n",
            "text/markdown",
            "",
            "test",
        )
        self.assertIsNotNone(url_cache.lookup_entry(entry["url"], max_age_hours=1))
        self.assertIsNone(url_cache.lookup_entry(entry["url"], max_age_hours=-1))

    def test_fetch_uses_cache_before_network(self) -> None:
        url_cache.store_entry(
            "https://example.com/cached",
            "Cached body.\n",
            "text/markdown",
            "",
            "test",
        )
        with patch.object(
            url_cache,
            "fetch_direct",
            side_effect=AssertionError("network should not be used"),
        ):
            status, output, _ = self.run_main(
                "fetch", "https://example.com/cached#section", "--json"
            )
        self.assertEqual(0, status)
        self.assertEqual("hit", json.loads(output)["cache"])

    def test_fetch_falls_back_to_tinyfish(self) -> None:
        with (
            patch.object(
                url_cache,
                "fetch_direct",
                side_effect=url_cache.DirectFetchError(
                    "HTTP 403 Forbidden", status=403
                ),
            ),
            patch.object(
                url_cache,
                "fetch_via_tinyfish",
                return_value=("# Fallback\n\nBody.\n", "Fallback"),
            ),
            patch.dict(os.environ, {"TINYFISH_API_KEY": "test-key"}, clear=False),
        ):
            status, output, stderr = self.run_main(
                "fetch", "https://example.com/blocked", "--json"
            )
        self.assertEqual(0, status)
        entry = json.loads(output)
        self.assertEqual("tinyfish-fetch-fallback", entry["source"])
        self.assertIn("falling back", stderr)

    def test_fetch_does_not_fallback_on_404(self) -> None:
        with (
            patch.object(
                url_cache,
                "fetch_direct",
                side_effect=url_cache.DirectFetchError(
                    "HTTP 404 Not Found", status=404
                ),
            ),
            patch.object(url_cache, "fetch_via_tinyfish") as tinyfish,
            patch.dict(os.environ, {"TINYFISH_API_KEY": "test-key"}, clear=False),
        ):
            status, _, stderr = self.run_main(
                "fetch", "https://example.com/missing"
            )
        self.assertEqual(2, status)
        self.assertIn("HTTP 404", stderr)
        tinyfish.assert_not_called()

    def test_fetch_without_key_reports_direct_error(self) -> None:
        with (
            patch.object(
                url_cache,
                "fetch_direct",
                side_effect=url_cache.DirectFetchError(
                    "HTTP 403 Forbidden", status=403
                ),
            ),
            patch.dict(os.environ, {"TINYFISH_API_KEY": ""}, clear=False),
        ):
            status, _, stderr = self.run_main(
                "fetch", "https://example.com/blocked"
            )
        self.assertEqual(2, status)
        self.assertIn("HTTP 403 Forbidden", stderr)

    def test_manifest_is_valid_json(self) -> None:
        url_cache.store_entry(
            "https://example.com/one",
            "Body.\n",
            "text/markdown",
            "",
            "test",
        )
        manifest_path = Path(self.temp_dir.name) / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(1, manifest["version"])
        self.assertIn("https://example.com/one", manifest["entries"])

    def test_manifest_path_cannot_escape_cache(self) -> None:
        base = Path(self.temp_dir.name)
        self.assertIsNone(url_cache.safe_entry_path(base, {"file": "../outside.md"}))
        self.assertIsNone(url_cache.safe_entry_path(base, {"file": "/tmp/outside.md"}))
        self.assertEqual(
            base / "pages" / "ok.md",
            url_cache.safe_entry_path(base, {"file": "pages/ok.md"}),
        )


class FormatTest(unittest.TestCase):
    def test_title_heading_is_not_duplicated(self) -> None:
        document = url_cache.format_cached_document(
            "https://example.com/",
            "Title",
            "2026-01-01T00:00:00Z",
            "test",
            "# Title\n\nBody.\n",
        )
        self.assertEqual(1, document.count("# Title"))

    def test_header_and_blank_line(self) -> None:
        document = url_cache.format_cached_document(
            "https://example.com/",
            "Title",
            "2026-01-01T00:00:00Z",
            "test",
            "Body.\n",
        )
        self.assertIn("<!-- source: test -->\n\n# Title\n\nBody.", document)


if __name__ == "__main__":
    unittest.main()
