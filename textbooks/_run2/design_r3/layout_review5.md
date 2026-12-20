# Layout review 5 · Book 1 and Book 4, layout round 3, fix round 4

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the engineer who changed the render (read only; no repository edits, no git). Model: Opus 5.5. Date: 20 Dec 2026.
Reviewed: `textbooks/design/book1/book1_design.pdf` (143 pages, 20 Dec 10:29) and `textbooks/design/book4/book4_design.pdf` (150 pages, 10:39), against review 4 (`layout_review4.md/.jsonl`, 22 findings), the engineer's notes (`layout_fixes4.md`) and John's brief (`LAYOUT_BRIEF.md`). There is no git metadata in this tree, so the PDFs are identified by page count and timestamp.

**Verdict: SIGNED.** 0 L-A. 11 L-B, all accepted under the run lead's 30–60 mm rule (Book 1 7, Book 4 4). 12 L-C (advisory; 3 new, 9 carried).

Both review-4 L-A are resolved: Book 4 p137 now has 33 mm of white instead of 67.5 mm, and p130 prints one pair of brackets. Of the 11 review-4 L-B, 6 are fixed (B1 pp. 74, 90, 123; odd review prompts; line-start dots; the spilled table row). Four were already accepted and still are. B1 p28 was not fixed: the pairing lever was tried and did not bring the 连一连 up, so the page is now accepted under the rule. The white taken out of U5 and U6 mid-练习 reappears at block ends (B1 pp. 80, 82, 98), where the rule accepts it. No page in either book has an internal white band of 16 mm or more.

## Method

- Every page of both books at 40 dpi (`pdftoppm -r 40`), read as 37 contact sheets of eight. 39 pages again at 100 dpi (B1 pp. 14, 22, 27–29, 53, 54, 62, 74, 75, 80–83, 98, 99, 116–118, 124, 125, 129, 130, 143; B4 pp. 20–22, 37, 38, 66, 67, 102, 103, 130, 137–139, 141, 142) and 8 at 60 dpi (B1 pp. 54, 90, 101, 123; B4 pp. 21, 37, 66, 103).
- Page fill: the contract's script (ink, text block 19–284.3 mm) gave the foot white, every full-width white band of 12 mm or more, and last ink per column. Each band over 16 mm was checked by eye (B1 pp. 32, 48, 62, 78, 94, 110, 128 are dashed drawing boxes; p116 is the pale chip panel of the review). Frames: a tint/foot scan flagged 20 pages where a box reaches the foot (B1 pp. 11, 12, 23, 55, 73, 78, 89, 94, 104, 105, 109, 122; B4 pp. 4, 6, 11, 33, 49, 76, 127, 134), and foot crops at 70 dpi showed every one closing with its bottom rule and radius.
- Text: `pdftotext -layout` (（（ / ）） 0 in both books; no arrows or "see question" chips; option-list dots; the first lines of each page after a gap, to confirm which block was pushed). `layout_plan.json` of both books, to confirm which levers the planner tried (repair-, pcs-, big-, wfit-, opart-). `pdffonts`.
- The new Book 4 manifest entries were read against `content_b4.json` (units[5] and units[7], blocks[11].reading) and against `prompts.csv`, `PROMPT_PACKAGE.md` and the rendered figures.

Measured (contract script, ink, 40 dpi):

| | Mid-unit 30–60 mm | Over 60 mm mid-unit | Internal band ≥ 16 mm | Unit last pages |
|---|---|---|---|---|
| Book 1 | 27 (44.7), 28 (41.5), 80 (32.0), 82 (40.9), 98 (56.7), 117 (46.0), 129 (32.0) | none | none (drawing boxes only) | 37, 67, 83, 99, 133: 65–78 % full |
| Book 4 | 21 (30.7), 37 (32.6), 66 (31.4), 137 (33.3) | none | none | 20, 36, 52, 120, 138: 66–83 % full |

Front and back matter: B1 p3 32.6, p6 48.5, p7 155.6, p143 208 (book end); B4 p5 91.6, p141 39.0 (L-C below), p150 61.8 (book end). Column ends (L2): no two-column run ends more than 30 mm apart except on a block's last page with nothing else in the shorter column (B4 p137 读后, 33 mm). B1 p74's 43 mm difference is a full-width item with short content, not a column pair.

## John's three points, once more

1. **Character cards.** Still fixed: one card per full-width row, one anatomy and trace row per book, card pages full and running straight on into 认一认, the radical corner or 词语 under a ▍写一写 · 认一认（续） head. The new 18–20.5 mm picture-card strips (B1 U5, U6, U8 item 1) sit on an even sub-grid (5 + 4, one row of 9, 5 + 5).
2. **Boxes cut at page breaks.** Still fixed: 拓展 has no frame (dark bar and ▍拓展（续）); every tinted box that reaches a page foot closes with its rule and radius and reopens under a 续 head (20 breaks checked).
3. **Numbers and headings.** Still fixed: circle, tag and instruction on one line, the instruction wrapping under itself; sub-items (1) (2) inline; no generated titles, no arrows, no "see question" chips. The red outlined 听说 tag is the skill tag explained in the key (B1 p6, B4 p5). Brackets and separator dots are now clean.

## Nothing John liked was lost

| John liked | Now |
|---|---|
| Band colours | B1 vermilion, B4 aubergine on tabs, circles, rules, tags and running heads; learner Chinese in ink. Kept. |
| Original covers | p1 of both books unchanged (arch window, band character, title). Kept. |
| Kaiti for learner Chinese | AR PL UKai embedded; Hei only in headings and furniture; no Kai or pinyin fallback. Kept. |
| Rainbow stroke order | Every core and 拓展 card in both books (e.g. B4 p102 祖 彼 此). Kept. |
| Density | Mean foot well under 20 mm; picture-card strips smaller as asked in round 2; no poster pages. Kept. |
| Round-1 numbering idea | One hierarchy everywhere. Kept. |
| Picture placeholders | Every slot shows id, pixel size, class and brief; slots the planner changed say so ("printed one size up"). Kept. |

## Review 4: where each finding stands

| Review 4 | Sev | Status | Evidence now |
|---|---|---|---|
| A1 B4 p137 67.5 mm mid-unit foot | L-A | **resolved** | `b4_u08_ext_reading` (88 × 66 mm) floated beside paragraphs 2–3; reading and 读后 end at 251 mm; foot 33.3 mm, accepted under the rule (L-B list). p138 unchanged (task, frame, 14 rows). |
| A2 B4 p130 doubled brackets | L-A | **resolved** | All four U8 item 8 stems end in one （　）; 0 （（ / ）） in either book's text. |
| B1 B1 p28 pair before pushing | L-B | **not resolved as a fix; accepted** | Pairing tried and taken back (`repair-x2-2: -1`): the 9-pair 连一连 needs about 80 mm and 66 mm was free. Foot 41.5 mm, bands 12 mm; accepted under the rule. |
| B2 B1 p74 card strip | L-B | **resolved** | Nine cards at 20.5 mm (5 + 4); item 2 ends p74; foot 12.4 mm. |
| B2 B1 p90 card strip | L-B | **resolved** | Nine cards at 18.1 mm in one row; the 连一连 ends p90; foot 24.4 mm. |
| B2 B1 p123 card strip | L-B | **resolved** | Ten cards at 20.5 mm (5 + 5); item 2 ends p123; foot 13.0 mm. |
| B3 odd review prompts | L-B | **resolved** | The odd last prompt spans both columns (B1 p22, p117 and the others); no lone half-width card at a page head. |
| B4 间隔号 at line start | L-B | **resolved** | p14 "他 · 她 · 我 · / 你 · 您", p124 "春 · 节 · 年 · / 红 · 您". |
| B5 B1 p143 table row alone | L-B | **resolved** | 部首 table splits 6 + 2 under a repeated header. |
| B1 p27 (accept) | L-B | **accepted** | 44.7 mm, unchanged. |
| B1 p117 (accept) | L-B | **accepted** | Now 46.0 mm (was 31.4): the shorter review (B3 fix) moved the white here. See the L-C on recite insets. |
| B4 p37 (accept) | L-B | **accepted** | 32.6 mm, unchanged. |
| B4 p66 (accept) | L-B | **accepted** | 31.4 mm, unchanged. |
| L-C (9) | L-C | 2 resolved, 7 carried | Resolved: B1 p75 placeholder ids break only after underscores; B4 p139 and B1 p134 have no running head on the review's first page. Carried: B1 p101 strip order, ruby spaces, B1 p66 读后 2 + 1, B1 pp. 6–7, unit last pages, proof faces, B4 p142. |

All 2 L-A and 11 L-B of review 4 are resolved or accepted under the rule.

## The two new Book 4 manifest entries, checked against the 拓展阅读 texts

| Entry | Text | Check |
|---|---|---|
| `b4_u06_ext_reading` (order 27, scene, 88 × 66 mm, 1039 × 780 px) | 我有两个名字 (U6, p102–103): "那天晚上，爷爷把我的中文名一个字一个字说给我听。" The name is three characters. 祖父 and 爷爷 are the same person. | **Matches.** Evening, the grandfather saying the name slowly with three beats marked on his fingers, the teenage narrator from behind. must_not_show keeps out any writing, the narrator's face, and the road/ship/sea that would give away after-task 3 (the meaning of the last character). answer_exposure lists after-task 1. The tea, lamp and table are invented but contradict nothing. Rendered on p102 beside paragraphs 1–2. |
| `b4_u08_ext_reading` (order 34, scene, 88 × 66 mm, 1039 × 780 px) | 我不敢的那一年 (U8, p137): 第二年 each pupil speaks for one minute; "我上去，手是冷的……台下的几十个人都被吸引住了。台下有人笑了。" | **Matches in substance.** One page in hand, stiff shoulders, classmates listening and smiling kindly, narrator from behind. The brother and the bedtime story are kept out (after-task 2), as are the 课文's stage and lectern, and anyone mocking. answer_exposure lists after-task 3. Two small prompt notes (L-C): the shared style line asks for teenagers seven heads tall while the scene wants nine-year-olds, and the text's 上去 / 台下 suggests a low classroom 讲台 where the prompt puts the child on the floor beside the desk. |
| Pack consistency | | Manifest `count` 34 = 34 entries, orders 1–34 unique. Placements 1 cover, 8 openers, 10 scenes, 15 insets, matching PROMPT_PACKAGE §1. Both rows are in `prompts.csv` and in PROMPT_PACKAGE §9–§10 with answer exposure. The "Unnamed narrators" decision includes U6 and U8. Book 4 has no Gemini sheet folder, so there is no sheet list to update. |

## L-B, all accepted under the run lead's rule

The rule: a page that ends 30–60 mm short is accepted when (a) the white sits at a block or section boundary, (b) the next block cannot split, (c) the page has no internal band of 16 mm or more, and (d) the planner has already tried pairing, shrinking cards and enlarging insets.

| Page | White (mm) | Boundary and next block | Band | Levers tried |
|---|---|---|---|---|
| B1 p27 | 44.7 | 文化 → 练习; item 1, a 105 mm picture with name tiles | 14.6 | none applicable short of changing the culture picture's size class |
| B1 p28 | 41.5 | item 3 → item 4, a whole 9-pair 连一连 (about 80 mm) | 12.0 | pairing items 2 + 3 tried, taken back |
| B1 p80 | 32.0 | core unit → 拓展 on a fresh page | none | n/a (section start) |
| B1 p82 | 40.9 | 拓展阅读 读后 → 拓展写作 task + first rows (about 70 mm) | none | inset one size up; wfit-5 tried |
| B1 p98 | 56.7 | the same in U6 | none | inset one size up; wfit-6 tried (3 mm short). Closest to the 60 mm line. |
| B1 p117 | 46.0 | 诵读 → 写一写 card block (80 mm rows; card size fixed per book) | 13.9 | opener cut tried (opart-8). The recite inset lever does not exist (L-C); estimated to leave about 33 mm, still in the band. |
| B1 p129 | 32.0 | 这一课我会 → take-home table head | 13.3 | n/a (2 mm over) |
| B4 p21 | 30.7 | U2 opener page → 诵读 panel | none | opener cut tried (opart-2) |
| B4 p37 | 32.6 | U3 opener page → 诵读 panel | none | opener cut tried (opart-3) |
| B4 p66 | 31.4 | core unit → 拓展 on a fresh page | none | n/a (section start) |
| B4 p137 | 33.3 | 拓展阅读 读后 → 拓展写作 task + first rows (about 86 mm) | none | new inset added (review 4's fix) |

Nothing here is over 60 mm or sits mid-block, so nothing stays as an open L-B.

## L-C (advisory)

New:
- **B1 p117:** the one-size-up lever covers culture, activity and 拓展阅读 insets but not recite insets. Trying `b1_u08_recite` at 88 × 66 mm would bring the foot to about 33 mm. Optional; add 'recite' to the lever's block list and sync the slot to 1039 × 780 px.
- **B4 p141:** the book-review 这一课我会 splits 6 + 3 with 39 mm white, apparently because the last two rows are kept together. Back matter. Keep only the last row with the closing line, and row 4 comes up.
- **`b4_u08_ext_reading` prompt:** add a line for primary-school children of about nine (about 5.5 heads tall) after the style line. Optionally, set the child on the low classroom 讲台 to match 上去 / 台下, keeping stage and lectern excluded.
- **B1 p74 placeholders:** the size line "189 × 189 px / · icon" wraps with the dot at the line start in 13 mm slots. Production only.

Carried: B1 p101 认一认 strip order (U7 only); ruby boundary spaces (10, widest 2.32 mm); B1 p66 读后 2 + 1; B1 pp. 6–7 front matter; unit last pages 65–83 % full (B1 pp. 83 and 99 hold only the writing grid); proof fallback faces (DejaVu, FreeSerif; no Kai or pinyin fallback); B4 p142 附录 mid-page.

## Counts

| | L-A | L-B | L-C | Total |
|---|---|---|---|---|
| Book 1 | 0 | 7 (all accepted under the rule) | 8 | 15 |
| Book 4 | 0 | 4 (all accepted under the rule) | 4 | 8 |
| **Both** | **0** | **11** (0 open) | **12** | **23** (one line each in `layout_review5.jsonl`) |

## For John

The run lead's rule accepts the 11 pages in the L-B table, and each stays visible here with its measured white. If John wants any of them tighter, the cheapest are B1 p117 (the recite lever, about 13 mm) and B1 p98 (the 拓展写作 keep unit split after one grid row, which L3 allows but leaves a 1 + 9 grid). Neither is needed for publication.

---

SIGN-OFF: **SIGNED.** Reviewer: publication-layout reviewer (independent of the render's author), Opus 5.5, 20 Dec 2026. Reviewed `textbooks/design/book1/book1_design.pdf` (143 pp., 10:29) and `textbooks/design/book4/book4_design.pdf` (150 pp., 10:39), layout round 3 fix round 4. 0 L-A. 11 L-B, all accepted under the run lead's 30–60 mm rule (B1 pp. 27, 28, 80, 82, 98, 117, 129; B4 pp. 21, 37, 66, 137). 12 L-C advisory. Review 4: 2 of 2 L-A resolved; 11 of 11 L-B fixed (6) or accepted (5).
