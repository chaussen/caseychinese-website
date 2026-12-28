# CFCS QA — Round 3 close-out questionnaire

Round 3, Batches 1–9 (all four books, D1–D4, D6, D7, plus the D5/D8 notes filed along the way). 319 findings in total.

| Part | What it is | Items | Your effort |
|---|---|---|---|
| 1 | Policy questions — each settles a whole class of findings | 4 | Read and answer |
| 2 | Needs your decision (mostly Chinese wording) | 103 | Read and answer |
| 3 | Fixes I will apply | 174 | Skim; answer only to object |
| 4 | Confirmations (checked, judged sound) | 26 | Skim; answer only to object |
| 5 | Already settled or merged — no answer needed | 6 | None |

**How to answer.** Write after `ANSWER:` under an item. **Blank = the recommendation is applied.** `A` = apply the recommendation. `B` = keep the book as it is. Anything else you write is taken as your wording or instruction and applied as written. Every item is keyed by its id, so answer in place and return this one file.

**What happens next.** I apply everything in one pass across all four books, run validate.py, regenerate the back matter and reference pack, write a Ledger v2.4 entry for every finding (your answer or blank recorded against it), apply LEDGER-0317, and upload the books, ledger and findings to the project. Any new Chinese I write in that pass to carry out a blank or `A` answer is listed at the end of the close-out note for your spot-check; it is not held back waiting for it.

---
## Part 1 · Policy questions

### P1 · Close Round 3 without separate D5/D8/D9 batches

Batches 10 (D5 recurring figures, D8 load and streams) and 11 (D9 front and back matter) were not run. Batches 1–9 filed D5/D8 notes where they met them, and the back matter is regenerated from the books in the close-out pass anyway.

**Recommendation (A):** close Round 3 now; D5/D8/D9 open Round 4 as their own batches, run against the corrected books.

ANSWER:

### P2 · Band 4 tasks that sit below the cohort

Covers R3-B07-D3-001, R3-B07-D3-002, R3-B08-D3-001, R3-B08-D3-002.

Every Band 4 unit (U1–U8) still has (a) a radical hunt in the review `find_task` and again in Stream L day-2 homework — U8's is the find-the-口 task LEDGER-0197 removed from the exercises but not from these two places; (b) item 1 word-level listen-and-point from six printed words; (c) item 2 word-to-English matching. LEDGER-0257/0305/0306 already ruled radical work unsuitable at Band 4, so (a) is a leftover of that ruling. (b) and (c) are new.

**Recommendation (A):**
- (a) Replace both radical tasks in all eight units with text tasks, one template: review → 在课文里找出三个说“……”的词语，用它们说一句话。; day 2 → 读课文一遍，用三句话写出课文的大意。 Drop 讠 扌 辶 竹 礻 忄 from s_support where they served only these tasks.
- (b) Item 1 → sentence-level listening: 老师读一句课文里的话，改了一个词，你找出来。 (four sentences a unit, keyed).
- (c) Item 2 stays — gloss matching is still how Band 4 vocabulary gets checked — but pairs move from single words to collocations (e.g. 承担＿＿ → 责任).

Write `B` to change (a) only, or say which of (a)(b)(c) you want.

ANSWER: (a) is good. however the question language is not idiomatic.

### P3 · Recurring mechanical classes — fix every instance, and add build checks

Several defects recur in every batch: pinyin word-division drift (the same word split in one place, joined in another), missing `answer_note` on write_sentence/translate/reorder items with more than one right answer, choose prompts without the one-use rule, and English left behind when the Chinese was fixed ("keep a festival", "football", "moon calendar"). The findings in Part 3 name the instances reviewers found; they are not exhaustive.

**Recommendation (A):** fix every instance series-wide, not only the named locators, and add four checks to validate.py so none can recur: one spelling per word across the series (GB/T 16159), `answer_note` required on every open-answer item, one-use/reuse rule required on every choose prompt, and a banned-English list (keep+festival, football for 足球, moon calendar).

ANSWER:

### P4 · Saturday morning is Chinese school — everywhere

Covers R3-B09-D4-010, R3-B04-D6-002, R3-B08-D6-002, R3-B03-D2-005.

LEDGER-0009 fixed the Chinese school as Saturday morning, and B2U1, B2U2, B4U1, B4U3 say so. Elsewhere Saturday morning is also running with Dad (B2U4 ¶6), weekday-school soccer and the sports carnival (B2U4 踢 card and items), a shopping trip (B2U6 ¶0), an afternoon library class (B3U1 reading), and in B4U5 明明 takes a Saturday–Sunday job and 王老师 holds interviews on a Sunday.

**Recommendation (A):** Saturday morning = Chinese school in every book. Move the rest: B2U4 soccer and carnival → 星期五 (Victorian carnivals are weekday events); B2U4 running → 星期天早上; B2U6 shopping → 星期六下午; B3U1 reading → 每个星期六上午; B4U5 → ¶4 下一个星期六，王老师在教室里做了一次面试…, and 明明 argues 我星期天有时间，星期六下午上完中文课也可以去 (ad stays Saturday–Sunday, LEDGER-0287 stands).

ANSWER: recommendation is good. "做了一次面试" is too low for book 4. "进行了". also 面试 indicates job interview, not class conversation interview

---
## Part 2 · Needs your decision

Grouped by book and unit. Each gives the text as it stands, the problem, and my recommendation (A).

### Batch 1

#### R3-B01-D3-001 · observation · D3

**Where:** B1U1 › characters_core › cards[3] › example_sentence

**Text:** 他是老师，我是学生。

**Problem:** The only teacher the book has introduced is 王老师, ruled female; the 是 card's teacher is 他, and 他 is an extension character the core stream has not met.

**Why it matters:** Not a contradiction — the sentence is generic — but a core-stream child reads a core card containing a character only the extension teaches, in a unit whose text uses 她 for the teacher.


**Recommendation (A):** 她是老师，我是学生。 — or leave.

ANSWER:

#### R3-B01-D3-002 · minor · D3

**Where:** B1U2 › text › paragraphs_zh[4]

**Text:** 他们也住在这里。

**Problem:** 这里 has no place to point to. The text opened with 这是我的家, so 住在这里 reads as “live in this house” — but the family is 五口人 without them, and in the next paragraph 我们要回家了 and grandpa says goodbye.

**Why it matters:** LEDGER-0299 rules the grandparents live in Melbourne in Band 1; that ruling is about the fact. This is about the word: read straight, ¶4 and ¶5 contradict each other and the head-count. Same wording recurs in activity › say_model and speaking › model (signed off at LEDGER-0311 as to fact).


**R3-B02-D3-013 (B1U8 › text › paragraphs_zh[0]):** 这里 has no referent, and here it is worse than at B1U2: the narrator has just said the family went to the grandparents' house, so 这里 points at the house he has arrived at rather than at Melbourne.  
*Recommendation there:* …都到爷爷奶奶家过年。他们也住在澳大利亚。 (澳大利亚 is a B1U2 vocabulary row) — or simply drop the second clause, which the 课文 does not need.

**Recommendation (A):** 他们也住在澳大利亚。 in all three places (澳大利亚 is a vocabulary row in this unit).

ANSWER:

#### R3-B01-D3-003 · minor · D3

**Where:** B1U2 › exercises › items[4] › stem_zh

**Text:** 大的男的是＿＿。

**Problem:** 大的男的 / 小的女的 is not something a Chinese speaker says; 大 here has to mean “older than me”, which the stem never anchors.

**Why it matters:** Frequency lookup is silent (pair unattested, both words too rare as tokens to judge). Judged by reading: the culture block's own 大的是哥哥、姐姐 works because 哥哥 is in the sentence; the stem strips that anchor.


**Recommendation (A):** 比我大的男孩子 is outside the palette; within it: 哥哥、弟弟里，大的是＿＿，小的是＿＿。姐姐、妹妹里，大的是＿＿，小的是＿＿。

ANSWER: i wouldn't even say 哥哥、弟弟里 or 姐姐、妹妹里. this exercise need revise

#### R3-B01-D3-004 · minor · D3

**Where:** B1U2 › characters_core › cards[6] › example_sentence

**Text:** 一个家有几口人？你家呢？

**Problem:** “How many people are in a family?” is not a question anyone asks; the sentence exists to put 口 after 几.

**Why it matters:** 一个家有几口人 has no answer. The card for 几 already carries 你家有几口人？, so this one can say something.


**Recommendation (A):** 我家有五口人。你家呢？

ANSWER:

#### R3-B01-D3-005 · major · D3

**Where:** B1U3 › text › paragraphs_zh[2]

**Text:** 我有十个卡片。

**Problem:** The unit teaches 个 as the measure word for cards in its core text, reorder item, read-answer key, write-sentence key, take-home and the whole extension reading — and 张 in its own activity steps, say_model, speaking model and the 八 card. The book contradicts itself, and the core side is the wrong one.

**Why it matters:** 卡片 takes 张. Frequency lookup: [num]张+卡片 18 spoken / 20 translated / 4 original, against [num]个+卡片 1 / 1 / 0 — despite 个 being ~36× more frequent than 张. Affected: text ¶2; exercises items[6] options+answer, [8], [10], [12]; take_home read_write day 5; extension › reading (all), after_tasks, writing_task + scaffold; activity steps[1–2] and minimum mix both. 张 is already in the unit (say_model, 八 card) so the palette is not the obstacle it looks like — but check s_support.


**R3-B02-D7-002 (B1U6 › activity › steps[2]):** Evidence bearing on the open B1U3 measure-word question rather than a defect here: the series uses 张 with 卡片 in this activity step, as it does in the B1U3 activity, say_model and 八 card, while B1U3's core text and exercise keys use 个.  
*Recommendation there:* None here. If 张 is ruled for B1U3, this unit already agrees with it.

**Recommendation (A):** 张 throughout; add 张 to s_support or the recognise row if the validator asks. If 个 is kept deliberately as a Band 1 simplification, record that in the ledger and make the activity and speaking model match it — one or the other.

ANSWER:

#### R3-B01-D3-007 · minor · D3

**Where:** B1U3 › culture › body_zh

**Text:** 一只手就会数到十：一、二、三、四、五，一个一个出来

**Problem:** 会 for what a hand can do should be 能; and 一个一个出来 has no subject — what comes out is 手指.

**Why it matters:** 会 is learned ability of a person; the sentence's subject is 一只手. body_en has “five fingers come out one at a time”.


**Recommendation (A):** 中国人数数，用一只手就能数到十：一、二、三、四、五，手指一个一个出来… (指 glossed if needed).

ANSWER:

#### R3-B01-D3-008 · minor · D3

**Where:** B1U4 › characters_core › cards[2] › example_sentence

**Text:** 两只眼睛是两只目。

**Problem:** 目 is a bound form in modern Chinese; nobody counts 两只目. The card's first clause already does the job.

**Why it matters:** LEDGER-0212 accepted cards[2] and cards[6] as designed (目 and 足 as written-register characters) — not reopened. This is narrower: the second clause models a usage that does not exist. 只+目: 0 across all poles.


**Recommendation (A):** “目”就是眼睛。我有两只眼睛。

ANSWER: (A), but note this is MAJOR issue, not MINOR

#### R3-B01-D3-009 · minor · D3

**Where:** B1U4 › recite › follow_along[0]

**Text:** 读“头”的时候，用手到头上；读“手”的时候，两只手出来。

**Problem:** The action verbs are missing. 用手到头上 and 两只手出来 are not Chinese; same gap at activity › steps[1] (你们就用两只手) and take_home listen_speak day 2 (读的时候用手).

**Why it matters:** Palette-driven: 摸, 放, 举 are outside B1U4. But follow_along and activity steps carry an English line beside them, so a supported verb is cheap.


**Recommendation (A):** 读“头”的时候，把手放在头上；读“手”的时候，把两只手举起来。 Steps[1]: 老师说“手”，你们就举起两只手。 Add 举/放 to s_support.

ANSWER: (A), but note this is MAJOR issue, not MINOR

#### R3-B01-D3-012 · minor · D3

**Where:** B1U4 › extension › cards[1] › example_sentence

**Text:** 我的手上也有毛，不长。

**Problem:** Exists to use 毛; an odd thing for a child to say about themselves, and the ordinary word for it is 汗毛.

**Why it matters:** The etymology line on the same card already has the natural sentence (小猫小狗身上都是毛).


**Recommendation (A):** 小狗身上都是毛。 (狗/猫 via s_support) — or accept.

ANSWER: (A), but note this is MAJOR issue, not MINOR

#### R3-B01-D7-001 · observation · D7

**Where:** B1U3 › culture › body_zh

**Text:** 红色是最好的颜色。

**Problem:** “Red is the best colour” is a child's paraphrase of 吉利/喜庆; body_en says “the colour of good fortune”. Under v1.3 a culture block should use the word and gloss it.

**Why it matters:** LEDGER-0211 accepted this body_zh as designed in Round 1. New evidence: the v1.3 culture relaxation and its `glossed` list are already in use in this very block (办丧事, 信封), so the constraint that produced 最好的 no longer applies. Lookup silent (吉利 too rare in corpus).


**Recommendation (A):** 红色是最吉利的颜色。 + glossed: 吉利 jílì lucky, auspicious.

ANSWER:

### Batch 2

#### R3-B02-D1-002 · minor · D1

**Where:** B1U8 › text › paragraphs_zh

**Text:** 龙

**Problem:** 龙 is a core Write character of the unit and appears nowhere in the unit's 课文. A Stream S child writes it having met it only in the culture list, the exercise options and the Stream L extension reading 《学校里的舞龙》.

**Why it matters:** Located by count across the unit, confirmed by reading all seven 课文 paragraphs. The other six core characters (春、节、年、红、火、乐) are all in the 课文. The anchor 春 does anchor the unit, but 龙 is carried by the exercises rather than the text, which is the parking-lot pattern D1 asks about.


**Recommendation (A):** One clause in ¶5 or ¶6, e.g. 妈妈说：“明天学校有舞龙。” — 舞龙 is already a core vocabulary row, so nothing new enters the palette. (Avoid putting a fixed zodiac year into the 课文: LEDGER-0056 ruled the year must stay a sample.)

ANSWER:

#### R3-B02-D2-008 · observation · D2

**Where:** B1U8 › exercises › items[6]

**Text:** 按课文排一排，说成一句话。 / 红包 · 给 · 我 · 爷爷 · 一个

**Problem:** The prompt anchors the order to the 课文, but the sentence it anchors to is not in the 课文: ¶4 reads 爷爷给我们红包 — plural, no 一个. The tiles match the 红 card's example sentence instead, and 我给爷爷一个红包 remains grammatical.

**Why it matters:** LEDGER-0057 ruled this locator and the fix was exactly this prompt, so it is raised as an observation. New evidence the ruling did not consider: a child who follows the instruction and checks the 课文 does not find the sentence, and the tile 一个 is what tells them the anchor is elsewhere.


**Recommendation (A):** Either point the prompt at the card (按“红”字的句子排一排) or bring the 课文 into line: ¶4 爷爷给我们红包 → 爷爷给我一个红包 (it is 明明's own voice, so the singular is natural).

ANSWER: bring the 课文 into line

#### R3-B02-D3-001 · minor · D3

**Where:** B1U5 › characters_core › cards[2] › example_sentence

**Text:** 小猫爱吃鱼，一条鱼，它一口吃了。

**Problem:** The card drops the 就 that the 课文 has in the same sentence, and 一口吃了 without it does not stand on its own.

**Why it matters:** 课文 ¶2 reads 一条鱼，它一口就吃了 and the translate item quotes that version. The card is the only place the clause appears without 就, which reads as an editing slip rather than a variant.


**Recommendation (A):** 小猫爱吃鱼，一条鱼，它一口就吃了。

ANSWER:

#### R3-B02-D3-003 · minor · D3

**Where:** B1U5 › culture › body_zh

**Text:** 一年一个动物，十二年一个大圈

**Problem:** 十二年一个大圈 is a child's paraphrase of 十二年一轮; the culture block is exactly where v1.3 now says to use the real word and gloss it.

**Why it matters:** Palette-driven simplification of the D3 register kind. The same block already reaches outside the palette for 十二生肖, 属 and 国宝 and glosses them in terms, so the constraint that produced 大圈 no longer binds.


**Recommendation (A):** 一年一个动物，十二年一轮。 + a gloss row 一轮 yì lún one full cycle.

ANSWER: (A), but note this is MAJOR issue, not MINOR

#### R3-B02-D3-004 · minor · D3

**Where:** B1U6 › text › paragraphs_zh[5]

**Text:** 妈妈说：“不谢，你们多吃一点……”

**Problem:** 不谢 is the reply the unit models to 谢谢. The ordinary spoken answers are 不用谢 and 不客气; bare 不谢 is clipped and reads as written or regional.

**Why it matters:** This is the politeness exchange the unit is built to teach — 谢谢 is a must-know word and the i_can statement names it — so the modelled answer carries weight beyond the sentence it sits in.


**Recommendation (A):** 妈妈说：“不用谢，你们多吃一点……” (用 is taught at B1U7 but is already in the Band 1 instruction lexicon, so check s_support before applying), or 不客气 with a gloss.

ANSWER:

#### R3-B02-D3-005 · minor · D3

**Where:** B1U6 › characters_core › cards[3] › example_sentence

**Text:** 水果里有水，吃了不会很饿。

**Problem:** The sentence exists to get 水 twice into one line, and the claim it makes — eat fruit and you will not be very hungry — is not something a child would say or a parent would tell them.

**Why it matters:** The card's own compounds (水果, 喝水, 口水) give better material, and the 课文 already has 妈妈给我们水果：一人一个大苹果.


**Recommendation (A):** 水果里有水，很好吃。 — or 我喝水，也吃水果。

ANSWER:我喝水，也吃水果。

#### R3-B02-D3-006 · minor · D3

**Where:** B1U6 › extension › cards[1] › compounds[2]

**Text:** 水蛋

**Problem:** 水蛋 is a southern/Cantonese-influenced term for steamed egg custard. The Putonghua word is 鸡蛋羹, and the series is Putonghua-only by settled decision.

**Why it matters:** The card's other two compounds (鸡蛋, 蛋花) are standard and both are already carried by the unit. This one teaches a regional word under a standard-language book.


**Recommendation (A):** Replace with 蛋花汤 or 鸡蛋羹, or drop the row — 鸡蛋 and 蛋花 already cover the character.

ANSWER: 鸡蛋羹 (note this character is difficult)

#### R3-B02-D3-007 · minor · D3

**Where:** B1U7 › characters_core › cards[6] › etymology › zh

**Text:** 你也可以用手看一看。

**Problem:** 用手看一看 is not Chinese — the hand does not do the looking. The action verb is missing, exactly as in the B1U4 follow_along case (R3-B01-D3-009).

**Why it matters:** The line means 'try the gesture': put your hand above your eyes and look. 放 is outside this unit's palette, but the card carries an English line beside it and s_support exists for precisely this. Carry-forward class 6.


**Recommendation (A):** 你也可以把手放在眼上，看一看。 Add 放 to B1U7 s_support if the validator asks.

ANSWER:你也可以把手放在眼睛上

#### R3-B02-D3-009 · minor · D3

**Where:** B1U7 › text › paragraphs_zh[5]

**Text:** 明明说：“下一课，我们还上中文课。”

**Problem:** 下一课 is the next lesson in the book. For the next time the class meets, Chinese says 下次上课 or 下个星期 — and at a Saturday school it would almost certainly be the latter.

**Why it matters:** The sentence is the unit's closing line and the 课文's only forward reference, so it is the model a child copies. 还上中文课 is fine; the time phrase is the problem.


**Recommendation (A):** 明明说：“下个星期，我们还上中文课。” — 星期 is a Band 2 recognise character, so 下次上课 may be the in-palette route. Either way this is a wording call.

ANSWER: it's a bit weird if the chinese class is a regular timetable item and we say "我们还上中文课"

#### R3-B02-D3-012 · minor · D3

**Where:** B1U8 › text › paragraphs_zh[3]

**Text:** 我说：“爷爷您好，新年快乐！”

**Problem:** 您好 is a formal first-meeting greeting. At the family table on New Year's Eve a child says 爷爷，新年好 or 爷爷，过年好 — the unit's own culture block has the word for it (拜年).

**Why it matters:** The line recurs in the speaking model and is promoted to an i_can statement (我会说…“爷爷您好”), so it is taught as the polite form rather than used once. 您 is the unit's recognise character and 您好 a must-know word; the teaching point survives if the greeting is the right one.


**Recommendation (A):** 我说：“爷爷，新年好！” in 课文 ¶4 and the speaking model; i_can statement 2 to 我会说“新年好”，也会用“您”跟爷爷说话. Keep 您好 in the vocabulary row.

ANSWER:

#### R3-B02-D6-001 · minor · D6

**Where:** B1U5 › culture › body_zh, B1U6 › culture › body_zh, B1U7 › culture › body_zh

**Text:** 在中国，上课以前……

**Problem:** Three consecutive culture blocks are written entirely from inside China with no Australian reference or contrast: the zodiac and the panda (U5), 南方/北方 rice and noodles (U6), the Chinese classroom's 起立 ritual and 田字格 (U7). B1U8's block is the model — it names the Victorian summer and the start of the school year.

**Why it matters:** D6 asks whether the passage is written for a student in Australia, and Calibration D sets the benchmark: surface the difference in the text itself rather than leave it to the teacher. Each of these three has an obvious local hook — Australian children's own animals and pets, what the family eats here, what a Victorian classroom does when a teacher walks in. LEDGER-0055 raised this class at B1U7 and John's ruling answered a different point (站好 → 起立), so the class itself has not been disposed of.


**Recommendation (A):** One closing sentence per block, on B1U8's pattern. U7 is the easiest: 在澳大利亚，老师来了，我们不用起立。

ANSWER:

#### R3-B02-D6-002 · minor · D6

**Where:** B1U5 › vocabulary › rows, B1U5 › culture › body_zh

**Text:** 鼠、牛、虎、兔、龙、蛇、马、羊、猴、鸡、狗、猪

**Problem:** The animals unit contains no Australian animal at all. Twenty-two animals are taught or named across the vocabulary, the culture block, the 课文 and the extension reading, and every one of them is a farm animal, a pet or a Chinese cultural animal; the first 袋鼠 in the series appears in Band 2.

**Why it matters:** The take-home sends the child outside to look for 鸟、狗、猫、虫子, which in Victoria is where the contrast would land on its own. This is the D6 viewpoint test rather than a factual error: nothing here is untrue for a Melbourne child, but the unit is written as though the animals around them were the same ones.


**Recommendation (A):** One or two rows and a clause in the culture block — 袋鼠 and 考拉 are the obvious pair, and the 大熊猫 sentence is the natural place: 中国有大熊猫，澳大利亚有考拉。

ANSWER:

### Batch 3

#### R3-B03-D1-003 · observation · D1

**Where:** B2U4 › characters_core › anchor

**Text:** 球

**Problem:** The anchor is 球, but the unit's title (活动和运动), 课文 title (我们都爱动) and closing line (天天动一动) all turn on 动. Half of the unit's activities (跑, 跳, 游泳, 唱歌, 画画) are not ball games.

**Why it matters:** Raised as an observation, not a fix: LEDGER-0222 confirmed the B2U4 card set as designed. The anchor field, however, is not the card set, and nothing in the ledger records why 球 rather than 动 anchors the unit.


**Recommendation (A):** Consider 动 as anchor; no card changes needed.

ANSWER:

#### R3-B03-D2-009 · observation · D2

**Where:** B2U2 › exercises › items[8] › questions_zh[0], B2U2 › exercises › items[8] › questions_zh[1]

**Text:** 明明在哪个班？ / 谁教明明中文？

**Problem:** Both questions name 明明, but B2U2's 课文 never names its narrator (¶0 opens 星期六早上，我去中文学校上课). The identification is available only in the speaking model, and the activity say_model puts the same 我在三班 in 小红's mouth.

**Why it matters:** LEDGER-0073 ruled this locator: the questions were recast into the third person. New evidence the ruling did not consider: the recast introduced a name that the text these questions test never states. Same class as R3-B02-D2-002 (B1U6). Carry-forward class 2.


**Recommendation (A):** Add 我叫明明。 to the start of ¶0, as B2U1, U3 and U4 do.

ANSWER:

#### R3-B03-D2-010 · observation · D2

**Where:** B2U2 › exercises › items[10] › stem_zh[0], B2U2 › exercises › items[10] › stem_zh[4]

**Text:** 老师＿＿，我们听。 / 王老师说：“＿＿一遍。”

**Problem:** The one-use rule added under LEDGER-0072 does not make the item determinate. Stem [4] accepts 说 as well as 读 (说一遍 is ordinary classroom Chinese), so the swapped assignment (读 in [0], 说 in [4]) is also correct.

**Why it matters:** LEDGER-0072 ruled stem_zh[0]. New evidence: the fix assumed stem [4] takes only 读. The culture block of the same unit models 老师读一行，学生就跟着读一行, which supports 读 in [0].


**Recommendation (A):** Anchor the prompt (按课文选一选; ¶4 and ¶5 give the key), or change [4] to 王老师说：“＿＿课文，读一遍。”

ANSWER:

#### R3-B03-D3-010 · minor · D3

**Where:** B2U2 › activity › steps[3] › zh

**Text:** 二十张卡片放在一起，放在教室门的左边。

**Problem:** The cards are 放 (set down) beside the door; the English says “pin them up”. Chinese needs 贴 for putting cards up on a wall.

**Why it matters:** This is the collocation John restored in B1U8 under LEDGER-0059 (贴春联). Activity steps are not in the exempt register. Carry-forward class 6.


**Recommendation (A):** 把二十张卡片贴在教室门的左边。 (贴 glossed if outside the palette.)

ANSWER:

#### R3-B03-D3-013 · minor · D3

**Where:** B2U1 › activity › steps[2] › zh, B2U1 › i_can › statements[0] › zh

**Text:** 在每一个圈下面写上时候：几点几分。

**Problem:** 时候 is used where 时间 is meant. 时候 is a moment or an occasion, not clock time, so 写上时候 does not ask the child to write the time. i_can[0] (一天里的时候) and the culture body (说时候的名字, 十二个大时候) use the same substitution.

**Why it matters:** Palette-driven simplification, D3 type 1: 间 is outside the palette. The culture body_zh is ruled (LEDGER-0070), so it is noted here only. The activity and i_can lines are students' own sentences.


**Recommendation (A):** Steps[2] → 写上几点几分。 i_can[0] → 我会说一天里的五个时段 or 我会说：早上、上午、中午、下午、晚上。 Culture: 时间 glossed.

ANSWER: 写上几点几分。(don't say "在每一个圈下面写上时候". proper way is 在圈里填上时间). 我会说：早上、上午、中午、下午、晚上

#### R3-B03-D3-014 · minor · D3

**Where:** B2U1 › characters_core › cards[5] › compounds[2] › pinyin, B2U1 › characters_core › cards[6] › compounds[2] › pinyin, B2U1 › extension › reading › paragraphs_pinyin[6]

**Text:** yì diǎn — one o'clock / Xiàwǔ yì diǎn

**Problem:** 一 in clock time is spelled with the sandhi tone (yì diǎn, yì fēn). Numbers read as numerals in times and dates normally keep yī: 一点 as one o'clock is yī diǎn, and yì diǎn is “a little”. The card compound carries both senses under one spelling.

**Why it matters:** Tone sandhi is reserved to John. The card sets the two readings side by side, so a child learns one pinyin for both.


**Recommendation (A):** Split the compound: 一点 yìdiǎn “a little” and 一点（钟） yī diǎn “one o'clock”. Extension ¶6 → Xiàwǔ yī diǎn. 一分 → yī fēn.

ANSWER: this is a variant of pronunciation for oral convenience. same thing happens to 七，八，不. the usual rule is to keep their intonation while orally differentiating them. if you can find any native chinese books with other ways, let me know.  

#### R3-B03-D3-015 · minor · D3

**Where:** B2U1 › characters_core › cards[7] › example_sentence › zh

**Text:** 我们一起起床，一起吃早饭。

**Problem:** The sentence exists to put 起 into it twice. Getting up together is not something a family says of itself, and it leaves open who 我们 is.

**Why it matters:** Forced pattern (D3). The card's other two compounds (一起, 起来) give a natural option.


**Recommendation (A):** 我六点半起床，然后和妈妈一起吃早饭。

ANSWER:

#### R3-B03-D3-016 · minor · D3

**Where:** B2U2 › characters_core › cards[3] › etymology › zh

**Text:** 所以“老”是年大的意思。

**Problem:** 年大 is not Chinese for old in age; the word is 年纪大.

**Why it matters:** Palette-driven truncation: 纪 is outside the palette. Etymology prose is printed with pinyin support, so the full word costs nothing.


**Recommendation (A):** 所以“老”是年纪大的意思。

ANSWER:

#### R3-B03-D3-017 · minor · D3

**Where:** B2U3 › characters_core › cards[7] › etymology › zh, B2U3 › extension › cards[2] › etymology › zh

**Text:** “禾”，是地里的米 / 收米的那个季节

**Problem:** 禾 is glossed as 地里的米 (rice in the field) and the harvest as 收米. 米 is husked grain, not the crop, and 收米 is not how Chinese names the harvest.

**Why it matters:** Palette-driven paraphrase, D3 type 1. The culture body (农人…收米, LEDGER-0079/0081 ruled) carries the same wording and is noted here only.


**Recommendation (A):** 禾 → 地里长的庄稼（稻子、麦子）. 收米 → 收庄稼 / 收粮食 (glossed).

ANSWER:

#### R3-B03-D3-018 · minor · D3

**Where:** B2U4 › characters_core › cards[4] › compounds[1], B2U4 › characters_core › cards[4] › example_sentence › zh, B2U4 › vocabulary › rows[25], B2U4 › exercises › items[4] › stem_zh[0]

**Text:** 游水 — to swim (in open water)

**Problem:** 游水 is taught as a core word with an invented distinction (“in open water”), and a core exercise is built on it. 游水 is the southern and Cantonese everyday word; the Putonghua word is 游泳.

**Why it matters:** The series is Putonghua-only by settled decision (compare R3-B02-D3-006, 水蛋). No dictionary gives 游水 the open-water sense.


**Recommendation (A):** Drop 游水 as a core row. Card example → 夏天太热了，我们去游泳。 Item 4 stem[0] → 夏天我们去＿＿泳。 (the bank already has 游).

ANSWER:

#### R3-B03-D3-019 · minor · D3

**Where:** B2U4 › extension › cards[2] › compounds[1], B2U4 › extension › cards[2] › example_sentence › zh, B2U4 › activity › steps[3] › zh

**Text:** 一个歌 / 这个歌我会唱

**Problem:** The card teaches 一个歌 as a compound, and the activity says 唱一个歌. The standard measure word for a song is 首, which the children already use in every recite follow_along (这首诗).

**Why it matters:** One noun, one classifier. This is the one place in the batch where a card teaches the colloquial 个 as the model. Carry-forward class 3.


**Recommendation (A):** 一首歌 yì shǒu gē. 这首歌我会唱。 唱一首歌。

ANSWER:

#### R3-B03-D3-020 · minor · D3

**Where:** B2U4 › recite › follow_along[2] › zh

**Text:** 要看得远，就要走得高。

**Problem:** The saying is 站得高，看得远; 走得高 is not the collocation.

**Why it matters:** The line glosses 更上一层楼, and children will carry the saying out of the unit.


**Recommendation (A):** 要看得远，就要站得高。

ANSWER:

#### R3-B03-D3-021 · minor · D3

**Where:** B2U3 › extension › reading › paragraphs_zh[2]

**Text:** 下了雪，我们就在外面画一个人

**Problem:** The obvious snow activity is making a snowman, 堆雪人; 画一个人 describes drawing a figure.

**Why it matters:** Palette-driven, D3 type 1. The description that follows (两只手，一个大头) is a snowman.


**Recommendation (A):** 下了雪，我们就在外面堆雪人：两只手，一个大头。 (堆 and 雪人 glossed.)

ANSWER:

#### R3-B03-D3-023 · minor · D3

**Where:** B2U4 › extension › reading › paragraphs_zh[2]

**Text:** 我在一队，小红也在一队。

**Problem:** The sentence is ambiguous and the pinyin picks the wrong reading. yí duì reads as “a team”, which makes the sentence empty. Read as Team One, 一 keeps yī. The intended sense — 小红 and I were in the same team — is expressed by neither.

**Why it matters:** Parallels 三班 in B2U2. Tone sandhi is reserved to John.


**Recommendation (A):** 我和小红在同一个队。

ANSWER:

#### R3-B03-D3-024 · minor · D3

**Where:** B2U3 › characters_core › cards[0] › compounds[2], B2U3 › vocabulary › rows[10]

**Text:** 冷气 — cool air; air conditioning

**Problem:** “Air conditioning” for 冷气 is Hong Kong and Taiwan usage. In Putonghua air conditioning is 空调, and 冷气 is cold air.

**Why it matters:** The series is Putonghua-only by settled decision.


**Recommendation (A):** Gloss → cold air; cool air.

ANSWER:

#### R3-B03-D3-025 · observation · D3

**Where:** B2U4 › culture › body_zh

**Text:** 一起动手动脚 / 听着音

**Problem:** Two wording problems in the 广播体操 sentence. 动手动脚 is an idiom meaning to paw at someone or to start a fight, not to exercise one's limbs. 听着音 is not a phrase: it should be 听着音乐 or 听着广播.

**Why it matters:** LEDGER-0089 ruled this locator (the Australian side was added), so this is raised as an observation. New evidence the ruling did not consider: the dictionary sense of 动手动脚 (《现代汉语词典》: 指打架或轻佻地乱摸乱碰). Were the locator not ruled, this would be major — a pejorative idiom taught as a neutral description in a text read aloud at home. 天下 (glossed “the whole world”) in the same block is also a literary stand-in for 世界.


**Recommendation (A):** …听着广播，一二三四，一起动动手、动动脚… · 天下 → 世界 (glossed).

ANSWER:

#### R3-B03-D3-027 · observation · D3

**Where:** B2U2 › text › paragraphs_zh[6]

**Text:** 我不会写的字，我就请老师看一看。老师说：“这个字，你写对了！”

**Problem:** The 课文 has the teacher checking the child's attempt. The speaking model, the 字 card example and i_can[3] all model the other request, 请老师教我. The unit teaches two scripts for the same moment, and only the 课文's version ends with the child having written the character.

**Why it matters:** LEDGER-0221 confirmed ¶6 as designed; its finding text is blank, so what was considered is unknown. New evidence: the divergence from the speaking model and i_can. Low confidence that this is a defect.


**Recommendation (A):** Either align the speaking model and i_can to ¶6, or ¶6 → …我就请老师教我。老师写一遍，我跟着写一遍。

ANSWER:

#### R3-B03-D6-001 · minor · D6

**Where:** B2U3 › text › paragraphs_zh[2], B2U3 › text › paragraphs_zh[4], B2U3 › speaking › model › zh

**Text:** 春天…风也不大 / 秋天的风大

**Problem:** The unit's description of 这里 inverts Melbourne's seasons. Melbourne's spring is its windiest and most changeable season; autumn is its calmest and most settled.

**Why it matters:** D6: the text claims to describe the reader's own climate (这里的四季). ¶7 (天气怎么样，谁也不知道) gets Melbourne exactly right, which makes the inversion stand out. Summer spent indoors reading (¶3) is also an odd picture of an Australian child's summer, but true on heatwave days.


**Recommendation (A):** ¶2 → 春天风很大，天气一天一个样。 ¶4 → 秋天风不大，天很蓝… Speaking model to match.

ANSWER:

#### R3-B03-D6-002 · observation · D6

**Where:** B2U3 › characters_core › cards[5] › example_sentence › zh, B2U3 › extension › reading › paragraphs_zh[7]

**Text:** 中国的冬天下大雪，这里不下。 / 我很想看一看下大雪的冬天。

**Problem:** Both halves generalise. Much of southern China never sees snow, and Victoria has alpine snowfields (Mt Buller, Falls Creek) that many families visit. A Victorian child who has been to the snow reads the extension's closing wish as untrue of them.

**Why it matters:** Recorded as an observation (D6/D7 stereotyping in both directions). Item 4 stem[1] (中国的冬天下大＿＿) rests on the same claim.


**Recommendation (A):** 北京的冬天常常下大雪，墨尔本不下雪。 — optionally a line on 雪山.

ANSWER:

#### R3-B03-D6-003 · observation · D6

**Where:** B2U1 › text › paragraphs_zh[4]

**Text:** 老师说：“同学们，早上好！”

**Problem:** Since A6, the weekday school in ¶3–¶6 is the child's ordinary Australian school, but the teacher greets the class with the Chinese classroom formula 同学们，早上好.

**Why it matters:** Possibly a leftover of the earlier framing, like the speaking-model pinyin (R3-B03-D3-001). Reported speech rendered in Chinese is defensible, so this is an observation only.


**Recommendation (A):** Keep it, or → 老师说：“Good morning, everyone!” and add a line contrasting it with 王老师's Saturday greeting.

ANSWER:

#### R3-B03-D7-003 · observation · D7

**Where:** B2U3 › culture › body_zh

**Text:** 同一个节气，两个天气 / 从前的中国人分的不是四个

**Problem:** Three imprecisions. The closing line presents Chinese New Year as a 节气, but 春节 is a festival, not a solar term. The block frames the 二十四节气 as 从前, but they are on every Chinese calendar today (UNESCO list, 2016). And 大雪 is glossed as the days with the most snow; it marks snowfall getting heavier, and the heaviest usually comes later (小寒/大寒).

**Why it matters:** LEDGER-0079/0081 ruled this locator, so these are raised as observations. New evidence: factual points the rulings did not address. The English has already dodged the first (“One set of 节气, two kinds of weather”).


**Recommendation (A):** …同一个节日，两个天气。 · 中国人到今天还用二十四节气。 · “大雪”的时候，雪开始下得多了。

ANSWER: not everywhere in china uses 二十四节气. add some conditions

### Batch 4

#### R3-B04-D3-008 · minor · D3

**Where:** B2U5 › recite › follow_along[0] › zh

**Text:** 手可以画出两个山

**Problem:** 山 takes 座; 两个山 is not the measure word. The recite follow-along is spoken aloud by every child.

**Why it matters:** One noun, one classifier (carry-forward class 3). The unit's own 山 card etymology avoids the issue (三个山头).


**Recommendation (A):** …手可以画出两座山。

ANSWER:

#### R3-B04-D3-009 · minor · D3

**Where:** B2U5 › recite › follow_along[2] › zh

**Text:** 李白看到的是山和大水。

**Problem:** 大水 means a flood. What 李白 saw was a great river (楚江).

**Why it matters:** The poem is about the Yangtze cutting through 天门山, and 河 is a core word in this unit.


**Recommendation (A):** 李白看到的是山和大河。

ANSWER: better 大/高山和大河. balance of phrases with identical word length

#### R3-B04-D3-010 · minor · D3

**Where:** B2U5 › characters_core › cards[7] › example_sentence › zh

**Text:** 这个市不大，可是很好看。

**Problem:** 这个市 is administrative usage; in everyday Chinese a child says 这个城市.

**Why it matters:** The card for 市 needed a sentence with 市 on its own and borrowed the bureaucratic register to get one.


**Recommendation (A):** 市里有一个大公园。 / 市中心的楼很高。

ANSWER:

#### R3-B04-D3-011 · minor · D3

**Where:** B2U5 › extension › cards[1] › compounds[2]

**Text:** 公车 — a bus

**Problem:** 公车 for a bus is Taiwan and Hong Kong usage; in the mainland it more often means a government car. The Putonghua word is 公交车 or 公共汽车.

**Why it matters:** The series is Putonghua-only by settled decision (compare R3-B03-D3-018, 游水).


**Recommendation (A):** Replace with 公家 or 公共, or gloss 公交车 “a bus” instead.

ANSWER:

#### R3-B04-D3-012 · minor · D3

**Where:** B2U5 › characters_core › cards[4] › etymology › zh, B2U5 › extension › cards[3] › etymology › zh, B2U5 › extension › radical_corner › explain_zh

**Text:** 水都一直走 / 走在地上的大水

**Problem:** Water “walks” (走) throughout the unit's etymology prose where Chinese says 流. The same unit's poem teaches 碧水东流.

**Why it matters:** Palette-driven paraphrase (D3 type 1). Etymology prose is printed with pinyin support, and 流 is in front of the child in the recite block. The ruled culture body_zh has the same substitution (黄河从西边走到东边) and is noted here only.


**Recommendation (A):** 水都一直流 / 流在地上的大水. Culture: 黄河从西边流到东边.

ANSWER: culture is fine, but the text is still no good. 水一直流 / 在地上流的水.

#### R3-B04-D3-013 · minor · D3

**Where:** B2U6 › text › paragraphs_zh[8]

**Text:** 小红说：“谢谢你！以后我给你。”

**Problem:** Paying a loan back is 还 (huán), not 给. 以后我给你 reads as “I'll give you (something) later”.

**Why it matters:** The line is the child's model for borrowing money from a friend; the right verb matters.


**Recommendation (A):** 以后我还你。 (还 huán, noted as the second reading of 还.)

ANSWER:

#### R3-B04-D3-014 · minor · D3

**Where:** B2U6 › extension › reading › paragraphs_zh[3], B2U6 › extension › reading › paragraphs_zh[5], B2U6 › extension › reading › paragraphs_zh[7], B2U6 › extension › reading › paragraphs_zh[8]

**Text:** 再要一个星期 / 我最要的东西

**Problem:** Two wording problems and one logic gap in 《小红的小红包》:
- ¶3's 再要一个星期 should be 再过一个星期.
- ¶7 and ¶8's 最要的 should be 最想要的.
- ¶4–¶5: 小红 goes from 18.50 to 22 in a week by not buying things. Not spending does not add money, and the text never says where the 3.50 came from.

**Why it matters:** The first two are natural Chinese questions. The arithmetic gap matters because after_task[1] asks the child to track it.


**Recommendation (A):** ¶3 → 再过一个星期. ¶7/¶8 → 最想要的. ¶4 → 这个星期，妈妈给她的钱，她都放在小包里，不买吃的，也不买玩的。

ANSWER:

#### R3-B04-D3-016 · minor · D3

**Where:** B2U7 › text › paragraphs_zh[9], B2U7 › speaking › model › zh

**Text:** 大家一起动，船就走得很快。

**Problem:** The action verb is missing: dragon-boat crews 划 (paddle). 大家一起动 says only that everyone moves.

**Why it matters:** Carry-forward class 6. 赛龙舟 is the unit's must-know activity, and the one verb it needs is absent.


**Recommendation (A):** 大家一起划，船就走得很快。 (划 glossed or added to s_support.)

ANSWER:

#### R3-B04-D3-017 · minor · D3

**Where:** B2U7 › extension › cards[3] › compounds[2], B2U7 › extension › cards[3] › example_sentence › zh

**Text:** 看到月亮，他就思家。

**Problem:** 思家 is literary; homesickness is 想家. The example sentence sounds like a poem, not a child.

**Why it matters:** The card exists to teach 思, and its compound 意思 or the poem's 秋思 would carry it naturally.


**Recommendation (A):** Example → 他很想家，看到月亮就想起中国。 Compound → 秋思 “autumn longing” (from the poem).

ANSWER:

#### R3-B04-D3-019 · minor · D3

**Where:** B2U8 › vocabulary › rows[7], B2U8 › culture › body_zh

**Text:** 发小 — a friend from early childhood

**Problem:** 发小 is Beijing dialect (《现代汉语词典》marks 发小儿 〈方〉). The culture block presents it as the general Chinese word, and it has a vocabulary row.

**Why it matters:** The series is Putonghua-only by settled decision. The term is interesting and can stay, but labelled as Beijing speech. The culture body_zh locator is ruled (LEDGER-0112), so the body wording is noted here and the fix proposed on the vocabulary row.


**Recommendation (A):** Gloss → (Beijing word) a friend from early childhood. Body → 北京人叫“发小儿”.

ANSWER:

#### R3-B04-D3-020 · minor · D3

**Where:** B2U8 › activity › steps[2] › zh

**Text:** 把班上的纸都放在一起，一张一张地读。

**Problem:** The activity is a 朋友墙 (friendship wall) and 墙 is a core vocabulary row, but no step puts the sheets on the wall. Step [2] 放 them together. 墙 is never used in the unit.

**Why it matters:** Carry-forward class 6; same collocation point as R3-B03-D3-010 (贴).


**Recommendation (A):** 把大家的纸都贴在墙上，一张一张地读。

ANSWER:

#### R3-B04-D3-021 · minor · D3

**Where:** B2U8 › extension › reading › paragraphs_zh[2]

**Text:** 他不会说这里的话。

**Problem:** 这里的话 is a paraphrase for English; 英文 is a core word from B2U2.

**Why it matters:** D3 type 1, but here the palette is not even the cause.


**Recommendation (A):** 他不会说英文。

ANSWER:

#### R3-B04-D3-023 · observation · D3

**Where:** B2U6 › culture › body_zh, B2U7 › culture › body_zh, B2U8 › culture › body_zh

**Text:** 给小的人 / 小同学手里都有一个红色的灯笼 / 中国的小同学还在读

**Problem:** Three culture blocks paraphrase “children”: 小的人 (U6), 小同学 (U7, U8). v1.3 allows the real word with a gloss (孩子, or 小朋友, a core word in U8).

**Why it matters:** All three body_zh locators are ruled (LEDGER-0099, 0104, 0112), so these are raised as observations. New evidence: 小朋友 is a U8 core vocabulary row, so no gloss is even needed there; and 小的人 is not Chinese for children. Carry-forward class 8.


**Recommendation (A):** U6 → 给孩子（晚辈）; U7 → 小朋友; U8 → 中国的小朋友.

ANSWER: (A). note this is a MAJOR defect instead of just observation. 小的人 and 小同学 are very strange expressions

#### R3-B04-D3-024 · observation · D3

**Where:** B2U8 › culture › body_zh

**Text:** 中国人说“老朋友最好” / 要“有来有回”

**Problem:** Two phrases are presented in quotation marks as sayings but are not the fixed forms. The saying about old friends is 衣不如新，人不如故 (or plainly 还是老朋友好). The give-and-return idiom is 礼尚往来, or colloquially 有来有往.

**Why it matters:** The locator is ruled (LEDGER-0112, on the Australian-reference count), so these are observations. New evidence: the quoted phrases are not attested as sayings.


**Recommendation (A):** …老朋友，见了面还是老样子，中国人说“还是老朋友好”。 · …要“有来有往”。

ANSWER:

#### R3-B04-D6-001 · major · D6

**Where:** B2U6 › text › paragraphs_zh[2], B2U6 › text › paragraphs_zh[9], B2U6 › speaking › model › zh, B2U6 › extension › cards[3] › example_sentence › zh, B2U6 › extension › reading › paragraphs_zh[2]

**Text:** 一共三十五块五角 / 六十块五角 / 十八块五角

**Problem:** The 课文 prices a Melbourne shopping trip in 角 (三十五块五角, 六十块五角), and so do the speaking model, the 角 card example and the extension reading. Australian money has no 角. The unit's own culture block says so, on John's ruling (中国的“毛”，澳洲没有).

**Why it matters:** Nothing in the 课文 moves the scene to China; the family and 小红 live in Melbourne (B2U5). So the core text teaches the child a coin their country does not have, and contradicts the culture block two pages later. LEDGER-0099 settled what the culture block says; the 课文 is a separate locator.


**Recommendation (A):** Use the Chinese-Australian spoken form: 三十五块五, 六十块五, 十八块五 (the 角 card may keep its RMB meaning with its own example, e.g. 在中国，五角就是五毛。)

ANSWER:

### Batch 5

#### R3-B05-D1-002 · observation · D1

**Where:** B3U4 › characters_core › recognise_row[5], B3U4 › vocabulary › rows[21]

**Text:** 化 · 文化

**Problem:** 化 reaches the student only inside the word 简化字 in two etymology notes (国 card, 万 card), and the core vocabulary row 文化 is used nowhere in the unit — not in the 课文, the culture block, any exercise or either model.

**Why it matters:** LEDGER-0235 confirmed B3U4 › characters_core as designed, without recording what was examined, so this is raised as an observation. New evidence: the unit is called 两个国家 and its whole 课文 is about the two cultures, yet the word 文化 itself never appears in a sentence, and 化 is only ever met as part of a technical term about scripts. Carry-forward class 5.


**Recommendation (A):** turns[13] → 有，而且不少。两个国家的文化不一样，可是两个国家的人都很爱自己的家人，也都喜欢跟朋友一起吃饭。

ANSWER:

#### R3-B05-D2-010 · minor · D2

**Where:** B3U4 › exercises › items[8] › stem_zh[0]

**Text:** 你家里的人在哪两个国家？

**Problem:** The question presupposes that every child's family is split across two countries. Many children in the class — non-heritage learners, or heritage families wholly in Australia — have no second country to name, and the stored answer frame (我家里的人在……和……) offers no way out.

**Why it matters:** Cold pass: several defensible answers, including 都在澳洲, which the frame does not allow. The review block at the head of the same unit asks the neutral version (你家里的人住在哪几个地方？). D6 viewpoint as well as D2 prompt honesty.


**Recommendation (A):** 你家里的人都住在哪儿？

ANSWER:

#### R3-B05-D3-001 · minor · D3

**Where:** B3U2 › text › turns[11], B3U2 › text › turns[10]

**Text:** 不常常。 / 吃得好，还要动得多。

**Problem:** Two lines in the dialogue: 不常常 is not the negative of 常常 — standard grammars give 不常 (or 不经常) — and 动得多 is a forced 得-complement where Chinese says 多运动 / 多动一动.

**Why it matters:** The first is a grammar point the unit itself teaches (常常 is must-know, and i_can[2] claims its use), so the child is modelled the wrong negative. The second exists to put 得 into the line.


**Recommendation (A):** turns[11] → 不常。我晚上常常坐在家里，很少出去。 turns[10] → 吃得好，还要多运动。你常常运动吗？

ANSWER: 

#### R3-B05-D3-002 · minor · D3

**Where:** B3U2 › exercises › items[4] › stem_zh[4]

**Text:** 喝很多甜的水，不喝水。

**Problem:** 甜的水 reads as sugared water, and the stem then says the person does not drink water — a surface contradiction. The 课文 says it plainly: 我不喝水，喝甜的.

**Why it matters:** The child has to reconstruct 'sweet drinks' from a phrase that does not mean that.


**Recommendation (A):** 常常喝甜的，很少喝水。（＿＿）

ANSWER:

#### R3-B05-D3-003 · minor · D3

**Where:** B3U4 › characters_core › cards[2] › example_sentence › zh, B3U4 › text › turns[7], B3U4 › speaking › model › zh

**Text:** 南方的冬天比较热，北方比较冷。

**Problem:** The 较 card says southern China's winter is 比较热, and the 课文 and speaking model say 南方比较热. The same unit's extension reading (¶2) says 南方的冬天不太冷, which is right. The card's own English says 'fairly warm', not hot.

**Why it matters:** A southern Chinese winter is mild, not hot. The unit gives the child two claims about the same thing. Carry-forward class 1 (card against extension reading inside one unit). turns[7] is not the ruled turns[9].


**Recommendation (A):** Card → 南方的冬天不太冷，北方比较冷。 turns[7] → …；南方的冬天不太冷。 Speaking model → …南方的冬天不太冷。

ANSWER:

#### R3-B05-D3-004 · minor · D3

**Where:** B3U4 › activity › steps[0], B3U4 › activity › steps[1]

**Text:** 在纸上画两条… / 在两条里写上四样东西

**Problem:** 画两条 means 'draw two lines'. The English says two columns, and step [1] then asks the child to write inside 两条, which is not something a line has.

**Why it matters:** The teacher reads this from the page to run the activity.


**Recommendation (A):** 把纸分成两边，一边写“中国”，一边写“澳洲”。 / 在两边写上四样东西：…

ANSWER:

#### R3-B05-D3-005 · minor · D3

**Where:** B3U4 › extension › reading › paragraphs_zh[1]

**Text:** 北方的雨比较少，天也比较高。

**Problem:** 天也比较高 ('the sky is higher, too') is a literary image (天高云淡) presented to a child as a fact about northern China.

**Why it matters:** A nine- or ten-year-old will read it literally. The paragraph is otherwise plain description.


**Recommendation (A):** 北方的雨比较少，天常常是蓝的。 — or drop the clause.

ANSWER:

#### R3-B05-D3-006 · minor · D3

**Where:** B3U3 › i_can › statements[0]

**Text:** 我会说八种车和路上走的东西。

**Problem:** 路上走的东西 does not cover a plane, and the whole phrase is not natural Chinese. The English (eight ways of travelling) says what is meant.

**Why it matters:** The i_can line is read by the child and ticked.


**Recommendation (A):** 我会说出八种出门的方法：坐什么、骑什么、开什么。

ANSWER: it's too low for B3. 我会说出八种出门的方法 -> 出行方式. 出门 indicates "leave", not "travel". 坐什么、骑什么 also not natural. usually 坐车，骑车，开车

#### R3-B05-D3-010 · minor · D3

**Where:** B3U3 › culture › body_zh, B3U3 › culture › terms[2]

**Text:** 城里的地铁又多又快，一张卡就可以坐

**Problem:** The Chinese metro sentence says 一张卡就可以坐, the wording John called confusing when he rewrote the Melbourne tram sentence in the same block (LEDGER-0133: 一张卡就可以坐 is confusing, should be 有票就能坐). The block's own terms list glosses 交通卡 'travel card', and the body never uses it.

**Why it matters:** The ruling was applied to the tram sentence only. Its sibling two sentences earlier kept the rejected phrase, and the term that would make it clear sits unused in terms. Carry-forward class 8 (a term left behind).


**Recommendation (A):** …城里的地铁又多又快，有一张交通卡就能坐；… body_en: 'one card gets you on' → 'one travel card gets you on'.

ANSWER:

#### R3-B05-D6-001 · major · D6

**Where:** B3U3 › text › paragraphs_zh[1], B3U3 › text › paragraphs_zh[0], B3U3 › characters_core › cards[0] › example_sentence › zh, B3U3 › speaking › model › zh, B3U4 › exercises › items[9] › stem_zh

**Text:** 去年冬天…到中国的时候是早上，天气也很冷

**Problem:** The travel 课文 is narrated by a child in Australia who says the family went to China 去年冬天, and that it was cold when they landed. An Australian winter is June–August, when China is in summer. The 旅 card (今年冬天我们一家人去中国旅行) and the speaking model (去年冬天…坐飞机去中国旅行) repeat the season word without saying whose winter it is.

**Why it matters:** Calibration D is the benchmark: B2U7 surfaces the reversal in the text itself. Here a child can take away that China is cold in July. A family travelling in Australia's long summer break (December–January) would meet China's winter, which is almost certainly what is meant. ¶0 is ruled (LEDGER-0313, on the grandparents clause) and B3U4 items[9] is ruled accept-as-designed (LEDGER-0236), so those two are listed as evidence of the same pattern; ¶1, the card and the model are unruled. The next unit (B3U4) teaches 所以中国人过春节的时候，我们这儿是夏天 — the book knows the rule and does not apply it here.


**Recommendation (A):** ¶0: 去年冬天 → 去年十二月. ¶1: …到中国的时候是早上。澳洲是夏天，中国是冬天，天气很冷，可是我一点儿也不想睡。 Card: 今年十二月我们一家人去中国旅行。 Speaking model: 去年十二月，…

ANSWER:

#### R3-B05-D6-002 · minor · D6

**Where:** B3U1 › text › turns[20]

**Text:** 路口的警察也常去，他天天都跟我们说“你好”。

**Problem:** A police officer stationed at the corner every day is a Chinese street scene (交警 at an intersection). A Melbourne suburb has no such figure.

**Why it matters:** The dialogue is set in the child's own Australian community; LEDGER-0312 fixed the addressee but not the setting. Judged by reading.


**Recommendation (A):** 附近警察局的警察也常去，他天天都跟我们说“你好”。

ANSWER:

#### R3-B05-D7-001 · major · D7

**Where:** B3U1 › text › turns[13], B3U1 › text › turns[14]

**Text:** 我爷爷也喜欢早上做运动！ / 那太好了，你可以带他来。

**Problem:** 明明 speaks of his grandfather as living locally now, and 小红 invites him to bring him to the community centre. LEDGER-0299 ruled that 明明's grandparents moved back to China between Books 1 and 3, and B3U3 ¶0 now says so (他们前年搬回中国住了). Two units apart, Band 3 contradicts itself.

**Why it matters:** The ruling added the clause at B3U3 and aligned Band 1, but did not check Band 3's own first unit. LEDGER-0299's note rules out re-casting 爷爷 as 外公 (明明's mother is Australian), so the line cannot be about a different grandfather. Filed for the D5 pass as well.


**Recommendation (A):** turns[13] → 我爷爷在中国，他也喜欢早上做运动！ turns[14] → 那他来澳洲的时候，你可以带他来。社区里还有一个大公园。

ANSWER:

### Batch 6

#### R3-B06-D3-002 · minor · D3

**Where:** B3U5 › activity › say_model › zh, B3U5 › exercises › items[11] › answer[2], B3U5 › culture › body_zh, B3U7 › extension › reading › paragraphs_zh[4], B3U7 › extension › reading › paragraphs_zh[5]

**Text:** 天上的一个星星 · 同一条星星 · 一只鱼

**Problem:** Classifiers: a star takes 颗 (变成了天上的一颗星星), not 个; 同一条星星 counts stars with 条 — the culture block means 同一条星路; and fish takes 条, not 只 (一只鱼, 那一只鱼). U7's reading also makes the fish, not the bag, bob up and down (一只鱼看见了它，在水里一上一下，跟一样吃的东西差不多).

**Why it matters:** Carry-forward class 3. The U5 say_model is the child's model story; U5 items[11] repeats it as the key. The culture body_zh locator is ruled (LEDGER-0147) on other grounds; the classifier is new evidence.


**Recommendation (A):** …变成了天上的一颗星星（颗 glossed / s_support） or …变成了天上的星星。 · 同一条星路 · 一条鱼 / 那一条鱼 · ¶4: 它在水里一上一下，跟一样吃的东西差不多。一条鱼看见了，…

ANSWER: 跟一样吃的东西差不多。does not make sense. 以为是吃的东西

#### R3-B06-D3-005 · minor · D3

**Where:** B3U8 › characters_core › cards[3] › etymology › zh, B3U8 › characters_core › cards[3] › example_sentence › zh, B3U8 › exercises › items[4] › stem_zh[4], B3U8 › characters_core › cards[7] › example_sentence › zh, B3U8 › extension › reading › paragraphs_zh[0], B3U7 › extension › cards[1] › etymology › zh, B3U6 › text › paragraphs_zh[3]

**Text:** 长的人 · 大年第一天 · 一个怪 · 水不走了 · 不能多动

**Problem:** Palette-driven paraphrases outside the culture blocks:
- 长的人 for 长辈 (拜 card, 祝 example) — reads as 'tall people'.
- 大年第一天 for 大年初一 (拜 example, items[4] stem_zh[4]).
- 一个怪 for 怪兽 (Nian reading ¶0).
- 水不走了 for 水不流了 (污 card) — carry-forward: 走 for water.
- 不能多动 (U6 ¶3) says the child is not allowed to move; the point is 动得太少.

**Why it matters:** D3 type 1. Etymology prose and the extension reading are printed with pinyin support, and s_support exists for exactly these words. The first two are the words a child needs on the day itself.


**Recommendation (A):** 长辈 · 大年初一（初 in s_support） · 一个怪兽 · 水不流了 · 人也坐得太久，动得太少。

ANSWER:

#### R3-B06-D3-006 · minor · D3

**Where:** B3U6 › recite › gloss_en, B3U6 › recite › follow_along[2], B3U6 › recite › lines[1] › pinyin

**Text:** 用久了要站起来 — it is time to come away

**Problem:** Three residues around the chant: the gloss still ends 'it is time to come away' though LEDGER-0149 changed the line to 用久了要站起来 (stand up); follow_along[2] says the last characters of lines 1, 2, 4 are 都差不多, the wording John called ambiguous for B3U5 (LEDGER-0145) — here they are not 'much the same' but identical (来, 来, 来); and line 2 is pǎo jìn lái while lines 1 and 4 are joined (liàngqǐlái, zhànqǐlái).

**Why it matters:** Sibling fields left behind by LEDGER-0149 and LEDGER-0145. gloss_signed_off is true, so this needs John.


**Recommendation (A):** gloss: '…once you have been on it a long while, it is time to stand up.' follow_along[2] → 读一读，第一、二、四句最后都是一个“来”字，你听出来了吗？ pinyin → pǎojìnlái.

ANSWER:

#### R3-B06-D3-009 · minor · D3

**Where:** B3U6 › characters_core › cards[1] › example_sentence › zh, B3U6 › extension › cards[3] › example_sentence › zh, B3U6 › text › paragraphs_zh[1]

**Text:** 能让我看到中国的奶奶 / 跟中国的奶奶聊天

**Problem:** Inside one unit the first-person 我 has a grandmother living at home (课文 ¶1: 奶奶最喜欢用手机跟中国的家人聊天) and a grandmother in China (技 card, 聊 card). A child reads 我 as the same person across the unit.

**Why it matters:** Carry-forward class 1 (cards against the 课文 inside one unit). The narrator is unnamed, so this is not a cast contradiction; it is a unit telling its own reader two things.


**Recommendation (A):** 技 → 现在的科技，能让奶奶看到中国的家人。 聊 → 奶奶常常在网上跟中国的家人聊天。

ANSWER:

#### R3-B06-D6-001 · major · D6

**Where:** B3U5 › text › turns[10], B3U5 › speaking › model › zh, B3U5 › exercises › items[10] › prompt_zh, B3U5 › exercises › items[5] › stem_zh[3], B3U5 › culture › body_zh

**Text:** 每年七月七日，天上的鸟飞过来…

**Problem:** Every mention of Qixi in B3U5 dates it 七月七日 with no lunar marker. To a child in Australia 七月七日 is 7 July. Qixi falls on the seventh day of the seventh lunar month — in August in most years. The culture block opens 每年七月七日是七夕 and the drawing task asks for 七月七日的晚上.

**Why it matters:** LEDGER-0159 dated 元宵节 on the lunar calendar in B1U8 and B3U8 because 'the lunar reference is the point'. The same precision is missing here in five places. The culture body_zh is ruled (LEDGER-0147) on other grounds; the others are not.


**Recommendation (A):** 农历七月七日 at first mention in the 课文 (turns[10]) and the culture block (农历 glossed), then 七月七日 thereafter; draw_label → 画一画七夕的晚上.

ANSWER:

#### R3-B06-D6-002 · minor · D6

**Where:** B3U8 › extension › reading › paragraphs_zh[0]

**Text:** 一年只出来一次，就在冬天最后那一天。

**Problem:** Nian comes on 除夕, the last night of the lunar year — not 'the last day of winter'. For an Australian reader, whose New Year falls in summer (the 课文 says so in its first line), 冬天 is doubly wrong.

**Why it matters:** D6 seasons and D7 fact. 除夕 falls weeks before or after the start of spring by the solar terms; the legend ties Nian to the year's end.


**Recommendation (A):** …一年只出来一次，就在一年最后的那一个晚上。

ANSWER:

#### R3-B06-D6-003 · observation · D6

**Where:** B3U7 › culture › body_zh

**Text:** 在澳洲，我家门口一般有三个垃圾桶…

**Problem:** Victoria is moving every council to a four-bin standard: a separate glass bin (purple lid) beside recycling, food-and-garden and general rubbish. The block describes glass going in the recycling bin, which is already out of date for many Victorian households and will be for all of them.

**Why it matters:** The block is ruled (LEDGER-0153). New evidence: the Victorian state household-waste standard post-dates the ruling's framing of 'three bins, with 厨余 where councils run a fourth'. Medium confidence on rollout timing; the state policy is public.


**Recommendation (A):** …一个装纸和塑料，一个装玻璃，一个装花园里的草、树枝和吃剩的东西，还有一个装别的垃圾。

ANSWER:

#### R3-B06-D7-001 · major · D7

**Where:** B3U6 › culture › body_zh

**Text:** 汉字有几万个，可是电脑上没有几万个字。

**Problem:** The Chinese says a computer does not have tens of thousands of characters. It does — standard character sets hold tens of thousands. The point being made is the keyboard (the English says so: 'a computer keyboard has nothing like that many keys').

**Why it matters:** A child is taught a false fact in the sentence that sets up the block's whole explanation.


**Recommendation (A):** 汉字有几万个，可是电脑的键盘上没有几万个键（键盘、键 glossed）。

ANSWER:

#### R3-B06-D7-002 · minor · D7

**Where:** B3U6 › culture › body_zh, B3U6 › culture › terms[0]

**Text:** 可是要电脑看得出来，你的字要写对：这一笔在前，那一笔在后

**Problem:** The block tells the child handwriting recognition needs correct stroke order. Current phone recognisers are largely order-independent; stroke order matters for neat, legible characters, not for being read by the phone. Separately, the terms list glosses 打字, which the body never uses (it says 我们打的是拼音).

**Why it matters:** The claim is a useful motivator but not true as stated. Carry-forward class 8 for the unused term. Medium confidence on the recognition point.


**Recommendation (A):** …可是你的字要写得清楚，电脑才看得出来。笔顺对了，字就好看，也写得快。 / body: 我们打字的时候，打的是拼音。

ANSWER:

#### R3-B06-D7-005 · minor · D7

**Where:** B3U8 › text › paragraphs_zh[1], B3U8 › vocabulary › rows[6], B3U8 › exercises › items[6] › stem_zh[1]

**Text:** “福”字要反过来贴，人看见了就说：“福到了！”

**Problem:** The custom is 倒贴 — 福 is hung upside down because 倒 (upside down) sounds like 到 (arrived). The text says 反过来, which does not carry the pun, so the child is told the conclusion (福到了) without the reason; after_tasks[1] then asks why.

**Why it matters:** D7 accuracy of a custom's explanation. 反过来 is glossed 'upside down' in the vocabulary row, which is closer to 倒过来.


**Recommendation (A):** “福”字要倒过来贴。“倒”跟“到”的读音一样，人看见了就说：“福到了！”（倒 dào glossed）

ANSWER:

#### R3-B06-D7-008 · observation · D7

**Where:** B3U5 › text › turns[8], B3U5 › speaking › model › zh

**Text:** 天上的王…就用手分出一条大河

**Problem:** In the best-known version the river is drawn by 王母娘娘 with a hairpin; 天上的王 dividing it 'with his hand' is a simplification the book has made.

**Why it matters:** Versions of the legend vary, so this is not a factual error; it is recorded so that a teacher who knows the hairpin version is not surprised, and so John can decide whether the book names 王母.


**Recommendation (A):** Keep, or → 天上的王母知道了，很生气，拿出头上的一根簪子一划，就分出一条大河…（王母、簪 glossed）

ANSWER:

### Batch 7

#### R3-B07-D3-003 · major · D3

**Where:** B4U1 › text › paragraphs_zh[3], B4U1 › text › paragraphs_zh[4], B4U1 › activity › say_model › zh, B4U1 › culture › body_zh, B4U1 › exercises › items[9] › stem_zh, B4U1 › exercises › items[9] › answer[1], B4U1 › extension › reading › paragraphs_zh[2], B4U1 › extension › reading › paragraphs_zh[3]

**Text:** 做一个动物的图 · 大的那个才会走到你面前来 · 自己家的小朋友 · 在别人的地方做两年事

**Problem:** Band 4 register in U1:
- 课文 ¶3 and the activity model: 做一个动物的图 for drawing animals on a computer / animation.
- 课文 ¶4: 梦想是大的，可是每天做的事是小的。小事做多了，大的那个才会走到你面前来 — child's register.
- Culture: 希望自己家的小朋友将来很有本事 — 小朋友 for 孩子 in a culture block (type 1, always wrong there).
- items[9]: the passage and key keep 在别人的地方做两年事, the phrase John called awkward in LEDGER-0164 (only the question was changed to 打工), plus 学会做真的东西 and 做一个给小朋友学中文的东西.
- Extension reading: 才真的做了老师; 现在她给我们说了很多次 (对我们说); 她就没有走 (did not give up the course).

**Why it matters:** D3 types 1 and 2. Sibling fields of LEDGER-0164. The culture block is exempt from the palette, so 孩子 and 出息 can simply be glossed.


**Recommendation (A):** ¶3 → …电脑和动物放在一起，可以用电脑画动物、做动画。 ¶4 → …梦想很大，可是每天做的都是小事。小事做多了，梦想才会一步一步走近。 culture → 意思是希望孩子将来有出息（孩子、出息 glossed）… items[9] → …先给别人打工两年，学一些真本事，再自己做一个帮孩子学中文的软件（软件 glossed）。answer[1] to match. reading → 才真正当上了老师 · 对我们说了很多次 · 她就留了下来，没有换专业。

ANSWER: 电脑和动物放在一起 does not make sense (computer and animal placed next to each other?). 小事做多了，才能一步一步靠近梦想。

#### R3-B07-D3-004 · major · D3

**Where:** B4U2 › text › paragraphs_zh[0], B4U2 › text › paragraphs_zh[1], B4U2 › text › paragraphs_zh[2], B4U2 › text › paragraphs_zh[4], B4U2 › activity › steps[1] › zh, B4U2 › extension › reading › paragraphs_zh[3], B4U2 › extension › reading › paragraphs_zh[6]

**Text:** 后面有很多人在做事 · 媒体和一个人说话的不一样 · 我们都成了他的粉丝 · 小影片

**Problem:** Band 4 register in U2, a media-literacy unit:
- ¶0: 画了一个图，一天里就有很多很多人看.
- ¶1: 后面有很多人在做事 for editors checking a story; 这就是媒体和一个人说话的不一样 is not a Chinese sentence.
- ¶2: 看的人多了，他就有钱了.
- ¶4: 我们都成了他的粉丝 — sharing a post does not make them fans; the point is that they advertised for him unpaid (软广告), which the unit never names.
- Activity: 写新闻的人 / 台上说话的人 for 记者 / 主播.
- Reading: 小影片 (Taiwan usage for 'video') for 短视频, the word a Year 10 student in Melbourne uses for exactly this.

**Why it matters:** D3 type 1 throughout. The logic fault in ¶4 is D3 accuracy as well as register.


**Recommendation (A):** ¶1 → 电视台和报纸的新闻，发出来以前有编辑一条一条地查（编辑 glossed）；网上的东西，谁都可以发。这就是媒体和个人的不同。 ¶2 → …看的人多了，他就能赚钱。 ¶4 → 我们没拿他一分钱，却都在帮他做广告。…王老师说：“这就叫软广告。” steps[1] → 两个人做记者，两个人做主播。 reading → 短视频（视频 in s_support）.

ANSWER: 发出来以前有编辑一条一条地查 -> 发布前有编辑。。。

#### R3-B07-D3-005 · major · D3

**Where:** B4U3 › vocabulary › rows[14], B4U3 › text › paragraphs_zh[1], B4U3 › text › paragraphs_zh[2], B4U3 › text › paragraphs_zh[4], B4U3 › text › after_tasks[2], B4U3 › activity › steps[3] › zh, B4U3 › exercises › items[8] › stem_zh[2], B4U3 › exercises › items[12] › prompt_zh, B4U3 › extension › writing_task › zh, B4U2 › i_can › statements[2] › zh, B4U2 › exercises › items[12] › prompt_zh

**Text:** 讨论有一个法子 · 这是讨论的第二个法子 · 讨论最后要有一个法子

**Problem:** 法子 is taught as a core vocabulary row and does duty for two different words: a rule for discussion (¶1, ¶2, after_tasks[2] — whose English already says 'rules') and a solution (¶4, activity, items[8], items[12], writing task). It also reaches U2 (i_can[2], items[12]).

**Why it matters:** D3 type 1. 法子 is colloquial and regional; the unit's own discussion needs 规则 for the first sense and 办法 for the second (办 is already in U3 s_support). 讨论最后要有一个法子 reads as 'a discussion must have a method at the end'. For the unit that teaches argument and debate to a VCE-bound cohort, the key terms should be the standard ones.


**Recommendation (A):** ¶1 → 讨论有一个规则：… ¶2 → 这是讨论的第二个规则。 ¶4 → 讨论最后要有一个办法。 after_tasks[2] → …两个规则是什么？ Everywhere else 法子 → 办法; vocabulary row 法子 → 办法 (bànfǎ, 'a way; a solution'). U2 i_can[2] → 我会用两三个方法… items[12] → …你用什么方法看它是不是真的。

ANSWER:

#### R3-B07-D3-006 · major · D3

**Where:** B4U3 › text › paragraphs_zh[0], B4U3 › text › paragraphs_zh[3], B4U3 › text › paragraphs_zh[4], B4U3 › activity › steps[0] › zh, B4U3 › activity › say_model › zh

**Text:** 他们收了钱 · 很多国家的法里都写着 · 也只能被人放回去 · 做社区的事 · 我支持这个议题

**Problem:** Further Band 4 register and word choice in U3:
- ¶0: 收了钱 for 收了税 (taxes/rates).
- ¶3: 法里 is not a word; 法律里.
- ¶4: 那些垃圾是被人扔在地上的，也只能被人放回去 — litter is picked up (捡起来), not put back; the sentence exists to use 被 (D3: 'sentences that exist only to use a target character').
- Activity: 做社区的事 for 社区服务 (community service), the term the item is about.
- Model: 我支持这个议题 — one supports a view or a motion, not an issue.

**Why it matters:** D3 type 1, with one naturalness fault (放回去) and one collocation fault (支持+议题).


**Recommendation (A):** ¶0 → 他们收了税，就应该… ¶3 → 很多国家的法律里都写着（律 s_support）。 ¶4 → …那些垃圾是被人扔在地上的，也只能靠人捡起来。 steps[0] → 学校应不应该让每个学生都做社区服务？ say_model → 我支持这个说法。

ANSWER:

#### R3-B07-D3-007 · major · D3

**Where:** B4U4 › text › paragraphs_zh[0], B4U4 › text › paragraphs_zh[1], B4U4 › text › paragraphs_zh[4], B4U4 › characters_core › cards[5] › etymology › zh, B4U4 › activity › steps[0] › zh, B4U4 › activity › steps[2] › zh, B4U4 › take_home › tracks[1] › days[2], B4U4 › extension › reading › paragraphs_zh[0], B4U4 › extension › reading › paragraphs_zh[1], B4U4 › exercises › items[12] › stem_zh[3], B4U4 › exercises › items[9] › answer[3]

**Text:** 一个王家的那些年 · 学那些走了的人 · 要有一点儿年纪 · 最有用的一件东西

**Problem:** Band 4 register in U4, the history unit:
- ¶0 and the 代 card: 一个朝代就是一个王家的那些年 / 一个王家换一个王家.
- ¶1: 是秦朝的皇帝的 (秦始皇的); 也是一个一个的人.
- ¶4: 学那些走了的人 — 走了 is the euphemism for 'died', so the line is ambiguous.
- Activity: 要有一点儿年纪 applies 年纪 to an object, against the unit's own row (rows[32] 'age (of a person)'); 放成一条路 for a timeline; take-home 画一条时间的路 likewise.
- Reading ¶0 and items[12]: 最有用的一件东西 / 对我们家很有用 for an heirloom (有用 = useful); ¶1 放出来 for 拿出来.
- items[9] answer[3]: 变的不只是房子，是这些东西和什么人有关 is not a sentence a teacher can mark against.

**Why it matters:** D3 types 1 and 2. None of these locators is ruled (LEDGER-0181 is ¶3, LEDGER-0183 ¶2).


**Recommendation (A):** ¶0 → 一个朝代，就是一个家族统治中国的那段时间（统治 glossed）。 ¶1 → 是秦始皇的。…他们和我们一样，也是有名有姓的人。 ¶4 → 学历史不是为了记住古人，是为了知道我们自己从哪里来。 steps[0] → 要有一些年头了。 steps[2] → 按年代排成一排。 take_home → 画一条时间线… reading → 最珍贵的一件东西 · 拿出来 · items[12] → 我觉得它对我们家很重要，因为… items[9] answer[3] → 从前故宫只属于皇帝一家，现在属于大家。

ANSWER:

#### R3-B07-D3-010 · minor · D3

**Where:** B4U3 › review › say_prompts[0] › zh, B4U3 › speaking › model › zh, B4U3 › recite › follow_along[1] › zh

**Text:** 他为什么有很多人喜欢？ · 我不同意——一个人做没有用 · 我决定先做我自己家的四个桶

**Problem:** Sentence-level faults in U3: say_prompts[0] 他为什么有很多人喜欢 is ungrammatical (为什么很多人喜欢他). The speaking model says 我不同意 and then repeats the opponent's claim (一个人做没有用), and ends 先做我自己家的四个桶, which has no verb that takes 桶. follow_along[1] asks whether 四海无闲田 means much land or little land — it means no field lies idle, so neither option is right.

**Why it matters:** D3 grammar and logic. The speaking model is the text the child memorises. The em-dash is the punctuation John rejected in LEDGER-0172.


**Recommendation (A):** say_prompts[0] → …为什么很多人喜欢他？ model → 我不同意：一个人做，作用也许不大；很多人一起做，作用就大了。这个星期，我决定先把我自己家的四个桶分好。 (en to match) follow_along[1] → “四海无闲田”是说地都种上了，还是说有地没人种？

ANSWER:

#### R3-B07-D3-014 · observation · D3

**Where:** B4U2 › culture › body_zh

**Text:** 很多人一家人坐在电视机前 · 是音译来的，来自英文的 fans，听起来像

**Problem:** Two wording faults: 很多人一家人 is a doubled subject; and the 粉丝 sentence keeps the ……来的 / 来自 + 听起来像 construction John rejected for the same word in LEDGER-0172.

**Why it matters:** Ruled locator (LEDGER-0173, 0174). New evidence: neither ruling considered these two sentences; the first is a grammar error, the second a sibling of LEDGER-0172.


**Recommendation (A):** …很多人家全家坐在电视机前… · “粉丝”是英文 fans 的音译，读音相近，写出来又正好是“粉”和“丝”两个字。

ANSWER:

#### R3-B07-D3-015 · observation · D3

**Where:** B4U4 › text › paragraphs_zh[2], B4U4 › text › after_tasks[2]

**Text:** 丝绸出去了，别的东西也进来了：吃的、用的、说话的法子。

**Problem:** 说话的法子 ('ways of speaking') is a paraphrase for what actually came in along the Silk Road — foods, goods, music, religion. after_tasks[2] then asks the child to name it.

**Why it matters:** Ruled locator (LEDGER-0183, on the silk-monopoly clause). New evidence: the ruling did not touch this clause, and it is the 法子 pattern of R3-B07-D3-005.


**Recommendation (A):** …别的东西也进来了：吃的、用的，还有音乐和宗教（宗教 glossed / s_support）。

ANSWER: for a book 4 content, 别的东西也进来了 is too informal. 还有一些事物传到了中国：。。。

#### R3-B07-D6-002 · observation · D6

**Where:** B4U3 › culture › body_zh

**Text:** 我们家门口一般是三个桶：可回收物、花园垃圾和一般垃圾；有的地方还有一个厨余桶。

**Problem:** In Victoria, food scraps go in the same lime-lid FOGO bin as garden waste, not a separate 厨余 bin, and the fourth bin now being rolled out statewide is a purple-lid glass bin. The block's Australian sentence describes neither.

**Why it matters:** Ruled locator (LEDGER-0179). New evidence: the Victorian household-waste standard, the same point R3-B06-D6-003 raised for B3U7. The U3 speaking model's 我家门口有四个桶 is then right and the culture block is the outlier.


**Recommendation (A):** 在维多利亚，很多家门口有四个桶：一个装纸和塑料，一个装玻璃，一个装花园垃圾和厨余，还有一个装一般垃圾。

ANSWER: check the fact again. i remember most areas in melbourne only have three: recycle, gardening/food, and general

#### R3-B07-D7-008 · observation · D7

**Where:** B4U4 › culture › body_zh, B4U4 › culture › body_en

**Text:** 做它们的人，是把身边的人一个一个看着做出来的。

**Problem:** Stated as fact, this is a popular hypothesis. The figures were assembled from a limited set of moulded parts and individually finished; whether each portrays a real person is unproven. The 'eight thousand people' of the next clause also counts the horses.

**Why it matters:** Ruled locator (LEDGER-0285, on 打井). New evidence: the ruling did not consider this claim.


**Recommendation (A):** 有人说，做它们的人是照着身边的人一个一个做出来的。 · 这八千多个兵，样子都不一样。

ANSWER: this is MAJOR issue, both from idiomacy and B4 level suitability perspective. 做它们的人 -> 工匠，制作兵马俑的人. note chinese does not tend to use pronouns 它们 in this way

#### R3-B07-D7-009 · observation · D7

**Where:** B4U1 › culture › body_zh, B4U1 › culture › body_en

**Text:** 在澳大利亚…只是不放在名字里

**Problem:** English naming does carry wishes — Hope, Grace, Faith, Felicity, Victor — so 'we just don't put them in the name' misreads Australia slightly. The real contrast is how routinely and deliberately Chinese families do it.

**Why it matters:** D7 'misread Australia'. Low stakes; recorded for John's judgement.


**Recommendation (A):** 在澳大利亚，有的英文名字里也有希望，比如 Hope、Grace，可是中国人给孩子起名字的时候，常常特别想好每一个字。

ANSWER:有的英文名字里也有希望 -> 有的英文名字里也寄托着希望；常常特别想好每一个字。 -> 常常要把每一个字都考虑好

### Batch 8

#### R3-B08-D3-003 · major · D3

**Where:** B4U8 › characters_core › cards[7] › example_sentence

**Text:** 他说了三分钟，声音始终没有大起来。

**Problem:** This is the line John rejected on 13 September 2026 (fixture V19 in cfcs_r1_fixture.json): 大起来 is colloquial, 始终 marks a lasting state and fights the onset marker 起来, and the line mixes registers. It is still the example sentence on the 终 card, with pinyin dà qǐlai and the English 'never once raised his voice'.

**Why it matters:** A native-speaker adjudication recorded in the D10 fixture has not reached the book. John's own repair (声音一直没有变大) drops 始终, so the card also needs a new example that uses 终.


**Recommendation (A):** 他准备了一个月，最终在演讲比赛里拿了第一名。 (pinyin zuìzhōng; en 'He prepared for a month and in the end won the speech competition.')

ANSWER:

#### R3-B08-D3-004 · major · D3

**Where:** B4U6 › text › paragraphs_zh[4], B4U6 › exercises › items[6] › stem_zh[4]

**Text:** 融合不是把一个变成另一个，是两样东西在一起，长成新的一样。

**Problem:** LEDGER-0315 ruled that 会长成新的一样 'was not Chinese' and rewrote the items[3] stem to 两种文化融合在一起，会产生一种新的文化. The same phrase is still the 课文's definition of 融合 (¶4) and a true/false stem keyed ✓.

**Why it matters:** Sibling fields left behind by a Chinese fix. ¶4 is not ruled; LEDGER-0251 covers ¶3.


**Recommendation (A):** ¶4 → “融合不是把一个变成另一个，是两样东西合在一起，产生一样新的东西。” items[6] stem_zh[4] → 王老师说，融合是两样东西合在一起，产生新的东西。

ANSWER:把一个变成另一个 -> 把一个东西变成另一个东西 chinese tend to repeat the object. 

#### R3-B08-D3-005 · major · D3

**Where:** B4U6 › exercises › items[11] › stem_en[2], B4U6 › exercises › items[11] › answer[2], B4U6 › exercises › items[6] › stem_zh[3]

**Text:** 身份不是一张纸，不用你去合格。

**Problem:** 合格 is an adjective ('up to standard'); 去合格 cannot take it as a verb. The key the student produces in translation reproduces the error, and the true/false stem restates it (身份是一张纸，要去合格).

**Why it matters:** D3 grammar. The line is from the 课文 (¶3), which is ruled accept-as-designed (LEDGER-0251). New evidence for ¶3: the ruling did not consider the verb use of 合格, and the error is now copied into a translation key. The item locators are unruled.


**Recommendation (A):** 身份不是一张证书，不需要你去考试、去及格。 (en 'Identity is not a certificate you have to pass a test for.') — or keep the image: 身份不是一张纸，不用你去考合格。

ANSWER:

#### R3-B08-D3-006 · major · D3

**Where:** B4U7 › speaking › model › zh, B4U7 › speaking › model › en

**Text:** 这就是比喻：不说自己，说雨；不说心里，说那一座城。

**Problem:** The speaking model labels 那一年的雨，下在别人的城里 a 比喻. It is not one: nothing is likened to anything. It is imagery that carries feeling (借景抒情). The unit defines 比喻 as 把一样东西说成别的东西 (¶2), and the model the child memorises contradicts that definition.

**Why it matters:** D3 accuracy of a taught literary term, in the literature unit, in the text students say aloud. The English 'That is what a comparison does' repeats the error.


**Recommendation (A):** …这就是借景说情：不说自己，说雨；不说心里，说那一座城。（借景说情 glossed or s_support） or pick a line that is a 比喻: 我的心是一间空房子（¶2's own example）.

ANSWER:

#### R3-B08-D3-007 · minor · D3

**Where:** B4U7 › text › paragraphs_zh[2], B4U7 › text › paragraphs_zh[3], B4U7 › text › paragraphs_zh[1]

**Text:** 对。这就是词——宋朝人的词也是唱的 · 读起来有走路的样子。这就是律。 · 看见地上一地的白

**Problem:** Three muddles in the lesson text on literary terms. ¶2: 小红 gives a metaphor from a song and 王老师 answers 这就是词 — which confuses 歌词 with 宋词 and does not answer what was said (it is also the dash John rejected in LEDGER-0172). ¶3: 律 is explained as 走路的样子 and prose rhythm as 读下来不会让人觉得慢, which is not what rhythm means. ¶1: 地上一地的白 doubles 地.

**Why it matters:** D3 accuracy and naturalness in the unit that teaches these terms. i_can[3] asks the child to say how poetry and prose differ on the strength of ¶3.


**Recommendation (A):** ¶2 → 王老师说：“对。歌词也是词。宋朝的词本来也是唱的：先有曲子，再照着曲子写词。” ¶3 → …因为它押韵，读起来有节奏，这就是韵律。散文不押韵，可是句子有长有短，读起来也有节奏。（节奏 glossed/s_support） ¶1 → …看见床前一片白，以为是霜。

ANSWER:

#### R3-B08-D3-008 · major · D3

**Where:** B4U5 › text › paragraphs_zh[0], B4U5 › text › paragraphs_zh[2], B4U5 › activity › steps[1] › zh, B4U5 › take_home › tracks[1] › days[2], B4U5 › exercises › items[9] › stem_zh, B4U5 › extension › reading › paragraphs_zh[2]

**Text:** 贴出了一家书店的招聘 · 这叫简历 · 要的人只有一个 · 我给的钱不对，多给了十块

**Problem:** Band 4 register and accuracy in U5:
- ¶0, activity, take-home: 招聘 used as a noun for the advertisement (写一份招聘); the word is 招聘启事 / 招聘广告.
- ¶0: 读完，全班都笑了，想去的人太多 — the laugh has no cause.
- ¶2: 王老师给每个人纸和笔，说：“这叫简历。” — a blank sheet is not a CV.
- items[9]: 要的人只有一个：会说中文和英文… reads 'they wanted only one person', then lists requirements.
- Reading ¶2: 给的钱不对，多给了十块 — at a till you 找钱 (give change); 给钱 is what the customer does.

**Why it matters:** D3 type 1 and naturalness. None of these locators is ruled (LEDGER-0187 and 0287 are ¶0's pay rate and days only).


**Recommendation (A):** ¶0 → 王老师在教室前面贴出了一家书店的招聘启事（启事 glossed）。…大家都想去。 ¶2 → “想去的人，先写一份简历。” items[9] → 学校只招一个人，要求是：会说中文和英文… reading ¶2 → 有一次我找错了钱，多找了十块。

ANSWER:

#### R3-B08-D3-015 · observation · D3

**Where:** B4U8 › culture › body_zh

**Text:** 一段话要一口气说下来。中间的那一下停，不是没有话说了，是给听的人的。

**Problem:** The block says a passage should be delivered in one breath without a break, then that the pause in the middle is for the listener. The two sentences contradict each other.

**Why it matters:** Ruled locator (LEDGER-0200, on the Australian side). New evidence: the internal contradiction, which the ruling did not consider.


**Recommendation (A):** 中国人说话讲究“一口气”：一句话要一口气说完，不能断在中间。句子和句子之间的那一下停，不是没有话说了，是留给听的人的。

ANSWER: idiomacy issue. 句子和句子之间的那一下停 -> 句子和句子之间停一下。 是留给听的人的 -> 是为了照顾听的人。

#### R3-B08-D6-001 · observation · D6

**Where:** B4U8 › text › paragraphs_zh[2], B4U8 › text › paragraphs_zh[4], B4U8 › exercises › items[3] › stem_zh[0], B4U8 › text › after_tasks[2]

**Text:** 上个月我奶奶病了，医生说的话只有我一个人明白，是我一句一句说给她听的

**Problem:** The model example of 根据 is a child interpreting for a grandmother's doctor, and the 课文 holds it up as the kind of story everyone remembers. In Victoria, health services are required to use professional interpreters (free through TIS National) and not family members, especially not children.

**Why it matters:** D6 viewpoint and D7 child-appropriateness. The story is a real experience for many heritage students and is not wrong to tell; but presented as the model it normalises something Victorian practice discourages. Recorded for John's judgement.


**Recommendation (A):** Keep the story and add one clause, e.g. …医院的翻译来以前，是我一句一句说给她听的。 — or choose a different 根据 story (a relative's shop, a school event).

ANSWER:医院的翻译来以前 -> 医院的翻译来之前 (以前 is misued in many places). 

#### R3-B08-D6-003 · observation · D6

**Where:** B4U5 › activity › say_model › zh, B4U5 › text › paragraphs_zh[1]

**Text:** 我叫小红，今年十三岁。…我觉得这份工作很适合我

**Problem:** At 13 (LEDGER-0289), 小红 and 明明 are applying for a weekend retail job. In Victoria a child under 15 needs a child employment licence and is limited in hours; a bookshop would not ordinarily hire at that age.

**Why it matters:** D6 realism. LEDGER-0289 fixed the arithmetic and left the age ladder to John; this is the concrete consequence. Medium confidence on the licence detail (Child Employment Act 2003 (Vic), as amended 2023).


**Recommendation (A):** Either let the unit's job-seekers be older siblings or a senior student (the U5 read_answer already uses a 十八岁 sister), or reframe the cast's task as a volunteer or holiday role.

ANSWER:

#### R3-B08-D7-002 · major · D7

**Where:** B4U6 › text › paragraphs_zh[2], B4U6 › characters_core › cards[12] › etymology › en, B4U6 › exercises › items[5] › stem_zh[0], B4U6 › exercises › items[6] › stem_zh[2], B4U6 › i_can › statements[0]

**Text:** ‘华侨’是人在外国、国籍还是中国的。

**Problem:** LEDGER-0191 found that the 侨 card and the 课文 defined 华侨 two ways, and applied the fix to the card only (长期定居…来读几年书就回去的，不算华侨). The 课文, a choose stem and a true/false stem still define 华侨 by nationality alone, which admits the international student John said 'is definitely NOT 华侨'. The card's English was also not updated ('Chinese people living abroad are 华侨').

**Why it matters:** Sibling fields left behind by a ruling. There is also a factual point for John. His ruling says 华侨 usually have foreign citizenship. Under PRC law (归侨侨眷权益保护法, and the 2009 State Council definition), 华侨 are Chinese citizens settled abroad, and ethnic Chinese with foreign citizenship are 外籍华人 / 华裔. The 课文's nationality clause is therefore correct; what it lacks is 定居. The fix below keeps both parts.


**Recommendation (A):** ¶2 → ‘华侨’是长期住在外国、国籍还是中国的人；来读几年书就回去的留学生，不算华侨。 items[5] stem_zh[0] → 他在外国住了二十年，可是国籍还是中国的，他是＿＿。 items[6] stem_zh[2] → “华侨”是长期住在外国的中国人。（✓） card en → '…Chinese citizens who have settled abroad are 华侨; someone abroad for a few years of study is not.'

ANSWER:

#### R3-B08-D7-007 · observation · D7

**Where:** B4U8 › culture › body_zh

**Text:** 他们在茶馆里，一个人站着，说一段很长的故事

**Problem:** Traditional 评书 is performed seated behind a small table with a 醒木 (and 苏州评弹 likewise seated); 'standing' describes some modern stages. The block's point about holding an audience stands either way.

**Why it matters:** Ruled locator (LEDGER-0200). New evidence: a factual detail the ruling did not examine. Low stakes; medium confidence.


**Recommendation (A):** …一个人坐在桌子后面，说一段很长的故事… or drop 站着.

ANSWER:

---




















































## Part 3 · Fixes I will apply unless you say otherwise

Factual, mechanical or clear-cut repairs. Blank = apply. Write `B` to keep the book as it is, or your own wording. Any Chinese these repairs add is in the close-out spot-check list.

### Batch 1

#### R3-B01-D2-003 · major
B1U2 › exercises › items[6] › stem_zh[3]  
Keyed 对 under “读课文”, but the text never says what nationality the grandparents are. Same fact is keyed again at items[7] › questions_zh[2] and used as a stem at items[3] › stem_zh[3].  
*Fix:* Add to B1U2 › text › paragraphs_zh[4]: 这是我爷爷，这是我奶奶。他们都是中国人。 — then all three items stand.

ANSWER:

#### R3-B01-D5-001 · major
B1U4 › extension › reading › paragraphs_zh[1]  
小红 says 明明's feet are very big; 明明 says in the main text 我的脚不大也不小, and items[7] › stem_zh[3] keys 明明的脚很大 as 不对.  
*Fix:* Reading ¶1: 我的手小，明明的手大。他的脚不大也不小。 — or cut the sentence.

ANSWER:

#### R3-B01-D1-001 · minor
B1U4 › characters_core › recognise_row  
Three of the eight recognise characters are never deployed to the student: 真 and 能 have core-tier vocabulary rows but occur only in etymology prose and a teacher note; 又 occurs only in its vocabulary row.  
*Fix:* One sentence each in text or reading: 我的手真大！ / 我能用左手画画。 / 小红的头发又长又黑。

ANSWER:

#### R3-B01-D2-001 · minor
B1U1 › exercises › items[8] › questions_zh[0]  
The question contains its own answer: it asks what 明明's name is.  
*Fix:* 课文里的“我”叫什么名字？ (key 他叫明明。 stands)

ANSWER:

#### R3-B01-D2-004 · minor
B1U2 › exercises › items[3] › stem_zh[0]  
Two adjacent blanks are printed as one four-underscore run; every other blank in the series is two underscores.  
*Fix:* 你家＿＿ ＿＿人？

ANSWER:

#### R3-B01-D2-005 · minor
B1U2 › exercises › items[10], B1U3 › items[10], B1U4 › items[10]  
write_sentence items about the student's own life store one sample as the key with no answer_note. B1U1 item 10 has the note; the three units after it do not.  
*Fix:* Same generic note as B1U1 item 10.

ANSWER:

#### R3-B01-D2-007 · minor
B1U3 › extension › reading › after_tasks[0]  
Two defensible answers: ten (¶1) and nine (¶4, after she gives one away).  
*Fix:* 小红现在有几个卡片？ / or ask both: 小红本来有几个？现在有几个？ (palette permitting).

ANSWER: ask both. but 有几个卡片 -> 有几张卡片

#### R3-B01-D3-006 · minor
B1U3 › culture › body_zh  
很像 with no 说出来 says the characters look alike. The next sentence gets it right for 四/死 (说出来很像), and so does the 八 card.  
*Fix:* 因为“八”和“发”说出来很像

ANSWER:

#### R3-B01-D3-010 · minor
B1U4 › text › paragraphs_pinyin[4]  
刷牙 is joined in one sentence and split in the next; across the unit 刷牙 and 洗脸 are joined while 洗手 is split.  
*Fix:* Shuāyá de shíhou; then decide 洗手 xǐshǒu vs xǐ shǒu once and apply to vocabulary, text, say_model, speaking.

ANSWER:

#### R3-B01-D3-011 · minor
B1U4 › extension › writing_task › zh  
Sentence-final 不？ is regional colloquial; the unit's own text models the standard form (你天天刷牙不刷牙？).  
*Fix:* 你是不是天天刷牙、洗手？

ANSWER:

#### R3-B01-D6-001 · minor
B1U2 › culture › body_zh  
我们 places the reader in China. Two sentences earlier the same block says 在澳大利亚…, from the reader's real position.  
*Fix:* 在中国，小孩子不叫大人的名字。 (check 孩 against the palette; else 中国人不叫大人的名字 with 小的 dropped.)

ANSWER:

#### R3-B01-D7-002 · minor
B1U4 › characters_core › cards[1] › etymology  
Tagged documented, but the stroke-by-stroke reading (three fingers, a palm line, a hook that grips) is a story about the modern shape.  
*Fix:* Either retag mnemonic, or rewrite: “手”画的是一只手，上面是五个手指，下面是手臂。

ANSWER:

#### R3-B01-D8-001 · minor
B1U1 › exercises  
Two must-know words, 请 and 我们, appear in no exercise item.  
*Fix:* Add 请 and 我们 to the item 1 listen-and-point set or the item 2 match pairs.

ANSWER:

#### R3-B01-D8-002 · minor
B1U4 › exercises  
Must-know words 身体 and 小心 appear in no exercise item.  
*Fix:* Add both to item 2's match pairs.

ANSWER:

### Batch 2

#### R3-B02-D2-001 · major
B1U5 › recite › follow_along[1]  
The poem has three colours, not two: 白毛浮绿水，红掌拨清波 gives 白, 绿 and 红.  
*Fix:* 这首诗里有几个颜色？说出来。 — or 诗里有“白”，有“红”，还有一个颜色，是哪一个？

ANSWER:

#### R3-B02-D2-002 · major
B1U6 › exercises › items[8] › questions_zh[2]  
The prompt says 读课文，回答问题, but the 课文 never names its narrator; the key 他喝水 is only reachable from the speaking-model block, which is a different block. items[7] › stem_zh[3] (小红喝水，明明喝牛奶) rests on the same unstated identification.  
*Fix:* Add 我叫明明。 to B1U6 › text › paragraphs_zh[0], as B1U5 and B1U8 do — then both items stand. (Do not apply the same change to B1U7: see R3-B02-D2-009.)

ANSWER:

#### R3-B02-D2-003 · major
B1U7 › exercises › items[6]  
Two orderings of the five tiles are correct Chinese — 我用笔写字 (the key) and 我写字用笔 — and the unit's own extension reading uses the second one.  
*Fix:* Anchor the prompt as B1U8 items[6] does — 按课文排一排 — or add a tile that only one order accepts.

ANSWER:

#### R3-B02-D3-011 · major
B1U8 › exercises › items[4] › stem_zh[0],[1]  
The exercise keeps the two collocations John corrected in this unit's culture block: 春联 are 贴 (pasted up), not 写 on the door, and 灯笼 are 挂 (hung), not 放. The activity repeats it a third time — steps[2] has the children 放 their red paper at the classroom door.  
*Fix:* 门上贴的是＿＿。 / 门口挂的是＿＿。 and activity steps[2] 红纸贴到教室门口. 贴 and 挂 are already glossed in the same unit.

ANSWER:

#### R3-B02-D1-001 · minor
B1U5 › characters_core › recognise_row  
儿 is never deployed to the student: its only occurrence in the unit is inside the compound gloss 鸟儿 on the 鸟 card.  
*Fix:* One sentence in 课文 or the extension reading, e.g. ¶4 小鸟会叫，也会飞 → 鸟儿会叫，也会飞 — or accept that 儿 is placed here only to spend the R slot and record that.

ANSWER:

#### R3-B02-D2-004 · minor
B1U5 › exercises › items[6], B1U6 › exercises › items[6]  
Both reorder items admit a second grammatical ordering that only world knowledge rules out: 鱼爱吃猫 for 猫爱吃鱼, and 鱼最爱吃我 for 我最爱吃鱼.  
*Fix:* 按课文排一排，说成一句话。 in both, matching B1U8.

ANSWER: 说成一句话 -> 连成一句话

#### R3-B02-D2-005 · minor
B1U5 › exercises › items[10], B1U6 › items[10], B1U7 › items[10]  
The write_sentence class flagged at R3-B01-D2-005 continues through the second half of Band 1: items[10] in U5, U6 and U7 store one sample sentence as the key with no answer_note. B1U8's items[10] does carry a note, but it speaks only to the zodiac-year stem.  
*Fix:* Add the generic note already used at B1U1 items[10] to U5, U6 and U7; widen B1U8's note to cover all three stems.

ANSWER:

#### R3-B02-D2-006 · minor
B1U5 › vocabulary › must_know, B1U6 › must_know, B1U7 › must_know, B1U8 › must_know  
Five must-know words reach no exercise item at all — 可爱 (U5), 吃饭 and 谢谢 (U6), 坐下 (U7), 您好 (U8) — and two more, 朋友 (U5) and 可以 (U6), appear only inside the Stream L translate item, so a Stream S child never practises them.  
*Fix:* Fold them into the existing match or fill items: 谢谢/您好 into B1U6 items[2] and B1U8 items[2]; 坐下 into B1U7 items[3] (请坐＿ already keys 下); 可爱 into B1U5 items[2].

ANSWER:

#### R3-B02-D2-007 · minor
B1U5 › exercises › items[3] › stem_zh[3]  
The stem gives 小红 two birds; the unit's 课文 gives them to 王老师 (王老师家有两只小鸟), and the 课文 gives 小红 a fish and a bug.  
*Fix:* 王老师有两＿＿小鸟。 — or drop the name: 我有两＿＿小鸟。

ANSWER:

#### R3-B02-D3-002 · minor
B1U5 › i_can › statements[0]  
虫 is listed among the animals the child can say. The spoken word is 虫子 — which is what the vocabulary row, the 课文 and the match item all use; 虫 alone is a written form here.  
*Fix:* …马、鸟、鱼、虫子、猫、狗、兔子、牛、羊。 (the write line below already lists 虫 correctly as a character).

ANSWER:

#### R3-B02-D3-008 · minor
B1U7 › culture › terms[2]  
The terms list still teaches 站好 as what the class does when the teacher comes in, after John ruled that wording misleading and replaced it with 起立 in body_zh.  
*Fix:* Delete the 站好 row from terms. 起立 is already in glossed with the right English.

ANSWER:

#### R3-B02-D3-010 · minor
B1U7 › text › paragraphs_pinyin[3], B1U8 › text › paragraphs_pinyin[0]  
Verb-object compounds are joined in one line of a unit and split in the next. B1U7: 上课/下课 are joined in the 课文 (Shàngkè, Xiàkè) and split on the 上 and 下 cards and in the speaking model (Shàng kè, Xià kè). B1U8: 过年 is joined in 课文 ¶0 (guònián) and split in ¶6, in the 年 card, in the vocabulary row and in the say_model. Across units, 龙年 is lóngnián at B1U5 and lóng nián at B1U8.  
*Fix:* Join throughout, per LEDGER-0296's own precedent (坐下 → zuòxià): shàngkè, xiàkè, guònián, lóngnián — in 课文, cards, compounds, vocabulary rows, speaking and activity models alike.

ANSWER:

#### R3-B02-D3-014 · minor
B1U8 › characters_core › cards[1] › compounds[2]  
The gloss reads 'to keep a festival', the archaic register LEDGER-0301 ruled out of the series.  
*Fix:* to celebrate a festival.

ANSWER:

#### R3-B02-D6-003 · minor
B1U8 › culture › body_en  
body_en stops at the Lantern Festival and drops body_zh's closing passage — the one that puts Spring Festival in the Victorian summer at the start of the school year.  
*Fix:* Add to body_en: Spring Festival falls in spring in China — but here in Australia it lands in high summer, just as the school year is starting.

ANSWER:

#### R3-B02-D7-001 · minor
B1U8 › characters_core › cards[6] › etymology  
Tagged documented, but the stroke reading is of the simplified 龙, not of any attested form. 龍's head-and-body analysis does not survive into the five-stroke glyph the card is teaching.  
*Fix:* Either retag mnemonic, or keep documented and rewrite: “龙”从前写作“龍”，画的是一只长长的、会飞的大虫。今天的“龙”写得简单多了。

ANSWER:

#### R3-B02-D3-015 · observation
B1U8 › recite › follow_along[1]  
This is the only 吗 in Band 1. The band is built without it — questions run on 是不是 / 有没有 / 呢 / 谁 / 什么 / 几 and V-not-V, and 吗 is first taught as a Write character at B2U7.  
*Fix:* 你找不找得到“春”“门”“新”“岁”？ — or 诗里有“春”“门”“新”“岁”，找出来，圈一圈。

ANSWER: 诗里有“春”“门”“新”“岁”，找出来，圈一圈。

### Batch 3

#### R3-B03-D2-001 · blocking
B2U4 › exercises › items[8] › answer[1]  
The key is wrong. The 课文 says the opposite: ¶3 我跑得不快，可是我跳得很高.  
*Fix:* answer[1] → 他跳得高。

ANSWER:

#### R3-B03-D2-002 · major
B2U3 › exercises › items[6]  
Several orderings of the five tiles are grammatical and natural: 昨天下大雨，今天出太阳了 (the key), 昨天出太阳，今天下大雨了, and 昨天下大雨了，今天出太阳. The prompt does not tie the order to the 课文.  
*Fix:* Prompt → 按课文排一排，说成一句话。 (¶7 carries the sentence verbatim.)

ANSWER:

#### R3-B03-D3-001 · major
B2U1 › speaking › model › pinyin  
The pinyin does not match the characters in two sentences. It says jiǔ suì where the Chinese says 十岁. It gives 上午我们读中文，也写中文字 where the Chinese says 上午我们上课.  
*Fix:* …jīnnián shí suì. … Shàngwǔ wǒmen shàngkè. Add a syllable-count check (zh vs pinyin) for speaking and say_model to validate.py; it also flags B2U5 text ¶11, speaking, and extension ¶1 for Batch 4.

ANSWER:

#### R3-B03-D3-002 · major
B2U3 › review › say_prompts[0] › zh  
几年班 is not Chinese: it is a mis-merge of 几年级 and 几班. It sits in a prompt children are asked to say aloud.  
*Fix:* 你在哪个班？你们班有几个同学？

ANSWER:

#### R3-B03-D1-001 · minor
B2U1 › text › paragraphs_zh  
The unit's anchor character 时 and its partner 候 never appear in the 课文. B2U2's core character 生 is likewise absent from its own 课文.  
*Fix:* B2U1: ¶5 午饭以后 → 吃午饭的时候 … or ¶4 上课的时候，老师说：… . B2U2: ¶1 我们班有二十个学生 (the 生 card's own sentence).

ANSWER:

#### R3-B03-D1-002 · minor
B2U1 › characters_core › recognise_row, B2U3 › characters_core › recognise_row, B2U4 › characters_core › recognise_row  
Five recognise-row characters never reach the student in running text in their unit. B2U1: 昨 appears only as a vocabulary row and in i_can[4]. 已 and 经 appear only in the Stream-L item 10. B2U3: 更 appears nowhere but the row itself. B2U4: 带 appears only in the radical corner's 带足字旁. In addition, B2U1's i_can[4] claims 今天/明天/昨天/每天, but 明天 and 昨天 are used in no sentence anywhere in the unit.  
*Fix:* B2U1: one 课文 line with 昨天/明天 (e.g. ¶10 … 明天是星期六) and 已经 in ¶9 (八点半，我已经睡觉了). B2U3: ¶4 秋天的云更白. B2U4: ¶6 爸爸带我去跑步.

ANSWER:

#### R3-B03-D2-003 · minor
B2U1 › exercises › items[11], B2U2 › exercises › items[11], B2U3 › exercises › items[11], B2U4 › exercises › items[11]  
All four write_sentence items store sample sentences with no answer_note. Two samples also fail to use the characters their own prompt requires: U3 never uses 雪, and U4 uses neither 跳 nor 运. U4's sample [3], 天天动一动，人就很好, is also not natural (身体就很好 is the idiom).  
*Fix:* Add an answer_note to each item, e.g. 参考答案。每一行用上至少一个所列的字，句子通顺即可；三行合起来要用上所有的字。 U3: sample → 冬天很冷，中国下大雪，这里不下。 U4: add a line with 跳 and 运动, e.g. 我跳得很高，我很喜欢运动。

ANSWER:

#### R3-B03-D2-004 · minor
B2U1 › exercises › items[10] › stem_zh[3]  
Two options fit the last blank. 午饭我先吃了 is natural spoken Chinese, and the prompt states no one-use rule.  
*Fix:* Add （每个词用一次） to prompt_zh, or change stem [3] to 八点半了，我＿＿吃了早饭。

ANSWER:

#### R3-B03-D2-006 · minor
B2U4 › exercises › items[3] › stem_zh[3]  
The stem asserts that 小红 jumps high. In the extension reading ¶4, 小红 neither runs nor jumps and says 我不会, and in the 课文 it is 明明 who jumps high (¶3).  
*Fix:* Stem → 明明＿＿得很高。 (¶3).

ANSWER:

#### R3-B03-D2-007 · minor
B2U3 › exercises › items[1] › script_zh[2]  
The third listening sentence is not from the unit. It also contradicts the 课文, whose ¶3 says 热的时候，我们不出去，就在家里看书.  
*Fix:* Replace with a 课文 line, e.g. 冬天最冷。这里不下雪，可是常常下雨。

ANSWER:

#### R3-B03-D2-008 · minor
B2U2 › vocabulary › must_know  
The must-know word 写字 reaches no core exercise item. Item 4 stem[4] has 写 and 字 in the same sentence but not as the word, and the only other items that could carry it are Stream L.  
*Fix:* Item 2 (match): add 写字 → to write characters; or item 3 stem[3] → 老师教我们写＿＿。 with 字 in the bank.

ANSWER:

#### R3-B03-D3-003 · minor
B2U2 › exercises › items[1] › questions_zh[0], B2U2 › exercises › items[9] › questions_zh[0], B2U2 › activity › steps[2] › zh, B2U2 › extension › writing_task › zh  
几班 survives in four places in the unit, after John's own ruling that it is wrong.  
*Fix:* All four → 哪个班 (items[1] q0: “我”在哪个班？).

ANSWER:

#### R3-B03-D3-004 · minor
B2U1 › activity › say_model › pinyin, B2U1 › characters_core › cards[3] › example_sentence › pinyin, B2U1 › extension › reading › paragraphs_pinyin[4], B2U2 › activity › say_model › pinyin, B2U2 › speaking › model › pinyin, B2U2 › vocabulary › rows[45], B2U2 › text › paragraphs_pinyin[8], B2U4 › characters_core › cards[0] › example_sentence › pinyin, B2U4 › characters_core › cards[2] › compounds[0], B2U4 › activity › say_model › pinyin, B2U4 › extension › cards[3] › compounds[0], B2U4 › extension › cards[3] › example_sentence › pinyin  
Verb-object and other compounds are joined in one line of a unit and split in the next. U1: 起床 (say_model), 上课 (时 card), 放学 (extension ¶4). U2: 上课 and 下课 (speaking, say_model). U4: 下课 (打 card), 跑步 (跑 card compound, say_model), 画画 (画 card compound and example, say_model). U2 also spells 出去 as chū qù in its vocabulary row and ¶8.  
*Fix:* Join every listed occurrence to match its vocabulary row. Rule on 游泳 → yóuyǒng, 唱歌 → chànggē, 读书 → dúshū band-wide.

ANSWER:

#### R3-B03-D3-005 · minor
B2U2 › speaking › model › en  
The English calls Teacher Wang “he”.  
*Fix:* …Teacher Wang speaks and we listen; she asks and we answer.

ANSWER:

#### R3-B03-D3-006 · minor
B2U2 › speaking › model › zh, B2U2 › activity › say_model › zh, B2U2 › extension › cards[2] › example_sentence › zh, B2U2 › exercises › items[12] › answer[3]  
LEDGER-0076 named the door 大门 in ¶3 only. The speaking model, the say_model, the 室 card and the translate key still place the classroom 在门的左边, while their English says “gate” (and item 12's prompt says “gate”).  
*Fix:* All four → 大门的左边.

ANSWER:

#### R3-B03-D3-008 · minor
B2U4 › characters_core › cards[3] › example_sentence › zh  
The card makes 小红 the high jumper. In the extension reading (¶4) she neither runs nor jumps and says 我不会, and in the 课文 (¶3) 明明 is the one who jumps high.  
*Fix:* 明明跳得很高，我跳不到那么高。 — or give the line to an unnamed 同学.

ANSWER:

#### R3-B03-D3-009 · minor
B2U1 › culture › terms[8], B2U2 › culture › terms[1], B2U2 › culture › terms[2], B2U4 › culture › terms[13]  
Four culture terms are glossed for text the body no longer contains: 影子 in U1, 先生 and 私塾 in U2, 力 in U4. Neither body_zh nor body_en uses them.  
*Fix:* U2: body_zh → 从前的私塾不大，一个先生，几个学生，读的是古书 (古书 glossed). U1, U4: delete the orphan rows.

ANSWER:

#### R3-B03-D3-011 · minor
B2U3 › activity › steps[4] › zh, B2U4 › activity › steps[1] › zh  
U3 step 4 has no action verb and the wrong count. Each child has one sheet of seven circles (step 0), so there are not 七张纸, and nothing tells the child what to do with the sheets (the English says put them up side by side). U4 step 1, 画一张纸, says “draw a sheet of paper” rather than “draw on a sheet”.  
*Fix:* U3: 把大家的纸贴在一起，看一看：… U4: 每个队在一张纸上画一画：…

ANSWER:

#### R3-B03-D3-012 · minor
B2U1 › characters_core › cards[6] › compounds[0]  
The card compound still glosses 十分 as “ten minutes”. The vocabulary row was corrected to “ten past (the hour)” under LEDGER-0069.  
*Fix:* meaning_en → ten past (the hour).

ANSWER:

#### R3-B03-D3-022 · minor
B2U3 › extension › reading › paragraphs_zh[6]  
王老师 switches from 我们 to 你们. In ¶5 she says 中国在上面，我们在下面; in ¶6 she says 你们最热的时候.  
*Fix:* 我们最热的时候，中国最冷。

ANSWER:

#### R3-B03-D3-026 · minor
B2U4 › activity › say_model › zh  
The speaker's little brother is on a team in a class sports day (activity title: 我们班的运动会). A younger sibling is not in the class.  
*Fix:* …还有一个同学跑步…

ANSWER:

#### R3-B03-D7-001 · minor
B2U2 › characters_core › cards[4] › etymology › zh  
The stroke description is wrong. The left side of 师 is a vertical 丨 followed by a left-falling 丿; there is no horizontal. The 一 belongs to 帀 on the right.  
*Fix:* “师”左边是一竖、一撇，像一个人站在前面…

ANSWER:

#### R3-B03-D7-002 · minor
B2U4 › characters_core › cards[1] › etymology  
The card is tagged documented, but the story is not in the record. 说文 glosses 球 as 玉声 (the ring of jade). The sense of “ball” belonged to 毬, a leather ball stuffed with fur, and passed to 球 later.  
*Fix:* Keep the component analysis; replace the story: 从前的球，是用皮和毛做的，写作“毬”；后来才写成“球”。 Or retag the card as mnemonic.

ANSWER:

#### R3-B03-D7-004 · minor
B2U2 › culture › body_zh  
The block says flatly that 读书 means reading aloud and not reading with the eyes. That was the older practice; modern 读书 covers silent reading and studying generally.  
*Fix:* 从前，中国人说的“读书”，不是只用眼看，是要说出声的。

ANSWER:

#### R3-B03-D2-011 · observation
B2U1 › exercises › items[6] › note_en  
The time–place–action note still shows 我 as a segment. LEDGER-0067 removed 我 from the tiles, so the note models a tile the child does not have. The sentence also contains no place, although the note names one.  
*Fix:* note_en → Chinese puts time before the action: 每天早上｜六点半｜起床. English does it the other way round.

ANSWER:

#### R3-B03-D6-004 · observation
B2U1 › culture › body_zh  
The sentence added under LEDGER-0070/0267 starts class at 8:00. The 课文 (¶3) and the extension reading both start it at 8:45.  
*Fix:* 八点四十五分上课的时候 / en: at a quarter to nine.

ANSWER:

### Batch 4

#### R3-B04-D2-001 · major
B2U6 › exercises › items[7] › stem_zh[0]  
The key marks this 对, but the 课文 no longer says 小店. Under LEDGER-0272 ¶1 became 我们先来到了大街上的一个市场. A child who checks the text finds a market, not a little shop, and can defensibly answer 不对.  
*Fix:* Stem, items[8] q0 and after_tasks[0]: 小店 → 市场. Speaking model: 小店 → 市场 and 店不大 → 市场不大.

ANSWER:

#### R3-B04-D2-002 · major
B2U6 › exercises › items[7] › stem_zh[2], B2U6 › exercises › items[7] › stem_zh[3], B2U6 › exercises › items[8] › questions_zh[3]  
Three items key on the narrator being 明明, but the name 明明 appears nowhere in B2U6 — not in the 课文, not in the speaking model, not in any card.  
*Fix:* ¶0 → 我叫明明。星期六…, or recast the three items with 我 (…“我”给了她十块).

ANSWER:

#### R3-B04-D2-003 · major
B2U8 › exercises › items[7] › stem_zh[0], B2U8 › exercises › items[7] › stem_zh[1], B2U8 › exercises › items[7] › stem_zh[2], B2U8 › exercises › items[8] › questions_zh[0], B2U8 › exercises › items[8] › questions_zh[1], B2U8 › text › after_tasks[0]  
Five items and the first after-task key on the narrator being 明明. The 课文 never names its narrator (¶0 opens 小红是我最好的朋友); only the activity's say_model begins 我叫明明.  
*Fix:* ¶0 → 我叫明明。小红是我最好的朋友。…

ANSWER:

#### R3-B04-D2-004 · major
B2U5 › exercises › items[6]  
Two orderings are grammatical and equally natural: 学校在我家的北边 (the key) and 我家在学校的北边. The prompt does not tie the order to the 课文.  
*Fix:* Prompt → 按课文排一排，说成一句话。

ANSWER:

#### R3-B04-D3-001 · major
B2U7 › text › paragraphs_pinyin[11]  
The pinyin does not match the characters. The Chinese says 下一次再说屈原; the pinyin reads 下一次说他的事.  
*Fix:* Xià yí cì zài shuō Qū Yuán.

ANSWER:

#### R3-B04-D1-001 · minor
B2U6 › characters_core › recognise_row, B2U6 › characters_core › cards[6], B2U7 › characters_core › recognise_row, B2U7 › vocabulary › must_know, B2U8 › characters_core › cards[4]  
Six gaps between what a unit teaches and what reaches the student. B2U6: the recognise characters 如 and 座 appear only in their own row and as Stream-L vocabulary rows (如果, 座) — no sentence anywhere in the unit carries them — and the core character 元 is absent from the 课文. B2U7: the recognise character 发 appears only in the row and two vocabulary rows, and the must-know word 过节 reaches no core exercise item (item 4 tests 过不过, not 过节). B2U8: the core character 和 is absent from its own 课文.  
*Fix:* U6: ¶7 如果她有四十块，就可以买了; ¶2 … 一共三十五块，这上面写的是三十五元. U7: ¶6 小红家过端午节 → 小红家也过节：端午节 …; an item 4 stem 你家怎么过节？ U8: ¶0 我和小红是同学 ….

ANSWER:

#### R3-B04-D2-005 · minor
B2U5 › exercises › items[11], B2U6 › exercises › items[11], B2U7 › exercises › items[11], B2U8 › exercises › items[11]  
All four write_sentence items store samples with no answer_note. B2U7's samples also never use 船 or 团, although both are in the prompt's list.  
*Fix:* Add an answer_note to each (as proposed at R3-B03-D2-003). U7: add a line such as 河上有很多船，我们一家人团圆了。

ANSWER: 河上有很多船，我们一家人团圆了。 i don't see clear relationship between the two halves in the sentence. when there is a comma, in chinese we expect to see how these two must fit into one sentence

#### R3-B04-D2-006 · minor
B2U6 › exercises › items[10] › stem_zh[3]  
Both 样 (the key) and 件 give natural Chinese: 六件东西 is as ordinary as 六样东西. No one-use rule is stated.  
*Fix:* Add （每个字用一次）, or anchor the stem to ¶9: 妈妈和我一共买了四＿＿东西。

ANSWER:

#### R3-B04-D2-007 · minor
B2U6 › exercises › items[1] › script_zh[2]  
他 changes referent between two consecutive listening sentences. In script [1] 他 is the seller (他找我三十块); in script [2] 他 is someone saying the price is too high, which is the buyer's line.  
*Fix:* Script [2] → 妈妈说：“太贵了，便宜一点吧。”

ANSWER:

#### R3-B04-D2-008 · minor
B2U8 › exercises › items[3] › stem_zh[1]  
The first blank also takes 高: 我不高，可是小红比我高 is grammatical. The prompt lets characters be used twice, and 高 is otherwise never keyed.  
*Fix:* Prompt → 读课文，填一填…; or drop 高 from the bank.

ANSWER:

#### R3-B04-D3-002 · minor
B2U7 › characters_core › cards[6] › meaning_en, B2U7 › characters_core › cards[6] › etymology › en, B2U7 › characters_core › cards[6] › compounds[0] › meaning_en, B2U7 › characters_core › cards[6] › example_sentence › en, B2U7 › vocabulary › rows[11] › meaning_en, B2U7 › activity › say_model › en, B2U7 › take_home › tracks[1] › days[2] › task_en, B2U7 › extension › writing_task › en, B2U8 › review › say_prompts[1] › en  
“Keep a festival” survives in nine English strings in B2U7–U8, including the 过 card's own gloss, the 过节 vocabulary row and the card's example sentence. The same unit's vocabulary glosses 过年 as “to celebrate the New Year”.  
*Fix:* celebrate / celebrates throughout: 过 “to pass; to celebrate (a festival)”; 过节 “to celebrate a festival”; example “Does your family celebrate Mid-Autumn?”

ANSWER:

#### R3-B04-D3-003 · minor
B2U4 › activity › steps[4] › zh, B2U7 › characters_core › cards[8] › etymology › zh, B2U7 › activity › steps[3] › zh, B2U8 › i_can › statements[3] › zh  
话 is still counted with 行 in four places. Two of them teach grammar: the 吗 card says 吗 goes at the end of 一行话, and U8's i_can joins two people 在一行话里.  
*Fix:* All four → 一句话 / 三句话; 吗 card: …放在一句话的最后，那一句就成了问的话。

ANSWER:

#### R3-B04-D3-005 · minor
B2U7 › culture › body_en  
The English still claims the moon is at its roundest on the fifteenth “every single year”.  
*Fix:* …which is why the moon that night is nearly always at its roundest.

ANSWER:

#### R3-B04-D3-006 · minor
B2U7 › extension › reading › paragraphs_zh[1], B2U7 › extension › reading › paragraphs_zh[4]  
他的国 survives in ¶1, and ¶4's 国里的人 has the same problem.  
*Fix:* ¶1 → 屈原很爱他的国家. ¶4 → 楚国的人 (楚国 glossed) or 那里的人.

ANSWER:

#### R3-B04-D3-007 · minor
B2U7 › text › paragraphs_pinyin[6], B2U7 › extension › reading › paragraphs_pinyin[3], B2U8 › text › paragraphs_pinyin[5], B2U8 › text › paragraphs_pinyin[10], B2U8 › extension › reading › paragraphs_pinyin[3], B2U8 › extension › reading › paragraphs_pinyin[7], B2U8 › extension › cards[2] › compounds[2]  
The same word is spelled two ways within a unit:
- B2U7: 五月 is wǔ yuè in ¶6 and extension ¶3 but wǔyuè in the vocabulary row, the speaking model and the 端 card.
- B2U8: 下课 is split in ¶10 and extension ¶3 but joined in extension ¶7. 上课 is split throughout U8, although U1–U2 join it.
- B2U8: 聪明人 is cōngmíng rén beside 聪明 cōngming on the same card.
- Across units: 河边 is hé biān in U7 and hébiān in U5; 打球 is split in U4 and joined in U8.  
*Fix:* Join to match each unit's own vocabulary row: wǔyuè, xiàkè, shàngkè; 聪明人 → cōngming rén. Rule band-wide on hébiān and dǎqiú.

ANSWER:

#### R3-B04-D3-015 · minor
B2U6 › activity › steps[4] › zh  
The Chinese says the two halves compare notes (对一对); the English says they swap roles. 两半的人 is also awkward.  
*Fix:* 十分钟以后，买的人和卖的人换一换。最后说一说：…

ANSWER:

#### R3-B04-D3-022 · minor
B2U7 › culture › terms[7], B2U8 › culture › terms[1], B2U8 › culture › terms[6]  
Three culture terms gloss words the culture body does not use: 屈原 (U7), 好朋友 and 帮助 (U8).  
*Fix:* Delete the three rows, or move 屈原 to the vocabulary block.

ANSWER:

#### R3-B04-D7-001 · minor
B2U5 › culture › body_en  
The English culture text has three problems:
- It keeps the claim John ruled false. LEDGER-0093 (出门就是海边 is not correct knowledge) was applied to body_zh only; body_en still says “Shanghai is on the eastern coast — step outside and the sea is there”.
- It says 京 is “in the middle of” the name 南京, but it is the second and last character.
- It drops body_zh's Australian closing sentence (Canberra, between the two big cities), added under LEDGER-0094.  
*Fix:* …Shanghai sits on the east, close to the sea. … and the 京 at the end of its name records that it was once a capital too. … Australia's capital is neither Sydney nor Melbourne but Canberra, between the two.

ANSWER:

#### R3-B04-D7-003 · minor
B2U6 › characters_core › cards[2] › etymology › zh  
The Chinese etymology prints the traditional component 戔 as the right side of 钱. The right side of 钱 is 戋; the English on the same card says 戋.  
*Fix:* 右边的“戋”，是这个字的声音。

ANSWER:

#### R3-B04-D7-004 · minor
B2U6 › characters_core › cards[5] › etymology › en  
The English renders 一小块面 as “a piece of bread”. 面 is flour or dough (bread is 面包).  
*Fix:* A lump of earth, a lump of dough, a patch of ground…

ANSWER:

#### R3-B04-D2-012 · observation
B2U6 › exercises › items[11] › answer  
The sample set no longer uses 少, one of the nine characters the prompt lists. The item also has no answer_note.  
*Fix:* answer[0] → 星期六我和妈妈去买东西，买东西的人多，卖东西的人少。 Add an answer_note.

ANSWER:

#### R3-B04-D7-002 · observation
B2U5 › culture › body_zh  
中间有一个“京”字 locates 京 in the middle of 南京. It is the second character, and the point being made is that the name contains 京.  
*Fix:* 南京在南边，名字里也有一个“京”字，说的是从前也是首都。

ANSWER:

### Batch 5

#### R3-B05-D2-001 · major
B3U1 › exercises › items[7] › stem_zh[1], B3U1 › exercises › items[7] › stem_zh[2]  
stem_zh[1] has two correct orders: 去医院要坐车 (the key) and 医院要坐车去. The second is the unit's own wording — turns[8], the activity say_model and the speaking model all say 医院有一点儿远，要坐车去. stem_zh[2] also admits 我们在公园里常常踢球 beside the key 我们常常在公园里踢球.  
*Fix:* Add an answer_note: 参考答案。第二句两种都对：去医院要坐车。／医院要坐车去。第三句“常常”放在“在公园里”前面最好，放在后面也可以。 Or re-tile [1] as 医院 · 有一点儿远 · 要 · 坐车 · 去 so only the 课文 order works.

ANSWER:

#### R3-B05-D2-003 · major
B3U4 › exercises › items[7] › stem_zh[1], B3U4 › exercises › items[7] › stem_zh[2], B3U4 › exercises › items[7] › stem_zh[0]  
Two of the three stems have two correct orders. [1]: 上海是中国最大的城市 (key) and 中国最大的城市是上海 — the second is word for word the activity's say_model. [2]: 澳洲的天气跟中国不一样 (key) and 中国的天气跟澳洲不一样. [0] also admits 中国比澳洲的人多, which is colloquially acceptable, beside the key.  
*Fix:* Add an answer_note accepting both orders in [1] and [2] (参考答案。第二、三句两种说法都对。). Anchoring to the 课文 does not work here because neither sentence is in it.

ANSWER:

#### R3-B05-D2-004 · major
B3U3 › exercises › items[9] › questions_zh[1], B3U3 › exercises › items[9] › questions_zh[3], B3U3 › exercises › items[9] › answer[2]  
The passage is in the first person (我家住在城外…) and gives no sex for its narrator, but two questions ask about 她. The passage has one other person, 妈妈, who is also 她. The key (answer[2] 她妈妈开车去) confirms 她 is meant to be the narrator; a child cannot know that.  
*Fix:* questions_zh[1] → 我几点出门？ questions_zh[3] → 星期六我做什么？ answer[2] → 妈妈开车去。

ANSWER:

#### R3-B05-D1-001 · minor
B3U2 › characters_core › recognise_row[3], B3U2 › vocabulary › rows[14]  
The recognise character 盐 appears only in its own row and in its vocabulary row. No sentence anywhere in B3U2 — 课文, culture, exercises, activity, models, take-home, extension — shows a child 盐 in use.  
*Fix:* turns[4] → 可是零食里油很多，糖也很多，盐也不少，营养很少。吃得太多，身体不会好。

ANSWER:

#### R3-B05-D1-003 · minor
B3U2 › extension › reading, B3U3 › extension › reading, B3U4 › extension › reading  
The extension readings do not use most of their own extension characters. B3U2's reading uses none of 炼 渴 饿 瘦 胖; B3U3's uses 铁 (高铁) but none of 航 照 签 途; B3U4's uses 首 都 京 but neither 万 nor 亿. Band 3's conventions promise 'another reading that uses them'.  
*Fix:* U2 ¶1: …然后去公园锻炼身体，走一个小时。走完了，爷爷很渴，先喝一大口水。 U3 ¶3: …坐高铁的旅途很短，车上的座位又大又好…。 U4 ¶0: 中国很大，有十四亿人。 ¶1: …北京，人口有两千多万，它也是中国的首都。

ANSWER:

#### R3-B05-D2-005 · minor
B3U1 › exercises › items[11], B3U1 › exercises › items[12], B3U2 › exercises › items[11], B3U2 › exercises › items[12], B3U3 › exercises › items[11], B3U3 › exercises › items[12], B3U4 › exercises › items[11], B3U4 › exercises › items[12]  
All eight Stream L write_sentence and translate items store a single sample with no answer_note. Every write_sentence sample does use its listed words (checked). Two translate keys narrow what the English allows: B3U3 [0] 'a bus' is keyed 公交车 though the 课文 says 坐汽车去机场, and [3] 'ten hours' against the 课文's 十几个小时.  
*Fix:* items[11]: 参考答案。每一句用上一个所给的词，句子通顺就可以。 items[12]: 参考答案。意思对、词序对就可以。 B3U3 items[12] note adds: 第一句“汽车”“公交车”都可以。

ANSWER:

#### R3-B05-D2-006 · minor
B3U1 › vocabulary › must_know[8], B3U2 › vocabulary › must_know[8], B3U3 › vocabulary › must_know[0], B3U3 › vocabulary › must_know[10], B3U4 › vocabulary › must_know[12], B3U3 › i_can › statements[2]  
Five must-know words reach no exercise item: 右边 (U1), 晚饭 (U2), 旅行 and 到达 (U3), 汉语 (U4). 旅行 is the anchor word of the travel unit. U3's i_can also claims 我会用“坐、骑、开、乘”说话, but 乘 is only ever tested as part of 乘客 (items[4] stem_zh[4]); the verb is never used. 晚饭 and 到达 are also absent from their own 课文.  
*Fix:* U1 items[4]: add 超市在图书馆的＿＿边。（右） U2 items[4]: add 晚饭吃很多肉，没有蔬菜。（不健康） U3 items[6]: stem → 他们去中国旅行，出发的那天早上五点起床。 and add 飞机到达的时候是早上。（✓） U4 items[5]: add 南方人和北方人说的都是汉语。（一样） U3 items[4]: stem_zh[4] → 我们＿＿飞机去北京。 with 乘客 moved to a match item.

ANSWER:

#### R3-B05-D2-007 · minor
B3U1 › exercises › items[4] › stem_zh[1]  
The key asks the child to write 北, which is not a Write character until B3U4 and is not in U1's vocabulary. The item gives no word bank, so the only route to the answer is to find 北边 in turns[8] and copy it.  
*Fix:* Add a bank to the prompt: 填一填：左 · 北 · 离（“离”用两次）。

ANSWER:

#### R3-B05-D2-011 · minor
B3U3 › exercises › items[5] › stem_zh[0]  
The stem asks which is faster between Australia and China, a plane or a train. There is no train from Australia to China.  
*Fix:* 从北京到上海：高铁（＿＿）／汽车（＿＿） — the comparison the culture block draws.

ANSWER:

#### R3-B05-D2-012 · minor
B3U2 › review › say_prompts[3], B3U3 › review › say_prompts[3], B3U4 › review › say_prompts[3]  
The review blocks list 12 (U2), 14 (U3) and 14 (U4) recycle_words, and the only prompt that points at them requires three. No other say_prompt uses a recycled word except 远 (U3) and 飞机 (U4). So a child can complete the review having used three of fourteen words. 上面的词 is also ambiguous: the block's read_chars list, which is characters, not words, is the other thing printed above.  
*Fix:* Make the requirement match the list: 用下面“复习的词”说话。每个词都要用上，一句话可以用两三个。 and print recycle_words directly beneath it. U3 say_prompts[1] → 你家旁边有什么车？远不远？

ANSWER:

#### R3-B05-D3-007 · minor
B3U1 › vocabulary › rows[23], B3U1 › extension › cards[3] › example_sentence › pinyin, B3U1 › extension › cards[4] › compounds[3] › pinyin, B3U3 › characters_core › cards[9] › example_sentence › pinyin, B3U3 › characters_core › cards[4] › example_sentence › pinyin, B3U3 › characters_core › cards[10] › example_sentence › pinyin, B3U4 › characters_core › cards[7] › example_sentence › pinyin, B3U4 › text › turns[9] › line_pinyin, B3U4 › speaking › model › pinyin, B3U2 › text › turns[14] › line_pinyin  
Word-division divergences:
- In-unit, B3U1: 大树 is dàshù in the vocabulary row, dà shù in the 旁 card example.
- In-band: 大路 dàlù (B3U1 路 card) vs dà lù (B3U3 站 card); 出门 chū mén (B3U3 机, 到 cards) vs chūmén (B3U7 speaking); 出来 chūlái (B3U4 东 card) vs chūlai (B3U5 turns[3]); 反过来 fǎn guòlái (B3U4 ×2) vs fǎn guolai (B3U8 ×2).
- LEDGER-0296 joins verb + directional complement; 反过来 and 好起来 (B3U2 hǎo qǐlái) are still split.  
*Fix:* B3U1 旁 card → dàshù. Standardise dàlù, chūmén, chūlai/chūlái (pick one neutral-tone policy), fǎnguòlái, hǎoqǐlái band-wide. Rule once on kāichē / kāimén / chūguó.

ANSWER:

#### R3-B05-D3-008 · minor
B3U1 › review › say_prompts[2] › en, B3U1 › characters_core › cards[3] › compounds[2], B3U3 › recite › follow_along[2], B3U4 › extension › cards[3] › example_sentence › en, B3U4 › vocabulary › rows[15] › pinyin, B3U4 › take_home › tracks[0] › days[4]  
Six small Chinese/English mismatches:
- B3U1 review [2]: zh asks where you go 玩; en drops 'to play'.
- B3U1 远 card: 远门 glossed 'a long trip'; that sense belongs to 出远门.
- B3U3 recite follow_along[2]: zh asks which two characters mean 'very fast' — the poem has no such pair (一日, 已过 and 轻舟 all carry speed); the en ('which words carry the feeling of speed?') is the better question.
- B3U4 万 card: en 'a little over twenty million' for 两千多万; Australia is about twenty-seven million, and the speaking model says 'twenty-odd'.
- B3U4 vocabulary: the row prints 跟…一样 / 和…一样 with pinyin for 跟 only.
- B3U4 take_home day 5: the en carries the no-Chinese-at-home route (do it in English, bring it back in Chinese); the zh does not.  
*Fix:* …where do you often go to play with friends? · 远门 → 出远门 'to go on a long journey', or drop the compound. · follow_along[2] → 读一读：哪几个字让你觉得船走得很快？ · 'a little over twenty million' → 'twenty-odd million'. · pinyin → gēn…yíyàng / hé…yíyàng. · zh adds: 家里人不会说中文，可以用英文问，再用中文说给自己听。

ANSWER:

#### R3-B05-D7-002 · minor
B3U1 › characters_core › cards[0] › etymology, B3U1 › extension › cards[0] › etymology, B3U3 › characters_core › cards[4] › etymology, B3U4 › characters_core › cards[0] › etymology, B3U4 › extension › radical_corner › explain_zh, B3U4 › characters_core › cards[9] › etymology, B3U4 › extension › cards[4] › etymology  
Six cards tagged documented analyse a component that exists only in the simplified glyph:
- 区: 㐅 'marks what is in it' — 區 has 品.
- 邮: 由 'gives the sound' — 郵 is 垂 + 邑.
- 机: 几 'gives the sound' — the machine sense comes from 機, phonetic 幾.
- 国: 玉 is inside 'because jade is the country's finest thing' — a reading of the simplified form, repeated in the radical corner.
- 样: 羊 'gives the sound' — 樣 has 羕.
- 亿: 乙 'gives the sound', and 亻 is there because the character counts people — 億 has 意, and the 亻 story is not attested.  
*Fix:* Either name the earlier form, as the 远 card does (e.g. 邮: 从前写作“郵”…; 亿: 从前写作“億”，右边是“意”…), or retag mnemonic. 国: keep 國 as documented and mark the 玉 sentence as a way to remember.

ANSWER:

#### R3-B05-D7-004 · minor
B3U2 › characters_core › cards[4] › etymology  
The 康 card is tagged documented. LEDGER-0123's applied line says '康 retagged mnemonic'; the file still says documented. The analysis also rests on the modern glyph: the top of 康 is not 广 historically but 庚.  
*Fix:* kind → mnemonic; or rewrite as documented: 古字上面是“庚”，下面的点是打下来的米皮，就是“糠”；后来借来说“康”。

ANSWER:

#### R3-B05-D7-005 · minor
B3U3 › characters_core › cards[1] › etymology  
In the old graph of 車, seen from above, the long stroke is the axle and the short bars are the wheels, with the box in the middle as the carriage. The claim that the simplified 车 'keeps just one wheel' is invented: 车 comes from the cursive form of 車.  
*Fix:* 古字是从上往下看的一辆车：中间是车厢，一竖是车轴，两头是两个轮子。简化字“车”是从“車”的草书来的。

ANSWER:

#### R3-B05-D2-002 · observation
B3U1 › exercises › items[7] › stem_zh[0]  
The 就 tile added under LEDGER-0117 does not make the order unique: 图书馆就在邮局的旁边 is as grammatical as the key 邮局就在图书馆的旁边, and both are true of the 课文 (图书馆左边是邮局 — being beside is symmetric).  
*Fix:* Replace 旁边 with 左边 and prompt 按课文排一排: 邮局就在图书馆的左边 is true, the reverse is false by turns[4].

ANSWER:

#### R3-B05-D2-008 · observation
B3U1 › exercises › items[4] › stem_zh[0]  
The stem opens with a clause about the bus stop (银行门口有很多车) that has nothing to do with the blank, which asks where the post office is.  
*Fix:* 图书馆左边是什么？邮局在图书馆的＿＿边。 — or simply 邮局在图书馆的＿＿边。

ANSWER:

#### R3-B05-D2-009 · observation
B3U1 › exercises › items[8] › answer_note  
The marking note asks for a place plus a reason, but none of the four questions asks why, and stem_zh[1] (你家离学校近不近？) is not about naming a place. U2–U4 use a note that fits (学生说出自己的真实情况，句子完整即可).  
*Fix:* 参考答案。学生说出自己的真实情况，句子完整即可。

ANSWER:

#### R3-B05-D7-003 · observation
B3U1 › extension › cards[3] › etymology  
The 旁 card has its two components the wrong way round. 《说文》: 旁 … 从二，阙，方声 — 方 is the phonetic.  
*Fix:* 上面的部分最早表示“四面”，下面的“方”表示读音。不在中间、在边上，就是“旁”。 — or retag mnemonic and keep the current story as a memory aid.

ANSWER:

### Batch 6

#### R3-B06-D2-001 · major
B3U5 › exercises › items[7] › stem_zh[2], B3U8 › exercises › items[7] › stem_zh[2], B3U6 › exercises › items[7] › stem_zh[0]  
Two reorder stems have two natural orders. B3U5 [2]: 猴王很勇敢，也很会变 (key) and 猴王很会变，也很勇敢. B3U8 [2]: 全世界的中国人都在这一天庆祝 (key) and 这一天，全世界的中国人都在庆祝 — 在 reads as the progressive. B3U6 [0] also admits 每天我用电脑半个小时 beside the key.  
*Fix:* Add answer_notes accepting both orders, or prompt 按课文排一排 where the sentence is in the 课文 (U5 turns[12] is).

ANSWER:

#### R3-B06-D2-002 · major
B3U7 › exercises › items[7] › stem_zh[2]  
Three tiles, two orders: 地球只有一个 (key) and 只有一个地球 — the second is the environmental slogan itself (the Chinese title of the 1972 'Only One Earth' conference and of countless posters).  
*Fix:* Accept both in an answer_note, or add a tile that fixes the order: 我们的 · 地球 · 只有 · 一个.

ANSWER:

#### R3-B06-D2-003 · major
B3U6 › exercises › items[5] › stem_zh[3]  
The item sorts activities into 对身体好 / 对身体不好. Chatting to faraway family on a phone is neither; it is keyed 对身体好. A child following the unit's own argument (phones used for a long time are bad for the eyes, ¶3) can defensibly choose 对身体不好.  
*Fix:* Replace with a body-relevant stem: 玩了半个小时游戏，就去外面跑一跑。（对身体好）

ANSWER:

#### R3-B06-D3-001 · major
B3U5 › text › turns[3]  
The line sits in the wrong place. 小红 asks what the difference between a myth and a legend is (turns[2]); 奶奶 answers with a line about 织女's weaving (turns[3]) — before 织女 has been introduced (turns[6]) — and then gives the actual answer in a second consecutive 奶奶 turn (turns[4]).  
*Fix:* Move the line to follow turns[6]: …从前天上有一位仙女，叫织女，她在天上织云彩，织得最巧…; or make it 奶奶's next turn after 小红's 怎么会成一家人？

ANSWER:

#### R3-B06-D7-003 · major
B3U7 › speaking › model › zh  
The speaking model puts fewer stars and more cars side by side, so the child says, in effect, that cars took the stars away.  
*Fix:* 爸爸说，从前天上的星星多，现在城里的灯多了，星星就少了。汽车也多了，空气没有那么干净。

ANSWER:










































































































#### R3-B06-D1-001 · minor
B3U5 › extension › reading, B3U6 › extension › reading, B3U7 › extension › reading, B3U8 › extension › reading, B3U8 › extension › reading › paragraphs_zh[7]  
The pattern R3-B05-D1-003 found in U2–U4 continues: U5's reading uses 怕 but not 神 话 仙 完; U6's uses 件 but not 软 屏 聊 戏; U7's uses 染 污 but not 废 类 收; U8's uses 舞 狮 but not 宵 庙 压. In U8 the lion dance arrives in a final paragraph (¶7) that has nothing to do with the Nian story and reads as added to carry 舞狮.  
*Fix:* U7 ¶1: …家里的人没有分类，把它跟别的垃圾一起…; ¶6 add 这个袋子本来可以回收. U8: fold ¶7 into ¶6 (…晚上还有灯，还有鞭炮，街上还有舞狮) and add 到了元宵节的晚上，街上的灯最多. U6 ¶5 end: …朋友在网上天天聊天。

ANSWER:

#### R3-B06-D2-005 · minor
B3U6 › exercises › items[4], B3U7 › exercises › items[4]  
Neither word bank states a one-use rule. B3U6: 电脑 and 手机 swap freely between stem_zh[0] (爸爸用＿＿工作) and stem_zh[2] (奶奶用＿＿跟中国的家人聊天). B3U7: stem_zh[2] (早上公园里的＿＿很好) takes 环境 as well as the key 空气 — the unit's own 境 card says 这个公园的环境很好.  
*Fix:* Add （每个词用一次） to both prompts; U6 prompt → 读课文，填一填…

ANSWER:

#### R3-B06-D2-006 · minor
B3U6 › exercises › items[9] › answer[2]  
The passage is in the first person, but the stored answer calls the narrator 他.  
*Fix:* answer[2] → 因为我用了四个小时，说是读课文，可是在玩游戏。

ANSWER: 「说是……可是……」搭配不当。“因为我花了四个小时，说是读课文，其实是在玩游戏。”

#### R3-B06-D2-007 · minor
B3U5 › exercises › items[11], B3U5 › exercises › items[12], B3U6 › exercises › items[11], B3U6 › exercises › items[12], B3U7 › exercises › items[11], B3U7 › exercises › items[12], B3U8 › exercises › items[11], B3U8 › exercises › items[12]  
All eight write_sentence and translate items store samples with no answer_note. Every sample uses its listed words (checked). B3U5's sample [2] (那只鸟变成了天上的一个星星) uses 个 for a star — see R3-B06-D3-002.  
*Fix:* items[11]: 参考答案。每一句用上一个所给的说法，句子通顺就可以。 items[12]: 参考答案。意思对、词序对就可以。

ANSWER: 一颗星星

#### R3-B06-D2-008 · minor
B3U8 › vocabulary › must_know[13], B3U7 › i_can › statements[3]  
团圆饭 is must-know in B3U8 and reaches no exercise item. B3U7's i_can says 我会用“先……再……”说做事的次第, but the pattern appears nowhere in the unit — the 课文 has 先想一想 without 再, and no item uses it. 次第 is also a literary word for 'order' that a child will not know.  
*Fix:* B3U8 items[4]: add 除夕晚上，一家人一起吃的饭叫＿＿。 (with 团圆饭 in the bank). B3U7: 课文 ¶2 → 扔以前，先想一想，再扔进对的桶。 i_can → 我会用“先……再……”说做事的先后。

ANSWER: 扔垃圾之前，先想一想，再扔进对应的垃圾桶。

#### R3-B06-D2-009 · minor
B3U5 › review › say_prompts[3], B3U6 › review › say_prompts[3], B3U7 › review › say_prompts[3], B3U8 › review › say_prompts[3]  
The recycle_words pattern in R3-B05-D2-012 runs through U5–U8: 14 words listed each time, three required. Of the listed words, prompts 0–2 use none in U5 and U8, and 科技 alone in U7 (上一课说的是科技).  
*Fix:* As R3-B05-D2-012.

ANSWER:

#### R3-B06-D2-010 · minor
B3U8 › exercises › items[2] › pairs[3] › right, B3U8 › exercises › items[2] › pairs[2] › right  
The match item glosses 春联 'New Year couplets'; the unit's vocabulary row (and LEDGER-0160's series-wide name) is 'Spring Festival couplets'. 压岁钱 is 'New Year money' here and 'New Year money given to children' in the row.  
*Fix:* pairs → 'Spring Festival couplets'; 'New Year money given to children'.

ANSWER:

#### R3-B06-D3-003 · minor
B3U8 › recite › follow_along[3] › en, B3U8 › text › after_tasks[3] › en, B3U8 › i_can › statements[4] › en, B3U8 › activity › steps[0] › en, B3U8 › activity › steps[4] › en, B3U8 › activity › say_model › en, B3U8 › speaking › model › en, B3U8 › take_home › tracks[0] › days[1] › task_en  
'Keep' for celebrating a festival survives in eight English strings in B3U8, including the speaking model the child reads (we keep it just the same) and the i_can line.  
*Fix:* celebrate / celebrates / celebrating throughout.

ANSWER: 'we have always celebrated it the same way'

#### R3-B06-D3-004 · minor
B3U5 › take_home › tracks[0] › days[0], B3U6 › take_home › tracks[0] › days[0], B3U7 › take_home › tracks[0] › days[0], B3U8 › take_home › tracks[0] › days[0]  
U5–U8 count listening and reading with 次 (两次, 一次) on every day-1 task and in the recite, retell and read-and-circle tasks; U1–U4 use 遍.  
*Fix:* Every 听/读/背/说……一次 in U5–U8 take_home → 一遍 (e.g. 听课文录音两遍，跟着读一遍。录下来听一遍。)

ANSWER: "录下来，再听一遍。"

#### R3-B06-D3-007 · minor
B3U5 › characters_core › cards[2] › compounds[2] › pinyin, B3U5 › text › turns[3] › line_pinyin, B3U5 › text › turns[4] › line_pinyin, B3U5 › text › turns[10] › line_pinyin, B3U7 › characters_core › cards[7] › example_sentence › pinyin, B3U7 › extension › cards[4] › compounds[1] › pinyin, B3U7 › activity › say_model › pinyin, B3U8 › vocabulary › rows[6] › pinyin, B3U8 › speaking › model › pinyin  
Verb + directional complement is split throughout U5–U8 (传下来, 织出来, 添上去, 飞过来, 飞过去, 收起来, 带回来, 扫出去, 反过来), against LEDGER-0296's join rule. In B3U7 the same word is spelled both ways in one unit: 扔进 is rēngjìn on the 扔 card and rēng jìn in the 垃 card example. 反过来 is fǎn guolai in B3U8 and fǎn guòlái in B3U4.  
*Fix:* Join the family band-wide (chuánxiàlai, zhīchūlai, fēiguòlai, rēngjìn, shōuqǐlai, dàihuílai, sǎochūqu, fǎnguòlai) and fix one neutral-tone policy for the complement.

ANSWER: 诊断对，但 **Fix 漏了两个词**：问题清单列了 9 个（传下来、织出来、**添上去**、飞过来、**飞过去**、收起来、带回来、扫出去、反过来），Fix 只给 8 个，添上去和飞过去没写。另外「一个 neutral-tone policy」也没落实——同一条里 来 一律轻声（chuánxiàlai），却在 D4-006 里把 记住 定成 jìzhù（住 全调），前后不一致。

#### R3-B06-D3-008 · minor
B3U5 › culture › body_en, B3U8 › culture › body_en  
English left behind by Chinese rulings. B3U5: body_en still says the stories behind idioms are 'several centuries old'; LEDGER-0147 corrected exactly that understatement in body_zh (有的在两千年前就有了). B3U8: body_en dates the Lantern Festival 'the fifteenth day after New Year' — off by one and without the lunar calendar that LEDGER-0159 said 'is the point' — and drops the incense clause LEDGER-0156 added (有人进庙里烧香). It also says Mid-Autumn 'always lands on the roundest moon of the year', which is not true (it is the full moon of the eighth month).  
*Fix:* B3U5: '…there is often an ancient tale, some of them two thousand years old.' B3U8: 'The fifteenth day of the first month of the lunar calendar is the Lantern Festival…'; '…a temple fair, with food, games, and people going into the temple to burn incense.'; '…Mid-Autumn falls on the full moon of the eighth month.'

ANSWER:

#### R3-B06-D7-007 · minor
B3U5 › characters_core › cards[2] › etymology, B3U5 › characters_core › cards[8] › etymology, B3U5 › extension › cards[1] › etymology, B3U6 › extension › cards[4] › etymology, B3U6 › extension › cards[1] › etymology › zh, B3U8 › extension › cards[1] › etymology  
Documented tags on analyses that are either simplified-glyph or folk:
- 传: 专 'gives the sound' — 傳 has 專.
- 变: 變's upper part 䜌 is read as 'threads and speech'; it is the phonetic.
- 话: 舌 'tongue' — 話 is 言 + 𠯑 (phonetic); 舌 is a later corruption.
- 戏: the stage-fight story; 戲's left part is phonetic.
- 庙: 朝 read as 'daybreak visit'; in 廟 it is the phonetic.
- 软: 坐着不打人 is not natural Chinese for 'a smooth ride' (不颠).  
*Fix:* Name the older form, as the 后 and 变 cards already partly do, or retag mnemonic. 软 → …坐着不颠，所以“软”就是“不硬”。

ANSWER: 软 的改法 "坐着不颠，所以'软'就是'不硬'" 是**循环释义**（用 不硬 解释 软，孩子得不到新信息）。建议：…坐着不颠，坐上去很舒服，所以叫"软座"。其余（传/话/庙/戏 的声符）判断都对。

#### R3-B06-D2-004 · observation
B3U5 › exercises › items[5] › stem_zh[2], B3U5 › exercises › items[5] › stem_zh[3]  
stem_zh[2] is keyed 天上, but the 课文 never says where the river is drawn — only that 天上的王 drew it and set the two on either side. Since they were living together 在人间, 人间 is defensible. stem_zh[3] says the birds make a bridge (桥); the 课文 says they turn into a road (变成一条路), and 桥 is only in the poem.  
*Fix:* stem_zh[2] → 天上的王用手分出一条大河。（天上） stem_zh[3] → 七月七日，鸟变成一条路。（天上）

ANSWER: ❌ 修法有硬伤 — stem_zh[2] 改成「**天上**的王用手分出一条大河。（天上）」：答案就是「天上」，题干里却已经出现「天上」，**自我泄题**，学生不用读课文就能选。另外：
- 「用手分出一条大河」——牛郎织女里是王母用簪子一划，「用手」是无据改写；
- 「分出一条大河」不如「划出一条大河」/「用簪子一划，就出现了一条大河」。

#### R3-B06-D3-010 · observation
B3U5 › extension › reading › notes[0]  
The note's Chinese and English differ: the en cites '1957/1963 and 1985' tables and adds 'Say yè in class; if a student's family says shè, they are not wrong, they are older' — none of which the zh says — and the zh's 老的读法 is the 老的 paraphrase the carry-forward list tracks (旧读 / 以前的读法).  
*Fix:* zh → …以前的读法是 shè，台湾和一些老先生还这样念。上课的时候读 yè；家里人读 shè，也不算错。 en: drop '1957/'; 'they are not wrong, they are older' → 'that is the older reading, not a wrong one'.

ANSWER: 有三处语感问题：
1. 「台湾和一些老先生还这样念」——**并列项不同类**（地点 vs 人）。应为「台湾人和一些上了年纪的人还这样念」；
2. 「家里人读 shè，也不算错」缺假设连词，读起来像陈述事实。应为「家里人**如果**读 shè，也不算错」；
3. 「老先生」在普通话里指上年纪的男士，用来泛指"老一辈"偏窄。

#### R3-B06-D7-004 · observation
B3U7 › culture › body_zh  
The Chinese four-bin system's hazardous category is described as 对身体不好的东西. This is the Oracle's own named example of a palette-driven paraphrase in a culture block (v1.3 D3 cites 用完了会伤人的东西 for 有害垃圾). The same sentence also calls food waste 吃的, though the block already glosses 厨余.  
*Fix:* …厨余放一个，可以回收的放一个，有害垃圾放一个，别的放一个。（有害垃圾 glossed）

ANSWER: ⚠️ — 「厨余放一个，可以回收的放一个，有害垃圾放一个，别的放一个」：**「放一个」缺中心语**（一个什么？桶）。而且四项长短不齐（可以回收的 vs 厨余）。建议：「厨余放一个桶，可以回收的放一个桶，有害垃圾放一个桶，别的放一个桶。」或「分成四个桶：厨余、可回收的、有害垃圾、别的。」

#### R3-B06-D7-006 · observation
B3U8 › culture › body_zh  
The example fixes years it cannot know: in 2026 Spring Festival is on 17 February and in 2027 on 6 February, so 'this year January, next year February' is false for the book's first two years in use.  
*Fix:* 中国的节日，日子每年都不一样：春节有时候在一月，有时候在二月。

ANSWER: ⚠️ — 中文本身通顺，但**没点出原因**：日期年年不同是因为按农历。孩子只看到现象。建议：「中国的节日都按农历算，所以每年在日历上的日子都不一样：春节有时候在一月，有时候在二月。」

### Batch 7

#### R3-B07-D2-001 · major
B4U1 › exercises › items[7] › stem_zh[0], B4U2 › exercises › items[7] › stem_zh[1], B4U3 › exercises › items[7] › stem_zh[1]  
Three reorder stems have a second natural order. U1: 我将来想做画家 (key) and 将来我想做画家. U2: 这首歌今年很流行 (key) and 今年这首歌很流行. U3: 我们要讨论这个议题 (key) and 这个议题我们要讨论 (topic-first).  
*Fix:* Add an answer_note to each accepting both orders (两种词序都对：我将来想做画家 / 将来我想做画家), or prompt 按课文的词序排一排 where the sentence is in the unit. U3's stem is not in the 课文, so it needs the answer_note.

ANSWER: 前两句的第二种词序确实成立（将来我想做画家 / 今年这首歌很流行）。第三句“这个议题我们要讨论”单独说不太自然，一般要说“这个议题我们要讨论一下”，所以只给 U1、U2 加 answer_note（两种词序都对）；U3 的句子不在课文里，建议换成课文里的句子，或把题干改成“这个议题我们要讨论一下”，用“一下”锁死语序。

#### R3-B07-D2-002 · major
B4U3 › exercises › items[5] › prompt_zh, B4U3 › exercises › items[5] › stem_zh[0], B4U3 › exercises › items[5] › stem_zh[1]  
Two faults. (1) The prompt lists four words under a one-use rule, but there are five blanks and five options (应该 was added). (2) 责任 and 义务 are interchangeable in stem_zh[0] (门口的垃圾是谁的＿＿？) and stem_zh[1] (有的事是每个人的＿＿); elimination cannot separate them because each stem takes either.  
*Fix:* prompt_zh → 读课文，选一选：责任 / 义务 / 政府 / 公平 / 应该。每个词用一次。 stem_zh[0] → 王老师写的题目是：学校门口的垃圾，是谁的＿＿？ stem_zh[1] → 小红说，每个人都有＿＿把自己的东西带走。 stem_zh[2] → 这些路和学校都是＿＿出钱办的。

ANSWER: 诊断成立，但新 stem 没解决问题：“每个人都有＿＿把自己的东西带走”填“责任”同样自然，学生还是分不开。要用真正的对照，例如：接受教育是每个孩子的权利，也是每个孩子的＿＿。（义务）／政府有政府的＿＿，公民有公民的义务。（责任）

#### R3-B07-D2-003 · major
B4U3 › exercises › items[6] › stem_zh[4], B4U3 › text › after_tasks[4]  
The 课文 never has the class decide anything. 小红 proposes (我们四个人一组，下课以后去门口，十分钟就好), 明明 reflects, and 王老师 writes 明明's sentence on the door. The true/false stem is keyed ✓ and after_tasks[4] asks 最后班上决定做什么？ A child who reads closely can mark ✗.  
*Fix:* Either add the decision to ¶4 (…小红说：“…十分钟就好。”大家都同意了。) or re-anchor: stem_zh[4] → 小红说，下课以后可以四个人一组去门口捡垃圾。（✓） and after_tasks[4] → 小红说大家可以做什么？你支持还是反对？为什么？

ANSWER: 同意加“大家都同意了”。两处小修：stem_zh[4] 的“去门口”宜作“去校门口”；after_tasks[4]“你支持还是反对？为什么？”对小学生偏抽象，改“你愿意参加吗？为什么？”。

#### R3-B07-D7-001 · major
B4U3 › culture › body_en  
The English still says Shanghai sorts into three bins and omits hazardous waste; the Chinese, corrected under LEDGER-0179, gives the four categories (湿垃圾、可回收物、有害垃圾、干垃圾). The English also ends with a question where the Chinese describes the Australian bins.  
*Fix:* 'Shanghai was the first big city to do it, with four categories: wet waste (food scraps), recyclables, hazardous waste such as batteries, medicines and fluorescent tubes, and dry waste. …' and close on the Australian bins as the zh does.

ANSWER: 同意。英文按中文的四分类改写，并像中文一样收在澳大利亚的桶上。

#### R3-B07-D7-002 · major
B4U4 › activity › say_model › pinyin, B4U4 › activity › say_model › en  
The pinyin and English still tell the silk's old history: bought in China in the 1960s, and brought to 'Àozhōu'. The Chinese (LEDGER-0180) now says it was passed down from the grandmother's mother and names 澳大利亚. The pinyin no longer spells the characters above it, and the English contradicts the extension reading (这块绸子不是奶奶买的).  
*Fix:* pinyin → Zhè shì wǒ nǎinai de yí kuài hóng chóuzi. Zhè kuài sīchóu shì wǒ nǎinai de māma chuán gěi tā de, yǐjīng yòng le liùshí duō nián le. Nǎinai lái Àodàlìyà de shíhou, zhǐ dài le jǐ jiàn dōngxi, zhè shì yí jiàn. en → '…Her own mother passed it down to her, and it has been in use for more than sixty years. When Grandma came to Australia…'

ANSWER: 同意。pinyin 本身没问题（yí kuài 的变调、两个“了”都是自然说法），照 Fix 换掉 1960s 的旧情节即可。

#### R3-B07-D7-003 · major
B4U4 › exercises › items[11] › stem_en[0], B4U4 › exercises › items[11] › answer[0]  
The translate item still states the unqualified absolute — 'other places did not have it' / 别的地方没有 — that LEDGER-0183 corrected in the 课文 to 在相当长的一段时间里，丝绸只有中国能制作.  
*Fix:* stem_en[0] → 'For a long time only China could make silk; other places could not.' answer[0] → 在相当长的一段时间里，只有中国能制作丝绸，别的地方做不出来。

ANSWER: 同意。answer[0] 建议加“还”：在相当长的一段时间里，只有中国能制作丝绸，别的地方还做不出来。

#### R3-B07-D1-001 · minor
B4U1 › extension › reading, B4U2 › extension › reading, B4U3 › extension › reading, B4U4 › extension › reading  
The extension readings do not use most of their own extension characters. U1 uses 现 only (not 愿 标 实 计 划); U2 uses 剧 集 评 (not 娱 版 粉); U3 uses none of 讨 观 争 持 反 支; U4 uses 皇 汉 (not 秦 唐 纪 迹).  
*Fix:* U1 ¶2 end: …她每年都给自己定一个目标，做一个计划。¶1: …因为我愿意把心里的东西给别人看。U3 ¶3: 我反问妈妈… ¶5: 回家以后，我们一家人讨论了很久：有人支持，有人反对，可是大家的观点都一样…  U4 ¶3: …旁边还有秦朝、唐朝的东西。¶5: …再让它走一个世纪。U2 ¶3: 我也是一个明星的粉丝…

ANSWER: Fix 里有病句：“有人支持，有人反对，可是大家的观点都一样”——既然有人支持有人反对，观点就不可能“都一样”。改：回家以后，我们一家人讨论了很久。有人支持，有人反对，大家的看法不一样。另：“再让它走一个世纪”→“让它再走一个世纪”。

#### R3-B07-D1-002 · minor
B4U1 › characters_core › recognise_row, B4U2 › characters_core › recognise_row, B4U3 › characters_core › recognise_row, B4U4 › characters_core › recognise_row  
Several recognise characters are met nowhere a child reads for meaning. U1: 理, 挑, 战, 专 are absent from the 课文, culture and extension reading (only vocabulary rows and item stems). U2: 曲 appears nowhere in the unit except the row itself; 杂志 is one vocabulary row; 络 and 直 occur only in item stems and the 直播 row. U3: 贫 only in the 贫穷 row. U4: 筑, 孔 only in rows; 造, 宫 only in items[9].  
*Fix:* U2: 课文 ¶1 小红 → 看是哪个媒体：电视台、报纸、杂志…; replace 曲 with a character the unit uses, or add 歌曲 to the 流 card example (这首歌曲今年很流行). U1: 课文 ¶2 小红 → 我的理想是做老师…; ¶5 → 这对你们是一个挑战。U4: 课文 ¶0 → …秦、汉、唐、明，还有孔子的故事… or culture → 故宫是明朝建造的… U3: reading ¶3 → 为什么这里也有贫穷？

ANSWER: 媒体用“家”，不用“个”：看是哪家媒体：电视台、报纸、杂志…… “我的理想是做老师”宜作“我的理想是当老师”；“故宫是明朝建造的”可，更口语是“故宫是明朝建的”。

#### R3-B07-D2-005 · minor
B4U1 › exercises › items[5] › prompt_zh, B4U4 › exercises › items[5] › prompt_zh  
Neither prompt states the one-use rule. The other six Band 4 choose prompts in this batch do (U1–U4 items[3], U2 and U3 items[5]).  
*Fix:* Append 每个词用一次。 to both prompt_zh, and 'Use each word once.' to both prompt_en.

ANSWER: 同意，两个 prompt_zh 都补上“每个词用一次。”，两个 prompt_en 补 'Use each word once.'。

#### R3-B07-D2-006 · minor
B4U2 › exercises › items[3], B4U2 › exercises › items[5], B4U2 › vocabulary › must_know[7], B4U4 › vocabulary › must_know[3], B4U4 › vocabulary › must_know[8]  
Coverage and duplication. U2 items[3] (new in Round 2) repeats items[5]'s 媒体 and 影响 stems almost word for word, while must-know 电影 and core 音, 迷, 众 reach no item stem (众 only in the items[11] key). U4: must-know 发展 and 丝绸之路 and core 展 reach no item.  
*Fix:* U2 items[5]: bank → 电影 / 明星 / 广告 / 球迷; stem_zh[2] → 周末我们一家人去看了一个＿＿。 stem_zh[3] → 我爸爸是一个老＿＿，每个球赛都看。 U4 items[5]: bank 古代 → 发展; stem_zh[1] → 这个城市这几十年＿＿得很快。 U4 items[6]: add 丝绸之路是从长安开始的。（✓）

ANSWER: 方向对，但新 stem 有量词错：“看了一个＿＿（电影）”应为“看了一部电影”；“每个＿＿（球赛）都看”应为“每场球赛都看”。

#### R3-B07-D2-007 · minor
B4U1 › exercises › items[10], B4U1 › exercises › items[11], B4U2 › exercises › items[10], B4U2 › exercises › items[11], B4U3 › exercises › items[10], B4U3 › exercises › items[11], B4U4 › exercises › items[10], B4U4 › exercises › items[11], B4U1 › exercises › items[12] › answer[0]  
All eight write_sentence and translate items store samples with no answer_note. The items[12] paragraph tasks keep their marking criteria in `answer` as English prose rather than in answer_note. U1 items[11] stem_en[1] alone accepts 就会成功 and 就一定会成功, and U1 items[11] stem_en[3] several word orders.  
*Fix:* items[10]: 参考答案。每一句用上所给的词，意思对、句子通顺就可以。 items[11]: 参考答案。意思对、词序对就可以。 items[12]: move the English criterion into answer_note {zh, en}.

ANSWER: 同意。评语统一用“语序”而不是“词序”（中文教学通行说法）：意思对、语序对就可以。

#### R3-B07-D2-008 · minor
B4U2 › review › say_prompts[3], B4U4 › review › say_prompts[3]  
The recycle_words task continues the pattern from R3-B06-D2-009. U2 lists 12 words and prompts 0–2 use only 目标; U4 lists 14 and prompts 0–2 use only 社会 and 议题 (through 社会议题). U3 does better (明明, 网上, 假新闻 in prompts 0–1). U1 has no recycle list (first unit).  
*Fix:* U2 say_prompts[0] → 上一课你写的半年目标和计划是什么？实现了没有？ U4 say_prompts[0] → 上一课你讨论的社会议题是什么？你支持还是反对？这是谁的责任？

ANSWER: 两处要改：U2“半年目标和计划……实现了没有？”——“目标”能实现，“计划”只能完成，改“做到了没有？”；U4“这是谁的责任？”指代错（“这”指议题，议题没有责任），改“这件事是谁的责任？”。

#### R3-B07-D2-009 · minor
B4U3 › i_can › statements[2]  
The unit never teaches the difference between 责任 and 义务. The 课文 and reading use both (政府有政府的责任，我有我的义务) without contrasting them, and items[5] treats them as separable when they are not (see R3-B07-D2-002).  
*Fix:* i_can[2] → 我会用“责任”和“义务”各说一句话。 or add a teaching line to the 课文 and keep the claim.

ANSWER: 同意 i_can[2] 改成“我会用‘责任’和‘义务’各说一句话。”课文本身没讲两者的区别，不该考区别。

#### R3-B07-D3-008 · minor
B4U1 › activity › steps[0] › zh, B4U1 › activity › steps[3] › zh, B4U2 › activity › say_model › zh, B4U2 › text › paragraphs_zh[3]  
Classifiers: 名片 takes 张, not 个, in three places across two units. U2 ¶3's 每个人只看见一面山 should be 只看见山的一面 (one side of the mountain), echoing the unit's poem.  
*Fix:* 一张名片 (×3); ¶3 → …可是每个人只看见山的一面。

ANSWER: 同意。名片用“张”，不用“个”；“每个人只看见山的一面”比“一面山”正确。

#### R3-B07-D3-009 · minor
B4U2 › characters_core › cards[2] › etymology › zh, B4U2 › characters_core › cards[4] › etymology › zh, B4U2 › characters_core › cards[6] › example_sentence › zh, B4U4 › extension › cards[2] › etymology › zh  
Card wording: the 流 card says water 走 (carry-forward: 走 for water); the 影 card describes 彡 twice with two different readings — rays of light, then streaks of shadow — in consecutive sentences; the 台 example (我看的这条新闻在中国的电视台上) is not how a news item is located; the 唐 card calls Chinatown 外国的中国人街.  
*Fix:* 流 → 水不停地向前，就是“流”。 影 → delete the last sentence. 台 → 我看的这条新闻是中国的电视台播的。 唐 → …所以海外华人住的街区，到今天还叫“唐人街”（华人 glossed in U4 culture）。

ANSWER: 台、唐 两处改法都对。流 的改法“水不停地向前，就是‘流’”缺谓语，应作：水一直向前流，就是“流”。

#### R3-B07-D3-011 · minor
B4U4 › speaking › model › en  
'Keep' for celebrating a festival survives in the U4 speaking model's English.  
*Fix:* …still celebrates New Year…

ANSWER: 同意：…still celebrates New Year…（“keep”表示“过节”的用法全系列统一换成 celebrate）。

#### R3-B07-D3-012 · minor
B4U2 › review › say_prompts[0] › en, B4U2 › take_home › tracks[0] › days[1] › task_en, B4U2 › take_home › tracks[0] › days[2] › task_en, B4U3 › take_home › tracks[0] › days[1] › task_en, B4U2 › take_home › tracks[1] › days[4], B4U2 › characters_core › cards[9] › example_sentence › en, B4U4 › culture › body_en  
Chinese/English parity. U2 say_prompts[0]: zh 做了没有 (did you do it) / en 'Have you started?'. U2 take-home day 2: zh 你会说的三个词 / en 'three words you understood'. U2 day 3 en: 'Is it the same as you?.' (stray full stop) plus a sentence about English-speaking homes that the zh lacks (also U3 day 2). U2 read_write day 5: zh 八十个汉字以上 / en '80–100 characters'. 迷 card en 'football fan' for 球迷, which the row and compound gloss 'sports fan' — and 'football' is ambiguous for an Australian reader. U4 body_en 'some students' / zh 很多同学.  
*Fix:* Align each en to its zh, or add the English-home sentence to the zh where it is wanted; 迷 en → 'a long-time sports fan'; U2 day 5 zh → 八十到一百个汉字.

ANSWER: 同意逐条对齐。补一处：U2 day 5 中文改成“八十到一百个汉字”后，英文也应作 '80 to 100 characters'；球迷 的 en 用 'a long-time sports fan'。

#### R3-B07-D3-013 · minor
B4U1 › activity › say_model › pinyin, B4U3 › characters_core › cards[5] › example_sentence › pinyin, B4U4 › characters_core › cards[8] › example_sentence › pinyin, B4U4 › speaking › model › pinyin, B4U2 › characters_core › cards[3] › example_sentence › pinyin, B4U2 › characters_core › cards[12] › example_sentence › pinyin, B4U2 › extension › cards[5] › example_sentence › pinyin, B4U2 › speaking › model › pinyin, B4U4 › vocabulary › rows[16], B4U4 › vocabulary › rows[17], B4U4 › vocabulary › rows[18], B4U4 › vocabulary › rows[19]  
Word division: verb + complement split against LEDGER-0296 (放下过 fàngxià guo, 带走 dài zǒu, 织出来 zhī chūlai, 走过来 zǒu guòlai). 网上 is one word (wǎngshang) in the U2 vocabulary row and split (wǎng shang) in four U2 sentences. Dynasty names are split (Qín cháo, Hàn cháo, Táng cháo, Míng cháo) in U4 rows, cards and extension cards; GB/T 16159 joins them.  
*Fix:* fàngxiàguo · dàizǒu · zhīchūlai · zǒuguòlai · wǎngshang throughout · Qíncháo, Hàncháo, Tángcháo, Míngcháo.

ANSWER: 同意。另：记住 在 B3U5 作 jìzhu、别处作 jìzhù，也要按同一个轻声政策定下来（见 R3-B09-D4-006）。

#### R3-B07-D6-001 · minor
B4U2 › activity › say_model › zh  
三班 names a class the way a Chinese school does; an Australian school names classes by year level and letter, and a Saturday Chinese class by its group.  
*Fix:* 这里是我们中文班的电视台。 (pinyin and en to match)

ANSWER: 同意改成“中文班”。建议保留“小小电视台”的说法：这里是我们中文班的“小小电视台”。

#### R3-B07-D7-004 · minor
B4U4 › extension › reading › paragraphs_zh[3]  
A two-thousand-year-old Han silk in a museum survives because it lay sealed in a tomb until excavated (Mawangdui is the classic case), not because each generation kept it safe. The line borrows the heirloom story from the grandmother's silk and applies it to the museum piece.  
*Fix:* 老师说，因为它一直在地下的墓里，后来被人发现，现在博物馆又好好地保护着它。（墓 is in U4 s_support）

ANSWER: 方向对，但改句有两处：“一直在地下的墓里”缺动词，应作“一直埋在地下的墓里”；“博物馆又好好地保护着它”里“又”和“着”不搭，改“现在有博物馆好好地保护着它”。

#### R3-B07-D7-005 · minor
B4U4 › exercises › items[4] › stem_zh[1]  
The Qin had a second emperor (秦二世); 'the Qin emperor was called Qin Shi Huang' is not true as stated. The 帝 card's own example says 第一个皇帝.  
*Fix:* 秦朝的第一个皇＿＿叫秦始皇。

ANSWER: 修法反而造成循环：“秦朝的第一个皇帝叫秦始皇”——“皇帝……秦始皇”语义重复（“始皇”本来就是第一个皇帝）。改：秦朝的第一个皇帝是＿＿。（秦始皇）

#### R3-B07-D7-006 · minor
B4U1 › extension › cards[3] › etymology, B4U3 › characters_core › cards[5] › etymology  
Documented tags on folk analyses. 现: 現 is a late graph (absent from 说文); 'jade shows its shape only in light' is a memory story. 被: the passive grew from 被 'to cover, to suffer, be subjected to'; 'someone else put the quilt on you' is invented.  
*Fix:* Retag both mnemonic, or rewrite 被: 被 本来是被子，也有“盖上”“受到”的意思；后来用来说一件事落到了谁身上。

ANSWER: “一件事落到了谁身上”不是汉语说法。建议：被 本来是被子，也有“盖上”“受到”的意思；后来用来表示“受到”，就成了被动句。

#### R3-B07-D7-007 · minor
B4U2 › culture › glossed[2]  
好像 is glossed but body_zh never uses it (the 粉丝 sentence says 听起来像).  
*Fix:* Remove glossed[2], or use it: …听起来好像…

ANSWER: 同意，删掉 glossed[2]，或正文改用“听起来好像”。

#### R3-B07-D2-004 · observation
B4U1 › exercises › items[4] › stem_zh[0]  
The blank still takes two characters taught in this unit: 未 (key) and 将 (我将来的路很长).  
*Fix:* Accept both in an answer_note (未 或 将 都对), or re-stem so only 未 fits: ＿＿成年的人不能开车。

ANSWER: Fix 造出新病句：“＿＿成年的人不能开车”填完是“未成年的人”，这个词不成立（“未成年”已含“人”），规范说法是“未成年人”。改：未成年人不能开车。或：他没满十八岁，还不能开车。

### Batch 8

#### R3-B08-D2-001 · major
B4U5 › exercises › items[7] › stem_zh[2], B4U6 › exercises › items[7] › stem_zh[2]  
Two reorder stems have a second natural order. U5: 这份工作很适合你 (key) and 你很适合这份工作 — the same five tiles, both natural, and a job-interview unit uses both. U6: 两种文化在这里融合了 (key) and 在这里两种文化融合了.  
*Fix:* Add an answer_note to each accepting both orders, or pin the order with a tile: U5 → 这份 · 工作 · 很 · 适合 · 你 · 这样的人.

ANSWER: 同意。U5 两种语序都自然（这份工作很适合你 / 你很适合这份工作），U6 也是（两种文化在这里融合了 / 在这里两种文化融合了）；要么各加 answer_note，要么按 Fix 加一个 tile 锁死语序。

#### R3-B08-D2-002 · major
B4U7 › exercises › items[4] › stem_zh[1], B4U7 › exercises › items[4] › answer[1]  
The keyed answer is 像, which is not taught as a Write character anywhere in the series (not in character_progression_v2.json) and is in no recognise row or s_support list. An unbanked fill-blank asks the student to write it from memory.  
*Fix:* Re-key onto a unit character, e.g. stem_zh[1] → 这一句写得很＿＿，可是我不知道好在哪儿。（美）; or teach 像 (add it to s_support and a card) before testing it.

ANSWER: 同意。像 不在写字表里，不能做无提示填空；改成“这一句写得很＿＿，可是我不知道好在哪儿。（美）”最稳。

#### R3-B08-D2-003 · major
B4U8 › exercises › items[3] › stem_zh[3]  
The item asks where each sentence belongs in a three-minute speech. stem_zh[3] is not a sentence of the speech. It describes what the speaker does while delivering it, so it belongs to no part of the script. The key says 中间.  
*Fix:* stem_zh[3] → 第三个例子，是我奶奶在医院里的那一天。（中间） or 我先给大家说一件上个月的事。（开始）

ANSWER: 方向对，但改句仍不合适：“是我奶奶在医院里的那一天”——“我在医院里的那几天”这类结构本身可以说，真正的问题是“例子”和“一天”对不上（例子应该是一件“事”，不是一个时间）。建议：第三个例子，是我奶奶住院的那件事。

#### R3-B08-D3-009 · major
B4U5 › extension › cards[3] › example_sentence › pinyin  
The pinyin still reads èrshíwǔ (twenty-five) under 十五块 (fifteen). LEDGER-0187 set the rate at fifteen dollars 'in all three places' and changed the Chinese and English only.  
*Fix:* pinyin → Zhè fèn gōngzuò de gōngzī shì měi xiǎoshí shíwǔ kuài.

ANSWER: 同意，pinyin 改为 shíwǔ kuài。

#### R3-B08-D7-001 · major
B4U5 › culture › body_en  
The English still says a daughter could sit the imperial examinations and omits the Chinese sentence that women were barred for more than a thousand years. That is exactly what LEDGER-0189 corrected in the Chinese (儿女 'was false'). The LEDGER-0290 insertion also left two broken joins: 'every year, In Australia…' and '…a trade instead. and in Chinese households…'.  
*Fix:* '…a farming household's son could sit it, and if he did well enough he could enter government service. Women were not allowed to sit it: in more than a thousand years, not one woman did.' Fix the two joins: '…every year. In Australia…' / '…a trade instead. In Chinese households…'

ANSWER: 同意：英文补上“女性不得应考、一千多年里没有一个女性”，并修掉两处 join。

#### R3-B08-D1-001 · minor
B4U5 › extension › reading, B4U6 › extension › reading, B4U7 › extension › reading, B4U8 › extension › reading  
The extension readings use almost none of their extension characters. U5 uses 简 only (not 申 请 资 退 休); U6 uses none of 裔 异 乡 祖 彼 此; U7 uses 篇 only (not 散 韵 律 喻 仿); U8 uses 停 only (not 稿 辩 吸 引 顿).  
*Fix:* U5 ¶1 → 面试以前，我先写了一份简历，申请了这份工作。 ¶5 → …上个星期我得到了第一份工资。奶奶退休以前也在店里工作过。 U6 ¶0 → 一个是我祖父给我起的中文名… ¶4 → …他想我走得远，在异乡也知道回家乡的路。 U7 ¶1 → 第一次我写了八行，没有押韵，用的都是别人的比喻… U8 ¶1 → …最后我写了一张稿子… ¶2 → …我停顿了一下。下面的人都被吸引住了。

ANSWER: 一处硬错、两处建议：“最后我写了一张稿子”——稿子用“份/篇”，不能用“张”；“我得到的第一份工资”宜作“我领到的第一份工资”（工资用领/拿）；“下面的人”不算错，但演讲语境用“台下的人”更准。

#### R3-B08-D1-002 · minor
B4U5 › characters_core › recognise_row, B4U6 › characters_core › recognise_row, B4U7 › characters_core › recognise_row, B4U8 › characters_core › recognise_row  
Recognise characters the child never meets in running text. U5: 队, 入, 兼, 格 appear in no 课文, culture block or extension reading. U6: 惯, 言, 骄, 傲 likewise. U7: 象, 蹈, 声, 优, 秀 (丽 only in the reading). U8: six of eight — 准, 备, 内, 容, 鼓, 励 — appear nowhere in the 课文, culture or reading; only 紧 and 张 do, in the reading.  
*Fix:* U8 课文 ¶1 → …中间说三个例子… 这就是一篇演讲稿的内容。¶3 → 明明准备了三天… ¶4 → …小红在下面给他鼓掌、鼓励他。 U6 ¶3 → 王老师说：“…你应该为这两样感到骄傲。” U5 ¶1 → …能和人合作，最好在球队、乐队里待过。 U7 ¶4 → …好的句子，是把你心里有过的感觉说出来。

ANSWER: 三处：“小红在下面给他鼓掌、鼓励他”宜作“小红在台下给他鼓掌，鼓励他”（“下面”不算错，只是“台下”更准）；“好的句子，是把你心里有过的感觉说出来”——这一课讲写作，宜作“写出来”；“能和人合作，最好在球队、乐队里待过”要看原句性质：若是描述性判断，“最好”用错了，应作“往往/多半”；若是建议句，“最好……待过”也勉强，宜作“最好在球队或乐队这样的集体里待过一段时间”。

#### R3-B08-D2-004 · minor
B4U6 › exercises › items[6], B4U6 › vocabulary › must_know[8]  
LEDGER-0185 records 'a 祖国 stem added to item 6' in B4U6. The item has six stems and none uses 祖国; must-know 祖国 reaches no exercise item at all. Must-know 跨文化 and 认识, and core 认 and 识, also reach no item.  
*Fix:* Apply LEDGER-0185 as written: add a 祖国 stem to items[6], e.g. 小红在北京出生，七岁来到澳大利亚。（✓, ¶1） rephrased as 小红的祖国是中国，她七岁来到澳大利亚。 only if the 课文 is given a 祖国 line to anchor it. Add a 认识 stem to items[5] or items[10].

ANSWER: 同意。“小红的祖国是中国”要有课文里的 anchor 才成立，否则用原文“小红在北京出生，七岁来到澳大利亚。”更安全。

#### R3-B08-D2-005 · minor
B4U6 › exercises › items[4] › stem_zh[0], B4U6 › exercises › items[5] › stem_zh[2], B4U6 › exercises › items[7] › stem_zh[0], B4U6 › exercises › items[11] › stem_en[0], B4U6 › exercises › items[3], B4U6 › exercises › items[5]  
The same sentence is tested four times in one unit: fill-blank (移＿＿国家), choose (＿＿国家), reorder, and translate. items[3] and items[5] both test 移民 and 华裔 with near-identical definitional stems.  
*Fix:* Keep one or two. items[5] stem_zh[2] → 他爷爷那一代人从广东＿＿到了澳大利亚。 is still 移民; better re-point items[5] to 华人 / 华侨 / 华裔 / 祖国. items[11] stem_en[0] → 'Everyone should respect other people's cultures.' (尊重)

ANSWER: 同意。另：“他爷爷那一代人从广东移民到了澳大利亚”可以说，但“移民”作动词不如“移居/搬到”自然；要考“移民”这个词，最好用名词性搭配（如“他们是早期的移民”）。

#### R3-B08-D2-006 · minor
B4U8 › exercises › items[9] › answer[1], B4U8 › exercises › items[9] › answer[2], B4U8 › exercises › items[9] › questions_zh[2]  
Two problems. (1) answer[1] calls the first-person narrator 他. (2) questions_zh[2] asks 他为什么只说一件事？ and the passage never says why. The key supplies a reason (因为一件真的事就行了，说得多反而不好记) that is only the teacher's later moral, and it is phrased as the opponent's intent.  
*Fix:* answer[1] → 因为我准备了很多话。可是我一站起来就都说完了，只用了一分钟。 questions_zh[2] → 那一边的同学说的是什么？说完以后，下面的人怎么样？ answer[2] → …他说完就坐下了，下面很多人在想。

ANSWER: 方向对。“那一边的同学”课堂上不算错（这一边/那一边），但“对面/反方”更清楚；“下面的人”“下面很多人在想”建议统一作“台下”。

#### R3-B08-D2-007 · minor
B4U7 › exercises › items[9] › stem_zh  
The read_answer passage puts the cast in an exercise passage: 明明 asks the questions and 王老师's grandfather is the subject. LEDGER-0007 made every read_answer passage unnamed first person and kept 小红 and 明明 in the core texts and extension readings only. The passage also gives 王老师 a grandfather who is a 60-year calligrapher, which D5 must then reconcile. 写字的人 is also not the word for a calligrapher (书法家; the unit's culture block teaches 书法).  
*Fix:* 我爷爷是一位书法家（书法 is in the culture block）。…我问他：“那要写多少年才写得好？”… 后来我也每天写十个字…

ANSWER: 同意。写字的人 不是书法家的说法，改 书法家 正确；passage 同时改成第一人称，去掉 王老师/明明。

#### R3-B08-D2-008 · minor
B4U5 › exercises › items[10], B4U5 › exercises › items[11], B4U6 › exercises › items[10], B4U6 › exercises › items[11], B4U7 › exercises › items[10], B4U7 › exercises › items[11], B4U8 › exercises › items[10], B4U8 › exercises › items[11], B4U5 › exercises › items[12] › answer[0], B4U6 › exercises › items[12] › answer[0], B4U7 › exercises › items[12] › answer[0]  
All eight write_sentence and translate items store samples with no answer_note. The items[12] criteria in U5–U7 are written in English inside `answer` rather than in answer_note. B4U8 items[12] is ruled accept-as-designed (LEDGER-0254) and is not included.  
*Fix:* items[10]: 参考答案。每一句用上所给的词，意思对、句子通顺就可以。 items[11]: 参考答案。意思对、词序对就可以。 items[12]: move the criterion into answer_note {zh, en}.

ANSWER: 同意。评语同样建议用“语序”：意思对、语序对就可以。

#### R3-B08-D2-009 · minor
B4U7 › exercises › items[5] › prompt_zh, B4U8 › exercises › items[5] › prompt_zh  
Neither prompt states the one-use rule; U5 and U6 items[5] do. Both items are determinate on reading.  
*Fix:* Append 每个词用一次。 to both prompt_zh, and 'Use each word once.' to both prompt_en.

ANSWER: 同意，两个 prompt_zh 补“每个词用一次。”，prompt_en 补 'Use each word once.'。

#### R3-B08-D2-010 · minor
B4U8 › exercises › items[4] › stem_zh[2], B4U8 › exercises › items[4] › stem_zh[3]  
stem_zh[2] keys 下, which is not a unit character, and 停一会（儿） fits the blank as well. stem_zh[3] keys 引, an extension character, in a core-stream item. Core 顺 and 终 and must-know 顺序 and 鼓励 reach no item.  
*Fix:* stem_zh[2] → 演讲要有开始、中间、最后，说话要有＿＿序。（顺） stem_zh[3] → 这次演讲比赛，他最＿＿拿了第一名。（终） Keep 吸引住 for the L items.

ANSWER: 同意，但新 stem 仍要改：“演讲要有开始、中间、最后”——结构名称是“开头、中间、结尾”，“开始/最后”是时间词，不能当段落名。建议：演讲要有开头、中间和结尾，说话要有＿＿序。（顺）

#### R3-B08-D2-011 · minor
B4U5 › review › say_prompts[3], B4U6 › review › say_prompts[3], B4U7 › review › say_prompts[3], B4U8 › review › say_prompts[3]  
The recycle_words pattern continues. In U5–U8, say_prompts 0–2 use none of the fourteen listed words, except U6 prompt[0] (申请信 contains 申请) and U8 prompt[0]–[1] (none).  
*Fix:* Anchor prompt[0] on the listed words, e.g. U5 → 上一课你说的那件老东西，是你们家的传统吗？它有多少年的历史？ U8 → 上一课你写的作品，好在哪儿？是描写、比喻，还是韵律？

ANSWER: 方向对。U5 有两处问题：一件东西不能是“传统”（类别不搭），且“老东西”在汉语里也指人、带贬义，宜作“老物件”。建议：上一课你说的那件老物件，是你们家传下来的吗？它有多少年的历史？ U8 的“是描写、比喻，还是韵律？”三者都是可以赞的方面，不算错，加“好在”更清楚：好在描写、比喻，还是韵律？

#### R3-B08-D2-012 · minor
B4U8 › i_can › statements[3], B4U7 › exercises › items[6], B4U5 › vocabulary › must_know[0]  
首先 is taught as a vocabulary row but appears in no sentence in the unit: not in the 课文, the models, the reading or any item stem (only in the items[12] English criterion). The i_can line claims the student can use it. Separately, B4U5 must-know 学习 and core 习 reach no item.  
*Fix:* B4U8 课文 ¶1 → 王老师说：“首先，第一句就要把人吸引住…” and add 首先 to the items[5] bank. B4U5 items[3] or [5]: add 学习 stem.

ANSWER: “首先，第一句就要把人吸引住”不是病句，但“首先”和“第一句”叠在一起读着绕，也没真正示范 首先 的篇章用法。建议把 首先 用在篇章层面：写演讲稿，首先要想清楚说什么。

#### R3-B08-D3-010 · minor
B4U6 › exercises › items[9] › questions_zh[2], B4U6 › extension › reading › paragraphs_zh[4], B4U8 › text › paragraphs_zh[4], B4U8 › extension › reading › paragraphs_zh[2], B4U5 › characters_core › cards[6] › etymology › zh, B4U6 › characters_core › cards[7] › etymology › zh  
Sentence-level faults in U6 and U8:
- U6 items[9]: 给了哪两个道理 — 道理 is a principle; a reason is 理由.
- U6 reading ¶4: 是他给我的愿 → 心愿 / 愿望.
- U8 ¶4: 用手做了一个“好” for a thumbs-up.
- U8 reading ¶2: 心里那一块重的东西…就下来了 — the idiom is 心里的石头落了地.
- 走 for water or steam on the 经 card (水在地下…直直地走) and the 融 card (白气…走着走着).  
*Fix:* …他说了哪两个理由？ · 是他对我的心愿 · 小红在下面对他竖起了大拇指（大拇指 glossed） · …我心里的那块石头一下子落了地 · 水在地下一条一条直直地流 · 白气飘着飘着就…（飘 s_support）

ANSWER: 三处成立、一处要改：“是他对我的心愿”——“对……的心愿”搭配不成立（心愿是本人的愿望），应作“是他心里对我的期望”；“水在地下一条一条直直地流”宜作“顺着一条条细缝往上流”；“下面”建议统一作“台下”。

#### R3-B08-D3-011 · minor
B4U5 › speaking › model › pinyin, B4U5 › characters_core › cards[2] › example_sentence › pinyin, B4U5 › characters_core › cards[12] › example_sentence › pinyin, B4U6 › activity › say_model › pinyin, B4U7 › characters_core › cards[3] › example_sentence › pinyin, B4U7 › characters_core › cards[8] › example_sentence › pinyin, B4U7 › speaking › model › pinyin, B4U8 › speaking › model › pinyin, B4U8 › extension › cards[2] › example_sentence › pinyin, B4U8 › extension › cards[4] › example_sentence › pinyin, B4U7 › recite › lines[0] › pinyin  
Verb + complement split against LEDGER-0296: 做出来, 写完, 做完, 带过来, 表达出来, 看下去, 听出来, 吸引住, 说完 are written as two words throughout U5–U8. In the B4U7 recite, 李杜 (Li Bai and Du Fu) is lower-case lǐ dù.  
*Fix:* zuòchūlai · xiěwán · zuòwán · dàiguòlai · biǎodáchūlai · kànxiàqu · tīngchūlai · xīyǐnzhù · shuōwán · Lǐ Dù.

ANSWER: 同意：动词+补语连写（zuòchūlai、xiěwán、kànxiàqu 等）；李杜 作 Lǐ Dù。

#### R3-B08-D3-012 · minor
B4U5 › characters_core › cards[3] › etymology, B4U5 › characters_core › cards[5] › etymology, B4U5 › characters_core › cards[8] › etymology, B4U6 › characters_core › cards[3] › etymology, B4U7 › characters_core › cards[7] › etymology, B4U8 › characters_core › cards[6] › etymology  
Documented tags on analyses that are folk or rest on a phonetic:
- 职, 聘: the ear is read as 'listening to the man you hire / recording what you hear'; in 職 and 聘 the 耳 story is not attested.
- 司: 'a hand over a mouth' is one reading among several.
- 己: 'the cord used for keeping records, so what one records inwardly' is invented.
- 情: 青 is the phonetic; 'untouched new growth, so what is in the heart unlearned' gives it a meaning.
- 始: 台 is the phonetic; 'everyone comes from a mother' is a story.  
*Fix:* Retag mnemonic, or rest each on the attested phonetic (情: 忄 + 青 for sound; 始: 女 + 台 for sound).

ANSWER: 同意，情（忄+青）、始（女+台）按声符重写，或标为记忆法。

#### R3-B08-D3-013 · minor
B4U6 › characters_core › cards[7] › etymology › zh  
LEDGER-0196 records '融 card names 虫 as phonetic'. The card still does not: neither zh nor en says 虫 gives the sound, and the story is built on the cauldron's steam alone.  
*Fix:* …右边的“虫”表示读音。

ANSWER: 同意，补上“右边的‘虫’表示读音”。

#### R3-B08-D7-003 · minor
B4U6 › culture › body_en  
The English still addresses the class as the grandchildren of migrants. LEDGER-0192 rewrote the Chinese to 你们家里第一个来到这里的人，有的是祖父母，有的是父母，也有的就是你自己, so that students who are themselves migrants are included. The English also drops 行李卷 (the bedroll the zh contrasts with books).  
*Fix:* 'The first person in your family to come here might have been a grandparent, a parent, or you yourself. It was another age: they came by plane, not by ship, carrying books rather than a bedroll. But the road was the same road: from one home to another.'

ANSWER: 同意：英文改成“家里第一个来到这里的人”，并把 行李卷（bedroll）写回去。

#### R3-B08-D7-004 · minor
B4U8 › culture › body_en  
The English omits the Australian passage LEDGER-0200 added to the Chinese (学校的礼堂、课堂上的辩论、每年的中文演讲比赛; 你只有三分钟…就看你的第一句话), and it invents a detail ('three seconds') that the Chinese does not have.  
*Fix:* '…is thinking about what you have just said. Here, the platform is the school hall, a class debate, the annual Chinese speech competition. The stage is different; the job is the same. You have three minutes, and whether people want to keep listening depends on your first sentence.'

ANSWER: 同意：英文补上澳大利亚的段落（学校礼堂、课堂辩论、中文演讲比赛），删掉中文没有的“three seconds”。

#### R3-B08-D3-014 · observation
B4U6 › culture › body_zh, B4U4 › culture › body_zh  
The same decade is written with 零 in B4U6 and 〇 in B4U4. Year digits take 〇 (GB/T 15835).  
*Fix:* 一八五〇年代 in B4U6.

ANSWER: 同意，年份用 〇：一八五〇年代。

### Batch 9

#### R3-B09-D4-001 · major
B2U7 › culture › terms[6], B2U7 › exercises › items[2] › pairs[8] › right  
农历 is still glossed 'the moon calendar' in the B2U7 culture term and in the match item that keys it. The unit's own vocabulary row, B1U8 and B3U8 all say 'the lunar calendar'.  
**Also covers:** R3-B04-D3-004 (same problem, raised in another batch — one answer settles all)
*Fix:* Both → 'the lunar calendar'.

ANSWER: 同意，两处都改 'the lunar calendar'（与 B1U8、B3U8 及本单元词汇行一致）。

#### R3-B09-D4-002 · major
B2U4 › exercises › items[2] › pairs[1] › right, B2U4 › characters_core › cards[6] › example_sentence › en, B2U4 › characters_core › cards[6] › etymology › en, B2U4 › speaking › model › en, B3U1 › exercises › items[12] › stem_en[2], B4U2 › characters_core › cards[9] › example_sentence › en  
足球 is 'soccer' at every vocabulary row and compound (B1U4, B2U4), but the B2U4 match item keys 'football, soccer', and five English strings still say 'football' for 足球 or 踢足球: the 踢 card's example and etymology, the B2U4 speaking model, a B3U1 translate stem, and the B4U2 球迷 card. In the same unit the culture block uses 'Australian Rules football' for 澳式足球.  
**Also covers:** R3-B03-D3-007, R3-B05-D6-003 (same problem, raised in another batch — one answer settles all)
*Fix:* Every 'football' that stands for 足球 → 'soccer'; match pair → 'soccer'; B3U1 stem → 'We often play soccer in the park.'; B4U2 → 'a long-time sports fan'. Leave 'Australian Rules football' as it is.

ANSWER: 同意：凡指 足球 的 'football' 一律改 'soccer'，'Australian Rules football'（澳式足球）保留。

#### R3-B09-D4-003 · minor
B1U3 › culture › terms[1], B1U3 › culture › terms[2], B2U6 › culture › terms[6], B2U6 › exercises › items[2] › pairs[8] › right, B1U8 › exercises › items[2] › pairs[3] › right, B1U8 › exercises › items[2] › pairs[8] › right, B2U3 › culture › body_en, B4U2 › culture › body_en  
The New Year cluster still drifts outside the vocabulary rows. 过年: 'to see in the Chinese New Year' (B1U3) against 'to celebrate the New Year' everywhere else. 红包: 'a red envelope' (B1U3 term, B2U6 term and match key) against 'a red packet' (B1U8, B2U6 row, B3U8). 春联: 'door couplets' in the B1U8 match key. 压岁钱: 'New Year money' in the B1U8 match key. body_en in B2U3 and B4U2 says 'Chinese New Year' where the series name is 'Spring Festival'.  
*Fix:* 过年 → 'to celebrate the New Year'; 红包 → 'a red packet' (the culture terms may keep their explanation after it: 'a red packet — money inside a red envelope'); 春联 → 'Spring Festival couplets'; 压岁钱 → 'New Year money given to children'; body_en 'Chinese New Year' → 'Spring Festival'.

ANSWER: 同意。补一处：红包 定为 'a red packet' 后，'a red envelope' 只保留在解释里（'a red packet — money inside a red envelope'）。

#### R3-B09-D4-004 · minor
B1U8 › culture › terms[6], B1U8 › culture › terms[6] › pinyin, B3U8 › vocabulary › rows[24], B3U8 › culture › terms[0], B3U8 › extension › cards[0] › compounds[0]  
The B1U8 term glosses 元宵节 as 'fifteen days after New Year' — off by one, since it falls on the fifteenth day counting New Year's Day as the first, and with no lunar reference. B3U8 glosses it 'Lantern Festival' with no date. The pinyin also differs: Yuánxiāo Jié (B1U8) against yuánxiāojié (three places in B3U8).  
*Fix:* Gloss at both bands: 'the Lantern Festival — the 15th day of the first lunar month'. Pinyin: Yuánxiāojié (see R3-B09-D4-006).

ANSWER: 同意。英文建议带上中文的“正月十五”，比纯数字更能对上课文：'the Lantern Festival — 正月十五, the 15th day of the first lunar month'。

#### R3-B09-D4-005 · minor
B2U8 › vocabulary › rows[76], B2U1 › vocabulary › rows[16], B2U6 › vocabulary › rows[55], B2U6 › vocabulary › rows[72]  
At B2U8, the word 时候 is glossed 'when, at the time of', which is the gloss of the pattern ……的时候 (B2U6 rows[72]). Everywhere else 时候 is 'a time, a moment'.  
**Also covers:** R3-B04-D3-018 (same problem, raised in another batch — one answer settles all)
*Fix:* B2U8 rows[76] → 'a time, a moment' — or re-key the row as ……的时候 if the unit's text uses the pattern.

ANSWER: 同意：时候 回到 'a time, a moment'；如果课文用的是“……的时候”，就把这一行改成 ……的时候 另立。

#### R3-B09-D4-006 · minor
B1U8 › vocabulary › rows[1], B1U8 › characters_core › cards[2] › compounds[2], B2U7 › vocabulary › rows[12], B2U7 › characters_core › cards[6] › compounds[1], B1U8 › vocabulary › rows[17], B1U8 › characters_core › cards[6] › compounds[0], B1U8 › vocabulary › rows[16], B1U8 › culture › terms[5], B2U1 › culture › terms[6], B2U2 › vocabulary › rows[45], B2U3 › characters_core › cards[0] › compounds[1], B2U4 › vocabulary › rows[22], B2U5 › vocabulary › rows[63], B2U7 › vocabulary › rows[62], B2U5 › characters_core › cards[2] › compounds[2], B3U5 › vocabulary › rows[15], B3U8 › vocabulary › rows[21], B3U8 › vocabulary › rows[22], B3U8 › characters_core › cards[1] › compounds[1], B3U6 › culture › terms[2], B1U8 › characters_core › cards[1] › example_sentence › pinyin, B3U4 › text › turns[9] › line_pinyin, B4U6 › speaking › model › pinyin  
Seventeen words are romanised two ways across bands. Split against joined: guò nián / guònián (过年, seven places split), lóng nián (龙年), wǔ lóng (舞龙), bài nián (拜年, B1U8), chū qù (出去, B2U2), shēng qì (生气, B2U3), tiào wǔ (跳舞, B2U4), shàng bān (上班, B2U5), hé biān (河边, B2U7), wǔ yuè (五月, B2U1), Zhōngguó rén (中国人, three places). Neutral tone: jìzhu (记住, B3U5) against jìzhù. Capitals: Nán Ào against Nán'ào (南澳); zhōngqiūjié, duānwǔjié, qīxī, yuánxiāojié (B3U8) and hànzì (B3U6) in lower case where B2U7, B3U5 and B4U4 capitalise festival names and 汉字.  
*Fix:* One form each: guònián, lóngnián, wǔlóng, bàinián, chūqù, shēngqì, tiàowǔ, shàngbān, hébiān, wǔyuè, Zhōngguórén, jìzhù, Nán'ào, Zhōngqiūjié, Duānwǔjié, Qīxī, Yuánxiāojié, Hànzì. The build could check that every vocabulary word has one romanisation series-wide.

ANSWER: 方向对，但要先定轻声政策：清单里 来 一律轻声（chuánxiàlai 等），却把 记住 定成 jìzhù（住 全调），同一政策下应作 jìzhu。另：五月 连写成 wǔyuè 后，日期“五月五日”是否写成 wǔyuè wǔrì 要一起定。

#### R3-B09-D4-007 · minor
B1U8 › vocabulary › rows[24], B3U8 › vocabulary › rows[7]  
The same meal is taught under two names in two bands with nothing linking them: 年夜饭 'New Year's Eve dinner' (B1U8) and 团圆饭 'the reunion dinner' (B3U8). A child who met 年夜饭 in Book 1 is not told that 团圆饭 is the same dinner.  
*Fix:* B3U8 rows[7] → 'the reunion dinner on New Year's Eve (also called 年夜饭)'.

ANSWER: 同意，加“(also called 年夜饭)”把两个词连起来。

#### R3-B09-D4-008 · minor
B2U1 › culture › glossed[0], B2U4 › vocabulary › rows[47], B2U8 › vocabulary › rows[14]  
The B2U1 gloss promises 比 'taught in full at Unit 8', but B2U4 already teaches it as a vocabulary row ('to compare; than'). The pattern is introduced in U4 and re-taught in U8 with a slightly different gloss.  
*Fix:* B2U1 → 'compared with (taught in Unit 4)'; give B2U4 and B2U8 one gloss: 'than; compared with'.

ANSWER: 同意：B2U1 改成“compared with (taught in Unit 4)”，B2U4 与 B2U8 统一用 'than; compared with'。

#### R3-B09-D4-009 · minor
B2U8 › characters_core › cards[4] › compounds[0]  
One occurrence of 和 still carries the thin gloss 'and'; all fourteen vocabulary rows in Bands 1–2 say 'and; with'.  
*Fix:* → 'and; with'.

ANSWER: 同意，改成 'and; with'。

---
## Part 4 · Confirmations

Checked and judged sound; recorded so later rounds can tell a considered decision from a missed item. Blank = confirm.

#### R3-B01-D2-002
B1U1 › exercises › items[4]  
你 and 您 both fit grammatically in stems 3 and 4; the key is fixed only by the unit's own rule that a teacher is greeted with 您好.

ANSWER:

#### R3-B01-D2-006
B1U2 › exercises › items[3]  
有 fits stem 2 as well as 没有; the one-use rule and stem 1 (＿＿一个哥哥 cannot take 没有 naturally) close it.

ANSWER: 结论（key = 有）可以，但理由要换：“＿＿一个哥哥 cannot take 没有 naturally”不成立——“他没有一个哥哥”是地道汉语（强调一个都没有）。真正排除 没有 的应是 stem 2 的 有/没有 对照加上 one-use rule。

#### R3-B01-D2-008
B1U3 › exercises › items[3]  
Two blanks share the answer 十.

ANSWER:

#### R3-B01-D2-009
B1U4 › exercises › items[3] › stem_zh[0]  
大/小 could be reversed; the key relies on a younger brother having smaller hands.

ANSWER:

#### R3-B02-D2-009
B1U7 › speaking › model  
The speaking model is spoken by 明明, but the unit's 课文 narrator is explicitly not 明明 (¶2: 明明坐在我的后面). The model therefore retells the lesson text in a different person's voice, with a different schoolbag — 两本中文书 against the 课文's 三本.

ANSWER:

#### R3-B02-D2-010
B1U5 › exercises › items[3], B1U6 › items[3], B1U7 › items[4], B1U8 › items[3]  
Four fill/choose items run more blanks than bank entries (or four blanks over four options) without stating a reuse rule. Checked against Calibration A and B and dismissed in all four.

ANSWER:

#### R3-B02-D2-011
B1U5 › exercises › items[9], B1U6 › items[3], B1U7 › items[1], B1U8 › items[1]  
Stream-L-tier vocabulary appears inside core-stream exercise items — 知道 (U5 item 9), 让 (U6 item 3 stem 4), 椅子 (U7 items 1 and 2), 压岁钱 (U8 items 1 and 2).

ANSWER:

#### R3-B03-D2-012
B2U2 › exercises › items[6]  
我们教王老师中文 is also grammatical; only world knowledge rules it out (class 9).

ANSWER:

#### R3-B03-D2-013
B2U1 › exercises › items[1], B2U2 › exercises › items[1], B2U3 › exercises › items[1], B2U4 › exercises › items[1]  
Judged per LEDGER-0016. In all four units both questions are answerable from sound alone, and each has its answer in exactly one script sentence. Stated exceptions are filed separately: U3's third sentence is not from the unit, and U4's first question conflicts with the 课文. The child needs the printed page only to read the questions.

ANSWER:

#### R3-B04-D2-009
B2U7 › exercises › items[4], B2U7 › exercises › items[10]  
Both items run five blanks over four bank entries, reusing one entry (过, 节), and neither says so. B2U6 item 3 states its reuse explicitly (卖用两次) and B2U8 item 3 states its own (可以用两次). The band has no consistent convention.

ANSWER:

#### R3-B04-D2-010
B2U5 › exercises › items[10]  
Two options over four stems, keyed 条 个 条 个. This is Calibration B (binary choice), and LEDGER-0224 confirmed it.

ANSWER:

#### R3-B04-D2-011
B2U5 › exercises › items[1], B2U6 › exercises › items[1], B2U7 › exercises › items[1], B2U8 › exercises › items[1]  
Judged per LEDGER-0016. In U5–U8 both questions are answerable from sound alone, each from a single script sentence, and every key agrees with the script (cold pass produced all eight). The printed page is needed only to read the questions. U6's pronoun shift is filed separately (R3-B04-D2-007).

ANSWER:

#### R3-B04-D7-005
B2U7 › extension › reading › paragraphs_zh[3]  
Child-appropriateness: the reading now states that 屈原 jumped into the river. The decision is recorded — LEDGER-0105 reviewed the handling and kept it at story distance — so this is noted, not raised.

ANSWER:

#### R3-B05-D2-013
B3U1 › exercises › items[5], B3U2 › exercises › items[4], B3U3 › exercises › items[5], B3U4 › exercises › items[5]  
Four binary choose items run more stems than options (4, 5, 3×2, 4). This is Calibration B. Every stem was answered on the cold pass and matched the key.

ANSWER:

#### R3-B05-D2-014
B3U3 › exercises › items[4], B3U4 › exercises › items[4]  
Both fill-blank items resolve by elimination once their counts are read: 坐/乘 are separated because 乘 must fill ＿＿客, and 西 is the only direction left for B3U4 stem_zh[3]. Cold pass reached both keys.

ANSWER:

#### R3-B05-D2-015
B3U3 › exercises › items[7]  
Each stem admits a second grammatical order (我们去机场坐汽车; 爷爷去买菜骑自行车; 两三个小时坐火车就到了), but each alternative either changes the meaning into something absurd or is marginal, and all three keys are 课文 sentences.

ANSWER: 结论同意，但“absurd / marginal”说得过重：“我们去机场坐汽车”“两三个小时坐火车就到了”都是自然的独立句，只有“爷爷去买菜骑自行车”确实勉强（状语后置）。建议在 answer_note 里直接写“按课文语序排”，不要靠“另一序荒谬”来撑。

#### R3-B05-D7-007
B3U1 › recite, B3U2 › recite, B3U3 › recite, B3U4 › recite, B3U4 › text › turns[3], B3U4 › culture › body_zh, B3U4 › text › turns[9] › line_zh  
Checked and found sound: the four recite pieces (贾岛, original rhyme, 李白, 贺知章) against the standard texts, their pinyin, and each gloss against the Chinese; B3U4's figures (China 1.4 billion; Australia twenty-odd million; Shanghai's population about Australia's — 24.9 million at the 2020 census; Beijing over twenty million) and the Canberra account (site chosen 1908, city founded 1913 between the two rivals). B3U4 turns[9]'s 所以 linking the reversed north–south temperatures to the reversed seasons was re-read under LEDGER-0237; no new evidence.

ANSWER:

#### R3-B06-D2-011
B3U5 › exercises › items[4], B3U7 › exercises › items[5], B3U8 › exercises › items[3], B3U8 › exercises › items[4]  
Checked and determinate: U5 items[4] resolves once its one-use rule is read (LEDGER-0143); U7 items[5] is a binary sort in which every stem is plainly one side; U8 items[3] six words for six blanks, each blank taking one word only; U8 items[4] four festivals for four stems.

ANSWER:

#### R3-B06-D7-009
B3U5 › recite, B3U6 › recite, B3U7 › recite, B3U8 › recite, B3U8 › exercises › items[9] › stem_zh, B3U8 › extension › cards[3] › etymology  
Checked and sound: 乞巧 (林杰, 唐), 春晓 (孟浩然, 唐; 'thirteen hundred years' holds), 元日 (王安石, 宋; the Book 1 re-encounter is signalled in follow_along[0]) against standard texts, pinyin and glosses; the 电脑歌 text and rhyme; the three-hour China–Melbourne gap at Spring Festival (AEDT UTC+11 against UTC+8); the westward origin of lions in China.

ANSWER:

#### R3-B07-D2-010
B4U1 › exercises › items[3], B4U1 › exercises › items[6], B4U2 › exercises › items[3], B4U2 › exercises › items[4], B4U2 › exercises › items[5] › stem_zh[0], B4U2 › exercises › items[6], B4U3 › exercises › items[3], B4U3 › exercises › items[4], B4U4 › exercises › items[3], B4U4 › exercises › items[6], B4U4 › exercises › items[7], B4U1 › speaking › model › zh  
Checked and sound. Cold answers matched the keys with no second fit in U1 items[3], [6]; U2 items[3], [4], [6]; U3 items[3], [4]; U4 items[3], [4], [6], [7]. U2 items[5] stem_zh[0] takes 明星 as well as 广告, but stem_zh[1] takes only 明星, so the stated one-use rule resolves it — calibration A, legitimate. All four items[8] carry answer_note. In the U1 speaking model, 也 joins two drawbacks and is correct; it is not the contrastive 也 John replaced in LEDGER-0166. No 他/她 stands for a 我 narrator in any U1–U4 question or key.

ANSWER:

#### R3-B07-D6-003
B4U2 › culture › body_zh, B4U4 › text › paragraphs_zh[2], B4U4 › culture › body_zh, B4U3 › extension › reading, B4U1 › text › paragraphs_zh[5]  
D6 done right: the Spring Festival Gala time gap (AEDT UTC+11 against UTC+8 in January–February, three hours); Tang Chang'an's foreigners set against Melbourne; the goldfields, Little Bourke Street, Ballarat and Bendigo; a Melbourne food bank; the Victorian subject-choice and trade pathway.

ANSWER:

#### R3-B07-D7-010
B4U1 › recite, B4U2 › recite, B4U3 › recite, B4U4 › recite, B4U2 › culture › body_zh, B4U3 › culture › body_zh, B4U4 › exercises › items[9] › stem_zh, B4U4 › culture › body_zh  
Checked and sound: 登飞来峰 (王安石, 宋; 自缘 per LEDGER-0307), 题西林壁 (苏轼, 宋), 悯农其一 (李绅, 唐; 'twelve hundred years' holds for c. 800), 乌衣巷 (刘禹锡, 唐) against standard texts, with pinyin and glosses; the Gala running past midnight (LEDGER-0174); Shanghai as the first city with compulsory sorting (2019); the Forbidden City's six centuries (1420); the 1974 well-digging discovery and the 2019 Melbourne exhibition; 1850s Guangdong arrivals in the tens of thousands.

ANSWER:

#### R3-B08-D2-013
B4U5 › exercises › items[3], B4U5 › exercises › items[5], B4U5 › exercises › items[6], B4U6 › exercises › items[3], B4U6 › exercises › items[5], B4U6 › exercises › items[6], B4U7 › exercises › items[3], B4U7 › exercises › items[6], B4U7 › exercises › items[7], B4U8 › exercises › items[5], B4U8 › exercises › items[6], B4U8 › exercises › items[7]  
Checked and sound on a blind cold pass: U5 items[3], [5]; U6 items[3], [5] (the most-exact-word stem resolves to 华裔 on the 课文's own definitions); U6 items[6]; U7 items[3], [6], [7]; U8 items[5], [6], [7]. U8 items[7] stem_zh[2] admits 好听比清楚更重要 grammatically, but the 课文 settles it. All four items[8] carry answer_note. U5 items[6] is ruled accept-as-designed (LEDGER-0248) and was re-read only.

ANSWER:

#### R3-B08-D7-005
B4U6 › recite, B4U6 › i_can › statements[4], B4U6 › take_home › tracks[0] › days[3], B4U6 › recite › lines[1] › pinyin  
Checked against LEDGER-0317, not re-raised. For the fix pass: (1) the replacement must also carry through recite.follow_along, appreciation_prompt, i_can[4] (zh and en) and take_home tracks[0] days[3], since all name 回乡偶书. (2) B4U6 recite.title_en already reads 'Coming Home, Written on the Spot' — the title 0317 assigns to B3U4 — while i_can[4] and the take-home still say 'Coming Home'. (3) lines[1] pinyin gives 'shuāi / cuī', whereas LEDGER-0138 adopted shuāi with a teacher note at both occurrences; B3U4's copy should be checked when 0317 is applied.

ANSWER:

#### R3-B08-D7-006
B4U5 › recite, B4U7 › recite, B4U8 › recite, B4U6 › culture › body_zh, B4U8 › culture › body_zh, B4U5 › culture › body_zh  
Checked and sound: 冬夜读书示子聿 (陆游, 宋, written 1199 in his seventies; 'an old man on a winter night, for his son' holds), 论诗其二 (赵翼, 清; 'a thousand years' from 李杜 to 赵翼 holds), 别董大 (高适, 唐), with texts, pinyin and glosses; the 1855 poll tax and the Robe landings (LEDGER-0307); 说书 and 相声 as described; the 科举's exclusion of women (applied under LEDGER-0189). The Chinese of these ruled culture blocks was read for facts only.

ANSWER:

#### R3-B09-D4-011
B1U2 › vocabulary › rows[19], B1U4 › vocabulary › rows[18], B1U4 › vocabulary › rows[22], B2U6 › vocabulary › rows[14], B2U1 › vocabulary › rows[23], B2U6 › vocabulary › rows[15], B1U8 › vocabulary › rows[52], B2U1 › vocabulary › rows[56], B2U1 › culture › terms[6], B2U7 › vocabulary › rows[40], B1U2 › vocabulary › rows[6], B1U8 › vocabulary › rows[30], B4U4 › culture › glossed[8], B4U6 › vocabulary › rows[9]  
Checked and not findings: 大/小 'big; older' vs 'big' (sense added at first need); 毛 'hair, fur' vs 'ten cents'; 分 'minute' vs 'a cent'; 了 change-of-state (B1U8) vs completed action (B2U1) — LEDGER-0012's deliberate split; 五月五日 'the fifth of May' in B2U1's date-order lesson vs 'the fifth of the fifth month' for 端午 in B2U7 — two calendars on purpose; 爷爷 'grandad' vs 'grandfather', both keeping the paternal side (LEDGER-0064); 华人 glossed for its context in B4U4. Of the 137 words whose English differs between units, the rest differ only by an article, word order or register ('a friend' / 'friend', 'tall, high' / 'high, tall') and change nothing.

ANSWER:

---
## Part 5 · Already settled or merged (no answer needed)

- **R3-B05-D7-006** — settled by LEDGER-0317 (applied in the close-out pass: B3U4 title, B4U6 recite → 王维《九月九日忆山东兄弟》).
- **R3-B05-D3-009** — settled by LEDGER-0318 (line_pinyin kept as data, not rendered in Bands 3–4; no content change).
- **R3-B04-D3-004** — same problem as R3-B09-D4-001; your answer there covers it.
- **R3-B03-D3-007** — same problem as R3-B09-D4-002; your answer there covers it.
- **R3-B05-D6-003** — same problem as R3-B09-D4-002; your answer there covers it.
- **R3-B04-D3-018** — same problem as R3-B09-D4-005; your answer there covers it.

*Casey Foundation Chinese School Inc — textbook QA, Round 3.*
