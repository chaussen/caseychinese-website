# Book 1 design render: independent verification after the fixes (19 Dec 2026)

Checker: independent; I wrote none of the files. Read-only: no repository edit, no git. Tests ran only in a copy at `/tmp/vfy/repo`.

Checked file: `textbooks/design/book1/book1_design.pdf` (265 pages). It matches a fresh full render of the current script: the per-page text is identical.

## Verdict: FAIL (0 D-A, 1 D-B, 4 D-C)

All eight review findings are resolved. One new D-B is in the same class as DR-01. Its fix is one CSS line, and I tested it in /tmp.

## DR findings

- DR-01: resolved.
  - Exercise heads are at the top of the page with their items: U1 item 4 (p24), item 9 (p26) and item 18 (p30); item 1 in U2 (p49), U5 (p135), U6 (p167) and U8 (p227).
  - The U3 match table is whole on p78.
  - The recite titles are with their poems: U2 (p40) and U3 (p68).
  - Each 拓展阅读 block keeps its label, title, picture and text together on pp36, 64, 91, 120, 151, 182, 212 and 244.
  - Each culture box keeps its header, picture and Chinese body together on pp22, 48, 76, 104, 133, 166, 195 and 225.
  - The 每人都要说 strip is whole on p31 (U1) and p144 (U5).
  - The same fault still shows on the 课文 titles: see NEW-01.
- DR-02: resolved. On p4 at 150 dpi, every syllable has its own gap ("běn Zhōng wén shū").
- DR-03: resolved.
  - Every recite line stays on one line: pp13, 40, 68, 96 (U4 …不用愁), 124, 156, 186 and 216 (…一岁除).
  - No line runs into its picture.
  - A word-box scan of all 265 pages found no text past the text block.
- DR-04: resolved. At 200 dpi, 艹 (p181) and ⺮ (p211) sit wholly inside their circles.
- DR-05: resolved. The U4 vocabulary picture is centred above a full-width table on p100, and the 刷牙 row is whole on p101.
- DR-06: resolved. On p8 at 150 dpi, the four tone strokes are about 20 mm wide, sit clear of the cards and are easy to read.
- DR-07: resolved.
  - p14 and every other character card show empty dashed numbered boxes (9 pt) under the caption 笔顺 stroke order (to come). No glyph is drawn in the boxes.
  - PROMPT_PACKAGE §9 l.142, DESIGN_SYSTEM §6.3 l.206 and implementation note 5 now say that no stroke data is wired in.
- DR-08: resolved.
  - The `b1_u05_ex02_icon_puppy` entry now asks for a puppy curled up asleep with its ears and tail tucked out of view. `must_not_show` bars visible ears, tail and colour.
  - No "short tail" or "small ears" text is left in the manifest, the CSV or the docs.
  - The placeholder is above the option 一只小狗 on p136.
  - The entry no longer contradicts the U5 script line 它的耳朵很大，尾巴很长.

## Other checks

- **Deterministic HTML:** pass. I ran `render_design.py --html-only` twice from the root of a /tmp copy of the repo. Both runs gave identical HTML (sha256 fb652d30…), the same as the repository HTML. 115 of 115 ids are placed, in 181 placements.
- **prompts.csv matches manifest.json:** pass. Regenerating the CSV with the PROMPT_PACKAGE §7 snippet gives a byte-identical file: 124 rows (a header, 8 reference sheets and 115 images).
- **No student-facing answers:** pass.
  - Every `answer`, `answer_note`, `script_zh`, `purpose`, `s_support` and teacher field was checked against the visible HTML text, with pinyin removed. Each long hidden string that appears on the page also appears in a student-facing field, such as a 课文 line copied in a 抄一抄 item, a speaking stem or the U4 课文.
  - "(answer" does not occur anywhere in the HTML.
- **Front matter (pp1–11), all of Units 1 and 5, and the first six pages of Units 2, 3, 4, 6, 7 and 8:**
  - No text is clipped or overlapping.
  - No table is broken.
  - No text is too small to read.
  - Every placeholder is in its anchor block.
  - The one exception is NEW-01.

## New findings

### D-B

- **NEW-01: 课文 title stranded at a page foot.**
  - The scene picture, the 课文 title and the setting lines end the page, and the text starts on the next page. This happens at U4 p102 (这是我 → p103) and U5 p131 (我的动物朋友 → p132).
  - The cause: `.t-title` has `break-after: avoid`, but the setting lines after it do not.
  - **Exact fix:** in `render_design.py`, directly after the CSS line `.er-h, .t-title, .rec-title, .act-band { break-after: avoid; page-break-after: avoid; }` (l.1593), add:
    `.setting-zh, .setting-en { break-after: avoid; page-break-after: avoid; }`
  - **Tested in /tmp/vfy/repo:**
    - The titles move to p103 and p132, each directly above its first text line.
    - The scene picture stays with its 课文 header.
    - The book is still 265 pages.
    - Only pp102, 103, 131 and 132 change.
    - Re-render after the change and commit the HTML and PDF.

### D-C (suggestions, not blocking)

- **NEW-02: review instruction separated from its English.** The 读写 instruction in the review block is on one page and its English line is at the top of the next: pp123→124, 155→156 and 185→186. Fix: add `.review .find { break-inside: avoid; page-break-inside: avoid; }`.
- **NEW-03: picture covers the purple rule on p244.** The U8 full-width 拓展阅读 picture covers the box's purple left rule, so a real image would cut the rule. Fix: inset full-width figures inside the extension box by the width of the rule.
- **NEW-04: neutral tone looks like a first-tone mark on p8.** The neutral-tone entry prints its content mark "—" above "ma", where it looks like the first-tone stroke. A 5-year-old may read it as tone 1. Fix: print no mark above "ma", or put the mark beside "ma" as a label such as "no mark". This is a pedagogy choice for John.
- **NEW-05: model sentence separated from its translation.** The U1 activity model sentence is on p30 and its English is at the top of p31. Fix: keep the model's Chinese and English together, for example in a `.keep` box. A smaller stale item: the DESIGN_SYSTEM §6.3 sketch (l.196) still says "step n bold".
