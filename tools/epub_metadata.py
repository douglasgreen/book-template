#!/usr/bin/env python3
"""Inject EPUB 3 accessibility metadata into a Pandoc-produced package.

Pandoc releases before 3.1.12 do not emit arbitrary accessibility ``meta``
elements from YAML or from ``--epub-metadata``. This script reads an XML
fragment with a ``<metadata>`` root, removes any earlier schema.org metadata,
and inserts the new elements into the package document. It also declares the
``schema`` prefix on the ``<package>`` element when needed.

Usage:
    python3 tools/epub_metadata.py build/book.epub tools/epub-metadata.xml
"""

from __future__ import annotations

import os
import re
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree

SCHEMA_PREFIX = "schema: http://schema.org/"
SCHEMA_META_RE = re.compile(
    r'\s*<meta\s+property="schema:[^"]*"[^>]*(?:/>|>.*?</meta>)',
    re.DOTALL,
)
ARIA_ROLES = {
    ("nav", "toc"): "doc-toc",
    ("a", "noteref"): "doc-noteref",
    ("aside", "footnote"): "doc-footnote",
}


def add_language(opf: str) -> str:
    """Add the package xml:lang attribute from dc:language."""
    language = re.search(
        r"<dc:language[^>]*>([^<]+)</dc:language>", opf
    )
    if not language:
        return opf
    package_match = re.search(r"<package\b[^>]*>", opf)
    if not package_match:
        return opf
    package = package_match.group(0)
    if re.search(r"\bxml:lang=", package):
        return opf
    updated = package[:-1] + f' xml:lang="{language.group(1).strip()}">'
    return opf.replace(package, updated, 1)


def add_aria_roles(text: str) -> str:
    """Add the DPUB ARIA role that matches a recognized epub:type."""

    def replace(match: re.Match[str]) -> str:
        tag = match.group(0)
        if re.search(r"\brole=", tag, re.IGNORECASE):
            return tag
        name_match = re.match(r"<([A-Za-z]+)", tag)
        type_match = re.search(
            r"""epub:type\s*=\s*(?:"([^"]+)"|'([^']+)')""", tag
        )
        if not name_match or not type_match:
            return tag
        epub_type = type_match.group(1) or type_match.group(2)
        role = ARIA_ROLES.get((name_match.group(1).lower(), epub_type))
        if role is None:
            return tag
        return tag[:-1] + f' role="{role}">'

    return re.sub(
        r"<(?:nav|a|aside)\b[^>]*>",
        replace,
        text,
        flags=re.IGNORECASE,
    )


def metadata_elements(path: Path) -> list[str]:
    root = ElementTree.parse(path).getroot()
    elements = []
    for child in root:
        child.tail = None
        rendered = ElementTree.tostring(child, encoding="unicode")
        elements.append(f"    {rendered}")
    return elements


def add_schema_prefix(opf: str) -> str:
    package_match = re.search(r"<package\b[^>]*>", opf)
    if not package_match:
        return opf
    package = package_match.group(0)
    if SCHEMA_PREFIX in package:
        return opf
    if re.search(r'\bprefix="[^"]*"', package):
        updated = re.sub(
            r'(\bprefix=")([^"]*)(")',
            lambda match: (
                match.group(1)
                + match.group(2)
                + (" " if match.group(2).strip() else "")
                + SCHEMA_PREFIX
                + match.group(3)
            ),
            package,
            count=1,
        )
    else:
        updated = package[:-1] + f' prefix="{SCHEMA_PREFIX}">'
    return opf.replace(package, updated, 1)


def inject(opf: str, elements: list[str]) -> str:
    opf = SCHEMA_META_RE.sub("", opf)
    opf = add_schema_prefix(opf)
    opf = add_language(opf)
    block = "\n".join(elements)
    if "</metadata>" not in opf:
        raise ValueError("package document has no </metadata> element")
    return re.sub(
        r"\n[ \t]*</metadata>",
        f"\n{block}\n  </metadata>",
        opf,
        count=1,
    )


def rewrite_epub(epub: Path, metadata: Path) -> None:
    elements = metadata_elements(metadata)
    with zipfile.ZipFile(epub, "r") as source:
        opf_names = [name for name in source.namelist() if name.endswith(".opf")]
        if len(opf_names) != 1:
            raise ValueError(f"expected one OPF in {epub}, found {len(opf_names)}")
        opf_name = opf_names[0]
        with tempfile.NamedTemporaryFile(
            dir=epub.parent, suffix=".epub", delete=False
        ) as handle:
            temporary = Path(handle.name)
        try:
            with zipfile.ZipFile(temporary, "w") as target:
                for item in source.infolist():
                    data = source.read(item.filename)
                    if item.filename == opf_name:
                        text = data.decode("utf-8")
                        data = inject(text, elements).encode("utf-8")
                    elif item.filename.endswith((".xhtml", ".html")):
                        text = data.decode("utf-8")
                        data = add_aria_roles(text).encode("utf-8")
                    target.writestr(item, data)
            os.replace(temporary, epub)
        finally:
            temporary.unlink(missing_ok=True)


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(
            "usage: epub_metadata.py EPUB METADATA_XML",
            file=sys.stderr,
        )
        return 2
    epub = Path(argv[1])
    metadata = Path(argv[2])
    if not epub.exists():
        print(f"error: EPUB not found: {epub}", file=sys.stderr)
        return 2
    if not metadata.exists():
        print(f"error: metadata file not found: {metadata}", file=sys.stderr)
        return 2
    try:
        rewrite_epub(epub, metadata)
    except (OSError, ValueError, zipfile.BadZipFile, ElementTree.ParseError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
