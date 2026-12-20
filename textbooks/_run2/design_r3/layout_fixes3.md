# Layout fixes 3 · engine changes for layout review 3

Layout engineer, layout round 3 fix round 3, 20 Dec 2026 (Opus 5.5). Answers `layout_review3.md` / `.jsonl` (25 findings: 1 L-A, 19 L-B, 6 L-C). All changes in `textbooks/design/render_design.py`; `DESIGN_SYSTEM.md` (now v2.3: new §0c, §4.2 steps 2, 5, 6, 7, §4.2b back matter, §5.2 icon table, §5.3 key mark, §8 culture and 拓展 rows, §9 resized slots), `README.md`, both `PROMPT_PACKAGE.md` files and both `illustrations/manifest.json` files updated. No content file changed; `images/` hold only `.gitkeep`; no git. This is the changer's own check, not a sign-off.

## Renders

- `book1/book1_design.pdf` **143 pages** (review 3: 145): front 7 · units **14, 16, 15, 15, 16, 16, 16, 18** · back 10.
- `book4/book4_design.pdf` **150 pages** (same): front 5 · units **15, 16, 16, 17, 17, 17, 17, 18** · back 12.
- Full planner renders of both books, then `--from-plan` renders (a new flag: HTML and PDF from the saved plan, no planner run) after a label fix (an enlarged inset's slot read 1039 × 779 px; it now takes the scene class's own 1039 × 780).
- HTML idempotent: `--html-only` twice gives byte-identical HTML, identical to the `--from-plan` render (both books).
- Render checks (both): Kaiti scan 0 outside Kai or headings; inline answer boxes over text 0 (B1 49, B4 32); lines past the margin none; sideways overflow none; cards tallest 82.0 / 65.5 mm (limits 82 / 75). Headings with under 20 mm below them at a page foot: B1 p66 and p82 读后 (header plus its first row of two questions, 11.6 mm: L3's first unit, as review 2 accepted for p84), B4 p32 这一课我会 (17.8 mm, unchanged).
- Ruby check prints CHECK FAILS: 10 boundary spaces over 1.5 mm, widest 2.32 mm. These are the same accepted kind (runs of one-character words: 听一听，指一指 in four units, 排一排 in three, 给王老师, 春节是中国…); the old engine gives the same 11 with this plan, so it is not new. Three of them are 1.503 mm.
- Looked at by eye: contact sheets of every flagged page at 60 dpi, and B1 pp. 5, 6, 18–22, 27, 28, 34, 59–62, 67, 74, 76, 79, 90, 107, 117, 123, 126, 130, 134–137; B4 pp. 5, 6, 35–37, 77, 119, 120, 128, 137, 138, 141.

## Every finding

| Book | Page (review 3) | Code | Sev | Now |
|---|---|---|---|---|
| 1 | 68–69 | L1 | L-A | Fixed. The 拓展写作 task, its frame and the first 2 grid rows (Book 4: 3) are one keep unit (`.wkeep`, never breaks); `u{n}-wrows` is now the grid's total rows, capped at 10 (Book 4 14) wherever they lie; the planner adds rows only on the unit's last page, where that unit ends, and only as many as fit (and takes them back if they ever run over). U4 now ends on p67: task, frame and 10 rows, 78 % full. No page of bare grid in either book. |
| 1 | 67 | L3 | L-B | Fixed by the keep unit: the task and frame never end a page without their grid (U4 task now at the head of p67's grid). |
| 1 | 21 | L1 | L-B | Fixed: U1 p21 is the reading's tail, 读后, then the task with 10 rows (unit last page, 24 mm foot). No bare-grid page. U1 stays 14 pages (the reading's tail fills p21). |
| 4 | 35–36 | L3 | L-B | Fixed: p35 ends the reading (its inset now one size up, 13.5 mm foot); p36 opens with the task and frame, then 14 rows (unit last page, 66 % full). Instruction, frame and grid together. |
| 4 | 119–120 | L3 | L-B | Fixed the same way: p119 full (inset one size up, 18 mm foot); p120 task + frame + 14 rows (unit last page, 70 % full). |
| 1 | 62 | L1 | L-B | Fixed: hidden slack now counted; justification capped at 8 mm a gap (B4 6), spread over all gaps; levers first. This page (U4 items 12–15, still p62) now has a 6.8 mm foot and no band over 16 mm. The 2-rows-a-sentence lever (`grow-x` for 造句/排一排/读后回答 grids) exists and was used where needed (B1 U7 item 8); here the page reflowed (glossary, match pitch) and needed no growth. |
| 1 | 27 | L13 | L-B | Band gone (justification ≤ 8 mm). Total white unchanged (about 52 mm): the next item (U2 item 1, listen-and-point with a 180 × 80 mm picture, about 105 mm) cannot break and does not fit; the culture picture is already scene size, so no lever is left. Now shows as a 44 mm foot. Listed below. |
| 1 | 76 | L13 | L-B | Now p74. Culture inset `b1_u05_culture_panda` printed one size up (88 × 66 mm); band gone. 43.6 mm foot remains: U5 item 2 (three icon options, cannot break) does not fit. Listed below. |
| 1 | 81 | L13 | L-B | Fixed: now p79, activity inset one size up; foot 21.6 mm, no band. |
| 1 | 92 | L13 | L-B | Fixed: now p90/91 region. Old p92 content (U6 culture + 练习) reflowed; the page carrying the U6 exercises 1–3 (p90) keeps a 45 mm foot: the 连一连 item 4 (9 pairs, about 75 mm) does not fit, and the half-width try beside item 3 was taken back (the row did not fit either). Listed below. |
| 1 | 119 | L13 | L-B | Fixed: now p117; the 诵读 panel comes up onto the review page; 30.5 mm foot (the card block that follows cannot start), no band. |
| 1 | 131 | L13 | L-B | Fixed: now p129, 11.4 mm foot, no band. |
| 1 | 59 | L1 | L-B | Fixed with the reviewer's exact fix: the 文化 glossary goes in three columns when it has 8 or more entries (U4: 9 → 3 rows), and Book 1 连一连 rows are 6.2 mm (measured: 17.55 pt pitch on p59; line-height 1.0). Item 4 (连一连) now sits whole on p59 at full width; foot 9.3 mm. Nothing for John to accept. |
| 4 | 77 | L1 | L-B | Fixed with the reviewer's fix: the planner tries a full-width 连一连 that does not fit at half width beside the item before it (`pair-x5-1`); its columns are fitted (left column to its words, 12 mm gap) so every meaning takes one line. Item 1 and the 连一连 now share a row on p77; foot 24.5 mm. |
| 1 | 22 | L18 | L-B | Fixed: the placeholder says "slot 2551 × 1122 px · opener · cropped from 2551 × 1417: keep figures in the central band" (U2, U3, U6); `object-position: 50% 50%` explicit; manifest `slot_mm` [216, 95], `slot_px` [2551, 1122], `slot_note`; PROMPT_PACKAGE §5 tells John to compose every opener for 2551 × 1417 with all figures inside the central 2551 × 1122 band, and §10 rows show the slot. The render prints the resized slots and warns when a manifest is out of date (it is in sync now). |
| 4 | 6 | L18 | L-B | Fixed the same way: U1 opener slot 2551 × 1039 px (216 × 88 mm); PROMPT_PACKAGE: central 2551 × 1039 band for all eight openers. |
| 1 | 5 | L9 | L-B | Fixed: 这一课我会 has a tick-box icon (a rounded square with a tick) on its tab and in the key row; the star is the must-know key row only. |
| 4 | 4 | L9 | L-B | Fixed the same way (key on p5). |
| 4 | 128 | L2 | L-B | Fixed: a 连一连 whose meanings would wrap in a half column (even with fitted columns) is wide; U8 item 2 is full width, one line a meaning; foot 27 mm. |
| 1 | 137 | L15 | L-B | Fixed: back-review blocks carry the same start/end markers as unit blocks, and back pages show the label on their inside corner: B1 p135 ▍诵读（续） Read Aloud, continued; p136 ▍词语（续） Words, continued. |
| 4 | 141 (cited as B4 p141 in the B1 line) | L15 | L-B | Fixed: B4 p141 ▍词语（续） Words, continued. |
| 1 | 37 | L1 | L-C | Kept the cap (accepted). Unit last pages 65–82 % full. Done the optional part: Book 1 grids now print 写不完的，写在练习本上。 Finish in your exercise book if you need more room. Decision: it fits Book 1's system as Book 1's other notes do (an English note line with the Chinese quoted in Kai, like "Everyone must use both: 它会… and 它爱吃…"); it is a direction about where to write, not learner text to read aloud, so it carries no ruby. |
| 1 | 124 | L10 | L-C | Accepted, no change (see the ruby line above). |
| 1 | 60 | L19 | L-C | Accepted, no change. |
| 4 | 142 | L16 | L-C | Accepted, no change. |
| 1 | 1 | L17 | L-C | Production faces at print, no change. |

## Page counts per unit

| Book | Front | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | Back | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7 | 14 | 16 | 15 | 15 | 16 | 16 | 16 | 18 | 10 | 143 |
| 4 | 5 | 15 | 16 | 16 | 17 | 17 | 17 | 17 | 18 | 12 | 150 |

## White scan (whole book, ink, 60 dpi)

Foot blank plus every full-width white band inside the text block. **No page in either book has an internal white band of 16 mm or more** (review 3 found 20–31 mm bands on eight Book 1 pages and one Book 4 page). Justification is now at most 8 mm (B1) / 6 mm (B4) a gap, spread over all gaps. Pages over about 30 mm of white in total, unit last pages apart:

| Book | Page | White | Why it stays |
|---|---|---|---|
| 1 | 27 | 44 mm foot (+8 mm justification) | U2 culture box ends the page; the next item (U2 item 1: listen-and-point with its 180 × 80 mm picture and name tiles, about 105 mm, cannot break) does not fit; the culture picture is already a scene, no grid or box to grow. |
| 1 | 28 | 40 mm (+16) | U2 items 1–3; the 连一连 item 4 (9 pairs at full width, about 75 mm) does not fit; the half-width try beside item 3 was made and taken back (the row is taller than the space). |
| 1 | 74 | 44 mm (+8) | U5 culture box (inset already one size up) and item 1 (picture-card strip); item 2 (three icon options, about 70 mm, cannot break) does not fit. |
| 1 | 90 | 45 mm (+16) | U6 items 1–3; the 连一连 item 4 (9 pairs, about 75 mm): same as p28, half-width try taken back. |
| 1 | 117 | 31 mm (+8) | U8 review and 诵读; the card block cannot start (one card row is about 80 mm). |
| 1 | 123 | 36 mm (+8) | U8 culture box and item 1 (picture-card strip); item 2 does not fit. |
| 4 | 37 | 31 mm (+6) | U3 opener page: the 诵读 panel cannot start (opener cut tried and taken back). |
| 4 | 66 | 31 mm (+24 spread over 4 gaps) | U4 take-home and I-can end the page; the 拓展 card block cannot start. |
| 4 | 137 | 66 mm | U8 拓展阅读 and 读后 end the page; the writing task with its frame and first 3 rows (one keep unit, about 75 mm: a 4-line task, 3 lines of English, a 2-line frame) does not fit, and the reading has no inset to enlarge. The task, frame and 14 rows fill p138 (unit last page, 73 % full). The only further lever would be 2 rows in the Book 4 keep unit instead of the reviewer's 3. |

Pages whose foot is under 30 mm but whose foot plus spread justification is 30–53 mm (no band over 16 mm, so no gap reads as a hole): B1 pp. 18, 34, 61, 76, 107, 126, 130; B4 pp. 21, 32, 82, 83, 100. Each is a page before a block or item that cannot start (take-home table, I-can, a card block, an unbreakable item).

Unit last pages (by rule): B1 p21 (24 mm), p37 (93 mm, 65 %), p52, p67 (58 mm, 78 %), p83 (62 mm, 76 %), p99 (48 mm, 82 %), p133 (75 mm, 72 %); B4 p20 (46 mm, 83 %), p36 (92 mm, 66 %), p52 (92 mm, 66 %), p120 (81 mm, 70 %), p138 (72 mm, 73 %). Each ends on its grid at the cap. Front/back matter as before (B1 p6 end of the key section; B4 p5 before the contents; B4 p141 before 这一课我会).

## Manifest ids whose printed slot changed (for the Gemini sheet pack)

Recorded in both manifests as `slot_mm`, `slot_px`, `slot_note` (the `size` field stays the composition size), in both PROMPT_PACKAGE.md §5 (new bullets) and in the §10 rows.

Cropped openers (compose at the full size, keep figures in the central band):
- `b1_u02_opener`, `b1_u03_opener`, `b1_u06_opener`: slot 216 × 95 mm, 2551 × 1122 px (from 2551 × 1417)
- `b4_u01_opener`: slot 216 × 88 mm, 2551 × 1039 px (from 2551 × 1276)

Insets printed one size up (same 4:3, generate at least 1039 × 780 px instead of 673 × 508):
- `b1_u04_activity`, `b1_u05_activity`, `b1_u05_culture_panda`
- `b4_u02_ext_reading`, `b4_u07_ext_reading`

The Gemini sheets keep their panel shapes (4:3 and 9:5 unchanged); only the opener composition note and the five insets' minimum pixel size change. These are planner decisions: if a later render changes them, the render prints "manifest slot_px out of date" with the ids.

## Engine changes (for the reviewer)

- `b_extension()` / `wgrid()`: 拓展写作 = `.wkeep` (task, frame, first 2/3 rows, never breaks) + extra rows + closing line (both books). `plan_unit()` step 7: total rows capped, growth only on the last page, taken back if it runs over.
- `plan_unit()` step 5: levers from the last item up (paragraph grid +4 rows, answer grids +1 row a sentence via `answer_boxes(…, more)`, drawing box +60 mm); then an inset wholly on the page one size up (`big-<id>`, ≥ 34 mm free; kept only if everything that ended on the page still does, else `-1`).
- Step 6: justification ≤ `VJ_CAP` (8 / 6 mm) a gap, spread over every gap that ends on the page, never after an item inside a two-item row; foot target 12 mm.
- Step 2: `pair-x{n}-{prev}` for a full-width 连一连 that does not fit; `match_geom()` decides half-width geometry; `item_is_wide()` sends a match with wrapping meanings full width.
- `b_culture()`: three glossary columns at 8+ entries (Book 1); CSS `match_lh` 1.0 in Book 1.
- `fig()`: inset ids (`f-<id>`), slot labels for cut and enlarged slots, `RESIZED`; `slot_px()`; render prints resized slots and checks the manifest.
- Back matter: `cstart`/`cend` markers and the continued label on `@page back`.
- `fill_report()`: white in total (foot + justification) per page. `--from-plan` flag.
- Icons: `tickbox` for 这一课我会 (`HEAD`, `CONV_ICON`).
