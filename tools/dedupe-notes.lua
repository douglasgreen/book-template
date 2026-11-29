-- Render each distinct named note once. This filter is opt-in.
--
-- The default build does not use it. Enable with:
--     make DEDUPE_NOTES=1 epub
--
-- Pandoc expands every reference to a named footnote into a separate Note
-- element, so a key used three times becomes three printed notes. This filter
-- keeps the first Note and replaces later copies with a link back to it.
-- Note content is used as the identity because the named key is not retained
-- in the AST after parsing. Keep note bodies distinct: two different keys with
-- identical bodies in different chapters would be merged.
--
-- Limitation: the later reference is a plain internal link, and the note's
-- backlink returns to the first reference only. KDP requires bidirectional
-- links. Test repeated notes in Kindle Previewer before release; if the
-- behavior fails, remove this filter or extend it to add a backlink per
-- reference. See docs/kindle.md §9.3.

local seen = {}

function Note(el)
  local key = pandoc.write(pandoc.Pandoc(el.content), "markdown")
  local number = seen[key]
  if number == nil then
    number = #seen + 1
    seen[key] = number
    return nil
  end
  local link = pandoc.Link({ pandoc.Str(tostring(number)) }, "#fn" .. number)
  return pandoc.Span({ link }, { class = "footnote-ref" })
end
