# Layout review r4b · Books 1 and 4, re-check after the A1/A2 fixes

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the run lead and layout engineer. I made no repo edits and ran no git. Model: Opus 5.5. Date: 21 Dec 2026.
Reviewed: `textbooks/design/book1/book1_design.pdf` (138 pp, 21 Dec 00:10) and `book4/book4_design.pdf` (154 pp, 00:12). Render logs: `run4/render/b1.log`, `fp4.log`. There is no git metadata in this tree.

**Verdict: NOT SIGNED.** 1 L-A (B1 p72). 17 L-B: 16 page-fill pages are inside the run-lead acceptance rule, and 1 spacing finding (B1 p120) is outside it. 9 L-C.

## Method

- Every page was rendered at 60 dpi. All of Book 1 and Book 4 Unit 7 (pp. 107–124) were read as 8-up contact sheets. Covers and imprints were read at full size.
- The ten wide-picture pages, plus B1 pp. 26, 71, 72, 119, 120, 137 and 138, were checked at 60–200 dpi.
- The contract's ink fill script was run on both books. It reports foot white, the widest internal white band and the last ink per column.
- A left/right ink-edge scan was run on every page against the text block (recto 19.9–199.7 mm, verso 16.0–195.7 mm at this resolution). The previous round's foot/head frame scan was re-run, with crops of each flagged break.
- `pdftotext` on both books, searching for curriculum wording, and `pdffonts`.

## A1 · curriculum wording: CLEARED

- The covers now show only band, title and years (B1 "Band 1 · Foundation … Prep – Year 2"; B4 "Band 4 · Senior … Year 9 – 10").
- The imprint Years rows read "Prep – Year 2" and "Year 9 – 10".
- A text search of both books finds no VCAA, VCE, "aligned", F–10, "Sequence v2.0", Level N, outcome, elaboration, key skill/knowledge or study design.
- The only hits are the gloss "achievement; merit" for 功 and "level; even; fair" for 平, which are vocabulary.

## A2 · Book 1 wide exercise pictures: CLEARED

- All ten `ex-wide` pictures now print at 171.0 × 76.0 mm inside the item body: pp. 27, 56, 57, 59, 73, 74, 103, 104, 120 and 122 (same pages as before).
- The edge scan puts every one inside the text block: recto right edge 199.7 mm, verso 195.5 mm, the same as text-only pages.
- The tiles and answer rows under them line up with the frame.

## L-A (blocks publication)

**B1 p72: culture inset `b1_u05_culture_panda` runs out of its box and past the text block on the verso (gutter) side.**
- The 文化 box continues from p71 onto verso p72. Its inset (88 × 66 mm, "one size up") keeps the recto x-position: 437–782 px at 100 dpi on both p71 and p72.
- The box and text block shift about 4 mm left on the verso, but the picture does not. Its dashed frame ends at 198.7 mm, against the running-head rule and box edge at 195.7–195.9 mm.
- So it sticks out about 3 mm through the box's right rule into the gutter, and is plain at a glance (L13/L21).
- This is new in this render: the zodiac inset on recto p71 sits correctly, and no other page fails the edge scan.

Fix:
1. Position insets in a continued box fragment relative to the box on that page, not the page's x-position, or cap the inset at the box content width.
2. Re-render and re-run the edge scan.

## L-B

**Outside the acceptance rule (spacing, L13): B1 p120 item 2.**
- The wide photo strip `b1_u08_ex02_photos` and the map inset `b1_u08_ex02_map` under it are about 0.5 mm apart: the frame bottom is at 114.2 mm and the next frame top at 114.7 mm.
- The two frames read as one stacked box, and real art would print nearly touching.
- Fix: give the map inset the item gap (about 4 mm) above it.

**Page fill, all inside the run-lead rule.** Each page has its white at a block or item boundary, the next unit cannot split, and no internal white band of 16 mm or more (widest 14.4 mm, B1 p26).

| Book 1 | ink mm | next | | Book 4 | ink mm | next |
|---|---|---|---|---|---|---|
| p16 | 49.9 | activity | | p27 | 31.7 | 练习 item 1 |
| p26 | 44.0 | item 1 wide picture (≈95 mm) | | p37 | 31.7 | 诵读 |
| p27 | 39.3 | item 4 | | p99 | 44.8 | item 10 (framed model) |
| p43 | 53.3 | item 7, picture-beside row | | p113 | 32.5 | 练习 item 1 |
| p64 | 43.6 | 拓展写作 | | p118 | 35.9 | item 12 head + grid |
| p103 | 58.8 | item 5 wide picture | | p121 | 32.1 | 拓展 |
| p113 | 44.8 | card row | | p133 | 37.6 | sub-item + grid |
| p119 | 46.5 | item 2, wide picture + map | | | | |
| p125 | 45.2 | 拓展 | | | | |

- Since r4, B1 pp. 62, 73 and 106 and B4 pp. 21, 67 and 134 have dropped under 30 mm.
- B1 p103 (58.8 mm by ink, 56.2 mm in the render log) is the page closest to the 60 mm L-A line. Its next unit is a 76 mm picture plus head and tiles, which cannot fit.
- B1 pp. 26 and 119 were re-checked after A2 as asked. The smaller picture still needs more room than the page has, so the cause and acceptance stand.
- Unit last pages: B1 35, 65, 111 and 128 (65–85 % full); B4 36 and 53 (63–66 %). None is below half.
- Book 4 Unit 7, with the changed reading passage, keeps 18 pages and the same page fill as r4. No new break, widow or box issue shows.

## L-C (advisory)

- **Carried from r4:**
  - B1 p27 item 2 uses ○① … ○⑧, a second circle form.
  - B1 p44 (and U3/U7 item 7) has a 5-box grid beside the picture and a 12-box grid below.
  - Panel labels are about 7 pt.
  - Front matter ends short on B1 pp. 3, 6 and 7 and B4 p5.
  - B4 p145 (review checklist) has 38 mm white while one row goes to p146.
- **New:** the imprint English line repeats the band name: "Book 1 · Foundation · Band 1 · Foundation" and "Book 4 · Senior · Band 4 · Senior". Use one, for example "Book 1 · Band 1 · Foundation".
- **New:** the B1 appendix radical table splits 6 rows / 2 rows across pp. 137–138. The header repeats, so this is acceptable, but keeping it together would look cleaner.
- **New, production:** `illustrations/manifest.json`, `prompts.csv` and `PROMPT_PACKAGE.md` still give the ten wide ids as 2126×945 px and "full text width (18 cm)". The b1 render log says "manifest slot_px out of date" for exactly these ten. The ratio is unchanged, so art will still fit, but the stated size is wrong. Sync to 2020×898 px / 17.1 cm before John's Gemini round.
- Fonts are all embedded, Kai is AR PL UKai, and there are no `（（`.

## Sign-off

Reviewer: publication-layout reviewer (independent). Model: Opus 5.5. Date: 21 Dec 2026. PDFs: book1_design.pdf (138 pp, 00:10) and book4_design.pdf (154 pp, 00:12). No commit id is available. Findings: `layout_review_r4b.jsonl` (30 lines: 3 "cleared", 1 L-A, 17 L-B, 9 L-C).

**NOT SIGNED: 1 L-A (B1 p72 culture inset overflows its box and the text block, about 3 mm); 17 L-B (16 page-fill pages inside the acceptance rule, plus B1 p120 stacked-picture spacing outside it); 9 L-C. A1 and A2 are cleared.**
