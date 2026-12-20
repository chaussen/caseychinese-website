# Book 4 · Cast and model sheets

Art director, design round 2, 19 Dec 2026. Every recurring person Book 4 (中文课本 第四册 高级, ages about 14–16) shows, with facts taken from `textbooks/content_b4.json` (unit and block cited), the look carried over from Book 1 (`../book1/CHARACTERS.md`) seven years on, and the fixed descriptor string that goes, word for word, into every image prompt that shows them. `illustrations/manifest.json` and `illustrations/prompts.csv` already contain these strings; if you change a descriptor here, change it in the manifest too (search and replace the whole string).

## Ground rules

- **Facts come from the text.** Where the text is silent (hair, clothes, a parent's background), the choice is a design decision and is marked as one. Book 1's choices carry over unless Book 4's text says otherwise. Nothing here contradicts the text.
- **Seven years on.** Book 1's children were about 8; in Book 4 Mingming says 我今年十五岁 (U5 课文), so the main children are 15. Draw them as ordinary Melbourne teenagers: lanky or athletic, natural proportions, no child-book roundness, no glamour.
- **Setting.** Saturday classes at the Chinese school in a borrowed school building in Melbourne's south-east; the same teenagers also go to an ordinary day school (U2 Monday morning, U6 sports carnival, U8 speech competition). Day-school scenes use a plain uniform with no crest or badge.
- **Signature colours** carry over from Book 1, in teenage clothes: 明明 mustard yellow and navy, 小红 brick red, 王老师 jade green.
- **Listening scripts are not picture sources.** Facts that only a listening script gives (U1 Xiaohong's brother is ten and wants to be a doctor; U2 Xiaohong as a news anchor; U3 notes on bins; U4 a child and father at the museum; U5 a three-candidate interview; U6 new classmate 小月; U7 the rainy station; U8 practising a speech to Xiaohong) are never drawn.
- **Unnamed narrators.** The first-person "我" of the extension readings in U2, U3, U4, U5, U6, U7 and U8 is not named. They are never drawn as Mingming or Xiaohong: seen from behind or three-quarters from behind (U2, U3, U5, U6, U8; U8 shows the narrator as a primary-school child), or only a grandmother's hands (U4, U7). U6 and U8 were added in layout review 4 (20 Dec 2026).

## Do not confuse

| Name or role | Who is who |
|---|---|
| 小明 Xiaoming | Mingming's little brother (Book 1), now about 10, drawn only in the U6 opener. The 小明 who is 15 and helped in his mum's shop in U5 item 14 is a role-play name in a model answer: never draw him. |
| 明明's grandparents / other 爷爷 and 奶奶 | Mingming's 爷爷 and 奶奶 live in China and talk with him by phone every week; 奶奶 visited last year and was in hospital (U8 课文). The grandparents in the extension readings (U2 grandpa of seventy, U4 and U7 grandmothers, U6 grandfather) belong to unnamed narrators' families, not Mingming's. Series canon: Mingming's grandparents lived in Australia in Book 1 and moved back to China in Book 3 Unit 3; this awaits John's sign-off (D8). No Book 4 picture shows them. |
| 小红's mum | Owns the bakery in the U5 extension reading (老板是小红的妈妈). Drawn only there. |
| Ages in model answers | The U5 activity model says 我叫小红，今年十三岁 (a recruitment-fair role-play line), while 明明 is 15 in the U5 课文. Draw Xiaohong as 15 everywhere for now; this clash is a content question for John (see Ages across the series). |
| 小月, 安安 | 小月 exists only in the U6 listening script; 安安 only in a U6 model answer. Never draw either. |
| The U6 schoolmate | The boy who asks "你是哪里人" at the sports carnival is a day-school schoolmate, not a Chinese-school classmate. He is friendly and curious, never hostile. |

## Ages across the series

**John's ruling (19 Dec 2026).** The recurring cast ages about one year per book. Faces, hair and signature colours never change; height, proportions and clothes mature with the reader (Book 1 about five heads tall, Book 4 about seven). Each book has its own reference sheets, derived from Book 1's: attach Book 1's sheet for the same person and ask for "the same person, N years older". **Where a book's text states an age, the text wins**, even where that breaks the one-year step (Book 4's 15 is the text's). This sheet is Book 4's: every person is Book 1's sheet seven years on (`../book1/CHARACTERS.md`), and 明明 stays 15 as the U5 课文 says.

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

| id | Name | Age in Book 4 | Background | Signature look |
|---|---|---|---|---|
| `mingming` | 明明 Míngming · Mingming | 15 (U5 课文) | Born in Australia; family from Guangdong (U6 课文); dad Chinese, mum Australian (Book 1 U2) | Mustard yellow #D9A520 · navy #22325A · green backpack #3E8E4F |
| `xiaohong` | 小红 Xiǎohóng · Xiaohong | 15 (same class as Mingming) | Born in Beijing, came to Australia at seven (U6 课文) | Brick red #B5332E · white · denim |
| `wang_laoshi` | 王老师 Wáng lǎoshī · Ms Wang | About fifty (design decision; early forties in Book 1) | Not stated; Chinese-Australian (Book 1 design decision) | Jade green #3E9B7A · cream · charcoal |
| `mm_baba` | 明明的爸爸 · Mingming's dad | Late forties | Chinese, family from Guangdong | Navy polo · beige |
| `mm_mama` | 明明的妈妈 · Mingming's mum | Late forties | Australian; has a shop (U5 课文) | Coral pink #F08A7E · denim |
| `mm_gege` | 明明的哥哥 · Mingming's older brother | About 19 | Same as Mingming | Grey · black |
| `mm_didi` | 小明 Xiǎomíng · Mingming's little brother | About 10 | Same as Mingming | Orange #F39237 · green |
| `xh_mama` | 小红的妈妈 · Xiaohong's mum | Late forties | Chinese; owns a bakery (U5 extension) | Rose pink #E8A0B4 · cream apron |
| `classmate_a` | 同学（甲）· Classmate A | About 14 | Chinese heritage | Grey · red stripe · round glasses |
| `classmate_c` | 同学（丙）· Classmate C | About 15 | South Asian heritage | Orange |
| `classmate_d` | 同学（丁）· Classmate D | About 14 | Anglo-Australian | Lilac · red-blonde curls |
| `schoolmate` | 运动会上的同学 · the sports-carnival schoolmate | About 15 | Not stated (light olive skin, design decision) | Blue house polo |

## Main characters

### 明明 (Míngming) — Mingming · id `mingming`

- **Role:** Book 4's main voice: he speaks in the U1 and U3 dialogues, writes the U2 article, the U5 application letter, the U6 essay and the U8 speech, and is the cover child.
- **Age:** 15: 我叫明明，今年十五岁 (U5 课文, a letter dated 十二月十九日, so summer).
- **Background:** 我在这里出生，我家从广东来 (U6 课文). From Book 1: dad Chinese, mum Australian. His Chinese is not as good as Xiaohong's (U6 课文, U8 课文).
- **Look (Book 1 grown up):** Light warm-tan skin, short straight dark-brown hair with the same small tuft at the crown, dark-brown eyes, now tall and lanky, a friendly open face with a more thoughtful look.
- **Clothes:** Saturday and casual: mustard-yellow T-shirt under an open navy zip hoodie, dark jeans, white sneakers, the same well-worn green backpack. Summer: mustard-yellow T-shirt and navy shorts. Day school: plain uniform (white shirt, navy V-neck jumper, grey trousers). Sports carnival: green house polo and navy shorts.
- **Colours:** Mustard yellow #D9A520 · navy #22325A · backpack green #3E8E4F
- **Facts from the text:**
  - Likes drawing, computers and animals; does not yet know which will be his future (U1 课文). His half-year goal: draw twenty animals and pick the best ten (U1 课文).
  - Wants to make animation; draws one picture every day and tells himself a story in Chinese as he draws (U8 课文).
  - Saw a news item on his phone on a Monday morning and showed Xiaohong (U2 课文).
  - First thought the rubbish at the gate was the government's job; ends saying 我看见了，就有了责任 (U3 课文).
  - Applies for a weekend job at a bookshop; has helped in his mum's shop; played football for a year (U5 课文).
  - Was asked 你是哪里人 at the school sports carnival and could not answer (U6 课文).
  - Translated for his grandmother in hospital when she visited from China; gave a three-minute speech at a school competition (U8 课文). Xiaohong teaches him characters; he teaches her ball games (U8 课文).
- **Never draw:** glasses; long hair; a flag or anything that labels his nationality; his drawings with any writing on them; the count of his drawings (U1 true/false).
- **Appears in:** <!--appears:mingming-->`ref_b4_mingming`, `ref_b4_mingming_family`, `b4_cover`, `b4_u01_opener`, `b4_u01_text_scene`, `b4_u02_opener`, `b4_u02_text_scene`, `b4_u03_opener`, `b4_u03_text_scene`, `b4_u05_opener`, `b4_u05_text_scene`, `b4_u06_opener`, `b4_u06_text_scene`, `b4_u07_opener`, `b4_u08_opener`, `b4_u08_text_scene`<!--/appears-->

**Descriptor (paste into every prompt that shows this character):**

<!--desc:mingming:base-->
```text
Mingming, a 15-year-old Australian boy of mixed Chinese (Cantonese) and Anglo-Australian heritage, light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, dark-brown eyes, tall and lanky, friendly open face with a thoughtful look, wearing a mustard-yellow crew-neck T-shirt under an open navy zip hoodie, dark-blue jeans and white sneakers, with a well-worn green backpack
```
<!--/desc-->

**Summer variant (U5 课文, U6 opener and any summer scene):**

<!--desc:mingming:summer-->
```text
Mingming, a 15-year-old Australian boy of mixed Chinese (Cantonese) and Anglo-Australian heritage, light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, dark-brown eyes, tall and lanky, friendly open face with a thoughtful look, wearing a mustard-yellow T-shirt, navy shorts and white sneakers (summer, no hoodie)
```
<!--/desc-->

**Day-school uniform variant (U2, U5 opener, U8):**

<!--desc:mingming:uniform-->
```text
Mingming, a 15-year-old Australian boy of mixed Chinese (Cantonese) and Anglo-Australian heritage, light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, dark-brown eyes, tall and lanky, friendly open face with a thoughtful look, wearing a plain day-school uniform: white short-sleeved shirt, navy V-neck jumper, grey trousers and black school shoes (no crest, no badge)
```
<!--/desc-->

**Sports-carnival variant (U6 课文):**

<!--desc:mingming:sports-->
```text
Mingming, a 15-year-old Australian boy of mixed Chinese (Cantonese) and Anglo-Australian heritage, light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, dark-brown eyes, tall and lanky, friendly open face with a thoughtful look, wearing a plain green sports-house polo shirt, navy sports shorts and running shoes (no number bib, no logo)
```
<!--/desc-->

### 小红 (Xiǎohóng) — Xiaohong · id `xiaohong`

- **Role:** Mingming's classmate and friend; speaker in the U1 and U3 dialogues, the U1 speaking model, and the one who asks the right question in U2.
- **Age:** 15, in the same class as Mingming (design decision: the U5 activity line 今年十三岁 is a role-play line).
- **Background:** 她在北京出生，七岁来到这里 (U6 课文); in China her relatives call her the one from Australia, here people call her the one from China. Book 1: 我是中国人，我也学中文.
- **Look (Book 1 grown up):** Light-golden skin, long straight black hair to the middle of her back (Book 1 U4: 又长又黑), now tied in a low ponytail, the same small red clip above her left ear, dark-brown eyes, round face with a calm, confident smile; slim and athletic (she runs, U1 课文); a little shorter than Mingming.
- **Clothes:** Brick-red zip-up jacket over a white T-shirt, dark jeans, white running shoes. Summer: red short-sleeved top, denim shorts. Day school: plain uniform (white shirt, navy V-neck jumper, navy trousers).
- **Colours:** Brick red #B5332E · white · denim #4F6D8F
- **Facts from the text:**
  - Her three favourite things: reading, running, teaching small children; wants to be a teacher like Ms Wang; her mum says teachers work hard and are not always well paid (U1 课文).
  - Goal: teach her little brother to read a Chinese book, twice a week, fifteen minutes a time (U1 课文, U1 speaking model).
  - Asks Mingming which station broadcast the news and who wrote it (U2 课文).
  - Argues that everyone has a duty to take their rubbish with them; proposes groups of four clearing the gate for ten minutes (U3 课文).
  - Went back to China last year, to Xi'an, and saw the Terracotta Army (U4 课文).
  - Her Chinese is better than Mingming's; she teaches him characters (U6, U8 课文).
  - Her mum owns a bakery on the narrator's street (U5 extension).
- **Never draw:** short hair; her presenting news at a desk or with a microphone (U2 listening answer); her little brother (his age and dream come only from the U1 listening script); a flag or anything labelling her nationality.
- **Appears in:** <!--appears:xiaohong-->`ref_b4_xiaohong`, `b4_u01_opener`, `b4_u01_text_scene`, `b4_u02_opener`, `b4_u02_text_scene`, `b4_u03_opener`, `b4_u03_text_scene`, `b4_u05_opener`, `b4_u07_opener`, `b4_u08_opener`<!--/appears-->

**Descriptor (paste into every prompt that shows this character):**

<!--desc:xiaohong:base-->
```text
Xiaohong, a 15-year-old Chinese-Australian girl born in Beijing, light-golden skin, long straight black hair to the middle of her back tied in a low ponytail, one small red hair clip above her left ear, dark-brown eyes, round face with a calm, confident smile, slim and athletic (a runner), a little shorter than Mingming, wearing a brick-red zip-up jacket over a white T-shirt, dark jeans and white running shoes
```
<!--/desc-->

**Summer variant:**

<!--desc:xiaohong:summer-->
```text
Xiaohong, a 15-year-old Chinese-Australian girl born in Beijing, light-golden skin, long straight black hair to the middle of her back tied in a low ponytail, one small red hair clip above her left ear, dark-brown eyes, round face with a calm, confident smile, slim and athletic, wearing a red short-sleeved top, denim shorts and white running shoes (summer)
```
<!--/desc-->

**Day-school uniform variant (U2, U5 opener, U8):**

<!--desc:xiaohong:uniform-->
```text
Xiaohong, a 15-year-old Chinese-Australian girl born in Beijing, light-golden skin, long straight black hair to the middle of her back tied in a low ponytail, one small red hair clip above her left ear, dark-brown eyes, round face with a calm, confident smile, slim and athletic, wearing a plain day-school uniform: white short-sleeved shirt, navy V-neck jumper, navy school trousers and black school shoes (no crest, no badge)
```
<!--/desc-->

## Teacher

### 王老师 (Wáng lǎoshī) — Ms Wang · id `wang_laoshi`

- **Role:** The class's Chinese teacher; leads every 课文 discussion; her own story is the U1 extension reading.
- **Age:** About fifty (design decision: early forties in Book 1, seven or eight years on).
- **Background:** Not stated. Drawn as a Chinese-Australian woman (Book 1 design decision, kept).
- **Look:** Light-golden skin, the same chin-length straight black bob with a side parting, now with a few silver strands; warm, steady smile; small pearl stud earrings. No glasses (as Book 1).
- **Clothes:** Jade-green cardigan over a cream blouse, charcoal trousers, flat black shoes, lanyard with a blank card. At home: jade-green knitted jumper, no lanyard.
- **Colours:** Jade green #3E9B7A · cream #F4EBDC · charcoal #3C3C3C
- **Facts from the text:**
  - Woman (她); teaches the Saturday Chinese class (every 课文).
  - At eight she wanted most to be a painter; her mother bought her a big stack of drawing paper every year; she drew trees, birds and the road outside her house (U1 extension).
  - Studied Chinese at university; worked in a restaurant and a bookshop and taught children drawing; became a teacher at thirty; still keeps a big album of her drawings (U1 extension).
  - Sets rules for discussion and pins the class's sentence on the door (U3 课文).
- **Never draw:** glasses; writing on a board, sheet or her lanyard card.
- **Appears in:** <!--appears:wang_laoshi-->`ref_b4_wang_laoshi`, `b4_u01_text_scene`, `b4_u01_ext_reading`, `b4_u03_text_scene`, `b4_u08_opener`<!--/appears-->

**Descriptor (paste into every prompt that shows this character):**

<!--desc:wang_laoshi:base-->
```text
Ms Wang, the class's Chinese teacher, a Chinese-Australian woman of about fifty, light-golden skin, chin-length straight black bob with a side parting and a few silver strands, warm, steady smile, small pearl stud earrings, wearing a jade-green cardigan over a cream blouse, charcoal trousers and flat black shoes, with a lanyard holding a blank card
```
<!--/desc-->

**At-home variant (U1 extension):**

<!--desc:wang_laoshi:home-->
```text
Ms Wang, a Chinese-Australian woman of about fifty, light-golden skin, chin-length straight black bob with a side parting and a few silver strands, warm, steady smile, small pearl stud earrings, wearing a soft jade-green knitted jumper and charcoal trousers, at home (no lanyard)
```
<!--/desc-->

## Mingming's family

Drawn together only in the U6 opener (a summer picnic). Ages are Book 1's plus seven years.

### 明明的爸爸 — Mingming's dad · id `mm_baba`

- **Facts:** Chinese (Book 1 U2 课文); the family comes from Guangdong (U6 课文).
- **Look:** Book 1's look, older: light-golden skin, short neat black hair greying at the temples, rectangular dark-framed glasses, clean-shaven, tall and slim; navy polo, beige chinos.
- **Appears in:** <!--appears:mm_baba-->`ref_b4_mingming_family`, `b4_u06_opener`<!--/appears-->

<!--desc:mm_baba:base-->
```text
Mingming's dad, a Chinese-Australian man in his late forties whose family comes from Guangdong, light-golden skin, short neat black hair greying at the temples, rectangular dark-framed glasses, clean-shaven, tall and slim, wearing a navy polo shirt and beige chinos
```
<!--/desc-->

### 明明的妈妈 — Mingming's mum · id `mm_mama`

- **Facts:** Australian, speaks Chinese (Book 1 U2 课文); has a shop where Mingming often helped (U5 课文: 以前我常常在妈妈的店里帮忙). What the shop sells is not stated: do not show it.
- **Look:** Book 1's look, older: fair skin with light freckles, wavy light-brown hair with a little grey in a low ponytail, grey-green eyes; coral-pink linen top, jeans, thin gold necklace.
- **Appears in:** <!--appears:mm_mama-->`ref_b4_mingming_family`, `b4_u06_opener`<!--/appears-->

<!--desc:mm_mama:base-->
```text
Mingming's mum, an Anglo-Australian woman in her late forties, fair skin with light freckles, shoulder-length wavy light-brown hair with a little grey, worn in a low loose ponytail, grey-green eyes, warm smile, wearing a coral-pink short-sleeved linen top, blue jeans and a thin gold necklace
```
<!--/desc-->

### 明明的哥哥 — Mingming's older brother · id `mm_gege`

- **Facts:** Book 1 only (a student, about 12 then). Not named in Book 4.
- **Look:** About 19, half a head taller than Mingming, slightly wavy dark-brown hair; grey T-shirt, black shorts.
- **Appears in:** <!--appears:mm_gege-->`ref_b4_mingming_family`, `b4_u06_opener`<!--/appears-->

<!--desc:mm_gege:base-->
```text
Mingming's older brother, a 19-year-old young man of mixed Chinese and Anglo-Australian heritage, light warm-tan skin, slightly wavy dark-brown hair, half a head taller than Mingming, a short neat beard line, wearing a plain grey T-shirt and black shorts (summer)
```
<!--/desc-->

### 小明 (Xiǎomíng) — Mingming's little brother · id `mm_didi`

- **Facts:** Book 1 (about 3 then). Not mentioned in Book 4's texts; drawn only as part of the family picnic.
- **Look:** About 10, round cheeks, straight dark-brown hair with a fringe; orange T-shirt, green shorts (his Book 1 colours).
- **Appears in:** <!--appears:mm_didi-->`ref_b4_mingming_family`, `b4_u06_opener`<!--/appears-->

<!--desc:mm_didi:base-->
```text
Xiaoming, Mingming's little brother, a 10-year-old boy of mixed Chinese and Anglo-Australian heritage, light warm-tan skin, round cheeks, soft straight dark-brown hair with a fringe, wearing a plain orange T-shirt and green shorts
```
<!--/desc-->

## Xiaohong's family

### 小红的妈妈 — Xiaohong's mum · id `xh_mama`

- **Facts:** 老板是小红的妈妈: she owns the bakery where the U5 narrator gets a first job; she asks three interview questions and, when the narrator gives too much change, says only 再来一次 (U5 extension). In U1 she tells Xiaohong that teachers work hard and are not always well paid (U1 课文).
- **Look:** Book 1's look, older: light-golden skin, black hair in a low bun with a few grey strands, gentle smile; rose-pink blouse, black trousers, plain cream baker's apron.
- **Never draw:** writing on the apron or shop; Xiaohong in the bakery (she is not in the reading).
- **Appears in:** <!--appears:xh_mama-->`ref_b4_supporting`, `b4_u05_ext_reading`<!--/appears-->

<!--desc:xh_mama:base-->
```text
Xiaohong's mum, a Chinese woman in her late forties, light-golden skin, black hair in a low bun with a few grey strands, gentle smile, wearing a soft rose-pink blouse and black trousers under a plain cream baker's apron (no writing on it)
```
<!--/desc-->

Not pictured in Book 4: 小红's dad, her older sister 小文, her little brother (about 10; his age and dream are listening facts), her grandparents.

## Classmates

Book 1's background classmates, seven years on. None is named in Book 4; they fill the class in U3, U7 and U8. 

### 同学（甲）— Classmate A · id `classmate_a`

- **Look:** Chinese heritage, about 14, short black hair, round black-framed glasses (as Book 1), grey jumper with a thin red stripe.
- **Appears in:** <!--appears:classmate_a-->`ref_b4_supporting`, `b4_u03_text_scene`, `b4_u08_opener`<!--/appears-->

<!--desc:classmate_a:base-->
```text
a 14-year-old classmate boy of Chinese heritage, light-golden skin, short black hair, round black-framed glasses, wearing a grey crew-neck jumper with a thin red stripe across the chest and blue jeans
```
<!--/desc-->

Day-school uniform variant (U8 opener):

<!--desc:classmate_a:uniform-->
```text
a 14-year-old boy of Chinese heritage, light-golden skin, short black hair, round black-framed glasses, wearing a plain day-school uniform: white short-sleeved shirt, navy V-neck jumper and grey trousers
```
<!--/desc-->

### 同学（丙）— Classmate C · id `classmate_c`

- **Look:** South Asian heritage, about 15, short curly black hair, orange polo (as Book 1). Plays guitar in the U7 opener.
- **Appears in:** <!--appears:classmate_c-->`ref_b4_supporting`, `b4_u07_opener`<!--/appears-->

<!--desc:classmate_c:base-->
```text
a 15-year-old classmate boy of South Asian heritage, warm brown skin, short curly black hair, wearing an orange polo shirt and khaki trousers
```
<!--/desc-->

### 同学（丁）— Classmate D · id `classmate_d`

- **Look:** Anglo-Australian, about 14, fair skin, freckles, red-blonde curly hair in a high ponytail, lilac jumper (as Book 1).
- **Appears in:** <!--appears:classmate_d-->`ref_b4_supporting`, `b4_u03_text_scene`, `b4_u07_opener`, `b4_u08_opener`<!--/appears-->

<!--desc:classmate_d:base-->
```text
a 14-year-old classmate girl of Anglo-Australian heritage, fair skin, freckles, red-blonde curly hair in a high ponytail, wearing a lilac jumper and jeans
```
<!--/desc-->

Day-school uniform variant (U8 opener):

<!--desc:classmate_d:uniform-->
```text
a 14-year-old girl of Anglo-Australian heritage, fair skin, freckles, red-blonde curly hair in a high ponytail, wearing a plain day-school uniform: white short-sleeved shirt, navy V-neck jumper and navy school trousers
```
<!--/desc-->

### 运动会上的同学 — the sports-carnival schoolmate · id `schoolmate`

- **Facts:** 旁边一个同学问我：“你是哪里人？” … “我是说，你本来是哪里人？” (U6 课文). Background not stated.
- **Look (design decision):** About 15, light olive skin, short wavy brown hair, easy-going face; blue house polo (a different house from Mingming's green).
- **Never draw:** hostility, mockery, anyone laughing at Mingming.
- **Appears in:** <!--appears:schoolmate-->`ref_b4_supporting`, `b4_u06_text_scene`<!--/appears-->

<!--desc:schoolmate:base-->
```text
a 15-year-old schoolmate boy with light olive skin, short wavy brown hair and an easy-going face, wearing a plain blue sports-house polo shirt, navy sports shorts and running shoes (no number bib, no logo)
```
<!--/desc-->

## People in the pictures who are not recurring

Drawn fresh in each picture, with no fixed descriptor: the naming family (U1 culture), the families of the U2 culture and extension pictures, the Shanghai volunteer and resident (U3 culture), the food-bank visitors (U3 extension), the careers-day adults (U5 opener), the bakery customer (U5 extension), the grandmothers whose hands appear in U4 and U7, the Song scholar on Mount Lu (U2 recite), the Tang brothers (U6 recite), the Tang Chang'an crowd (U4 课文), the Ming examination candidates (U5 culture), the 1850s gold-seekers (U6 culture), the teahouse storyteller and audience (U8 culture). Historical people wear their own period's dress, accurately and with dignity (manifest `decisions`).

## Reference sheets

Generate these first (batch A); they are not printed. Attach the matching Book 1 sheet as well, so each face is Book 1's face grown seven years older.

| id | Characters | Book 1 sheet to attach |
|---|---|---|
| `ref_b4_mingming` | mingming (casual, summer, uniform, sports) | `ref_mingming` |
| `ref_b4_xiaohong` | xiaohong (casual, summer, uniform) | `ref_xiaohong` |
| `ref_b4_wang_laoshi` | wang_laoshi (school, home) | `ref_wang_laoshi` |
| `ref_b4_mingming_family` | mm_baba, mm_mama, mm_gege, mingming, mm_didi | `ref_mingming_family` |
| `ref_b4_supporting` | xh_mama, classmate_a, classmate_c, classmate_d, schoolmate | `ref_xiaohong_family`, `ref_classmates` |
