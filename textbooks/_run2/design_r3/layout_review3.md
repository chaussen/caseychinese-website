# Layout review 3 · Book 1 and Book 4, layout round 3, fix round 2

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the engineer who changed the render (read only; no repository edits, no git). Model: Opus 5.5. Date: 20 Dec 2026.
Reviewed: `textbooks/design/book1/book1_design.pdf` (145 pages, 20 Dec 07:53) and `textbooks/design/book4/book4_design.pdf` (150 pages, 07:51), against review 2 (`layout_review2.md/.jsonl`, 65 findings), the engineer's notes (`layout_fixes2.md`), John's brief and screenshots (`review_shots_o16/`). No git metadata in this tree, so no commit is recorded; the PDFs are identified by page count and timestamp.

**Verdict: NOT SIGNED.** 1 L-A, 19 L-B, 6 L-C new findings (Book 1 1 / 13 / 4, Book 4 0 / 6 / 1). Of review 2's 58 L-A and L-B findings, 56 are resolved and 2 partly (the 听说/读写 key: the star still has two meanings). All 20 L-A of review 2 are resolved.

The round fixed everything that blocked last time: inline answer boxes sit after their text, every 连一连 and every table row is whole, opener reviews no longer break badly, card pages are full and even, the key explains the tags. One new L-A comes from this round's grid change: **Book 1 Unit 4 ends with two pages of nothing but empty 田字格 (pp. 68–69)**, and three more units end with a full page of bare grid. The L-B list is mostly one cause: pages that pass the 30 mm foot test only because the planner moves 20–30 mm of white into one mid-page gap.

## Method

- Every page of both books at 40 dpi (`pdftoppm -r 40`), read as 38 contact sheets of eight; 60-odd pages again at 45–80 dpi and crops at 150 dpi (B1 pp. 5, 6, 12, 13, 14, 16, 20–23, 27, 29, 31, 32, 37, 38, 44, 48, 51, 53, 54, 59, 60, 62, 67–71, 76, 77, 80, 81, 85, 86, 92, 93, 96, 98, 101–103, 109, 112, 118, 119, 124, 126, 130, 131, 135–137; B4 pp. 5–9, 12–14, 23, 24, 35, 36, 77, 78, 119, 120, 124, 128, 134, 137, 141, 142).
- Page fill by the contract's script, per page and per column; a second script finds every full-width white band over 16 mm inside the text block (hidden slack), each checked by eye; tint at the foot checked against every box break.
- Text: `pdftotext -layout` (first and last lines of grid pages, 连一连 pages, stray strings, arrows); HTML for opener slot heights and placeholder labels; both `layout_plan.json` files (justification `vj-*`, grid rows `u*-wrows`, opener cuts `opart-*`); `PROMPT_PACKAGE.md` opener sizes; `pdffonts`.

Measured (unit pages only, text block 19–284.3 mm, ink measure):

| | Unit pages | Foot blank over 30 mm | Over 60 mm | Full pages of bare grid | Pages with a 20–31 mm mid-page band |
|---|---|---|---|---|---|
| Book 1 | 128 (pp. 8–135) | p59 (47); unit last pages 37 (99), 85 (69), 101 (54), 135 (80) | last pages only | 21, 68, 69 | 27, 59, 62, 76, 81, 92, 119, 131 |
| Book 4 | 133 (pp. 6–138) | p77 (44), p128 (30.1); last pages 20 (47), 52 (93), 138 (73) | last pages only | 36, 120 | 77 |

## John's three points, answered again

1. **Character cards.** Fixed. One card per full-width row, one anatomy and one height per block, the trace row at the card foot with the slack above it, and cards grow instead of gaps opening between them (B1 pp. 9, 23, 51; B4 pp. 7–9, 23, 24, 124 checked). Each card block runs straight on into 认一认, the radical corner or vocabulary, and every continuation page says ▍写一写 · 认一认（续） in the running head, so card pages read as part of the unit.
2. **Boxes cut at page breaks.** Fixed. 拓展 has no frame (section bar plus ▍拓展（续） on every page). Every tinted box that breaks closes at the foot and reopens with a top edge (culture B1 p58/59, B4 p76/77; activity B4 p133/134, whose sample-speech bubble now stays whole). Nothing is cut open in either book.
3. **Numbers and headings.** Fixed and consistent. Every exercise item has one head on one line: band-colour circle, skill tag, instruction, wrapping under itself. Sub-items (1) (2) sit inline. No generated titles, no ← chips (0 arrows in either PDF). The red outlined 听一听 John asked about is the 听说 skill tag (listen and speak; 读写 = read and write), and the key on B1 p6 / B4 p5 now explains both with the same pill graphics. "See question 2" is gone; the instruction itself says 再听一遍第二题.

## Nothing John liked was lost

| John liked | Result |
|---|---|
| Band colours | B1 vermilion, B4 aubergine on tabs, circles, rules, tags, running heads; learner Chinese in ink. Kept. |
| Original covers | p1 of both: arch window, band character, band title; placeholders editable. Kept. |
| Kaiti for learner Chinese | AR PL UKai for all learner text; Song/Hei only in headings and furniture. Kept. |
| Rainbow stroke order | Every core and 拓展 card in both books. Kept. |
| Density | Mean foot blank B1 about 16 mm, B4 about 13 mm; no poster pages. Kept (but see hidden slack). |
| Round-1 numbering idea | Kept, now one hierarchy everywhere. |
| Picture placeholders | Every slot shows id, pixel size, size class and brief. Kept (but four cut openers show the wrong size: L18 below). |

## Review 2 findings: where each stands

| Review 2 | Pages (review 2) | Status | Evidence now |
|---|---|---|---|
| L-A A1 inline answer box over the character before it (16 findings) | B1 14, 29, 45, 60, 76, 91, 108, 126; B4 13, 29, 45, 62, 79, 96, 112, 130 | **resolved** | Boxes sit after their text (looked at B1 p14, p44, p60, p93, p109, p126; B4 p78 at 45–80 dpi); engineer's layout check 0 of 81 over text. |
| L-A A2 连一连 split (3) | B1 13, 59; B4 78 | **resolved** | All 16 连一连 items whole: B1 pp. 13, 29, 44, 60, 77, 93, 109, 126; B4 pp. 12, 28, 44, 60, 78, 94, 111, 128. Cost: B1 p59, B4 p77 (below). |
| L-A A3 诵读 review row split (1) | B1 136 | **resolved** | Rows 7–8 whole at the head of p137. |
| L-B B1 short pages (10) | B1 51, 94, 76, 93, 108, 110, 127; B4 6, 123, 111 | **resolved at the foot** | All under 30 mm at the foot; B4 p6 full with the recite panel. B1 p76 (now different content) carries a 28 mm mid-page band: see hidden slack. |
| L-B B2 opener reviews (5) | B1 22, 53, 68, 84, 101 | **resolved** | Compact review band never breaks; U2, U3, U6 fit the opener page; U4, U5, U7, U8 run on between whole prompt rows (all eight looked at). |
| L-B B3 lone I-can statement (5) | B1 97, 114; B4 34, 50, 84 | **resolved** | Continuations open with two rows (B1 p98, B4 p33, p49, p83). |
| L-B B4 head without its first unit (2) | B4 12; B1 73 | **resolved** | Options and sentences together (B4 p12); vocabulary grid rows keep. |
| L-B B5 solo 连一连 at 55 % (2) | B1 13, 59 | **resolved** | Full-width match spans the measure (B1 p60, B4 p78). |
| L-B B6 ruby word gaps (1) | B1 12 | **resolved** (6 accepted) | Over 1 mm 1,370 → 65; over 1.5 mm 6, all at word boundaries (B1 p12, p124 at 150 dpi). |
| L-B B7 short last lines (5) | B1 31, 60, 73; B4 14, 79 | **resolved** | B1 p31 true/false full width, one line per statement; residual bracket and 很/有 breaks meet L19 (L-C). |
| L-B B8 grid edges, lone boxes (2) | B1 16, 60 | **resolved** | One right edge (B1 p14, p16); 3+3 rows (p60). |
| L-B B9 card slack (2) | B1 51; B4 124 | **resolved** | Trace at the foot, no gaps between cards. |
| L-B B10 tags not in key (2) | B1 key; B4 key | **partly** | 听说/读写 rows added; ☆ still means both 这一课我会 and must-know (new L9). |
| L-B B11 split sample-speech box (1) | B4 134 | **resolved** | Bubble whole on p133. |
| L-B B12 review picture over the header rule (1) | B1 136 | **resolved** | Picture inside the review box. |
| L-C (7) | B1 45, 6, 13, 1, 19; B4 21, 29 | accepted / done / carried | B4 p21 cap done, but its run-over rule caused the new L-A. |

## Engineer's remaining exceptions, judged

| Exception | Judgement |
|---|---|
| **B1 p59** (unbreakable 连一连 does not fit; 47 mm foot) | **Not acceptable as it stands.** The white is 94 mm in three bands (29 mm before 练习, 18 mm between rows, 47 mm at the foot). Exact fix: set the 文化 glossary in three columns when it has 8 or more entries, as Book 4 does (9 entries: 5 rows → 3, about 15–18 mm), and tighten the Book 1 连一连 row pitch 7.0 → 6.2 mm (about 7 mm). The 10 mm shortfall becomes a surplus and item 4 comes up. Only if the re-render still fails does it go to John for written acceptance. |
| **B4 p77** (same cause; 44 mm foot) | **Not acceptable as it stands; there is an exact fix.** Pair item 1 (half width) with the 连一连 (half width, English meanings one line each) in one row, as Book 4 already does on p128. The row is about 79 mm and the space from item 1's top, with no justification, is about 99 mm. General rule: before pushing an unbreakable full-width item, try it at half width beside the item before it. |
| **Unit last pages 63–83 % full** (grid capped) | **Acceptable.** L1 asks at least half full; each ends on its writing grid. The cap is right; the fault is the opposite case (grids running over onto whole pages, L-A below). Optional (L-C): Book 1 grids lack the closing line 写不完的，写在练习本上 that Book 4 prints. |
| **Six Book 1 ruby spaces over 1.5 mm** (widest 2.3 mm) | **Acceptable.** All sit at word boundaries, which L10 allows; the only further lever is pinyin under 7.5 pt. |
| **Partly fixed line breaks** (（每个词 / 用一次）; 很 / 有（　）) | **Acceptable.** Last lines have at least three characters and no word is split. |
| **Opener pictures cut by up to 25 mm** (B1 U2, U3, U6 120 → 95 mm; B4 U1 108 → 88 mm) | **Acceptable as a layout decision** (it fits the review band on the opener page; units start either side, so the height difference is not seen across a spread), **on two conditions** (L-B): the placeholder and the image-replacement HTML state the rendered slot (B1: 216 × 95 mm, 2551 × 1122 px; B4 U1: 216 × 88 mm, 2551 × 1039 px; today they still say 2551 × 1417 / 1276), and PROMPT_PACKAGE.md tells John to keep every opener's figures inside the central band (12.5 mm top and bottom may be cut). Without that, a picture made to the pack loses 21 % of its height on drop-in. |

## What blocks (L-A), and the exact fix

| # | Finding | Pages | Fix |
|---|---|---|---|
| A1 | Two consecutive pages of nothing but empty 田字格: U4 拓展写作 grid of 32 rows, after an instruction and three-line frame left at the foot of p67 with no grid row. Same mechanism, one page: B1 p21 (U1), B4 p36 (U2), B4 p120 (U7) (L-B). | B1 68–69 | `plan_unit()`: the unit-end grid cap (B1 10 rows, B4 14) applies to the grid's total rows wherever it lies, and growth only fills the page on which the grid's minimum rows (B1 2, B4 3) end; it never starts a page. Instruction + frame + first grid rows are one keep unit. Result: B1 U1 ends on p20 (one page shorter), U4 ends on p68, B4 U2 and U7 grids start under their instructions. |

## L-B, grouped by cause

| # | Cause | Code | Pages | Fix (full text in the JSONL) |
|---|---|---|---|---|
| B1 | Unit-end grid fills a whole page / instruction and frame separated from the grid | L1, L3 | B1 21, 67; B4 35–36, 119–120 | As A1. |
| B2 | Hidden slack: the page passes the foot test because 20–31 mm of white is moved into one block gap; total white 45–78 mm | L1, L13 | B1 27, 62, 76, 81, 92, 119, 131 | Count slack as foot + justification; levers first (grow grids by whole rows, drawing boxes, insets one size step); then justification ≤ 8 mm (B1) / 6 mm (B4) per gap, spread over all gaps; report what is left. B1 p62 first: item 15's grids to 2 rows clear 24 mm. |
| B3 | Unbreakable 连一连 that does not fit | L1 | B1 59; B4 77 | Three-column glossary + row pitch (B1); half-width pairing (B4). |
| B4 | Cut openers keep the uncut pixel size in label and pack | L18 | B1 22, 38, 86; B4 6 | Label the rendered slot; safe band in the pack; `object-position: 50% 50%`. |
| B5 | ☆ means both 这一课我会 and must-know | L9 | B1 p5–6; B4 p4–5 | Tick-box icon for 这一课我会; star for must-know only; key rows updated. |
| B6 | Half-column 连一连 with wrapping Chinese meanings; left column 43 mm short | L2 | B4 128 | Such a match goes full width (as item_is_wide() does for true/false). |
| B7 | Back-matter continuation pages have no ▍block（续） marker | L15 | B1 137; B4 141 | Same running-head pattern as unit pages. |

L-C (advisory): unit last pages 63–83 % full (accepted); six ruby spaces (accepted); bracket and 很/有 breaks (accepted); B4 p142 附录 starts mid-page under three I-can statements (accepted compromise); proof fallback faces (carried); Book 1 grids lack the closing line Book 4 prints.

## Counts

| | L-A | L-B | L-C | Total |
|---|---|---|---|---|
| Book 1 | 1 | 13 | 4 | 18 |
| Book 4 | 0 | 6 | 1 | 7 |
| **Both** | **1** | **19** | **6** | **25** (one line each in `layout_review3.jsonl`) |

## Next step

Apply A1 (one planner rule) and B1–B7, re-render both books, and send them for review 4. A1 and the B4 p77 pairing are the two that change page flow; B2's lever order is the one larger planner change. B4–B7 are labels, an icon and a running head. If B1 p59 still cannot take its 连一连 after the glossary and pitch change, it is the one page to put to John for written acceptance.

---

SIGN-OFF: **NOT SIGNED.** Reviewer: publication-layout reviewer (independent of the render's author), Opus 5.5, 20 Dec 2026. Reviewed `textbooks/design/book1/book1_design.pdf` (145 pp., 07:53) and `textbooks/design/book4/book4_design.pdf` (150 pp., 07:51), layout round 3 fix round 2. Open: 1 L-A (B1 pp. 68–69, two pages of bare grid), 19 L-B (7 causes: grid run-over pages, hidden slack, two unfitted 连一连, cut-opener labels, star key, one half-column match, back-matter continued marker), 6 L-C (advisory or accepted). Review 2: 20 of 20 L-A resolved; 36 of 38 L-B resolved, 2 partly.
