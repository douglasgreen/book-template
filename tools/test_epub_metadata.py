#!/usr/bin/env python3
"""Tests for tools/epub_metadata.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import epub_metadata  # noqa: E402


OPF = """<?xml version="1.0" encoding="UTF-8"?>
<package version="3.0" xmlns="http://www.idpf.org/2007/opf" prefix="ibooks: http://example.org/">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:title>Test</dc:title>
    <dc:language>en-US</dc:language>
  </metadata>
  <manifest/>
  <spine/>
</package>
"""

XHTML = """<?xml version="1.0" encoding="UTF-8"?>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops">
<body>
  <nav epub:type="toc" id="toc"><ol><li><a href="ch001.xhtml">Chapter</a></li></ol></nav>
  <p><a href="#fn1" class="footnote-ref" id="fnref1" epub:type="noteref">1</a></p>
  <aside epub:type="footnote" id="fn1"><p>Note.</p></aside>
</body>
</html>
"""

METADATA = """<?xml version="1.0" encoding="UTF-8"?>
<metadata xmlns:schema="http://schema.org/">
  <meta property="schema:accessMode">textual</meta>
  <meta property="schema:accessibilityFeature">alternativeText</meta>
</metadata>
"""


class EpubMetadataTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.epub = self.root / "book.epub"
        self.metadata = self.root / "metadata.xml"
        self.metadata.write_text(METADATA, encoding="utf-8")
        with zipfile.ZipFile(self.epub, "w") as archive:
            archive.writestr("EPUB/content.opf", OPF)
            archive.writestr("EPUB/text/ch001.xhtml", XHTML)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def opf(self) -> str:
        with zipfile.ZipFile(self.epub) as archive:
            return archive.read("EPUB/content.opf").decode("utf-8")

    def xhtml(self) -> str:
        with zipfile.ZipFile(self.epub) as archive:
            return archive.read("EPUB/text/ch001.xhtml").decode("utf-8")

    def test_injects_metadata_and_prefix(self) -> None:
        epub_metadata.rewrite_epub(self.epub, self.metadata)
        text = self.opf()
        self.assertIn("schema: http://schema.org/", text)
        self.assertIn('property="schema:accessMode"', text)
        self.assertIn('property="schema:accessibilityFeature"', text)

    def test_adds_package_language_and_aria_roles(self) -> None:
        epub_metadata.rewrite_epub(self.epub, self.metadata)
        self.assertIn('xml:lang="en-US"', self.opf())
        text = self.xhtml()
        self.assertIn('role="doc-toc"', text)
        self.assertIn('role="doc-noteref"', text)
        self.assertIn('role="doc-footnote"', text)

    def test_injection_is_idempotent(self) -> None:
        epub_metadata.rewrite_epub(self.epub, self.metadata)
        epub_metadata.rewrite_epub(self.epub, self.metadata)
        self.assertEqual(1, self.opf().count('property="schema:accessMode"'))
        self.assertEqual(1, self.xhtml().count('role="doc-toc"'))

    def test_replaces_self_closing_schema_metadata(self) -> None:
        opf = OPF.replace(
            "    <dc:language>en-US</dc:language>",
            "    <dc:language>en-US</dc:language>\n"
            '    <meta property="schema:accessMode" content="visual"/>',
        )
        with zipfile.ZipFile(self.epub, "w") as archive:
            archive.writestr("EPUB/content.opf", opf)
            archive.writestr("EPUB/text/ch001.xhtml", XHTML)
        epub_metadata.rewrite_epub(self.epub, self.metadata)
        text = self.opf()
        self.assertNotIn('content="visual"', text)
        self.assertEqual(1, text.count('property="schema:accessMode"'))
        self.assertIn('property="schema:accessMode">textual</meta>', text)

    def test_adds_aria_roles_with_single_quoted_epub_type(self) -> None:
        text = (
            "<nav epub:type='toc'><a epub:type='noteref'>1</a>"
            "<aside epub:type='footnote'>Note.</aside></nav>"
        )
        result = epub_metadata.add_aria_roles(text)
        self.assertIn('role="doc-toc"', result)
        self.assertIn('role="doc-noteref"', result)
        self.assertIn('role="doc-footnote"', result)


if __name__ == "__main__":
    unittest.main()
