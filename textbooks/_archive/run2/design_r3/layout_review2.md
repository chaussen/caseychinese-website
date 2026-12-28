# Layout review 2 · Book 1 and Book 4, layout round 3 render

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the engineer who changed the render (read only; no repository edits). Model: Opus 5.5. Date: 20 Dec 2026.
Reviewed: `textbooks/design/book1/book1_design.pdf` (145 pages, PDF of 20 Dec 05:08) and `textbooks/design/book4/book4_design.pdf` (151 pages, 05:12), against review 1 (`layout_review1.md/.jsonl`, 143 findings), the engineer's notes (`layout_fixes1.md`), John's brief and screenshots (`review_shots_o16/`). The working tree has no git metadata here, so the commit is not recorded; the PDFs are identified by page count and timestamp.

**Verdict: NOT SIGNED.** 20 L-A, 38 L-B, 7 L-C new findings (Book 1 11 / 26 / 5, Book 4 9 / 12 / 2). Of review 1's 143 findings, 137 are resolved, 2 partly, 2 not resolved, 2 L-C accepted as before.

The round is a large step forward: page gaps, cut 拓展 frames, mixed item heads, generated titles and the cross-reference chips are all gone, and nothing John liked was lost. What still blocks is small in code but obvious on the page: **every inline fill-in box is drawn one box to the left, on top of the character before it** (both books, 73 blanks), and **three 连一连 items and one review table row split across a page turn**. These are four engine lines (below). The L-B list is mostly keeps (a lone line or label at a page head or foot), loose card pages, word gaps in ruby and short last lines.

## Method

- Every page of both books rendered at 40 dpi (`pdftoppm -r 40`) and read as 37 contact sheets of eight; 40-odd pages re-rendered at 72–100 dpi and crops at 150–200 dpi (B1 pp. 8, 9, 12–16, 19, 22, 23, 31, 45, 48, 51, 59, 60, 73, 94, 96, 97, 112, 113, 136, 137, opener reviews U2–U8; B4 pp. 6, 12–14, 21, 29, 60/61, 79, 94/95, 100, 101, 122, 124, 134/135; both covers; B1 front matter).
- Page fill by the contract's script on every page, per page and per column; tint touching the text-block foot/head by script, every hit checked by eye.
- Text: pdftotext per page (first and last lines of continued blocks, arrows, placeholder strings, split rows); HTML for ruby gaps (`.rgap`), card heights, fill-box count; the planner's `layout_plan.json`; WeasyPrint box tree on isolated item fragments for the fill-box position (78 B1 and 64 B4 blanks tested, all shifted); `pdffonts`.

Measured page fill (unit pages only, text block 19–284.3 mm, pixel measure):

| | Unit pages | Mean blank at foot | 30–60 mm | over 60 mm | Review 1 |
|---|---|---|---|---|---|
| Book 1 | 128 (pp. 8–135) | 14.6 mm | 7 (pp. 51, 76, 93, 94, 108, 110, 127) | 0 | 31 pages over 60 mm |
| Book 4 | 134 (pp. 6–139) | 13.6 mm | 3 (pp. 6, 111, 123) | 0 | 22 pages over 60 mm |

The engineer's box-tree measure gives two pages per book over 30 mm; the pixel measure puts six more 1–3 mm over the line. Both agree there is no hole any reader would call a gap except B1 p94 (43 mm) and B4 p6 (46 mm plus a 25 mm gap mid-page).

## John's three points, answered again

**1. Character cards: big, whole page, pages around them disconnected; cards don't spread well.**
Mostly fixed. One card per full-width row, one anatomy per book (stroke-order cell left, text in two columns in B1 / three in B4, trace row at the foot in B1, trace under the cell in B4), one card height per block, whole rows per page. Every continuation page now says what it is in the running head (▍写一写 · 认一认（续） Write it · Know it by sight, continued), so a card page no longer floats free; the 认一认 strip, vocabulary or the next block starts directly after the last card, so card pages join the pages around them. What remains (L-B, B1 p51 / B4 p124): the card height is fixed per block, and the slack lands *below* the 田字格 row (a 7–15 mm empty band at the foot of each card), while the planner adds 7–14 mm of justification *between* cards. On pages with few cards (B1 p23, p51; B4 p124) the cards still look loosely spread. The fix is to put the slack inside the text area and to grow the cards instead of the gaps.

**2. 拓展 and other boxes at page breaks.**
Fixed. 拓展 has no frame at all: an ink section bar starts it and every later page carries ▍拓展（续） Going Further, continued in the running head. Every tinted box that breaks (culture, activity, the opener reviews) now closes at the foot with its bottom edge and rounded corners and reopens on the next page with a top edge; I checked every break found by script (B1 14, B4 6) by eye. No open-sided frame in either book. Three smaller faults remain, none of them the "poor HTML printing" look: the B1 opener review boxes U2–U8 all break, and on four of them the 听说 label is left alone at the box foot (L3); on B1 p22 the review box is stretched to the foot with 30 mm of empty tint; on B4 p134 a nested sample-speech box breaks leaving an empty white frame with only its icon.

**3. Numbering and headings; the red 听一听; "see question 2".**
- *Do numbers always sit on the same line as headings?* Yes now. Every exercise item in both books has one head: band-colour circle, skill tag, instruction, on one line, with the body hanging under the text (B1 144 of 144 items, B4 128 of 128). Sub-items (1) (2) sit inline on the Chinese baseline. Steps and 读后 questions use plain bold numerals; the filled circle means "exercise item" and nothing else.
- *What if headings are too long?* The instruction simply wraps; its second line starts under the skill tag (a fixed hang). There are no titles left to compete for the line.
- *The red 听一听* was a title the renderer made up from the exercise kind. It is gone, and so are all item titles (0 in both books) and the literal "说一说 / 读一读". The red outlined mark that is left beside every number is the skill tag 听说 (listen & speak) or 读写 (read & write). **It is still not explained anywhere in the book**: the key (怎么用这本书) explains 拓展 but not 听说/读写. Add two key rows (new L9, L-B), or John's question will come back from teachers.
- *"See question 2"* was the chip ← 第2题 (and ← 3 in take-home), meaning "builds on item 2 / day 3". All chips are gone (0 arrows in either PDF). The instruction itself still says it (再听一遍第二题 / "Listen to the talk in item 2 again"), which is clear.

## Nothing John liked was lost

| John liked | Checked | Result |
|---|---|---|
| Band colours | every page | B1 vermilion, B4 aubergine on tabs, circles, rules, running heads, tags; learner Chinese in ink. Kept. |
| Original covers | p1 of both | Arch window, band character badge (朱 / 黛), series line, big band title with pinyin, all as the original; assets still placeholders/editable. Kept. |
| Kaiti for all learner Chinese | every page, fonts | AR PL UKai embedded for all learner text; Song/Hei only in titles, block tabs and furniture (tags, chips). Kept. |
| Rainbow stroke order | every card, core and 拓展 | Every card in both books has the coloured, numbered stroke cell. Kept. |
| Density | measured | Mean foot blank 14.6 / 13.6 mm; no poster pages. Better than before. |
| Picture placeholders | every page | Every illustration slot shows its id, pixel size, size class and brief (opener, scene, inset, spot, cover). Kept. |
| Round-1 numbering/heading idea | every item | Kept and made consistent (above). |

## What blocks (L-A), and the exact fixes

| # | Finding | Pages | Fix in `render_design.py` |
|---|---|---|---|
| A1 | Inline fill-in box (田字格 B1, 方格 B4) drawn one box-width left, over the character before it; on B1 p45 it covers the sub-item number (3); the three-box group at the end of every B1 这一课我会 overlaps 是. 41 blanks in B1, 32 in B4. | B1 14, 29, 45, 60, 76, 91, 108, 126 (+ I-can closing lines, e.g. 97, 114); B4 13, 29, 45, 62, 79, 96, 112, 130 | `blank_html()` l. 429 and CSS l. 2140–2149: `.bl-box` → `display:inline; white-space:nowrap`; `.tz-in { margin: 0 .6mm; vertical-align: -.3em }` (no inherited negative margin from `.tz`). Add to `layout_report()`: every `.tz-in` x ≥ right edge of the text before it, else fail. Box tree today: wrapper at x 188.8 pt, box at 164.3 pt. |
| A2 | 连一连 split over a page turn; on B1 p13/14 a row splits inside itself (dots and 'thank you' on p13, 您好 alone on p14). | B1 13→14, 59→60; B4 78→79 | CSS l. 2429: `table.match, table.match tr { break-inside: avoid }`; remove match from `plan_unit()` step 2 split candidates (l. 2929). |
| A3 | Book review 诵读 table row 8 splits: 'New Year's Day · 王安石' on p136, '8 元日' on p137. | B1 136→137 | CSS l. 2620: `table.ridx tr, table.recall tr { break-inside: avoid }` and last row `break-before: avoid`. |

## L-B, grouped by cause

| # | Cause | Code | Pages | Fix (short; full text in the JSONL) |
|---|---|---|---|---|
| B1 | Pages 30–46 mm short | L1 | B1 51, 94; B4 6, 123; borderline 31–33 mm: B1 76, 93, 108, 110, 127; B4 111 | B4 p6: take back the 25 mm justification first, shrink opener art up to 20 mm, let the recite steps break from the poem. B1 p94: let a drawing box shrink to 35 mm. B1 p51, B4 p123 and the six borderline pages: **acceptable** (see below). |
| B2 | Opener reviews break on every B1 opener U2–U8; 听说 label alone at the box foot; box stretched with empty tint | L3, L4 | B1 22 (empty tint, lone card on p23), 53, 68, 84, 101 | `b_review()`: keep the 听说 pill with its first prompt row; never stretch a breaking box; shrink opener art up to 25 mm and set long review tile lists smaller before breaking. |
| B3 | Lone I-can statement at a page head, left column only | L3 | B1 97, 114; B4 34, 50, 84 | I-can grid: last row `break-before: avoid`; keep the closing line with it. |
| B4 | Head left without its first unit / table's last row alone | L3 | B4 12 (item 3 options at foot, sentences overleaf); B1 73 (vocab last row heads the page) | `.ochips` `break-after: avoid`; vocab last row `break-before: avoid`. |
| B5 | Solo 连一连 at full width using 55 % of it | L2 | B1 13, 59 | Stretch the match table to 100 % when solo, or keep it narrow and pair it. |
| B6 | Ruby word gaps: up to 4.6 mm, 1,370 over 1 mm, 339 over 2 mm | L10 | B1 throughout (12, 14, 48, 113, card 例句) | `ruby_layout()`: overhang first (≤ 1.2 mm), then spread the remaining need evenly as letter-spacing over the line, cap 0.25 em; fail above 1.5 mm. |
| B7 | Short last lines, word split | L19 | B1 31 (four one-character lines in a true/false item; 不对 split), 60, 73; B4 14, 79 | Bind the last three characters of each learner paragraph in a nowrap span; true/false wide or boxes on their own line in half columns. |
| B8 | Writing grids: three right edges on one page; one or two boxes alone on a second row | L12, L18 | B1 16, 94; B4 79; lone boxes B1 14, 60, 108 | `boxes()`: start every grid at the item body indent, per-row from body measure minus hang and borders, equal rows. |
| B9 | Card slack below the trace row and 7–14 mm justification between cards | L12 | B1 51 (also 9, 23); B4 124 | `char_card()`: trace row bottom-aligned, slack in the text area; `plan_unit()` step 6: grow cards instead of `vj-cr` gaps. |
| B10 | 听说/读写 tags not in the key; anchor star unexplained (star also = must know, = I-can icon) | L9 | B1 key p5; B4 key p4 | `front_matter()`: two key rows with the pill graphics; drop the anchor star or key it. |
| B11 | Nested sample-speech box split, empty frame at the foot | L4 | B4 134 | `.say-model, .minimum { break-inside: avoid }`. |
| B12 | Book-review picture straddles header rule and box edge | L18 | B1 136 | `back_review()`: emit the figure inside the review box. |

**L-B that John can accept as they are** (if he agrees in writing): the six borderline pages (B1 76, 93, 108, 110, 127; B4 111) are 31–33 mm short by pixels and under 30 mm by the render's own measure, each ending at an item boundary with nothing pushed; B1 p51 (35 mm) keeps the 拓展 reading with its picture; B4 p123 (37 mm) keeps the card header with its first card. Everything else in the L-B table should be fixed: each is one rule in the engine.

L-C (advisory): three blank styles by answer kind (B1 45); front-matter and appendix last pages under half full (B1 6, 7, 145; B4 5, 151); B4 unit-end writing grids grown to 15–25 rows (a full page of blank 方格 on B4 p21; suggest a cap of 14 rows B4 / 10 B1); wrapped instruction hangs under the tag, not under the text (consistent, acceptable); proof fallback faces DejaVu Sans (B1) and FreeSerif ✓/✗ (B4); take-home 读写 column head wraps; Book 1 uses 第二题 and Book 4 第5题 in instructions (content lane).

## Review 1 findings: where each stands

All 143 round-1 findings, grouped by code, severity and status (round-2 page numbers; pages have moved since).

| Code | Sev | n | Round-1 pages | Status | Evidence now |
|---|---|---|---|---|---|
| L1 | L-A | 46 | B1 p8, B1 p14, B1 p24, B1 p30, B1 p31, B1 p34, B1 p35, B1 p40, B1 p41, B1 p52, B1 p57, B1 p58, B1 p63, B1 p68, B1 p76, B1 p90, B1 p96, B1 p101, B1 p113, B1 p115, B1 p119, B1 p125, B4 p6, B4 p7, B4 p8, B4 p22, B4 p37, B4 p42, B4 p58, B4 p61, B4 p74, B4 p90, B4 p101, B4 p105, B4 p106, B4 p110, B4 p118, B4 p119, B4 p127, B1 p21, B1 p38, B1 p71, B1 p104, B1 p122, B4 p20, B4 p5 | **resolved** | no unit page over 60 mm blank; unit ends full (mean foot blank B1 14.6 mm, B4 13.6 mm) |
| L1 | L-B | 6 | B4 p38, B4 p125, B1 p54, B1 p140, B4 p35, B4 p51 | **resolved** | no unit page over 60 mm blank; unit ends full (mean foot blank B1 14.6 mm, B4 13.6 mm) |
| L2 | L-A | 7 | B1 p13, B1 p50, B1 p66, B4 p31, B4 p47, B4 p63, B4 p112 | **resolved** | no I-can beside an empty column; exercise rows balanced |
| L2 | L-B | 5 | B1 p12, B1 p63, B4 p12, B4 p107, B4 p124 | **resolved** | no I-can beside an empty column; exercise rows balanced |
| L4 | L-A | 41 | B1 p19, B1 p36, B1 p53, B1 p69, B1 p86, B1 p102, B1 p120, B1 p138, B4 p18, B4 p33, B4 p49, B4 p65, B4 p81, B4 p97, B4 p114, B4 p131, B1 p11, B1 p44, B1 p93, B1 p129, B1 p22, B1 p39, B1 p55, B1 p72, B1 p88, B1 p105, B1 p123, B4 p84, B1 p116, B1 p50, B1 p66, B4 p26, B4 p41, B4 p57, B4 p73, B4 p89, B4 p123, B4 p31, B4 p47, B4 p63, B4 p112 | **resolved** | no frame on 拓展; split boxes close at the foot and reopen with an edge, running head says 续 |
| L5 | L-A | 6 | B1 p51, B1 p67, B4 p32, B4 p48, B4 p64, B4 p113 | **resolved** | speaking then I-can, in order, everywhere |
| L6 | L-A | 1 | B1 p12 | **resolved** | one item head; (1) inline; filled circle only for exercise items |
| L6 | L-B | 2 | B1 p45, B1 p50 | **resolved** | one item head; (1) inline; filled circle only for exercise items |
| L7 | L-A | 2 | B1 p12, B4 p61 | **resolved** | no item titles; no 说一说 / 读一读; shared options before (1) |
| L7 | L-B | 3 | B4 p13, B1 p15, B4 p12 | **resolved** | no item titles; no 说一说 / 读一读; shared options before (1) |
| L8 | L-A | 2 | B1 p12, B1 p19 | **resolved** | no ← chips anywhere (pdftotext: 0 arrows) |
| L9 | L-A | 1 | B1 p15 | **resolved** | one outlined tag shape; 拓展 once as a dashed mark; no Stream L on column heads (but see new L9: tags not in the key) |
| L9 | L-B | 1 | B1 p19 | **resolved** | one outlined tag shape; 拓展 once as a dashed mark; no Stream L on column heads (but see new L9: tags not in the key) |
| L10 | L-A | 1 | B1 p15 | **partly** | gaps inside words gone; gaps at word boundaries remain (new L10, B1 p12) |
| L10 | L-B | 1 | B1 p8 | **resolved** | English gloss on its own line |
| L11 | L-B | 1 | B1 p12 | **resolved** | Chinese in English lines set larger; B4 English roman |
| L11 | L-C | 1 | B4 p13 | **resolved** | Chinese in English lines set larger; B4 English roman |
| L12 | L-A | 1 | B1 p8 | **resolved** | one card anatomy, one height per block (slack placement: new L12, B1 p51) |
| L12 | L-B | 1 | B1 p16 | **not resolved** | grid right edges still differ by indent (new L12, B1 p16) |
| L12 | L-B | 3 | B1 p69, B1 p19, B4 p8 | **resolved** | one card anatomy, one height per block (slack placement: new L12, B1 p51) |
| L13 | L-B | 1 | B1 p12 | **partly** | item rules even; planner justification gaps 7–24 mm vary block gaps (new L12 B1 p51) |
| L13 | L-C | 1 | B1 p15 | **resolved** | true/false boxes at the right edge with a leader |
| L14 | L-C | 2 | B1 p22, B1 p141 | **accepted (L-C)** | unchanged by decision / no change needed |
| L14 | L-C | 1 | B4 p2 | **resolved** | imprint at the foot of p2 |
| L15 | L-B | 1 | B1 p8 | **resolved** | continued marker in the running head on every continuation page |
| L16 | L-C | 1 | B1 p6 | **resolved** | contents on one page of its own |
| L17 | L-C | 1 | B1 p12 | **resolved** | Andika embedded, no synthesised small caps (residual fallback faces: new L-C) |
| L18 | L-C | 1 | B1 p20 | **resolved** | radical corner on one sub-grid, chips four to a row |
| L19 | L-B | 1 | B1 p15 | **not resolved** | short last lines remain (new L19 findings) |
| L20 | L-B | 1 | B1 p21 | **resolved** | 拓展阅读 / 拓展写作; no item titles |

Totals: resolved 137, partly 2 (B1 p15 L10 ruby, B1 p12 L13 spacing), not resolved 2 (B1 p16 L12 grid edges, B1 p15 L19 short lines), accepted L-C 2 (B1 p22, p141 L14). The partly and not-resolved ones are carried forward as new findings B6, B7, B8, B9.

## New findings

Full list with rule and exact fix: `layout_review2.jsonl` (65 lines: `book, page, code, severity, finding, rule, fix`).

| | L-A | L-B | L-C | Total |
|---|---|---|---|---|
| Book 1 | 11 | 26 | 5 | 42 |
| Book 4 | 9 | 12 | 2 | 23 |
| **Both** | **20** | **38** | **7** | **65** |

(L-A count is per affected page: three causes, A1–A3. L-B count is per page: twelve causes, B1–B12.)

## Next step

Apply A1–A3 (four CSS/function changes) and B2–B12, re-render both books, and send them back for review 3. After A1–A3 alone the books have no L-A; with B2–B12 and John's written acceptance of the six borderline pages plus B1 p51 and B4 p123, the render can be signed.

---

SIGN-OFF: **NOT SIGNED.** Reviewer: publication-layout reviewer (independent of the render's author), Opus 5.5, 20 Dec 2026. Reviewed `textbooks/design/book1/book1_design.pdf` (145 pp.) and `textbooks/design/book4/book4_design.pdf` (151 pp.) of layout round 3. Open: 20 L-A (fill-in boxes over text in both books; three split 连一连; one split review row), 38 L-B (12 causes; 8 pages proposed for John's acceptance), 7 L-C.
