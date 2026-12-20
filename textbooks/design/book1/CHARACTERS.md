# Book 1 · Cast and model sheets

Art director, 19 Dec 2026. Every recurring person and animal Book 1 shows, with facts taken from `textbooks/content_b1.json` (unit and block cited) and the fixed descriptor string that goes, word for word, into every image prompt that shows them. `illustrations/manifest.json` and `illustrations/prompts.csv` already contain these strings; if you change a descriptor here, change it in the manifest too (search and replace the whole string).

## Ground rules

- **Facts come from the text.** Where the text is silent (hair colour, clothes, a parent's background), the choice below is a design decision and is marked as one. Nothing here may contradict the text.
- **Setting.** Saturday classes at a Chinese community school in Melbourne's south-east (Casey), held in a borrowed primary-school building. Homes are ordinary Melbourne suburban homes. Spring Festival (Unit 8) is in summer.
- **People.** Warm, ordinary, respectful. Chinese and Chinese-Australian faces drawn with the same specificity as every other face; no caricature, no costume. Skin tones as listed, not one default.
- **Listening scripts are not picture sources.** 文文's facts come only from listening scripts, which the child has to hear. Her look is chosen so that no picture of her gives a listening answer away (see her entry).
- **Signature colours** make each child findable at a glance: 明明 yellow, 小红 red, 文文 mint green, 王老师 jade green.

## Do not confuse

| Pair | Who is who |
|---|---|
| 明明 / 小明 | 明明 Mingming is the main boy. 小明 Xiaoming is his little brother (about 3). 爷爷 calls Mingming 明明, not 小明 (U2 item 11). |
| 文文 / 小文 | 文文 Wenwen is a classmate (voice of the listening items). 小文 Xiaowen is 小红's older sister (U2 extension). Different people, different looks. |
| 阿姨 (U2) / 阿姨 (U6) | In U2, 阿姨 is Mingming's mum's classmate. In U6, Mingming calls 小红's mum 阿姨. The word is a form of address, not one person. |
| 爷爷奶奶 / 外公外婆 | Mingming's 爷爷 and 奶奶 are his father's parents (Chinese, live in Australia). His mother's parents never appear. 外公 and 外婆 appear only in 文文's U8 listening script: never draw them. |
| 小红's grandparents / Mingming's grandparents | Two different couples. 小红's live with her family (U2 extension); Mingming's live in Australia but not in his household of five (U2 课文). |
| Pets | Mingming: one small white cat, one big dog with a long tail. 王老师: two black-and-white birds. 小红: fish and one small bug at home; rabbit, sheep and cow outside. 文文's white puppy and 小红's two cats exist only in listening scripts: never draw them. |

## Ages across the series

**John's ruling (19 Dec 2026).** The recurring cast ages about one year per book. Faces, hair and signature colours never change; height, proportions and clothes mature with the reader (Book 1 about five heads tall, Book 4 about seven). Each book has its own reference sheets, derived from Book 1's: attach Book 1's sheet for the same person and ask for "the same person, N years older". **Where a book's text states an age, the text wins**, even where that breaks the one-year step (Book 4's 15 is the text's). This sheet is Book 1's, the root of the others: Books 2–4 derive their sheets from it.

| Book | 明明 Mingming | Where the age comes from | The rest of the cast |
|---|---|---|---|
| 1 · 启蒙 | 8 in Unit 1 → 9 by Unit 8 | Text: 我今年九岁了 (U8 课文, New Year's Eve) | 小红 and 文文 about the same; 哥哥 about 12; 小明 about 3 |
| 2 · 初级 | 10 | Text: 我叫明明，今年十岁 (Book 2 课文 and speaking model) | Book 1's cast plus one year |
| 3 · 中级 | about 12–13 | Text silent: one year a book, rounded up for a Year 5–6 reader | Book 2's cast plus one to two years |
| 4 · 高级 | 15 | Text: 我叫明明，今年十五岁 (U5 课文, the bookshop letter) | 小红 15, in the same class (design decision, see the question below); 哥哥 about 19; 小明 about 10; adults Book 1's plus seven years |

Content questions for John (the pictures change nothing until he answers):

- **Book 4 Unit 5, 小红 13 or 15?** The U5 课文 has 明明 say 今年十五岁, and the cast sheet puts 小红 in his class; the U5 activity's model line has 小红 say 我叫小红，今年十三岁. By the rule above the text wins, but the text says two things. Book 4's pictures draw her at 15 for now (her descriptors say 15). If John keeps her at 15, the activity line becomes 十五岁 (a content edit, his to make); if he makes her 13, her descriptors and `ref_b4_xiaohong` are redrawn younger (no picture id or size changes).
- **Book 1 Unit 8, 小红 10?** An extension card's example sentence says 明明今年九岁，小红今年十岁, which makes 小红 a year older than 明明; Book 1's cast sheet has her about 8–9 and a little shorter than him. The pictures keep her at 8–9 unless John says the sentence is canon.

## Quick table

| id | Name | Age | Background | Signature look |
|---|---|---|---|---|
| `mingming` | 明明 Míngming · Mingming | About 8 in Unit 1 | Australian | Sunny yellow #F2C12E · navy #22325A · backpack green #3E8E4F |
| `xiaohong` | 小红 Xiǎohóng · Xiaohong | About 8, a little shorter than Mingming. | Chinese: "我是中国人，我也学中文" (U1 课文) | Red #D7263D · white · denim #4F6D8F |
| `wenwen` | 文文 Wénwen · Wenwen | About 8. | Australian ("我不是中国人，我是澳大利亚人", U1 item 2) | Mint green #8FD3B6 · grey #8C8C8C · tortoiseshell |
| `wang_laoshi` | 王老师 Wáng lǎoshī · Ms Wang | Early forties. | Not stated in the text | Jade green #3E9B7A · cream #F4EBDC · charcoal #3C3C3C |
| `mm_baba` | 明明的爸爸 · Mingming's dad | About forty. | Chinese (U2 课文: 我爸爸是中国人) | Navy #22325A · beige #CDBB97 |
| `mm_mama` | 明明的妈妈 · Mingming's mum | About forty. | Australian (U2 课文: 我妈妈是澳大利亚人) | Coral pink #F08A7E · denim · gold |
| `mm_gege` | 明明的哥哥 · Mingming's older brother | About 12. | Same as Mingming | Grey #9A9A9A · black |
| `mm_didi` | 小明 Xiǎomíng · Xiaoming (Mingming's little brother) | About 3 | Same as Mingming | Orange #F39237 · green #5DA35D |
| `mm_yeye` | 明明的爷爷 · Mingming's grandpa (father's father) | About seventy. | Chinese; lives in Australia (U2 课文) | Brown #8A5A3B · light blue #A9C8E8 |
| `mm_nainai` | 明明的奶奶 · Mingming's grandma (father's mother) | Late sixties. | Chinese; lives in Australia (U2 课文) | Plum #8E4585 · beige apron |
| `mm_ayi` | 阿姨 āyí · Auntie (Mingming's mum's classmate) | About forty, like Mingming's mum. | Not stated | Rust #B5562B · teal #1E7F7A |
| `xh_baba` | 小红的爸爸 · Xiaohong's dad | Early forties. | Chinese (the family is Chinese) | Dark green #2F5D46 |
| `xh_mama` | 小红的妈妈 · Xiaohong's mum | About forty. | Chinese | Rose pink #E8A0B4 · red check apron |
| `xh_jiejie` | 小文 Xiǎowén · Xiaowen (Xiaohong's older sister) | About 12. | Chinese | Purple #6E4C9E |
| `xh_didi` | 小红的弟弟 · Xiaohong's little brother | About 2 | Chinese | Light blue stripes |
| `xh_yeye` | 小红的爷爷 · Xiaohong's grandpa | About seventy. | Chinese; lives with 小红's family (爷爷、奶奶也在我家) | Dark grey #4A4A4A |
| `xh_nainai` | 小红的奶奶 · Xiaohong's grandma | About seventy. | Chinese; lives with 小红's family | Navy · pale blue |
| `classmate_a` | 同学（甲） · Classmate A | About 7. | Chinese heritage | Grey · red stripe |
| `classmate_b` | 同学（乙） · Classmate B | About 6. | Chinese heritage | Pink #F3A6C8 |
| `classmate_c` | 同学（丙） · Classmate C | About 8. | South Asian heritage (Melbourne community school; children of any background learn Chinese) | Orange #F28C38 |
| `classmate_d` | 同学（丁） · Classmate D | About 7. | Anglo-Australian | Lilac #C8A2D8 |
| `mm_cat` | 明明的猫 · Mingming's cat | Young. | — | White |
| `mm_dog` | 明明的狗 · Mingming's dog | Adult. | — | Golden tan #C98E4B · red collar |
| `wang_birds` | 王老师的小鸟 · Ms Wang's two birds |  | — | Black and white |

## Main children

### 明明 (Míngming) — Mingming · id `mingming`

- **Role:** The main boy: he narrates or speaks in every 课文 and gives every speaking model in Book 1.
- **Age:** About 8 in Unit 1; "我今年九岁了" on New Year's Eve in Unit 8, so 9 by the end of the book.
- **Background:** Australian. His dad is Chinese and his mum is Australian; he says "我不是中国人，我是澳大利亚人".
- **Look:** Light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, dark-brown eyes, slim, friendly open face. Short hair (U4: 我的头发不长) and big hands (U4: 你的手真大).
- **Clothes:** Sunny-yellow crew-neck T-shirt, open navy zip hoodie, navy shorts, white sneakers with yellow laces, green backpack. In summer scenes (Unit 8) the hoodie is off.
- **Colours:** Sunny yellow #F2C12E · navy #22325A · backpack green #3E8E4F
- **Facts from the text:**
  - Boy: 他是明明 (U1 extension card 他, example sentence).
  - Australian, not Chinese (U1 课文); dad Chinese, mum Australian, both speak Chinese (U2 课文).
  - Classmate of 小红 at the Chinese school; teacher is 王老师 (U1 课文).
  - Family of five: 爸爸, 妈妈, 哥哥, 弟弟 小明 (still little) and him; no older or younger sister (U2 课文).
  - 爷爷 and 奶奶 are Chinese and live in Australia; 爷爷 calls him 明明 (U2 课文).
  - Brushes his teeth with his right hand and can draw with his left (U4 课文).
  - Pets: one small white cat that loves fish, one big dog with a long tail (U5 课文).
  - Loves fish most and drinks water at 小红's house; calls 小红's mum 阿姨 (U6 课文).
  - Sits in front of 小红 in class; his bag holds three Chinese books, a notebook, pens and paper (U7 课文, extension).
  - His dad makes long noodles; his breakfast is one egg and one meat bun (U6 extension).
  - Spends New Year's Eve at 爷爷奶奶's house; folded nine dumplings; 爷爷 gives him a red packet (U8 课文).
- **Never draw:** glasses; long hair; a sister in any family picture; a Chinese or Australian flag or anything that labels his nationality (U1 asks the child).
- **Appears in:** `ref_mingming`, `ref_mingming_family`, `b1_cover`, `b1_fm_meet_characters`, `b1_fm_dear_student`, `b1_u01_opener`, `b1_u01_recite`, `b1_avatar_mingming`, `b1_u01_text_scene`, `b1_u01_activity`, `b1_u01_ext_reading`, `b1_u02_opener`, `b1_u02_review`, `b1_u02_text_scene`, `b1_u03_opener`, `b1_u03_text_scene`, `b1_u03_activity`, `b1_u03_ext_reading`, `b1_u04_opener`, `b1_u04_vocab_body`, `b1_u04_text_scene`, `b1_u04_culture`, `b1_u04_activity`, `b1_u04_ext_reading`, `b1_u05_opener`, `b1_u05_text_scene`, `b1_u05_activity`, `b1_u06_opener`, `b1_u06_text_scene`, `b1_u06_activity`, `b1_u06_ext_reading`, `b1_u07_opener`, `b1_u07_recite`, `b1_u07_text_scene`, `b1_u07_activity`, `b1_u07_ext_reading`, `b1_u08_opener`, `b1_u08_text_scene`, `b1_u08_activity`, `b1_u08_ext_reading`, `b1_bm_review`

**Descriptor (paste into every prompt that shows this character):**

```text
Mingming, an 8-year-old Australian boy of mixed Chinese and Anglo-Australian heritage, light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, dark-brown eyes, slim build, friendly open face, wearing a sunny-yellow crew-neck T-shirt, an open navy zip hoodie, navy shorts and white sneakers, with a green backpack
```

**Summer variant (Unit 8 and any summer scene):**

```text
Mingming, a 9-year-old Australian boy of mixed Chinese and Anglo-Australian heritage, light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, dark-brown eyes, slim build, friendly open face, wearing a sunny-yellow crew-neck T-shirt and navy shorts (summer, no hoodie)
```

### 小红 (Xiǎohóng) — Xiaohong · id `xiaohong`

- **Role:** Mingming's classmate and friend; narrator of three extension readings.
- **Age:** About 8, a little shorter than Mingming.
- **Background:** Chinese: "我是中国人，我也学中文" (U1 课文). Lives in Melbourne.
- **Look:** Light-golden skin, very long straight black hair worn loose to the middle of her back with one small red hair clip above her left ear, dark-brown eyes, round cheerful face, small hands (U4: 小红的头发又长又黑 … 我的手小).
- **Clothes:** Red cardigan over a white T-shirt, denim pinafore dress, white socks, red shoes. Summer: red short-sleeved top and denim shorts.
- **Colours:** Red #D7263D · white · denim #4F6D8F
- **Facts from the text:**
  - Girl (她), Chinese, learns Chinese, classmate of 明明 (U1 课文).
  - Family of seven: 爸爸, 妈妈, 姐姐 小文 (a student), 弟弟 (very small, not a student), 爷爷, 奶奶 and her; no older brother; her grandparents live with them (U2 extension).
  - Likes red, like Mingming (U3 speaking model).
  - Has ten cards: three red, three yellow, four green, and gives Mingming one red one (U3 extension).
  - Long black hair and small hands; her dad says "你们都会长大" (U4 课文, extension).
  - Has fish and one small bug at home (U5 课文). A rabbit, a sheep and a cow live outside her house (U5 extension).
  - Loves meat most; drinks milk (U6 课文).
  - Sits behind Mingming in class (U7 课文).
- **Never draw:** short hair; a brother older than her; a cat (the two cats come only from 文文's listening script, U5 item 2); a flag or anything labelling her nationality.
- **Appears in:** `ref_xiaohong`, `ref_xiaohong_family`, `b1_fm_meet_characters`, `b1_fm_dear_student`, `b1_u01_opener`, `b1_u01_recite`, `b1_avatar_xiaohong`, `b1_u01_text_scene`, `b1_u01_culture`, `b1_u01_activity`, `b1_u01_ext_reading`, `b1_u02_activity`, `b1_u02_ext_reading`, `b1_u03_opener`, `b1_u03_text_scene`, `b1_u03_ext_reading`, `b1_u04_opener`, `b1_u04_text_scene`, `b1_u04_activity`, `b1_u04_ext_reading`, `b1_u05_activity`, `b1_u05_ext_reading`, `b1_u06_opener`, `b1_u06_text_scene`, `b1_u06_activity`, `b1_u07_opener`, `b1_u07_recite`, `b1_u07_text_scene`, `b1_u07_activity`, `b1_u07_ext_reading`, `b1_u08_opener`, `b1_u08_culture`, `b1_u08_activity`, `b1_u08_ext_reading`, `b1_bm_review`

**Descriptor (paste into every prompt that shows this character):**

```text
Xiaohong, an 8-year-old Chinese girl, light-golden skin, very long straight black hair worn loose to the middle of her back with one small red hair clip above her left ear, dark-brown eyes, round cheerful face, small hands, a little shorter than Mingming, wearing a red cardigan over a white T-shirt, a denim pinafore dress, white socks and red shoes
```

**Summer variant (Unit 8 and any summer scene):**

```text
Xiaohong, a 9-year-old Chinese girl, light-golden skin, very long straight black hair worn loose to the middle of her back with one small red hair clip above her left ear, dark-brown eyes, round cheerful face, small hands, wearing a red short-sleeved top and denim shorts (summer)
```

### 文文 (Wénwen) — Wenwen · id `wenwen`

- **Role:** The voice of every listening script (听一听，选一选, items 2–3 of each unit). She is a classmate of 小红 and 明明.
- **Age:** About 8.
- **Background:** Australian ("我不是中国人，我是澳大利亚人", U1 item 2). Her parents speak Chinese; her 爷爷 and 奶奶 live in China (U2 item 2); she spends New Year at 外公 and 外婆's (U8 item 2). Drawn as a girl of Chinese heritage.
- **Look:** Light-golden skin, black hair pinned up in a neat round bun on top of her head, round tortoiseshell glasses, dark-brown eyes, calm thoughtful smile.
- **Clothes:** Mint-green long-sleeved top with a white Peter Pan collar, grey leggings, white sneakers.
- **Colours:** Mint green #8FD3B6 · grey #8C8C8C · tortoiseshell
- **Facts from the text:**
  - Girl: 她学中文 (U1 item 3 answer).
  - Family of three: 爸爸, 妈妈 and her; no siblings (U2 item 2).
  - Everything else about her comes from listening scripts, which the child must hear, not see: eight cards and likes blue (U3), long black hair, eyes not big, writes and draws with her left hand (U4), a small white puppy with big ears and a long tail (U5), noodles, chicken and greens at home (U6), sits in front of 明明 (U7), red packet from 外公 (U8).
- **Never draw:** her hair hanging loose (its length is a U4 listening answer; the bun keeps it true but hidden); blue clothes (U3 listening answer); writing or drawing, or holding a pen in either hand (U4 handedness answer); a dog or puppy (U5); coloured cards (U3); her family or grandparents (U2, U8).
- **Appears in:** `ref_wenwen`, `b1_fm_meet_characters`, `b1_avatar_wenwen`, `b1_bm_review`

**Descriptor (paste into every prompt that shows this character):**

```text
Wenwen, an 8-year-old Australian girl of Chinese heritage, light-golden skin, black hair pinned up in a neat round bun on top of her head, round tortoiseshell glasses, dark-brown eyes, calm thoughtful smile, wearing a mint-green long-sleeved top with a white Peter Pan collar, grey leggings and white sneakers
```

## Teacher

### 王老师 (Wáng lǎoshī) — Ms Wang · id `wang_laoshi`

- **Role:** The class's Chinese teacher at the Saturday Chinese school.
- **Age:** Early forties.
- **Background:** Not stated in the text. Drawn as a Chinese-Australian woman (design decision: she teaches Chinese at a Chinese community school).
- **Look:** Light-golden skin, chin-length straight black bob with a side parting, warm smile, small pearl stud earrings.
- **Clothes:** Jade-green cardigan over a cream blouse, charcoal trousers, flat black shoes, a lanyard with a blank card.
- **Colours:** Jade green #3E9B7A · cream #F4EBDC · charcoal #3C3C3C
- **Facts from the text:**
  - Woman (她; U1 item 6: 这是王老师，她是中文老师).
  - Surname 王; the children call her 王老师 (U1 课文).
  - Has two little birds with black-and-white feathers; they sing and fly (U5 课文).
- **Never draw:** glasses (keeps her distinct from 文文); writing on the blackboard or on her lanyard card.
- **Appears in:** `ref_wang_laoshi`, `b1_fm_meet_characters`, `b1_fm_dear_student`, `b1_u01_opener`, `b1_u01_recite`, `b1_avatar_wang_laoshi`, `b1_u01_text_scene`, `b1_u01_ext_reading`, `b1_u03_text_scene`, `b1_u04_opener`, `b1_u04_activity`, `b1_u05_activity`, `b1_u06_opener`, `b1_u07_opener`, `b1_u07_recite`, `b1_u07_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Ms Wang, the children's Chinese teacher, a Chinese-Australian woman in her early forties, light-golden skin, chin-length straight black bob with a side parting, warm smile, small pearl stud earrings, wearing a jade-green cardigan over a cream blouse, charcoal trousers and flat black shoes, with a lanyard holding a blank card
```

## Mingming's family

### 明明的爸爸 — Mingming's dad · id `mm_baba`

- **Role:** Appears in the U2 family photo, the U6 extension (makes noodles) and the U8 New Year scene.
- **Age:** About forty.
- **Background:** Chinese (U2 课文: 我爸爸是中国人). Speaks Chinese.
- **Look:** Light-golden skin, short neat black hair, rectangular dark-framed glasses, clean-shaven, tall and slim.
- **Clothes:** Navy polo shirt, beige chinos. Summer: same polo.
- **Colours:** Navy #22325A · beige #CDBB97
- **Facts from the text:**
  - Chinese; speaks Chinese (U2).
  - Makes long, fragrant noodles; says 面是北方的，饭是南方的 (U6 extension).
- **Appears in:** `ref_mingming_family`, `b1_u02_opener`, `b1_u02_text_scene`, `b1_u05_text_scene`, `b1_u06_ext_reading`, `b1_u08_opener`, `b1_u08_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Mingming's dad, a Chinese man about forty, light-golden skin, short neat black hair, rectangular dark-framed glasses, clean-shaven, tall and slim, wearing a navy polo shirt and beige chinos
```

### 明明的妈妈 — Mingming's mum · id `mm_mama`

- **Role:** U2 family photo; U8 New Year's Eve (cooks with 奶奶).
- **Age:** About forty.
- **Background:** Australian (U2 课文: 我妈妈是澳大利亚人). Speaks Chinese. Drawn as Anglo-Australian (design decision).
- **Look:** Fair skin with light freckles, shoulder-length wavy light-brown hair in a low loose ponytail, grey-green eyes, warm smile.
- **Clothes:** Coral-pink linen shirt, blue jeans, thin gold necklace. Summer: coral-pink short-sleeved linen top.
- **Colours:** Coral pink #F08A7E · denim · gold
- **Facts from the text:**
  - Australian; speaks Chinese (U2).
  - Has an old classmate the children call 阿姨 (U2).
  - Cooks the New Year's Eve dinner with 奶奶 (U8).
- **Appears in:** `ref_mingming_family`, `b1_u02_opener`, `b1_u02_text_scene`, `b1_u08_opener`, `b1_u08_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Mingming's mum, an Anglo-Australian woman about forty, fair skin with light freckles, shoulder-length wavy light-brown hair in a low loose ponytail, grey-green eyes, warm smile, wearing a coral-pink linen shirt, blue jeans and a thin gold necklace
```

**Summer variant (Unit 8 and any summer scene):**

```text
Mingming's mum, an Anglo-Australian woman about forty, fair skin with light freckles, shoulder-length wavy light-brown hair in a low loose ponytail, grey-green eyes, warm smile, wearing a coral-pink short-sleeved linen top, light cotton trousers and a thin gold necklace (summer)
```

### 明明的哥哥 — Mingming's older brother · id `mm_gege`

- **Role:** U2 photo, U3 review picture, U4 culture (手足), U8 New Year.
- **Age:** About 12.
- **Background:** Same as Mingming.
- **Look:** Light warm-tan skin, slightly wavy dark-brown hair, a head taller than Mingming.
- **Clothes:** Grey hoodie, black track pants, black backpack. Summer: plain grey T-shirt and black shorts.
- **Colours:** Grey #9A9A9A · black
- **Facts from the text:**
  - A student who also studies Chinese (U2 speaking model).
  - Folded ten dumplings; points out the biggest firework (U8).
- **Appears in:** `ref_mingming_family`, `b1_u02_opener`, `b1_u02_text_scene`, `b1_u03_review`, `b1_u04_culture`, `b1_u08_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Mingming's older brother, a 12-year-old boy of mixed Chinese and Anglo-Australian heritage, light warm-tan skin, slightly wavy dark-brown hair, a head taller than Mingming, wearing a grey hoodie and black track pants
```

**Summer variant (Unit 8 and any summer scene):**

```text
Mingming's older brother, a 13-year-old boy of mixed Chinese and Anglo-Australian heritage, light warm-tan skin, slightly wavy dark-brown hair, a head taller than Mingming, wearing a plain grey T-shirt and black shorts (summer)
```

### 小明 (Xiǎomíng) — Xiaoming (Mingming's little brother) · id `mm_didi`

- **Role:** U2 photo, U8 New Year.
- **Age:** About 3 (他还小).
- **Background:** Same as Mingming.
- **Look:** Light warm-tan skin, chubby cheeks, soft straight dark-brown hair with a fringe.
- **Clothes:** Plain orange T-shirt, green shorts.
- **Colours:** Orange #F39237 · green #5DA35D
- **Facts from the text:**
  - Called 小明; still little (U2 课文). 爷爷 calls Mingming 明明, not 小明 (U2 item 11).
- **Never draw:** a school bag (he is not at school).
- **Appears in:** `ref_mingming_family`, `b1_u02_opener`, `b1_u02_text_scene`, `b1_u08_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Xiaoming, Mingming's little brother, a 3-year-old boy of mixed Chinese and Anglo-Australian heritage, light warm-tan skin, chubby cheeks, soft straight dark-brown hair with a fringe, wearing a plain orange T-shirt and green shorts
```

### 明明的爷爷 — Mingming's grandpa (father's father) · id `mm_yeye`

- **Role:** U2 photo, U8 New Year (gives the red packet).
- **Age:** About seventy.
- **Background:** Chinese; lives in Australia (U2 课文).
- **Look:** Short silver-grey hair, kind lined face, light-golden skin.
- **Clothes:** Brown knitted cardigan over a light-blue collared shirt, grey trousers. Summer: short-sleeved light-blue shirt.
- **Colours:** Brown #8A5A3B · light blue #A9C8E8
- **Facts from the text:**
  - Chinese, lives in Australia (U2).
  - Gives Mingming a red packet on New Year's Eve (U8).
- **Appears in:** `ref_mingming_family`, `b1_u02_opener`, `b1_u02_text_scene`, `b1_u08_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Mingming's grandpa, a Chinese man about seventy, short silver-grey hair, kind lined face, light-golden skin, wearing a brown knitted cardigan over a light-blue collared shirt and grey trousers
```

**Summer variant (Unit 8 and any summer scene):**

```text
Mingming's grandpa, a Chinese man about seventy, short silver-grey hair, kind lined face, light-golden skin, wearing a short-sleeved light-blue collared shirt and grey trousers (summer)
```

### 明明的奶奶 — Mingming's grandma (father's mother) · id `mm_nainai`

- **Role:** U2 photo, U8 New Year (cooks).
- **Age:** Late sixties.
- **Background:** Chinese; lives in Australia (U2 课文).
- **Look:** Short permed grey-black hair, light-golden skin, round friendly face.
- **Clothes:** Plum-purple floral blouse, dark trousers; beige apron when cooking.
- **Colours:** Plum #8E4585 · beige apron
- **Facts from the text:**
  - Chinese, lives in Australia (U2).
  - Cooks the New Year's Eve dinner with Mingming's mum (U8).
- **Appears in:** `ref_mingming_family`, `b1_u02_opener`, `b1_u02_text_scene`, `b1_u08_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Mingming's grandma, a Chinese woman in her late sixties, short permed grey-black hair, light-golden skin, round friendly face, wearing a plum-purple floral blouse and dark trousers
```

### 阿姨 (āyí) — Auntie (Mingming's mum's classmate) · id `mm_ayi`

- **Role:** One photo in the U2 课文 scene.
- **Age:** About forty, like Mingming's mum.
- **Background:** Not stated. Drawn as a Melbourne woman of South Asian heritage (design decision; the U2 culture note says any adult woman is 阿姨).
- **Look:** Warm brown skin, shoulder-length curly black hair, gold hoop earrings.
- **Clothes:** Rust-orange scarf, teal dress.
- **Colours:** Rust #B5562B · teal #1E7F7A
- **Facts from the text:**
  - Mingming's mum's classmate; he calls her 阿姨 (U2 课文).
- **Appears in:** `ref_mingming_family`, `b1_u02_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Auntie, Mingming's mum's old classmate, a woman about forty with warm brown skin and shoulder-length curly black hair, gold hoop earrings, wearing a rust-orange scarf and a teal dress
```

## Xiaohong's family

### 小红的爸爸 — Xiaohong's dad · id `xh_baba`

- **Role:** U2 extension (family of seven), U4 extension ("你们都会长大").
- **Age:** Early forties.
- **Background:** Chinese (the family is Chinese).
- **Look:** Light-golden skin, short black hair with a side part, round friendly face, medium build.
- **Clothes:** Dark-green quarter-zip jumper, dark jeans.
- **Colours:** Dark green #2F5D46
- **Facts from the text:**
  - Part of 小红's family of seven (U2 extension).
  - Tells 小红 and 明明 they will both grow up (U4 extension).
- **Appears in:** `ref_xiaohong_family`, `b1_u02_ext_reading`, `b1_u04_ext_reading`

**Descriptor (paste into every prompt that shows this character):**

```text
Xiaohong's dad, a Chinese man in his early forties, light-golden skin, short black hair with a side part, round friendly face, medium build, wearing a dark-green quarter-zip jumper and dark jeans
```

### 小红的妈妈 — Xiaohong's mum · id `xh_mama`

- **Role:** Speaker in the U6 dialogue (小红妈妈); cooks dinner.
- **Age:** About forty.
- **Background:** Chinese.
- **Look:** Light-golden skin, black hair in a low bun, gentle smile.
- **Clothes:** Soft rose-pink blouse, black trousers, red-and-white checked apron when cooking.
- **Colours:** Rose pink #E8A0B4 · red check apron
- **Facts from the text:**
  - Cooks three dishes: fish, beef and green vegetables, with rice; gives each child a big apple afterwards (U6 课文).
  - 明明 calls her 阿姨 (U6).
- **Appears in:** `ref_xiaohong_family`, `b1_u02_ext_reading`, `b1_avatar_xh_mama`, `b1_u06_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Xiaohong's mum, a Chinese woman about forty, light-golden skin, black hair in a low bun, gentle smile, wearing a soft rose-pink blouse and black trousers
```

### 小文 (Xiǎowén) — Xiaowen (Xiaohong's older sister) · id `xh_jiejie`

- **Role:** U2 extension.
- **Age:** About 12.
- **Background:** Chinese.
- **Look:** Light-golden skin, black chin-length bob with a straight fringe, taller than Xiaohong.
- **Clothes:** Purple jumper, grey skirt, navy backpack (she is a student).
- **Colours:** Purple #6E4C9E
- **Facts from the text:**
  - 小红's older sister, called 小文; a student (U2 extension). Not the same person as 文文.
- **Never draw:** glasses or a bun (keep her distinct from 文文).
- **Appears in:** `ref_xiaohong_family`, `b1_u02_ext_reading`

**Descriptor (paste into every prompt that shows this character):**

```text
Xiaowen, Xiaohong's older sister, a 12-year-old Chinese girl, light-golden skin, black chin-length bob with a straight fringe, taller than Xiaohong, wearing a purple jumper and a grey skirt, with a navy school backpack
```

### 小红的弟弟 — Xiaohong's little brother · id `xh_didi`

- **Role:** U2 extension.
- **Age:** About 2 (他很小, not a student).
- **Background:** Chinese.
- **Look:** Light-golden skin, very short black hair, chubby.
- **Clothes:** Light-blue striped romper.
- **Colours:** Light blue stripes
- **Facts from the text:**
  - Very small, not a student (U2 extension).
- **Never draw:** a school bag.
- **Appears in:** `ref_xiaohong_family`, `b1_u02_ext_reading`

**Descriptor (paste into every prompt that shows this character):**

```text
Xiaohong's little brother, a 2-year-old Chinese boy, light-golden skin, very short black hair, chubby, wearing a light-blue striped romper
```

### 小红的爷爷 — Xiaohong's grandpa · id `xh_yeye`

- **Role:** U2 extension.
- **Age:** About seventy.
- **Background:** Chinese; lives with 小红's family (爷爷、奶奶也在我家).
- **Look:** Nearly bald with short white hair at the sides, light-golden skin, thin and upright.
- **Clothes:** Dark-grey Mandarin-collar jacket, black cloth shoes.
- **Colours:** Dark grey #4A4A4A
- **Facts from the text:**
  - Lives with 小红's family; very fond of her (U2 extension).
- **Appears in:** `ref_xiaohong_family`, `b1_u02_ext_reading`

**Descriptor (paste into every prompt that shows this character):**

```text
Xiaohong's grandpa, a Chinese man about seventy, nearly bald with short white hair at the sides, light-golden skin, thin and upright, wearing a dark-grey Mandarin-collar jacket and black cloth shoes
```

### 小红的奶奶 — Xiaohong's grandma · id `xh_nainai`

- **Role:** U2 extension.
- **Age:** About seventy.
- **Background:** Chinese; lives with 小红's family.
- **Look:** White hair in a short neat crop, light-golden skin, round glasses on a beaded chain.
- **Clothes:** Navy cardigan over a pale-blue blouse.
- **Colours:** Navy · pale blue
- **Facts from the text:**
  - Lives with 小红's family; very fond of her (U2 extension).
- **Appears in:** `ref_xiaohong_family`, `b1_u02_ext_reading`

**Descriptor (paste into every prompt that shows this character):**

```text
Xiaohong's grandma, a Chinese woman about seventy, white hair in a short neat crop, light-golden skin, round glasses on a beaded chain, wearing a navy cardigan over a pale-blue blouse
```

## Background classmates

### 同学（甲） — Classmate A · id `classmate_a`

- **Role:** Background classmate; never named, never speaks a line.
- **Age:** About 7.
- **Background:** Chinese heritage.
- **Look:** Light-golden skin, buzz-cut black hair, round black-framed glasses.
- **Clothes:** Grey T-shirt with a red chest stripe, blue jeans.
- **Colours:** Grey · red stripe
- **Facts from the text:**
  - Not in the text; keeps crowd scenes consistent.
- **Appears in:** `ref_classmates`, `b1_u01_opener`, `b1_u01_activity`, `b1_u01_ext_reading`, `b1_u02_text_scene`, `b1_u03_opener`, `b1_u03_activity`, `b1_u04_recite`, `b1_u04_activity`, `b1_u05_activity`, `b1_u06_opener`, `b1_u07_opener`, `b1_u07_text_scene`, `b1_u07_activity`, `b1_u08_activity`, `b1_u08_ext_reading`

**Descriptor (paste into every prompt that shows this character):**

```text
a 7-year-old classmate boy of Chinese heritage, light-golden skin, buzz-cut black hair, round black-framed glasses, wearing a grey T-shirt with a red chest stripe and blue jeans
```

### 同学（乙） — Classmate B · id `classmate_b`

- **Role:** Background classmate.
- **Age:** About 6.
- **Background:** Chinese heritage.
- **Look:** Light-golden skin, black hair in two short pigtails with yellow bobbles.
- **Clothes:** Pink hoodie, black leggings.
- **Colours:** Pink #F3A6C8
- **Facts from the text:**
  - Not in the text.
- **Appears in:** `ref_classmates`, `b1_u01_recite`, `b1_u01_activity`, `b1_u01_ext_reading`, `b1_u02_text_scene`, `b1_u02_activity`, `b1_u03_opener`, `b1_u03_activity`, `b1_u04_opener`, `b1_u04_recite`, `b1_u04_radical`, `b1_u06_activity`, `b1_u07_opener`, `b1_u07_text_scene`, `b1_u08_activity`, `b1_u08_ext_reading`

**Descriptor (paste into every prompt that shows this character):**

```text
a 6-year-old classmate girl of Chinese heritage, light-golden skin, black hair in two short pigtails with yellow bobbles, wearing a pink hoodie and black leggings
```

### 同学（丙） — Classmate C · id `classmate_c`

- **Role:** Background classmate.
- **Age:** About 8.
- **Background:** South Asian heritage (Melbourne community school; children of any background learn Chinese).
- **Look:** Warm brown skin, short curly black hair.
- **Clothes:** Orange polo shirt, khaki shorts.
- **Colours:** Orange #F28C38
- **Facts from the text:**
  - Not in the text.
- **Appears in:** `ref_classmates`, `b1_u01_opener`, `b1_u01_ext_reading`, `b1_u02_activity`, `b1_u03_text_scene`, `b1_u04_opener`, `b1_u04_recite`, `b1_u04_activity`, `b1_u06_opener`, `b1_u06_activity`, `b1_u07_opener`, `b1_u07_activity`, `b1_u08_culture`, `b1_u08_ext_reading`

**Descriptor (paste into every prompt that shows this character):**

```text
an 8-year-old classmate boy of South Asian heritage, warm brown skin, short curly black hair, wearing an orange polo shirt and khaki shorts
```

### 同学（丁） — Classmate D · id `classmate_d`

- **Role:** Background classmate.
- **Age:** About 7.
- **Background:** Anglo-Australian.
- **Look:** Fair skin, freckles, red-blonde curly hair in a ponytail.
- **Clothes:** Lilac T-shirt, denim shorts.
- **Colours:** Lilac #C8A2D8
- **Facts from the text:**
  - Not in the text.
- **Appears in:** `ref_classmates`, `b1_u01_opener`, `b1_u01_activity`, `b1_u01_ext_reading`, `b1_u02_activity`, `b1_u03_activity`, `b1_u04_recite`, `b1_u05_activity`, `b1_u07_recite`, `b1_u07_text_scene`, `b1_u08_ext_reading`, `b1_bm_review`

**Descriptor (paste into every prompt that shows this character):**

```text
a 7-year-old classmate girl of Anglo-Australian heritage, fair skin, freckles, red-blonde curly hair in a ponytail, wearing a lilac T-shirt and denim shorts
```

## Animals

### 明明的猫 — Mingming's cat · id `mm_cat`

- **Role:** U5 课文, U5 opener.
- **Age:** Young.
- **Look:** Small, all-white short-haired cat, pink nose, green eyes, slim.
- **Clothes:** No collar (keeps her plainly all-white).
- **Colours:** White
- **Facts from the text:**
  - Small and white; loves fish and eats one in a single bite (U5 课文). The English speaking model calls her 'she'.
- **Never draw:** any colour patches.
- **Appears in:** `ref_animals`, `b1_u05_opener`, `b1_u05_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Mingming's cat, a small, young, all-white short-haired cat with a pink nose and green eyes
```

### 明明的狗 — Mingming's dog · id `mm_dog`

- **Role:** U5 课文, U5 opener.
- **Age:** Adult.
- **Look:** Big, friendly golden-tan dog, floppy ears, a long feathery tail.
- **Clothes:** Red collar, red lead when walking.
- **Colours:** Golden tan #C98E4B · red collar
- **Facts from the text:**
  - Big, with a long tail; walks outside with the family (U5 课文). The English speaking model calls him 'he'.
- **Never draw:** a short or docked tail; being small.
- **Appears in:** `ref_animals`, `b1_u05_opener`, `b1_u05_text_scene`

**Descriptor (paste into every prompt that shows this character):**

```text
Mingming's dog, a big friendly golden-tan dog with floppy ears, a long feathery tail and a red collar
```

### 王老师的小鸟 — Ms Wang's two birds · id `wang_birds`

- **Role:** Was the U5 课文 spot (`b1_u05_text_spot_birds`), which round 2 dropped for the denser layout (manifest `dropped_in_v2`). The birds are not drawn in Book 1 now; the entry stays in case the spot comes back.
- **Age:** 
- **Look:** Two small sparrow-sized pet birds, black wings and head, white chest and belly.
- **Colours:** Black and white
- **Facts from the text:**
  - 王老师家有两只小鸟 … 会叫，也会飞，羽毛是黑白的 (U5 课文).
- **Never draw:** any colour other than black and white on the birds; a third bird.
- **Appears in:** `ref_animals`

**Descriptor (paste into every prompt that shows this character):**

```text
Ms Wang's two small pet birds, each the size of a sparrow, with black heads and wings and white chests (black-and-white feathers only)
```

