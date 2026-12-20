# Design round 2 · fixes after review2 (20 Dec 2026)

Fix engineer. Wrote only under `textbooks/design/`. No content edits, no git. Final renders: Book 1 156 pages, Book 4 147. Both runs report: 0 Chinese runs outside Kai or headings; headings left at a page foot: none; lines past the bottom margin: none; lines wider than their box (> 1 mm): none. HTML is byte-identical on a re-run (checked with `--html-only` against the full render, both books). `book1/images/` and `book4/images/` hold only `.gitkeep`. PNG checks were made with pdftoppm into /tmp/fx.

## D-B findings

- **DB-01 (text out of its box after quotes)** — fixed: `qbreak()` puts a zero-width space after a closing quote that is followed by an opening quote or a Chinese character, in `zh()` (plain path), `hz()` and the card etymology; `.zh, .hz { overflow-wrap: break-word }` as the safety net (not `anywhere`, which shrinks table min-content). The layout report now checks sideways overflow (any line wider than its own box or the page's text block by more than 1 mm, with page and text). Checked: B1 p8 你/好 cards, B1 p124 recite step 2 (诗里有“春”“门”“新”“岁” now wraps), B4 p38 解 card; report: none.
- **DB-02 (vocabulary word runs into its pinyin)** — fixed: word and pinyin columns are sized per block from the content (longest word at 1 em a character + star + swatch + padding; pinyin measured with the font, wrapping at its spaces, English kept ≥ 26 mm). Checked: B4 p56 (丝绸之路), B1 p127 / U8 vocabulary (新年快乐), B1 p75–76; report: none.
- **DB-03 (headings left at the page foot)** — fixed: every heading (block header, 拓展阅读/写一写 sub-header, front/back section title, appendix heading) is kept with a keep-with-next spacer (24 mm; picture height + 14 mm where a float follows; 30 mm for vocabulary; 70 mm for Book 1 take-home); headings whose next content cannot break are grouped with it (characters + first card row, extension ink bar + first card row inside the frame, recite header + poem, exercises header + first item or pair, speaking header + card). The report's check is rewritten: heading classes bh, act-band, sub-h, after-h, fm-h, apx-h; only content in the heading's own column that is not a heading; flags under 20 mm when the block continues on the next page. Report: none in either book (B1 p75 vocabulary header now has three rows a column under it).
- **DB-04 (部首 radical in Hei)** — fixed: the radical in the chip is a Kai span; 部首 and N画 stay Hei labels. Appendix radical cells were already Kai. `--scan` confirms the chip class holds only 部首 / N画 labels.
- **DB-05 (ruby splits words, pinyin runs together)** — fixed: in `zh()` the characters of one pinyin word (the spaces in the content's own pinyin) are one `nw pw` group, with .08 em between words (.15 em was tested and cost about a page a unit in Book 1). Checked: B1 p3 dear student, p8 card examples, p124 recite.
- **DB-06 (page budget)** — done as far as the Kai sizes allow, then the targets revised:
  - Book 1 cards: cell 30 → 27 mm (numbers stay 7.5 pt), trace boxes 13.5 → 12 mm, card padding 2.5 mm, 例句 label inline with the sentence and its English, card rows one table each; every card is laid out in fixed variants (trace row at the foot or under the cell; English etymology, 组词, 例句 beside the cell or below) measured in WeasyPrint and printed in the shortest. Units 1–4 now three rows a page (82–97 mm); Units 5–8 still two (to 121 mm, longer content). Cards are 86 mm wide, not ≤ 80 mm high: not met, reported each run (limit 82 mm).
  - Book 4 cards: two to a row with one trace glyph + one 10 mm box under the stroke cell and the English etymology beside it when shorter: rows 75–130 → 55–94 mm, three or four rows a page.
  - Recite: the poem panel never breaks and keeps its header; the follow-along steps may go to the next page (B1 U4 p57/58 case). Review say-prompts and follow-along steps are grids (`minmax(0,1fr)`), not multicol.
  - Extension: the ink bar sits inside the frame and keeps the first card row; the writing task may break between box rows; radical-family chips 19 mm in a 2 × 2 grid (DC-05).
  - Speaking + I can may break between statements (the pair table), each heading kept.
  - Front matter flows: Book 1 8 → 6 pages (dear-student Kai in two columns, picture beside the English note; instruction grid kept whole; pinyin page and contents follow on). Book 4 stays 5. The appendix follows the book review without a page break.
  - Prose paragraphs `orphans: 1; widows: 1`.
  - Targets revised in DESIGN_SYSTEM §10 and README with the measured numbers and a block-by-block breakdown (Book 1 Unit 4 and Book 4 Unit 4): main causes are exercise writing boxes (4.5–4.9 pages a unit), Book 1's long cards, full extension cards and Book 1's ruby take-home. New targets: Book 1 15–20 a unit (~155), Book 4 15–18 (~147). Levers left are listed there as decisions for John.
- **DB-07 (near-empty page)** — fixed: the I-can closing line is grouped with the last statement (unit and back matter); the back-matter I-can is set in two columns. Checked B4 p137–138 (the closing line no longer stands alone) and B1 p19–20.
- **DB-08 (unit titles wrap mid-word)** — fixed: the opener band is a fixed table (number · title · 80 mm strip), the title is `nowrap` and steps down only if its characters would not fit; the character chips wrap in the strip. Checked B4 p21 (媒体和流行文化) and p84 (跨文化身份): one line each at 26 pt.

## D-C

- **DC-01** — DESIGN_SYSTEM §0, §4.1, §7.2 (rewritten: two to a row in both books, variants table, measured heights), §8 (characters and extension rows), §10 now say what the render does. §3.3 cell 27 mm; §4.2 keep rule; §12 notes 11–16 describe the new line-break, vocabulary, card, opener, recite and checking rules.
- Also done: DC-04 (front matter), DC-05 (family chips), DC-07 (placeholder brief max 150 mm), DC-08 (《 》 etc. inside English now wrapped in Kai), DC-10 (take-home day column: the cell padding override was the cause; numerals fit).
- DC-03 tried and reverted: `.tb { overflow: hidden }` narrowed every bubble beside the 课文 scene and cost about 0.65 page a unit in Book 1.
- Not done: DC-02, DC-06 (font install), DC-09 (a picture brief change for John).

## Pages per unit (final renders)

| | Front | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | Back | Book |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Book 1 | 6 | 15 | 16 | 17 | 17 | 18 | 18 | 19 | 20 | 10 | 156 (first proof 152) |
| Book 4 | 5 | 15 | 15 | 16 | 16 | 16 | 16 | 18 | 17 | 13 | 147 (was 151) |

Note on Book 1: during the work a variant put ruby example sentences into the card's side column, where WeasyPrint's table min-content made the side column run off the card (U8). Fixed with `table-layout: fixed` on the card's top table; the page-edge test now catches any box that runs off the text block.

## Illustration style (B)

Both manifests: `global_style` replaced with John's STYLE (Book 4: "Teenagers drawn simply and naturally, about seven heads tall"); new fields `style_negative` (STYLE_NEG) and `style_change_2026_12_19`; the old global style text replaced with the new in every prompt that embedded it (B1 110, B4 30); the 13 reference-sheet prompts now start with the new style; in every negative prompt (B1 121, B4 35) and in `global_negative_prompt`, the old style terms (photorealistic, photograph, 3D render, CGI, anime, manga, chibi, oversized eyes, childish cartoon style, toddler proportions, cutesy, glossy advertising look, dark palette, neon colours, cluttered background) are replaced by STYLE_NEG; text, respect and anatomy negatives kept. One B1 scene line "Ink-wash-inspired but in the book's gouache style" → "In the book's ink-and-wash style". Kept on purpose: B1's three option icons (`icon_style`, monochrome line) and B4's two photo items (`b4_u04_opener`, `b4_u04_culture`, `photo_style`, licensed photo preferred). Both prompts.csv regenerated from the manifests (same format: QUOTE_ALL, CRLF). PROMPT_PACKAGE §2 of both books and DESIGN_SYSTEM §12 updated (plus a line for Gemini/chat tools: end the prompt with "Avoid:" + style negative).

## Cast ages (C)

New DESIGN_SYSTEM §13 "Ages across the series" and the same section in both CHARACTERS.md (Book 1 8→9, Book 2 10, Book 3 about 12–13, Book 4 15 per its text). Content questions for John: Book 4 Unit 5 小红 13 (activity model line) vs 15 (same class as 明明); also found: a Book 1 Unit 8 extension card example says 明明今年九岁，小红今年十岁. Pictures keep 小红 at 15 (B4) and 8–9 (B1) until John answers.

## Picture ids, sizes, aspects changed

None. (Checked id, size, aspect, print_size_mm, pixel_size, placement and anchor of every image and reference sheet against the pre-change manifests: identical.)
