# Run 6 · layout pass after the language review (Books 1 and 4)

Layout engineer, 22 Dec 2026 (model: Opus). Contract: `textbooks/design/LAYOUT_REVIEWER.md` (L1–L21) and the run-lead acceptance rule for pages 30–60 mm short. This session continued the cut-off session of 21 Dec (its uncommitted renderer changes were read, kept and built on). Files changed, all under `textbooks/design/`: `render_design.py`, `DESIGN_SYSTEM.md` (v2.6: new §0f, §4.2 steps 2, 3, 5 and the page measure, §7.2 card limit, §8 exercises), `README.md` (run 6 status), `book1/` and `book4/` `layout_plan.json`, `illustrations/manifest.json` (slot fields only, checked field by field), and the rendered HTML and PDF. No content, checker, vcaa, progression or ledger file was touched; git was not run. Final logs: `/home/user/run6/render/b1.f.log`, `b4.f.log`. Copies before this pass: `/home/user/run6/before/` (renderer, plans, manifests, PDFs, DESIGN_SYSTEM, README). Tools: `/home/user/run6/tools/` (`ink.py` is the LAYOUT_REVIEWER §6 measure).

This is a self-check by the engineer. The independent re-sign is still to come.

## Figures, before and after

Before = the full renders on the run 5/6 content handed over (`/home/user/run4/render/b1.log`, `b4.log`; PDFs in `/home/user/run6/before/`). After = the final full render (planner + HTML + PDF) of both books. "Box" = the render's own measure (box tree); "ink" = 40 dpi pixel measure.

| | Book 1 before | Book 1 after | Book 4 before | Book 4 after |
|---|---|---|---|---|
| Pages | 151 | 150 | 169 | 167 |
| Pages per unit | 14, 17, 16, 17, 17, 17, 17, 19 | 14, 17, 16, 17, 17, 17, 17, 18 | 18, 17, 19, 18, 19, 22, 19, 20 | 18, 17, 19, 18, 19, 20, 19, 20 |
| Mid-unit pages over 60 mm, box (L-A) | 3: p80 91.4, p131 87.1, p140 105.0 | 0 | 4: p100–p103 86.2 (U6 card pages) | 0 |
| Mid-unit pages over 60 mm, ink | 3: p80 96.7, p131 91.6, p140 104.9 | 0 | 4: p100–p103 86.5 | 0 |
| Mid-unit pages 30–60 mm, box | 6: p27 44.7, p69 30.3, p72 37.0, p118 31.3, p124 45.6, p130 41.7 | 2: p27 44.7, p69 30.3 | 8: p15 37.7, p16 42.4, p30 32.4, p58 51.3, p99 54.4, p125 33.4, p146 40.3, p149 30.1 | 5: p30 32.4, p58 51.3, p107 34.2, p123 33.4, p147 33.3 |
| Mid-unit pages 30–60 mm, ink | 7: p27 44.7, p63 31.4, p69 30.1, p72 37.1, p118 33.3, p124 46.0, p130 47.2 | 2: p27 44.7, p69 30.1 | 11: p15 40.9, p16 46.0, p24 30.7, p30 32.6, p41 30.1, p58 52.9, p70 32.6, p99 54.8, p125 33.3, p146 42.8, p149 34.5 | 7: p24 30.7, p30 32.6, p41 30.1, p58 52.9, p107 33.9, p123 33.3, p147 34.5 |
| Pages with foot + justification white over 30 mm (box) | 13 | 9 | 17 | 10 |
| Unit last pages (ink, % full) | p38 65, others 90–99 | p38 65, p88 84, p122 84, others 90–99 | p23 63, p40 72, p59 65, others 92–98 | p23 63, p40 84, p59 65, others 92–98 |
| White bands of 16 mm or more inside a unit page (ink; openers excluded) | none | none | none | none |
| Ruby word spaces | widest 1.11 mm, 0 over 1.5 mm | same | no ruby | no ruby |
| Character cards | one height a block, tallest 78 mm | same | U6 block at 118 mm (over the 75 mm limit) | tallest 67.7 mm (U6 侨, text flowing; 籍 and 华 on its page at the same height) |
| Kaiti scan / doubled brackets / text over a picture / inline boxes over text / overflow / headings at a foot | 0 / 0 / 0 / 0 of 56 / none / none | same | 0 / 0 / 0 / 0 of 17 / none / none | same |
| Manifest `slot_px` out of date | – | 0 (synced) | – | 0 (synced) |

The "before" box figures miss short pages the old measure could not see (see change 1); B1 p130 measured 50 mm by ink on the pass render with a box figure under 30.

## Changes and why

Kept from the cut-off session (read in the diff, checked on the page):

1. **Card limit and flowing card text (B4 U6, L-A, L12).** One long card (侨, 89.9 mm of content after the 华侨/华裔 wording) set the U6 block at 118 mm: four pages of cards each 86 mm short. `CARD_LIMIT` (Books 1–2 82, Books 3–4 75 mm); `measure()` lays a card over the limit out again with its 字源 text and English note flowing from column to column (`cc-flow`, two lines kept together at a column break) and keeps the lower height (侨 67.7 mm); such a card stands at its own height while the block keeps its one height (58 mm), as long as a page of cards still holds as many rows.
2. **读后 with three or four questions** never splits (B1 p87/88: the last question stood alone overleaf, L3).
3. **Picture option chips** that do not fit one row close up to a 1.5 mm gap, else the rows are balanced (B1 U8 item 3 was 5 + 1, L18).
4. **`wside` lever**: an item whose one wide picture stands above short sub-items sets the picture at two-thirds of the measure beside them, same aspect, kept only if the item comes up onto the short page (B1 U7 item 5, desks: 109.7 × 48.8 mm).
5. **A wide picture above a picture-beside-body row is a part of its own** (B1 U8 item 2: photos, then place tiles beside the map): the item may break between them. It now breaks across the spread p130/131.
6. **`growl` lever**: where a row more for every sub-item does not fit, only the last sub-items get one row or ruled line more (B4 pp. 15, 16, 143, 146 before).
7. **Wide 拓展阅读 picture after its reading** (`rpic` with a wide picture): the reading opens with its text on the page before.
8. Opener cut kept when the opener page then ends within the 30 mm rule; `noside` kept only if the page ends under 60 mm short; "printed smaller" placeholder label and manifest note for wide pictures printed under their class size.

Added in this session:

9. **Page measure (L1).** The fill planner and the fill report could not see some short pages. An exercise item (`.ex`) has a top rule, so its whole box counted as ink; when a split item's rest moved to the next page, WeasyPrint stretched the item's fragment to the page foot and the page read as full (B1 p130: about 0 mm to the planner, 50 mm by ink). And a picture placeholder (its tinted panel is positioned absolutely) counted only to its last text line. Now a box drawn only by its top rule counts only the rule, and a `figure` counts to its full height. With the true figures the planner filled B1 U8 (one page fewer).
10. **B1 U8 item 11 (L-A: p133 105.6 mm short).** A 排一排 with one row of five tiles under a 171 × 76 mm picture, then a grid, could not break. `wside` now covers a one-row 排一排 (at most six tiles, 24 characters): the picture at 100 mm wide (44.4 mm high) beside the tiles, the answer grid below at the full width (two-thirds, 48.7 mm, left the item 3 mm too tall for the page). A `wside` rejected while a page had less room is tried again when it has more (it had been rejected for good in an early pass).
11. **Equal card rows (L12, B4 p101).** With change 1 the 侨 card stood at 67.7 mm beside 籍 and 华 at 52 mm on one page. The planner now sets the other cards of the block on that card's page to its height (`cardeq-`, `ch-`), when the page can hold them (cards × height ≤ text block − 12 mm), tried again if the card moves (three tries). U6 now has p101 with three 67.7 mm cards. Cost: the vocabulary moves on and U6 is 20 pages (22 before this pass, 19 without this step), with one new 30–60 mm page (p107, below).
12. **Manifests** synced to this render (slot fields only): Book 1 set `b1_u05_opener`, `b1_u07_opener`, `b1_u08_opener` (cut), `b1_u08_activity` (one size up), `b1_u07_ex05_desks` (109.7 × 48.8 mm, 1296 × 576 px), `b1_u08_ex07_sequence` (100 × 44.4 mm, 1181 × 524 px); cleared `b1_u01_activity`, `b1_u04_ext_reading`, `b1_u07_culture`. Book 4 set `b4_u03_ext_reading` (one size up), `b4_u08_opener` (cut).
13. `DESIGN_SYSTEM.md` v2.6 (§0f, §4.2, §7.2, §8) and `README.md` describe every rule above.

## New components checked against L1–L21

- **B1 U2 item 12 (colouring task, p31).** Number and instruction on one line, English under it (L7); the picture at the body width (171 × 76 mm) under the instruction; the three steps as sub-items (1)–(3) with pinyin (L6, L10); the unit's items carry no printed titles, so the unit is consistent (L7). The item sits whole on its page, beside nothing (full width).
- **Extra items, read_answer passages, English question lines.** Labelled panels never break and keep their head (B4 p108: two panels, then English questions with ruled lines); ruled lines one weight; the B4 English-question items break between questions (pp. 15–16, 106–107). No item head is left at a page foot (render check: none).
- **Pictures beside items** (B1 U7 item 5, U8 items 2 and 11): one unbreakable row, tiles at the left, picture at the right (L2, L13); no text over a picture (render check 0).
- Contact sheets of all 150 + 167 pages were read at 40 dpi; pages with findings at 50–70 dpi.

## Remaining pages 30–60 mm and why each meets the acceptance rule

Each ends at a block or item boundary; the next unit cannot split; no white band of 16 mm or more inside the page (ink); the planner's levers were tried (listed where they apply).

Book 1:
- **p27 44.7 mm.** U2 culture box ends; p28 opens 练习 with item 1, a listen_point of eight tiles under the 171 × 76 mm family photo (123 mm with the header): one unit. Its culture picture is already at the scene size; `wside` does not apply (eight tiles). Carried, accepted in r4c.
- **p69 30.3 mm (30.1 ink).** U4 take-home ends; p70 opens 拓展 with its section bar and a 63 mm card.

Book 4:
- **p24 30.7 mm by ink (29.7 box) and p41 30.1 by ink (28.9 box).** Opener pages of U2 and U3: the review band ends; the recite panel's first part (poem, about 70 mm) cannot split.
- **p30 32.4 mm.** U2 culture box ends; 练习 opens with item 1 (three-line instruction, first question and its grid, about 45 mm).
- **p58 51.3 mm.** The U3 拓展阅读 and its 读后 end; the 拓展写作 keep unit (task, scaffold, first three rows, about 75 mm) opens the unit's last page (65 % full). The planner tried setting the reading's enlarged inset back (`wfit-3`); the task still did not come up, so the inset went back up.
- **p107 34.2 mm.** U6 item 8 (grid, one row more already) ends; item 9 is a read_answer whose head and first labelled panel (about 60 mm) never break. This page comes from the equal card rows (change 11).
- **p123 33.4 mm.** U7 culture box ends; 练习 opens with item 1 (listen_answer, three-line instruction, first question with grid).
- **p147 33.3 mm.** U8 item 8 (choose, seven stems) ends; item 9 (write_sentence) needs its two-line instruction and first sentence grid (about 45 mm).

## Points a reviewer may raise (no further change made)

- **B1 p140:** the U8 拓展阅读 picture now heads the unit's last page, overleaf from its reading (p139), above the 拓展写作 task on the same subject (the school dragon dance). The alternative was a 19-page U8 with a short p139.
- **B1 p130/131:** U8 item 2 breaks after its photos; the tiles and map open p131 under the running head 练习（续）. The two pages face each other.
- **B4 U6 cards:** p101's three cards are 67.7 mm; the block's other cards are 58 mm (plus page growth). Rows are equal on every page; the block no longer has one height on all its pages.
- **Smaller exercise pictures:** B1 U7 item 5 (109.7 × 48.8 mm) and U8 item 11 (100 × 44.4 mm) now print smaller than their class; the art (2126 × 945 px) is more than enough. `PROMPT_PACKAGE.md` and `prompts.csv` were not edited (outside this pass's files); their size cells still give the class size.
- Carried L-C: B1 front-matter p7 half page; B1 radical table and totals on the last back-matter page; B1 U3/U7 grid widths beside pictures.
