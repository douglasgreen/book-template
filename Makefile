# Multi-book series template — Pandoc and WeasyPrint build entry points.
#
# Each book lives in its own two-digit directory: book01/, book02/, and so on.
# A book directory contains every book-specific file:
#
#   bookNN/README.md         book overview
#   bookNN/metadata.yaml     title, author, rights, language, genre
#   bookNN/outline.md        book plan and budget
#   bookNN/status.md         current state and blockers
#   bookNN/visuals.md        visual register
#   bookNN/front/            Preface and Introduction
#   bookNN/body/             part directories and chapters
#   bookNN/back/             appendices and named back matter
#   bookNN/data/             data records behind the tables
#   bookNN/images/           cover and publication visual assets
#
# The invariant system stays at the repository root: docs/, styles/, tools/,
# this Makefile, and AGENTS.md. The Markdown manuscript is the source of truth.
# Outputs go to build/<book>/ and are not committed.
#
# Commands operate on one book (BOOK=bookNN, default: the first book directory)
# or on every book, depending on the target. See AGENTS.md for the full
# reference.
#
#   make check              structural checker (strict); all books
#   make check-data         data-record and manuscript-table parity; all books
#   make budget             body words vs. the outline budget; all books
#   make budget-check       the same comparison, warnings fail; all books
#   make sizing             calibrated chapter, Introduction, and appendix estimate
#   make test               tool unit tests
#   make new-book           scaffold a new book directory
#   make epub               reflowable EPUB 3 for KDP, without a cover
#   make epub-with-cover    reflowable EPUB 3 with a cover for wide distribution
#   make epubcheck          EPUBCheck validation of the KDP EPUB
#   make epubcheck-with-cover  EPUBCheck validation of the wide-distribution EPUB
#   make ace                accessibility check of the KDP EPUB with ACE
#   make linkcheck          external-link check of the selected book
#   make imagecheck         probe publication image assets
#   make cover              80% JPEG cover derivative for proofs and wide distribution
#   make pdf                US Letter proof PDF with the cover when present
#   make html               standalone browser proof with the cover when present
#   make clean              remove build/
#
# Requirements: pandoc, python3, make. Optional: magick (ImageMagick 7) for
# the cover, weasyprint for the PDF, epubcheck for package validation, ace
# for accessibility checking, lychee for external-link checking, and
# pngcheck for image probing.
#
# The KDP EPUB deliberately omits the cover: KDP adds the marketing cover
# uploaded during title setup. The cover master stays at 100% quality in
# BOOK/images/ for the KDP marketing upload; the build derivative is
# recompressed to COVER_QUALITY for local proofs, the with-cover edition, and
# a strict 5 MB fallback.
#
# Repeated notes are not deduplicated by default. Pandoc prints one note per
# reference, which preserves a one-to-one return link. Set DEDUPE_NOTES=1 to
# opt into tools/dedupe-notes.lua after testing repeated notes in Previewer.

PANDOC ?= pandoc
MAGICK ?= magick
WEASYPRINT ?= weasyprint
PYTHON ?= python3
EPUBCHECK ?= epubcheck
ACE ?= ace
LINKCHECK ?= lychee
DEDUPE_NOTES ?= 0
EPUB_METADATA ?= tools/epub-metadata.xml
# Options for `make sizing`, for example:
# make sizing SIZING_ARGS="--chapters 30 --parts 6 --appendices documents,chronology,guide"
SIZING_ARGS ?=
# Options for `make new-book`, for example:
# make new-book BOOK=book02 TITLE="The Second Book" AUTHOR="Author Name"
TITLE ?=
AUTHOR ?=
GENRE ?=
LANGUAGE ?=
NEW_BOOK_ARGS := $(if $(TITLE),--title "$(TITLE)") $(if $(AUTHOR),--author "$(AUTHOR)") $(if $(GENRE),--genre "$(GENRE)") $(if $(LANGUAGE),--language "$(LANGUAGE)")

# Every two-digit book directory, in reading order. Override BOOK to work on a
# single book. If BOOK is set on the command line or in the environment, the
# checking and budget targets operate on that book only; otherwise they operate
# on every book.
BOOKS := $(sort $(notdir $(wildcard book[0-9][0-9])))
BOOK ?= $(firstword $(BOOKS))
ifeq ($(strip $(BOOK)),)
$(error no book directories found; create book01/ or pass BOOK=bookNN)
endif
SELECTED_BOOKS := $(if $(filter command line environment,$(origin BOOK)),$(BOOK),$(BOOKS))

BOOK_DIR := $(BOOK)
BUILD_ROOT := build
BUILD := $(BUILD_ROOT)/$(BOOK)

# The manuscript is split into front matter, body parts, and back matter inside
# the book directory. Two-digit prefixes make a lexical sort the reading order
# inside each directory; part directories are sorted by their two-digit part
# number.
FRONT := $(sort $(wildcard $(BOOK_DIR)/front/[0-9][0-9]-preface.md) $(wildcard $(BOOK_DIR)/front/[0-9][0-9]-introduction.md))
PART_DIRS := $(sort $(wildcard $(BOOK_DIR)/body/[0-9][0-9]-part))
BODY := $(foreach dir,$(PART_DIRS),$(sort $(wildcard $(dir)/[0-9][0-9]-*.md)))
BACK := $(sort $(wildcard $(BOOK_DIR)/back/[0-9][0-9]-*.md))
SOURCES := $(FRONT) $(BODY) $(BACK)

METADATA := $(BOOK_DIR)/metadata.yaml
COVER := $(BOOK_DIR)/images/cover.jpg
COVER_QUALITY ?= 80
EPUB_CSS := styles/epub.css
HTML_CSS := styles/html.css
PDF_CSS := styles/pdf.css

PANDOC_FLAGS := --metadata-file=$(METADATA) --toc --toc-depth=1
NOTE_FILTERS :=
ifeq ($(DEDUPE_NOTES),1)
NOTE_FILTERS += --lua-filter=tools/dedupe-notes.lua
endif
TABLE_FILTER := --lua-filter=tools/table-accessibility.lua
LUA_FILTERS := --lua-filter=tools/epub-links.lua $(NOTE_FILTERS) $(TABLE_FILTER)

# The proof targets include a cover page only when a cover master exists.
HAVE_COVER := $(wildcard $(COVER))
ifeq ($(HAVE_COVER),)
PROOF_DEPS :=
PROOF_INCLUDE :=
else
PROOF_DEPS := $(BUILD)/cover.html $(BUILD)/images/cover.jpg
PROOF_INCLUDE := --include-before-body=$(BUILD)/cover.html
endif

.PHONY: all all-books check check-data budget budget-check sizing test new-book books epub epub-with-cover epub-all epubcheck epubcheck-with-cover epubcheck-all ace pdf pdf-all html html-all linkcheck imagecheck cover clean

# `all` includes the optional EPUBCheck step for the selected book. If
# EPUBCheck is not installed, run `make epub pdf html`.
all: epub epubcheck pdf html

# Build the selected book for every target.
all-books:
	@set -e; for book in $(BOOKS); do $(MAKE) all BOOK=$$book; done

check:
	@status=0; for book in $(SELECTED_BOOKS); do \
		echo "== check $$book =="; \
		$(PYTHON) tools/check_book.py --root $$book --strict || status=1; \
	done; exit $$status

check-data:
	@status=0; for book in $(SELECTED_BOOKS); do \
		echo "== check-data $$book =="; \
		$(PYTHON) tools/check_data.py --root $$book --strict || status=1; \
	done; exit $$status

budget:
	@status=0; for book in $(SELECTED_BOOKS); do \
		echo "== budget $$book =="; \
		$(PYTHON) tools/check_budget.py --root $$book || status=1; \
	done; exit $$status

budget-check:
	@status=0; for book in $(SELECTED_BOOKS); do \
		echo "== budget-check $$book =="; \
		$(PYTHON) tools/check_budget.py --root $$book --strict || status=1; \
	done; exit $$status

sizing:
	$(PYTHON) tools/estimate_book.py $(SIZING_ARGS)

test:
	$(PYTHON) -m unittest discover -s tools -p 'test_*.py'

books:
	@printf '%s\n' $(BOOKS)

new-book:
	$(PYTHON) tools/new_book.py $(BOOK) $(NEW_BOOK_ARGS)

$(BUILD):
	mkdir -p $(BUILD)

$(BUILD)/cover.html: tools/cover.template $(METADATA) | $(BUILD)
	$(PANDOC) -f markdown --wrap=none \
		--metadata-file=$(METADATA) \
		--template=tools/cover.template \
		--output=$@ /dev/null

$(BUILD)/images/cover.jpg: $(COVER) | $(BUILD)
	mkdir -p $(BUILD)/images
	$(MAGICK) $(COVER) -colorspace sRGB -strip \
		-density 300 -units PixelsPerInch \
		-quality $(COVER_QUALITY) $@
	chmod 0644 $@

$(BUILD)/$(BOOK).epub: $(SOURCES) $(METADATA) $(EPUB_CSS) $(EPUB_METADATA) tools/epub-links.lua tools/table-accessibility.lua tools/dedupe-notes.lua tools/epub_metadata.py | $(BUILD)
	$(PANDOC) $(PANDOC_FLAGS) $(SOURCES) \
		--split-level=1 \
		$(LUA_FILTERS) \
		--css=$(EPUB_CSS) \
		--output=$@
	$(PYTHON) tools/epub_metadata.py $@ $(EPUB_METADATA)

$(BUILD)/$(BOOK)-with-cover.epub: $(SOURCES) $(METADATA) $(EPUB_CSS) $(EPUB_METADATA) $(BUILD)/images/cover.jpg tools/epub-links.lua tools/table-accessibility.lua tools/dedupe-notes.lua tools/epub_metadata.py | $(BUILD)
	$(PANDOC) $(PANDOC_FLAGS) $(SOURCES) \
		--split-level=1 \
		$(LUA_FILTERS) \
		--css=$(EPUB_CSS) \
		--epub-cover-image=$(BUILD)/images/cover.jpg \
		--output=$@
	$(PYTHON) tools/epub_metadata.py $@ $(EPUB_METADATA)

$(BUILD)/$(BOOK).html: $(SOURCES) $(METADATA) $(HTML_CSS) $(PROOF_DEPS) tools/table-accessibility.lua tools/dedupe-notes.lua | $(BUILD)
	$(PANDOC) $(PANDOC_FLAGS) $(SOURCES) \
		--standalone \
		$(NOTE_FILTERS) \
		$(TABLE_FILTER) \
		--css=../../$(HTML_CSS) \
		$(PROOF_INCLUDE) \
		--output=$@

$(BUILD)/$(BOOK)-print.html: $(SOURCES) $(METADATA) $(PDF_CSS) $(PROOF_DEPS) tools/epub-links.lua tools/table-accessibility.lua tools/dedupe-notes.lua | $(BUILD)
	$(PANDOC) $(PANDOC_FLAGS) $(SOURCES) \
		--standalone \
		$(LUA_FILTERS) \
		--css=../../$(PDF_CSS) \
		$(PROOF_INCLUDE) \
		--output=$@

$(BUILD)/$(BOOK).pdf: $(BUILD)/$(BOOK)-print.html $(PDF_CSS)
	$(WEASYPRINT) $(BUILD)/$(BOOK)-print.html $@

epub: $(BUILD)/$(BOOK).epub

epub-with-cover:
ifeq ($(HAVE_COVER),)
	@echo "error: no cover at $(COVER). Add one or run 'make epub'."
	@exit 1
else
	$(MAKE) $(BUILD)/$(BOOK)-with-cover.epub
endif

epub-all:
	@set -e; for book in $(BOOKS); do $(MAKE) epub BOOK=$$book; done

epubcheck: $(BUILD)/$(BOOK).epub
	$(EPUBCHECK) $<

epubcheck-with-cover: $(BUILD)/$(BOOK)-with-cover.epub
	$(EPUBCHECK) $<

epubcheck-all:
	@set -e; for book in $(BOOKS); do $(MAKE) epubcheck BOOK=$$book; done

ace: $(BUILD)/$(BOOK).epub
	@mkdir -p $(BUILD)/ace
	$(ACE) -f -o $(BUILD)/ace $<

linkcheck:
	@set -e; for book in $(SELECTED_BOOKS); do \
		echo "== linkcheck $$book =="; \
		$(LINKCHECK) --no-progress $$book/front/ $$book/body/ $$book/back/; \
	done

imagecheck:
	@set -e; found=0; \
	for book in $(SELECTED_BOOKS); do \
		for f in \
			$$book/images/maps/*.png $$book/images/maps/*.jpg $$book/images/maps/*.jpeg \
			$$book/images/figures/*.png $$book/images/figures/*.jpg $$book/images/figures/*.jpeg \
			$$book/images/photos/*.png $$book/images/photos/*.jpg $$book/images/photos/*.jpeg; do \
			[ -e "$$f" ] || continue; \
			found=1; \
			identify -format '%f %wx%h %[colorspace] %[depth] %[channels] %b\n' "$$f"; \
			w=$$(identify -format '%w' "$$f"); \
			ppi=$$(( (w * 10 + 17) / 35 )); \
			if [ "$$ppi" -lt 300 ]; then \
				echo "  note: $$f is about $$ppi PPI at 3.5 inches; below the 300 PPI target"; \
			fi; \
			case "$$f" in *.png) \
				if command -v pngcheck >/dev/null 2>&1; then pngcheck -q "$$f"; fi; \
			;; esac; \
		done; \
	done; \
	if [ $$found -eq 0 ]; then echo "no publication images"; fi

cover:
ifeq ($(HAVE_COVER),)
	@echo "error: no cover at $(COVER)."
	@exit 1
else
	$(MAKE) -B $(BUILD)/images/cover.jpg
endif

pdf: $(BUILD)/$(BOOK).pdf
html: $(BUILD)/$(BOOK).html

pdf-all:
	@set -e; for book in $(BOOKS); do $(MAKE) pdf BOOK=$$book; done

html-all:
	@set -e; for book in $(BOOKS); do $(MAKE) html BOOK=$$book; done

clean:
	rm -rf $(BUILD_ROOT)
