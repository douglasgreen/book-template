-- Improve table semantics for accessibility.
--
-- Pandoc emits a Markdown table as a plain HTML table. The house style keeps
-- the caption in a paragraph after the table and bolds the leading label cell
-- of each body row. This filter:
--
--   1. moves a following **Caption.** paragraph into the table caption, so the
--      HTML writer emits <caption>; and
--   2. promotes a bold leading body cell to <th scope="row">.
--
-- The table is rendered to raw HTML only when it has a caption, because that
-- is the manuscript convention for a display table. Planning tables without a
-- caption are left in the AST for other writers and checks.

local function is_caption_para(block)
  if block.t ~= "Para" then
    return false
  end
  local first = block.content[1]
  if first == nil or first.t ~= "Strong" then
    return false
  end
  return pandoc.utils.stringify(first) == "Caption."
end

local function caption_inlines(para)
  local inlines = {}
  for i = 2, #para.content do
    inlines[#inlines + 1] = para.content[i]
  end
  if inlines[1] ~= nil and inlines[1].t == "Space" then
    table.remove(inlines, 1)
  end
  return inlines
end

local function promote_row_headers(table_html)
  return table_html:gsub(
    "(%<tr[^>]*%>%s*)%<td([^>]*)%>(.-)%</td%>",
    function(open, attrs, cell)
      if cell:match("^%s*%<strong%>") then
        return open .. '<th scope="row"' .. attrs .. ">" .. cell .. "</th>"
      end
      return open .. "<td" .. attrs .. ">" .. cell .. "</td>"
    end
  )
end

function Blocks(blocks)
  local out = {}
  local i = 1
  while i <= #blocks do
    local block = blocks[i]
    if block.t == "Table" then
      local has_caption = block.caption ~= nil
        and block.caption.long ~= nil
        and #block.caption.long > 0
      if not has_caption and i < #blocks and is_caption_para(blocks[i + 1]) then
        block.caption = {
          long = { pandoc.Plain(caption_inlines(blocks[i + 1])) },
        }
        has_caption = true
        i = i + 1
      end
      if has_caption then
        local html = pandoc.write(pandoc.Pandoc({ block }), "html")
        out[#out + 1] = pandoc.RawBlock("html", promote_row_headers(html))
      else
        out[#out + 1] = block
      end
    else
      out[#out + 1] = block
    end
    i = i + 1
  end
  return out
end
