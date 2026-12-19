# CFCS 中文课本 · Book 1 启蒙 Foundation · Design System v1.0

Art director, 19 Dec 2026. Applies to the student edition of `textbooks/content_b1.json` (8 units, ages about 5–8, VCAA F–2, Saturday classes at Casey Foundation Chinese School, Melbourne).

Ground rules carried from the brief and `Rebuild_Workflow_v4.md`:

- Content is the JSON. Design never parses prose, never edits content, never adds words to a page that content does not hold. Every Chinese, pinyin or English string on a page comes from a typed field. The only words Design owns are the fixed bilingual block headers in §6 and page furniture (page numbers, running heads).
- Block order on the page is the order of `unit.blocks`. Book 1 Unit 1 has no `review` block.
- Pictures carry no text. Any Chinese, pinyin, English or number that must appear with a picture is set in type by the layout, never drawn into the image.
- Every illustration has a stable id from `illustrations/manifest.json` and lives at `images/<id>.png`. If the file is missing, the layout draws a placeholder (§10).
- Student edition only: `answer`, `answer_note`, `script_zh` (listening scripts) and teacher notes are never printed.

---

## 1. Page, bleed and grid

| Item | Value |
|---|---|
| Trim | A4 portrait, 210 × 297 mm |
| Bleed | 3 mm all round (full-bleed art is drawn at 216 × 303 mm) |
| Margins | top 15 mm · bottom 18 mm · inside (gutter) 20 mm · outside 15 mm |
| Text block | 175 × 264 mm |
| Columns | 12-column grid, 4 mm gutters (column = 11.25 mm). Common spans: 12 (full), 6 + 6 (half), 4 + 8 (picture beside text), 3 × 4 (card rows) |
| Baseline | 6 mm baseline grid for Chinese body (20 pt Kai with ruby needs ~12 mm per line, i.e. two baselines) |
| Running head | 4 mm above the text block, so it sits 7–11 mm inside the trim (clear of the 5 mm safe area). Verso: 第一册 · 启蒙 Foundation. Recto: 第 N 课 · `title_zh` `title_en` in the unit accent colour |
| Folio | Bottom outside corner, 11 pt, inside a 9 mm circle in the unit accent tint |
| Pagination | Each unit opens on a verso (left page) so the opener spread faces itself. Blocks then flow; a block may break across pages only at exercise-item, vocabulary-row or take-home-day boundaries |

Placements used by the illustration manifest (all at 300 dpi; 1 mm = 11.811 px):

| Placement | Printed size | Pixels | Aspect | Use |
|---|---|---|---|---|
| `cover` | 216 × 303 mm (A4 + bleed) | 2551 × 3579 | ≈ 1 : 1.40 | Front cover |
| `opener` | 216 × 162 mm, bleeds top, left and right | 2551 × 1913 | 4 : 3 | Unit opener picture |
| `full-width` | 175 × 105 mm | 2067 × 1240 | 5 : 3 | 课文 scenes, big culture pictures, front-matter line-up |
| `half` | 85 × 64 mm | 1004 × 756 | 4 : 3 | Recite, culture, extension reading, activity |
| `quarter` | 60 × 45 mm | 709 × 531 | 4 : 3 | Small scenes beside text, review prompts, text spots |
| `spot` | 40 × 40 mm | 472 × 472 | 1 : 1 | Radical corner, small decorations |
| `card` | 38 × 38 mm | 449 × 449 | 1 : 1 | Picture cards (listen-and-point, vocabulary, tone cards) |
| `icon` | 30 × 30 mm | 354 × 354 | 1 : 1 | Listening-option icons (monochrome) |
| `avatar` | 24 × 24 mm, circular crop | 283 × 283 | 1 : 1 | Speaker chips and name-choice portraits |

Generation tip (also in `PROMPT_PACKAGE.md`): generate at the model's native size in the right aspect (e.g. 1536 × 1024 for 3 : 2-ish, 1024 × 1024 for square), then upscale to the pixel size above. The layout scales any image to its box; the pixel size is the minimum for sharp print.

---

## 2. Typography

Book 1 readers are 5–8. Everything is large, open and calm. Chinese is always the biggest thing on the page.

### 2.1 Font stacks (intended production faces → fallbacks available in this workspace)

| Role | Production face | CSS stack (fallbacks last) | Why |
|---|---|---|---|
| Chinese reading text, character cards, recite, exercises | **LXGW WenKai GB** (霞鹜文楷, SIL OFL). Commercial alternative: 方正楷体简体 (FZKai-Z03) or 华文楷体 | `"LXGW WenKai GB", "LXGW WenKai", "FZKai-Z03", "STKaiti", "KaiTi", "WenQuanYi Zen Hei", sans-serif` | Early readers learn the 楷书 shape they will write. Hei faces differ in strokes children copy (e.g. 言, 心, 冫 dots). |
| Chinese headings, unit titles | **Source Han Serif SC** (思源宋体, OFL) Heavy / Bold | `"Source Han Serif SC", "Noto Serif CJK SC", "Songti SC", "WenQuanYi Zen Hei", serif` | Strong, classic heading colour that does not compete with the Kai body |
| Chinese labels in UI furniture (skill tags, badges, small captions) | **Source Han Sans SC** (思源黑体) Medium | `"Source Han Sans SC", "Noto Sans CJK SC", "WenQuanYi Zen Hei", sans-serif` | Legible at small sizes |
| Pinyin (ruby and lines) | **Andika** (SIL, OFL) | `"Andika", "Andika New Basic", "DejaVu Sans", sans-serif` | Designed for beginning readers: single-storey ɑ and ɡ, clear tone marks stacked on ü (ǖ ǘ ǚ ǜ) |
| English | **Andika** for body; **Nunito** (OFL) Bold/ExtraBold for English headings | body `"Andika", "DejaVu Sans", sans-serif`; headings `"Nunito", "Andika", "DejaVu Sans", sans-serif` | Rounded, friendly, same letterforms as the pinyin so children meet one Latin alphabet |
| Numerals in exercise numbers and folios | Nunito ExtraBold | `"Nunito", "DejaVu Sans", sans-serif` | |

Fallback note for the placeholder render: only WenQuanYi Zen Hei and DejaVu are installed here, so the proof PDF shows Hei forms. Before print, install LXGW WenKai GB, Source Han Serif/Sans SC, Andika and Nunito (all free, OFL) and re-render; check the character cards first, because Hei and Kai differ there.

### 2.2 Sizes (print, pt)

| Element | Size / leading | Notes |
|---|---|---|
| Unit title zh (opener) | 44 pt Source Han Serif Heavy, with pinyin ruby 14 pt above | accent-dark colour |
| Unit title en (opener) | 20 pt Nunito ExtraBold | ink |
| Block header zh | 20 pt Source Han Serif Bold | in the header tab, white on accent |
| Block header en | 11 pt Nunito Bold, small caps tracking +40 | ink-60 |
| 课文 / extension reading Chinese | 20 pt Kai, line height 2.3 (ruby sits in the extra leading) | |
| Ruby pinyin over 课文 | 10 pt Andika, centred per character (word pinyin split to syllables only when syllable count = character count; otherwise centred over the word) | `line_pinyin` / `paragraphs_pinyin` are authored and are rendered as given; Bands 1–2 show them |
| Recite lines | 26 pt Kai, ruby 12 pt, line height 2.4 | one line per line of the poem, centred |
| Character card glyph | 72 pt Kai in a 30 mm 田字格 | pinyin 16 pt above |
| Recognise row glyph | 32 pt Kai in 16 mm circles, pinyin 10 pt below | |
| Vocabulary word | 18 pt Kai; pinyin 11 pt; English 10 pt | |
| Exercise prompt zh | 16 pt Kai with 9 pt ruby (from `prompt_pinyin`) | |
| Exercise prompt en | 10 pt Andika italic, ink-70 | |
| Exercise stems / options zh | 18 pt Kai; pinyin from `options_pinyin` / `questions_pinyin` / `stem_pinyin` at 10 pt under each item when present | |
| English body (culture body_en, glosses, dear student en) | 11 pt Andika, leading 15 pt | |
| Culture body_zh | 16 pt Kai with 9 pt ruby from `body_pinyin` | |
| Take-home task zh | 14 pt Kai, task_pinyin 9 pt, task_en 9.5 pt | |
| Captions, badges | 9 pt Source Han Sans Medium / Andika | |
| Minimum size anywhere | 9 pt | Nothing smaller in a book for 5-year-olds |

Chinese punctuation is full-width and never begins a line (标点禁则: no 。，、；：？！” at line start, no “ at line end). The `＿＿` blank marker renders as a 3-character-wide underline (§6.9).

---

## 3. Colour

### 3.1 Core palette

| Token | Hex | Use |
|---|---|---|
| `ink` | #2B2622 | All body text (warm near-black, softer than pure black on cream) |
| `ink-70` | #5E5751 | English secondary text |
| `paper` | #FFFDF7 | Page ground in the HTML; print on uncoated warm-white stock |
| `cfcs-red` | #C8102E | Series mark, cover, 诵读 seal |
| `grid` | #E7A9A9 | 田字格 dashed guides (light red, the classroom convention) |
| `rule` | #D9D2C7 | Hairlines and writing lines |
| `tag-listen` | #1F6F8B | 听说 skill pill |
| `tag-write` | #8A5A2B | 读写 skill pill |
| `ext` | #6B5B95 | 拓展 badge and extension panel edge |

### 3.2 Unit accents (one per unit)

Each unit has an accent (headers, tab, opener band), a dark shade (for any accent-coloured text; ≥ 4.5 : 1 on paper) and a 12 % tint (box grounds).

| Unit | Theme | Accent | Dark (text) | Tint (ground) |
|---|---|---|---|---|
| 1 你好 | coral | #E2725B | #A63F2A | #FCEDE9 |
| 2 我的家 | apricot | #EF8A17 | #A85A00 | #FDF0E0 |
| 3 数字与颜色 | sunflower | #E3B008 | #7D6000 | #FCF5DC |
| 4 我的身体 | leaf | #4C9F50 | #2E6B32 | #EAF4EA |
| 5 动物朋友 | teal | #17877F | #0D5B55 | #E3F2F1 |
| 6 好吃的 | plum | #9B4F96 | #6E3069 | #F3E8F2 |
| 7 我的教室 | sky blue | #2F72B8 | #1E4F85 | #E6EEF8 |
| 8 春节 | festival red + gold | #C62828 (+ gold #C9A227 for ornament only) | #8E1B1B | #FBE7E5 |

Unit 3 teaches colour words. Colours in Unit 3 art must be the true named colours (红 red, 黄 yellow, 蓝 blue, 绿 green, 白 white, 黑 black); the yellow accent is for furniture only.

---

## 4. Icons (drawn as vector by the layout, not generated)

Simple two-tone line icons, 7 mm, accent-dark stroke 1.2 pt, rounded joins:

- 听说: ear + speech mouth. 读写: open book + pencil.
- 诵读: small square red seal (cfcs-red) with a white open-mouth curve.
- 写一写: pencil in a 田字格. 认一认: eye.
- 拓展: a small upward stair. 带回家: a house. 这一课我会: a star.
- Day markers in take-home: sun with the day number set in type.
- Tick boxes: 5 mm rounded squares, 1 pt ink-70.

No icon contains a letter or a character; the label beside it is type.

---

## 5. Illustration style rules

Global look (the exact prompt text is `global_style` in `illustrations/manifest.json`):

1. **Medium:** warm children's picture-book illustration, gouache with soft coloured-pencil texture, gentle clean outlines, flat soft shading, warm off-white ground. One consistent style across all 115 images.
2. **People:** natural proportions (children about five heads tall), kind expressive faces, no chibi, no anime, no exaggerated eyes. East Asian features drawn with the same care and specificity as every other face, never as a caricature. Skin tones vary as the cast sheet says; never "default" everyone to one tone.
3. **Setting:** Melbourne, now. Saturday Chinese school in a borrowed primary-school building (brick, gum trees, wide sky, bright southern light). Homes are ordinary suburban Melbourne homes, with Chinese family life shown as it actually is: chopsticks and bowls, a rice cooker, tea, red at New Year. No stereotype props (no conical hats, no queues, no fans and gongs as decoration, no Japanese or Korean dress or architecture in Chinese scenes).
4. **Season:** the book runs through a school year; Spring Festival (Unit 8) falls in **high summer** in Melbourne, so Unit 8 people wear summer clothes, windows are open, the evening is light. No snow anywhere in the book.
5. **Classical poems:** Tang and Song scenes show period dress and buildings of that dynasty (round-collared robes, 幞头 headwear for Tang scholars; Song townhouses with wooden doors). The poet is shown respectfully, never as a cartoon sage.
6. **No writing in pictures:** no letters, numbers, Chinese characters, pseudo-characters, logos or signage. Where the real object carries writing (春联 couplets, 红包, blackboard, books, name cards), draw it blank or with a plain gold border. A blank couplet is a known compromise; the layout may later set real couplet text in type over a clean area if John wants it.
7. **Composition:** one clear focus, uncluttered background, readable at the printed size. Faces turned toward the viewer or each other. Leave quiet areas where the placement needs them (cover top third for the title; opener bottom band for the title).
8. **Facts:** every picture obeys its manifest entry's `must_show` and `must_not_show`. Counts, colours, who-is-present and who-is-whose-sibling come from the text and are not decoration.
9. **Answer safety:** a picture never shows the answer to an item whose source is not the printed text beside it: listening scripts (文文's talks), pair-work and personal answers, fill-blank and choose items, or the labels of listen-and-point cards. 课文 and extension-reading scenes do illustrate the text faithfully, so they can show facts the text states (e.g. Mingming's five-person family). Each such case is listed under `answer_exposure` in the manifest so John can recompose any he wants hidden.
10. **Animals:** real animals drawn accurately and kindly. The Chinese dragon (龙) is long and serpentine, four-legged, no wings, with whiskers and branching horns.
11. **Consistency:** recurring people use the fixed descriptors in `CHARACTERS.md`, generated from the reference sheets first (`PROMPT_PACKAGE.md` §3).

---

## 6. Block styles

Every block starts with a **header tab**: a rounded tab (8 mm high) in the unit accent holding the Chinese header in white (20 pt serif bold) with its icon, and the English header in ink-60 beside the tab (11 pt Nunito, small caps). Headers are Design's fixed words:

| Block `type` | Header zh | Header en | Icon |
|---|---|---|---|
| `review` | 复习 | Review | star-loop |
| `recite` | 诵读 | Read Aloud | seal |
| `characters_core` | 写一写 · 认一认 | Write It · Know It by Sight | 田 / eye |
| `vocabulary` | 词语 | Words | — |
| `text` | 课文 | Text | open book |
| `culture` | 文化 | Culture | lantern |
| `exercises` | 练习 | Exercises | pencil |
| `activity` | 活动 | Activity | two figures |
| `speaking` | 说一说 | Speaking | speech |
| `i_can` | 这一课我会 | What I Can Do Now | star |
| `take_home` | 带回家 | Take Home | house |
| `extension` | 拓展 | Going Further | stair |

The words 写一写, 认一认, 诵读, 拓展, 带回家 and 这一课我会 are the ones `front_matter.conventions` teaches, so the headers and the conventions page agree.

### 6.1 Review 复习 (units 2–8)
Accent-tint box, full width. Row 1: `read_chars` as 16 mm circles (32 pt Kai, no pinyin — these are review characters). Row 2: `say_prompts` as speech-bubble chips (zh 16 pt + pinyin 9 pt + en 9.5 pt), with a 听说 pill. Row 3: `find_task` (zh + pinyin + en) with a 读写 pill. Units 2 and 3 have a `quarter` picture at the right of the say-prompts (the "这是谁？" prompt needs a person to point at). `recycle_words` print as a light chip strip under row 1, pinyin under each (generated list; Bands 3–4 use it more; Book 1 shows it small).

### 6.2 Recite 诵读
Two-column: lines 7 columns, picture 5 columns (`half`). Title zh 22 pt serif with ruby; title_en 11 pt; author · dynasty as a small line (e.g. 唐 · 李白; `本书原创 · 当代` for original chants). Lines 26 pt Kai with 12 pt ruby from `lines[].pinyin` (a line never wraps; the size steps down for long lines, see Implementation note 11), centred, generous leading, a faint red seal at the top right. `gloss_en` in a cream box under the lines, 10 pt italic. `follow_along` as three numbered steps with icons (repeat after teacher / say / take home). `kind: classical` adds a thin vertical red rule at the left of the lines; `original_rhyme` uses a playful wavy rule.

### 6.3 Characters 写一写 · 认一认
**Core cards**, two per row (each 85 × 70 mm, seven cards = four rows, last row has one card plus the recognise row panel):

```
┌──────────────────────────────────────────────┐
│ [pinyin 16pt]                 7画 · 部首 亻    │
│ ┌──────┐  meaning_en (11pt bold)              │
│ │  你   │  字源 / 记一记: etymology.zh (11pt Kai)│
│ │ 田字格│  etymology.en (9pt)                   │
│ └──────┘                                       │
│ stroke-order strip: 7 small boxes, step n bold │
│ compounds: 你好 nǐ hǎo hello · 你们 … · 你的 … │
│ 例句: zh (14pt Kai) / pinyin / en             │
│ trace row: 2 grey trace glyphs + 4 empty 田字格 │
└──────────────────────────────────────────────┘
```

- The 田字格 is 30 mm, solid 1 pt outer border in accent-dark, dashed light-red cross and diagonals off (Book 1 uses the plain 田 cross only).
- Stroke count prints as “N画”, radical as “部首 X”, both in Source Han Sans 10 pt on a tint pill.
- `etymology.kind`: `documented` gets the label 字源 (seal icon); `mnemonic` gets 记一记 (bulb icon). Never print one as the other.
- Stroke-order strip is to be derived from the glyph by Design (stroke data such as Make Me a Hanzi; its stroke graphics are under the Arphic Public License). No stroke data is wired in yet: the render draws empty numbered boxes (one per stroke, numbers 9 pt) captioned 笔顺 stroke order (to come).
- The anchor card (`characters_core.anchor`) gets a small star in the top-left corner.
- **Recognise row** (`recognise_row`, 8 characters): a single strip of 16 mm circles under the cards, eye icon, 32 pt Kai, pinyin below from the progression/appendix. No writing boxes.
- No pictures on character cards in v1 (etymology drawings of ancient forms are specialist work; if wanted later, a calligrapher or designer draws them, not an image model).

### 6.4 Vocabulary 词语
Three-column table (word 18 pt Kai · pinyin 11 pt Andika · English 10 pt), zebra rows in accent tint. `must_know` words: bold word, a small star at the left. `tier: "L"` rows: a 拓展 badge (ext colour) at the right and the row text in ink-70. `note_en` prints as a 9 pt line under its row. Units 5–8: the listen-and-point picture cards also sit above the vocabulary table as a labelled strip (38 mm cards, the word in type under each card, 18 pt Kai + pinyin); the same images appear unlabelled in exercise 1. Unit 4: the `half` body figure (`b1_u04_vocab_body`) sits centred above the table, unlabelled; the body words are read from the table. Vocabulary rows never split across pages.

### 6.5 课文 Text
Full-width `full-width` scene picture first (the 课文 scene), then the text. Title zh 24 pt serif with ruby; `setting.en` as an 10 pt italic line under the title (the setting is Design-visible context; `setting.zh` prints above it at 12 pt Kai with ruby only if it fits — it is authored text and both are printed in Book 1).

- **Dialogue** (`form: dialogue`, units 1 and 6): one row per turn. Left: speaker chip = circular `avatar` image (24 mm) + `speaker_zh` (14 pt serif bold) with `speaker_pinyin` under it. Right: `line_zh` 20 pt Kai with ruby from `line_pinyin`, on a soft speech-bubble ground tinted per speaker (明明 pale yellow, 小红 pale red, 王老师 pale green, 小红妈妈 pale rose). Speaker, pinyin and speech are separate fields and stay separate.
- **Prose** (`form: prose`): paragraphs 20 pt Kai with ruby from `paragraphs_pinyin`, first-line indent 2 characters, paragraph space 4 mm. Units 5 has two `quarter` spot pictures floated right beside paragraphs 4 and 5 (王老师's birds; 小红's fish and bug).
- **after_tasks**: a "读后" panel under the text: three questions (zh + pinyin + en), each with a bullet; the one starting 说一说 gets the 听说 pill.

### 6.6 Culture 文化
Rounded box, 2 mm accent border on the left, accent tint ground, lantern icon in the header. Layout 7 + 5: text left, `half` culture picture right (Unit 5 has a second `half` picture below the first). `body_zh` 16 pt Kai with ruby from `body_pinyin`; `body_en` 11 pt below. `terms` as a mini-glossary table (zh · pinyin · en). `glossed` entries print as tiny footnote rows (zh pinyin — en) under the body, 9 pt, so every character the child cannot read has pinyin and English.

### 6.7 Exercises 练习
Each item is a block with:
- **Number** in a 9 mm accent circle (Nunito ExtraBold) at the left.
- **Label**: `label_zh` if present, otherwise the kind's default label (listen_point 听一听，指一指 · listen_answer 听一听 · match 连一连 · fill_blank 填一填 · choose 选一选 · reorder 排一排 · write_sentence 写一写 · write_paragraph 写一写 · translate 说一说 / 读一读 · ask_answer 问一问 · speak 说一说 · find_radical 找一找 · true_false 对不对 · read_answer 读一读，答一答 · draw_label 画一画，写一写) — these defaults are only used where the prompt itself does not start with them; in Book 1 every `prompt_zh` already starts with its verb, so the label line is usually `label_zh` alone.
- **Prompt**: prompt_zh with ruby + prompt_en.
- **Skill pill** at the right edge of the number row: 听说 (tag-listen) or 读写 (tag-write), from `skill` (explicit on every Book 1 item).
- **Stream badge**: `stream: "L"` items carry the 拓展 badge beside the number.
- `follows` items: a small "← 第N题" link chip, in type from the prompt (the prompt already names 第N题; the chip only adds the arrow).

Kind-specific layouts:

| Kind | Layout |
|---|---|
| `listen_point` | Option tiles, 4 per row. Units 1 and 3: word tiles (18 pt Kai + `options_pinyin`), Unit 3 colour words get a small swatch dot of the true colour. Unit 2: the family picture (`full-width`), no labels, then the word tiles as a reference strip. Unit 4: word tiles only (children point on themselves). Units 5–8: picture cards (38 mm, no labels) — the word tiles are not printed with them, because the child must match sound to picture. |
| `listen_answer` | Optional question line (questions_zh + pinyin), then option chips with tick circles. Unit 1 item 2: the three options get `avatar` portraits above the names. Unit 5 item 2: the three options get monochrome `icon` drawings. `script_zh` never prints. |
| `match` | Two columns, left zh (18 pt), right English, dots to join. Right column order is a deterministic shuffle (seed = unit × 100 + item n) — content stores pairs in answer order. |
| `fill_blank` | Word bank chips (from the prompt) above; stems numbered (1)(2)…; each `＿＿` is a 3-character underline; one small 田字格 box replaces the line when the answer is one character (Book 1: yes, use 田字格 for single-character blanks). |
| `choose` | Option chips at top; each stem with `＿＿` rendered as an empty bracket （　　）. |
| `reorder` | Each set as word tiles in dashed boxes, then a 田字格 writing row with as many boxes as the sentence length + 1. |
| `write_sentence` | Each stem (or pinyin stem) on its own line, then 田字格 rows: box count = characters in the stem's answer + 2, wrapping at 12 boxes per row. |
| `write_paragraph` | Stems as a faint scaffold (14 pt Kai, ink-70), then 4 rows × 12 田字格 boxes. A note "不会写的字，可以写拼音" is NOT added (it is teacher-side); content handles that. |
| `draw_label` | A framed drawing box (full width × 70 mm, rounded, dashed accent border) with the stem printed above, then one 田字格 row for labels. |
| `translate` | Stems (zh with `stem_pinyin` or `stem_en`) numbered; a speech icon when skill is 听说 (say it), a writing line when 读写 (Book 1 has L-stream "say it in English" items marked 读写 in content; render them with a speech icon and no line — the prompt says 说一说). |
| `ask_answer` | Questions in speech bubbles with `questions_pinyin`; a two-person icon. No lines. |
| `speak` | Optional `stem_zh` frames as a script card (speaker labels from the stem text); microphone icon; no lines. |
| `find_radical` | The radical in a big accent circle; options as character tiles; a 田字格 row for writing the found characters. |
| `true_false` | Each stem with two tick boxes labelled 对 and 不对. |
| `read_answer` | Questions numbered with one 田字格 row each. |

Writing lines: Book 1 children write in 田字格 only (16 mm boxes, accent-dark border 0.75 pt, light red dashed cross). No ruled English-style lines for Chinese.

### 6.8 Activity 活动
Accent-tint card with a rounded top band: `title_zh` (20 pt serif) + `title_en`. `half` picture at the right (the activity in action). `steps` numbered 1–4 with zh (14 pt Kai + ruby) and en. `say_model` in a speech bubble (zh with pinyin + en). `minimum` in a gold-edged "每人都要说" strip at the bottom with a check icon.

### 6.9 Speaking 说一说
A single wide speech card: Mingming's `avatar` at the left (every Book 1 speaking model is in Mingming's voice — "你好！我叫明明"), `model.zh` 18 pt Kai with ruby, `model.en` 10 pt beneath. Microphone icon, 听说 pill.

### 6.10 I can 这一课我会
Checklist of `statements`: each with a 6 mm tick box, zh 14 pt with pinyin, en 9.5 pt. No grading faces, no stars to fill (the conventions say "tick honestly — not for marking"). `closing_line_zh` at the bottom with its `＿＿` as a 3-character 田字格 strip, `closing_line_pinyin` above.

### 6.11 Take home 带回家
Two-column table, five rows (Day 1–5), house icon in the header.
- Left column header: 听说 · Listen & Speak — for everyone (tag-listen colour).
- Right column header: 读写 · Read & Write — Stream L and anyone who wants more (tag-write colour, 拓展 badge).
- Each cell: day sun-marker, `task_zh` 13 pt Kai with `task_pinyin`, `task_en` 9 pt, tick box at the end.
- A small strip under the table: a 5-tick "我做了" row per track (Design furniture, no text beyond the header words).
No pictures in take-home (the tasks use the child's own home, photos and drawings).

### 6.12 Extension 拓展
A panel with a 3 mm `ext` left edge and a pale lilac ground (#F1EEF6), so the whole extension reads as "going further".
1. **Cards**: the three extension cards in the core-card layout at 85 % scale.
2. **Radical corner** (Bands 1–3): a rounded box, `spot` picture at the left (the real-world thing the radical pictures), the radical 56 pt in a circle, `explain_zh` with ruby, `explain_en`, and `family` as four character chips (char + pinyin + meaning).
3. **Reading 拓展阅读**: title with ruby, `half` picture right (Unit 8: `full-width` above the reading, because the ten dancers need the width), paragraphs 18 pt Kai with ruby, after_tasks as in 课文.
4. **Writing task**: zh + en prompt, `scaffold_zh` as faint lines, then 4 rows of 田字格.

---

## 7. Unit opener spread

**Verso (left page):** the `opener` picture bleeds off the top, left and right (216 × 162 mm, top 162 mm of the page). Under it, on paper:
- A 34 mm-high band: unit number as 第一课 in a large accent circle (Source Han Serif Heavy 28 pt, white) at the left; `title_zh` 44 pt with ruby pinyin; `title_en` 20 pt.
- Below the band: the unit's "this unit you will" strip — not authored, so Design prints only data that exists: the seven core characters as small glyph chips (from `characters_core.cards`), the recite title (`recite.title_zh` · `title_en`), and the 课文 title. No invented goal sentences.

**Recto (right page):** the unit's first blocks begin (Unit 1: 诵读; Units 2–8: 复习 then 诵读).

---

## 8. Front matter

In order:
1. **Cover** (`b1_cover`, full bleed): the art fills the page; the title area is the calm top third. Type: 中文课本 (Source Han Serif Heavy 60 pt, cfcs-red, with pinyin Zhōngwén kèběn 16 pt), 第一册 · 启蒙 (28 pt), Book 1 · Foundation (18 pt Nunito), and the school name in English at the foot (Casey Foundation Chinese School) on a white band. These strings are series/edition furniture, not unit content.
2. **Title page**: the same title block in ink, small CFCS seal.
3. **认识一下 Meet the children** (`b1_fm_meet_characters`, full-width): the line-up of 明明, 小红, 文文 and 王老师, names set in type under each figure (names only — no facts that the units teach).
4. **亲爱的同学 Dear student**: `dear_student.paragraphs` 18 pt Kai with ruby from `paragraphs_pinyin`; `dear_student.en` in a cream box; `quarter` spot picture (王老师 welcoming children).
5. **Conventions 怎么用这本书**: `conventions` as a two-column table of icon + zh + pinyin + en (icons from §4 for the six that have one).
6. **拼音和声调 Pinyin and the tones** (`pinyin_page`): title, `body_en`, then the `tones` table as five cells — four tone cards with pictures (mā mum, má hemp, mǎ horse, mà to scold) and the neutral-tone cell (ma, question particle) with a speech-bubble icon only. Mark, example (Andika 28 pt) and meaning in type under each card.
7. **题目里的字** (`instruction_page`): note zh/en, then the 61 characters in a 10-column grid of 16 mm cells, pinyin under each.
8. **目录 Contents** (`contents.rows`, generated): one row per unit — unit number circle in its accent, title_zh/en, 课文 title, recite title, core characters as chips. `s_support` is not printed in the student edition.

## 9. Back matter

1. **第一册 复习 Book 1 Review** (`back_matter.review.blocks`): `review` (56 `read_chars` in a grid), `recite_index` (eight poems with unit circles), `character_recall` (unit rows of core + extension chips with tick boxes), `vocabulary_review` (unit lists with pinyin), `i_can` (as §6.10). One `half` picture (`b1_bm_review`) at the head.
2. **Appendix 附录** (`back_matter.appendix`, generated by `build_backmatter.py`): tables for core characters, extension characters, recognise characters, vocabulary index, poems, radical corners, totals. Compact 10 pt tables, zh 13 pt Kai. `s_support_index` is teacher-side and not printed in the student edition.

## 10. Placeholders and image swap

- The renderer looks for `textbooks/design/book1/images/<id>.png` for each manifest entry placed on the page.
- **Found:** the image is placed in its box, `object-fit: cover` for `opener`/`cover`, `contain` for cards and icons; `alt` is `alt_zh` + " / " + `alt_en`.
- **Missing:** a placeholder box of the exact printed size: accent-tint ground, 1 pt dashed accent-dark border, a picture glyph, and three lines of 8 pt text — the id, the pixel size, and the one-line brief (the first sentence of `purpose`). In the HTML the `<img>` has an `onerror` that swaps in the same placeholder, so a broken file also shows the brief.
- Avatars and card sets are single files reused in several places (`reused_at` in the manifest); replacing the file updates every place.

## 11. Accessibility and print

- Contrast: every text colour on its ground ≥ 4.5 : 1 (accent-dark values above were chosen for this).
- No information by colour alone, except Unit 3, where the colour itself is the lesson and every colour also has its word.
- HTML: `lang="zh-Hans"` on Chinese, `lang="zh-Latn-pinyin"` on pinyin, `lang="en-AU"` on English; ruby uses `<ruby><rb>…</rb><rt>…</rt></ruby>`.
- Print: CMYK conversion at the printer; keep cfcs-red and festival red out of-gamut-safe (#C8102E prints well). 300 dpi images minimum. Uncoated 120 gsm warm white for the inside pages; writing in 田字格 with pencil must not show through.

---

## Implementation notes (layout engineer, 19 Dec 2026)

Renderer: `textbooks/design/render_design.py` (WeasyPrint for the PDF; the same HTML is the screen edition). Where the render differs from the sections above, this is what it does and why.

1. **Ruby (§2.2).** WeasyPrint has no ruby layout, so `<ruby><rb>字</rb><rt>zì</rt></ruby>` is styled as an inline table with `rt` as the header row; browsers render the same CSS the same way. Pinyin is split to one syllable per character with `textbooks/pinyin_align.py` (1,402 of the 1,403 Book 1 zh/pinyin pairs align; the exception is the ＿＿ conventions row, whose pinyin prints in its own column), so word grouping is not shown in the ruby. Each ruby cell has .1 em side margins so neighbouring syllables never run together (WeasyPrint ignores padding on an inline table). Unit titles, 课文 titles, recite titles, setting lines, activity steps and radical explanations carry no pinyin field, so they print without ruby (only the cover's *Zhōngwén kèběn* is Design furniture).
2. **Fonts (§2.1).** Only WenQuanYi Zen Hei and DejaVu are installed, so the proof shows Hei forms and DejaVu pinyin; the CSS declares the production stacks first.
3. **Bleed and folio (§1).** The PDF page box is 216 × 303 mm with an A4 TrimBox, no crop marks. Running heads and folio circles are page-margin boxes per unit (named pages); unit opener pages carry neither. Each opener is forced to a verso, which leaves a blank recto before six of the eight openers.
4. **Grid (§1, §6).** The 7 + 5 and picture-beside-text layouts are a two-cell table (recite, review, radical corner) or a right float of the picture (culture, activity, 课文 spots, extension reading, dear student). The Unit 4 vocabulary picture sits above the table instead, so that no vocabulary row is inside a nested cell (rows there cannot be kept whole). Recite lines never wrap; table rows in these layouts never split. The culture header, its picture and `body_zh` are one unbreakable box (the English, terms and glossed rows continue in a second tinted box), and the 拓展阅读 label, title, picture and text are one unbreakable box, so no header is left alone at a page foot. WeasyPrint does not wrap text beside a float holding two stacked pictures, so the Unit 5 culture box puts its two `half` pictures side by side above the text instead of one below the other.
5. **Character cards (§6.3).** Etymology runs full width under the glyph row (meaning and compounds sit beside the 田字格), so cards are taller than 70 mm and print four to a page. **No stroke data is wired in.** The stroke-order strip is one empty dashed box per stroke, numbered 1…n in 9 pt, under the caption 笔顺 stroke order (to come); no glyph is drawn in the boxes, so the strip cannot be misread as stroke order. Wiring in Make Me a Hanzi `graphics.txt` (strokes 1…n drawn cumulatively, the current stroke in the accent colour) is later work.
6. **田字格 rows (§6.7).** Twelve 16 mm boxes (192 mm) do not fit the 175 mm text block, so writing rows wrap at **10 boxes**; `write_paragraph` and the extension writing task are 4 rows × 10.
7. **Exercises (§6.7).** `match` uses the right-column rotation of `render_r5.student_pairs` (the reader's and the offline audit sheet's order) instead of seed unit × 100 + n, so every printed student page agrees. `fill_blank` draws one 田字格 box where that blank's answer is one character (the answer is read for its length only, never printed), otherwise a 3-character underline. `find_radical` has no typed radical field (the radical is only inside the prompt prose), so the big radical circle is omitted and the options print as character tiles with a 田字格 row. A kind's default label prints only when the prompt does not already open with its verb (X一X or the default itself). `translate` items all get the speech icon and no line, as §6.7 asks for Book 1.
8. **Recognise-row pinyin (§6.3).** The content has no pinyin field for R characters, so the reading is taken from the book's own aligned vocabulary, compound and 课文 pinyin; the appendix recognise list uses the same readings.
9. **Placeholders (§10).** Boxes under 40 mm (cards, icons, avatars) show the id and pixel size at 6 pt and keep the brief in the HTML tooltip, because 8 pt lines do not fit; larger boxes show glyph, id, pixel size and brief at 8 pt. A file that is missing or unreadable is drawn as the placeholder.
10. **Furniture.** Take-home "我做了" strip = five numbered tick boxes per track, no words. Appendix totals use bilingual labels; `s_support_declared`, `s_support` and `s_support_index` are not printed. Back matter order follows §9 (Book Review, then Appendix). The paper colour #FFFDF7 is used on screen only; print relies on the stock.
11. **Fixes after the design review (19 Dec 2026).** Recite lines never wrap; to keep the 7 + 5 split inside the text block the line size steps with the longest line (punctuation counted): 26 pt up to 6 characters, 24 pt at 7, 20 pt at 8, 18 pt at 9, 16 pt beyond. On the pinyin page the four tone marks are drawn as 20 × 10 mm strokes (the modifier-letter glyphs ˉ ˊ ˇ ˋ are only a few points high in any font); the content's mark stays in the HTML as text. Exercise prompts never end a page; listen-and-point, match and draw-and-label items are kept whole; the activity's 每人都要说 strip and the speaking card are kept whole; the take-home and speaking tables use fixed column widths, so a long ruby line cannot push them past the margin; a full-width picture inside an exercise keeps to the text block. Top-position radicals (艹 ⺮ 宀 亠 冖) are lowered .3 em inside the radical-corner circle.
