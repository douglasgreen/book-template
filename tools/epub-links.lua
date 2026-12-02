-- Strip parent-relative repository links from EPUB output.
--
-- The manuscript may use links such as [outline](../outline.md),
-- [AGENTS](../AGENTS.md), and [Chapter 1](../body/01-part/01-chapter-1.md)
-- for editorial navigation. Those targets are not part of the EPUB
-- package, and EPUBCheck reports them as missing resources. Keep the
-- visible label and remove the link wrapper for EPUB only. Both ../ and
-- ../../ targets match the parent-relative check.
--
-- This intentionally strips every parent-relative link, not only .md links.
-- Use an Image element (![alt](../images/...)) for a visual so Pandoc packages
-- the asset; a hand-written link to an image would otherwise be unlinked
-- because its target is not part of the EPUB.

function Link(el)
  if el.target:match("^%.%./") then
    return el.content
  end
  return nil
end
