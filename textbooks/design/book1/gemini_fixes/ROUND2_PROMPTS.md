# Book 1 · picture fixes, round 2 (23 Dec 2026)

Page with copy buttons: https://claude.ai/artifact/NZWNUb42PDoewQq5o5bfho

Review of the `_v2` and `fix_0N_v1` files in the Drive folder Book1-Chinese-Textbook-Illustrations, against `../illustrations/manifest.json` and `../CHARACTERS.md`. Nothing here goes into the rendered book until John signs off the current rendering and content.

## Verdict

| File | Verdict |
|---|---|
| ref_mingming_family_v2 | Keep. Mum white with light-brown hair, Auntie brown with the rust scarf, everyone in today's clothes. |
| b1_u02_opener_v2 | Keep. |
| b1_u05_opener_v2 | Keep. Mingming reads as 8; gum leaves and nuts. |
| fix_05_v1 | Keep (dragon-dance card, orange schoolbag, hemp rope and cloth). |
| b1_u01_opener_v2 | Small edit L: a faint grey figure waves in the top right corner. |
| b1_u06_opener_v2 | Small edit M: the man at the right end of the table is left unpainted grey. |
| b1_u08_opener_v2 | Small edit N: the dragon is held up by three tiny stick figures. |
| wide_02_v2 | Edit O: both grandparent pairs wear old Chinese tunics; the bottom family of nine is nearly uncoloured; Mingming's hair is shaved at the sides. |
| wide_04_v2 | Small edit P: Xiaohong's glass is water, and the text says milk. |
| wide_05_v2 | Edit Q: top, the girl behind Mingming has a bob (should be Xiaohong), Mingming wears navy, Ms Wang a white skirt; bottom, the older brother is missing from the dumpling table. |
| fix_01_v1 … fix_04_v1 | Redraw R1–R4: the scenes are right, but the style drifted to full detailed rooms, unlike every other Book 1 picture. Also fix_01 bottom-right grandparents should read as Mum's (Anglo) parents, fix_02 top-left has 6 children and needs 10, fix_02 bottom-left monster has horns where the text says ears. |
| colour_u02 | Still missing: prompt S. |

## How to run them

Each prompt is an edit of the picture already in Drive: attach it first, then the files listed. Save the result in the same folder under the new name. If Gemini changes something you didn't ask for, say "keep everything else exactly as in the first picture" and try again.

### L · b1_u01_opener → save as `b1_u01_opener_v3.jpg`
Attach: `b1_u01_opener_v2.jpg`

```text
Edit the attached picture. Remove the small faint grey figure waving in the top-right corner, leaving plain paper there. Keep everything else exactly the same: same people, poses, colours, style and size. No text anywhere.
```

### M · b1_u06_opener → save as `b1_u06_opener_v3.jpg`
Attach: `b1_u06_opener_v2.jpg`, `ref_mingming_family_v2.jpg`

```text
Edit the first picture. The man sitting at the right end of the table, seen from behind, is left unpainted grey. Paint him as Mingming's dad from the second picture: short black hair, navy polo shirt, beige chinos, with the same light flat washes as everyone else. Give every face, neck and hand a pale wash in that person's own skin tone. Keep everything else exactly the same. No text anywhere.
```

### N · b1_u08_opener → save as `b1_u08_opener_v3.jpg`
Attach: `b1_u08_opener_v2.jpg`

```text
Edit the attached picture. The red dragon is held up by three tiny stick figures. Redraw them as three real dragon-dance performers at the same size as the families in the crowd: teenagers in plain black T-shirts, black trousers and red sashes, each holding a pole that reaches up into the dragon's body, mid-step. Keep the dragon, lanterns, fireworks, families, Mingming, Xiaohong and his parents exactly as they are. No text anywhere.
```

### O · wide_02 → save as `wide_02_v3.jpg`
Attach: `wide_02_v2.jpg`, `ref_mingming_family_v2.jpg`, `ref_mingming.jpeg`

```text
Edit the first picture (two panels). Keep the layout and everything not listed here.
Top panel: the boy pointing at the photos is Mingming from the third picture: short straight dark-brown hair with a small tuft at the crown (not shaved at the sides), yellow T-shirt under an open navy hoodie. In the middle photo the grandparents wear today's clothes as in the second picture: Grandpa a brown knitted cardigan over a light-blue shirt, Grandma a plum-purple floral blouse. No Chinese tunics or frog buttons.
Bottom panel: the family of nine keeps its poses, but give everyone light flat colour washes like the top panel: each person in their own plain modern colours (T-shirts, shorts, dresses, polo shirts) and a pale wash in their own skin tone. The grandparents wear modern cardigans and trousers, not Chinese tunics.
Same ink-and-wash style. No text anywhere.
```

### P · wide_04 → save as `wide_04_v3.jpg`
Attach: `wide_04_v2.jpg`

```text
Edit the attached picture. In the bottom panel, fill the glass beside Xiaohong (the girl with the red hair clip) with white milk, clearly opaque white. The glass beside the boy stays clear water. Keep everything else in both panels exactly the same. No text anywhere.
```

### Q · wide_05 → save as `wide_05_v3.jpg`
Attach: `wide_05_v2.jpg`, `ref_xiaohong.jpeg`, `ref_mingming_family_v2.jpg`, `ref_wang_laoshi.jpg`

```text
Edit the first picture (two panels). Keep the layout and everything not listed here.
Top panel: the boy with his hand up is Mingming: give him his yellow T-shirt. The girl at the desk directly behind him is Xiaohong from the second picture: very long straight black hair, one small red hair clip, red cardigan over a white collar. Ms Wang wears charcoal trousers, not a skirt, as in the fourth picture.
Bottom panel: add Mingming's older brother from the third picture (about 12, slightly wavy dark-brown hair, grey T-shirt and black shorts for summer) sitting at the table next to Mingming, folding a dumpling. Everyone else stays as they are, including Grandpa handing Mingming the red packet.
Same ink-and-wash style. No text anywhere.
```

### R1–R4 · the four fix sheets → save as `fix_01_v2.jpg` … `fix_04_v2.jpg`
Attach for each: the sheet (`fix_0N_v1.jpg`), then `b1_u01_opener_v2.jpg` as the style to match, then `ref_mingming.jpeg`, `ref_xiaohong.jpeg`, `ref_wang_laoshi.jpg`, `ref_classmates.jpeg`.

Start every one with this:

```text
Redraw the first picture in the style of the second: the same four panels in the same places, the same people, poses and actions, the same white gaps between panels. Make it sparse like the second picture: plain rice-paper background, each room reduced to a few brush strokes (the edge of a board, one desk, a door frame), no windows full of trees, no shelves of books, pale flat washes, confident ink outlines. Keep every child and Ms Wang exactly like their reference sheets, with a pale wash in each person's own skin tone. No text anywhere.
```

Then add the line for that sheet:

- **R1 · fix_01:** `Bottom-right panel: the old couple greeting Mingming are his mum's parents, an Anglo-Australian grandpa and grandma: fair pinkish skin, light eyes, Grandpa with thin white hair and a short white beard, Grandma with short silver curls; keep their clothes and the garden.`
- **R2 · fix_02:** `Top-left panel: ten children stand in one line, each holding a blank card, and the two in the middle are swapping places. Bottom-left panel: the monster on the board has four hands and two small round ears, no horns.`
- **R3 · fix_03:** nothing more.
- **R4 · fix_04:** `The bottom-right panel stays empty plain white.`

### S · colour_u02 (still missing) → save as `colour_u02.jpg`
Aspect 16:9 (it is cut to 9:4). Attach: `ref_mingming_family_v2.jpg`

The prompt is the `colour_u02` entry in `../gemini_sheets/sheets.json` (copied here):

```text
Clean black-ink line drawing for a children's colouring page, in the 白描 outline style of a mainland Chinese primary-school textbook: confident brush-ink outlines that vary slightly in thickness, very few details, simple rounded shapes, NO colour, NO wash, NO shading, plain white background, every figure left white inside so a child can colour it. Wide 9:4 panoramic landscape that prints across the full text width but only 8 cm high: eight people standing in one row, evenly spaced with a little white space between each, each face large and clear enough for a child to point at, no background. The eight people are the family and Auntie in the attached picture, drawn as outlines only. Scene: the eight people stand side by side facing the viewer and smiling, in this order from left to right: Grandma, the older brother, Auntie, Dad, little Xiaoming, Grandpa, Mum, Mingming. Keep each person recognisable by outline alone (glasses, hair, clothing shapes, height). Absolutely no text anywhere in the image: no letters, no numbers, no Chinese characters, no pseudo-writing, no signage, no labels, no logos, no watermark.
```
