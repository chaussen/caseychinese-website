# Layout review r4c · Book 1 re-check after the p72 / p120 fixes

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the run lead and layout engineer. Read-only; no repo edits, no git. Model: Opus 5.5. Date: 21 Dec 2026.
Reviewed: `textbooks/design/book1/book1_design.pdf` (138 pp, 21 Dec 00:25) with `run4/render/b1.log` (00:25). Book 4 (`book4_design.pdf`, 00:12) is the file reviewed in r4b, unchanged; its r4b findings carry.

**Verdict: SIGNED.** 0 L-A. 17 L-B, all page fill inside the run-lead acceptance rule (DECISION_LOG E53). 10 L-C (advisory).

## Method

- All 138 pages rendered at 60 dpi and read as 12-up contact sheets. Pages 71, 72 and 120 were read at 100 dpi, and pp. 4, 40, 71, 72 and 102 were measured at 150 dpi.
- Ink-edge scan of every page against the text block (recto 19.9–199.7 mm, verso 16.0–195.7 mm).
- The contract ink-fill script (foot white, widest internal paper-white band) plus a second scan that also counts empty tint.
- Frame-gap measurements under all ten wide exercise pictures.
- `pdftotext` search for curriculum wording, and `pdffonts`.
- The manifest slot fields for the ten wide ids were checked.

## r4b findings

**L-A B1 p72 culture inset: CLEARED.**
- `b1_u05_culture_panda` on verso p72 now sits inside the continued 文化 box. Its dashed frame spans 16.1–194.6 mm, against the box/head rule at about 195.9 mm.
- The zodiac picture on recto p71 is also inside (19.1–200.2 mm overall ink, the box rule included).
- U5 is the only unit whose culture box has two pictures. The other continued culture boxes (pp. 12–13, 86–87, 101–102, 118–119) have one picture each, and all pass the edge scan.

**L-B B1 p120 stacked frames: CLEARED.**
- The photo strip `b1_u08_ex02_photos` frame ends at 114.0 mm. The map inset `b1_u08_ex02_map` frame starts at 118.4 mm, a gap of 4.4 mm.
- The place tiles sit beside the map, and the two pictures now read as separate.

## Wide exercise pictures (pp. 27, 56, 57, 59, 73, 74, 103, 104, 120, 122)

- All ten print at about 171 × 76 mm inside the item body. No page fails the edge scan apart from the full-bleed openers and covers.
- Manifest `slot_mm` / `slot_px` now read 171.0 × 76.0 mm / 2020 × 898 for all ten. The `slot_note` says "same 9:4". The log's "slot_px out of date" line predates the sync (log 00:25:22, manifest 00:25:46).

## L-A

None.

## L-B: page fill, all inside the run-lead rule

The rule: white at a block or item boundary, the next unit cannot split, and no internal white band of 16 mm or more. Every page below meets it. The widest paper-white band in a unit page is 14.4 mm (p26), and every page ends at an item or block boundary.

| Book 1 | foot (log / ink) | next page starts |
|---|---|---|
| p16 | 48.7 / 49.9 | activity box |
| p26 | 44.7 / 44.0 | item 1 + wide picture |
| p27 | 37.4 / 39.3 | item 4 (8-row match) |
| p43 | 49.2 / 53.3 | item 7, picture-beside row |
| p62 | 30.3 / 29.6 | 拓展 header + first card |
| p64 | 43.4 / 43.6 | 拓展写作 (heading + grid) |
| p103 | 56.2 / 58.8 | item 5 + wide picture (nearest the 60 mm line) |
| p113 | 45.6 / 44.8 | 写一写 header + 春 card |
| p119 | 41.7 / 46.5 | item 2, wide picture + map |
| p125 | 46.1 / 45.2 | 拓展 header + 灯 card |

- **Book 4 (carried, unchanged):** pp. 27, 37, 99, 113, 118, 121 and 133.
- **Justification white:**
  - The log lists p18, p62, p93 and p125 with 31–32 mm justification. On those pages it is spread over table rows and block gaps; no single paper-white band reaches 16 mm.
  - p106 and p112 are under 30 mm at the foot.
- **Unit last pages (advisory):** B1 p35 (65 %), p65 (68 %), p111 (85 %) and p128 (69 %). All are over half full.
- **The new plan:** U1 13, U2 15, U3 14, U4 16, U5 15, U6 15, U7 16 and U8 17 pages, 138 in all, the same as r4b. The log reports no headings stranded at a page foot, nothing past the margins, no over-wide lines and no text over pictures.

## L-C (advisory)

**Carried from r4b:**
- B1 p27 item 2 ○①…○⑧.
- The 5-box / 12-box grid pair at B1 p44 (and in U3/U7).
- About 7 pt panel labels.
- Short front-matter pages.
- B4 p145 checklist.
- The imprint repeats the band name ("Book 1 · Foundation · Band 1 · Foundation", and the same in B4).
- The B1 radical table still splits 6/2 across pp. 137–138 (the header repeats).

**Production, partly carried:**
- The ten wide ids now have a correct `slot_mm` / `slot_px`. Their `pixel_size`, `size` and `print_size_mm` still say 2126×945 / 180×80, and each `prompt` still says "full text width (18 cm) but only 8 cm high".
- `prompts.csv` (size column) and `PROMPT_PACKAGE.md` (size table) still give 2126×945.
- The ratio is the same, so art will fit. But anyone generating from the CSV or package sees the old size. Sync before John's Gemini round.

**New:**
- Word tiles or answer rows sit 0.5–2 mm under the wide frame on 9 of the 10 pages: p103/104 tiles, p27 family tiles, p122 "(1)" tiles, p56 matching list. The new 4 mm rule covers only picture-under-picture and picture-beside tables.
- This reads as a caption row and is acceptable. With real art, though, the tiles will nearly touch the image edge. Consider 2 mm.

**Not found in r4b (it was present then too):**
- Pinyin over the first word of a line runs up to about 1.1 mm into the verso inner margin on p4 (本中文书, 16.0 → 14.9 mm) and p40 (张是…/张？, 15.2 mm).
- The earlier render (21:12, then pp. 4, 42 and 52) shows the same overhang.
- It is barely visible. A typesetter would pull the line's pinyin in to the text edge.

**Clean:**
- No curriculum wording (VCAA/VCE/aligned/F–10/Level/study design) anywhere in the text.
- All 13 fonts are embedded.
- No `（（`.

## Sign-off

Reviewer: publication-layout reviewer (independent). Model: Opus 5.5. Date: 21 Dec 2026. PDFs: book1_design.pdf (138 pp, 00:25), book4_design.pdf (154 pp, 00:12, unchanged since r4b). No commit id is available. Findings: `layout_review_r4c.jsonl`.

Under the contract, John's written acceptance of the page-fill L-B (E53 run-lead rule) is still needed for a pass.

**SIGNED: 0 L-A; 17 L-B (10 Book 1 + 7 Book 4 page-fill pages, all inside the run-lead acceptance rule); 10 L-C. The r4b L-A (B1 p72) and the out-of-rule L-B (B1 p120) are cleared.**
