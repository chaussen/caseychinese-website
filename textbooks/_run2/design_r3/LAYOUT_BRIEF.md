# Layout round 3 · brief

John (series owner, senior Chinese teacher) looked at the round-2 render (commit 8f00a21: textbooks/design/book1/book1_design.pdf and book4/book4_design.pdf) and wrote on 20 Dec 2026, attaching seven screenshots of Book 1 (pp. 8, 12, 15, 19, 20, 34, 50; copies in textbooks/design/review_shots_o16/):

> "mostly the layout issues including page gaps, numbering and headings. see screenshots i attach as bad examples. in brief
> 1. character cards: they can be big and take whole page, but then the page feels disconnected to others. the cards also don't spread well
> 2. all 拓展 parts seem to be wrapped in borders. however the boxes get cut on page breaks like those poor html page printing
> 3. numbering and heading are the biggest issue: do numbers always sit in the same line as headings? what if headings are too long? what is that red 听一听 for? what does that 'see quesion 2' mean? they are confusing and inconsistent
> i need a new specialized review on publication layout because these issues are very obvious that anyone can notice.
> redesign and fix issues i raised and anything else the new reviewer can find"

Starting observations from the screenshots (a start, not a limit): large empty page bottoms (pp. 8, 19, 20, 34, 50: a third to half a page blank) because sections are kept whole and pushed on; hanzi under pinyin spaced out letter by letter to match pinyin width (中  国人, 学  生), reading as broken text; item numbers sometimes alone on a line above the instruction, sometimes on one line with a title; some items have a title (对不对, 用中文怎么说) and others don't; skill tags (听说 pale, 读写 dark, 拓展 black) far right and 拓展 shown twice per item; cross-references "← 第2题" and "← 3" (take-home) unclear; 拓展 frames with side borders running off the page bottom; p50 这一课我会 in the right column only with the left empty; character-card writing grids differing card to card; small Kaiti inside English lines hard to read.

Decisions already made by the run lead:
- A new **publication-layout reviewer** role, independent of whoever changes the render. Its contract lives in the repo (`textbooks/design/LAYOUT_REVIEWER.md`). It reviews rendered PDFs page by page as a professional book typesetter would, and it signs off before anything is pushed.
- Fixes go into the shared engine `textbooks/design/render_design.py` (and the design system `textbooks/design/DESIGN_SYSTEM.md`), so both books benefit; then Book 1 and Book 4 are re-rendered.
- Content files (`textbooks/content_b*.json`) do not change. Labels the layout adds (item titles, tags, cross-reference wording) may change.
- What John liked stays: band colours, the original covers, Kaiti for all learner Chinese, rainbow stroke order, the round-1 numbering/heading idea (now to be made consistent), density (no return to poster pages).
- Tools: WeasyPrint via /home/user/venv-py/bin/python; render with `/home/user/venv-py/bin/python textbooks/design/render_design.py --book N` from the repo root (about 2–5 minutes a book; `--html-only` is fast); `/usr/local/bin/pdftoppm` to look at pages; pdftotext.
- Every agent: no content edits, no git, no mcp__hearthbot__ tools. You run on Opus.
