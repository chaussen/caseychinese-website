# Book 1 design render: independent design review

Reviewer: independent design reviewer, 19 Dec 2026. I wrote none of the files under review.

**What I checked:** `textbooks/design/` (README.md, render_design.py, book1/DESIGN_SYSTEM.md, CHARACTERS.md, PROMPT_PACKAGE.md, illustrations/manifest.json, prompts.csv, book1_design.html, book1_design.pdf), compared against `textbooks/content_b1.json`.

**Read-only:** I edited no repository file and ran no git. I tested fixes only in a copy under `/tmp/rvswap`.

## Verdict: FAIL (0 D-A, 8 D-B, 10 D-C)

There are no delivery blockers. Everything in the content is on the page, nothing student-facing is missing, no answer is printed, the image swap works, and the prompt package is complete and consistent. Eight layout and prompt defects need fixing before John gets it. Five of the eight fixes are already proven in a /tmp copy (DR-02, 03, 04 fully, DR-01 for exercises and recite, DR-06 partly), so this is a short fix-and-re-render pass.

## What passes

**Completeness.** I checked by script against the HTML, with ruby pinyin removed:
- All 8 units have every block in content order, each block exactly once.
- Every typed student string is present: front matter, all units, and the back matter's 2,466 strings.
- Two misses on the scan are not defects:
  - The contents page leaves out the extension titles and characters. That follows DESIGN_SYSTEM §8 (see DR-09).
  - The `generator` provenance string is not printed, which is correct.

**Student edition only.** No `answer`, `answer_note`, `script_zh`, `purpose`, `s_support` or `gloss_signed_off` text appears. The one hit, U4's script line 我天天刷牙，也天天洗手, is also in the 课文, so it is legitimately on the page. The one placeholder brief that contains an answer is DR-10.

**Placeholders.**
- All 115 manifest ids are placed: 181 placements, all at the manifest size, each inside its anchor block.
- Every box shows its id and pixel size.
- `--status` lists ids and the eight reference sheets.
- I tested the swap in /tmp with three PNGs and one non-PNG file. The HTML and PDF embed the images, and avatars update everywhere. The bad file falls back to the placeholder with a warning.
- The HTML is byte-identical across runs, and the repository HTML and PDF match the current script.

**Prompt package.**
- Every prompt carries the global style line and the no-text clause, and none contains CJK text.
- prompts.csv matches the manifest: 123 rows.
- The CHARACTERS.md descriptors appear word for word in every prompt that lists each character. Unit 8 uses the summer variants, and nothing outside Unit 8 does. The "Appears in" lists match the manifest exactly.
- `must_show` facts check out against the text: ten cards 3/2/3/1/1, five-person family, seven-person family with 小文, two black-and-white birds, cat white and dog big with a long tail, three dishes with water and milk, two lanterns, ten dragon dancers.
- Listening answers are protected: 文文 has a bun, no blue, no pen, no dog; 外公外婆 and 小红's cats are never drawn. The 13 `answer_exposure` entries are honest.
- Culture is accurate and respectful: Tang and Song dress, 桃符, zodiac order, the Chinese one-hand count for 6–10, a wingless 龙, summer Spring Festival, and stereotype props excluded.

**README and PROMPT_PACKAGE.** These tell John exactly where files go (`images/<id>.png`, `images/reference/`), how to rebuild, how to list what is missing, and how to regenerate the CSV. The small gaps for running it on his own machine are in DR-14.

## D-B: fix before delivery

| id | Problem | Exact fix |
|---|---|---|
| DR-01 | Headings stranded at the foot of a page: exercise heads (U1 items 4, 9, 18; item 1 in U2, U5, U6, U8; U3's match table split across two pages), recite titles (U2, U3), 拓展阅读 titles (U1, U8), and culture headers above an empty frame (pp47, 100, 159, 186, 216). The U1 activity "minimum" strip is also split. | In `render_design.py` CSS: take `.kind-listen_point, .kind-match, .kind-draw_label` out of the `break-inside: auto` list; add `.ex-main > .prompt, .ex-main > .prompt-en {break-after: avoid}`, `table.recite tr, table.split tr {break-inside: avoid}` and `.minimum {break-inside: avoid}`. For culture and the extension reading, wrap header + picture + first paragraph in `<div class="keep">` with `.keep {display: inline-block; width: 100%}`. The CSS part is tested and fixes the exercise and recite cases. |
| DR-02 | Pinyin syllables run together ("běnZhōngwénshū"). | WeasyPrint ignores padding on the inline-table ruby. Change `.rp ruby` padding to `padding: 0 0 .28em; margin: 0 .1em;`. Tested; the book grows from 255 to 262 pages. |
| DR-03 | Recite lines wrap in mid-line: U4 (…不用/愁), U7 (two lines), U8 (爆竹声中一岁/除). | Add `.rline {white-space: nowrap}`. Tested: no overlap with the picture. |
| DR-04 | The radicals 艹 (U6) and ⺮ (U7) are half lost: the white glyph draws above the coloured circle. | Wrap the glyph in an inner span, add a `top` class for 艹⺮宀亠冖, and add `.radc.top > span {position: relative; top: .3em}`. Tested. |
| DR-05 | U4 vocabulary row 刷牙 is split across pp97–98: the pinyin is on one page, the word on the next. | Put `b1_u04_vocab_body` above the table or float it, not in the nested two-cell table. Add `table.vocab tr {break-inside: avoid}`. |
| DR-06 | Tone marks on p8 are tiny and partly hidden under the cards. | `.tone-mark {position: relative; z-index: 3; margin-top: 3mm; font-size: 28pt; line-height: 1.3}`, then check at 300 dpi. My /tmp test of this one was inconclusive. |
| DR-07 | The stroke-order strip shows the whole character in every box, with numbers at 5.5pt. That is misleading on a child's page, and PROMPT_PACKAGE §9 wrongly says stroke data is wired in. | Wire in Make Me a Hanzi stroke data, or draw empty boxes captioned "笔顺 stroke order — to come". Raise the numbers to 9pt, and correct PROMPT_PACKAGE §9 and DESIGN_SYSTEM implementation note 5. |
| DR-08 | `b1_u05_ex02_icon_puppy` asks for small ears and a short tail. The script says 耳朵很大，尾巴很长, so the icon would steer a child to the wrong answer in item 3. | In the manifest and CSV: a puppy curled up asleep, ears and tail out of view. Update `must_show`/`must_not_show` to match and rebuild the CSV. |

## D-C: suggestions

- **DR-09:** Add the extension reading title and the 拓展 characters to the contents page.
- **DR-10:** Remove the answer text from the `b1_u02_review` brief, make placeholder briefs wrap, and tidy `b1_avatar_wenwen` `reused_at`.
- **DR-11:** Give single-character fill-blanks one 田字格 box, not two.
- **DR-12:** Unit endings run to two mostly empty pages.
- **DR-13:** Running heads sit only 4 mm inside the trim.
- **DR-14:** For John's own machine: use a generic `python3` command, add the WeasyPrint/Pango note, say to install the production fonts before the print render, and note that Midjourney V7 uses `--oref` (not `--cref`).

## Content findings for John (not design fixes)

- **DR-17: U3 blue card, confirmed inconsistent.**
  - The ten cards are listed as 3 red, 2 yellow, 3 green, 1 white and 1 black. That makes ten with no blue, and the speaking model and the activity model repeat the same ten.
  - Then 小红问我：“那个是什么颜色？”我说：“那个是蓝色的。” Nothing else has been introduced, so 那个 can only be read as one of the cards.
  - Exercise 9 asks children to copy this line, and exercise 10 practises 那是蓝色的.
  - Two ways to fix it: give 那个 a real referent, or make one of the cards blue and update every place that lists the ten cards.
  - The art direction (no blue card in `b1_u03_text_scene`) is the right way to hold the picture until John decides.
- **DR-15:** The back-matter "写出十个你最喜欢的字" and the closing line "这一本书，我最喜欢的是：" ask for writing but are typed as speaking text, so the page gives no writing space.
- **DR-16:** The setting lines, the 读后 questions and the radical explanations have no pinyin field, so they print without pinyin.
- **DR-18:** 一个笔记本 and 一本笔记本 are both used in U7.

Every finding, with its exact file and change, is in `review.jsonl`.
