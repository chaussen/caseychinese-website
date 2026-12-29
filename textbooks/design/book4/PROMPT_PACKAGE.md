# Book 4 · Illustration prompt package

For John. Everything needed to make the pictures for Book 4 (中文课本 第四册 高级 Senior, ages about 14–16, VCAA 9–10 towards VCE) with any image tool, and to drop them into the book. No image generator was available in the build workspace, so the rendered PDF and HTML show labelled placeholder boxes; each box is replaced the moment its PNG exists. Book 4 follows the same mechanism as Book 1 (`../book1/PROMPT_PACKAGE.md`), with fewer and more mature pictures.

## 1. Files

| File | What it is |
|---|---|
| `illustrations/manifest.json` | The master list: every image in reading order, with id, file name, unit, block, anchor, placement, printed and pixel size, alt text, purpose, `must_show`, `must_not_show`, characters, the full prompt and the negative prompt; plus `not_illustrated` (what has no picture, and why) and `decisions`. **This is the source of truth.** |
| `illustrations/prompts.csv` | `id, size, prompt, negative_prompt` for batch tools: 5 reference sheets first, then the 34 book images. Generated from the manifest. |
| `CHARACTERS.md` | The cast at fifteen: facts from the text, look carried over from Book 1, clothes, colours, a "never draw" list and the fixed descriptor string for every recurring person. |
| `../DESIGN_SYSTEM.md` | The series design system (round 2): band 4 colour 黛 aubergine, type, page grid, picture size classes (§9) and the illustration style rules (§12). |
| `images/` | Put finished PNGs here, named `<id>.png`. Reference sheets go in `images/reference/` (not printed). |

Counts: **34 book images** (1 cover child, 8 unit openers, 10 scenes, 15 insets) plus **5 reference sheets**. Two were added in layout review 4 (20 Dec 2026): `b4_u06_ext_reading` and `b4_u08_ext_reading`, so every 拓展阅读 now has a picture; both print at the scene size, 88 × 66 mm. Book 1 has 113: Book 4 has no picture cards, no avatars, no icons, no spots and no front-matter pictures.

**Changed 29 Dec 2026, after the round 10 rewrite.** Five 拓展阅读 readings have new titles (Units 2, 3, 5, 6 and 8); the list below gives the new title and the old one. Of the three exercise pictures in Phase 3B, one stays under a new name, `b4_u07_ex09_liubai` (before: `b4_u07_ex06_liubai`), and two are cancelled, `b4_u04_ex12_draw_label` and `b4_u08_ex12_draw_label`, because the student draws those. They are recorded under `exercise_pictures` in the manifest. For Phase 3, use the scene descriptions in the 27-scene command pack of 29 Dec 2026, not the older prompts here.

What gets a picture, unit by unit:

| Unit | Opener | 课文 | Culture | Recite | 拓展阅读 |
|---|---|---|---|---|---|
| 1 我的未来 | dawn lookout above the clouds | the class lists its interests | choosing a baby's name | — | Ms Wang's album |
| 2 媒体和流行文化 | the morning train, every screen | Mingming shows Xiaohong the news | 春晚 and dumplings | 题西林壁: ridge and peak | three people, three screens |
| 3 社会议题 | community planting day | the discussion and its first rule | Shanghai's four bins | — | the food bank |
| 4 历史和文化 | the Great Wall (photo) | Tang Chang'an and the Silk Road | 兵马俑 (photo, scene size) | — | grandma's red silk |
| 5 学习和工作 | careers day | the bookshop notice | 科举 examination cells | — | first day at the bakery |
| 6 跨文化身份 | family picnic under a fig's roots | the sports-carnival question | the walk from Robe, 1857 | 九月九日: the zhuyu sprigs | grandfather says the name (scene size) |
| 7 文学和艺术 | an afternoon of reading, music, art | — (left white on purpose) | 山水画, 留白, the brush | — | grandma's hand in cold water |
| 8 演讲和表达 | waiting in the wings | Mingming at the lectern | the teahouse storyteller | — | one page at the front of the class (scene size) |

## 2. The global style prompt

**Style changed on 19 Dec 2026 (John):** the earlier editorial gouache style read as too "AI". Book 4 now uses the series' one minimalist style, the same as Book 1: the look of a mainland Chinese textbook with the quiet feel of Chinese ink-and-wash painting, with teenagers drawn as teenagers. The manifest and `prompts.csv` already carry the new style in every illustration prompt and the new style negative in every illustration negative prompt; ids, sizes and aspects did not change. If you made pictures in the old style, regenerate them.

Every book prompt already starts with the style and ends with the no-text clause. If your tool has a separate style field, put the style there and keep the rest.

Illustration style (32 of the 34 images):

```text
Minimalist illustration in the style of a mainland Chinese primary-school textbook, with the quiet feel of Chinese ink-and-wash painting (水墨淡彩, 白描): confident brush-ink outlines that vary in thickness, very few details, simple rounded shapes, flat pale washes of traditional mineral colours (soft indigo, pale ochre, cinnabar red, celadon green, light ink grey) on plain rice-paper white, lots of empty space (留白), backgrounds suggested with a few strokes or left blank. Teenagers drawn simply and naturally, about seven heads tall, small calm features, dot-like eyes, no blush gradients. Hand-painted, printed-book look; not digital, not glossy.
```

What to look for when you judge a result: brush-ink outlines that vary in thickness; flat pale washes, not gradients; a lot of plain paper left empty; backgrounds of a few strokes or none; small calm faces. Reject anything glossy, airbrushed, softly blurred all over, or "cute big-eyed".

Style negative (the style terms inside every illustration negative prompt; `style_negative` in the manifest):

```text
soft watercolour blur, airbrush, glossy digital painting, smooth gradients, 3D shading, rim light, bokeh, highly detailed background, cute big-eyed cartoon, anime, chibi, pastel kawaii, generic AI illustration look
```

Tools with no negative-prompt field (Gemini, ChatGPT and other chat tools): end the prompt with `Avoid:` followed by the style negative.

Photo style (2 images: `b4_u04_opener` the Great Wall, `b4_u04_culture` the Terracotta Army):

```text
Documentary editorial photograph for a senior secondary Chinese-language textbook: natural daylight, true colours, accurate real-world detail, 35 mm lens look, calm composition with one clear focus, nothing staged or glossy.
```

For those two, **a licensed real photograph is better than a generated one** (credit it in the imprint): they show real places, and a generated picture of a real site should never be captioned as a photograph. Their prompts are there if you generate them anyway.

No-text clause (every prompt):

```text
Absolutely no text anywhere in the image: no letters, no numbers, no Chinese characters, no pseudo-writing, no signage, no labels, no logos, no seals, no watermark.
```

Global negative prompt (illustrations; Midjourney: put the key words after `--no`):

```text
text, letters, words, numbers, digits, Chinese characters, pseudo-Chinese characters, fake writing, written calligraphy, captions, speech bubbles, labels, signage, logo, brand name, watermark, signature, seal stamp, frame, border, soft watercolour blur, airbrush, glossy digital painting, smooth gradients, 3D shading, rim light, bokeh, highly detailed background, cute big-eyed cartoon, anime, chibi, pastel kawaii, generic AI illustration look, caricature, slanted-eye stereotype, stereotyped costume, conical straw hat, queue hairstyle, Japanese clothing, kimono, Korean hanbok, pagoda clutter, extra fingers, missing fingers, fused fingers, deformed hands, extra limbs, distorted face, asymmetrical eyes, snow
```

Photo negative prompt (the two photo items only, unchanged): the earlier illustration list with `illustration, painting, drawing, cartoon, oversaturated, HDR` in front; it is in the manifest as `photo_negative_prompt`. The two photo items keep the photo style: a licensed real photograph is still the first choice for them. One picture changes the list on purpose: `b4_u06_culture` (1850s gold-seekers) drops `queue hairstyle` and `conical straw hat`, because the men wore both then (manifest `decisions`).

How Book 4 differs from Book 1, in one line each:
- Teenagers drawn as teenagers: about seven heads tall, lanky or athletic, calm faces with thought in them; no waving-at-the-viewer poses.
- The same brush line and pale mineral washes, used with more restraint: fewer, larger shapes and more empty paper.
- Historical pictures as careful reconstructions in the period's own dress (Song, Tang, Ming, 1850s), drawn in the same ink-and-wash manner; poems closest to 白描 line with the lightest wash.
- Smaller prints (most pictures are 6–9 cm wide), so one clear focus per picture.

## 3. Characters first: keep everyone the same in every picture

1. **Generate the 5 reference sheets** (batch A, ids `ref_b4_*`, top of `prompts.csv`). Attach Book 1's matching sheet to each (table at the end of `CHARACTERS.md`) and say "the same person seven years older". Make 4–8 tries each and keep the one that matches `CHARACTERS.md` best. Check: Mingming's crown tuft and no glasses; Xiaohong's red clip above her left ear and long ponytail; Ms Wang's bob with a few silver strands and no glasses; heights (Mingming taller than Xiaohong; his older brother half a head taller than him).
2. **Save them** as `images/reference/<id>.png` and note the seed and tool in the log below. They are never printed.
3. **Generate every later image with its reference sheets attached**: the manifest's `characters` list says which people; the sheet that holds them is in `CHARACTERS.md`. How, by tool:
   - *Midjourney:* attach the sheet as a character reference. **V7:** omni reference, `--oref <url of ref sheet> --ow 100` (lower `--ow`, e.g. 25–50, when only the face must match and the clothes change: uniform, summer, sports variants). **V6:** `--cref <url> --cw 100` (`--cw 30` for face only). Set a style reference from your first approved 课文 scene with `--sref <url>` and reuse it for the whole book. Aspect: `--ar` from §5.
   - *ChatGPT / GPT-image and similar chat tools:* upload the reference sheet(s) and your approved cover in the same message, then paste the prompt from the manifest. One image per request. Say "match the attached reference exactly".
   - *Stable Diffusion XL / Flux:* IP-Adapter (or reference-only ControlNet) with the sheet; for Mingming and Xiaohong a small LoRA trained on 15–20 approved images is the most reliable route once the first units are done. img2img from an approved image (denoise 0.35–0.5) is the safest way to make a variant.
4. **Variants, not new people.** Mingming has four outfits (casual, summer, uniform, sports) and Xiaohong three; the descriptor in each prompt already names the right one. Change the clothes only, never the face or hair.
5. **Descriptors are fixed.** Do not paraphrase them; the prompts already contain the exact strings from `CHARACTERS.md`.
6. **Unnamed narrators.** In the U2, U3 and U5 extension pictures the teenager is seen from behind or three-quarters from behind on purpose: those narrators are not Mingming or Xiaohong. Keep their faces out of the picture.

Seed log (fill in as you go):

| id | tool + version | seed | references used | date | kept? |
|---|---|---|---|---|---|
| `ref_b4_mingming` |  |  | + `ref_mingming` (Book 1) |  |  |
| `ref_b4_xiaohong` |  |  | + `ref_xiaohong` (Book 1) |  |  |
| `ref_b4_wang_laoshi` |  |  | + `ref_wang_laoshi` (Book 1) |  |  |
| `ref_b4_mingming_family` |  |  | + `ref_mingming_family` (Book 1) |  |  |
| `ref_b4_supporting` |  |  | + `ref_xiaohong_family`, `ref_classmates` (Book 1) |  |  |

## 4. Order of work

| Batch | What | Why this order |
|---|---|---|
| A | 5 reference sheets | Fix every face, outfit and the style before anything else |
| B | Cover and the 7 课文 scenes | The pictures students look at most, with the main cast; settle consistency and style here |
| C | 8 openers, 2 recite insets, 8 extension-reading pictures (6 insets, 2 at the scene size) | Same cast with a stable look, plus the two poem pictures |
| D | 8 culture pictures | History, places and customs; mostly no recurring cast; the two photo-style images can be licensed photographs instead |

Within each batch, work unit by unit (manifest `order`). Approve the cover and the Unit 1 pictures before the rest: a style change later means redoing everything. Put the Book 1 and Book 4 covers side by side when you approve the Book 4 cover: same boy, seven years on.

## 5. File names and sizes

- **Name:** exactly `<id>.png`, lower case, as in the manifest (`file`). Never rename an id; the layout looks them up by id.
- **Format:** PNG, sRGB. No text, no frame, no border.
- **Size:** at least the pixel size below (300 dpi at the printed size). Generate in the right aspect, then upscale (2× or 4×) to at least the pixel size. Larger is fine; smaller prints soft.
- **Crop:** openers bleed off the top, left and right page edges (3 mm); keep faces at least 15 mm in from those edges and keep the bottom sixth simple (the unit title band sits under it). The cover child sits in an arch-topped window: the top-left and top-right corners are cut away, so keep them plain sky, and keep purple out of the picture (the cover around it is aubergine).
- **Openers: keep every figure in the central band (layout review 3, 20 Dec 2026).** Compose every opener for the full 2551 × 1276 px, but keep all figures, faces and anything that matters inside the **central 2551 × 1039 px band**: the layout may cut an opener by up to 20 mm (10 mm, 118 px, from the top and the bottom equally) so that the unit's review fits on the opener page. It does so now for `b4_u01_opener` (printed slot 216 × 88 mm, 2551 × 1039 px; its placeholder says so). The other seven print whole, but a later layout may cut them too, so compose all eight the same way. Keep the top and bottom 118 px to sky, ground or wall (the bottom sixth stays simple as before).
- **Insets printed one size up (layout review 3).** To fill a page, the layout prints four insets at the scene size, 88 × 66 mm, the same 4:3 shape (render after run 4, 21 Dec 2026): `b4_u02_culture`, `b4_u02_ext_reading`, `b4_u03_culture` and `b4_u07_culture`. Make these at least **1039 × 780 px** (prompt and composition unchanged). The manifest gives each its printed slot as `slot_mm` / `slot_px`. Which insets the layout enlarges can change from one render to the next (Book 1's set changed in layout review 4), so the safe course is to make every culture, recite and 拓展阅读 inset at least 1039 × 780 px.
- **Two new 拓展阅读 pictures (layout review 4, 20 Dec 2026).** `b4_u06_ext_reading` (我有两个名字: the grandfather says the name, one character at a time) and `b4_u08_ext_reading` (我不敢的那一年: one page at the front of the class) are scene-size pictures from the start: 88 × 66 mm, **1039 × 780 px**, 4:3, batch C. Neither shows a recurring character (both narrators are unnamed and seen three-quarters from behind), so no reference sheet is needed. Their `must_not_show` lists keep two answers off the page (U6 after-task 3, the meaning of the name; U8 after-task 2, what the talk was about).

| Placement | Printed (mm) | Minimum pixels | Aspect | Midjourney `--ar` | Used for in Book 4 |
|---|---|---|---|---|---|
| `cover` | 136 × 136 (arch window) | 1606 × 1606 | 1:1 | `--ar 1:1` | the one cover child (Mingming at fifteen) |
| `opener` | 216 × 108 | 2551 × 1276 | 2:1 | `--ar 2:1` | the 8 unit openers (top of the page, bleed) |
| `scene` | 88 × 66 | 1039 × 780 | 4:3 | `--ar 4:3` | the 7 课文 scenes; the Unit 4 Terracotta Army; 拓展阅读 Units 6 and 8 |
| `inset` | 57 × 43 | 673 × 508 | 4:3 | `--ar 4:3` | culture (7), recite (2), 拓展阅读 (6) |

No `wide`, `spot`, `card`, `icon` or `avatar` pictures in Book 4.

## 6. Check every picture before you keep it

1. It shows everything in its `must_show` list: who is there, what they hold, the period dress.
2. It shows nothing in its `must_not_show` list. These protect answers: a picture never shows what a student is meant to find by listening (U1 the brother's doctor dream; U2 Xiaohong as a news anchor; U3 notes on bins; U4 a child and father at the museum; U5 a three-candidate interview; U7 the rainy station; U8 practising a speech), by asking a partner, or by filling a blank.
3. **No writing at all**: phone and TV screens, newspapers, notices, banners, couplets, book covers, scrolls, bins, aprons and uniforms are blank. Image models add squiggles and fake characters: zoom in and inpaint them out. The landscape scroll in U7 has no poem and no seal.
4. Hands: five fingers, natural (U4 and U7 extension pictures are close-ups of hands).
5. Faces match the reference sheets; signature colours right; Mingming is taller than Xiaohong; nobody wears glasses except Mingming's dad and Classmate A.
6. History: Tang clothes in U4 课文 and U6 recite (round-collared robes, futou caps), Song in U2 recite, Ming in U5 culture (no queues), 1850s Qing-era dress in U6 culture; nothing Japanese or Korean mixed in; the Terracotta Army is unpainted grey-brown clay; the Great Wall has no signs.
7. Dignity: the food-bank visitors (U3), the gold-seekers (U6) and every historical figure are drawn plainly and respectfully, never as caricature.

## 7. Putting the pictures in the book

1. Save the approved PNG as `textbooks/design/book4/images/<id>.png`.
2. Re-run the Book 4 render from the repository root:

   ```bash
   python3 textbooks/design/render_design.py --book 4            # HTML + PDF
   python3 textbooks/design/render_design.py --book 4 --status   # which ids still have no picture
   ```

   It rebuilds the Book 4 HTML and A4 PDF (see `textbooks/design/README.md`). One-time setup and fonts as in Book 1's package: `pip install weasyprint pypinyin Pillow`, and install the production fonts before a print render (Source Han Serif SC, Source Han Sans SC, Andika, Nunito, Source Serif 4; `../DESIGN_SYSTEM.md` §3.2; the kai font for all learnable Chinese, LXGW WenKai, is bundled in `../fonts/`).
3. The script embeds every image that exists and draws a labelled placeholder (id, size, one-line brief) for every one that does not, so you can add pictures a few at a time. In the HTML a broken or missing file also falls back to the placeholder.
4. To change a prompt, edit `illustrations/manifest.json` (the source of truth), then rebuild `prompts.csv`:

```python
import json, csv
m = json.load(open('textbooks/design/book4/illustrations/manifest.json', encoding='utf-8'))
with open('textbooks/design/book4/illustrations/prompts.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL); w.writerow(['id', 'size', 'prompt', 'negative_prompt'])
    for r in m['reference_sheets'] + m['images']: w.writerow([r['id'], r['size'], r['prompt'], r['negative_prompt']])
```

## 8. Batch tools

`prompts.csv` has one row per image: `id`, `size` (minimum pixels, `WxH`), `prompt` (complete: style + framing + character descriptors + scene + no-text clause), `negative_prompt`. ComfyUI CSV loaders, Automatic1111 "prompts from file" and Leonardo/Ideogram bulk upload accept it directly; map `size` to the nearest native size in the same aspect and upscale afterwards. Rows with recurring people still need their reference sheets attached (§3); batch D mostly does not.

Long prompts: the family picnic (`b4_u06_opener`) and the backstage opener (`b4_u08_opener`) run past 3,000 characters because every person's descriptor is included. Tools with a short text window will drop the end: for those, keep the style line, the scene sentence and the names, and let the attached reference sheets carry the descriptors.

## 9. Decisions already made for you

- Cover child: Mingming at fifteen, the boy on Book 1's cover grown up, so the two ends of the series show the same child (John asked to compare the two ends). Books 2 and 3 should use another child (suggested: Xiaohong in Book 2, a classmate in Book 3).
- Two picture registers: the book's minimalist ink-and-wash illustration for people and history (style changed 19 Dec 2026), and a documentary photo style only for the Great Wall and the Terracotta Army. For those two, a licensed real photograph is preferred to a generated one (source_note).
- Historical pictures are reconstructions in the period's own dress: Tang (U4 课文, U6 recite), Song (U2 recite), Ming (U5 culture). The 1850s goldfields walk (U6 culture) shows the Qing-era queue and broad woven hats because the men wore them then (period sketches show both); they are drawn plainly and with dignity, so 'queue hairstyle' and 'conical straw hat' are removed from that one negative prompt.
- Unnamed first-person narrators of the extension readings (U2, U3, U5, U6, U8) are not drawn as Mingming or Xiaohong: they are seen from behind or three-quarters from behind; U4 and U7 show only a grandmother's hands. U6 and U8 were added in layout review 4 (20 Dec 2026), so every 拓展阅读 has a picture; both print at the scene size.
- Mingming's grandparents live in China in Book 4 (U8 课文), following the series canon (Book 1 in Australia, moved back in Book 3 Unit 3), which awaits John's sign-off (D8). No Book 4 picture shows them, so nothing has to change if D8 changes.
- Exercise answers: listening scripts are never pictured (U1 brother's doctor dream, U2 Xiaohong as news anchor, U3 notes on bins, U4 child and father at the museum, U5 three-candidate interview, U7 the rainy station, U8 practising a speech to Xiaohong). 课文 scenes show only what the 课文 states; each text-stated answer a picture makes visible is listed under answer_exposure.

What has no picture, and why:

- **recite, Units 1, 3, 4, 5, 7, 8:** Book 4 pictures a poem only where its meaning hangs on something a Melbourne teenager has not seen (Unit 2: a ridge that is also a peak; Unit 6: the zhuyu sprigs of the Double Ninth). The others are read for their language; Unit 1's opener already echoes 登飞来峰.
- **课文, Unit 7 (好在哪儿):** The text is about letting the reader see for themselves (描写, 留白). A picture would do that work for them, so the page leaves the white on purpose; the culture box shows 留白.
- **exercises, activity, speaking, I can, take home (all units):** No exercise or activity in Book 4 refers to a printed picture (checked: 看图, 图, 照片, 画面 and English picture/photo/image). The U4 item 12 line 'Is this an old photo of Chinatown?' is a sentence to translate, not a picture. Activity boxes have no picture in Book 4 (DESIGN_SYSTEM §8).
- **front and back matter:** Book 4 has no meet-the-characters line-up, no pinyin page and no dear-student or book-review picture (DESIGN_SYSTEM §11: omitted unless the manifest has one).

## 10. Every image

Reading order. Size is the minimum pixels; placement is the size class in §5. Brief = the English alt text.

| # | id | size | placement | sits next to | brief |
|---|---|---|---|---|---|
| 1 | `b4_cover` | 1606x1606 | cover | front · front cover · band cover child (arch window) | Mingming sits on the school steps with a sketchbook on his knee and looks up. |
| 2 | `b4_u01_opener` | 2551x1276 (slot 2551x1039: central band) | opener | U1 · unit 1 opener | At dawn Mingming and Xiaohong stand on a hilltop, looking out over the clouds below to the city far away. |
| 3 | `b4_u01_text_scene` | 1039x780 | scene | U1 · 课文 我们的将来 | Saturday morning Chinese class: Ms Wang listens; Mingming looks at his sketchbook, thinking, while Xiaohong has finished her list. |
| 4 | `b4_u01_culture` | 673x508 | inset | U1 · culture: 望子成龙 and choosing a name | Three generations sit together around a newborn in the grandmother's arms, talking over the baby's name. |
| 5 | `b4_u01_ext_reading` | 673x508 | inset | U1 · 拓展阅读 王老师的两条路 | Ms Wang sits by the window turning the pages of her big album of drawings: trees, birds and a road. |
| 6 | `b4_u02_opener` | 2551x1276 | opener | U2 · unit 2 opener | On the morning train everyone is looking at something: phones, a tablet, and one paper newspaper. |
| 7 | `b4_u02_recite` | 673x508 | inset | U2 · recite 题西林壁 | Mount Lu: seen side-on it is a long ridge, seen end-on a high peak. The poet walks inside the mountain. |
| 8 | `b4_u02_text_scene` | 1039x780 | scene | U2 · 课文 真的还是假的 | Monday morning: Mingming shows Xiaohong the news on his phone. She asks who wrote it. |
| 9 | `b4_u02_culture` | 1039x780 (inset printed one size up) | inset | U2 · culture: 春晚 the Spring Festival Gala | New Year's Eve: a family folds dumplings while the Spring Festival Gala plays on the television. |
| 10 | `b4_u02_ext_reading` | 1039x780 (inset printed one size up) | inset | U2 · 拓展阅读 校园论坛：短视频越看越多，我们还记得什么？ (old title: 我家的三个人) | Three people in one family, three different screens: grandpa watches the TV news, mum a drama on her phone, the narrator short videos. |
| 11 | `b4_u03_opener` | 2551x1276 | opener | U3 · unit 3 opener | Saturday morning: people from the neighbourhood plant trees along a creek together; Mingming and Xiaohong are there too. |
| 12 | `b4_u03_text_scene` | 1039x780 | scene | U3 · 课文 这是谁的责任 | During the discussion Mingming and Xiaohong disagree. Ms Wang raises a hand: 'Wait a moment, please.' |
| 13 | `b4_u03_culture` | 1039x780 (inset printed one size up) | inset | U3 · culture: 垃圾分类 rubbish sorting in Shanghai | In a Shanghai housing estate four bins stand together, and a volunteer shows an older resident how to sort. |
| 14 | `b4_u03_ext_reading` | 673x508 | inset | U3 · 拓展阅读 墨尔本社区食物银行：周日志愿者招募通知 (old title: 星期六的食物银行) | A winter Saturday at the food bank: the narrator packs rice and flour bag by bag; an older man says thank you. |
| 15 | `b4_u04_opener` | 2551x1276 | opener (photo) | U4 · unit 4 opener | The Great Wall in autumn, running along the mountain ridges into the distance. |
| 16 | `b4_u04_text_scene` | 1039x780 | scene | U4 · 课文 我们为什么要学历史 | Tang-dynasty Chang'an: merchants from the west lead camels laden with silk along the street. |
| 17 | `b4_u04_culture` | 1039x780 | scene (photo) | U4 · culture: 兵马俑 the Terracotta Army | The Terracotta Army: rank upon rank of soldiers, and no two faces alike. |
| 18 | `b4_u04_ext_reading` | 673x508 | inset | U4 · 拓展阅读 奶奶的一块丝绸 | Grandma's hands holding an old piece of red silk with a few small tears. |
| 19 | `b4_u05_opener` | 2551x1276 | opener | U5 · unit 5 opener | Careers day at school: students question people from many jobs; Mingming looks at animation, Xiaohong talks to a teacher. |
| 20 | `b4_u05_text_scene` | 1039x780 | scene | U5 · 课文 这份工作适合谁 | Mingming stands at the bookshop door with his application letter, reading the notice in the window. |
| 21 | `b4_u05_culture` | 673x508 | inset | U5 · culture: 科举 the imperial examinations | An imperial examination hall: in row upon row of tiny cells, candidates write their essays. |
| 22 | `b4_u05_ext_reading` | 673x508 | inset | U5 · 拓展阅读 邮件：我的第一份兼职感想 (old title: 第一天上班) | Saturday morning in the bakery: the new shop assistant hands a customer her bread while Xiaohong's mum looks on. |
| 23 | `b4_u06_opener` | 2551x1276 | opener | U6 · unit 6 opener | Summer: Mingming's family picnics under a great old tree in the park, with dumplings, sandwiches and watermelon on the rug. |
| 24 | `b4_u06_recite` | 673x508 | inset | U6 · recite 九月九日忆山东兄弟 | Double Ninth: the brothers climb the heights, each wearing a sprig of zhuyu, but one is missing. |
| 25 | `b4_u06_text_scene` | 1039x780 | scene | U6 · 课文 你是哪里人 | At the school sports carnival a schoolmate asks Mingming, 'Where are you from?' and Mingming cannot find the words. |
| 26 | `b4_u06_culture` | 673x508 | inset | U6 · culture: 新金山 the walk from Robe to the goldfields | In the 1850s Chinese gold-seekers landed at Robe and walked more than four hundred kilometres to the goldfields. |
| 27 | `b4_u06_ext_reading` | 1039x780 | scene | U6 · 拓展阅读 校刊专访：一个名字，两条根 (old title: 我有两个名字) | One evening the grandfather says the writer's Chinese name to them slowly, one character at a time. |
| 28 | `b4_u07_opener` | 2551x1276 | opener | U7 · unit 7 opener | A quiet afternoon: the students each do their own thing: reading poems, sketching, playing guitar, lifting a brush. |
| 29 | `b4_u07_culture` | 1039x780 (inset printed one size up) | inset | U7 · culture: 山水画, 留白 and 书法 | A landscape painting: mountain on one side, water on the other, a wide empty space between. A brush and inkstone lie in front. |
| 30 | `b4_u07_ext_reading` | 673x508 | inset | U7 · 拓展阅读 我写的第一首诗 | Grandma's hands in the cold water, redder than the water; a long white line across the back of one hand. |
| 31 | `b4_u08_opener` | 2551x1276 | opener | U8 · unit 8 opener | Before the speech competition the students wait in the wings; Ms Wang encourages them quietly. |
| 32 | `b4_u08_text_scene` | 1039x780 | scene | U8 · 课文 三分钟 | Mingming on stage with a single page in front of him. He pauses and looks out at the audience. |
| 33 | `b4_u08_culture` | 673x508 | inset | U8 · culture: 说书 storytelling in the teahouse | In a teahouse a storyteller sits behind a little table telling a story while the audience drinks tea and listens. |
| 34 | `b4_u08_ext_reading` | 1039x780 | scene | U8 · 拓展阅读 校刊专栏：上台之前，我学会了数三下 (old title: 我不敢的那一年) | The writer stands at the front of the class with one page in hand; the classmates listen, and some of them smile. |

Reference sheets (batch A, not printed):

| id | size | characters |
|---|---|---|
| `ref_b4_mingming` | 2048x1536 | mingming |
| `ref_b4_xiaohong` | 2048x1536 | xiaohong |
| `ref_b4_wang_laoshi` | 2048x1536 | wang_laoshi |
| `ref_b4_mingming_family` | 2048x1536 | mm_baba, mm_mama, mm_gege, mingming, mm_didi |
| `ref_b4_supporting` | 2048x1536 | xh_mama, classmate_a, classmate_c, classmate_d, schoolmate |

Text-stated answers a picture makes visible (`answer_exposure`; recompose any of these if you prefer comprehension-blind pictures):

- `b4_u01_text_scene`: Shows that Mingming draws animals, which the 课文 states (after-task 4, true/false item 7 sentence 4 concern how his interests fit together; the picture stops before Ms Wang's answer).
- `b4_u01_ext_reading`: Shows that Ms Wang drew (after-task 1: she wanted to be a painter at eight); stated in the reading.
- `b4_u02_text_scene`: Shows the news is on a phone, not TV (after-task 1; true/false item 7 sentence 1); stated in the 课文.
- `b4_u04_text_scene`: Shows foreigners in Tang Chang'an's streets: true/false item 7 sentence 6 (唐朝的长安，街上没有外国人 ✗) and after-task 3; both stated in the 课文.
- `b4_u06_text_scene`: Shows the question was asked at the sports carnival (after-task 1; true/false item 7 sentence 1); stated in the 课文.
- `b4_u06_ext_reading`: Shows the grandfather saying the Chinese name to the writer (after-task 1: the Chinese name came from the grandfather); stated in the reading.
- `b4_u08_ext_reading`: Shows the classmates smiling while the writer speaks (after-task 3 says that they laughed); stated in the reading.
