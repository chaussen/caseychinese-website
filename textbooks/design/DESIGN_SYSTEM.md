# CFCS 中文课本 · Series Design System v2.0 (Books 1–4)

Art director, design round 2, 19 Dec 2026. One system for all four books. Books 1 and 4 are rendered from it now; Books 2 and 3 later, from the same rules. It replaces `book1/DESIGN_SYSTEM.md` (round 1), whose rules that still hold are carried into this file.

Sources: John's round-2 notes (19 Dec 2026, in `/home/user/run3/design/DESIGN2_BRIEF.md`), the original design in `reference_original/` (covers, band colours, `assets/stroke-cell.js`), and the round-1 design (numbering, headings, tags, illustration rules).

---

## 0. What changed from round 1, and why

| John's point (19 Dec 2026) | Round 1 | Round 2 |
|---|---|---|
| 1. Look at the original design | Not used | The original is the source for the covers (§6), the band colours (§2), the character card and its rainbow stroke cell (§7), the extension's ink frame and the take-home track bars (§8). |
| 2. Old cover, editable; one band colour and one character per band; keep round-1 numbering, headings and tags, merged with the band colour | Full-bleed illustrated cover, cfcs-red title; a different accent per unit; skill pills in fixed teal and brown, 拓展 in purple | The original cover rebuilt in HTML/CSS per band (gradient in the band colour, school name, pigment mark 朱/青/靛/黛, big title 启蒙/初级/中级/高级, years bar), with **one child** in an arch-topped picture window as a placeholder image (§6). One band colour runs the whole book: unit numbers, header tabs and rules, exercise numbers, pills, tints, folios (§2, §5). Round-1 numbering, header tabs, tag shapes and running heads are kept as they were, recoloured. Per-unit accents are dropped. |
| 3. Kaiti for everything a student learns; print fonts only for titles and headings | Kai only in some blocks; proofs fell back to Hei (WenQuanYi) because no Kai was installed | Every learnable Chinese string is set in Kaiti (`AR PL UKai CN` in proofs; 方正楷体 in production). Song/Hei only for the cover title, unit titles, block-header tabs, section titles, table headers and labels (§3). LXGW WenKai is not used for learnable Chinese. |
| 4. Rainbow stroke order on all character cards, as in the original | Empty numbered boxes ("to come") | Every core and extension card carries the original rainbow stroke cell, generated as static SVG in Python from `strokes/stroke-data.json`, exactly as `stroke-cell.js` draws it (§7). |
| 5. Pages too sparse, poster-like; organise for more content, smaller pictures | One column, 20 pt body, cards 2.5 pages, exercises 8+ pages, forced verso openers with blank pages; about 30 pages a unit, 265 in the book | Two-column grid, cards two to a row with the rainbow cell (Book 4 trace boxes under the cell), vocabulary in two or three columns, exercises paired in two columns, culture text beside its picture, take-home as one compact table; smaller picture classes (opener ≤ 120 mm high, 课文 scene one column); no blank padding pages. Measured: Book 1 15–20 pages a unit, Book 4 15–18 (§10 gives the numbers and why the first targets of 12–14 and 10–12 are not met). |
| 6. Render Book 1 and Book 4 to compare the two ends | — | Sizes, card grids, picture classes and page targets are specified for both ends (§3.3, §8, §9, §10). |

---

## 1. Ground rules (carried from round 1)

- Content is the JSON (`textbooks/content_bN.json`). Design never edits content, never parses prose for meaning, never adds words a content field does not hold. The only words Design owns are the fixed bilingual block headers (§5.2), the cover and page furniture (§6, §4.3) and labels such as 第N题.
- Block order on the page is the order of `unit.blocks`.
- Pictures carry no text. Any Chinese, pinyin, English or number that goes with a picture is set in type by the layout.
- Every picture has a stable id in `bookN/illustrations/manifest.json` and lives at `bookN/images/<id>.png`; a missing file is drawn as a labelled placeholder (§11).
- Student edition only: `answer`, `answer_note`, `script_zh` (listening scripts), `purpose`, `s_support*` and teacher notes are never printed.
- One accent hue per book (the band colour). Tints and rings of that hue are the only variation. Ink, not a second hue, marks the extension.

---

## 2. Band colours

Taken from the original `assets/textbook.css` (oklch), converted to sRGB hex for print and WeasyPrint. *Accent* is the band colour; *deep* is for any coloured text and for header bars; *tint* is the box ground; *tint2* is the stronger tint for pills and table heads; *ring* is the accent at about 30 % on paper, for hairlines, dashed borders and 田字格 guides.

| Band | Book | Pigment | Accent | Deep | Tint | Tint2 | Ring |
|---|---|---|---|---|---|---|---|
| 1 | 启蒙 Foundation | 朱 zhū Cinnabar | `#C0432B` | `#82210E` | `#FFEBE3` | `#FFD5C5` | `#E9BFB5` |
| 2 | 初级 Elementary | 青 qīng Celadon | `#217969` | `#045248` | `#E1F5F0` | `#C1EAE0` | `#B7D1C9` |
| 3 | 中级 Intermediate | 靛 diàn Indigo | `#2D62AF` | `#183E7D` | `#E6F1FF` | `#CCE1FF` | `#BAC9DF` |
| 4 | 高级 Senior | 黛 dài Aubergine | `#833A7B` | `#5D2255` | `#FAEBF7` | `#F3D5ED` | `#D6BDCF` |

oklch sources: B1 accent 0.555/.165/33, deep 0.405/.135/33, tint 0.958/.028/40, tint2 0.910/.058/40; B2 0.520/.085/178, 0.395/.070/180, 0.955/.022/178, 0.905/.045/178; B3 0.500/.135/258, 0.375/.115/260, 0.955/.024/258, 0.905/.050/258; B4 0.470/.130/332, 0.360/.110/333, 0.955/.022/332, 0.905/.046/332.

**Neutrals (all bands)**

| Token | Hex | Use |
|---|---|---|
| `paper` | `#FDFAF6` | Screen page ground; card cells; the stroke-number halo is `#FFFDF8` (as in `stroke-cell.js`) |
| `paper-2` | `#F7F4EE` | Neutral panels: character cards, speaking card, word banks, recognise row |
| `paper-3` | `#F0ECE5` | Deepest neutral (screen background, zebra in neutral tables) |
| `ink` | `#2A241F` | All body text; the extension frame and 拓展 badge |
| `ink-soft` | `#5C5550` | English, pinyin lines, secondary text |
| `ink-faint` | `#8B8580` | Captions, trace glyphs (at 35 %), metadata |
| `rule` | `#D9D3CC` | Hairlines, item separators |
| `rule-soft` | `#E6E2DC` | Lighter separators |

CSS custom properties (one set per book, on `body[data-band]`): `--ac` accent, `--ad` deep, `--at` tint, `--at2` tint2, `--ar` ring, plus the neutrals. Keep the round-1 names `--ac --ad --at` so existing rules carry over.

**Where the band colour goes**

| Element | Colour |
|---|---|
| Cover ground | gradient deep → accent (§6) |
| Unit number circle (opener), block-header tab, header rule | accent fill / accent rule, white text in the tab |
| Exercise number circles | accent fill, white numeral |
| Running head (recto) | deep; verso in ink-soft |
| Folio | ink numeral in a tint circle |
| Skill pill 听说 | tint2 ground, deep text, ear icon |
| Skill pill 读写 | deep ground, white text, pencil icon |
| 拓展 badge and the extension panel frame and header bar | ink (not accent), as in the original |
| Vocabulary zebra, culture ground, recite panel, I-can panel, review box | tint; borders ring |
| Character-card cell border | accent 1 pt; 田 cross dashed in ring |
| Writing 田字格 (exercises, trace rows) | border deep .75 pt, dashed cross in ring |
| Take-home header bars | 听说 bar accent, 读写 bar deep (original `.track__head`) |
| Table heads (vocabulary, appendix) | tint2 ground, deep text |
| Coloured text of any kind | deep only, except text ≥ 14 pt bold, which may be accent |

**Contrast** (WCAG, checked): deep on white ≥ 9.1 : 1 and deep on tint ≥ 8.0 : 1 for every band; accent on white ≥ 5.1 : 1; white on accent ≥ 5.1 : 1. Book 1 accent on tint is 4.47 : 1, so small coloured text on a tint is always deep.

**Exceptions:** Book 1 Unit 3 teaches colour words; colour swatches beside 红 黄 蓝 绿 白 黑 use the true colours (#D62828, #F2C300, #1F5FBF, #2E9B47, white with an ink outline, #1A1A1A). Pictures use natural colours, never the band colour as a theme.

---

## 3. Typography

### 3.1 The Kaiti rule

**Everything a student reads to learn Chinese is set in Kaiti.** Song or Hei is allowed only for titles and headings that are page furniture.

Kaiti (learnable) — every Chinese string from these content fields, at any size:

- 课文: `line_zh`, `paragraphs_zh`, the 课文 title and setting line, `speaker_zh` in the dialogue rows, `after_tasks`.
- Recite: `title_zh`, `lines`, `follow_along` Chinese, `appreciation_prompt` (Book 4).
- Character cards: the trace glyphs, the 组词 compounds, `example_sentence.zh`, `etymology.zh`; the recognise row; radical-corner characters, `explain_zh` and family chips. (The big stroke cell is drawn from Make Me a Hanzi outlines, which are themselves Kai shapes from Arphic UKai/UMing, so it matches.)
- Vocabulary words; picture-card labels; 词语 chips in word banks.
- Exercises: `label_zh`, `prompt_zh`, stems, options, word banks, questions, reorder tiles, true/false labels 对/不对, model sentences.
- Culture `body_zh`, `terms`, `glossed`; activity `title_zh`, steps, `say_model`, `minimum`; speaking `model.zh`; I-can statements and `closing_line_zh`; take-home `task_zh`; extension reading title and paragraphs, writing task and scaffold; review `read_chars`, `say_prompts`, `find_task`, `recycle_words`.
- Front matter: dear-student paragraphs, conventions Chinese, the pinyin page's example characters, the instruction-character grid; contents rows' 课文 and recite titles. Back matter: every Chinese character and word in the review and the appendix tables.

Song (headings, production Source Han Serif SC Heavy/Bold): cover title 启蒙…, unit titles on the opener and in running heads, block-header tabs (诵读, 课文, 练习…), front/back-matter section titles (目录, 附录…), the cover's series line.

Hei (labels, production Source Han Sans SC Medium): skill pills 听说/读写, 拓展 badge, stroke-count and 部首 chips, table column heads, small furniture labels (字源, 记一记, 组词, 例句, 读后). These are labels, not learning text.

No faux bold on Kai (UKai has one weight). Emphasis in Kai is colour (deep) or size. `must_know` words are marked by a small star, not by weight.

### 3.2 Font stacks

| Role | Production face | CSS stack (proof fallbacks last) |
|---|---|---|
| KAI — all learnable Chinese | **方正楷体简体 FZKai-Z03S** (licensed for print; alternative 华文楷体 STKaiti) | `"FZKai-Z03S", "FZKai-Z03", "STKaiti", "KaiTi", "AR PL UKai CN", serif` |
| SONG — Chinese titles and headings | Source Han Serif SC Heavy / Bold | `"Source Han Serif SC", "Noto Serif CJK SC", "Songti SC", "WenQuanYi Zen Hei", serif` |
| HEI — Chinese labels | Source Han Sans SC Medium | `"Source Han Sans SC", "Noto Sans CJK SC", "WenQuanYi Zen Hei", sans-serif` |
| PY — pinyin | Andika (single-storey ɑ ɡ, stacked ǖǘǚǜ) | `"Andika", "Andika New Basic", "DejaVu Sans", sans-serif` |
| ENH — English headings, labels, numerals, folios | Nunito ExtraBold/Bold (round 1, kept) | `"Nunito", "Inter", "DejaVu Sans", sans-serif` |
| ENB — English body | Books 1–2 Andika; Books 3–4 Source Serif 4 (the original's body face, more mature for teens) | B1–2 `"Andika", "DejaVu Sans", sans-serif`; B3–4 `"Source Serif 4", "DejaVu Serif", "Liberation Serif", serif` |
| NUM — stroke-order numerals in the stroke cell | Schibsted Grotesk 800 (as `stroke-cell.js`) | `"Schibsted Grotesk", "Inter", sans-serif` (Inter ExtraBold is installed) |

`AR PL UKai CN` gives standard mainland forms and is the proof Kai. **Never use LXGW WenKai for learnable Chinese**: its forms follow a Japanese base in places. Only WenQuanYi Zen Hei is installed as a non-Kai CJK face, so proofs show headings in Hei; that is acceptable for headings only.

Chinese punctuation is full-width and obeys 标点禁则 (no 。，、；：？！” at line start, no “ at line end). `＿＿` renders as a 3-character underline, or as one 田字格 box where the answer is one character (Book 1).

### 3.3 Sizes (print, pt) — Book 1 and Book 4

Books 2 and 3 are provisional: Book 2 takes Book 1's sizes less about 1 pt for Kai body; Book 3 takes Book 4's plus about 1 pt. Confirm when they are rendered.

| Element | Book 1 (ages 5–8) | Book 4 (ages 14–16) |
|---|---|---|
| Cover title (Song 900) | 88 pt, pinyin ruby .17 em | 88 pt, pinyin ruby .17 em |
| Unit title zh on opener (Song) | 30 pt, ruby 11 pt where a pinyin field exists | 26 pt |
| Unit title en | 15 pt Nunito ExtraBold | 13 pt |
| Block-header tab zh (Song, white) | 14 pt | 12 pt |
| Block-header en (Nunito small caps) | 9.5 pt | 8.5 pt |
| 课文 / 拓展阅读 Kai | 16 pt, ruby 9 pt, line height 2.15 | 12 pt, line height 1.85, no ruby (rescue pinyin as content gives it, 7.5 pt) |
| 课文 / reading title (Kai, deep) | 18 pt, ruby 9 pt | 14 pt |
| Dialogue speaker name (Kai, deep) | 12 pt, pinyin 8.5 pt below | 10.5 pt |
| Recite lines Kai | 20 pt, ruby 10 pt; steps to 18/16 pt for long lines (line never wraps) | 15 pt, centred, line height 1.9 |
| Character card: stroke cell | 27 mm (30 mm in the first proof; numbers stay 7.5 pt) | 24 mm |
| Card pinyin (Andika bold, deep) / meaning en | 13 pt / 9 pt | 10.5 pt / 8 pt |
| Card etymology zh / en | Kai 10.5 pt / 8 pt | Kai 9.5 pt / 7.5 pt |
| Card compounds / example | Kai 13 pt, pinyin 8.5 pt / Kai 13 pt, ruby 8.5 pt | Kai 11 pt, pinyin 7.5 pt / Kai 11 pt |
| Recognise row glyph | Kai 24 pt in 13 mm circles, pinyin 9 pt | Kai 16 pt in 10 mm circles, pinyin 7.5 pt |
| Vocabulary word / pinyin / en | Kai 15 pt / 9.5 pt / 8.5 pt | Kai 11.5 pt / 8 pt / 8 pt |
| Exercise prompt zh / en | Kai 14 pt, ruby 9 pt / 8.5 pt italic | Kai 11.5 pt / 8 pt italic |
| Exercise stems, options | Kai 15 pt, pinyin 9 pt | Kai 11.5 pt |
| Culture body zh / en | Kai 14 pt, ruby 9 pt / 9 pt | Kai 11.5 pt / 8.5 pt |
| Activity steps, speaking model, I-can | Kai 14 pt, ruby 9 pt; en 8.5 pt | Kai 11.5 pt; en 8 pt |
| Take-home task zh / pinyin / en | Kai 13 pt / 8.5 pt / 8 pt | Kai 11 pt / — / 8 pt |
| English body (front matter, glosses) | 9.5 pt, leading 13 pt | 9 pt, leading 12 pt |
| Labels, pills, chips | 8.5 pt | 7.5 pt |
| Writing boxes | 田字格 14 mm | 方格 9 mm (稿纸), 20 to a row |
| Minimum anywhere | 8 pt (pinyin over learnable text ≥ 8.5 pt) | 7.5 pt |

Ruby is one syllable per character, styled as an inline table (round-1 implementation, kept, §12). Pinyin appears only where content supplies a pinyin field; Book 4's pinyin withdrawal is the content's, not the layout's.

---

## 4. Page, grid and furniture

### 4.1 Page and grid

| Item | Value (all books) |
|---|---|
| Trim | A4 portrait, 210 × 297 mm; bleed 3 mm (PDF page box 216 × 303 mm with an A4 TrimBox) |
| Margins | top 14 mm · bottom 15 mm · inside 17 mm · outside 13 mm |
| Text block | 180 × 268 mm |
| Columns | **2 × 88 mm**, 4 mm gutter (the default, and character cards in every book); **3 × 57.3 mm**, 4 mm gutters (picture insets, vocabulary in Book 4); 4 × 42 mm (chips, small tables) |
| Vertical rhythm | Block gap 5 mm (B1) / 4 mm (B4); header tab 7 mm high with 4 mm above and 2 mm below; box padding 3 mm (B1) / 2.5 mm (B4) |
| Running head | 7 mm from the top trim, 8.5 pt Hei. Verso: 第一册 · 启蒙 Foundation (ink-soft). Recto: 第 N 课 · `title_zh` `title_en` (deep) |
| Folio | Bottom outside corner, 9 pt Nunito ExtraBold in a 7 mm tint circle, 7 mm above the bottom trim |

### 4.2 Pagination

- A unit starts on a fresh page, either side. **No forced verso, no blank padding page** inside the book. If the total is not a multiple of 4 for printing, blank pages go at the very end only.
- A heading (block header, activity band, 拓展阅读 / 写一写 sub-header, section title) is never left at a page foot: it keeps at least 24 mm of its own content under it, and more where the next thing cannot break (the height of a floated picture plus 14 mm, a recite poem, a first card row, a first exercise item or pair, 70 mm for Book 1's take-home table). The render checks this on every run: any heading with under 20 mm of its own content below it, whose block goes on to the next page, is listed.
- How (WeasyPrint ignores `break-after: avoid` before tinted boxes, tables and floats): the heading and a spacer of that height sit in one `break-inside: avoid` group; the spacer's equal negative bottom margin then lets the content run up under the heading. Where the first content cannot break (a card row, a recite poem, an exercise item), heading and content are one group.
- Breaks are allowed between card rows, vocabulary rows (columns keep flowing), exercise items or item pairs, culture paragraphs, take-home day rows, appendix rows. Never inside a card, an exercise item, a dialogue turn, a recite poem, a take-home row or a writing-box row.
- Fill pages: a block that fits in the space left starts there; do not push it to a new page to look tidy. Where a two-column row of items would leave one column empty at a page foot, the next narrow item fills it.

### 4.3 Implementation notes for WeasyPrint

- Card rows, picture-beside-text and paired exercise rows: CSS grid (`grid-template-columns: 1fr 1fr` or `repeat(3, 1fr)`, gap 4 mm) with `break-inside: avoid` on each cell, so rows break cleanly between pages.
- Long lists (vocabulary, appendix): `column-count: 2` (Book 1) or `3` (Book 4), `column-gap: 4mm`, `break-inside: avoid` on each row.
- Pictures beside text: grid cells (fixed picture column) rather than floats where the text holds ruby; a float is fine for the 课文 scene in prose.

---

## 5. Numbering, headings and tags (round 1, kept and recoloured)

### 5.1 Unit numbering
- Opener: unit number as 第一课 … 第八课, Song 900 white, 13 pt, in a 20 mm accent circle (Book 4: 18 mm); unit `title_zh` and `title_en` beside it.
- Running heads and folios as §4.1. Contents rows open with the same circle at 9 mm.

### 5.2 Block headers
Header tab: rounded-top tab (radius 2.5 mm, 7 mm high) in the accent, holding a 5 mm white icon and the Chinese header (Song, white); the English header beside the tab (Nunito bold small caps, ink-soft); a 1 pt accent rule under the whole width of the block (or its column, when two blocks share a row). Fixed words:

| `type` | zh | en | icon |
|---|---|---|---|
| `review` | 复习 | Review | star-loop |
| `recite` | 诵读 | Read Aloud | seal (accent) |
| `characters_core` | 写一写 · 认一认 | Write It · Know It by Sight | 田 / eye |
| `vocabulary` | 词语 | Words | — |
| `text` | 课文 | Text | open book |
| `culture` | 文化 | Culture | lantern |
| `exercises` | 练习 | Exercises | pencil |
| `activity` | 活动 | Activity | two figures |
| `speaking` | 说一说 | Speaking | speech |
| `i_can` | 这一课我会 | What I Can Do Now | star |
| `take_home` | 带回家 | Take Home | house |
| `extension` | 拓展 | Going Further | stair (white on the ink bar) |

The extension header is the original's dark **ink** header bar (full width, white text), not an accent tab, so the whole extension reads as the optional end-of-unit section.

### 5.3 Tags and numbers
- **Exercise number:** 7 mm accent circle, white Nunito ExtraBold 10 pt (Book 4: 6 mm, 9 pt).
- **Skill pills** at the right of the item's number row: 听说 (tint2 ground, deep text, ear icon), 读写 (deep ground, white text, pencil icon). Hei 8.5 pt (B4 7.5 pt), radius 2.5 mm.
- **拓展 badge:** ink ground, white Hei, stair icon; on `stream: "L"` items beside the number, on `tier: "L"` vocabulary rows at the row end, on the take-home 读写 column head.
- **Follow chip:** `← 第N题`, ring outline, deep text, for `follows` items.
- **Card chips:** `N画` and `部首 X` on tint2, Hei 8.5 pt. `字源` (documented etymology, seal icon) or `记一记` (mnemonic, bulb icon) label: never one for the other.
- **Anchor star:** small accent star at the top-left of the anchor card.

### 5.4 Icons
Simple two-tone line icons drawn as vector by the layout (never generated), 5 mm in tabs, 4 mm inline, stroke 1 pt, rounded joins, in deep (or white on a filled tab). No icon contains a letter or a character. Tick boxes: 4.5 mm rounded squares, .75 pt ink-soft.

---

## 6. Covers

The original covers (`reference_original/Band N - *.html`, `.cover` in `assets/textbook.css`), rebuilt as editable HTML/CSS, with one addition: **one child** in an arch-topped picture window. Every word is type; the only image is the child (manifest id `bN_cover`, placement `cover`).

Reading of John's "each band has a band color and one character": the original covers each carry one pigment character (朱 青 靛 黛) and the published 中文 series he photographed (`assets/zhongwen-series.png`) carries one child per cover. The cover keeps both: the pigment character in its box at the top right, and one child in the window.

### 6.1 Geometry (A4, measured from the trim; ground bleeds 3 mm)

| Zone | Position | Content and style |
|---|---|---|
| Ground | full bleed | `linear-gradient(160deg, deep 0%, accent 78%)`; overlay of white hairlines every 10 mm at 4.5 % opacity and a soft white radial highlight (16 %) centred at 86 % / 8 %. Print: plain rgba overlays (no blend modes). |
| Padding | 20 mm top and sides, 18 mm bottom | |
| Top row | y 20–42 mm | Left: school name `CASEY FOUNDATION CHINESE SCHOOL`, Nunito 700, 10.5 pt, caps, tracking .06 em, white 92 %; below it the Chinese name `凯西中文学校` (from the original; to confirm) in Hei 500 9.5 pt, tracking .18 em, white 80 %, with pinyin ruby in Books 1–2. Right: **pigment mark**, a 20 × 20 mm box, 1.5 pt white-60 % border, 2 mm radius, the pigment character in Song 900 30 pt white; under it pinyin (Nunito 600 8.5 pt, tracking .14 em) and the English pigment name (Nunito 7.5 pt caps, tracking .22 em, 80 %). |
| Picture window | x 37–173 mm, y 46–182 mm | **136 × 136 mm**, arch top: `border-radius: 68mm 68mm 4mm 4mm`; 1.2 mm white keyline (85 %). The child picture fills it (`object-fit: cover`). Placeholder: tint ground with the usual id/size/brief label. |
| Title block | y 188–252 mm, left aligned | Series line `中文课本　CHINESE  LANGUAGE  SERIES`, Hei 500 10.5 pt, tracking .42 em, 85 %; 4 mm gap; title (启蒙 / 初级 / 中级 / 高级) in Song 900 88 pt, tracking .06 em, with pinyin ruby (Nunito 600, .17 em, 82 %); subtitle `Band N · Name` in Nunito 800 22 pt; English line `Chinese Language Textbook · Simplified · Putonghua` in ENB italic 11.5 pt, 86 %. |
| Bottom bar | rule at y 258 mm; text to y 272 mm | .75 pt white-32 % rule; left: years (Nunito 700 12.5 pt); right: alignment line(s), Nunito 600 8.5 pt, right-aligned, max 62 % width. |

All text is white on the gradient (white on accent ≥ 5.1 : 1 for every band).

### 6.2 Per-band values (from the original covers)

| Band | Pigment | Title + ruby | Subtitle | Years | Alignment line |
|---|---|---|---|---|---|
| 1 | 朱 zhū · Cinnabar | 启蒙 qǐ méng | Band 1 · Foundation | Prep – Year 2 | Aligned to and exceeding VCAA Foundation–Level 2 / F–10 Sequence v2.0 |
| 2 | 青 qīng · Celadon | 初级 chū jí | Band 2 · Elementary | Year 3 – 4 | Aligned to and exceeding VCAA Levels 3 & 4 / F–10 Sequence v2.0 |
| 3 | 靛 diàn · Indigo | 中级 zhōng jí | Band 3 · Intermediate | Year 5 – 6 | Aligned to and exceeding VCAA Levels 5 & 6 / F–10 Sequence v2.0 |
| 4 | 黛 dài · Aubergine | 高级 gāo jí | Band 4 · Senior | Year 9 – 10 | Aligned to VCAA Levels 9 & 10 · F–10 Sequence v2.0 / 读写作业 includes VCE-style preparation |

Book 4's years follow the current series (ages about 14–16, VCAA 9–10, towards VCE); the original cover said Year 7–10. These strings are series furniture, held in one table in the render script.

### 6.3 The cover child (one per band)
- One child from that book's own cast, the age of the book's readers, alone, three-quarter or full length, centred, waving or doing something that fits the band; head in the upper middle; the top-left and top-right corners plain sky (the arch cuts them).
- Book 1: Mingming (8, the voice of every speaking model) arriving at Saturday Chinese school. Book 4: a teenager (about 15) from Book 4's cast, in a mature register (no waving cartoon pose): e.g. on the school steps with a book, or at a festival or a library. Books 2–3: a child of 9–10 and 11–12.
- Keep large areas of the band colour out of the picture so the figure stands out from the cover around the window. Same illustration style as the rest of that book.
- Placement `cover`: 136 × 136 mm, 1606 × 1606 px, 1:1.

### 6.4 Title page and imprint
Page 2: the original's imprint/colophon in ink on paper (school, series, band, edition, date, ISBN when assigned), with the pigment mark at 12 mm in the band colour. Page 3 starts the front matter.

---

## 7. Character card and the rainbow stroke cell

### 7.1 The stroke cell (exactly as `reference_original/assets/stroke-cell.js`)

Data: `strokes/stroke-data.json` (`{"字": {"s": [path d…], "m": [[[x, y]…]…]}}`, Make Me a Hanzi via hanzi-writer-data, 1024 units, Y up; Arphic Public License — credit it in the imprint).

Rules, unchanged from the original:
1. **Palette:** stroke *i* of *n* gets `hsl(8 + t·282, 70%, 45%)` with `t = i/(n−1)` (t = 0 when n = 1), hue rounded to 0.1. Strokes are filled paths, drawn in order inside `<g transform="translate(0,900) scale(1,-1)">`.
2. **Number placement:** each number starts at its stroke's first median point, `(m[0][0], 900 − m[0][1])`; 90 iterations of pairwise relaxation (push apart by `(R − d)/2` when closer than R = 96), each iteration followed by a 6 % pull back toward the start point; then clamp to 48…976.
3. **Number style:** plain numeral, no circle, filled in its stroke's colour, weight 800, centred on the point, with a round-joined halo of `#FFFDF8`, stroke width 15 (at font size 80).
4. Static inline SVG in every cell (no JS), viewBox `0 0 1024 1024`.

One permitted change, for readability in print: **numbers never print smaller than 7.5 pt (Book 1) or 7 pt (Book 4).** The font size is `max(80, ceil(min_pt · 25.4/72 / cell_mm · 1024))` units, and the halo width, R and the clamp margin scale by the same factor (`k = size/80`), so the layout of numbers is the original's, only larger. Book 1 (27 mm cell, 7.5 pt) gives 101 units; Book 4 (24 mm, 7 pt) gives 106 units.

Two WeasyPrint details (tested in the proof environment, 19 Dec 2026): WeasyPrint ignores `paint-order` and `dominant-baseline`, so draw each number twice — first the halo text (fill and stroke `#FFFDF8`), then the coloured numeral on top — and put y at the point plus 0.35 × font size. Write the colours as hex.

Reference implementation (Python, matches `stroke-cell.js`):

```python
import math, colorsys

def stroke_palette(n):
    out = []
    for i in range(n):
        t = 0 if n <= 1 else i / (n - 1)
        r, g, b = colorsys.hls_to_rgb(round(8 + t * 282, 1) / 360, 0.45, 0.70)
        out.append('#%02x%02x%02x' % (round(r * 255), round(g * 255), round(b * 255)))
    return out

def layout_numbers(medians, R=96, lo=48, hi=976):
    orig = [[m[0][0], 900 - m[0][1]] for m in medians]
    pos = [p[:] for p in orig]
    for _ in range(90):
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                d = math.hypot(dx, dy) or 0.01
                if d < R:
                    push = (R - d) / 2; dx /= d; dy /= d
                    pos[i][0] -= dx * push; pos[i][1] -= dy * push
                    pos[j][0] += dx * push; pos[j][1] += dy * push
        for i in range(len(pos)):
            pos[i][0] += (orig[i][0] - pos[i][0]) * 0.06
            pos[i][1] += (orig[i][1] - pos[i][1]) * 0.06
    return [[max(lo, min(hi, x)), max(lo, min(hi, y))] for x, y in pos]

def stroke_cell_svg(ch, data, cell_mm, min_pt):
    fs = max(80, math.ceil(min_pt * 25.4 / 72 / cell_mm * 1024)); k = fs / 80
    cols = stroke_palette(len(data['s']))
    paths = ''.join(f'<path d="{p}" fill="{cols[i]}"/>' for i, p in enumerate(data['s']))
    nums = ''
    for i, (x, y) in enumerate(layout_numbers(data['m'], 96 * k, 48 * k, 1024 - 48 * k)):
        a = (f'x="{x:.0f}" y="{y + 0.35 * fs:.0f}" text-anchor="middle" font-size="{fs}" '
             f'font-weight="800" font-family="Schibsted Grotesk, Inter, sans-serif"')
        nums += (f'<text {a} fill="#fffdf8" stroke="#fffdf8" stroke-width="{15 * k:.0f}" '
                 f'stroke-linejoin="round">{i + 1}</text><text {a} fill="{cols[i]}">{i + 1}</text>')
    return (f'<svg class="strokediagram" viewBox="0 0 1024 1024" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{ch} stroke order"><g transform="translate(0,900) scale(1,-1)">'
            f'{paths}</g><g class="nums">{nums}</g></svg>')
```

Cell: square, paper ground, 1 pt accent border, 1.5 mm radius, the 田 cross dashed in ring (no diagonals); the SVG fills the cell above the cross. Every card character is in `stroke-data.json` (464 characters); if one is ever missing, the cell shows the Kai glyph in ink and the build warns.

### 7.2 Card anatomy

Shell: paper-2 ground, .75 pt rule border, 2.5 mm radius, padding 2.5 mm (Book 1) / 2.2 mm (Book 4).

**Both books: two cards to a row, 86 mm wide.** (Round 2's first proof put Book 4 three to a row in this document but rendered two: Book 4's etymologies run 3–4 lines, and a 57 mm card made rows about 120 mm high. Two to a row is the decision; this section now says what the render does.)

At the top left the rainbow stroke cell (Book 1 27 mm, Book 4 24 mm); beside it pinyin (Andika bold, deep: B1 13 pt, B4 10.5 pt) + `meaning_en`, the chips `N画` · `部首 X` (the radical itself in Kai, the label in Hei), the 字源/记一记 label and `etymology.zh` (Kai: B1 10.5 pt, B4 9.5 pt). The rest is placed by **one of a few fixed variants, chosen per card by measurement** (`measure_cards()` lays every card out in each variant its book allows and prints the shortest; deterministic):

| Variant | Trace boxes | Beside the cell (under 字源) | Full width below |
|---|---|---|---|
| `row` (Book 1 only) | one row at the foot: two trace glyphs + four empty 12 mm 田字格 | — or `etymology.en` | `etymology.en`, 组词, 例句 |
| `under` | under the stroke cell, two a line (Book 1: two trace glyphs + four empty 12 mm 田字格 in three lines; Book 4: one trace glyph + one empty 10 mm 方格) | `etymology.en`, and 组词 and 例句 when that makes the card shorter | whatever is not beside the cell |

- 组词: Kai (B1 13 pt, B4 11 pt) with pinyin and English after each word, label inline. 例句: label inline with the sentence (Kai with ruby in Book 1, B4 Kai 11 pt), the English after the sentence on the same line where it fits.
- Measured heights (20 Dec 2026 render): Book 1 82–121 mm (three rows a page in Units 1–4, two in Units 5–8, whose etymologies and sentences are longer); Book 4 55–94 mm, most under 77 mm (three or four rows a page). The render prints the tallest card and every card over its book's limit (82 mm Book 1, 75 mm Book 4) on each run.
- Seven core cards = four rows (the last row: one card beside the recognise panel). Thirteen core cards in Book 4 = seven rows (the last row one card + the recognise panel).

**Extension cards** use the same card at the same size, inside the extension panel. No separate compact table (as the original: one shape, not two).

**Recognise row** (认一认): paper-2 strip with a dashed ring border, eye icon and label; the eight R characters in circles (B1 13 mm, Kai 24 pt; B4 10 mm, Kai 16 pt) with pinyin under each (sourced as round 1: from the book's own aligned vocabulary, compound and 课文 pinyin). No writing boxes.

No pictures on character cards.

---

## 8. Dense page grid, block by block

Default: two columns. "Full" = full text width (180 mm); "col" = one 88 mm column; "third" = 57.3 mm.

| Block | Book 1 layout | Book 4 layout | Typical height B1 / B4 |
|---|---|---|---|
| **Opener** | `opener` picture 216 × 120 mm bleeding top/left/right; under it a 26 mm band: number circle, `title_zh` (Song 30 pt), `title_en`; then a 12 mm strip: the seven core characters as Kai chips (9 mm tint squares, Kai 18 pt), recite title and 课文 title (Kai). The unit's first blocks follow on the same page. | `opener` 216 × 108 mm; band 22 mm; strip lists core characters (Kai 13 pt chips) and the 课文 and recite titles. | 158 mm / 138 mm (the rest of the page holds content) |
| **复习 Review** | Tint box, full: left two-thirds = `read_chars` circles (12 mm, Kai 22 pt), `recycle_words` chip strip, `say_prompts` as chips in two columns, `find_task` line with its pill; right = the `spot` person picture (Units 2–3) or nothing. | Same box, no picture; Kai 12 pt; say-prompts in two columns. | 45–55 / 30–40 mm |
| **诵读 Recite** | Tint panel, ring border. Left two-thirds: title (Kai 18 pt, ruby), author · dynasty, lines centred (Kai 20 pt, ruby 10, a thin accent rule at the left for `kind: classical`). Right third: `inset` picture, under it `gloss_en` (8.5 pt italic) and `follow_along` as three numbered steps. | Same split: lines Kai 15 pt left; right third: `gloss_en`, `appreciation_prompt` (Kai 11.5), follow-along; an `inset` picture only if Book 4's manifest has one. | 95 / 70 mm |
| **写一写 · 认一认 Characters** | Cards two to a row (§7.2), recognise row. | Cards two to a row (§7.2: trace boxes under the cell), recognise row. | 2–2.5 pages / 1.7–2 pages (measured) |
| **词语 Vocabulary** | Two columns (`column-count: 2`); row = [11 mm card thumbnail when a picture card exists (Units 5–8)] word (Kai 15) · pinyin · English; zebra tint; ★ for `must_know`; 拓展 badge and ink-soft text for `tier: "L"`; `note_en` as a 7.5 pt line under its row. Unit 4: the `scene` body figure sits at the top of the right column; rows flow around it. | Three columns; Kai 11.5 · pinyin 8 · English 8; row about 6 mm. | 43 rows ≈ 0.85 page / 50 rows ≈ 0.45 page |
| **课文 Text** | `scene` picture (88 × 66 mm) at the top of the outside column (a busy scene is `wide`, full width above the text, §9); title, setting zh/en and the first lines beside it. Dialogue: rows of [avatar 13 mm + speaker name, 22 mm] [line Kai 16 pt with ruby, in a speech-bubble ground: speaker 1 tint, speaker 2 paper-2, speaker 3 tint2 at 50 %, teacher paper-2 with ring border]. Prose: Kai 16 with ruby, 2-character indent, full width under the scene. `after_tasks` as a "读后" panel, questions in two columns. | `scene` at the top of the outside column (Book 4 may use a photo-style picture); dialogue as the original script: name column 16 mm (Kai 10.5, deep) | speech Kai 12, rows separated by a soft rule, no bubbles; prose Kai 12 with 2-character indent; 读后 questions in two columns. | 1.1 pages / 1.2 pages |
| **文化 Culture** | Tint box, 2 mm accent left edge. Text (body_zh Kai 14 with ruby, then body_en) in two-thirds; `inset` picture in the right third, or — when the picture is a `scene` (U2 family tree, U3 hand counting, U5 zodiac) — text and picture in two equal columns. `terms` and `glossed` as a two-column mini-glossary under the body. U5: two pictures in the right column, stacked. | Two-thirds body_zh (Kai 11.5) + right-third `inset`; body_en in two columns under it; terms as a 3-column table. | 0.6 / 0.55 page |
| **练习 Exercises** | Items flow in **pairs**: consecutive *narrow* items sit side by side (left, right, in item order); *wide* items span both columns. Narrow: `listen_answer` (≤ 4 options), `match` (≤ 6 pairs), `choose`, `true_false`, `ask_answer`, `translate`, `speak`, `read_answer` (≤ 3 questions), `fill_blank` with stems ≤ 12 characters. Wide: `listen_point` (picture cards 26 mm, six to a row; word tiles four to a row in a column if words), `reorder`, `write_sentence`, `write_paragraph`, `draw_label` (drawing box 180 × 45 mm), `find_radical`, long `fill_blank`, any item with a `wide` picture. Each item: top rule, number circle, label + pills on the number row, prompt (zh + en), body. 田字格 14 mm, 12 to a row in full width, 6 in a column. | Same pairing. Writing in 9 mm 方格 (20 to a row, full width; 9 in a column); `write_paragraph` 6 rows (120 cells) unless the item gives a length. Options and stems Kai 11.5. | 18 items ≈ 3.3 pages / 16 items ≈ 2.6 pages |
| **活动 Activity** | Tint box: title band (Kai 15 `title_zh` + en); left two-thirds = numbered steps (Kai 14 + en) and the `say_model` bubble; right third = `inset` picture; `minimum` as a strip across the foot (check icon, 每人都要说 as given). | Same box without a picture; steps in two columns. | 85 / 55 mm |
| **说一说 + 这一课我会** | **Side by side**: speaking card (paper-2, accent dot label; avatar 13 mm, model Kai 14 with ruby, en) in the left column; I-can checklist (tint, tick boxes, statements Kai 14 + pinyin + en, closing line with its 田字格 strip) in the right. If either is taller than 120 mm, they stack. | Side by side; Kai 11.5. | 75 / 55 mm |
| **带回家 Take home** | One compact table, full width: columns Day (9 mm, sun marker with the number) · 听说 (83 mm) · 读写 (83 mm, 拓展 badge in its head), header bars in accent (听说) and deep (读写) as the original tracks; each cell `task_zh` (Kai 13 with pinyin 8.5) + `task_en` (8 pt) + a 4.5 mm tick box at the cell's right; the five "我做了" ticks are the cells' own boxes (no extra strip). Rows separated by rule; never split. | Same table; Kai 11, English 8. | 0.55 / 0.35 page |
| **拓展 Extension** | Ink-framed panel (1.5 pt ink, 3 mm radius) with the ink header bar inside the frame, kept with the first card row. Inside: (1) extension cards, same as core, two to a row; (2) radical corner (Books 1–3) as one compact row: `spot` picture 30 mm · radical 36 pt Kai in an 18 mm ring circle · `explain_zh` (Kai 12) + `explain_en` · `family` chips (4, Kai 16 + pinyin + gloss); (3) 拓展阅读: text two-thirds (Kai 16 with ruby) + `inset` right third (U8: `wide` picture above the text); after_tasks in two columns; (4) writing task: prompt, scaffold (Kai 13, ink-soft), three rows of 12 田字格. | Ink panel (the ink header bar inside the frame): six cards two to a row (§7.2); no radical corner; 拓展阅读 Kai 12 in two-thirds + optional `inset`; writing task with 10 rows of 9 mm 方格 (200 cells) unless the task gives a length. | 1.5 pages / 1.6 pages |

Kind-specific exercise layouts from round 1 still apply inside these boxes (listen-point tiles, match shuffle from `render_r5.student_pairs`, fill-blank 田字格 for one-character answers, choose with （　　）, true/false 对/不对 boxes, `listen_answer` avatars and icons, `find_radical` tiles + writing row, `translate` with a speech icon and no line in Book 1); see §12.

---

## 9. Illustration size classes

All at 300 dpi (1 mm = 11.811 px). Pixel sizes are minimums; generate in the right aspect and upscale.

| Class | Book 1 print size | Pixels | Aspect | May sit | Book 4 |
|---|---|---|---|---|---|
| `cover` | 136 × 136 mm arch window | 1606 × 1606 | 1:1 | Cover only | same |
| `opener` | 216 × 120 mm, bleeds top/left/right (≤ 40 % of the page; never more than half) | 2551 × 1417 | 9:5 | Top of the unit's first page | 216 × 108 mm, 2551 × 1276, 2:1 |
| `wide` | 180 × 80 mm (full text width) | 2126 × 945 | 9:4 | Exercise pictures a child must point into, big group scenes, the front-matter line-up, and a 课文 scene with more than six people or things to find (Book 1: U2, U8), set full width above the text | same, rarely |
| `scene` | 88 × 66 mm (one column) | 1039 × 780 | 4:3 | 课文 (top of the outside column), culture pictures that carry content, the U4 body figure in vocabulary. A 课文 scene is never more than a third of a page. | same (photo-style allowed) |
| `inset` | 57 × 43 mm (one third) | 673 × 508 | 4:3 | Right third of recite, culture, activity, 拓展阅读; dear student; back-matter review | same |
| `spot` | 30 × 30 mm | 354 × 354 | 1:1 | Radical corner; the review box's right end | not used (no radical corner) |
| `card` | 26 × 26 mm; also an 11 mm thumbnail in vocabulary rows | 307 × 307 | 1:1 | Listen-and-point rows (six to a row), tone cards, vocabulary thumbnails | **none in Book 4** |
| `icon` | 16 × 16 mm | 189 × 189 | 1:1 | Above a listening option | rarely |
| `avatar` | 13 mm circle | 154 × 154 | 1:1 | Dialogue speaker column; name options | Book 4 dialogue uses names only; avatars optional |

Rules:
- Every picture an exercise depends on stays (cards, the U2 family picture, review people, option icons, avatars).
- Decorative pictures may be dropped where the denser page has no room; the manifest lists what was dropped (`dropped_in_v2`).
- **Book 4:** fewer, more mature pictures — cover teen, eight openers, a `scene` per 课文 only where it helps (in the series' ink-and-wash style, §12; a licensed photograph only for the two real sites in Unit 4), culture pictures (`inset` or `scene`), optional recite and 拓展阅读 insets; no picture cards, no avatars by default. Its own manifest, cast sheet and prompt package in `book4/`, same placeholder and swap mechanism.

---

## 10. Page-count targets and budget

**First targets (round 2 brief): Book 1 12–14 pages a unit, Book 4 10–12.** Round 1 Book 1 was about 30 a unit and 265 in all. **They are not met, and are revised here to what the content measures** (render of 20 Dec 2026, after the review fixes DB-01 to DB-08):

| | Front | Units 1–8 | Back | Book |
|---|---|---|---|---|
| Book 1 · 启蒙 | 6 | 15, 16, 17, 17, 18, 18, 19, 20 | 10 | 156 (round 1: 265; first round-2 proof: 152, whose cards ran up to 130 mm) |
| Book 4 · 高级 | 5 | 15, 15, 16, 16, 16, 16, 18, 17 | 13 | 147 (first round-2 proof: 151) |

**Revised targets: 15–18 pages a unit in both books. Measured on the final round-2 render (20 Dec 2026): Book 1 150 pages (front 6; units 15, 17, 16, 17, 16, 17, 18, 18), Book 4 145 (front 5; units 15, 15, 16, 16, 16, 16, 17, 17).** The main content cost is the writing space a learner needs (about 4.5 pages a unit); later Book 1 units also carry longer etymologies, compounds and example sentences. Two layout bugs found by the final check (ruby text could not wrap beside a picture; WeasyPrint's default list rule kept recite steps on the poem's page) are fixed. Remaining levers, for John: smaller writing boxes, fewer boxes per item, or shorter card etymologies. The render prints the counts on every run.

Where a unit's pages go (measured, Unit 4 of each book, in pages):

| Block | Book 1 U4 (17) | Book 4 U4 (16) | First budget B1 / B4 |
|---|---|---|---|
| Opener + review + recite | 2.1 (+ 0.6 slack: the 187 mm poem panel does not fit under the review) | 1.5 | 1.4 / 1.2 |
| Characters (cards + recognise) | 1.7 | 2.3 | 1.2 / 1.4 |
| Vocabulary | 0.85 | 0.7 | 0.85 / 0.45 |
| 课文 + 读后 | 1.4 | 1.0 | 1.1 / 1.2 |
| Culture | 0.8 | 0.9 | 0.6 / 0.55 |
| Exercises | 4.45 | 4.9 | 3.3 / 2.6 |
| Activity + speaking + I can | 1.3 | 1.1 | 0.65 / 0.45 |
| Take home | 1.0 | 0.9 | 0.55 / 0.35 |
| Extension (cards, radical corner, reading, writing) | 2.45 | 2.55 | 1.5 / 1.6 |

Why the first budget was short, block by block:
- **Exercises** (the largest gap, +1.2 / +2.3 pages): every writing box an item needs is printed at full size — Book 1's 14 mm 田字格 rows for every sentence and paragraph item, Book 4's 9 mm 方格 for sentence items and 120-cell paragraph items. These are the reason for a workbook page and may not shrink (§3.3, "never drop a writing box an item needs").
- **Character cards:** Book 1's cards carry ruby example sentences, three compounds and six trace boxes, so they measure 82–121 mm: three rows a page in Units 1–4, two in the later units, whose etymologies and sentences are longer. Book 4's etymologies run 3–6 lines; with trace boxes under the cell, rows are 55–94 mm, three or four to a page.
- **Extension:** extension cards are full cards (§7.2, John's "rainbow stroke order on all character cards"), plus a reading and a writing grid (Book 4: 200 cells).
- **Take home and I can** in Book 1 carry ruby pinyin over every task line.
- **Page-end slack** is about 1.1 pages a unit in both books (16–17 pages in each book), mostly where an unbreakable card row, poem or exercise item does not fit the space left; headings never end a page.

What was done, in order of yield: front matter flows (8 → 6 pages in Book 1); Book 1 cards in Units 1–4 three rows a page (27 mm cell, 12 mm trace boxes, labels inline, per-card variant by measurement); Book 4 card rows from 75–130 mm to 55–94 mm (trace boxes under the cell, English etymology beside it); recite follow-along may break from its poem; review and follow-along prompts as grids; speaking + I-can may break between statements; the appendix follows the book review without a page break. Kai sizes (§3.3) and writing boxes are unchanged.

To go lower, these are the remaining levers, each a decision for John, not for design: drop the four empty trace boxes on Book 1 cards (keep two trace glyphs), print Book 1 exercise answer rows at 12 mm instead of 14 mm, print extension cards as a compact table without the rainbow cell, or cut Book 4's 200-cell writing grid to 120 cells.

## 11. Front and back matter, placeholders

**Front matter** (compact; same order as round 1; after the imprint the sections flow on without forced page breaks, headings kept with their content: Book 1 6 pages, Book 4 5; the dear-student Kai is set in two columns with its picture beside the English note, not wrapped into the Kai): cover (§6) · imprint · 认识一下 Meet the children (`wide` line-up, names in Kai under each figure) with 亲爱的同学 Dear student on the same spread (`inset` picture; paragraphs Kai 14 with ruby in Book 1) · 怎么用这本书 Conventions (two-column table: icon · zh · pinyin · en) · 拼音和声调 Pinyin and tones (Book 1; four `card` tone pictures in a row plus the neutral-tone cell, tone marks drawn as 20 × 10 mm strokes) · 题目里的字 instruction characters (Kai in a 12-column grid of 13 mm cells, pinyin under each) · 目录 Contents (one row per unit: number circle, titles, core characters as Kai chips). Book 4 omits the pinyin page and the line-up unless its manifest has one.

**Back matter:** 复习 Book review (`inset` picture at the head; read_chars grid, recite index, character recall, vocabulary review, I-can), then 附录 Appendix (`build_backmatter.py` tables: core, extension, recognise characters, vocabulary index, poems, radical corners, totals) in compact two-column tables, Kai 12 (B4 10.5), headers Hei on tint2. `s_support_index` is not printed.

**Placeholders and image swap** (round 1, kept): the renderer looks for `bookN/images/<id>.png`. Found: placed in its box (`object-fit: cover` for cover, opener, wide, scene, inset; `contain` for spot, card, icon, avatar); `alt` = `alt_zh / alt_en`. Missing or unreadable: a box of the exact printed size, tint ground, 1 pt dashed deep border, picture glyph, and the id, pixel size and one-line brief (8 pt; boxes under 40 mm show id and size at 6 pt, the brief in the HTML tooltip). In the HTML an `onerror` swaps in the same placeholder. Reused images (avatars, cards, thumbnails) are one file each.

---

## 12. Illustration style rules (carried from round 1 §5) and implementation notes

**Style** (`global_style` in each manifest is the exact prompt text). **Changed 19 Dec 2026 at John's request** ("too much AI smell … minimalist style, fit arts of chinese textbook with somewhat chinese traditional painting vibes"); the round-1/round-2 gouache picture-book and editorial styles are withdrawn. The page layout, size classes and picture ids do not change with it.
1. One style for the whole series: a minimalist mainland Chinese textbook illustration with the quiet feel of ink-and-wash painting (水墨淡彩, 白描): brush-ink outlines of varying thickness, very few details, flat pale washes of traditional mineral colours (soft indigo, pale ochre, cinnabar red, celadon green, light ink grey) on rice-paper white, a lot of empty space (留白), backgrounds of a few strokes or none. Book 1's exact text:

   ```text
   Minimalist illustration in the style of a mainland Chinese primary-school textbook, with the quiet feel of Chinese ink-and-wash painting (水墨淡彩, 白描): confident brush-ink outlines that vary in thickness, very few details, simple rounded shapes, flat pale washes of traditional mineral colours (soft indigo, pale ochre, cinnabar red, celadon green, light ink grey) on plain rice-paper white, lots of empty space (留白), backgrounds suggested with a few strokes or left blank. Children drawn simply and naturally, about five heads tall, small calm features, dot-like eyes, no blush gradients. Hand-painted, printed-book look; not digital, not glossy.
   ```

   Book 4 uses the same text with one change, "Teenagers drawn simply and naturally, about seven heads tall" in place of "Children drawn simply and naturally, about five heads tall". Books 2–3 take Book 1's text with the age of their readers. Style negative (in every illustration negative prompt; `style_negative` in each manifest):

   ```text
   soft watercolour blur, airbrush, glossy digital painting, smooth gradients, 3D shading, rim light, bokeh, highly detailed background, cute big-eyed cartoon, anime, chibi, pastel kawaii, generic AI illustration look
   ```

   Exceptions, kept on purpose: Book 1's three option icons keep their monochrome line-drawing `icon_style`; Book 4's two real sites (`b4_u04_opener` the Great Wall, `b4_u04_culture` the Terracotta Army) keep `photo_style`, and a licensed photograph is preferred for them.
2. People: simple, natural proportions, small calm faces, no chibi or anime, no big eyes, East Asian features drawn with the same care as every other face, never caricature; varied skin tones as the cast sheet says.
3. Setting: Melbourne, now. Saturday Chinese school in a borrowed primary-school building; ordinary suburban homes; Chinese family life as it is. No stereotype props (conical hats, queues, decorative fans and gongs, Japanese or Korean dress or architecture in Chinese scenes).
4. Spring Festival falls in Melbourne's summer: summer clothes, light evenings, no snow anywhere.
5. Classical poems: period dress and buildings of the poem's dynasty; the poet shown respectfully.
6. No writing in pictures: no letters, numbers, characters, pseudo-characters, logos or signage. Couplets, red packets, blackboards, books and name cards are blank.
7. One clear focus, readable at the printed size (now smaller: compose for the class in §9), faces toward the viewer or each other.
8. Facts: every picture obeys its manifest `must_show` / `must_not_show`; counts, colours, who is present come from the text.
9. Answer safety: a picture never shows the answer to an item whose source is not the printed text beside it (listening scripts, pair work, personal answers, blanks, listen-and-point labels). 课文 and 拓展阅读 scenes illustrate their text faithfully; each such case is listed under `answer_exposure`.
10. Animals accurate and kind; the Chinese dragon long, serpentine, four-legged, wingless.
11. Consistency: recurring people use the fixed descriptors in `bookN/CHARACTERS.md`, generated from reference sheets first.

**Implementation notes from round 1 that still hold** (layout engineer):
1. Ruby: WeasyPrint has no ruby layout; `<ruby><rb>字</rb><rt>zì</rt></ruby>` is an inline table with `rt` as the header row, .1 em side margins; pinyin split one syllable per character with `textbooks/pinyin_align.py`.
2. Match items use `render_r5.student_pairs` order so every student page agrees.
3. `fill_blank` draws one 田字格 for a one-character answer (answer read for length only, never printed), otherwise a 3-character underline.
4. `find_radical` has no typed radical field, so options print as character tiles with a writing row.
5. A kind's default label prints only when the prompt does not already open with its verb.
6. Recite lines never wrap; size steps with the longest line.
7. Exercise prompts never end a page; listen-point, match and draw-label items are kept whole.
8. Top-position radicals (艹 ⺮ 宀 亠 冖) are lowered .3 em in the radical-corner circle.
9. The paper colour is for screen only; print relies on the stock.
10. Renders are deterministic (byte-identical HTML on a re-run).
11. Line breaks (round 2 fixes, 19 Dec 2026): a closing quote followed by an opening quote or a Chinese character gets a zero-width space after it, so “春”“门” can break there (UAX 14 gives no break around quotation marks) and the quote stays at the line end. In ruby text the characters of one pinyin word (the spaces in the content's own pinyin) stay on one line, with .08 em between words (plus the .03 em each ruby already has), so 中/文 never splits and neighbouring pinyin never runs together.
12. Vocabulary columns are sized from the content: the word column from the longest word (1 em a character) plus star and swatch, the pinyin column from the longest pinyin (measured), wrapping at its spaces so the English keeps at least 26 mm.
13. Character cards are chosen among the fixed variants of §7.2 by measuring each in WeasyPrint once per render.
14. The opener's title cell is fixed-width and never wraps; the title steps down from its §3.3 size only when its characters would not fit. The core-character chips wrap under it.
15. Recite: the poem panel never breaks and its header stays with it; the follow-along steps may go to the next page. Review say-prompts and follow-along steps are CSS grids, not multi-column boxes (WeasyPrint fragments those badly).
16. Each run checks the PDF and prints: pages per unit; headings left at a page foot (§4.2); lines or pictures past the bottom margin; lines wider than their box by more than 1 mm (sideways overflow); the tallest character card and every card over its book's limit.

**Accessibility and print:** contrast as §2; information never by colour alone (except U3 colour words, which also carry the word); `lang="zh-Hans"` on Chinese, `lang="zh-Latn-pinyin"` on pinyin, `lang="en-AU"` on English. CMYK conversion at the printer; 300 dpi images; uncoated 120 gsm warm white inside pages; cover on coated stock with the gradient printed full bleed.

---

## 13. Ages across the series

**John's ruling (19 Dec 2026).** The recurring cast ages about one year per book. Faces, hair and signature colours never change; height, proportions and clothes mature with the reader (Book 1 about five heads tall, Book 4 about seven). Each book has its own reference sheets, derived from Book 1's: attach Book 1's sheet for the same person and ask for "the same person, N years older". **Where a book's text states an age, the text wins**, even where that breaks the one-year step (Book 4's 15 is the text's).

| Book | 明明 Mingming | Where the age comes from | The rest of the cast |
|---|---|---|---|
| 1 · 启蒙 | 8 in Unit 1 → 9 by Unit 8 | Text: 我今年九岁了 (U8 课文, New Year's Eve) | 小红 and 文文 about the same; 哥哥 about 12; 小明 about 3 |
| 2 · 初级 | 10 | Text: 我叫明明，今年十岁 (Book 2 课文 and speaking model) | Book 1's cast plus one year |
| 3 · 中级 | about 12–13 | Text silent: one year a book, rounded up for a Year 5–6 reader | Book 2's cast plus one to two years |
| 4 · 高级 | 15 | Text: 我叫明明，今年十五岁 (U5 课文, the bookshop letter) | 小红 15, in the same class (design decision, see the question below); 哥哥 about 19; 小明 about 10; adults Book 1's plus seven years |

Content questions for John (the pictures change nothing until he answers):

- **Book 4 Unit 5, 小红 13 or 15?** The U5 课文 has 明明 say 今年十五岁, and the cast sheet puts 小红 in his class; the U5 activity's model line has 小红 say 我叫小红，今年十三岁. By the rule above the text wins, but the text says two things. Book 4's pictures draw her at 15 for now (her descriptors say 15). If John keeps her at 15, the activity line becomes 十五岁 (a content edit, his to make); if he makes her 13, her descriptors and `ref_b4_xiaohong` are redrawn younger (no picture id or size changes).
- **Book 1 Unit 8, 小红 10?** An extension card's example sentence says 明明今年九岁，小红今年十岁, which makes 小红 a year older than 明明; Book 1's cast sheet has her about 8–9 and a little shorter than him. The pictures keep her at 8–9 unless John says the sentence is canon.
