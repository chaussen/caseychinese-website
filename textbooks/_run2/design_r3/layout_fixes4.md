# Layout fixes 4 · engine changes for layout review 4

Layout engineer, layout round 3 fix round 4, 20 Dec 2026 (Opus 5.5). Answers `layout_review4.md` / `.jsonl` (22 findings: 2 L-A, 11 L-B, 9 L-C). Engine changes in `textbooks/design/render_design.py`; `DESIGN_SYSTEM.md` (now v2.4, new §0d, §4.2 steps 2 and 3, §8 review/exercise/characters/拓展 rows, §9 rules, §11 placeholders), `README.md` (render checks, new status), Book 4 `illustrations/manifest.json`, `illustrations/prompts.csv`, `PROMPT_PACKAGE.md`, `CHARACTERS.md`; Book 1 `illustrations/manifest.json` (slot fields) and `PROMPT_PACKAGE.md` (§5, §10 slot notes). No content file changed; `images/` hold only `.gitkeep`; no git. This is the changer's own check, not a sign-off.

## Renders

- `book1/book1_design.pdf` **143 pages**: front 7 · units **14, 16, 15, 15, 16, 16, 16, 18** · back 10 (unchanged count).
- `book4/book4_design.pdf` **150 pages**: front 5 · units **15, 16, 16, 17, 17, 17, 17, 18** · back 12 (unchanged count).
- Full planner renders of both books from the repo root; HTML idempotent: `--html-only` twice gives byte-identical HTML, identical to the full render's (both books).
- Render checks (both): Kaiti scan 0 outside Kai or headings; **doubled brackets 0** (new check, fails the render on any （（ or ））); inline answer boxes over text 0 (B1 49, B4 32); lines past the margin none; sideways overflow none; cards tallest 82.0 / 65.5 mm (limits 82 / 75). Headings with under 20 mm below them: B1 p66 读后 (11.6 mm, the accepted 2 + 1 split), B4 p32 这一课我会 (17.8 mm, unchanged). Ruby check still prints CHECK FAILS for the same 10 accepted boundary spaces (widest 2.32 mm).
- Looked at by eye (pdftoppm, 45–110 dpi): B1 pp. 14, 22, 27–29, 74, 75, 80–83, 90, 91, 97, 98, 116, 117, 123, 124, 134, 141–143; B4 pp. 102, 103, 130 (crops at 100 dpi), 136–139, 142.

## Every finding (review 4)

| Book | Page | Code | Sev | Now |
|---|---|---|---|---|
| 4 | 137 | L1 | L-A | Fixed as far as the picture reaches: new `b4_u08_ext_reading` (scene size, 88 × 66 mm, floated beside the reading from paragraph 2) lengthens the U8 reading; p137 now ends **32.5 mm** short (ink 31.7 mm), down from 67.5. The task's keep unit (task, English, frame, 3 rows, about 86 mm) still opens p138, the unit's last page (73 % full). **L-B for John** (a sub-section opening on the unit's last page, as the reviewer anticipated). |
| 4 | 130 | L21 | L-A | Fixed: a paren blank inside the stem's own （ ） or ( ) takes their place, so one pair prints; all four U8 item 8 stems read 。（　） (checked at 100 dpi). New render check fails on （（ / ）） anywhere in the printed text: 0 in both books. Content unchanged. |
| 1 | 28 | L1 | L-B | Rule added (pair the two narrow items above before pushing an unbreakable item, kept only if the item comes up). Tried on p28: items 2 and 3 paired, but the 9-pair 连一连 (about 80 mm) still did not fit the 66 mm then free, so the pairing was taken back. p28 now **36.6 mm** foot + 16 mm justification (ink 40.2), was 41.5. **For John.** |
| 1 | 74 | L1 | L-B | Fixed: U5 item 1's nine cards at 20.5 mm in rows of 5 + 4; item 2 (three icon options) now ends p74. |
| 1 | 90 | L1 | L-B | Fixed: U6 item 1's nine cards at 18.1 mm in one row (1 mm gaps); the 连一连 item 4 now ends p90. |
| 1 | 123 | L1 | L-B | Fixed: U8 item 1's ten cards at 20.5 mm in rows of 5 + 5; item 2 now ends p123. |
| 1 | 22, 38, 53–54, 68–69, 84, 100–101, 116–117 | L2 | L-B | Fixed: the last prompt of an odd count spans both columns (opener reviews and the book review); numbered 读后 lists exempt. |
| 1 | 14, 124 | L19 | L-B | Fixed: the 间隔号 binds to the word before it (no-break space before ·, ruby and plain text); p14 reads 他 · 她 · 我 · / 你 · 您, p124 春 · 节 · 年 · / 红 · 您. |
| 1 | 143 | L16 | L-B | Fixed: appendix tables keep their first two and last two rows together; the 部首 table now splits 6 + 2 (rows 7 and 8 together under the repeated header). |
| 1 | 27 | L1 | L-B | Accepted by the run lead; unchanged (44.7 mm, 文化 → 练习). |
| 1 | 117 | L1 | L-B | Accepted by the run lead (诵读 → 写一写). Now **45.6 mm** (was 31.4): the odd last review prompt now spans both columns, so the U8 review is shorter; the card block (80 mm rows) still cannot start. |
| 4 | 37 | L1 | L-B | Accepted by the run lead; 31.8 mm, unchanged. |
| 4 | 66 | L1 | L-B | Accepted by the run lead; 31.6 mm, unchanged. |
| 1 | 54, 101 | L5 | L-C | Tried "the 认一认 strip never above the first card": it left B1 p101 61.3 mm short (L-A), so it was taken back. After the reflow the strip leads only in U7 (p101); U4 now has it after the cards. Advisory, left. |
| 1 | 75 | L18 | L-C | Fixed: placeholder ids break only after an underscore (b1_u05_ / ex02_icon_ / cat) and are set small enough that the longest part fits a narrow slot (not under 3.6 pt); also cures the card ids (b1_u06_card_nood / les). |
| 1 | 74, 90, 123 (+) | L10 | L-C | Accepted; unchanged (10 spaces over 1.5 mm, widest 2.32). |
| 1 | 66–67, 82–83 | L3 | L-C | Accepted; p66 split unchanged; the U5 读后 now sits whole on p82. |
| 4 | 139 | L14 | L-C | Fixed: no running head on the first page of the book review or of the appendix (B4 p139, B1 p134; B1 p141, B4 appendix pages begin mid-page or with their own title). |
| 1 | 6–7 | L16 | L-C | Accepted; unchanged. |
| 1 | 37 | L1 | L-C | Accepted (carried): unit last pages 65–83 % full. |
| 1 | 1 | L17 | L-C | Production faces at print; unchanged. |
| 4 | 142 | L16 | L-C | Accepted; unchanged. |

## Page counts per unit

| Book | Front | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | Back | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7 | 14 | 16 | 15 | 15 | 16 | 16 | 16 | 18 | 10 | 143 |
| 4 | 5 | 15 | 16 | 16 | 17 | 17 | 17 | 17 | 18 | 12 | 150 |

## White scan (whole book, ink, 60 dpi, text block 19–284.3 mm)

**No page in either book has an internal white band of 16 mm or more** (widest: B1 14.4 mm, p27; B4 6.8 mm). Pages ending more than 30 mm short (ink; box-tree figure in brackets where the render reports it):

| Book | Page | Foot | Why |
|---|---|---|---|
| 1 | 3, 6, 7 | 31, 47, 155 | front matter (contents, key, 题目里的字), as before |
| 1 | 27 | 43.6 (44.7) | accepted: 文化 ends, 练习 opens p28 with a 105 mm item |
| 1 | 28 | 40.2 (36.6 + 16 justification) | mid-练习: the 9-pair 连一连 does not fit even with items 2 and 3 paired (tried, taken back). For John. |
| 1 | 80 | 30.9 (32.1 + 32 justification on the take-home rows) | U5 take-home ends the core unit; 拓展 opens p81 under its bar (the class of B4 p66) |
| 1 | 82 | 39.4 (40.1) | U5 radical corner, reading and 读后; the 拓展写作 keep unit (about 70 mm) opens p83, the unit's last page. Lever tried (the reading's enlarged inset back to its own size): not enough. For John. |
| 1 | 98 | 55.0 (56.0) | U6 the same: radical corner (74 mm), reading, 读后; the keep unit (about 70 mm) opens p99. With the inset at its own size 67 mm are free, about 3 mm short, so the inset stays enlarged. For John. |
| 1 | 117 | 44.4 (45.6) | accepted page (诵读 → 写一写), now longer white (shorter review) |
| 1 | 129 | 30.5 (31.5) | U8 I-can ends; the take-home table cannot start (1.5 mm over) |
| 1 | 37, 67, 83, 99, 133 | 93, 58, 78, 86, 75 | unit last pages (65, 78, 71, 68, 72 % full), each ending on its capped grid |
| 1 | 143 | 207 | the book's last page (totals) |
| 4 | 5 | 91 | front matter, before the contents, as before |
| 4 | 37 | 31.3 | accepted (opener page, 诵读 panel) |
| 4 | 66 | 30.5 | accepted (拓展 opens a fresh page) |
| 4 | 137 | 31.7 (32.5) | see A1 above; for John |
| 4 | 20, 36, 52, 120, 138 | 45, 91, 91, 80, 71 | unit last pages (83, 66, 66, 70, 73 % full) |
| 4 | 141, 150 | 38, 61 | back matter before 这一课我会 and the book's last page, as before |

The white moved, not grew, in U5 and U6: the mid-练习 holes of review 4 (p74 57 mm, p90 74.5 mm of white in all) are gone; the units still need 16 pages, and their slack now sits before the 拓展 section (p80) and the 拓展写作 sub-section (pp. 82, 98), the block boundaries where review 4 accepted white elsewhere. Pages whose foot is under 30 mm but whose foot plus spread justification is over 30 mm: B1 pp. 18, 34, 60, 64, 79, 107, 130; B4 pp. 21, 32, 82, 83, 100 (no gap over 8 / 6 mm).

## Manifest ids (for the Gemini sheet pack)

New (Book 4, batch C, both `placement: scene`, 88 × 66 mm, **1039 × 780 px**, 4:3, no recurring character, no reference sheet needed; style string, framing, no-text clause and negative prompt as the other Book 4 entries; `prompts.csv` regenerated from the manifest; PROMPT_PACKAGE §1, §4, §5, §9, §10 and answer exposure updated; `not_illustrated` and the narrator decision updated; CHARACTERS.md unnamed-narrator line extended):
- `b4_u06_ext_reading` (order 27): 我有两个名字, the grandfather says the name one character at a time; must not show any writing, the narrator's face, or a road, path, map, ship or sea (after-task 3).
- `b4_u08_ext_reading` (order 34): 我不敢的那一年, a child at the front of a primary classroom with one page, classmates listening and smiling; must not show the little brother or a bedtime story (after-task 2), a stage or lectern (the 课文), or Mingming and Xiaohong.
- Book 4 `order` renumbered from 27 on (`b4_u07_opener` 28 … `b4_u08_culture` 33); `count` 34.

Slots changed by this render (manifest `slot_mm` / `slot_px` / `slot_note` synced; the render's "manifest slot_px out of date" warning is clear for both books):
- Book 1 openers cut to 2551 × 1122 px: now `b1_u03_opener`, `b1_u04_opener`, `b1_u06_opener` (`b1_u04_opener` new; `b1_u02_opener` prints whole again).
- Book 1 insets one size up (1039 × 780 px): now `b1_u04_culture`, `b1_u05_ext_reading`, `b1_u06_ext_reading` (new); `b1_u04_activity`, `b1_u05_activity`, `b1_u05_culture_panda` back to 673 × 508. Because this set moves from render to render, Book 1 PROMPT_PACKAGE §5 now asks for every culture, activity and 拓展阅读 inset at 1039 × 780 px (Book 4's adds the same advice).
- Book 1 card strips printed smaller (art unchanged, 307 × 307 px): U5, U6, U8 item 1 (20.5, 18.1, 20.5 mm).
- Book 4 unchanged: `b4_u01_opener` cut; `b4_u02_ext_reading`, `b4_u07_ext_reading` one size up (slot notes reworded only).

## Engine changes (for the reviewer)

- `zh()` / `_in_brackets()`: a paren blank inside （＿＿） or (＿＿) replaces the brackets; `bracket_scan()` and the exit status.
- `zh()`: ' ·' → NBSP + '·' in plain text; in ruby text the · group joins the word before it.
- `say_table()`: an odd last prompt is one `td.sp2` with colspan 2.
- CSS: `table.apx tbody tr:first-child, tr:nth-last-child(2) { break-after: avoid }`; `@page :nth(1 of back)` without running heads; `.pcrow` rows for set-small strips; `.ph-id` no longer `break-all`.
- `fig(…, shrunk=True)`; ids break after underscores, fitted font size in narrow slots.
- Planner (`plan_unit()`): `repair-x…` (pair again; RPTRY check, -1 when it does not help); `pcs-x…` = [mm, rows, gap] (card strip set smaller by just enough, from the pushed item's measured height on the next page; PCTRY check, -1 when it does not help); `wfit-{n}` (a pushed 拓展写作 task takes back an enlarged inset on its page; WTRY check restores it when it does not help), then `cardfit-{n}-extension`. `page_facts()` now also returns each id's height on the page (`span`). `full_width()` and `b_exercises()` honour `repair-`.
- `card_strip_ids()`, `strip_options()`, constants `CARD_MM`, `CARD_GAP`, `CARD_FLOOR`.
