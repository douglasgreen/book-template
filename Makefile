# Non-fiction book template — Pandoc and WeasyPrint build entry points.
#
# The Markdown manuscript is the source of truth. Outputs go to build/ and
# are not committed.
#
#   make check              structural checker (strict)
#   make check-data         data-record and manuscript-table parity check
#   make budget             body words vs. the outline budget (report)
#   make budget-check       the same comparison, warnings fail
#   make sizing             calibrated chapter, Introduction, and appendix estimate
#   make test               tool unit tests
#   make epub               reflowable EPUB 3 for KDP, without a cover
#   make epub-with-cover    reflowable EPUB 3 with a cover for wide distribution
#   make epubcheck          EPUBCheck validation of the KDP EPUB
#   make epubcheck-with-cover  EPUBCheck validation of the wide-distribution EPUB
#   make ace                accessibility check of the KDP EPUB with ACE
#   make linkcheck          external-link check of the manuscript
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
# images/ for the KDP marketing upload; the build derivative is recompressed
# to COVER_QUALITY for local proofs, the with-cover edition, and a strict 5 MB
# fallback.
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
# make sizing SIZING_ARGS="--chapters 30 --appendices documents,chronology,guide"
SIZING_ARGS ?=

# Output slug: the repository directory name, lowercased and hyphenated.
# Override with: make BOOK=my-book epub
BOOK ?= $(shell basename "$(CURDIR)" | tr '[:upper:] ' '[:lower:]-' | tr -cd 'a-z0-9._-')
BUILD := build

PREFACE := $(wildcard chapters/00-preface.md)
INTRO := chapters/00-introduction.md
# Sort chapters by the numeric prefix, not lexically, so chapter 100 follows
# chapter 99. The checker uses the same numeric order. The grep keeps the
# build to the exact NN-chapter-N.md shape the checker accepts.
CHAPTER_FILES := $(wildcard chapters/[0-9]*-chapter-*.md)
CHAPTERS := $(shell printf '%s\n' $(CHAPTER_FILES) | grep -E '/[0-9]+-chapter-[0-9]+\.md$$' | sort -t/ -k2,2n | sed '/^$$/d')
APPENDICES := $(sort $(wildcard chapters/appendix-*.md))
SOURCES := $(PREFACE) $(INTRO) $(CHAPTERS) $(APPENDICES)

METADATA := metadata.yaml
COVER := images/cover.jpg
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

.PHONY: all check check-data budget budget-check sizing test epub epub-with-cover epubcheck epubcheck-with-cover ace linkcheck imagecheck cover pdf html clean

# `all` includes the optional EPUBCheck step. If EPUBCheck is not installed,
# run `make epub pdf html` instead.
all: epub epubcheck pdf html

check:
	$(PYTHON) tools/check_book.py --strict

check-data:
	$(PYTHON) tools/check_data.py --strict

budget:
	$(PYTHON) tools/check_budget.py

budget-check:
	$(PYTHON) tools/check_budget.py --strict

sizing:
	$(PYTHON) tools/estimate_book.py $(SIZING_ARGS)

test:
	$(PYTHON) -m unittest discover -s tools -p 'test_*.py'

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
		--css=../$(HTML_CSS) \
		$(PROOF_INCLUDE) \
		--output=$@

$(BUILD)/$(BOOK)-print.html: $(SOURCES) $(METADATA) $(PDF_CSS) $(PROOF_DEPS) tools/epub-links.lua tools/table-accessibility.lua tools/dedupe-notes.lua | $(BUILD)
	$(PANDOC) $(PANDOC_FLAGS) $(SOURCES) \
		--standalone \
		$(LUA_FILTERS) \
		--css=../$(PDF_CSS) \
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

epubcheck: $(BUILD)/$(BOOK).epub
	$(EPUBCHECK) $<

epubcheck-with-cover: $(BUILD)/$(BOOK)-with-cover.epub
	$(EPUBCHECK) $<

ace: $(BUILD)/$(BOOK).epub
	@mkdir -p $(BUILD)/ace
	$(ACE) -f -o $(BUILD)/ace $<

linkcheck:
	$(LINKCHECK) --no-progress chapters/

imagecheck:
	@set -e; found=0; \
	for f in \
		images/maps/*.png images/maps/*.jpg images/maps/*.jpeg \
		images/figures/*.png images/figures/*.jpg images/figures/*.jpeg \
		images/photos/*.png images/photos/*.jpg images/photos/*.jpeg; do \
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

clean:
	rm -rf $(BUILD)
