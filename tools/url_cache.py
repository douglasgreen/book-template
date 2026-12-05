#!/usr/bin/env python3
"""
Local URL -> Markdown/Text cache for repositories.

The cache lives in <repo>/var/cache/urls/ (or URL_CACHE_DIR) and is indexed by
an atomically updated manifest.json. Direct downloads are converted with
pandoc, pdftotext, antiword/catdoc, or LibreOffice when needed. If direct HTTP
or conversion fails and TINYFISH_API_KEY is set, the TinyFish Fetch API is used
as a fallback.

Commands:
    get URL       look up a cached URL only
    fetch URL     return a cached URL or download, convert, cache, and return it
    put URL       save Markdown/text from stdin or --file as the cache entry
    list          list cached URLs
    rm URL        remove a URL from the cache
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, ClassVar, TextIO

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
TINYFISH_ENDPOINT = "https://api.fetch.tinyfish.ai"
MAX_DOWNLOAD_BYTES = 50 * 1024 * 1024
MANIFEST_VERSION = 1


class DirectFetchError(RuntimeError):
    """A direct HTTP failure with an optional status code."""

    def __init__(self, message: str, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status


def find_repo_root() -> Path:
    """Return the repository root, or the current directory outside Git."""
    env_dir = os.environ.get("URL_CACHE_DIR")
    if env_dir:
        return Path(env_dir).expanduser().resolve()
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        if out:
            return Path(out)
    except (OSError, subprocess.SubprocessError):
        pass
    return Path.cwd()


def get_cache_paths() -> tuple[Path, Path, Path, Path]:
    """Return (base, pages_dir, manifest_path, lock_path), creating them."""
    env_dir = os.environ.get("URL_CACHE_DIR")
    if env_dir:
        base = Path(env_dir).expanduser().resolve()
    else:
        base = find_repo_root() / "var" / "cache" / "urls"
    pages_dir = base / "pages"
    manifest_path = base / "manifest.json"
    lock_path = base / ".manifest.lock"
    try:
        base.mkdir(parents=True, exist_ok=True)
        pages_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise RuntimeError(f"Cannot create URL cache at {base}: {exc}") from exc
    return base, pages_dir, manifest_path, lock_path


def normalize_url(url: str) -> str:
    """Normalize a URL so fragments share one cache entry."""
    raw = url.strip()
    if not raw:
        raise ValueError("URL is empty")
    if "://" not in raw:
        raw = "https://" + raw

    parts = urllib.parse.urlsplit(raw)
    scheme = (parts.scheme or "").lower()
    if scheme not in {"http", "https"}:
        raise ValueError(
            f"Unsupported URL scheme {scheme or '(none)'!r}; use http or https"
        )
    netloc = parts.netloc.lower()
    if not netloc or any(char.isspace() for char in netloc):
        raise ValueError(f"URL has no valid host: {url!r}")
    path = parts.path or "/"
    # A fragment identifies a location within the same fetched document.
    return urllib.parse.urlunsplit((scheme, netloc, path, parts.query, ""))


def url_to_filename(norm_url: str, ext: str = ".md") -> str:
    """Build a stable, readable file name from a normalized URL."""
    digest = hashlib.sha256(norm_url.encode("utf-8")).hexdigest()[:12]
    parts = urllib.parse.urlsplit(norm_url)
    raw_slug = f"{parts.netloc}{parts.path}".strip("/")
    slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", raw_slug).strip("-._")[:64]
    if not slug:
        slug = "page"
    return f"{digest}-{slug}{ext}"


def open_lock_file(lock_path: Path) -> TextIO:
    """Open the manifest lock file, translating open errors."""
    try:
        return open(lock_path, "a", encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(f"Cannot open URL cache lock: {exc}") from exc


@contextmanager
def manifest_lock(lock_path: Path) -> Iterator[None]:
    """Hold an exclusive advisory lock for one manifest update."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with open_lock_file(lock_path) as lock_file:
        try:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        except OSError as exc:
            raise RuntimeError(f"Cannot lock URL cache manifest: {exc}") from exc
        try:
            yield
        finally:
            try:
                fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
            except OSError:
                pass


def load_manifest(manifest_path: Path) -> dict[str, Any]:
    if not manifest_path.exists():
        return {"version": MANIFEST_VERSION, "entries": {}}
    try:
        with open(manifest_path, "r", encoding="utf-8") as manifest_file:
            manifest = json.load(manifest_file)
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Cannot read URL cache manifest: {exc}") from exc
    if not isinstance(manifest, dict):
        raise TypeError("URL cache manifest is not a JSON object")
    entries = manifest.setdefault("entries", {})
    if not isinstance(entries, dict):
        raise TypeError("URL cache manifest entries are not a JSON object")
    manifest.setdefault("version", MANIFEST_VERSION)
    return manifest


def atomic_write_text(path: Path, text: str) -> None:
    """Write text through a temporary file and os.replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".tmp-", suffix=path.suffix)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp_file:
            tmp_file.write(text)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def save_manifest(manifest_path: Path, data: dict[str, Any]) -> None:
    atomic_write_text(
        manifest_path,
        json.dumps(data, indent=2, sort_keys=True) + "\n",
    )


class HTMLCleaner(HTMLParser):
    """Strip scripts, styles, navigation, and similar boilerplate."""

    SKIP_TAGS: ClassVar[set[str]] = {
        "script",
        "style",
        "noscript",
        "svg",
        "template",
        "nav",
        "footer",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.chunks: list[str] = []
        self.skip_depth = 0
        self.in_title = False
        self.title_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        lowered = tag.lower()
        if lowered == "title":
            self.in_title = True
        if lowered in self.SKIP_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth == 0:
            attr_str = "".join(
                f' {key}="{value}"' if value is not None else f" {key}"
                for key, value in attrs
            )
            self.chunks.append(f"<{tag}{attr_str}>")

    def handle_endtag(self, tag: str) -> None:
        lowered = tag.lower()
        if lowered == "title":
            self.in_title = False
        if lowered in self.SKIP_TAGS:
            if self.skip_depth > 0:
                self.skip_depth -= 1
            return
        if self.skip_depth == 0:
            self.chunks.append(f"</{tag}>")

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.skip_depth == 0:
            self.chunks.append(data)

    def handle_entityref(self, name: str) -> None:
        text = f"&{name};"
        if self.in_title:
            self.title_parts.append(text)
        if self.skip_depth == 0:
            self.chunks.append(text)

    def handle_charref(self, name: str) -> None:
        text = f"&#{name};"
        if self.in_title:
            self.title_parts.append(text)
        if self.skip_depth == 0:
            self.chunks.append(text)

    @property
    def cleaned_html(self) -> str:
        return "".join(self.chunks)

    @property
    def title(self) -> str:
        return " ".join("".join(self.title_parts).split())


def run_cmd(cmd: Sequence[str], input_bytes: bytes | None = None) -> str:
    """Run a converter and return UTF-8 stdout or a clean error."""
    try:
        proc = subprocess.run(
            list(cmd),
            input=input_bytes,
            capture_output=True,
            check=True,
        )
    except FileNotFoundError as exc:
        raise RuntimeError(f"Required converter not found: {cmd[0]}") from exc
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace").strip()
        if detail:
            detail = detail.splitlines()[-1][:300]
        else:
            detail = f"exit status {exc.returncode}"
        raise RuntimeError(f"{cmd[0]} failed: {detail}") from exc
    return proc.stdout.decode("utf-8", errors="replace")


def decode_text(data: bytes, charset: str) -> str:
    try:
        return data.decode(charset or "utf-8", errors="replace")
    except LookupError:
        return data.decode("utf-8", errors="replace")


def detect_kind(url: str, content_type: str, data: bytes) -> str:
    """Classify content by magic bytes, Content-Type, and URL extension."""
    content_type = content_type.split(";")[0].strip().lower()
    extension = Path(urllib.parse.urlsplit(url).path).suffix.lower()

    if content_type == "application/pdf" or data.startswith(b"%PDF"):
        return "pdf"
    if (
        content_type
        == "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        or extension == ".docx"
    ):
        return "docx"
    if (
        content_type == "application/msword"
        or extension == ".doc"
        or data.startswith(b"\xd0\xcf\x11\xe0")
    ):
        return "doc"
    if content_type == "application/vnd.oasis.opendocument.text" or extension == ".odt":
        return "odt"
    if content_type in {"application/rtf", "text/rtf"} or extension == ".rtf":
        return "rtf"
    if content_type == "application/epub+zip" or extension == ".epub":
        return "epub"
    if content_type in {"text/markdown", "text/x-markdown"} or extension in {
        ".md",
        ".markdown",
    }:
        return "markdown"
    if content_type in {
        "text/plain",
        "application/json",
        "text/csv",
        "application/xml",
        "text/xml",
    } or extension in {".txt", ".json", ".csv", ".xml"}:
        return "text"
    return "html"


def convert_to_markdown(
    url: str,
    data: bytes,
    content_type: str,
    charset: str = "utf-8",
) -> tuple[str, str, str]:
    """Return (markdown_text, title, converter_used)."""
    kind = detect_kind(url, content_type, data)

    if kind == "markdown":
        return decode_text(data, charset), "", "raw-markdown"

    if kind == "text":
        return decode_text(data, charset), "", "raw-text"

    if kind == "html":
        cleaner = HTMLCleaner()
        cleaner.feed(decode_text(data, charset))
        cleaner.close()
        if not shutil.which("pandoc"):
            raise RuntimeError(
                "pandoc is required for HTML conversion: sudo apt install pandoc"
            )
        if not cleaner.cleaned_html.strip():
            raise RuntimeError("HTML conversion produced no content")
        markdown = run_cmd(
            ["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none"],
            input_bytes=cleaner.cleaned_html.encode("utf-8"),
        )
        return markdown, cleaner.title, "pandoc-html"

    # Binary document formats: write to a temporary file for CLI tools.
    with tempfile.NamedTemporaryFile(suffix=f".{kind}", delete=True) as tmp_file:
        tmp_file.write(data)
        tmp_file.flush()

        if kind == "pdf":
            if not shutil.which("pdftotext"):
                raise RuntimeError(
                    "pdftotext is required: sudo apt install poppler-utils"
                )
            text = run_cmd(["pdftotext", "-enc", "UTF-8", tmp_file.name, "-"])
            return text, "", "pdftotext"

        if kind in {"docx", "odt", "rtf", "epub"}:
            if not shutil.which("pandoc"):
                raise RuntimeError(
                    "pandoc is required for document conversion: sudo apt install pandoc"
                )
            markdown = run_cmd(
                [
                    "pandoc",
                    "-f",
                    kind,
                    "-t",
                    "gfm-raw_html",
                    "--wrap=none",
                    tmp_file.name,
                ]
            )
            return markdown, "", f"pandoc-{kind}"

        if kind == "doc":
            errors: list[str] = []
            if shutil.which("antiword"):
                try:
                    return run_cmd(["antiword", tmp_file.name]), "", "antiword"
                except RuntimeError as exc:
                    errors.append(str(exc))
            if shutil.which("catdoc"):
                try:
                    return run_cmd(["catdoc", tmp_file.name]), "", "catdoc"
                except RuntimeError as exc:
                    errors.append(str(exc))
            office = shutil.which("soffice") or shutil.which("libreoffice")
            if office:
                try:
                    with tempfile.TemporaryDirectory() as outdir:
                        subprocess.run(
                            [
                                office,
                                "--headless",
                                "--convert-to",
                                "txt:Text",
                                "--outdir",
                                outdir,
                                tmp_file.name,
                            ],
                            check=True,
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.PIPE,
                            timeout=120,
                        )
                        txt_files = sorted(Path(outdir).glob("*.txt"))
                        if txt_files:
                            return (
                                txt_files[0].read_text(
                                    encoding="utf-8", errors="replace"
                                ),
                                "",
                                "libreoffice",
                            )
                except (OSError, subprocess.SubprocessError) as exc:
                    errors.append(f"{Path(office).name} failed: {exc}")
            detail = "; ".join(errors) if errors else "no converter installed"
            raise RuntimeError(
                "No .doc converter succeeded. Install one: "
                f"sudo apt install antiword ({detail})"
            )

    raise RuntimeError(f"Unsupported format: {kind}")


def fetch_direct(url: str, timeout: int = 30) -> tuple[bytes, str, str]:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/pdf,*/*;q=0.8",
            "Accept-Language": "en;q=0.9,*;q=0.5",
            "Accept-Encoding": "identity",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            data = response.read(MAX_DOWNLOAD_BYTES + 1)
            if len(data) > MAX_DOWNLOAD_BYTES:
                raise RuntimeError(
                    f"Download exceeds {MAX_DOWNLOAD_BYTES // (1024 * 1024)} MiB"
                )
            content_type = response.headers.get(
                "Content-Type", "application/octet-stream"
            )
            charset = response.headers.get_content_charset() or "utf-8"
            return data, content_type, charset
    except urllib.error.HTTPError as exc:
        raise DirectFetchError(
            f"HTTP {exc.code} {exc.reason} for {url}",
            status=exc.code,
        ) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error for {url}: {exc.reason}") from exc
    except TimeoutError as exc:
        raise RuntimeError(f"Timed out fetching {url}") from exc


def fetch_via_tinyfish(url: str, timeout: int = 120) -> tuple[str, str]:
    api_key = os.environ.get("TINYFISH_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("TINYFISH_API_KEY is not set")

    payload = json.dumps({"urls": [url], "format": "markdown"}).encode("utf-8")
    request = urllib.request.Request(
        TINYFISH_ENDPOINT,
        data=payload,
        headers={
            "X-API-Key": api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace").strip()[:500]
        raise RuntimeError(
            f"TinyFish Fetch HTTP {exc.code}: {detail or exc.reason}"
        ) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"TinyFish Fetch network error: {exc.reason}") from exc
    except TimeoutError as exc:
        raise RuntimeError("TinyFish Fetch timed out") from exc

    try:
        body = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("TinyFish Fetch returned invalid JSON") from exc
    if not isinstance(body, dict):
        raise TypeError("TinyFish Fetch returned an unexpected response")

    results = body.get("results")
    errors = body.get("errors") or []
    if not isinstance(results, list) or not results:
        if errors:
            raise RuntimeError(f"TinyFish Fetch returned no results: {errors}")
        raise RuntimeError(f"TinyFish Fetch returned no results for {url}")

    first = results[0]
    if not isinstance(first, dict):
        raise TypeError("TinyFish Fetch returned an unexpected result")
    text = first.get("text") or first.get("markdown") or first.get("raw_content") or ""
    title = first.get("title") or ""
    if not isinstance(text, str) or not text.strip():
        raise RuntimeError(f"TinyFish Fetch returned empty content for {url}")
    return text, str(title)


def format_cached_document(
    url: str,
    title: str,
    fetched_at: str,
    source: str,
    body: str,
) -> str:
    lines = [
        f"<!-- cached-url: {url} -->",
        f"<!-- fetched-at: {fetched_at} -->",
        f"<!-- source: {source} -->",
        "",
    ]
    cleaned_title = " ".join(title.split())
    clean_body = body.lstrip()
    if cleaned_title and not clean_body.startswith(f"# {cleaned_title}"):
        lines.extend([f"# {cleaned_title}", ""])
    lines.append(clean_body)
    return "\n".join(lines).rstrip() + "\n"


def store_entry(
    norm_url: str,
    body: str,
    content_type: str,
    title: str,
    source: str,
) -> dict[str, Any]:
    base, _, manifest_path, lock_path = get_cache_paths()
    fetched_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    relative_file = f"pages/{url_to_filename(norm_url, '.md')}"
    full_file = base / relative_file

    document = format_cached_document(norm_url, title, fetched_at, source, body)
    atomic_write_text(full_file, document)
    sha256 = hashlib.sha256(document.encode("utf-8")).hexdigest()

    entry = {
        "url": norm_url,
        "file": relative_file,
        "abs_path": str(full_file),
        "content_type": content_type,
        "title": " ".join(title.split()),
        "fetched_at": fetched_at,
        "source": source,
        "sha256": sha256,
    }

    with manifest_lock(lock_path):
        manifest = load_manifest(manifest_path)
        manifest["entries"][norm_url] = entry
        save_manifest(manifest_path, manifest)

    return entry


def safe_entry_path(base: Path, entry: dict[str, Any]) -> Path | None:
    """Resolve a manifest entry without allowing it to escape the cache."""
    relative = entry.get("file")
    if not isinstance(relative, str) or not relative:
        return None
    relative_path = Path(relative)
    if relative_path.is_absolute() or ".." in relative_path.parts:
        return None
    return base / relative_path


def lookup_entry(
    norm_url: str,
    max_age_hours: float | None = None,
) -> dict[str, Any] | None:
    base, _, manifest_path, lock_path = get_cache_paths()
    with manifest_lock(lock_path):
        manifest = load_manifest(manifest_path)
        entry = manifest["entries"].get(norm_url)
    if not isinstance(entry, dict):
        return None

    full_file = safe_entry_path(base, entry)
    if full_file is None or not full_file.exists():
        return None

    if max_age_hours is not None:
        try:
            fetched = datetime.strptime(
                str(entry["fetched_at"]), "%Y-%m-%dT%H:%M:%SZ"
            ).replace(tzinfo=timezone.utc)
        except (KeyError, ValueError):
            return None
        age_hours = (datetime.now(timezone.utc) - fetched).total_seconds() / 3600.0
        if age_hours > max_age_hours:
            return None

    result = dict(entry)
    result["abs_path"] = str(full_file)
    return result


def emit_entry(
    entry: dict[str, Any],
    cache_state: str,
    as_json: bool,
    content: bool,
) -> int:
    if as_json:
        output = dict(entry)
        output["cache"] = cache_state
        print(json.dumps(output, indent=2, sort_keys=True))
    elif content:
        print(Path(entry["abs_path"]).read_text(encoding="utf-8"))
    else:
        print(entry["abs_path"])
    return 0


def cmd_get(args: argparse.Namespace) -> int:
    norm_url = normalize_url(args.url)
    entry = lookup_entry(norm_url, max_age_hours=args.max_age)
    if not entry:
        print(f"MISS: {norm_url}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(entry, indent=2, sort_keys=True))
        return 0
    return emit_entry(entry, "hit", False, args.content)


def cmd_fetch(args: argparse.Namespace) -> int:
    norm_url = normalize_url(args.url)
    if not args.refresh:
        entry = lookup_entry(norm_url, max_age_hours=args.max_age)
        if entry:
            return emit_entry(entry, "hit", args.json, args.content)

    if args.tinyfish:
        try:
            text, title = fetch_via_tinyfish(norm_url)
        except (RuntimeError, TypeError, OSError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
        entry = store_entry(norm_url, text, "text/markdown", title, "tinyfish-fetch")
        return emit_entry(entry, "miss", args.json, args.content)

    try:
        data, content_type, charset = fetch_direct(norm_url)
        text, title, converter = convert_to_markdown(
            norm_url, data, content_type, charset
        )
        if not text.strip():
            raise RuntimeError("conversion produced empty content")
    except Exception as direct_error:  # noqa: BLE001 - fallback boundary
        if isinstance(direct_error, DirectFetchError):
            status = direct_error.status
            if (
                status is not None
                and 400 <= status < 500
                and status not in {401, 403, 408, 429}
            ):
                # A missing or invalid page is not a rendering or anti-bot block.
                print(f"ERROR: {direct_error}", file=sys.stderr)
                return 2
        if not os.environ.get("TINYFISH_API_KEY", "").strip():
            print(f"ERROR: {direct_error}", file=sys.stderr)
            return 2
        print(
            f"Direct fetch failed ({direct_error}); falling back to TinyFish Fetch...",
            file=sys.stderr,
        )
        try:
            text, title = fetch_via_tinyfish(norm_url)
        except (RuntimeError, TypeError, OSError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
        converter = "tinyfish-fetch-fallback"
        content_type = "text/markdown"

    entry = store_entry(
        norm_url,
        text,
        content_type.split(";")[0].strip(),
        title,
        converter,
    )
    return emit_entry(entry, "miss", args.json, args.content)


def cmd_put(args: argparse.Namespace) -> int:
    norm_url = normalize_url(args.url)
    if args.file and args.file != "-":
        try:
            text = Path(args.file).read_text(encoding="utf-8")
        except OSError as exc:
            print(f"ERROR: cannot read {args.file}: {exc}", file=sys.stderr)
            return 1
    else:
        text = sys.stdin.read()
    if not text.strip():
        print("ERROR: empty content provided to put", file=sys.stderr)
        return 1
    entry = store_entry(
        norm_url,
        text,
        "text/markdown",
        args.title or "",
        args.source,
    )
    if args.json:
        print(json.dumps(entry, indent=2, sort_keys=True))
    else:
        print(entry["abs_path"])
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    base, _, manifest_path, lock_path = get_cache_paths()
    with manifest_lock(lock_path):
        manifest = load_manifest(manifest_path)
    if args.json:
        print(json.dumps(manifest, indent=2, sort_keys=True))
        return 0
    for url, entry in sorted(manifest["entries"].items()):
        if not isinstance(entry, dict):
            continue
        full_file = safe_entry_path(base, entry) or base
        fetched_at = entry.get("fetched_at", "?")
        source = str(entry.get("source", "?"))
        print(f"{fetched_at}  {source:<16}  {url} -> {full_file}")
    return 0


def cmd_rm(args: argparse.Namespace) -> int:
    norm_url = normalize_url(args.url)
    base, _, manifest_path, lock_path = get_cache_paths()
    with manifest_lock(lock_path):
        manifest = load_manifest(manifest_path)
        entry = manifest["entries"].pop(norm_url, None)
        if not isinstance(entry, dict):
            print(f"Not cached: {norm_url}", file=sys.stderr)
            return 1
        save_manifest(manifest_path, manifest)
    full_file = safe_entry_path(base, entry)
    if full_file is not None:
        try:
            full_file.unlink()
        except FileNotFoundError:
            pass
        except OSError as exc:
            print(
                f"WARNING: manifest entry removed but file was not: {exc}",
                file=sys.stderr,
            )
    print(f"Removed: {norm_url}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Local URL-to-Markdown cache")
    subparsers = parser.add_subparsers(dest="cmd", required=True)

    get_parser = subparsers.add_parser("get", help="look up a URL in the cache only")
    get_parser.add_argument("url")
    get_parser.add_argument(
        "--max-age", type=float, default=None, help="max age in hours"
    )
    get_parser.add_argument("--content", action="store_true", help="print file content")
    get_parser.add_argument("--json", action="store_true", help="print manifest entry")
    get_parser.set_defaults(func=cmd_get)

    fetch_parser = subparsers.add_parser(
        "fetch", help="return a cached file or fetch, convert, and cache"
    )
    fetch_parser.add_argument("url")
    fetch_parser.add_argument(
        "--refresh", action="store_true", help="ignore cache and re-fetch"
    )
    fetch_parser.add_argument(
        "--tinyfish", action="store_true", help="use the TinyFish Fetch API"
    )
    fetch_parser.add_argument(
        "--max-age", type=float, default=None, help="max age in hours"
    )
    fetch_parser.add_argument(
        "--content", action="store_true", help="print file content"
    )
    fetch_parser.add_argument(
        "--json", action="store_true", help="print manifest entry"
    )
    fetch_parser.set_defaults(func=cmd_fetch)

    put_parser = subparsers.add_parser(
        "put", help="save content from stdin or --file into the cache"
    )
    put_parser.add_argument("url")
    put_parser.add_argument("--file", help="read content from a file instead of stdin")
    put_parser.add_argument("--title", default="")
    put_parser.add_argument("--source", default="tinyfish-mcp")
    put_parser.add_argument("--json", action="store_true")
    put_parser.set_defaults(func=cmd_put)

    list_parser = subparsers.add_parser("list", help="list cached URLs")
    list_parser.add_argument("--json", action="store_true")
    list_parser.set_defaults(func=cmd_list)

    rm_parser = subparsers.add_parser("rm", help="remove a URL from the cache")
    rm_parser.add_argument("url")
    rm_parser.set_defaults(func=cmd_rm)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except BrokenPipeError:
        return 1
    except KeyboardInterrupt:
        return 130
    except (RuntimeError, TypeError, ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
