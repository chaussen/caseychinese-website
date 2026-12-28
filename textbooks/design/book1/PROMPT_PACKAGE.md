# Book 1 · Illustration prompt package

For John. Everything you need to make the pictures for Book 1 (中文课本 第一册 启蒙) with any image tool, and to drop them into the book. No image generator was available in the build workspace, so the rendered PDF and HTML show labelled placeholder boxes; each box is replaced the moment its PNG exists.

## 1. Files

| File | What it is |
|---|---|
| `illustrations/manifest.json` | The master list: every image in reading order, with id, file name, where it sits, printed and pixel size, alt text, purpose, `must_show`, `must_not_show`, characters, the full prompt and the negative prompt. **This is the source of truth.** |
| `illustrations/prompts.csv` | `id, size, prompt, negative_prompt` for batch tools: 8 reference sheets first, then the 113 book images. Generated from the manifest. |
| `CHARACTERS.md` | The cast: facts from the text, look, clothes, colours and the fixed descriptor string for every recurring person and animal. |
| `../DESIGN_SYSTEM.md` | The series design system (round 2): band colours, type, page grid, picture size classes (§9) and the illustration style rules (§12). `book1/DESIGN_SYSTEM.md` now only points there. |
| `images/` | Put finished PNGs here, named `<id>.png`. Reference sheets go in `images/reference/` (not printed). |

Counts: **113 book images** (1 cover child, 8 unit openers, 5 wide, 10 scenes, 31 insets, 10 spots, 40 picture cards, 3 line icons, 5 avatars) plus **8 reference sheets**.

**Round 2 (19 Dec 2026):** the pages are denser, so the pictures print smaller. Every placement changed name and size (table in §5); the framing sentence inside every prompt was rewritten to match, so regenerate from the new prompts rather than reusing round-1 crops. `b1_cover` is now the one cover child (Mingming) in the cover's arch window, not a full-page scene. Two decorative 课文 spots were dropped: `b1_u05_text_spot_birds` and `b1_u05_text_spot_fish_bug`. No id was renamed; every picture an exercise uses is kept.

## 2. The global style prompt

**Style changed on 19 Dec 2026 (John):** the earlier gouache picture-book style read as too "AI". Every picture now uses one minimalist style: the look of a mainland Chinese primary-school textbook, with the quiet feel of Chinese ink-and-wash painting. The manifest and `prompts.csv` already carry the new style in every prompt and the new style negative in every negative prompt; ids, sizes and aspects did not change. If you made pictures in the old style, regenerate them.

Every book prompt already starts with this and ends with the no-text clause. If your tool has a separate style field, put the style there and keep the rest.

```text
Minimalist illustration in the style of a mainland Chinese primary-school textbook, with the quiet feel of Chinese ink-and-wash painting (水墨淡彩, 白描): confident brush-ink outlines that vary in thickness, very few details, simple rounded shapes, flat pale washes of traditional mineral colours (soft indigo, pale ochre, cinnabar red, celadon green, light ink grey) on plain rice-paper white, lots of empty space (留白), backgrounds suggested with a few strokes or left blank. Children drawn simply and naturally, about five heads tall, small calm features, dot-like eyes, no blush gradients. Hand-painted, printed-book look; not digital, not glossy.
```

What to look for when you judge a result: brush-ink outlines that vary in thickness; flat pale washes, not gradients; a lot of plain paper left empty; backgrounds of a few strokes or none; small calm faces with dot eyes. Reject anything glossy, airbrushed, softly blurred all over, or "cute big-eyed".

Style negative (the style terms inside every negative prompt; `style_negative` in the manifest):

```text
soft watercolour blur, airbrush, glossy digital painting, smooth gradients, 3D shading, rim light, bokeh, highly detailed background, cute big-eyed cartoon, anime, chibi, pastel kawaii, generic AI illustration look
```

Tools with no negative-prompt field (Gemini, ChatGPT and other chat tools): end the prompt with `Avoid:` followed by the style negative.

No-text clause (every prompt):

```text
Absolutely no text anywhere in the image: no letters, no numbers, no Chinese characters, no pseudo-writing, no signage, no labels, no logos, no watermark.
```

Global negative prompt (tools that take one; Midjourney: put the key words after `--no`):

```text
text, letters, words, numbers, digits, Chinese characters, pseudo-Chinese characters, fake writing, calligraphy, captions, speech bubbles, labels, signage, logo, watermark, signature, frame, border, soft watercolour blur, airbrush, glossy digital painting, smooth gradients, 3D shading, rim light, bokeh, highly detailed background, cute big-eyed cartoon, anime, chibi, pastel kawaii, generic AI illustration look, caricature, slanted-eye stereotype, stereotyped costume, conical straw hat, queue hairstyle, Japanese clothing, kimono, Korean hanbok, pagoda clutter, extra fingers, missing fingers, fused fingers, deformed hands, extra limbs, distorted face, asymmetrical eyes, creepy, scary, gloomy, snow
```

The three monochrome option icons (`b1_u05_ex02_icon_*`) keep their own line-drawing style on purpose, so they show no colour (it already sits well beside the ink-and-wash pictures):

```text
Simple children's-book line drawing in one warm-grey ink on a plain white ground, even 3 px outline, no colour fill, no shading, no background, friendly and generic.
```

## 3. Characters first: keep everyone the same in every picture

1. **Generate the 8 reference sheets** (batch A, ids `ref_*`, top of `prompts.csv`). Make 4–8 tries each and keep the one that matches `CHARACTERS.md` best. Check: hair, signature colours, age and height relative to the others, and the "Never draw" list (e.g. 文文's hair always in the bun; 明明 never in glasses).
2. **Save them** as `images/reference/<id>.png` and write down the seed and tool in the seed log below. They are never printed.
3. **Generate every later image with its reference sheets attached** — the manifest's `characters` list says which ones. How, by tool:
   - *Midjourney:* attach the sheet as a character reference. **V7:** omni reference, `--oref <url of ref sheet> --ow 100` (lower `--ow`, e.g. 25–50, when only the face must match and clothes change, e.g. Unit 8 summer). **V6:** `--cref <url of ref sheet> --cw 100` (`--cw 30` for face only); `--cref`/`--cw` do not work in V7. Set a style reference from your first approved opener with `--sref <url>` and reuse it for all images. Aspect: `--ar` from the table in §5. Keep `--seed` the same within a unit for a stable look.
   - *ChatGPT / GPT-image and similar chat tools:* upload the relevant reference sheet(s) and the approved cover in the same message, then paste the prompt from the manifest. One image per request. Say "match the attached reference exactly".
   - *Stable Diffusion XL / Flux (local or hosted):* use IP-Adapter (or a reference-only ControlNet) with the reference sheet; for the four main characters, a small LoRA trained on 15–20 approved images is the most reliable route once the first units are done. Fix the seed per image and record it; img2img from an approved image (denoise 0.35–0.5) is the safest way to make a variant.
4. **One person per pass if needed.** Scenes with many recurring people (e.g. `b1_u02_text_scene`, `b1_u08_text_scene`) may need inpainting: generate the room and the layout first, then inpaint each character with their own reference.
5. **Descriptors are fixed.** Do not paraphrase them; the manifest prompts already contain the exact strings from `CHARACTERS.md`. Unit 8 uses the summer variants.

Seed log (fill in as you go):

| id | tool + version | seed | references used | date | kept? |
|---|---|---|---|---|---|
| `ref_mingming` |  |  |  |  |  |
| `ref_xiaohong` |  |  |  |  |  |
| `ref_wenwen` |  |  |  |  |  |
| `ref_wang_laoshi` |  |  |  |  |  |
| `ref_mingming_family` |  |  |  |  |  |
| `ref_xiaohong_family` |  |  |  |  |  |
| `ref_classmates` |  |  |  |  |  |
| `ref_animals` |  |  |  |  |  |

## 4. Order of work

| Batch | What | Why this order |
|---|---|---|
| A | 8 reference sheets | Fix every face, outfit and the style before anything else |
| B | 5 avatars (`b1_avatar_*`) | Small, fast, and they confirm each main face; they are reused across the book |
| C | Cover, character line-up, the 8 课文 scenes | The pictures children look at most; settle consistency here |
| D | Openers, recite, culture, activity, review, extension scenes | Same cast, now with a stable look |
| E | Picture cards, line icons, radical spots | No recurring characters; can be batched in any tool in one go |

Within each batch, work unit by unit (manifest `order`). Approve the Unit 1 scenes with a colleague before generating the rest: a style change later means redoing everything.

## 5. File names and sizes

- **Name:** exactly `<id>.png`, lower case, as in the manifest (`file` field). Never rename an id; the layout looks them up by id.
- **Format:** PNG, sRGB, no transparency needed (cards on warm off-white are fine; the layout places them on paper). No text, no frame, no border.
- **Size:** at least the pixel size below (300 dpi at the printed size). Most tools generate around 1024–2048 px: generate in the right aspect, then upscale (2× or 4× with any upscaler) to at least the pixel size. Larger is fine; smaller prints soft.
- **Crop:** openers bleed off the top, left and right page edges (3 mm); keep faces and important detail at least 15 mm in from those edges. The cover child sits in an arch-topped window: the top-left and top-right corners are cut away, so keep them plain sky. Avatars are printed in a circle; keep the whole head inside the central circle. Picture cards are also printed as 11 mm thumbnails in the vocabulary table, so the subject must read at that size.
- **Openers: keep every figure in the central band (layout review 3, 20 Dec 2026).** Compose every opener for the full 2551 × 1417 px, but keep all figures, faces and anything that matters inside the **central 2551 × 1122 px band**: the layout may cut an opener by up to 25 mm (12.5 mm, 148 px, from the top and the bottom equally) so that the unit's review fits on the opener page. It does so now (render after layout review 4, 20 Dec 2026, and again after run 4, 21 Dec 2026) for `b1_u03_opener`, `b1_u04_opener` and `b1_u06_opener` (printed slot 216 × 95 mm, 2551 × 1122 px; their placeholders say so); after layout review 3 it was U2, U3 and U6. Which openers are cut changes from render to render, so compose all eight the same way. Keep the top and bottom 148 px to sky, ground or wall.
- **Insets printed one size up (layout reviews 3 and 4).** To fill a page, the layout prints some insets at the scene size, 88 × 66 mm, the same 4:3 shape. Now (render after run 4, 21 Dec 2026): `b1_u01_activity`, `b1_u03_activity`, `b1_u04_culture`, `b1_u04_ext_reading`, `b1_u05_culture_panda`, `b1_u07_activity`, `b1_u07_culture` and `b1_u08_culture`; after layout review 4 it was `b1_u04_culture`, `b1_u05_ext_reading` and `b1_u06_ext_reading`. Which insets are enlarged changes from render to render, so **make every culture, activity and 拓展阅读 inset at least 1039 × 780 px** (the prompt and the composition do not change; only the pixel size does); then any of them prints sharp at either size. The manifest gives the ones enlarged now their printed slot as `slot_mm` / `slot_px`.
- **Picture cards may print smaller (layout review 4).** Where a picture-card strip would push the next exercise to the next page, the layout sets that strip's cards smaller (down to 18 mm, rows rebalanced): now Unit 5 item 1 (20.5 mm, rows of 5 + 4), Unit 6 item 1 (18.1 mm, one row of 9) and Unit 8 item 1 (20.5 mm, 5 + 5). The art does not change: make every card at 307 × 307 px as before, and keep its one subject large and centred so it reads at 18 mm.

| Placement | Printed (mm) | Minimum pixels | Aspect | Midjourney `--ar` | Used for |
|---|---|---|---|---|---|
| `cover` | 136 × 136 | 1606 × 1606 | 1:1 | `--ar 1:1` | the one cover child (arch window) |
| `opener` | 216 × 120 | 2551 × 1417 | 9:5 | `--ar 9:5` | unit openers (top of the page, bleed) |
| `wide` | 180 × 80 | 2126 × 945 | 9:4 | `--ar 9:4` | line-up, U2 family exercise picture, U8 dragon reading, the busy U2 and U8 课文 scenes |
| `scene` | 88 × 66 | 1039 × 780 | 4:3 | `--ar 4:3` | the other 课文 scenes, U2/U3/U5 culture pictures, U4 body figure |
| `inset` | 57 × 43 | 673 × 508 | 4:3 | `--ar 4:3` | recite, culture, activity, 拓展阅读, dear student, back-matter review |
| `spot` | 30 × 30 | 354 × 354 | 1:1 | `--ar 1:1` | radical corners, U2/U3 review people |
| `card` | 26 × 26 | 307 × 307 | 1:1 | `--ar 1:1` | picture cards, tone cards, vocabulary thumbnails |
| `icon` | 16 × 16 | 189 × 189 | 1:1 | `--ar 1:1` | U5 listening option icons |
| `avatar` | 13 × 13 (circle) | 154 × 154 | 1:1 | `--ar 1:1` | dialogue speaker chips |

## 6. Check every picture before you keep it

1. It shows everything in its `must_show` list — especially counts ("exactly ten cards", "exactly two lanterns") and who is present.
2. It shows nothing in its `must_not_show` list. These protect answers: a picture must never show what a child is meant to find by listening (文文's scripts), by asking a partner, or by filling a blank. Labels on listen-and-point cards would give the answer away, so cards are always unlabelled.
3. **No writing at all**, including fake characters on couplets, red packets, books, boards and signs. Image models love adding squiggles: zoom in and inpaint them out.
4. Hands: five fingers, natural. The Unit 3 culture picture of Chinese hand counting (`b1_u03_culture`) must show the exact gestures listed; if the tool cannot get them right, have them drawn by hand.
5. Faces match the reference sheets; signature colours are right; Unit 8 is summer.
6. The Chinese dragon has no wings; Tang and Song scenes use the right period dress; nothing Japanese or Korean is mixed in.

## 7. Putting the pictures in the book

1. Save the approved PNG as `textbooks/design/book1/images/<id>.png`.
2. Re-run the Book 1 design render script from the repository root:

   ```bash
   python3 textbooks/design/render_design.py            # HTML + PDF
   python3 textbooks/design/render_design.py --status   # which ids still have no picture
   ```

   It rebuilds the HTML and the A4 PDF (see `textbooks/design/README.md`). One-time setup: `pip install weasyprint pypinyin Pillow` (WeasyPrint also needs the Pango library: on macOS `brew install pango`, on Windows the GTK runtime; see WeasyPrint's install guide). **Before the print render, install the production fonts** (Source Han Serif SC, Source Han Sans SC, Andika, Nunito; `../DESIGN_SYSTEM.md` §3.2; the kai font for all learnable Chinese, LXGW WenKai, is bundled in `../fonts/`): without them the PDF falls back to whatever CJK and Latin faces the machine has.
3. The script embeds every image that exists and draws a labelled placeholder (id, size, one-line brief) for every one that does not, so you can add pictures a few at a time. In the HTML a broken or missing file also falls back to the placeholder.
4. Reused images (avatars, picture cards) are one file each; replacing the file updates every place it appears (`reused_at` in the manifest).
5. To change a prompt, edit `illustrations/manifest.json` (it is the source of truth), then rebuild `prompts.csv`:

```python
import json, csv
m = json.load(open('textbooks/design/book1/illustrations/manifest.json', encoding='utf-8'))
with open('textbooks/design/book1/illustrations/prompts.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL); w.writerow(['id', 'size', 'prompt', 'negative_prompt'])
    for r in m['reference_sheets'] + m['images']: w.writerow([r['id'], r['size'], r['prompt'], r['negative_prompt']])
```

## 8. Batch tools

`prompts.csv` has one row per image: `id`, `size` (minimum pixels, `WxH`), `prompt` (complete: style + character descriptors + scene + no-text clause), `negative_prompt`. Most batch front-ends (ComfyUI CSV loaders, Automatic1111 "prompts from file", Leonardo/Ideogram bulk upload) accept it directly; map `size` to the nearest native size in the same aspect and upscale afterwards. Rows for character scenes still need their reference sheets attached (§3); cards, icons and spots (batch E) need none.

Long prompts: the big family scenes run to 3,000+ characters because every person's descriptor is included. Midjourney and chat tools take them as they are. Tools with a short text window (older Stable Diffusion front-ends truncate after about 75 tokens) will drop the end: for those, keep the style line, the scene sentence and the names, and let the attached reference sheets carry the descriptors.

## 9. Decisions already made for you

- **Pictures illustrate the text faithfully.** 课文 and extension scenes show what the text states, so a child can see, for example, Mingming's five-person family next to the 课文 that says it. Every case where that makes a reading answer visible is listed under `answer_exposure` in the manifest (13 entries). If you prefer comprehension-blind pictures for any of them, recompose just those.
- **Listening answers are never pictured.** 文文 wears her hair in a bun (its length is a Unit 4 listening answer), never wears blue (Unit 3), is never shown writing (Unit 4 handedness), with a dog (Unit 5) or with cards (Unit 3). The Unit 5 option pictures for item 2 are monochrome so the puppy's colour is not given.
- **Backgrounds the text leaves open:** 王老师 is drawn Chinese-Australian; Mingming's mum Anglo-Australian; Auntie (Unit 2) of South Asian heritage; background classmates mixed, mostly Chinese heritage. Change any of these in `CHARACTERS.md` and the manifest together if you prefer.
- **Couplets, red packets, books and boards are blank.** No model writes Chinese reliably. If you want real couplet text, the layout can set it in type over the clean red strips.
- **No pictures on character cards.** Stroke order is drawn by the layout (the original rainbow stroke cell, from Make Me a Hanzi data); it is not an illustration job.
- **The cover is built in type.** Band colour, the 朱 pigment mark, the title 启蒙, the series line and the years are HTML/CSS; the only picture is `b1_cover`, Mingming alone in the arch window. Keep big areas of red out of that picture so he stands out from the cinnabar cover.
- **Smaller pictures, simpler compositions.** Most pictures now print 6–9 cm wide. Fewer figures, larger shapes, plain backgrounds.
- **Unit 3 课文, "那个是蓝色的":** Mingming's ten cards include no blue one, so the blue thing Xiaohong points to is not one of the cards. The scene shows the ten cards only and no blue card. Content may want to look at this line (see the report).

## 10. Every image

Reading order. Size is the minimum pixels; placement is the size class in §5. Brief = the English alt text. Dropped in round 2 (no longer generated): `b1_u05_text_spot_birds`, `b1_u05_text_spot_fish_bug`.

| # | id | size | placement | sits next to | brief |
|---|---|---|---|---|---|
| 1 | `b1_cover` | 1606x1606 | cover | front/back · front cover · band cover child (arch window) | Mingming, with his green backpack, smiles and waves outside the Chinese school. |
| 2 | `b1_fm_meet_characters` | 2126x945 | wide | front/back · meet-the-children page (认识一下) | From left to right: Mingming, Xiaohong, Wenwen and Ms Wang. |
| 3 | `b1_fm_dear_student` | 673x508 | inset | front/back · dear_student | Ms Wang smiles and hands a new book to Mingming and Xiaohong. |
| 4 | `b1_fm_tone1_ma_mum` | 307x307 | card | front/back · pinyin_page tones: mā · 妈 | A smiling mother hugging her small child. |
| 5 | `b1_fm_tone2_ma_hemp` | 307x307 | card | front/back · pinyin_page tones: má · 麻 | A tall hemp plant beside a coil of hemp rope. |
| 6 | `b1_fm_tone3_ma_horse` | 307x307 | card | front/back · pinyin_page tones: mǎ · 马 | A friendly brown horse. |
| 7 | `b1_fm_tone4_ma_scold` | 307x307 | card | front/back · pinyin_page tones: mà · 骂 | A grandmother wags her finger at a guilty-looking kitten beside a knocked-over flowerpot. |
| 8 | `b1_u01_opener` | 2551x1417 | opener | U1 · unit 1 opener | Saturday morning: children arrive at the Chinese school and greet Ms Wang. |
| 9 | `b1_u01_recite` | 673x508 | inset | U1 · recite 问好歌 | In the morning the children greet their teacher and each other; at the end they wave goodbye with a smile. |
| 10 | `b1_avatar_wang_laoshi` | 154x154 | avatar | U1 · text speaker chip 王老师 | Ms Wang |
| 11 | `b1_avatar_mingming` | 154x154 | avatar | U1 · text speaker chip 明明 | Mingming |
| 12 | `b1_avatar_xiaohong` | 154x154 | avatar | U1 · text speaker chip 小红 | Xiaohong |
| 13 | `b1_u01_text_scene` | 1039x780 | scene | U1 · 课文 你好，我叫明明 | At school, Ms Wang says hello to Mingming and Xiaohong; Mingming introduces Xiaohong. |
| 14 | `b1_u01_culture` | 673x508 | inset | U1 · culture: 您好 and greeting adults | In the morning Xiaohong greets an elderly neighbour politely, with a small nod. |
| 15 | `b1_avatar_wenwen` | 154x154 | avatar | U1 · exercises item 2 option 文文 | Wenwen |
| 16 | `b1_u01_activity` | 1039x780 (inset printed one size up) | inset | U1 · activity 我们来问好 | Children holding name cards walk up to each other and say hello. |
| 17 | `b1_u01_radical` | 354x354 | spot | U1 · radical corner 亻 | A person standing side-on. |
| 18 | `b1_u01_ext_reading` | 673x508 | inset | U1 · 拓展阅读 我们班 | Ms Wang at the front says hello to the class, and the class greets her back. |
| 19 | `b1_u02_opener` | 2551x1417 | opener | U2 · unit 2 opener | Mingming's family looks at a photo album at home: Dad, Mum, his older brother, Mingming, his little brother, and Grandpa and Grandma. |
| 20 | `b1_u02_review` | 354x354 | spot | U2 · review say_prompts: 这是谁？他是不是学生？ | Mingming, with his school backpack, smiling and waving. |
| 21 | `b1_u02_recite` | 673x508 | inset | U2 · recite 静夜思 | At night Li Bai sits by his bed; moonlight lies white on the floor. He looks up at the bright moon and thinks of home. |
| 22 | `b1_u02_text_scene` | 2126x945 | wide | U2 · 课文 我的家 | At the front of the class, Mingming points to three photos: his family of five, his grandparents, and Auntie. |
| 23 | `b1_u02_culture` | 1039x780 | scene | U2 · culture: 爷爷奶奶 / 外公外婆 | A child stands in the middle with Mum and Dad; Dad's parents are on the left, Mum's parents on the right. |
| 24 | `b1_u02_ex01_family` | 2126x945 | wide | U2 · exercises item 1 (指出图上的人) | A family of nine: grandpa, grandma, dad, mum, an older brother, an older sister, a younger brother, a younger sister, and in the middle a child pointing to themself. |
| 25 | `b1_u02_activity` | 673x508 | inset | U2 · activity 我的全家福 | Children show cards with drawings of their family to a partner. |
| 26 | `b1_u02_radical` | 354x354 | spot | U2 · radical corner 女 | A woman in ancient dress kneels with her hands folded in front of her. |
| 27 | `b1_u02_ext_reading` | 673x508 | inset | U2 · 拓展阅读 小红的家 | Xiaohong's family of seven: Dad, Mum, her older sister Xiaowen, her little brother, Grandpa, Grandma and Xiaohong. |
| 28 | `b1_u03_opener` | 2551x1417 (slot 2551x1122: central band) | opener | U3 · unit 3 opener | In the playground, children count on their fingers and hold things in red, yellow, blue, green, white and black. |
| 29 | `b1_u03_review` | 354x354 | spot | U3 · review say_prompts: 这是谁？他是不是你哥哥？ | A twelve-year-old boy with a backpack, smiling and waving. |
| 30 | `b1_u03_recite` | 673x508 | inset | U3 · recite 山村咏怀 | A path leads into the distance; a village of four or five houses with cooking smoke, six or seven pavilions on the hills, and eight, nine, ten sprays of blossom. |
| 31 | `b1_u03_text_scene` | 1039x780 | scene | U3 · 课文 数一数 | Mingming shows ten cards: three red, two yellow, three green, one white and one black. Xiaohong looks on. |
| 32 | `b1_u03_culture` | 1039x780 | scene | U3 · culture: counting to ten on one hand | Five hands showing the Chinese one-hand signs for six, seven, eight, nine and ten. |
| 33 | `b1_u03_activity` | 1039x780 (inset printed one size up) | inset | U3 · activity 数一数，说颜色 | Four children count piles of red, yellow, green, white and black cards on a table. |
| 34 | `b1_u03_radical` | 354x354 | spot | U3 · radical corner 一 | Three small counting sticks lying flat, one above another. |
| 35 | `b1_u03_ext_reading` | 673x508 | inset | U3 · 拓展阅读 小红的卡片 | Xiaohong hands Mingming one red card. |
| 36 | `b1_u04_opener` | 2551x1417 (slot 2551x1122: central band) | opener | U4 · unit 4 opener | Children play an action game in the school yard: touching heads, raising hands, hopping. |
| 37 | `b1_u04_recite` | 673x508 | inset | U4 · recite 身体歌 | Four children act out the Body Chant: looking front and back, holding up both hands, walking, brushing teeth. |
| 38 | `b1_u04_vocab_body` | 1039x780 | scene | U4 · vocabulary rows 头 … 脚 | Mingming stands with both hands open, smiling so his teeth show. |
| 39 | `b1_u04_text_scene` | 1039x780 | scene | U4 · 课文 这是我 | Mingming and Xiaohong press their palms together: his hand is bigger, hers smaller. Xiaohong's hair is long and black. |
| 40 | `b1_u04_culture` | 1039x780 (inset printed one size up) | inset | U4 · culture: 手足 = brothers | Mingming and his older brother walk along hand in hand. |
| 41 | `b1_u04_activity` | 673x508 | inset | U4 · activity 我的头，我的手 | Ms Wang calls out 手 and everyone holds up both hands. |
| 42 | `b1_u04_radical` | 354x354 | spot | U4 · radical corner 口 | A child cups her hands around her mouth and calls out. |
| 43 | `b1_u04_ext_reading` | 1039x780 (inset printed one size up) | inset | U4 · 拓展阅读 我们不一样 | Xiaohong and Mingming stand side by side: long hair and short hair, small hands and big hands. Xiaohong's dad smiles at them. |
| 44 | `b1_u05_opener` | 2551x1417 | opener | U5 · unit 5 opener | Mingming's backyard: a small white cat and a big dog; birds overhead and a horse beyond the fence. |
| 45 | `b1_u05_recite` | 673x508 | inset | U5 · recite 咏鹅 | A white goose on green water, neck curved up toward the sky, red feet paddling the clear ripples. |
| 46 | `b1_u05_text_scene` | 1039x780 | scene | U5 · 课文 我的动物朋友 | Mingming walks his big dog outside; at the door, his small white cat eats a fish. |
| 47 | `b1_u05_culture_zodiac` | 1039x780 | scene | U5 · culture: 十二生肖 | The twelve zodiac animals in a ring: rat, ox, tiger, rabbit, dragon, snake, horse, goat, monkey, rooster, dog, pig. |
| 48 | `b1_u05_culture_panda` | 1039x780 (inset printed one size up) | inset | U5 · culture: 大熊猫 · 考拉 · 袋鼠 | On the left a giant panda eats bamboo; on the right a koala sits in a gum tree and a kangaroo stands on the grass. |
| 49 | `b1_u05_card_ma_horse` | 307x307 | card | U5 · exercises item 1 option 马 | A horse. |
| 50 | `b1_u05_card_niao_bird` | 307x307 | card | U5 · exercises item 1 option 鸟 | A small bird. |
| 51 | `b1_u05_card_yu_fish` | 307x307 | card | U5 · exercises item 1 option 鱼 | A fish. |
| 52 | `b1_u05_card_chongzi_bug` | 307x307 | card | U5 · exercises item 1 option 虫子 | A small bug. |
| 53 | `b1_u05_card_mao_cat` | 307x307 | card | U5 · exercises item 1 option 猫 | A cat. |
| 54 | `b1_u05_card_gou_dog` | 307x307 | card | U5 · exercises item 1 option 狗 | A dog. |
| 55 | `b1_u05_card_tuzi_rabbit` | 307x307 | card | U5 · exercises item 1 option 兔子 | A rabbit. |
| 56 | `b1_u05_card_niu_cow` | 307x307 | card | U5 · exercises item 1 option 牛 | A cow. |
| 57 | `b1_u05_card_yang_sheep` | 307x307 | card | U5 · exercises item 1 option 羊 | A sheep. |
| 58 | `b1_u05_ex02_icon_cat` | 189x189 | icon | U5 · exercises item 2 option 一只猫 | Line drawing of a cat. |
| 59 | `b1_u05_ex02_icon_puppy` | 189x189 | icon | U5 · exercises item 2 option 一只小狗 | Line drawing of a sleeping puppy. |
| 60 | `b1_u05_ex02_icon_fish` | 189x189 | icon | U5 · exercises item 2 option 一条鱼 | Line drawing of a fish. |
| 61 | `b1_u05_activity` | 673x508 | inset | U5 · activity 学一学动物 | Children move like animals: flying like birds, running like horses, walking like cats. |
| 62 | `b1_u05_radical` | 354x354 | spot | U5 · radical corner 犭 | A dog standing side-on. |
| 63 | `b1_u05_ext_reading` | 673x508 | inset | U5 · 拓展阅读 小红的三个朋友 | Outside Xiaohong's house: a long-eared rabbit eating grass, a woolly white sheep eating grass, and a cow. Xiaohong smiles at the fence. |
| 64 | `b1_u06_opener` | 2551x1417 (slot 2551x1122: central band) | opener | U6 · unit 6 opener | A shared lunch at the Chinese school: noodles, rice, steamed buns, dumplings and fruit; children eat with chopsticks. |
| 65 | `b1_u06_recite` | 673x508 | inset | U6 · recite 悯农（其二） | At noon under a hot sun, a farmer hoes the young grain; his sweat drips onto the soil. |
| 66 | `b1_avatar_xh_mama` | 154x154 | avatar | U6 · text speaker chip 小红妈妈 | Xiaohong's mum |
| 67 | `b1_u06_text_scene` | 1039x780 | scene | U6 · 课文 今天在小红家 | Dinner at Xiaohong's: fish, beef and green vegetables with rice. Mingming drinks water, Xiaohong drinks milk; Xiaohong's mum serves. |
| 68 | `b1_u06_culture` | 673x508 | inset | U6 · culture: south rice, north noodles | On the left, southern rice paddies and a bowl of rice; on the right, northern wheat fields and a bowl of noodles. |
| 69 | `b1_u06_card_mifan_rice` | 307x307 | card | U6 · exercises item 1 option 米饭 | A bowl of rice. |
| 70 | `b1_u06_card_mian_noodles` | 307x307 | card | U6 · exercises item 1 option 面 | A bowl of noodles. |
| 71 | `b1_u06_card_shuiguo_fruit` | 307x307 | card | U6 · exercises item 1 option 水果 | A plate of fruit. |
| 72 | `b1_u06_card_pingguo_apple` | 307x307 | card | U6 · exercises item 1 option 苹果 | A red apple. |
| 73 | `b1_u06_card_cai_vegetables` | 307x307 | card | U6 · exercises item 1 option 菜 | A plate of green vegetables. |
| 74 | `b1_u06_card_rou_meat` | 307x307 | card | U6 · exercises item 1 option 肉 | A plate of meat. |
| 75 | `b1_u06_card_dan_egg` | 307x307 | card | U6 · exercises item 1 option 蛋 | Two eggs. |
| 76 | `b1_u06_card_baozi_buns` | 307x307 | card | U6 · exercises item 1 option 包子 | Steamed buns in a bamboo steamer. |
| 77 | `b1_u06_card_niunai_milk` | 307x307 | card | U6 · exercises item 1 option 牛奶 | A glass of milk. |
| 78 | `b1_u06_activity` | 673x508 | inset | U6 · activity 我们的一个菜 | Four children put their food drawing cards together to make one dish. |
| 79 | `b1_u06_radical` | 354x354 | spot | U6 · radical corner 艹 | Two little grass sprouts growing from the soil. |
| 80 | `b1_u06_ext_reading` | 673x508 | inset | U6 · 拓展阅读 爸爸做的面 | Mingming's dad pulls long noodles in the kitchen; Mingming's breakfast is one egg and one meat bun. |
| 81 | `b1_u07_opener` | 2551x1417 | opener | U7 · unit 7 opener | Before class, children come into the classroom and put down their bags. Ms Wang stands by the blackboard. |
| 82 | `b1_u07_recite` | 673x508 | inset | U7 · recite 上课歌 | The door opens and Ms Wang walks in; the children sit up, books open and pencils ready, and everyone smiles. |
| 83 | `b1_u07_text_scene` | 1039x780 | scene | U7 · 课文 我们的教室 | The blackboard is at the front of the room and the door at the back. Ms Wang is at the front; Mingming sits in front of Xiaohong and puts up his hand to answer. |
| 84 | `b1_u07_culture` | 1039x780 (inset printed one size up) | inset | U7 · culture: 起立 · 老师好 in a classroom in China | In a classroom in China, the students stand up as the teacher comes in and say 'Hello, teacher'. A colourful noticeboard covers the back wall. |
| 85 | `b1_u07_card_shu_book` | 307x307 | card | U7 · exercises item 1 option 书 | A book. |
| 86 | `b1_u07_card_bi_pen` | 307x307 | card | U7 · exercises item 1 option 笔 | A pencil and a pen. |
| 87 | `b1_u07_card_zhi_paper` | 307x307 | card | U7 · exercises item 1 option 纸 | A few sheets of paper. |
| 88 | `b1_u07_card_men_door` | 307x307 | card | U7 · exercises item 1 option 门 | A door. |
| 89 | `b1_u07_card_shubao_schoolbag` | 307x307 | card | U7 · exercises item 1 option 书包 | A schoolbag. |
| 90 | `b1_u07_card_bijiben_notebook` | 307x307 | card | U7 · exercises item 1 option 笔记本 | A notebook. |
| 91 | `b1_u07_card_zhuozi_desk` | 307x307 | card | U7 · exercises item 1 option 桌子 | A desk. |
| 92 | `b1_u07_card_yizi_chair` | 307x307 | card | U7 · exercises item 1 option 椅子 | A chair. |
| 93 | `b1_u07_card_heiban_blackboard` | 307x307 | card | U7 · exercises item 1 option 黑板 | A blackboard. |
| 94 | `b1_u07_activity` | 1039x780 (inset printed one size up) | inset | U7 · activity 我们坐在哪里 | Four children draw the classroom desks on paper and work out who sits in front of whom. |
| 95 | `b1_u07_radical` | 354x354 | spot | U7 · radical corner ⺮ | Two bamboo leaves hanging down from a bamboo stem. |
| 96 | `b1_u07_ext_reading` | 673x508 | inset | U7 · 拓展阅读 我的书包 | After class, Mingming sits in the classroom doorway reading, his schoolbag beside him. Xiaohong stands by him, talking. |
| 97 | `b1_u08_opener` | 2551x1417 | opener | U8 · unit 8 opener | A summer evening in Melbourne: red lanterns over the street, a dragon dance, fireworks, happy crowds. |
| 98 | `b1_u08_recite` | 673x508 | inset | U8 · recite 元日 | New Year's morning: the sun rises, firecrackers pop at the doors, and every household puts up a new peach-wood charm. |
| 99 | `b1_u08_text_scene` | 2126x945 | wide | U8 · 课文 我家的春节 | New Year's Eve at Grandpa and Grandma's: red couplets on the door and two big red lanterns at the entrance. Grandma and Mum cook, Mingming and his brother fold dumplings, Grandpa gives Mingming a red packet. Red and yellow fireworks outside the window. |
| 100 | `b1_u08_culture` | 1039x780 (inset printed one size up) | inset | U8 · culture: Spring Festival in a Melbourne summer | Spring Festival in Melbourne falls in summer: bright sun, short sleeves, lanterns and a dragon dance. |
| 101 | `b1_u08_card_chunlian_couplets` | 307x307 | card | U8 · exercises item 1 option 春联 | Red couplets around a door. |
| 102 | `b1_u08_card_hongbao_redpacket` | 307x307 | card | U8 · exercises item 1 option 红包 | A red packet. |
| 103 | `b1_u08_card_denglong_lantern` | 307x307 | card | U8 · exercises item 1 option 灯笼 | A red lantern. |
| 104 | `b1_u08_card_jiaozi_dumplings` | 307x307 | card | U8 · exercises item 1 option 饺子 | A plate of dumplings. |
| 105 | `b1_u08_card_yanhua_fireworks` | 307x307 | card | U8 · exercises item 1 option 烟花 | Fireworks in the sky. |
| 106 | `b1_u08_card_bianpao_firecrackers` | 307x307 | card | U8 · exercises item 1 option 鞭炮 | A string of firecrackers. |
| 107 | `b1_u08_card_long_dragon` | 307x307 | card | U8 · exercises item 1 option 龙 | A Chinese dragon. |
| 108 | `b1_u08_card_nianyefan_dinner` | 307x307 | card | U8 · exercises item 1 option 年夜饭 | A New Year's Eve dinner table. |
| 109 | `b1_u08_card_yasuiqian_money` | 307x307 | card | U8 · exercises item 1 option 压岁钱 | An open red packet with money inside. |
| 110 | `b1_u08_activity` | 673x508 | inset | U8 · activity 我们的春联 | Children write on red paper with brushes and pens and stick the sheets around the classroom door. |
| 111 | `b1_u08_radical` | 354x354 | spot | U8 · radical corner 火 | A small flame with four little sparks below. |
| 112 | `b1_u08_ext_reading` | 2126x945 | wide | U8 · 拓展阅读 学校里的舞龙 | The dragon dance at school: ten students dance it together, one holding the head and nine the body and tail. The dragon is long and red, with two big eyes on its head. |
| 113 | `b1_bm_review` | 673x508 | inset | front/back · back matter: 第一册 复习 | Mingming, Xiaohong, Wenwen and classmates sit on the grass looking back through Book 1 together. |

Reference sheets (not printed, generate first):

| id | size | characters |
|---|---|---|
| `ref_mingming` | 2048x1536 | mingming |
| `ref_xiaohong` | 2048x1536 | xiaohong |
| `ref_wenwen` | 2048x1536 | wenwen |
| `ref_wang_laoshi` | 2048x1536 | wang_laoshi |
| `ref_mingming_family` | 2048x1536 | mm_baba, mm_mama, mm_gege, mingming, mm_didi, mm_yeye, mm_nainai, mm_ayi |
| `ref_xiaohong_family` | 2048x1536 | xh_baba, xh_mama, xh_jiejie, xiaohong, xh_didi, xh_yeye, xh_nainai |
| `ref_classmates` | 2048x1536 | classmate_a, classmate_b, classmate_c, classmate_d |
| `ref_animals` | 2048x1536 | mm_cat, mm_dog, wang_birds |
