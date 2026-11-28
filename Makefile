# Non-fiction book template — Pandoc and WeasyPrint build entry points.
#
# The Markdown manuscript is the source of truth. Outputs go to build/ and
# are not committed.
#
#   make check              structural checker (strict)
#   make test               checker unit tests
#   make epub               reflowable EPUB 3 for KDP, without a cover
#   make epub-with-cover    reflowable EPUB 3 with a cover for wide distribution
#   make epubcheck          EPUBCheck validation of the KDP EPUB
#   make epubcheck-with-cover  EPUBCheck validation of the wide-distribution EPUB
#   make cover              80% JPEG cover derivative for proofs and wide distribution
#   make pdf                US Letter proof PDF with the cover when present
#   make html               standalone browser proof with the cover when present
#   make clean              remove build/
#
# Requirements: pandoc, python3, make. Optional: magick (ImageMagick 7) for
# the cover, weasyprint for the PDF, epubcheck for package validation.
#
# The KDP EPUB deliberately omits the cover: KDP adds the marketing cover
# uploaded during title setup. The cover master stays at 100% quality in
# images/ for the KDP marketing upload; the build derivative is recompressed
# to COVER_QUALITY for local proofs, the with-cover edition, and a strict 5 MB
# fallback.

PANDOC ?= pandoc
MAGICK ?= magick
WEASYPRINT ?= weasyprint
PYTHON ?= python3
EPUBCHECK ?= epubcheck

# Output slug: the repository directory name, lowercased and hyphenated.
# Override with: make BOOK=my-book epub
BOOK ?= $(shell basename "$(CURDIR)" | tr '[:upper:] ' '[:lower:]-' | tr -cd 'a-z0-9._-')
BUILD := build

INTRO := chapters/00-introduction.md
# Sort chapters by the numeric prefix, not lexically, so chapter 100 follows
# chapter 99. The checker uses the same numeric order.
CHAPTERS := $(shell printf '%s\n' $(wildcard chapters/*-chapter-*.md) | sort -t/ -k2,2n | sed '/^$$/d')
APPENDICES := $(sort $(wildcard chapters/appendix-*.md))
SOURCES := $(INTRO) $(CHAPTERS) $(APPENDICES)

METADATA := metadata.yaml
COVER := images/cover.jpg
COVER_QUALITY ?= 80
EPUB_CSS := styles/epub.css
HTML_CSS := styles/html.css
PDF_CSS := styles/pdf.css

PANDOC_FLAGS := --metadata-file=$(METADATA) --toc --toc-depth=1
LUA_FILTERS := --lua-filter=tools/epub-links.lua --lua-filter=tools/dedupe-notes.lua

# The proof targets include a cover page only when a cover master exists.
HAVE_COVER := $(wildcard $(COVER))
ifeq ($(HAVE_COVER),)
PROOF_DEPS :=
PROOF_INCLUDE :=
else
PROOF_DEPS := $(BUILD)/cover.html $(BUILD)/images/cover.jpg
PROOF_INCLUDE := --include-before-body=$(BUILD)/cover.html
endif

.PHONY: all check test epub epub-with-cover epubcheck epubcheck-with-cover cover pdf html clean

# `all` includes the optional EPUBCheck step. If EPUBCheck is not installed,
# run `make epub pdf html` instead.
all: epub epubcheck pdf html

check:
	$(PYTHON) tools/check_book.py --strict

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

$(BUILD)/$(BOOK).epub: $(SOURCES) $(METADATA) $(EPUB_CSS) tools/epub-links.lua tools/dedupe-notes.lua | $(BUILD)
	$(PANDOC) $(PANDOC_FLAGS) $(SOURCES) \
		--split-level=1 \
		$(LUA_FILTERS) \
		--css=$(EPUB_CSS) \
		--output=$@

$(BUILD)/$(BOOK)-with-cover.epub: $(SOURCES) $(METADATA) $(EPUB_CSS) $(BUILD)/images/cover.jpg tools/epub-links.lua tools/dedupe-notes.lua | $(BUILD)
	$(PANDOC) $(PANDOC_FLAGS) $(SOURCES) \
		--split-level=1 \
		$(LUA_FILTERS) \
		--css=$(EPUB_CSS) \
		--epub-cover-image=$(BUILD)/images/cover.jpg \
		--output=$@

$(BUILD)/$(BOOK).html: $(SOURCES) $(METADATA) $(HTML_CSS) $(PROOF_DEPS) tools/dedupe-notes.lua | $(BUILD)
	$(PANDOC) $(PANDOC_FLAGS) $(SOURCES) \
		--standalone \
		--lua-filter=tools/dedupe-notes.lua \
		--css=../$(HTML_CSS) \
		$(PROOF_INCLUDE) \
		--output=$@

$(BUILD)/$(BOOK)-print.html: $(SOURCES) $(METADATA) $(PDF_CSS) $(PROOF_DEPS) tools/epub-links.lua tools/dedupe-notes.lua | $(BUILD)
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
