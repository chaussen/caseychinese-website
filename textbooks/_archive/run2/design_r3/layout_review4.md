# Layout review 4 · Book 1 and Book 4, layout round 3, fix round 3

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the engineer who changed the render (read only; no repository edits, no git). Model: Opus 5.5. Date: 20 Dec 2026.
Reviewed: `textbooks/design/book1/book1_design.pdf` (143 pages, 20 Dec 09:15) and `textbooks/design/book4/book4_design.pdf` (150 pages, 09:12), against review 3 (`layout_review3.md/.jsonl`, 25 findings), the engineer's notes (`layout_fixes3.md`), John's brief (`LAYOUT_BRIEF.md`) and screenshots (`review_shots_o16/`). No git metadata in this tree, so the PDFs are identified by page count and timestamp.

**Verdict: NOT SIGNED.** 2 L-A, 11 L-B, 9 L-C (Book 1 0 / 9 / 7, Book 4 2 / 2 / 2). Of the 11 L-B, 7 have an exact fix and 4 are acceptable as they stand once John accepts them in writing.

Every L-A and L-B of review 3 is resolved, and nothing John liked was lost. Two things block: **Book 4 p137** is a mid-unit page with 67.5 mm of empty foot (the writing task's new keep unit cannot fit, and the engineer's "2 rows" lever does not clear it), and **Book 4 p130** prints doubled brackets （（　）） in four sentences. The L-B list is short: three Book 1 pages that keep 45 mm of white where a picture-card strip could shrink, one where two items could pair, odd review prompts left alone in a column, two separator dots at a line start, and one table row alone on the last page.

## Method

- Every page of both books at 40 dpi (`pdftoppm -r 40`), read as 37 contact sheets of eight; about 50 pages again at 45–75 dpi and crops at 90–150 dpi (B1 pp. 5–7, 9, 14, 22, 27–31, 38, 44–47, 53–56, 59–62, 66, 73–75, 82, 84, 90–91, 100–101, 105–109, 116–117, 123–124, 142–143; B4 pp. 4–6, 13–14, 37, 66–67, 130, 136–139).
- Page fill by the contract's script (ink, text block 19–284.3 mm): foot blank, every full-width white band of 12 mm or more inside the text block, last ink per column. Each band over 16 mm was checked by eye: all six (B1 pp. 32, 48, 78, 94, 110, 128) are the pale dashed frames of drawing boxes, not white. Foot/head crops across every page break where tint or a frame reaches the foot (B1 17 breaks, B4 9).
- Text: `pdftotext -layout` (running heads and continued markers, first and last lines, line-start and line-end punctuation, arrows, placeholder strings, alternative strings); rendered HTML text scan for doubled punctuation; HTML for icons (这一课我会 tick box, star), 认一认 strip order and blank markup; both manifests and both `PROMPT_PACKAGE.md` for the cut-opener notes; `content_b4.json` for the cause of the doubled brackets; `pdffonts`; measured the Book 4 writing-task keep unit on p138 (grid from 79.0 mm, rows 9.2 mm).

Measured (unit pages, ink):

| | Unit pages | Foot over 30 mm (mid-unit) | Over 60 mm (mid-unit) | Internal white band over 16 mm | Unit last pages |
|---|---|---|---|---|---|
| Book 1 | pp. 8–133 | 27 (44.7), 28 (41.5), 74 (44.7), 90 (46.6), 117 (31.4), 123 (37.7) | none | none (drawing boxes only) | 37 (94), 67 (60), 83 (64), 99 (49), 133 (76); 65–82 % full |
| Book 4 | pp. 6–138 | 37 (32.6, opener), 66 (31.4) | **137 (67.5)** | none | 20 (47), 36 (93), 52 (93), 120 (82), 138 (73); 66–83 % full |

Column ends (L2): no body page has the two columns ending more than 32 mm apart (B4 p137, an odd 读后 list at a block end). Frames (L4): no vertical rule or tint reaches the text-block foot without closing; every split box (B1 pp. 11, 12, 23, 54–55, 58, 73, 77, 89, 91, 104–105, 109, 122, 125, 128; B4 pp. 6, 11, 33, 49, 76, 127, 134) closes at the foot and reopens with a top edge under a 续 head.

## John's three points, answered again

1. **Character cards.** Fixed, and still fixed: one card per full-width row, one anatomy and one trace row per book, four cards filling each card page (B1 p9, p55–56; B4 pp. 7–9, 136), and every card block runs straight on into 认一认, the radical corner or 词语 under a ▍写一写 · 认一认（续） head, so card pages read as part of the unit.
2. **Boxes cut at page breaks.** Fixed: 拓展 has no frame (dark section bar and ▍拓展（续） on each page); every tinted box that breaks closes at the foot and reopens with an edge (list above). Nothing is cut open in either book.
3. **Numbers and headings.** Fixed and consistent: every item is one line of band-colour circle, skill tag, instruction (wrapping under itself); sub-items (1) (2) inline; no generated titles; no arrows or "see question" chips (0 in both PDFs). The red outlined 听一听 John asked about is the 听说 skill tag, explained beside 读写 in the key (B1 p6, B4 p5). One new glitch belongs here in spirit: doubled brackets on B4 p130 (L-A below).

## Nothing John liked was lost

| John liked | Now |
|---|---|
| Band colours | B1 vermilion, B4 aubergine on tabs, circles, rules, tags and running heads; learner Chinese in ink. Kept. |
| Original covers | p1 of both: arch window, band character (朱 / 黛), band title with pinyin; placeholders editable. Kept. |
| Kaiti for learner Chinese | AR PL UKai embedded for all learner text; Hei only in headings and furniture. Kept. |
| Rainbow stroke order | Every core and 拓展 card in both books. Kept. |
| Density | Mean foot well under 20 mm; no poster pages; no hidden slack bands. Kept. |
| Round-1 numbering idea | One hierarchy everywhere. Kept. |
| Picture placeholders | Every slot shows id, pixel size, class and brief; cut openers now state the printed slot and the pack tells John to keep figures in the central band. Kept. |

## Review 3 findings: where each stands

| Review 3 | Sev | Status | Evidence now |
|---|---|---|---|
| A1 B1 pp. 68–69 two pages of bare grid | L-A | **resolved** | U4 ends on p67: task, frame and 10 rows (78 %); no page of bare grid in either book. |
| B1 p67 task and frame without grid | L-B | **resolved** | Task, frame and first rows are one keep unit (p67). |
| B1 p21 U1 page of bare grid | L-B | **resolved** | p21: reading tail, 读后, task + 10 rows, 26 mm foot. |
| B4 pp. 35–36 instruction apart from grid | L-B | **resolved** | p35 ends on 读后; p36 task + frame + 14 rows. |
| B4 pp. 119–120 same | L-B | **resolved** | p119 full; p120 task + frame + 14 rows. |
| B1 p62 hidden slack | L-B | **resolved** | No band over 16 mm; foot under 25 mm. |
| B1 p27 hidden slack | L-B | **resolved as slack**, now a 45 mm foot | Exception: acceptable (below). |
| B1 p76 hidden slack (now p74) | L-B | **resolved as slack**, now a 45 mm foot | Exception: exact fix (below). |
| B1 p81 (now p79) | L-B | **resolved** | 22 mm foot, no band. |
| B1 p92 (now p90) | L-B | **resolved as slack**, now a 47 mm foot | Exception: exact fix (below). |
| B1 p119 (now p117) | L-B | **resolved as slack**, now a 31 mm foot | Exception: acceptable (below). |
| B1 p131 (now p129) | L-B | **resolved** | 11 mm foot. |
| B1 p59 unfitted 连一连 | L-B | **resolved** | Three-column glossary, 6.2 mm match pitch; item 4 whole on p59, foot under 10 mm. |
| B4 p77 unfitted 连一连 | L-B | **resolved** | Item 1 and the fitted half-width 连一连 share a row; 26 mm foot. |
| B1 p22 / B4 p6 cut-opener labels | L-B | **resolved** | "slot 2551 × 1122 px · opener · cropped from 2551 × 1417: keep figures in the central band" (B1 U2, U3, U6); B4 U1 2551 × 1039; manifests carry `slot_px`; both packs §5 and §10 say so. Measured: B1 cut openers end at 94 mm, whole ones at 119 mm; B4 U1 at 88 mm. |
| B1 p5 / B4 p4 star with two meanings | L-B | **resolved** | 这一课我会 has a tick-box icon on every tab and in the key; ☆ is the must-know row only. |
| B4 p128 half-column match | L-B | **resolved** | U8 item 2 full width, one line a meaning. |
| B1 p137 / B4 p141 back-matter continued marker | L-B | **resolved** | B1 p135 ▍诵读（续）, p136 ▍词语（续）; B4 p141 ▍词语（续）, p142 ▍这一课我会（续）. |
| L-C (5): last-page fill, ruby, bracket breaks, B4 p142, fallback faces | L-C | accepted / carried | Book 1 grids now print 写不完的，写在练习本上。 |

All 1 L-A and 19 L-B of review 3 are resolved.

## Engineer's remaining exceptions, judged

| Exception | Judgement |
|---|---|
| **B1 p27** (44 mm; U2 item 1, a 180 × 80 mm listen-and-point picture with tiles, about 105 mm, cannot break) | **Acceptable** (L-B for John's written acceptance). The white falls at a block boundary: 文化 ends and 练习 opens at the head of p28, which is normal textbook practice. Nothing can come up without reordering; the only lever (the culture picture to full width) changes its size class in the pack. |
| **B1 p28** (40 mm; the 9-pair 连一连 does not fit after items 1–3) | **Not acceptable; exact fix.** Items 2 and 3 (about 40 mm each) are stacked here but paired on p90. Pair them (saves about 35 mm); about 100 mm is then free and the 连一连 (about 75 mm with its rule) comes up. Rule: before pushing an unbreakable item, pair the two narrow items before it. |
| **B1 p74** (44 mm; U5 item 2, three icon options, does not fit) | **Not acceptable; exact fix.** Nine picture cards in one row at 18.5 mm instead of 6 + 3 at 26 mm (saves about 28 mm); item 2 (about 65 mm with its rule) comes up. John asked for smaller pictures in round 2. Slot pixels unchanged. |
| **B1 p90** (45 mm; U6 连一连 does not fit) | **Not acceptable; exact fix.** Same lever: nine cards in one row (saves about 28 mm; about 95 mm free against about 79 mm needed). If the re-render still cannot take it, then it goes to John. |
| **B1 p117** (31 mm; a card row cannot start) | **Acceptable** (L-B for John): 1.4 mm over the line at the 诵读 → 写一写 boundary. |
| **B1 p123** (36 mm; U8 item 2 does not fit, about 6 mm short) | **Not acceptable; exact fix.** Ten cards in two rows at 22 mm instead of 26 mm (saves about 8 mm); item 2 comes up. (One row of ten would be 16.5 mm, below an 18 mm floor.) |
| **B4 p37** (31 mm; opener page, 诵读 panel cannot start) | **Acceptable** (L-B for John): opener page, 2.6 mm over; the opener cut was tried. |
| **B4 p66** (31 mm; 拓展 cannot start) | **Acceptable** (L-B for John): the core unit ends and the optional 拓展 opens on a fresh page under its dark bar, which is good practice. |
| **B4 p137** (66 mm; U8 writing task keep unit does not fit) | **Not acceptable: L-A.** Over 60 mm mid-unit. The engineer's lever does not work: measured on p138 the keep unit is about 86 mm with 3 rows, 76 mm with 2 and 67 mm with 1, against about 62 mm free. **Exact fix:** give the U8 拓展阅读 an inset like U1–U5 and U7 (new `b4_u08_ext_reading`, scene 1039 × 780 px, printed at the enlarged 88 × 66 mm as `b4_u07_ext_reading` is, floated right from paragraph 2; brief from 我不敢的那一年: the writer at the front of the class with one page in hand, classmates listening). The wrap adds about 35 mm to the reading, so the foot comes to about 30 mm; p138 is unchanged. Add `b4_u06_ext_reading` too so every 拓展阅读 has a picture. Two more images for John's pack. |
| **Ruby spaces** (10 boundary spaces over 1.5 mm, widest 2.32 mm) | **Acceptable** (L-C). All are at word boundaries in runs of one-character words (听一听，指一指; 你在书 上 找出来; 排一排), after condensing and overhang, which L10 allows. At 150 dpi the gaps read as open setting, not as a word broken apart (John's 中  国人 case is gone). |
| **Two 读后 headings with one row under them** (B1 pp. 66, 82) | **Acceptable** (L-C). The heading keeps its first unit (a full row of two questions), and question 3 carries its number onto the next page. Keeping all three would push about 23 mm over and open a 35–45 mm foot. |
| **Pages under 30 mm at the foot but 30–53 mm with spread justification** (B1 pp. 18, 34, 61, 76, 107, 126, 130; B4 pp. 21, 32, 82, 83, 100) | **Acceptable.** No gap is over 8 mm (B4 6 mm) and no band reaches 16 mm, so no hole shows. |
| **Unit last pages 65–83 % full** | **Acceptable** (carried). |

## What blocks (L-A), and the exact fix

| # | Finding | Page | Fix |
|---|---|---|---|
| A1 | 67.5 mm empty foot mid-unit (U8 拓展阅读 ends; the writing task cannot start) | B4 p137 | U8 拓展阅读 inset at 88 × 66 mm (new id, see above); U6 the same for consistency. |
| A2 | Doubled brackets （（　）） in all four stems of U8 item 8 (content stems carry （＿＿）; the paren blank adds its own pair) | B4 p130 | When a ＿＿ blank already sits inside （…） or (…), render that bracketed blank as one `blank_html('paren')` (or only the gap). Add a render check that fails on （（ or ）） in learner text. Content unchanged. |

## L-B, with exact fixes

| # | Finding | Code | Pages | Fix |
|---|---|---|---|---|
| B1 | Unbreakable item pushed while two narrow items above it stand stacked | L1 | B1 28 | Pair items 2 and 3 (as on p90); general rule: try pairing before pushing. |
| B2 | Picture-card strip at full size while the next unbreakable item is pushed | L1 | B1 74, 90, 123 | Strip shrinks 26 → 18 mm floor with rows rebalanced (9 cards: one row at 18.5 mm; 10 cards: two rows at 22 mm) before the item is pushed. |
| B3 | Odd count of review prompts leaves the last card alone in the left column (first thing on pp. 54, 69, 101) | L2 | B1 22, 38, 53–54, 68–69, 84, 100–101, 116–117 | The last prompt of an odd-count grid spans both columns. (Book 4 has four prompts; numbered 读后 lists are exempt.) |
| B4 | 间隔号 at the start of a line in an option list (· 您) | L19 | B1 14, 124 | Bind each separator to the word before it (NBSP before ·, or nowrap on "word ·"). |
| B5 | Radical-corner table split 7 + 1: one row alone at the top of the book's last page | L16 | B1 143 | Appendix tables keep their first two and last two rows together (or tables of 8 rows or fewer stay whole). |

## L-B acceptable as they stand (for John's written acceptance)

| Page | Why |
|---|---|
| B1 p27 (44.7 mm) | 文化 ends; 练习 opens at the head of p28 with an unbreakable 105 mm item; a block boundary. |
| B1 p117 (31.4 mm) | 诵读 ends; the card block (80 mm rows) opens p118; a block boundary, 1.4 mm over. |
| B4 p37 (32.6 mm) | Opener page; 诵读 panel cannot start; 2.6 mm over. |
| B4 p66 (31.4 mm) | Core unit ends; 拓展 opens on a fresh page; 1.4 mm over. |

## L-C (advisory)

- B1 p54, p101: the 认一认 strip leads the 写一写·认一认 block in U4 and U7 (pulled up to fill the opener run-on page) and follows the cards everywhere else. One order per series would be cleaner; L1 allows the pull-up.
- B1 p75: icon placeholders (108 × 189 px, about 13 mm wide) break their ids mid-word; production note.
- Ruby boundary spaces (accepted); 读后 2 + 1 splits (accepted).
- B4 p139: the running head repeats the page title on the book review's first page (第四册 复习 twice, with the 复习 tab a third time); drop the running head on that page as on openers.
- B1 pp. 6–7: the key ends with 48 mm white and 题目里的字 stands alone on p7 (45 %) before the opener; Book 4 sets it under its key. Accepted as a section end; optional to match Book 4.
- Carried: unit last pages 65–83 % full; proof fallback faces (DejaVu Sans B1; DejaVu Serif, FreeSerif B4; Kai and pinyin have no fallback); B4 p142 附录 mid-page.

## Counts

| | L-A | L-B | L-C | Total |
|---|---|---|---|---|
| Book 1 | 0 | 9 (7 to fix, 2 to accept) | 7 | 16 |
| Book 4 | 2 | 2 (to accept) | 2 | 6 |
| **Both** | **2** | **11** (7 exact fixes, 4 acceptable) | **9** | **22** (one line each in `layout_review4.jsonl`) |

## Next step

Apply A1 and A2 and the five L-B fixes (B1–B5), re-render both books, and send them for review 5. A2, B3, B4 and B5 are small rendering rules; B1 and B2 are planner levers that change flow on four Book 1 pages (pp. 28, 74, 90, 123 and the pages after them); A1 adds two picture slots to Book 4's pack. Put the four acceptable pages (B1 pp. 27, 117; B4 pp. 37, 66) to John for written acceptance; if any planner lever leaves its page between 30 and 45 mm, add it to that list.

---

SIGN-OFF: **NOT SIGNED.** Reviewer: publication-layout reviewer (independent of the render's author), Opus 5.5, 20 Dec 2026. Reviewed `textbooks/design/book1/book1_design.pdf` (143 pp., 09:15) and `textbooks/design/book4/book4_design.pdf` (150 pp., 09:12), layout round 3 fix round 3. Open: 2 L-A (B4 p137 67.5 mm mid-unit foot; B4 p130 doubled brackets), 11 L-B (7 with exact fixes: B1 pp. 28, 74, 90, 123, odd review prompts, two line-start dots, one spilled table row; 4 acceptable for John: B1 pp. 27, 117, B4 pp. 37, 66), 9 L-C. Review 3: 1 of 1 L-A and 19 of 19 L-B resolved.
