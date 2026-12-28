# Layout review 1 · Book 1 and Book 4, round-2 render

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the render's authors. Model: Opus 5.5. Date: 20 Dec 2026.
Reviewed: `textbooks/design/book1/book1_design.pdf` (150 pages) and `textbooks/design/book4/book4_design.pdf` (145 pages), as rendered at commit 8f00a21 (round 2), with John's seven screenshots (`review_shots_o16/`).

**Verdict: fail.** 108 L-A, 27 L-B, 8 L-C (143 findings: Book 1 61 / 17 / 6, Book 4 47 / 10 / 2). Nearly all of them come from nine engine-level causes; fixing those clears almost every page.

## Method

- Every page of both books rendered at 40 dpi and read as contact sheets of eight; about 40 pages re-rendered at 60–100 dpi for detail (B1 pp. 6, 8, 12, 13, 15, 16, 18–23, 34, 38, 44–45, 50, 63, 71, 116–117; B4 pp. 12, 13, 20, 31, 32, 34, 35 and the opener pairs).
- Page fill measured by script on every page (last ink above the folio zone, per page and per column); split boxes found by script (frame sides or tint touching the text-block foot/head), then confirmed by eye.
- Text checks with pdftotext (what was pushed to the next page) and the HTML (item titles, chips, ruby cells, Chinese inside English lines); fonts with pdffonts.

Measured page fill (text block 19–284 mm):

| | Pages | Mean fill | Pages over 60 mm blank | Under 70 % full |
|---|---|---|---|---|
| Book 1 | 150 | 88 % | 31 | 21 |
| Book 4 | 145 | 91 % | 22 | 8 |

## John's three points, answered

**1. Character cards: big, whole page, disconnected, don't spread well.** Confirmed. (a) Card rows are kept whole and card heights vary (Book 1 82–121 mm), so when the next row does not fit, the rest of the page stays empty: B1 p8 (88 mm blank), p24, p41, p57 (101 mm), p58, p90, p125 (104 mm); B4 p8, p22, p38, p119. (b) Cards on one page use two different anatomies: a horizontal trace strip across the foot (你, 我) or a 2×3 trace block under the stroke cell (好, 是), chosen per card by measurement, so a page of cards looks like a mixture rather than a set (B1 p8, p19). (c) Pages after the first have no header or continued cue, so a card page does not say what it belongs to. Fix: one card anatomy per book, fixed row heights, a whole number of rows per page, and the next block flowing into any space left; a continued header on every continuation page (L12, L1, L15).

**2. 拓展 boxes cut at page breaks.** Confirmed, and wider than 拓展. Every 拓展 panel in both books (16 of 16) runs over two or three pages inside one 1.5 pt ink frame that is cut at each page foot and restarts open-sided at the next head. The same happens to tinted boxes: the 复习 review box on every Book 1 opener from Unit 2 to Unit 8 (one or two lines spill overleaf), the 文化 culture box (B1 pp. 11, 44, 93, 129; B4 pp. 26, 41, 57, 73, 89, 123), the 活动 box (B1 p116) and the 这一课我会 box (6 times). 41 split-box findings in all. Fix: never frame a multi-page section; mark 拓展 with its section bar and a running marker instead. A box under half a page never breaks; a longer box closes at the foot and reopens with a top rule and 续 (L4).

**3. Numbering and headings.**
- *Do numbers always sit on the same line as headings?* No. Items without a title show the number circle alone on a line with the skill pill at the far margin and the instruction on the next line; items with a title show number + title (+ chips) on one line. Sub-item numbers (1) (2) often sit alone above the question's pinyin (B1 p45, B4 p12).
- *What if headings are too long?* There is no rule. Title, 拓展 badge, cross-reference chip and skill pill compete for one 88 mm line (B1 p15 item 14, p16 item 16).
- *What is the red 听一听?* It is not from the content. The renderer prints a default title for the exercise kind (`KIND_LABEL`) whenever the content gives none and the instruction does not start with the same words. Item 3's instruction starts 再听一遍, so it got 听一听. It repeats the 听说 tag and the instruction. Only some items get such a title: Book 1 41 of 144 items, Book 4 73 of 128. In Book 4 the fallback for `translate` prints literally as **说一说 / 读一读** on item 12 of every unit (8 times), which reads as an unfinished placeholder.
- *What does 'see question 2' mean?* It is the `follows` chip **← 第2题**: this item builds on item 2. The instruction already says so (再听一遍第二题), the left arrow reads as "go back a page", and it uses Arabic 2 while the instruction uses 二. In the take-home table the same chip is printed as a bare **← 3**, meaning "after day 3", which reads as "question 3". 29 chips in Book 1, 45 in Book 4.
- Further: the filled band-colour circle is used for five different levels (unit numbers in the contents, exercise items, activity steps, recite steps, back-matter rows), while 读后 questions use plain numerals; and the tags carry three weights (pale 听说, dark 读写, black 拓展) that look like a ranking, at opposite ends of the item head.
- Fix: one item head (number and instruction on one line, hanging indent; titles only from content; tags right after the number), one numbering style per level, no cross-reference chips, or one worded form (L6, L7, L8, L9).

## Systemic causes (each clears many pages)

| # | Cause in the engine | Codes | Pages it explains |
|---|---|---|---|
| S1 | Blocks and card rows are kept whole with tall keep-groups (take-home 70 mm, the 拓展 header kept with a full card row, recite and culture panels unbreakable), so a block that does not fit is pushed to the next page and the rest of the page stays blank. | L1 | 41 mid-unit pages, 39 of them with 60 mm or more blank (for example B1 pp. 8, 31, 34, 35, 40, 52, 57, 58, 63, 68, 96, 119, 125; B4 pp. 6, 7, 42, 74, 90, 101, 106, 118, 119) |
| S2 | Variable card heights and two card anatomies chosen per card by measurement. | L12, L1 | every Characters block; B1 pp. 8, 19, 24, 41, 57, 58, 69, 90, 125; B4 pp. 8, 22, 38, 119 |
| S3 | Frames and tints drawn on blocks that span pages (the 拓展 panel is one frame; boxes have no continued treatment). | L4 | 41 findings: all 16 拓展 panels, 7 B1 opener review boxes, 10 culture boxes, 6 I-can boxes, 1 activity box, 1 B4 review |
| S4 | Speaking + I-can laid out as a two-column grid: when 说一说 does not fit, 这一课我会 still starts in the right column beside an empty left column and continues overleaf next to 说一说. | L2, L5, L4 | B1 pp. 50/51, 66/67; B4 pp. 31/32, 47/48, 63/64, 112/113 |
| S5 | Exercise flow mixes column flow and row pairs and does not balance columns or pull a later narrow item into a gap. | L1, L2, L5 | B1 pp. 12, 13, 14, 30, 63, 96, 113, 115; B4 pp. 12, 42, 58, 61, 107, 110, 124, 125, 127 |
| S6 | Item titles generated from the exercise kind (`KIND_LABEL`), including a literal "说一说 / 读一读"; titles present on some items only. | L7, L21 | every exercise run; B4 item 12 of every unit |
| S7 | The item head is a float layout: number, optional title, badge and chips on one row, the skill pill floated to the far margin, the instruction below. No hanging indent; sub-item numbers on their own lines above ruby. | L6, L7 | every exercise item in both books |
| S8 | Cross-reference chips (`follows`) duplicate the instruction; take-home chips print a bare day number. | L8 | 29 + 45 chips |
| S9 | Per-character inline-table ruby: each character is as wide as its pinyin, so hanzi inside words are spaced apart. | L10, L19 | every Book 1 page with pinyin (33 % of 13,714 ruby cells are widened) |
| S10 | Tags: three visual weights, split positions, jargon ("Stream L"). | L9 | every exercise item, every take-home table |
| S11 | Chinese inside English lines set at the English size (8–9 pt Kai). | L11 | 199 English paragraphs in B1, 224 in B4 |
| S12 | Unit-final pages carry only the end of the 拓展 panel. | L1 | B1 pp. 21, 38, 54, 71, 104, 122, 140; B4 pp. 20, 35, 51 |

## Top ten systemic fixes, in priority order

1. **Remove frames from multi-page sections; give every box a break rule (S3).** 拓展 becomes an ink section bar plus a running marker (margin tab or running head "拓展 Going Further") on each of its pages, with its parts unframed. Tinted boxes under half a page never break; longer ones close at the foot and reopen with a top rule and 续. On openers, size the review box to fit under the opener band or start it overleaf.
2. **Fill pages: replace whole-block keeps with first-unit keeps (S1).** A header keeps only its first breakable unit (one card row, one item, one table row, three lines). Recite and culture panels may break between their parts. After pagination, if a page ends more than 30 mm short, pull up the next breakable unit or the next narrow item.
3. **One item head for every exercise (S7, S6).** Number circle in an 8 mm hanging column; instruction on the same first line; titles only from `label_zh` (never from `KIND_LABEL`, never "说一说 / 读一读"); within a unit all items titled or none; sub-item (1) on the first Chinese baseline.
4. **Fixed card anatomy and row heights (S2).** One trace layout per book; equal row heights; a whole number of rows per page (B1 three, B4 four); the recognise strip or the next block fills any space left; a continued header on card continuation pages.
5. **Keep side-by-side pairs together (S4).** Speaking and I-can are placed as a pair or not at all; if they do not fit side by side, they stack full width in content order. Never start a right column beside an empty left one.
6. **One exercise flow rule with balanced columns (S5).** Row pairs (left, right, next row), each row's items top-aligned; a narrow item that would stand alone takes the full width; wide items may break between sub-questions.
7. **Ruby by word, natural hanzi spacing (S9).** One ruby per word as content segments it, pinyin centred and allowed to condense or overhang before any space is added; added space only at word boundaries; English glosses on their own line.
8. **Drop cross-reference chips (S8).** The instruction already names the item. If John wants a visible link, use one worded form (见第2题 / 接第3天) with no arrow.
9. **One numbering style per level and one tag system (L6, S10).** The filled circle is for exercise items only; steps and 读后 questions use plain bold numerals; skill tags share one outlined shape right after the number; 拓展 has its own unfilled stair form; no "Stream L" on student pages.
10. **Readable Chinese in English lines and a planned unit end (S11, S12).** Chinese inside English at least one step larger than the English (B1 ≥ 10 pt, B4 ≥ 9 pt); a unit's last page at least half full, by re-balancing or a designed notes grid. Also fix the Book 4 contents spill (p5).

L-C items (fonts in the proof, imprint placement, contents page sizing, radical-corner sub-grid, answer-box tabs) can follow.

## Page-specific findings

The full list, with the rule for each, is in `layout_review1.jsonl`. By code:

#### L1 (52)

| Book | Page | Sev | Finding |
|---|---|---|---|
| B1 | 8 | L-A | 88 mm of the text block empty at the page foot. Characters block: four cards (你 好 我 是), then the next card row (叫 人) is pushed whole to p9. |
| B1 | 14 | L-A | 77 mm of the text block empty at the page foot. Exercises: item 11/13 pair pushed to p15 as a unit; the page ends after item 10. |
| B1 | 21 | L-A | Last page of U1: only the end of the 拓展 panel (读后 + writing grid), 138 mm empty below it. |
| B1 | 24 | L-A | 77 mm of the text block empty at the page foot. Characters block: card row pushed whole to p25. |
| B1 | 30 | L-A | 61 mm of the text block empty at the page foot. Exercises: item 11 pair pushed whole to p31. |
| B1 | 31 | L-A | 93 mm of the text block empty at the page foot. Exercises: item 15 (拓展 造句, full width) pushed to p32. |
| B1 | 34 | L-A | 85 mm of the text block empty at the page foot. Speaking + I-can row ends at about 200 mm; the 带回家 table is pushed whole to p35 (it keeps a 70 mm header group). |
| B1 | 35 | L-A | 82 mm of the text block empty at the page foot. Take-home table ends; the 拓展 panel is pushed whole to p36 because its header is kept with a full card row. |
| B1 | 38 | L-A | Last page of U2: only the end of the 拓展 panel (读后 + writing grid), 197 mm empty below it. |
| B1 | 40 | L-A | 104 mm of the text block empty at the page foot. Recite panel ends; the 写一写·认一认 header and first card row are pushed to p41. |
| B1 | 41 | L-A | 72 mm of the text block empty at the page foot. Card row pushed whole to p42. |
| B1 | 52 | L-A | 85 mm of the text block empty at the page foot. Take-home ends; the 拓展 panel is pushed to p53. |
| B1 | 54 | L-B | Last page of U3: only the end of the 拓展 panel (读后 + writing grid), 74 mm empty below it. |
| B1 | 57 | L-A | 101 mm of the text block empty at the page foot. Card row (目) pushed whole to p58: 101 mm empty. |
| B1 | 58 | L-A | 85 mm of the text block empty at the page foot. Card row (足) pushed whole to p59: 85 mm empty. |
| B1 | 63 | L-A | 93 mm of the text block empty at the page foot. Exercises: item 10 (看拼音写汉字, full width) pushed to p64; also item 8 sits alone in the left half with the right column empty. |
| B1 | 68 | L-A | 98 mm of the text block empty at the page foot. Take-home ends; 拓展 panel pushed to p69. |
| B1 | 71 | L-A | Last page of U4: only the end of the 拓展 panel (读后 + writing grid), 149 mm empty below it. |
| B1 | 76 | L-A | 64 mm of the text block empty at the page foot. Vocabulary ends; 课文 block pushed whole to p77. |
| B1 | 90 | L-A | 64 mm of the text block empty at the page foot. Card row (果) pushed whole to p91. |
| B1 | 96 | L-A | 104 mm of the text block empty at the page foot. Exercises: items 11/12 pair pushed whole to p97: 104 mm empty. |
| B1 | 101 | L-A | 69 mm of the text block empty at the page foot. Take-home ends; 拓展 panel pushed to p102. |
| B1 | 104 | L-A | Last page of U6: only the end of the 拓展 panel (读后 + writing grid), 149 mm empty below it. |
| B1 | 113 | L-A | 61 mm of the text block empty at the page foot. Exercises: items 11/12 pair pushed whole to p114. |
| B1 | 115 | L-A | 64 mm of the text block empty at the page foot. Exercises: item 17 (拓展 画一画) pushed whole to p116. |
| B1 | 119 | L-A | 136 mm of the text block empty at the page foot. Take-home table ends at mid-page; 拓展 panel pushed to p120: 136 mm empty. |
| B1 | 122 | L-A | Last page of U7: only the end of the 拓展 panel (读后 + writing grid), 146 mm empty below it. |
| B1 | 125 | L-A | 104 mm of the text block empty at the page foot. Card row pushed whole to p126: 104 mm empty. |
| B1 | 140 | L-B | Last page of U8: only the end of the 拓展 panel (读后 + writing grid), 88 mm empty below it. |
| B4 | 5 | L-A | Contents spill: three contents rows (units 6–8) alone on a page, 202 mm empty. The contents starts at the foot of p4 under the how-to and instruction-character tables. |
| B4 | 6 | L-A | 66 mm of the text block empty at the page foot. Unit opener: review ends at about 190 mm; the 诵读 panel is pushed whole to p7. |
| B4 | 7 | L-A | 66 mm of the text block empty at the page foot. Recite ends; first card row pushed to p8. |
| B4 | 8 | L-A | 61 mm of the text block empty at the page foot. Card row pushed whole to p9. |
| B4 | 20 | L-A | Last page of U1: only the end of the 拓展 panel (读后 + writing grid), 138 mm empty below it. |
| B4 | 22 | L-A | 61 mm of the text block empty at the page foot. Card row pushed whole to p23. |
| B4 | 35 | L-B | Last page of U2: only the end of the 拓展 panel (读后 + writing grid), 74 mm empty below it. |
| B4 | 37 | L-A | 61 mm of the text block empty at the page foot. Recite ends; card header + row pushed to p38. |
| B4 | 38 | L-B | 59 mm of the text block empty at the page foot. Card row pushed whole to p39. |
| B4 | 42 | L-A | 125 mm of the text block empty at the page foot. Exercises: items 1-2 end; item 3 pair pushed whole to p43: 125 mm empty. |
| B4 | 51 | L-B | Last page of U3: only the end of the 拓展 panel (读后 + writing grid), 66 mm empty below it. |
| B4 | 58 | L-A | 66 mm of the text block empty at the page foot. Exercises: item 3 pushed whole to p59. |
| B4 | 61 | L-A | 66 mm of the text block empty at the page foot. Exercises: item 12 pushed whole to p62. |
| B4 | 74 | L-A | 98 mm of the text block empty at the page foot. Exercises: item 2 pushed whole to p75: 98 mm empty. |
| B4 | 90 | L-A | 80 mm of the text block empty at the page foot. Exercises: item 3 pushed whole to p91. |
| B4 | 101 | L-A | 85 mm of the text block empty at the page foot. Recite ends; card header + first row pushed to p102. |
| B4 | 105 | L-A | 72 mm of the text block empty at the page foot. 课文 读后 ends; 文化 box pushed whole to p106. |
| B4 | 106 | L-A | 85 mm of the text block empty at the page foot. Culture box ends; 练习 header + item 1 pushed to p107. |
| B4 | 110 | L-A | 77 mm of the text block empty at the page foot. Exercises: item 14 pushed whole to p111. |
| B4 | 118 | L-A | 80 mm of the text block empty at the page foot. Recite ends; card header + row pushed to p119. |
| B4 | 119 | L-A | 93 mm of the text block empty at the page foot. Card row pushed whole to p120. |
| B4 | 125 | L-B | 56 mm of the text block empty at the page foot. Exercises: item 7 pushed whole to p126. |
| B4 | 127 | L-A | 66 mm of the text block empty at the page foot. Exercises: item 12 pushed whole to p128. |

#### L2 (12)

| Book | Page | Sev | Finding |
|---|---|---|---|
| B1 | 12 | L-B | Exercises 2–4: left column (items 2, 3) ends at 265 mm, right column (item 4) at 233 mm; the page reads as two unrelated columns, not a sequence. |
| B1 | 13 | L-A | Exercises 5–8: item 5 in the left column ends at about 120 mm, item 6 and 7 stack in the right column to 230 mm; the left column has about 90 mm of blank beside item 7. |
| B1 | 50 | L-A | 这一课我会 sits in the right column at the page foot with the left column empty (说一说 has gone to p51). |
| B1 | 63 | L-B | Item 8 sits alone in the left half-column at the top; the right column beside it is empty. |
| B1 | 66 | L-A | Same as p50: 这一课我会 starts in the right column, left column empty; 说一说 is on p67. |
| B4 | 12 | L-B | Exercise columns unbalanced: the left column runs to the foot (fill-blank / choose list), the right column (连一连) stops at about 60% of the page; the right column has 80–100 mm blank. |
| B4 | 31 | L-A | 这一课我会 starts in the right column at the foot with the left column empty; 说一说 follows on p32. |
| B4 | 47 | L-A | Same pattern: I-can in the right column, left empty, speaking overleaf on p48. |
| B4 | 63 | L-A | Same pattern: I-can right column, left empty, speaking overleaf on p64. |
| B4 | 107 | L-B | Exercise columns unbalanced: the left column runs to the foot (fill-blank / choose list), the right column (连一连) stops at about 60% of the page; the right column has 80–100 mm blank. |
| B4 | 112 | L-A | Same pattern: I-can right column, left empty, speaking overleaf on p113. |
| B4 | 124 | L-B | Exercise columns unbalanced: the left column runs to the foot (fill-blank / choose list), the right column (连一连) stops at about 60% of the page; the right column has 80–100 mm blank. |

#### L4 (41)

| Book | Page | Sev | Finding |
|---|---|---|---|
| B1 | 11 | L-A | 文化 culture box breaks across pp. 11–12: the tint and side rule run off the page foot with no closing edge and resume at the head of p12 with no top edge or continued cue. |
| B1 | 19 | L-A | 拓展 panel runs pp. 19–21: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B1 | 22 | L-A | 复习 review box (on the U2 opener) breaks across pp. 22–23: the tint and side rule run off the page foot with no closing edge and resume at the head of p23 with no top edge or continued cue. |
| B1 | 36 | L-A | 拓展 panel runs pp. 36–38: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B1 | 39 | L-A | 复习 review box (U3 opener) breaks across pp. 39–40: the tint and side rule run off the page foot with no closing edge and resume at the head of p40 with no top edge or continued cue. |
| B1 | 44 | L-A | 文化 culture box breaks across pp. 44–45: the tint and side rule run off the page foot with no closing edge and resume at the head of p45 with no top edge or continued cue. |
| B1 | 50 | L-A | 这一课我会 tint box breaks across pp. 50–51: the tint and side rule run off the page foot with no closing edge and resume at the head of p51 with no top edge or continued cue. |
| B1 | 53 | L-A | 拓展 panel runs pp. 53–54: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B1 | 55 | L-A | 复习 review box (U4 opener) breaks across pp. 55–56: the tint and side rule run off the page foot with no closing edge and resume at the head of p56 with no top edge or continued cue. |
| B1 | 66 | L-A | 这一课我会 tint box breaks across pp. 66–67: the tint and side rule run off the page foot with no closing edge and resume at the head of p67 with no top edge or continued cue. |
| B1 | 69 | L-A | 拓展 panel runs pp. 69–71: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B1 | 72 | L-A | 复习 review box (U5 opener) breaks across pp. 72–73: the tint and side rule run off the page foot with no closing edge and resume at the head of p73 with no top edge or continued cue. |
| B1 | 86 | L-A | 拓展 panel runs pp. 86–87: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B1 | 88 | L-A | 复习 review box (U6 opener) breaks across pp. 88–89: the tint and side rule run off the page foot with no closing edge and resume at the head of p89 with no top edge or continued cue. |
| B1 | 93 | L-A | 文化 culture box breaks across pp. 93–94: the tint and side rule run off the page foot with no closing edge and resume at the head of p94 with no top edge or continued cue. |
| B1 | 102 | L-A | 拓展 panel runs pp. 102–104: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B1 | 105 | L-A | 复习 review box (U7 opener) breaks across pp. 105–106: the tint and side rule run off the page foot with no closing edge and resume at the head of p106 with no top edge or continued cue. |
| B1 | 116 | L-A | 活动 activity box breaks across pp. 116–117: the tint and side rule run off the page foot with no closing edge and resume at the head of p117 with no top edge or continued cue. |
| B1 | 120 | L-A | 拓展 panel runs pp. 120–122: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B1 | 123 | L-A | 复习 review box (U8 opener) breaks across pp. 123–124: the tint and side rule run off the page foot with no closing edge and resume at the head of p124 with no top edge or continued cue. |
| B1 | 129 | L-A | 文化 culture box breaks across pp. 129–130: the tint and side rule run off the page foot with no closing edge and resume at the head of p130 with no top edge or continued cue. |
| B1 | 138 | L-A | 拓展 panel runs pp. 138–140: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B4 | 18 | L-A | 拓展 panel runs pp. 18–20: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B4 | 26 | L-A | 文化 culture box breaks across pp. 26–27: the tint and side rule run off the page foot with no closing edge and resume at the head of p27 with no top edge or continued cue. |
| B4 | 31 | L-A | 这一课我会 tint box breaks across pp. 31–32: the tint and side rule run off the page foot with no closing edge and resume at the head of p32 with no top edge or continued cue. |
| B4 | 33 | L-A | 拓展 panel runs pp. 33–35: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B4 | 41 | L-A | 文化 culture box breaks across pp. 41–42: the tint and side rule run off the page foot with no closing edge and resume at the head of p42 with no top edge or continued cue. |
| B4 | 47 | L-A | 这一课我会 tint box breaks across pp. 47–48: the tint and side rule run off the page foot with no closing edge and resume at the head of p48 with no top edge or continued cue. |
| B4 | 49 | L-A | 拓展 panel runs pp. 49–51: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B4 | 57 | L-A | 文化 culture box breaks across pp. 57–58: the tint and side rule run off the page foot with no closing edge and resume at the head of p58 with no top edge or continued cue. |
| B4 | 63 | L-A | 这一课我会 tint box breaks across pp. 63–64: the tint and side rule run off the page foot with no closing edge and resume at the head of p64 with no top edge or continued cue. |
| B4 | 65 | L-A | 拓展 panel runs pp. 65–67: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B4 | 73 | L-A | 文化 culture box breaks across pp. 73–74: the tint and side rule run off the page foot with no closing edge and resume at the head of p74 with no top edge or continued cue. |
| B4 | 81 | L-A | 拓展 panel runs pp. 81–83: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B4 | 84 | L-A | 复习 review box (U6 opener), one line overleaf breaks across pp. 84–85: the tint and side rule run off the page foot with no closing edge and resume at the head of p85 with no top edge or continued cue. |
| B4 | 89 | L-A | 文化 culture box breaks across pp. 89–90: the tint and side rule run off the page foot with no closing edge and resume at the head of p90 with no top edge or continued cue. |
| B4 | 97 | L-A | 拓展 panel runs pp. 97–99: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B4 | 112 | L-A | 这一课我会 tint box breaks across pp. 112–113: the tint and side rule run off the page foot with no closing edge and resume at the head of p113 with no top edge or continued cue. |
| B4 | 114 | L-A | 拓展 panel runs pp. 114–116: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |
| B4 | 123 | L-A | 文化 culture box breaks across pp. 123–124: the tint and side rule run off the page foot with no closing edge and resume at the head of p124 with no top edge or continued cue. |
| B4 | 131 | L-A | 拓展 panel runs pp. 131–133: its 1.5 pt ink frame is cut at the foot of each page and starts again at the head of the next with open sides (no bottom rule, no top rule, no 'continued' cue), the 'poor HTML printing' look John reported. |

#### L5 (6)

| Book | Page | Sev | Finding |
|---|---|---|---|
| B1 | 51 | L-A | Reading order broken: 这一课我会 began on p50 (right column); 说一说, which comes before it in the unit, starts on p51 in the left column beside the I-can continuation. The reader meets I-can, then Speaking, then the rest of I-can. |
| B1 | 67 | L-A | Reading order broken: 这一课我会 began on p66 (right column); 说一说, which comes before it in the unit, starts on p67 in the left column beside the I-can continuation. The reader meets I-can, then Speaking, then the rest of I-can. |
| B4 | 32 | L-A | Reading order broken: 这一课我会 began on p31 (right column); 说一说, which comes before it in the unit, starts on p32 in the left column beside the I-can continuation. The reader meets I-can, then Speaking, then the rest of I-can. |
| B4 | 48 | L-A | Reading order broken: 这一课我会 began on p47 (right column); 说一说, which comes before it in the unit, starts on p48 in the left column beside the I-can continuation. The reader meets I-can, then Speaking, then the rest of I-can. |
| B4 | 64 | L-A | Reading order broken: 这一课我会 began on p63 (right column); 说一说, which comes before it in the unit, starts on p64 in the left column beside the I-can continuation. The reader meets I-can, then Speaking, then the rest of I-can. |
| B4 | 113 | L-A | Reading order broken: 这一课我会 began on p112 (right column); 说一说, which comes before it in the unit, starts on p113 in the left column beside the I-can continuation. The reader meets I-can, then Speaking, then the rest of I-can. |

#### Other codes (32)

| Book | Page | Code | Sev | Finding | Rule |
|---|---|---|---|---|---|
| B1 | 12 | L6 | L-A | Item heads vary: item 1, 2, 4 have the number circle alone on a line with the 听说/读写 pill at the far right and the instruction on the next line; item 3 has number + red title 听一听 + chip ← 第2题 on one line. The number is sometimes alone, sometimes followed by a title, with no rule a reader can see. | L6/L7: one item head for the whole series: [number circle] [instruction, first line] on the same baseline, the instruction hanging-indented after the number; an optional title (only where content gives label_zh) runs in as a bold lead-in on that line, never on a line of its own; tags sit immediately after the number in one fixed order (skill, then 拓展), not flushed to the far margin. |
| B1 | 45 | L6 | L-B | Sub-question numbers (1) (2) in item 3 sit alone on a line above the ruby pinyin of the question, not beside the Chinese, because the ruby row is taller than the number. Same in B4 p12 item 1: (1), (2) each on a line of their own above the question. | L6: sub-item numbers (1) align with the first Chinese baseline of their line (ruby sits above both); they never sit on a line by themselves. |
| B1 | 50 | L6 | L-B | Five numbering styles share the filled band-colour circle: unit numbers (contents, review list), exercise items (7 mm), activity steps (4 mm), follow-along steps, back-matter review rows. Plain numerals are used for 读后 questions and red bold (1) for sub-items. The circle does not mean one level. | L6: one style per level, series-wide: unit = 第N课 Song in the opener roundel; exercise item = 7 mm filled circle (only); sub-item = (1); steps in activity/recite = plain bold numeral with a full stop or small outlined circle; 读后 questions = plain numeral. The filled circle is reserved for exercise items. |
| B1 | 12 | L7 | L-A | The red 听一听 on item 3 is a renderer-generated kind label (KIND_LABEL default for listen_answer, printed because the prompt starts 再听一遍 rather than 听一听). It repeats what the 听说 pill and the instruction already say, and only some items get one: 41 of 144 items in Book 1 carry a printed title (8× 听一听, 8× 抄一抄, 8× 用中文怎么说, 4× 对不对 …), the rest none. | L7: titles come only from content (label_zh); the layout never invents an item title from the exercise kind. Where a unit's items have titles, every item in that unit has one; otherwise none do. |
| B1 | 15 | L7 | L-B | Long item titles wrap and push tags: item 14 用中文怎么说 + 拓展 badge + 听说 pill on one line in an 88 mm column; item 16 写一写我的同学 + ← 第13题 + pill. When a title is long the number, title and chips compete for one line; there is no rule for wrapping. | L7: the item head is a hanging-indent paragraph: number in the margin column (8 mm), text wraps under the text, never under the number; tags never wrap to a line of their own (they go to the head's first line before the title). |
| B4 | 12 | L7 | L-B | Item 1 (listen and answer) prints the six option words after sub-question (2) only, so it is unclear the options serve both questions. | L7: shared options sit between the instruction and the first sub-question, labelled once. |
| B4 | 13 | L7 | L-B | Titles in Book 4 mix kinds: 排一排 (generated, 8×), 写一写 (generated, 15×), 对不对 (generated, 8×), grammar patterns 只要……就…… (content), task names 给朋友的一封邮件 (content). 73 of 128 items carry a title; a title may be a verb, a pattern or a topic. | L7: one title function only. Recommended: the instruction is the head (no titles) and grammar-pattern items show the pattern as a framed pattern chip under the instruction, so a learner sees the pattern, not a heading. |
| B4 | 61 | L7 | L-A | Item 12's printed title is the literal fallback string 说一说 / 读一读 (KIND_LABEL for translate, with the slash). It appears 8 times in Book 4 (once per unit, item 12) and reads as an unfinished placeholder. | L7 as above: no generated titles; a slash-separated alternative is never printed. |
| B1 | 12 | L8 | L-A | Cross-reference chip ← 第2题 on item 3 repeats what the instruction already says (再听一遍第二题). The arrow pointing left reads as 'go back' or 'previous page', and the chip uses 第2题 (Arabic) while the instruction uses 第二题 (Chinese numeral). 29 chips in Book 1, 45 in Book 4. | L8: one cross-reference form or none. Recommended: none on the page; the instruction itself names the item (content already does). If a chip is kept, it reads 见第2题 / see item 2, without an arrow, in the same numeral form as the instruction. |
| B1 | 19 | L8 | L-A | Take-home day 5 carries a chip ← 3 (no unit): it means 'builds on day 3' but reads as 'see item 3' or 'question 3'. Eight such chips in Book 1, eighteen in Book 4. | L8: a take-home cross-reference, if kept, names its unit: 接第3天 / after day 3. Bare numbers in chips are not allowed. |
| B1 | 15 | L9 | L-A | Tags carry three weights that look like a severity scale: 听说 (pale tint pill), 读写 (dark filled pill), 拓展 (black filled badge). On item 12 and 14, 拓展 sits beside the number and 读写/听说 at the far right, so one item shows two tags at opposite ends of the head; the take-home 读写 column head shows 读写 + 拓展 + 'Stream L' together. A child cannot tell what dark vs pale means; a teacher cannot tell whether 拓展 is a skill, a level or optional. | L9: tags have one meaning each and one shape: skill tags 听说/读写 are the same outlined pill (icon distinguishes ear/pencil), set immediately after the item number; the optional-stream marker 拓展 is a distinct form (a small stair icon + 拓展 in ink, no fill) and appears only on items that are optional. No unexplained jargon ('Stream L') on student pages; the front matter key explains the tags with the same graphics. |
| B1 | 19 | L9 | L-B | Take-home column head: 读写 pill + 拓展 badge + 'Read & Write · Stream L and anyone who wants more'. The 拓展 badge suggests the whole 读写 column is optional extension, which is not what the text says. | L9: column heads carry one tag; the explanatory line is plain English a child understands ('For everyone' / 'If you want more'). |
| B1 | 8 | L10 | L-B | Card 例句: the English gloss ('Hello!', 'She is the') sits on the pinyin row after the ruby sentence and its remainder wraps under the hanzi row, so English reads as part of the pinyin line. Final punctuation drifts away (学 生 。). | L10: an English gloss after a ruby sentence starts on its own line under the sentence, never on the pinyin row; punctuation stays attached to the preceding character. |
| B1 | 15 | L10 | L-A | Ruby pinyin forces gaps between hanzi: each character takes the width of its own pinyin (inline-table ruby), so 中 国人, 学 生, 说 一 说 are spaced unevenly letter by letter. Measured over the whole Book 1 HTML: 33% of 13,714 single-character ruby cells have pinyin wider than the character (shuō, yǒu, miàn, Zhōng …); 1,712 cells are wider by more than a third of an em. | L10: hanzi keep their natural set width; pinyin is set per word (one ruby per lexical word as content segments it), centred over the word, and may overhang into neighbouring characters' space; where a word's pinyin is wider than the word, the pinyin is condensed (letter-spacing −2%, or 90% width) before any space is added between hanzi; added space, if unavoidable, is distributed at word boundaries only, never inside a word. |
| B1 | 12 | L11 | L-B | Chinese inside English lines (culture body_en, prompt_en 'Choose 是 or 不是.', card etymology_en) is Kai at the English size (8–9 pt), visibly smaller and lighter than the English. 199 of 607 English paragraphs in Book 1 and 224 of 698 in Book 4 embed hanzi. | L11: a Chinese run inside an English line is set one step larger than the English (B1 English 9 pt → hanzi 11 pt; B4 8 pt → 10 pt), in Kai, baseline-aligned, never below 10 pt in Book 1 or 9 pt in Book 4. |
| B4 | 13 | L11 | L-C | Book 4 Kai body at 11.5 pt in 88 mm columns with 1.85 leading reads well; but prompt_en at 8 pt italic serif under Kai 11.5 makes the English heavier-looking than needed and the instruction block tall. | L11: English instructions under Chinese at 85% of the Chinese size, roman not italic, ink-soft; italic only for translations. |
| B1 | 8 | L12 | L-A | Cards on one page use different anatomies: 你 and 我 have a horizontal trace strip across the card foot (2 trace + 6 boxes); 好 and 是 have a 2×3 trace block under the stroke cell. Card heights differ (row 1 about 92 mm, row 2 about 90 mm), and the trace box grid in 好 is drawn at a different size from 你's. The page reads as cards of different sizes rather than a set. | L12: one card anatomy per book (one trace layout, one cell size, one grid size), identical on every card; variation absorbed by the text area only; rows on a page have equal heights. |
| B1 | 16 | L12 | L-B | Writing grids stop short of the right margin (12 boxes × 14 mm = 168 mm in a 180 mm measure), leaving a 12 mm ragged right edge that differs from items above; B4 方格 rows are 20 × 9 mm = 180 mm but extension grids are 19 boxes inside the frame. | L12/L13: a writing grid is sized to the measure it sits in (box size fixed, count = floor(measure / box), grid centred or flush left consistently), and the same rule applies inside frames. |
| B1 | 19 | L12 | L-B | Extension cards 见 and 他: 见 has a 2×3 trace block, 他 a horizontal trace strip; 他's card is 40 mm taller; the panel continues overleaf. | L12/L1: character cards are paginated as a set: every card in a book has the same fixed height per variant class, rows are planned so a card page holds a whole number of rows that fills the page (B1 three rows of about 85 mm; B4 four rows of about 62 mm), and when the next row does not fit, the recognise strip, vocabulary or the next block starts in the space; a card that cannot fit its text into the fixed height takes the long-text variant, not a taller box. |
| B1 | 69 | L12 | L-B | Extension panel page holds a single card row (长 毛); the next row is pushed overleaf, leaving the frame half empty. | L12/L1: character cards are paginated as a set: every card in a book has the same fixed height per variant class, rows are planned so a card page holds a whole number of rows that fills the page (B1 three rows of about 85 mm; B4 four rows of about 62 mm), and when the next row does not fit, the recognise strip, vocabulary or the next block starts in the space; a card that cannot fit its text into the fixed height takes the long-text variant, not a taller box. |
| B4 | 8 | L12 | L-B | Book 4 cards differ in height within a row by up to 25 mm (etymology length) and the trace box sits at different heights under the cell, so rows look ragged. | L12/L1: character cards are paginated as a set: every card in a book has the same fixed height per variant class, rows are planned so a card page holds a whole number of rows that fills the page (B1 three rows of about 85 mm; B4 four rows of about 62 mm), and when the next row does not fit, the recognise strip, vocabulary or the next block starts in the space; a card that cannot fit its text into the fixed height takes the long-text variant, not a taller box. |
| B1 | 12 | L13 | L-B | Vertical rhythm differs block to block: item rules sit 2 mm above some items and 4 mm above others; the gap between the culture box and the 练习 tab (6 mm) differs from between exercise rows (3 mm); pills float right with different top offsets from the number circle. | L13: spacing uses three tokens only (block gap, item gap, line gap) on a 2 mm baseline increment; item separator rules sit at a fixed distance above the item number; tags sit on the number's centre line. |
| B1 | 15 | L13 | L-C | True/false answer boxes: Book 1 uses ◯对 ◯不对 inline, Book 4 an empty rounded square at the far right margin; both acceptable, but the Book 4 boxes sit 60 mm from their statements. | L13: answer boxes sit at a fixed tab 4 mm after the longest statement in the item, or at the column's right edge with a dotted leader. |
| B1 | 22 | L14 | L-C | Opener pages carry no running head (correct) but the folio sits under a tinted box on the left; recto openers and verso openers alternate because units start on either side, so the opener picture's bleed is on alternating sides. Acceptable under the no-blank-page decision, but openers should use one mirrored layout. | L14: openers are designed for both verso and recto (mirror the band), running head off, folio on; running heads on every other body page: verso book, recto unit. |
| B1 | 141 | L14 | L-C | Book review pages use the recto running head 第一册复习 Book 1 Review, but p142–143 verso still shows the book line; fine. The appendix running head 附录 Appendix starts on p144 before the 附录 title page; consistent. | L14 (no change). |
| B4 | 2 | L14 | L-C | Imprint/title page is a near-empty page with the imprint set at mid-page; acceptable, but the imprint should sit at the foot as a block (standard verso-of-title placement). | L14: the imprint block sits at the foot of the title verso. |
| B1 | 8 | L15 | L-B | Card pages after the first have no block header or continued cue; p9 starts directly with cards, so the reader cannot tell the page belongs to 写一写·认一认 (John: 'the page feels disconnected'). | L15: every page a block continues onto opens with a slim continued header (block tab at 70% height + 续 / continued), so each page says what it is. |
| B1 | 6 | L16 | L-C | Contents page 45% empty below eight rows: acceptable for a contents page, but the contents could be set larger (unit rows 20 mm) to fill it as a designed page. | L16: front-matter pages are designed to the page: a contents page fills at least two-thirds of the text block or is a deliberate short page with the space given to a picture. |
| B1 | 12 | L17 | L-C | Proof fonts: Nunito and Andika are not installed; English headings fall back to Inter with synthesized small caps (Inter-Bold-Small-Caps in the PDF font list) and pinyin to DejaVu Sans (two-storey ɑ/ɡ). Faux small caps are uneven in weight. | L17: proofs must embed the specified faces (Andika for pinyin, the English heading face); the render fails if a specified family resolves to a fallback for learner text or pinyin. |
| B1 | 20 | L18 | L-C | Radical corner: the spot placeholder sits above the radical circle and the family chips wrap to a second row with one chip (什) alone; the panel is 105 mm tall for little content. | L18: compact panels lay out on a fixed sub-grid (spot / radical / text / chips in one row of 4 chips); orphaned single chips are not allowed. |
| B1 | 15 | L19 | L-B | Short last lines: item 12 prompt breaks 读一读下面的话，用英文说一 / 说。 leaving 说。 alone on the second line with its pinyin; item 14 用 中 文 / 怎 么 说 ？. Single-character or two-character last lines recur in B1 prompts and I-can statements (e.g. p34 我会用 "有"，也会用 / "没有"。). | L19: no line of learnable Chinese ends with fewer than three characters (punctuation excluded) when the paragraph has more than one line; the renderer tightens (ruby condensing) or breaks earlier at a word boundary; never break inside a word (说一说, 中文, 怎么). |
| B1 | 21 | L20 | L-B | Three different things are named 写一写: the character block (写一写 · 认一认), exercise titles (写一写我的同学 …), and the extension sub-head 写一写 Writing. Similarly 说一说 is a block (Speaking) and an exercise title. | L20: block headers, sub-headers and item titles never share wording; extension sub-heads take nouns (拓展阅读 Reading · 拓展写作 Writing). |

## Counts

| | L-A | L-B | L-C | Total |
|---|---|---|---|---|
| Book 1 | 61 | 17 | 6 | 84 |
| Book 4 | 47 | 10 | 2 | 59 |
| **Both** | **108** | **27** | **8** | **143** |

Sign-off: not given. Re-review both books after the engine fixes; a pass needs zero L-A.
