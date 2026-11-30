-- Render each distinct named note once per note scope. This filter is opt-in.
--
-- The default build does not use it. Enable with:
--     make DEDUPE_NOTES=1 epub
--
-- Pandoc expands every reference to a named footnote into a separate Note
-- element, so a key used three times becomes three printed notes. This filter
-- keeps the first Note in each note scope and replaces later copies with a
-- link back to it. Note content is used as the identity because the named key
-- is not retained in the AST after parsing.
--
-- Scope: the EPUB build resets at each top-level level-one heading, matching
-- Pandoc's per-file note numbering under --split-level=1. The HTML and print
-- proofs are single documents, so they keep one scope for the whole book. A
-- repeated body in different chapters is therefore merged only in those
-- single-document outputs; keep note bodies distinct across chapters to avoid
-- that.
--
-- Limitation: the later reference is a plain internal link, and the note's
-- backlink returns to the first reference only. KDP requires bidirectional
-- links. Test repeated notes in Kindle Previewer before release; if the
-- behavior fails, remove this filter or extend it to add a backlink per
-- reference. See docs/kindle.md §9.3.

local seen = {}
local counter = 0

local function render_note(el)
  local key = pandoc.write(pandoc.Pandoc(el.content), "markdown")
  local number = seen[key]
  if number == nil then
    counter = counter + 1
    number = counter
    seen[key] = number
    return nil
  end
  local link = pandoc.Link({ pandoc.Str(tostring(number)) }, "#fn" .. number)
  return pandoc.Span({ link }, { class = "footnote-ref" })
end

local note_filter = { Note = render_note }

function Pandoc(doc)
  local per_chapter = FORMAT:match("^epub") ~= nil
  local blocks = {}
  for _, block in ipairs(doc.blocks) do
    if per_chapter and block.t == "Header" and block.level == 1 then
      seen = {}
      counter = 0
    end
    blocks[#blocks + 1] = pandoc.walk_block(block, note_filter)
  end
  return pandoc.Pandoc(blocks, doc.meta)
end
