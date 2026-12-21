# Run 4 · layout fixes on the upgraded content (Books 1 and 4)

Layout engineer, 21 Dec 2026 (model: Opus). Contract: `textbooks/design/LAYOUT_REVIEWER.md` (L1–L21) and the run-lead rule for pages 30–60 mm short. Files changed, all under `textbooks/design/`: `render_design.py`, `DESIGN_SYSTEM.md` (v2.5, new §0e, §4.2 step 5, §4.2a, §8), `README.md` (new status), `book1/` and `book4/` `illustrations/manifest.json` (slot fields only), `PROMPT_PACKAGE.md` (slot notes and size cells), `layout_plan.json`, and the rendered HTML and PDF. No content, checker, vcaa, progression or ledger file was touched, and git was not run. Final logs: `/home/user/run4/lr4tools/full1.log`, `full4.log` (earlier passes `full*_pass*.log`). Copies of the files as they were before this pass: `/home/user/run4/lr4tools/*.before*`.

This is a self-check by the engineer. The independent re-sign is still to come.

## Figures, before and after

Before = the run 4 render handed over (`/home/user/run4/render/b1.log`, `b4.log`: full planner on the new content). After = the final full render (planner + HTML + PDF) of both books. Page fill is measured on the box tree (the render) and on the ink (40 dpi, LAYOUT_REVIEWER §6).

| | Book 1 before | Book 1 after | Book 4 before | Book 4 after |
|---|---|---|---|---|
| Pages | 136 (U 12/15/14/16/15/15/15/17) | 138 (U 13/15/14/16/15/15/16/17) | 154 | 154 (same per unit) |
| Mid-unit pages over 60 mm (L-A) | 1: p117 60.5 (65 by ink) | 0 | 1: p81 109.0 | 0 |
| Mid-unit pages 30–60 mm | 10 | 11, widest p103 52.2 (55.5 by ink) | 7 (p52 51.3, p98 52.3 among them) | 7, widest p99 41.9 |
| Unit last pages | p64 68 %, p126 69 % | p35 65 %, p65 68 %, p111 85 %, p128 69 % | p36 63 %, p53 66 % | same |
| White bands of 16 mm or more inside a unit page (ink) | p58 (drawing box) | none | p14, p31, p117 (faint answer lines) | none |
| Text lines over a picture (new check) | p101: 3-column glossary under the U7 culture picture (found on the new render) | 0 | p12: 9 lines of English under the U1 culture picture | 0 |
| Framed box cut at a page foot | – | none found | p99/100 speaking model, 根 alone at the head of p100 (found on a pass render) | none |
| Ruby word spaces over 1.5 mm | 3, widest 2.32 mm (CHECK FAILS) | 0, widest 1.11 mm | no ruby | no ruby |
| Kaiti scan (outside Kai or headings) | 0 | 0 | 0 | 0 |
| Doubled brackets / inline boxes over text | 0 / 0 of 28 | 0 / 0 of 28 | 0 / 0 of 5 | 0 / 0 of 5 |
| Overflow (past the foot / sideways) / headings at a foot | none / none / none | none / none / none | none | none |
| Manifest `slot_px` out of date | 6 ids | 0 | 4 ids | 0 |
| Dropped pictures printed | 0 (reported as "unplaced") | 0 (reported apart: 4 dropped, not printed) | – | – |
| HTML determinism | – | `--html-only` byte-identical to the full render | – | same |

Mid-unit pages 30–60 mm after this pass, each with what holds the next matter back (every one ends at a block or item boundary, has no internal white band of 16 mm or more, and the planner tried pairing, card shrink and inset growth on it):

- Book 1: p16 48.7 (activity box, 95 mm, never breaks; the drawing box above is at its 60 mm maximum); p26 44.7 (练习 opens with item 1: a 180 × 80 mm picture and tiles); p27 33.4 (item 4, an 8-pair 连一连, never splits); p43 49.2 (item 7: bar-chart picture beside its first question, one unbreakable row); p62 30.3 (拓展 opens); p64 43.4 (the 拓展写作 keep unit goes to the unit's last page); p73 37.6 (item 5, a listen_answer with one question and picture options); p103 52.2 (item 5: 180 × 80 mm picture of three desks with tiles); p113 45.6 (a character-card row); p119 41.7 (item 2: two pictures, 180 × 80 and 88 × 66 mm, 170 mm in all); p125 46.1 (拓展 opens with cards).
- Book 4: p27 32.4 (item 1's head with its first answer grid); p37 31.8 (recite panel); p67 30.9 (拓展); p99 41.9 (item 10, a framed speaking model); p113 33.4 (item 1's head and first grid); p118 33.6 (item 12's head and first sentence grid); p121 32.9 (拓展).

## Issues and what changed

1. **B4 p81 109 mm short (L-A), p98 52 mm.** Cause: `read_answer` items whose questions are all in English (`questions_en`, with or without labelled panels) counted no sub-items, so they never broke and were pushed whole. Change: `n_parts()` counts English questions and text panels as parts, both in the item head (`ex_item`) and the planner; such an item keeps its head with its first panel and breaks between panels or questions. Result: p81 now holds item 8's panel and two questions; p98 holds item 7's first panel.
2. **Text panels (`passages`).** Panels could break and the label was set in the accent colour with a synthesised bold (L11, L17). Now a panel never breaks (`break-inside: avoid`, clone decoration), the label is Kai in deep, no bold. A card-size picture of such an item (B1 U6 item 8, the cola) goes inside the panel whose text holds its pinyin word (the drinks panel, beside kělè), floated right, instead of standing alone above the panels.
3. **English answer lines.** 0.25 mm rule-colour lines faded (and measured as 17 mm blank bands on B4 p14, p31, p117). Now 0.3 mm #ADA69F, 7 mm apart; a question keeps its lines, a block of lines never splits.
4. **Open `listen_answer` and `listen_point` stem rows.** Checked on the page (B1 U5 item 12, U8 item 3; B4 U1, U2, U4, U6, U7, U8). Tone rows (B1 U1 item 2) stood full width, a 25 mm strip with 150 mm blank beside it, numbered ① in the content: a listen_point with pinyin-only rows, or with at most six short tiles (12 characters in all), is now a narrow item and pairs with its neighbour (B1 U1 items 2 and 3 share a row); its rows take the series' sub-item form (1)–(7) (L6), pinyin 12 pt.
5. **Scene and inset pictures inside full-width exercises** (B1 U2 item 6, U3 7, U4 4, U7 7 and 12, U8 2) stood alone at half width with blank beside them (L2). They now stand at the right of the body in one unbreakable row (`table.exside`), the body set to the narrower measure; with grid kinds only the first sub-items that reach about the picture's height stand beside it, the rest follow at the full width (B1 U3 item 7 and U7 item 7 have one question beside the picture; the narrower grid there is 5 boxes a row, a typesetter may note it).
6. **Text under a floated picture (L-A).** B4 U1 culture: with the picture moved below the Chinese text (`cpic`), Book 4's two-column English ran under it (WeasyPrint does not narrow a multi-column box beside a float). B1 U7's three-column glossary did the same. Now no columns for the English beside a float, and every glossary clears the float. New render check "text lines over a picture" (0 in both books).
7. **Framed speaking model broken** (B4 U6 item 10 on a pass render: box open at the foot of p99, 根 alone on p100). The planner set "may break" on any item with two stems. Now `.script` and `.bubble` never break, and the planner never splits a speak item. The item moves whole (p99 41.9 mm, accepted case).
8. **Two-row answer grids split one row a page** (B4 p12/13): a grid of two rows never splits.
9. **Ruby word spaces** (B1 门框上 2.32 mm, 包装上找 1.90/1.95 mm): the space a run of wide-pinyin one-character words needs is passed along the run (the word in between moves, its pinyin stays put, never past its word's edge). Widest now 1.11 mm; the check line now names any case over the cap.
10. **B1 p117 60.5 mm (L-A).** The U8 culture box's tail and item 1 sit on the page; item 2 (two pictures, 170 mm) cannot come up. New planner lever: a tinted box that runs over from the page before may set its inset there one size up. p117 (now p119) is 41.7 mm.
11. **B1 U4 p59 72 mm and U7 p105 75 mm (L-A, caused by the reflow of 4 and 5).** New levers: the rest of a split item is kept whole on a short page when its first part fits there and the page before has a drawing box or paragraph grid to grow (used for U4 item 11: `nosplit-x4-11`, and item 10's drawing box grows 60 mm); an exercise picture beside its body may go back above it when that fills a short page (available; not needed in the final flow). The U4 activity now opens a page after a full one; in U7 the flow changed with the glossary fix (item 12 and the activity no longer leave a short page; U7's one page over 30 mm is now p103, 52.2 mm, before item 5).
12. **Drawing boxes** (B1 p16, p30, p106: up to 105 mm with a faint dashed edge, read as 65–94 mm blank bands by the fill measure): a 0.9 pt solid ring frame.
13. **Dropped pictures.** The four `dropped_run4` entries were reported as "unplaced"; the render now reports them apart and fails if one prints. All 141 live ids are placed with their items (checked: every exercise picture sits in the item its anchor names; the vocabulary thumbnails in their rows).
14. **Manifest slot fields.** `slot_mm` / `slot_px` / `slot_note` now match this render: Book 1 set for `b1_u01_activity`, `b1_u03_activity`, `b1_u04_ext_reading`, `b1_u05_culture_panda`, `b1_u07_activity`, `b1_u07_culture`, `b1_u08_culture` (new or changed), kept for the three cut openers and `b1_u04_culture`, cleared for `b1_u05_ext_reading`, `b1_u06_ext_reading`; Book 4 set for `b4_u02_culture`, `b4_u03_culture`, `b4_u07_culture`, kept for `b4_u01_opener`, `b4_u02_ext_reading`, cleared for `b4_u07_ext_reading`. Only slot fields changed (checked field by field). Both PROMPT_PACKAGE files give the same sets (size column and the "one size up" notes). Which insets are enlarged changes from render to render, so the packages still advise making every inset at least 1039 × 780 px.

## Pages and points a reviewer may still raise (no change made)

- B1 front matter p7 (instruction characters) ends half way; unchanged from the signed render.
- B1 U4 item 7 and other three-card strips stand at the left of a full-width item (the strip, 82 mm, is wider than a half column's body).
- B1 U3 item 7 and U7 item 7: the grid beside the picture is 5 boxes a row against 12 below it (item 5 above).
- Book 1 grew by two pages (U1 and U7 one each) as the side pictures and the glossary clear changed the flow.

## Content changes I would want (none is needed for the contract; each would remove a 30–60 mm page)

- B1 U8 item 2 (two pictures, 170 mm, behind p119 41.7 mm): split into two items (photos with the place names; then the map), or drop one picture, so the first part can come up.
- B1 U2 item 1 and U7 item 5 (180 × 80 mm pictures behind p26 and p103): a `scene` (88 × 66 mm) picture in place of `wide` would let each item sit beside its tiles and come up.
- B1 U1: the activity (95 mm, behind p16 48.7 mm) or the item 12 model a few lines shorter.

None of these is required: every page left is within the run-lead acceptance rule.
