# Layout review r4 · Books 1 and 4 after the content upgrade

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the layout engineer (`layout_fixes_r4.md`). I made no repo edits and ran no git. Model: Opus 5.5. Date: 21 Dec 2026.
Reviewed: `textbooks/design/book1/book1_design.pdf` (138 pp, 20 Dec 23:48) and `book4/book4_design.pdf` (154 pp, 23:52), with their HTML. There is no git metadata in this tree.

**Verdict: NOT SIGNED.** 2 systemic L-A (12 finding lines on 14 pages: B1 pp. 1, 2, 27, 56, 57, 59, 73, 74, 103, 104, 120, 122; B4 pp. 1, 2). 22 L-B, all inside the run-lead acceptance rule. 6 L-C.

## Method

- Every page of both books at 40 dpi, read as 38 contact sheets of eight. 30 pages again at 100 dpi or 55–60 dpi (B1 1, 13, 16, 26, 27, 43, 44, 62, 64, 65, 73, 74, 89, 103, 104, 106, 111, 113, 119, 125; B4 1, 12, 47, 48, 133, 134, 145, 146).
- The contract's fill script (ink, text block 19–284.3 mm). It reported foot white, white bands of 12 mm or more, and last ink per column.
- A new right/left ink-edge scan per page, which found the overflow in A2.
- A tint scan at the foot and head of every page (20 boxes reach a page foot). Foot/head crops of 12 breaks: every box closes with its rule and radius and reopens under a ▍…（续） head.
- `pdftotext` on all pages for VCAA/VCE/curriculum words, `（（`, arrows and chips, and a check that no page ends on a block head. `pdffonts`. The dropped picture ids are not printed (0 of 4). The render logs (`lr4tools/full1.log`, `full4.log`) show ruby widest at 1.11 mm and 0 text lines over pictures.

## L-A (block publication)

**A1 · Curriculum wording on the cover and imprint (both books).** This breaks John's rule that a student book shows no VCAA codes and no curriculum explanation.
- B1 p1 (cover band): "Aligned to and exceeding VCAA Foundation–Level 2 / F–10 Sequence v2.0". The p2 imprint Years row repeats it.
- B4 p1: "Aligned to VCAA Levels 9 & 10 · F–10 Sequence v2.0 / 读写作业 includes VCE-style preparation". p2 repeats it.

Source: the `align` strings in `render_design.py` BOOKS (lines 55–67, all four books). Fix: drop the alignment line and keep the year range only. The claim belongs in the teacher book. No other page carries VCAA, VC2 codes, VCE, achievement, elaboration or key skill/knowledge in that sense. The only hits are 功 "achievement; merit", the CSS class `vc2`, and culture text about exams.

**A2 · Book 1 wide exercise pictures overflow the text block (10 pages).**
- `fig.ex-wide` (180 × 80 mm) sits inside the item body, which is indented about 9.5 mm under the number circle.
- The frame therefore ends 9.6 mm past the text block: 208.6 mm on rectos against 199.0, and 204.1 mm on versos against 195.2.
- It runs past the running-head rule, the item separators and the tile row beneath it. On rectos it is 4.4 mm from the trim.
- Pages: 27 (u02_ex01), 56, 57, 59, 73, 74, 103, 104, 120, 122.
- Book 4 has no such figure. The engineer's "overflow sideways: none" did not catch this.

Fix:
1. Make every `ex-wide` figure fit the body width, about 170.5 × 76 mm at the same ratio, or hang it from the text-block edge.
2. Sync `slot_mm`/`slot_px` and both PROMPT_PACKAGEs.
3. Re-render, then re-measure the B1 L-B pages, because the flow will move.

## L-B: all accepted under the run-lead rule

Each page below meets all four conditions:
- the white sits at a block or item boundary;
- the next unit cannot split;
- the page has no internal white band of 16 mm or more (the widest is 14.6 mm);
- the levers were tried or do not apply.

| Book 1 | mm | | Book 4 | mm |
|---|---|---|---|---|
| p16 activity next | 51.0 | | p21 opener/review, 诵读 next* | 30.7 |
| p26 item 1 wide picture next | 44.7 | | p27 练习 item 1 | 32.6 |
| p27 连一连 | 35.8 | | p37 opener/review, 诵读 next | 32.6 |
| p43 picture-beside row | 54.2 | | p67 拓展 opens | 30.7 |
| p62 拓展 opens | 30.1 | | p99 framed speaking model | 45.3 |
| p64 拓展写作 to last page | 44.7 | | p113 练习 item 1 | 33.3 |
| p73 listen_answer | 40.9 | | p118 item 12 head + grid | 37.1 |
| p103 item 5 wide picture | 56.1 | | p121 拓展 opens | 32.6 |
| p106 sub-item + 2-row grid | 30.1 | | p133 sub-item (2) + grid* | 38.4 |
| p113 card row | 46.0 | | p134 item 5 (1) + grid* | 30.1 |
| p119 item 2, two pictures | 47.2 | | | |
| p125 拓展 opens | 46.0 | | | |

*The engineer's list does not include these pages: the box-tree measure puts them under 30 mm, but the ink measure puts them over. Their cause is the same kind and the rule holds. B1 pp. 26, 103 and 119 should be re-checked after the A2 fix.

Unit last pages are 63–85 % full: B1 35, 65, 111, 128; B4 36, 53. None is below half.

## New components (as asked)

- **Labelled text panels:** B4 U3 item 12 (pp. 47–48) and B1 U6 item 8 (p89). Panels never break, and labels are in Kai with no false bold. The cola card sits inside the drinks panel. Labels are small (L-C).
- **English questions with ruled lines:** B4 pp. 12, 31, 132. The lines are visible, 7 mm apart and kept with their question.
- **Open listening questions:** B4 p12 item 1 and p132 item 1. Answer lines and grids sit under each question.
- **Book 1 tone rows:** p13 item 2. It pairs with item 3, and rows (1)–(7) are in the series form.
- **Exercise picture placeholders:** these sit with their items. Side pictures (p44) are fine. Wide ones fail A2.
- Item heads keep number, tag and instruction on one line. No `（（`, no generated titles and no arrow chips appear. Fonts are embedded, with Kai for learner Chinese.

## L-C (advisory)

- B1 p27 item 2: ○① … ○⑧, a second circle form beside the item circle. Use plain numerals.
- B1 p44 (and U3/U7 item 7): a 5-box grid beside the picture and a 12-box grid below.
- Panel labels about 7 pt.
- Carried: front matter B1 pp. 3/6/7 and B4 p5 end short. B4 p145 (Book 4 Review checklist) has 39 mm white while one row (about 25 mm) goes to p146.

## Sign-off

Reviewer: publication-layout reviewer (independent). Model: Opus 5.5. Date: 21 Dec 2026. PDFs: book1_design.pdf (138 pp) and book4_design.pdf (154 pp), 20 Dec 23:48/23:52. Findings: `layout_review_r4.jsonl` (40 lines).

**NOT SIGNED: 12 L-A lines from 2 systemic causes (A1 curriculum wording, 4 pages; A2 B1 wide-picture overflow, 10 pages); 22 L-B, all within the acceptance rule; 6 L-C.**
