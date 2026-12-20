# Design round 2 · independent review (Books 1 and 4)

Reviewer: independent design reviewer, 19 Dec 2026. I wrote none of this work. Read only; nothing in the repository was changed.

Reviewed: `textbooks/design/DESIGN_SYSTEM.md`, `README.md`, `render_design.py`, `book1/` and `book4/` (CHARACTERS.md, PROMPT_PACKAGE.md, `illustrations/manifest.json` and `prompts.csv`, `bookN_design.html` and `.pdf`). Compared against `reference_original/` (Band 1 and Band 4 HTML covers and cards, `assets/stroke-cell.js`, `assets/textbook.css`) and `content_b1.json` / `content_b4.json`.

How I checked:
- Every page of both PDFs at 30 dpi; front matter, both covers, every page of Book 1 Unit 1 (pp. 9–23) and Book 4 Unit 1 (pp. 6–20) at 60 and 110 dpi; the first three pages of every other unit in both books; back matter; stroke cells at 300 dpi.
- `pdffonts`, plus a per-glyph font scan of both PDFs (pdfminer), listing every Chinese run that is not in AR PL UKai CN.
- Stroke cells: ran the original `stroke-cell.js` in Node against `strokes/stroke-data.json` and compared it with the Python `layout_numbers` and `stroke_palette` in `render_design.py`.
- Overflow: re-laid out both HTML files in WeasyPrint and flagged every line box that is wider than its containing block.
- Stranded headings: WeasyPrint layout scan for headers (`bh`, `act-band`, `sub-h`, `after-h`) with less than 15 mm of content after them on their page. Each hit was then checked by eye.
- Block order: compared `unit.blocks` in the content files with the `block b-*` sections in the HTML.
- Manifests: every id against `data-img` in the HTML; prompts.csv against the manifest; the Book 4 scene text of every prompt against the content.

---

## Verdict

**FAIL: 0 D-A, 8 D-B, 10 D-C.**

No problem blocks the work as a whole. The design answers John's six points in substance. Eight problems must be fixed before the books go to John as finished:
- text running out of its box in five places;
- headings left at the foot of a page with nothing under them, in 17 places (and the script's own check misses them);
- the radical in the 部首 chip set in a print face;
- words split across lines, with run-together pinyin, in the Book 1 ruby;
- units still 15–18 pages against targets of 12–14 (Book 1) and 10–12 (Book 4);
- a near-empty page in Book 4;
- two unit titles that break in the middle of a word.

| # | John's point | Verdict |
|---|---|---|
| 1 | Look at the original design | **PASS** |
| 2 | Old cover, editable; band colour and one character; keep the round-1 numbering, headings and tags, merged with the band colour | **PASS** |
| 3 | Kaiti for everything a student learns; print faces only in titles and headings | **PARTLY** (one D-B) |
| 4 | Rainbow stroke order on all character cards, following the original | **PASS** |
| 5 | Pages too sparse and poster-like; denser pages, smaller pictures | **PARTLY** (it now reads as a textbook, but slack and page targets are still open) |
| 6 | Render Book 1 and Book 4 to compare the two ends | **PASS** |

---

## The six points

### 1. Look at the original design: PASS
The original is visibly the source. Evidence:
- The cover is rebuilt from `.cover` in `textbook.css`: the same gradient, school block, pigment box, series line, ruby title, subtitle, English line and years bar (B1 p. 1, B4 p. 1).
- The band colours are the original oklch values, converted (DS §2).
- The rainbow stroke cell (point 4).
- The extension uses the original's ink frame and ink header bar (B1 p. 21, B4 p. 18).
- The take-home table uses the original's track bars: 听说 in the accent colour, 读写 in the deep colour (B1 p. 20, B4 p. 17).

### 2. Cover, band colour, round-1 furniture: PASS
- **Covers (B1 p. 1, B4 p. 1).** The original layout is kept and is editable HTML/CSS. 朱 / 黛 sit in the pigment box. There is one child per band in an arch window, as a manifest placeholder (`b1_cover`, `b4_cover`).
- **Reading of "one character".** The design keeps both readings: the pigment character and one child. I agree with that.
- **School name.** It now reads "Casey Foundation Chinese School"; the original said "Casey Chinese School". This is the school's real name, so it is fine.
- **Book 4 years.** "Year 9 – 10" replaces the original's "Year 7 – 10", following the series decision.
- **Band colour throughout.** It now runs through every unit: unit circles, tabs and rules, exercise numbers, pills, zebra rows, tints and folios. Per-unit accents are gone (B1 pp. 9–23 cinnabar; B4 pp. 6–20 aubergine).
- **Round-1 furniture.** Numbering (第N课 circle), header tabs with English small caps, skill pills, the 拓展 badge, follow chips (← 第N题) and the anchor star are all kept.
- **Minor.** The proof cover title 启蒙 / 高级 is set in WenQuanYi Zen Hei "Bold", which prints thin beside the original's Song 900 (DC-06). This is a proof-font issue, not a design issue.

### 3. Kaiti for learnable Chinese: PARTLY
**What the font scan shows:**
- Book 1: 13,792 Chinese runs in AR PL UKai CN.
- Book 4: 9,300 Chinese runs in AR PL UKai CN.
- WenQuanYi Zen Hei Bold: B1 235 runs, B4 227. All of them are block-header tabs, unit titles on openers, section titles, 读后 / 部首 / 课 labels, cover title and pigment.
- WenQuanYi Zen Hei Medium: B1 980 runs, B4 1,334. These are running heads, pills, the 组词 / 例句 / 字源 / 记一记 labels and the N画 chips.

All of those are titles, headings or labels, as allowed. No LXGW WenKai is used anywhere. The text sizes are as specified: Kai 16 pt with 9 pt ruby in the Book 1 课文, and Kai 12 pt in Book 4.

**What fails:**
- **The radical in the 部首 chip is set in Hei, not Kai.** The scan shows 女 亻 口 讠 辶 氵 纟 扌 艹 and others in WenQuanYi on every card (B1 e.g. p. 10, "部首 女"; B4 e.g. p. 8). A radical is something the student learns: Book 1 teaches radicals in its radical corner, and the B4 etymologies analyse them. → **DB-04**.
- One 《 inside an English italic line falls back to WenQuanYi Medium-Oblique (B1 p. 5, B4 p. 4) → DC-08.

### 4. Rainbow stroke order on all cards: PASS
- **Coverage.** Every core and extension card has a cell: Book 1 has 80 (8 × 7 core + 3 extension) and Book 4 has 152 (8 × 13 + 6).
- **Stroke counts.** For every cell, the number of strokes drawn equals the stroke count in the data, and every N画 chip agrees. No card falls back to a plain glyph.
- **Algorithm.** The Python `stroke_palette` and `layout_numbers` give results identical to the original `stroke-cell.js` run in Node. I tested 你 好 我 爱 望: maximum position difference 0.0, no palette mismatches.
- **Look.** The hue sweeps from red to purple. Numbers are plain and coloured, sit at each stroke's start, and have a #FFFDF8 halo. There are no circles (300 dpi crops of 是, 好, 我, 望).
- **The one change from the original.** The numbers are enlarged (7.5 pt in B1, 7 pt in B4), with R, halo width and clamp scaled by the same factor. It is documented in DS §7.1 and keeps the original layout.
- **Stroke order checked by eye:**
  - 你 (亻 then 尔, dots last);
  - 好 (女 撇点, 撇, 横; then 子);
  - 我 (short 撇 first, 斜钩 5, dot 7);
  - 是 (日, then 一, then 止 and 人);
  - 爱 (identical to the JS output);
  - Book 4 望 (亡, 月, then 王 with 横, 横, 竖, 横);
  - Book 4 解 (角 7, 刀 2, 牛 4).

  All correct.
- **Legibility.** Numbers stay readable where they crowd: 1-2-3-4 on 是, and 8 and 10 on 望 touch, but each can still be read.

### 5. Density, textbook versus poster: PARTLY
**Plainly: the pages now read like a textbook, not a poster.**
- Cards sit two to a row with the stroke cell, etymology, 组词, 例句 and a trace row (B1 pp. 10–11, B4 p. 8).
- Vocabulary is a zebra table in two columns (B1) or three (B4) (B1 p. 12, B4 pp. 10, 41).
- The dialogue is compact rows; Book 4 uses the original script layout with a name column and no bubbles (B4 pp. 10–11, 41).
- Exercises run in two columns (B1 pp. 14–17, B4 pp. 12–14).
- Speaking and I-can sit side by side (B1 p. 19).
- Take-home is one table (B1 p. 20, B4 p. 17).
- Openers are about 40 % of a page, and the unit's first blocks follow on the same page.
- Book 1 is 152 pages against round 1's 265.

**But the targets are not met, and real space is still wasted:**

Pages per unit:
| | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | Target |
|---|---|---|---|---|---|---|---|---|---|
| Book 1 | 15 | 16 | 16 | 17 | 16 | 18 | 18 | 18 | 12–14 |
| Book 4 | 15 | 16 | 16 | 16 | 17 | 17 | 18 | 18 | 10–12 |

Measured blank space at page feet, in page-equivalents, is 1.3–2.9 per unit in Book 1 (19.7 in the book) and 1.1–2.6 per unit in Book 4 (16.3). That is a lower bound: empty space inside the extension frame is not counted.

Where the space goes:
- **Card rows are too tall to stack three to a page.**
  - Book 1 card rows are 93–96 mm in Unit 1 and up to about 130 mm in Unit 8 (DS §7.2 says about 78 mm). Only two rows fit on a page, so the page under them is wasted: p. 10 (25 % empty), p. 26, p. 42, p. 127 (45 % empty, one card row on the page).
  - Book 4 rows are 75–100 mm, and the deviation from three to a row leaves 10 rows a unit (about 3.3 pages). A recite page then cannot take the first card row: B4 p. 104 and p. 122 are about 45 % empty, p. 22 / 38 / 54 about 30 %.
  - Inside Book 4 cards, the trace row uses half the card's width (four 10 mm cells).
- **Extension panels.** One card row is followed by an empty framed half page: B1 p. 21 (about 40 %), B4 p. 18 (about 50 %).
- **Unbreakable recite panels.** A whole recite moves to the next page: B1 p. 57 is 68 % empty and p. 58 holds only the recite.
- **Stranded headings (DB-03)** push a whole block over.
- **Front matter.** B1 pp. 4, 6, 7, 8 are 35 %, 19 %, 45 % and 54 % filled; B4 pp. 3 and 5 are 45 % and 67 % (DC-04).
- **A break in the middle of prose.** B1 p. 130 breaks inside the Unit 8 课文 and leaves about a third of the page empty. Setting `orphans:1; widows:1` on `.para` moved one more paragraph back in my test, but a gap remains.

Concrete fixes that keep the Kai sizes (DS §3.3 unchanged) are given in DB-06.

### 6. Render Books 1 and 4: PASS
Both books are rendered as self-contained HTML plus an A4 PDF with bleed:
- Book 1: 152 pages.
- Book 4: 151 pages.

The two ends compare cleanly. They have the same system, a different band colour, Kai 16 pt with ruby against Kai 12 pt without, 30 mm against 24 mm cells, and child picture-book illustrations against editorial ones with no picture cards.

---

## The other checks

| Check | Result |
|---|---|
| Every block of every unit present, in order | **PASS.** All 8 units in both books match `unit.blocks`. Speaking and I-can share one `pair2 block b-speak-ican` row, in content order. |
| Student edition only | **PASS.** No `answer_note`, `script_zh`, purpose or teacher-note text is printed. Fill-blank answers are used only to choose one box or a line. |
| No overflow or clipped text | **FAIL, five places → DB-01, DB-02.** Plus four sub-1.2 mm word-cell overruns (B4 pp. 10, 25, 57) and the take-home day numerals (1.6 mm) as D-C. |
| No heading alone at a page foot | **FAIL → DB-03.** 17 places. `layout_report` prints "none" because it only looks for a `.bh` with no line box at all after it. |
| Every manifest picture placed with a labelled placeholder | **PASS.** B1 113 of 113 and B4 32 of 32 ids are placed. Placeholders show id, pixel size and class, and the brief when the box is 40 mm or wider. `prompts.csv` holds the images plus the reference sheets (B1 121 = 113 + 8; B4 37 = 32 + 5). |
| Book 4 prompts true to the text and respectful | **PASS** (see below). |
| Idempotent, deterministic HTML | Not re-run, because I may not write to the repository. The README states it. |

### Book 4 manifest: truth and respect
I read every Book 4 prompt against the content:
- **Units 1–3.** The U1 classroom has the three speakers. U2's recite picture is Mount Lu for 题西林壁 (ridge and peak). The U3 Shanghai bin colours are correct (brown, blue, red, black).
- **U6.** The recite picture shows three brothers with a gap for the fourth (遍插茱萸少一人). The culture picture shows the 1857 walk from Robe in South Australia, as in the culture text (the 1855 poll tax, 400+ km).
- **U5 extension.** The bakery owned by 小红的妈妈 is as in the reading. The narrator is drawn from behind, and the 15-year-old 小明 of U5 is correctly kept apart from Mingming's little brother (CHARACTERS.md line 18).
- **Answer safety.** Pictures keep clear of listening answers (for example, no doctor in U1).
- **Respect.** Faces get equal care. There are no stereotype props, except where the goldfields picture deliberately keeps the queue and woven hats of the 1850s. That decision is reasoned in the manifest and drawn "dignified, never caricatured", which I accept.
- **Two photo-style items** (the Great Wall, the Terracotta Army) prefer licensed photographs. That is sensible.
- **One note (DC-09).** The U4 课文 scene shows a Tang Chang'an market, but the 课文 is a classroom conversation that only mentions Chang'an. It is faithful to the text, but it pictures an aside, not the scene.

---

## Findings

### D-B: fix before delivery

**DB-01 · Chinese text overflows its box where quoted words follow each other.** WeasyPrint finds no break opportunity between ” and “ (or between ” and a Chinese character), so the line runs out of its container:
- B1 p. 10: the 好 card etymology runs 8.9 mm past the card and the text block.
- B1 p. 126: recite step 2, 「诗里有“春”“门”“新”“岁”」, runs 15.5 mm into step 3 and collides with 读给.
- B4 p. 39: the 解 card etymology runs 3.6 mm past the card.

*Fix (render_design.py).* In `zh()` (line ≈455) and `hz()` (line 524), before escaping, insert a zero-width space after a closing quote that is followed by an opening quote or a Chinese character:

```python
text = re.sub(r'([”’」』])(?=[“‘「『\u3400-\u9fff])', '\\1\u200b', text)
```

This keeps the closing quote at the line end, so 标点禁则 still hold. Add `.zh, .hz { overflow-wrap: anywhere; }` to the CSS (line 1599) as a safety net. Then add a horizontal check to `layout_report` (line 2257): flag any `LineBox` whose right edge, taken as the maximum of its children's `position_x + margin_width()`, exceeds the containing block's `content_box_x() + width` by more than 1 mm. Print it beside the bottom-margin check.

**DB-02 · Vocabulary words collide with their pinyin.** `td.vw` is a fixed 23 mm (Book 4 three-column: 17.5 mm), with `white-space: nowrap`. A four-character word with a ★ does not fit:
- B1 p. 129: 新年快乐 is 4.1 mm into the pinyin column.
- B4 p. 41: 社会议题 runs into "shèhuì yìtí" (4.6 mm).
- B4 p. 57: 丝绸之路 (4.6 mm).
- B1 p. 12: Zhōngguórén runs into "a Chinese person" (1.7 mm).

*Fix.* At lines 1811–1812, size the word column from the content. In the vocabulary builder, compute `w = max(len(word)) * S('voc_w') * 0.3528 + 6` mm per block (6 mm = star plus padding). Emit it as `<col style="width:…mm">`, or as an inline width on the `td.vw` of that block's tables; that gives B1 about 28 mm and B4 about 22 mm. Alternatively, take the star out of the flow:

```css
td.vw { padding-left: 4mm; position: relative }
td.vw .star { position: absolute; left: .6mm }
```

and set `.vc3 td.vw { width: 21mm }`. Allow the pinyin cell to wrap.

**DB-03 · Headings left at the page foot with nothing, or an empty box, under them.** Seen and confirmed by eye:
- **Activity header + title band, with an empty tinted box:** B1 pp. 18, 50, 67.
- **说一说 header with an empty speaking card:** B1 pp. 35, 84, 101, 137; B4 pp. 16, 81 (on p. 81 with 这一课我会).
- **课文 header alone:** B1 pp. 61, 77; B4 p. 126.
- **文化 header alone:** B1 p. 78; B4 p. 109.
- **拓展阅读 sub-header alone:** B1 pp. 38, 87; B4 pp. 34, 50.
- **词语 header with one row:** B4 p. 9.

`break-after: avoid` on `.bh` / `.act-band` / `.sub-h` is not honoured when the next box is a bordered or tinted box, a floated figure or a table. The README's "stranded block headers: none" is wrong, because `layout_report` only flags a `.bh` with no line box anywhere below it on the page.

*Fix.* Wrap each heading together with its first content in one keep group, `<div class="keepgrp">…</div>` with CSS `.keepgrp { break-inside: avoid; page-break-inside: avoid; }`:
- activity: `.bh` + `.act-band` + the first step;
- speaking: the `.bh` and the whole `.speakcard`; also set `.speakcard { break-inside: avoid }`, since the card is short;
- 课文: `.bh` + figure + `.t-title` + setting + the first `.turn` or first `.para`;
- 文化: `.bh` + the first paragraph;
- 拓展阅读: `.sub-h` + title + the first paragraph;
- vocabulary: `.bh` + the first three rows.

In `layout_report` (lines 2287–2297):
- add `act-band`, `sub-h` and `after-h` to the heading classes;
- count only content in the heading's own column (x range) that is not itself a heading;
- flag when less than 20 mm follows on the page.

**DB-04 · The radical in the 部首 chip is in Hei.** Learnable text (point 3). Line 609 should become:

```python
f'<span class="tpill">部首 <span class="hz" lang="zh-Hans">{esc(c["radical"])}</span></span>'
```

Keep 部首 and N画 as Hei labels. Do the same for the radical column in the appendix (`tbl(... th('部首') ...)`, line 1486, and the radical-corner table, line 1511) if its cells are not already Kai. Re-run the Kaiti scan with `--scan` to confirm that `tpill` holds only labels.

**DB-05 · Book 1 ruby splits words across lines and runs pinyin together.** `zh()` groups only punctuation with its character (`.nw`, line 511). So:
- **Words break across lines:** 中/文 (B1 p. 12, the first 王老师 line; p. 22, 拓展阅读), 明/明 (p. 12), 早/上好 (p. 13, culture), 学/生 with a gap.
- **Neighbouring pinyin words touch:** "WǒjiàoMíngming", "Nǐ jiàoshénmemíng zi" (card 例句, pp. 10–11); "rénmenjiànmiànshuō" (p. 13).

For readers aged 5–8 this is a real readability fault.

*Fix.* In `zh()`, use the pinyin word boundaries the content already has: a space in `py` between the end of one character's syllable and the start of the next. Wrap each pinyin word's ruby units (with any attached punctuation) in `<span class="nw pw">`. Add CSS `.rp .pw { white-space: nowrap; margin-right: .22em }` and `.rp .pw:last-child { margin-right: 0 }`. No content changes; line breaks then fall only between words.

**DB-06 · Units over the page targets; slack at page feet (point 5).** Book 1 runs 15–18 pages a unit against 12–14; Book 4 runs 15–18 against 10–12. About two pages a unit are blank space at page feet. Fixes that keep §3.3 Kai sizes, in order of yield:

1. **Book 1 card ≤ 80 mm high, so three rows fit a page** (header 13 mm + 3 × 80 mm ≤ 268 mm):
   - set the 例句 label inline with its sentence (`.cc-row .lbl { display: inline; margin-right: 1.5mm }`); it saves about 5 mm;
   - set `trace_box` 13.5 → 12 mm (exercises keep 14 mm 田字格);
   - set `cell` 30 → 27 mm (numbers stay 7.5 pt; fs = 92 → 102 units);
   - set card `pad` 3 → 2.5 mm;
   - put the 组词 English inline in 8 pt.

   Check by measuring the `.ccard` height in `layout_report`, and warn if any is over 82 mm.
2. **Book 4 cards.** Either implement DS §7.2 as written (three to a row), or keep two to a row and record that in DS §7.2, §8 and §10 (DC-01). With two to a row:
   - put the trace row in the empty space under the stroke cell (`trace_n=(1,1)` under the cell), or extend it to `trace_n=(1,7)` across the card's width instead of four cells over half of it;
   - let the etymology English run beside the cell when the Chinese etymology is short.

   Target: rows ≤ 68 mm, four to a page.
3. **Recite panels may break.** At line 1739, use `.recite-p { break-inside: auto }`, with `break-inside: avoid` only on the lines group (`.rec-lines`) and on the follow-along list. This frees B1 p. 57 / p. 58.
4. **Review say-prompts.** Replace `.say-grid { column-count: 2 }` (line 1733) with a two-column CSS grid or table. Multi-column boxes that cross a page break fragment badly in WeasyPrint, and the U4 review → recite (B1 pp. 56–58) is where the most space is lost.
5. **Prose paragraphs.** Set `.para, .prose p { orphans: 1; widows: 1 }`. In my test this pulled one more paragraph onto B1 p. 130, and the rest of that gap is worth tracing.
6. **Re-render and print the counts.**
   - If, after 1–5, a unit is still over target, say so in DS §10 and the README, with the measured cause (writing boxes the items need, Book 4's long texts).
   - Revise the targets there, so that John sees the honest number instead of a target the book does not meet.
   - The README already admits 15–18; the targets have to be either met or formally revised.

**DB-07 · A near-empty page in Book 4.** p. 142 holds only "这一本书，我最喜欢的是：", the back-matter I-can closing line, and the rest of the page is empty. *Fix:* give the closing line `break-before: avoid` and keep it with the last I-can row (wrap the last `li` and the closing line in `.keepgrp`). Apply the same to the unit I-can closing line plus its 田字格 strip, which sits alone at the top of B1 p. 20.

**DB-08 · Unit titles wrap mid-word on the Book 4 openers:** 媒体和流行 / 文化 (p. 21) and 跨文化身 / 份 (p. 86). The title cell is squeezed by the character-chip column. *Fix* (lines 1709–1711):
- add `white-space: nowrap` to `.op-zh`;
- in `opener()` (line 1243), step the title size down by length: `unit_zh` for ≤ 4 characters, 22 pt for 5–6, 19 pt for 7 or more;
- or move the chip strip under the title band when the title has more than 5 characters.

### D-C: suggestions

- **DC-01.** DS §7.2, §8 and §10 still say Book 4 cards go three to a row, and the render uses two (comment in SIZES[4]). Align the document with the decision.
- **DC-02.** B1 p. 15: the item 5 writing row wraps one 田字格 onto a second line (seven boxes in a six-box column). Draw rows in multiples of the column capacity, or make the item wide. Item 8 (reorder) splits between sub-items across pp. 15–16, against DS §4.2. Allow it only for items longer than half a page.
- **DC-03.** B1 p. 12: dialogue bubble grounds run under the floated 课文 scene. Add `.tb { overflow: hidden }` (line 1838), so each bubble narrows beside the float instead of running under the picture.
- **DC-04.** Front matter slack: B1 eight pages; B4 pp. 3 and 5 about half empty. In B1, set the dear-student Kai in two columns without wrapping round the inset, keep the instruction-character grid on one page, and join pinyin and tones with the contents. That makes six pages.
- **DC-05.** B1 p. 22 radical corner: the family chips are about 10 mm wide, so a gloss like "marks more than one person" wraps over five lines. Use a two-by-two chip grid with the gloss under the glyph, at 7.5 pt.
- **DC-06.** The proof cover title (WQY Zen Hei Bold) prints thin. For proofs, install and stack Noto Serif CJK SC Black (`fonts-noto-cjk-extra`), if allowed, before WenQuanYi in SONG, so John sees the original's weight.
- **DC-07.** The placeholder brief on the openers runs past the text block (B4 pp. 6, 86). Set `.ph-brief { max-width: 150mm; margin: 0 auto }`.
- **DC-08.** A 《 inside English italic falls to WQY Medium-Oblique (B1 p. 5, B4 p. 4). Wrap Chinese punctuation in the auto-Kai wrapper too.
- **DC-09.** Book 4 U4 课文 scene: consider the classroom moment (王老师 writing 秦 汉 唐 明 and 丝绸之路) instead of the Chang'an market, which is an aside in the text. The market suits the culture or the opener better.
- **DC-10.** The take-home day numerals overflow their 9 mm cell by 1.6 mm in every unit (B1 p. 20, B4 p. 17). This is harmless, but widen the day column to 10 mm so the new overflow check stays quiet.

---

## Summary
- **Open:** 0 D-A, 8 D-B (DB-01 to DB-08), 10 D-C.
- **Result:** FAIL, until the eight D-B items are fixed and both books are re-rendered.
- **Verdicts:**
  1. PASS
  2. PASS
  3. PARTLY
  4. PASS
  5. PARTLY
  6. PASS
