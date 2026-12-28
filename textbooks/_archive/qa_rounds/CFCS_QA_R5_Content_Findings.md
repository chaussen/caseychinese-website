# CFCS R5 — Content and Idiomaticity Review

**Series:** CFCS Chinese, Books 1–4 (32 units). **Date:** 14 December 2026. **Scope:** Mandarin idiomaticity, grammar, pinyin, English translation, factual/cultural accuracy, exercise correctness, level fit, internal consistency. **Out of scope:** block counts, budgets, exercise-kind naming, vocabulary duplicates, review scope — these are in CFCS_QA_R5_Structure_Audit.md.

**Findings:** 94 total — 6 blockers, 29 major, 59 minor. All 32 units were read in full; 6 blockers and 12 majors were re-checked against the JSON before this report was written.

| Band | Blocker | Major | Minor | Total |
|---|---|---|---|---|
| B1 | 1 | 10 | 12 | 23 |
| B2 | 2 | 8 | 14 | 24 |
| B3 | 1 | 6 | 16 | 23 |
| B4 | 2 | 5 | 17 | 24 |

| Category | Count |
|---|---|
| idiom | 21 |
| exercise | 17 |
| grammar | 13 |
| pinyin | 13 |
| fact | 10 |
| consistency | 9 |
| translation | 9 |
| level | 2 |

## 0. Bottom line

The series is linguistically ambitious and mostly well written, but it has **six blocking errors** and **twenty-nine major errors** that a student or teacher would hit in normal use. The pattern is not “bad Chinese”; it is **editorial drift between parallel artefacts**: the pinyin line and the character line, the text and the speaking model, the exercise stem and its key, the Chinese and the English, one unit and the next.

The six blockers are all small, local and fixable:

1. **B1U3** teaches 卡片 with 个 in seven items while the unit text prints 十张卡片 three times.
2. **B2U4** glosses 世界 as tiānxià (天下) while the same page’s glossed list prints shìjiè.
3. **B2U1** glosses 十分 as “ten past (the hour)”; 十分 is “very/quite”, and “ten past” needs 十点十分.
4. **B3U8** glosses 反过来 as “upside down”; the unit’s own text correctly uses 倒过来.
5. **B4U4** marks the true statement 王老师写了四个朝代的名称 as false.
6. **B4U5** asks students to fill 聘 into 这家书店在招聘＿＿店员, producing 招聘聘店员.

None of these needs a rewrite of a unit. All six need a fix before the book is used.

The major findings cluster into seven patterns:

- **Pinyin does not transcribe the characters** in five findings (six lines): B1U5, B1U7, B2U6, B2U8 (twice), B3U2. A beginner reading along is given a different sentence.
- **Keys contradict the text or the stem** in six places (B1U3 colour stem, B1U8 马年/龙年, B2U2 听, B2U5 rubric, B4U4 朝代, B4U5 招聘).
- **Quantities and identities drift** between parallel passages (B1U2/U3 小红’s family 5 vs 7; B1U7 three vs two books; B2U4 twenty students vs three teams of three or four; B2U4 他/她 for 王老师).
- **The English and Chinese say different things** in five places (B2U1 time zone, B2U4 个头 as age, B3U7 three vs four bins, B4U4 个头 as age, B4U8 气口 vs 一口气).
- **Duplicated clauses left in the text** in three places (B3U4 南方 sentence, B3U7 可是它还在, B4U5 但是…但是).
- **Cultural facts are over-explained or wrong** in seven places (八/发 as a sound pun, 手足 as siblings, 年夜饭 on 春节 day, 年糕 as “growing up”, 首都 as “most important city”, 澳式足球’s name derived from hand use, and the Victorian bins).
- **Measure words and collocations** in the expected places (卡片 个/张, 一个电脑/电视, 十分, 反过来, 做过工, 去及格, 说明明).

The full list is below. Fix order is in section 7.

## 1. Method

Four reviewers, one per book, read all eight unit digests in full (10–20 KB each). Each digest contained the unit’s vocabulary, character cards with etymology, text and pinyin, culture body and terms, all twelve exercises with answers, activity, speaking model, i_can, take-home, extension reading, writing task and recitation. Reviewers were told to quote the exact line, explain the problem concretely, and give a specific fix; to exclude structural/template issues; and to prefer one pattern finding with two or three examples over ten duplicates.

The six blockers and twelve majors were then re-checked by reading the source JSON directly (not the digest). Where a finding depended on a claim about the wider series (class size, 王老师’s gender, 小红’s family), the relevant unit was checked too. Findings that could not be reproduced were dropped; the main casualty was a claim that 南京 is “not in the south”, which is not defensible enough to file.

## 2. Blockers (verified)


### R5-C003 · B1U3 · exercise · grammar

**Quote:** 写：我有＿＿个卡片。／我有十个卡片。／明明有几个卡片？

**Issue:** 卡片 takes the measure word 张 — the unit's own text prints 十张卡片 three times (我有十张卡片。／三张是红色的…) — yet seven items pair it with 个: Ex 6 reorder pieces 十/个/有/我/卡片 with key 我有十个卡片; Ex 8 明明有几个卡片？; Ex 10 写：我有＿＿个卡片。 keyed 我有十个卡片。; the writing task 你有几个卡片？; Take-home Day 5 我有＿＿个卡片; the writing scaffold 我有＿＿个卡片。; and the Activity minimum prints 我有……张 in Chinese but 我有…个 in English. The unit teaches the wrong measure word while modelling the right one.

**Fix:** Replace 个 with 张 throughout (我有十张卡片／明明有几张卡片？／我有＿＿张卡片／你有几张卡片？／＿＿张是红色的), change Ex 6's piece 个 to 张 so the reorder yields 我有十张卡片, and make the Activity minimum read 我有……张 in both languages.

### R5-C024 · B2U1 · vocab · pinyin

**Quote:** 十分 shí fēn — ten past (the hour)

**Issue:** 十分 is not “ten past the hour”. On its own 十分 is the adverb “very / quite” (十分好), and “ten past” only exists inside a clock phrase: 十点十分. The error is repeated in the character table for 分 (“十分(ten past (the hour))”). Students will produce 现在十分 meaning “it is ten past”, which is not Chinese.

**Fix:** Gloss 十分 as “very, quite (formal)”, and illustrate the clock sense with a full phrase: 十点十分 shí diǎn shí fēn — ten past ten. In the 分 character row, replace the example pair with 十分(ten minutes) and 八点十分(eight ten).

### R5-C031 · B2U4 · culture · pinyin

**Quote:** 世界 tiānxià — the world

**Issue:** The culture term list gives 世界 the pinyin “tiānxià”, which is the reading of a different word (天下). 世界 is shìjiè. The same unit's glossed list even prints “世界 shìjiè — the world”, so the two lines contradict each other. A student who memorises the term list learns a wrong reading for one of the most frequent words in the unit.

**Fix:** Change the entry to “世界 shìjiè — the world”. If 天下 is wanted as a separate item, list it separately as “天下 tiānxià — all under heaven; the world”.

### R5-C066 · B3U8 · vocab · idiom

**Quote:** 反过来 fǎnguòlai — the other way up; upside down

**Issue:** 反过来 means 'the other way round; conversely', not 'upside down'. The unit's own main text uses the correct word — “福”字要倒过来贴。 — but the vocabulary entry, the comprehension question (““福”字为什么要反过来贴？”) and exercise 11's model answer (““福”字要反过来贴。”) all teach 反过来 as 'upside down'. Students will say 反过来贴 for an upside-down 福, which no Chinese speaker says.

**Fix:** Gloss 反过来 as 'the other way round; conversely' (or drop it) and add 倒过来 dàoguòlai — 'upside down' as the must-know item. Change the question and exercise 11's answer to “福”字要倒过来贴。(or 倒着贴)

### R5-C078 · B4U4 · exercise · exercise

**Quote:** 王老师写了四个朝代的名称。 (true/false answer: ✗)

**Issue:** The text states the opposite: "王老师在纸上从左到右写下了几个名字：秦、汉、唐、明。她说：‘这是四个朝代。'" The statement is true, but the key marks it ✗, so a student who reads the text correctly is told they are wrong.

**Fix:** Change the item to a genuinely false one, e.g. 王老师写了五个朝代的名称。(✗), or set this key to ✓.

### R5-C082 · B4U5 · exercise · exercise

**Quote:** 这家书店在招聘＿＿店员。 (answer: 聘)

**Issue:** Filling 聘 gives "这家书店在招聘聘店员" — there is no correct answer. The blank was presumably meant to replace the 聘 inside 招聘, but 招聘 is already printed immediately before the blank.

**Fix:** 这家书店在招＿＿店员。 (answer 聘) — or keep the stem and set the answer to 周末.

## 3. Major findings

Grouped by category; full text in CFCS_QA_R5_findings.json.

### 3.1 exercise (10)

| ID | Unit | Quote | Issue | Fix |
|---|---|---|---|---|
| R5-C004 | B1U3 | 写：我喜欢＿＿色。／我喜欢红色。 | The stem already ends in 色, so the keyed answer cannot go in the blank: writing it produces 我喜欢红色色. The key answers a different stem (我喜欢＿＿。). | Either change the stem to 写：我喜欢＿＿。 or keep 我喜欢＿＿色。 and change the key to 红。 |
| R5-C012 | B1U5 | 写：我家有一只＿＿。／写：我爱＿＿。／写：它会＿＿。／写：我的＿＿很可爱。 | Four stems, three sample answers — nothing is supplied for 写：我的＿＿很可爱。 The same defect occurs in U6 Ex 10, where 写：我可以＿＿。 has no answer (keys stop after 妈妈做了菜。). A teacher marking from the key has no model for the missin… | Add the missing answers: 我的猫很可爱。 (U5 Ex 10) and 我可以吃一点。 (U6 Ex 10). |
| R5-C013 | B1U5 | 同学问：“它大不大？”“它会不会飞？”“它爱吃什么？”你只说“对”“不对”。 | The third prompt is a wh-question (它爱吃什么？) but the rules of the game allow only 对/不对, so it cannot be answered at all — the round stops there. The English keeps the same unanswerable question (“what does it eat?” … “You… | Make it a yes/no question: 它爱吃鱼吗？ (EN: does it eat fish?) — or let the answer to that one be 它爱吃…… and state that exception. |
| R5-C016 | B1U6 | 填一填：吃 · 喝 · 谢谢（有的词可以用两次以上） | The Chinese instruction offers three words, and the last blank (妈妈做了菜，我说：“＿＿！”) can only be 谢谢 — but the English instruction offers only 吃 and 喝, so a student working from the English writes 吃 and produces 我说：“吃！”. The … | Print the full option list in English in all three items: ‘Fill each blank with 吃, 喝 or 谢谢’, ‘…with 上, 下 or 坐下’, ‘…with 春, 节, 年, 红 or 您’. |
| R5-C028 | B2U2 | 上课的时候，我们＿＿，然后老师就开始讲了。（答案：听） | The keyed answer produces a sentence that contradicts itself: “上课的时候，我们听，然后老师就开始讲了” — the students cannot be listening before the teacher has begun. The item is also redundant with item 1 (“老师说，我们听”), which already uses… | Reverse the clauses so the answer 听 is logical: “上课的时候，老师开始讲了，我们就＿＿。” Alternatively change the stem to “上课的时候，我们＿＿老师说话” and keep 听. |
| R5-C037 | B2U5 | 按课文排一排，连成一句话。 | The Chinese rubric belongs to the reorder exercise (“put these in order to make a sentence”) but the task underneath is four true/false statements with 对/不对 options. A student who can read the Chinese instruction is tol… | Replace the Chinese rubric with “读课文，选一选：对 / 不对。” |
| R5-C045 | B2U8 | 填一填：矮 · 很 · 比（每个字可以用两次） | The English rubric adds 高, which appears in none of the six blanks (answers are 比/矮/比/很/很/矮). The Chinese rubric is correct and lists only three characters. Students working from the English will try to place 高 and will… | Delete 高 from the English rubric so it reads “Fill each blank with 矮, 很 or 比. Each may be used twice.” |
| R5-C048 | B3U2 | 他＿＿吃得很多。（答案：得） | The blank sits before the verb, so the keyed 得 yields 他得吃得很多 — either ungrammatical or read as děi ('he has to eat a lot'), which is not the 得-complement the item is meant to test. The other four items in the same task … | Move the blank after the verb: 他吃＿＿很多。(→ 他吃得很多。) or replace it with 他跑＿＿很快。 Then 得 is the only possible reading. |
| R5-C062 | B3U7 | “我”在家里做了哪四样事？说出来。 | The paragraph lists only three home actions — 跟妈妈去买东西带一个大袋子 (instead of shop plastic bags), 用完水就关水, 出门以前把灯关了. There is no fourth, so the question cannot be answered as written; students will invent one or stop at three. | Change to 哪三样事, or add a fourth action to the paragraph (e.g. 吃剩的东西放一个桶里，垃圾要分类). |
| R5-C090 | B4U7 | 明明写得还是不好看，他为什么还每天写？ | The passage is first-person and never names the writer; 明明 is a character from the main text (and a different one — he is not the calligrapher's grandson). Questions 1–3 use 我/爷爷, so Q4 switches to a person who does not… | “我”写得还是不好看，“我”为什么还每天写？ |

### 3.2 pinyin (5)

| ID | Unit | Quote | Issue | Fix |
|---|---|---|---|---|
| R5-C014 | B1U5 | 我的狗很大，尾巴也很长。我们常常带着狗到外面走一走：我走，它也走。 | The pinyin line does not transcribe the printed sentence: it omits 带着狗 and inserts a clause that is not in the text — “Wǒmen chángcháng qù wàimiàn zǒu yi zǒu, gǒu gēnzhe wǒ: wǒ zǒu, tā yě zǒu.” A beginner reading along … | Retranscribe: Wǒ de gǒu hěn dà, wěiba yě hěn cháng. Wǒmen chángcháng dàizhe gǒu dào wàimiàn zǒu yi zǒu: wǒ zǒu, tā yě zǒu. |
| R5-C018 | B1U7 | 教室不大，也不小，前面是门，后面是黑板。 | Pinyin reads “Jiàoshì bú dà, yě bù xiǎo, mén zài jiàoshì de qiánmiàn.” — 也不小 survives, but 后面是黑板 is missing altogether and 前面是门 has been rewritten as 门在教室的前面. The second half of the sentence (the blackboard's position) … | Retranscribe both: “Jiàoshì bú dà, yě bù xiǎo, qiánmiàn shì mén, hòumiàn shì hēibǎn.” and “Xiàkè le, wǒmen dào wàimiàn qù.” |
| R5-C040 | B2U6 | “便宜的东西不一定好，贵的东西也不一定好。”我把这两句话记住了。 | The pinyin line does not transcribe the characters. 不一定 is bù yídìng, but the pinyin prints bù dōu, i.e. 都不 — a different and ungrammatical sentence here. A student reading the pinyin aloud while following the character… | Replace with: “Piányi de bù yídìng hǎo, guì de yě bù yídìng hǎo.” Wǒ bǎ zhè liǎng jù huà jìzhù le. |
| R5-C046 | B2U8 | 可是我们也有一样的地方：都喜欢吃甜的，都不喜欢下雨天。 / 我的中文不太好，小红帮我读课文，还教我写字。 | Two pinyin lines fail to transcribe the characters. (1) 一样的地方 is printed as “yíyàng de”, dropping 地方 dìfang entirely. (2) 还教我写字 is printed as “yě bāng wǒ xiě zì” (也帮我写字) — different word, different meaning. In a band-2 … | (1) “Kěshì wǒmen yě yǒu yíyàng de dìfang: …”. (2) “… hái jiāo wǒ xiě zì.” |
| R5-C049 | B3U2 | 那你的身体很快就会好起来，也不会常常生病了。 | The pinyin has rén where the characters have 也. A student reading the pinyin aloud produces “人也不会常常生病”, which is not the sentence. Only this line is affected, so it looks like a leftover from an earlier draft (“人也…了”). | Nà nǐ de shēntǐ hěn kuài jiù huì hǎo qǐlai, yě bú huì chángcháng shēngbìng le. |

### 3.3 grammar (5)

| ID | Unit | Quote | Issue | Fix |
|---|---|---|---|---|
| R5-C026 | B2U1 | 王老师每个星期六都很早到中文学校。 | 很早 cannot modify 到 directly. A time/degree adverb of this kind needs 就 before the verb, or the verb needs a 得 complement. “很早到学校” is ungrammatical, and it is the opening sentence of the extension reading that students a… | “王老师每个星期六都很早就到中文学校了。” (or “王老师每个星期六到中文学校都到得很早。”) |
| R5-C057 | B3U6 | 我家有一个电脑，一个电视，还有几个手机。 | Wrong measure words: 电脑 and 电视 take 台, not 个. The main text gets it right (“我家有一台电脑，一台电视”), so the speaking model contradicts the text students have just read — and it is the paragraph they are asked to imitate in the s… | 我家有一台电脑，一台电视，还有几个手机。 |
| R5-C058 | B3U6 | 一个手机，从前要用五样东西才能做的事，它都能做。 | Two competing topics (一个手机 … 它) with a relative clause wedged between them; 它 resumes a topic that was never made the subject, so the sentence reads as a drafting leftover. As a model sentence in the character table it … | 从前要用五样东西才能做的事，现在一个手机都能做。(or: 一个手机能做从前五样东西才能做的事。) |
| R5-C083 | B4U5 | 但是不允许女性应考——但是女性不能应考——一千三百年里，没有出一个女状元。 | The clause is duplicated inside a pair of dashes: the sentence says the same thing twice and the dashes enclose nothing. It reads as a leftover edit and cannot be read aloud or used as a model sentence. | 但是不允许女性应考。一千三百年里，没有出一个女状元。 |
| R5-C088 | B4U6 | 身份不是一张证书，不需要你去考试、去及格。 | 及格 is a result, not an activity you can 去 do, so 去及格 is ungrammatical. This is a model line: it is repeated in the exercise-11 translation key, so students are taught it and asked to reproduce it. | 不需要你去考试，也不需要谁给你打分。 (or: 不需要考试，也不用人给你评个合格。) |

### 3.4 consistency (4)

| ID | Unit | Quote | Issue | Fix |
|---|---|---|---|---|
| R5-C002 | B1U2 | 我叫小红。我家有爸爸、妈妈、姐姐、弟弟，还有我。……我爷爷、奶奶也在我家 | The extension reading enumerates five people and then says the grandparents also live in the house, so its own question 小红家有几口人？ has no single answer (5 by the list, 7 by the household). U3 then states 小红说：“我家有七口人。” and… | In U2's extension reading write 我家有七口人：爸爸、妈妈、姐姐、弟弟，还有爷爷、奶奶和我。 so the count is explicit and agrees with U3. |
| R5-C017 | B1U7 | 我的书包里有三本中文书，一个笔记本，还有笔和纸。 | The number of Chinese books is fixed at three in the text and in both keys (Ex 7 marks 书包里有三本中文书 as 对; Ex 8 key 有三本中文书、一个笔记本…), but the same character's Speaking model says 我的书包里有两本中文书 and the extension reading 《我的书包》 s… | Make the speaking model and 《我的书包》 say 三本中文书 (and 一本笔记本), or change the text plus both keys to 两本, so the quantity is identical in all four places. |
| R5-C020 | B1U8 | 写：今年是＿＿年。／今年是马年。 | The key gives 今年是马年, but this unit states the year twice as 龙年 (character example 今年是龙年，我们一家人一起过年; Activity model 今年是龙年), and the Activity has every student announce 今年是＿＿年 for the actual current year. Copying the key t… | Change the key to 今年是龙年。 — or, if it must be year-neutral, 今年是＿＿年，填今年的生肖。 |
| R5-C032 | B2U4 | 我们分成三个队，每个队三四个人。 | The class in this series has twenty students (U2: “我们班有二十个同学”), so three teams of three or four covers only 9–12 of them — more than half the class has no team and the activity cannot run as written. The unit's own exte… | “我们分成四个队，每个队五个人。” (or “分成三个队，每个队六七个人”.) |

### 3.5 translation (3)

| ID | Unit | Quote | Issue | Fix |
|---|---|---|---|---|
| R5-C063 | B3U7 | 在澳洲，很多人家的门口有垃圾桶：可以回收的东西放一个桶，吃剩的东西、花园里的草和树枝放另一个桶，别的垃圾再放一个桶。 | The Chinese describes three bins (recycling / food-and-garden / general waste). The English invents a fourth and splits recycling into 'paper and plastic' vs 'glass', which is not what the Chinese says and is not how ke… | Rewrite the English to match: 'In Australia most households have three bins outside: one for recycling (paper, plastic and glass), one for food scraps and garden clippings, and on… |
| R5-C079 | B4U4 | 有的个头高，有的个头矮，有的脸上带着笑。 | 个头高/个头矮 is tall/short in stature, not old/young. The English invents an age contrast the Chinese does not make and drops 个头 altogether, so the two language versions describe different things. | "Some are tall, some short, some with a smile on their face." |
| R5-C091 | B4U8 | 中国人说话讲究“气口”：“气口”就是话里该停的地方。 | The English drops 气口 — the term the whole paragraph is about — and substitutes 一口气, then states the opposite rule (run the sentence without a break), while the Chinese and the very next English sentence are about pausin… | "Chinese speakers talk about 气口, the 'breath gates' — the places in speech where you should stop." and add 气口 to the glossed terms. |

### 3.6 fact (2)

| ID | Unit | Quote | Issue | Fix |
|---|---|---|---|---|
| R5-C007 | B1U4 | 身体好 shēntǐ hǎo — 'may your body be well' — a standard thing to wish someone | 身体好 is a description (‘to be in good health’: 他身体很好), not a wish formula, and the gloss invents a greeting that does not exist. Students will greet people with 身体好！ The real wish is 身体健康 (usually with 祝). The English ‘m… | Gloss as 身体好 — to be in good health (我身体很好), and add a separate term 身体健康 — ‘may you stay healthy’, used after 祝. |
| R5-C025 | B2U1 | 中国比这里晚两三个小时。我们八点四十五分上课的时候，中国的爷爷奶奶也早就起来了。 | The Chinese and the English say opposite things, and the Chinese is the one that is wrong. If China is 2–3 hours behind Melbourne, then 8:45 a.m. in Victoria is 5:45–6:45 a.m. in China — the grandparents have not “早就起来了… | Rewrite the last sentence: “我们八点四十五分上课的时候，中国才五点多、六点，爷爷奶奶还没有起床。” Keep the 比…晚 comparison as is. |

## 4. Minor findings

These are worth fixing in the same pass, but none blocks use. Full text in the JSON.

### Book 1 (12)

| ID | Unit | Cat | Quote | Issue | Fix |
|---|---|---|---|---|---|
| R5-C001 | U1 | idiom | 在家里问好：早上说“早上好”，回家说“你好”。 | 你好 is for people outside the family; Chinese family members do not greet each other with 你好 on coming home — they say 我回来了 (answered 你回来了). The homework asks c… | Change to 回家说“我回来了” (EN: say 我回来了, ‘I'm home’, when you get back), keeping 你好 for classmates and the teacher. |
| R5-C005 | U3 | fact | 中国人很喜欢八，因为“八”和“发”说出来很像 | In Putonghua bā and fā are not similar (different initial, different tone); the 八/发 wordplay comes from Cantonese and southern dialects (baat / faat). In a Put… | Present it as a meaning association, not a sound one: 中国人很喜欢八，因为“八”让人想到“发”——发财的“发”。（广东话里两个字的音很像。） |
| R5-C006 | U3 | pinyin | 小红问我：“那是什么颜色？”我说：“那是蓝色的。” | The pinyin prints “Nàge shì shénme yánsè?” and “Nàge shì lánsè de”, but the characters are 那 — the syllable -ge is not in the text. Since Ex 4 and the vocabula… | Either print 那个 in the text, or transcribe what is printed: “Nà shì shénme yánsè?” … “Nà shì lánsè de.” |
| R5-C008 | U4 | fact | 手足 shǒuzú — brothers and sisters — literally 'hands and feet' | 手足 covers brothers (兄弟), not sisters, so the term gloss contradicts both the body text of the same section (手足是哥哥、弟弟，是一家人) and its own English (‘it means broth… | Gloss as 手足 — brothers, literally ‘hands and feet’ (兄弟); if the sister pair is wanted, add 姐妹 — sisters. |
| R5-C009 | U4 | idiom | 我有牙，我天天刷牙，也天天洗手。 | 我有牙 (‘I have teeth’) is not something a Chinese speaker says — everyone has teeth — and it reads as a filler invented only to get 牙 into the paragraph. The par… | 我的牙很好，我天天刷牙，也天天洗手。 (or simply 我天天刷牙，也天天洗手。) |
| R5-C010 | U4 | idiom | 天天长大不用愁 | 长大 is an achievement verb (‘to grow up’) and cannot be modified by 天天; 天天长大 reads as ‘grows up every day’. Chinese expresses gradual growth with 一天一天／一天天 plus … | 一天一天长大不用愁 (pinyin: yì tiān yì tiān zhǎngdà bú yòng chóu), which keeps the 愁 rhyme. |
| R5-C011 | U4 | translation | 老师说“脚”，你们就走两步。 | 走两步 means ‘take two steps’, not ‘stamp both feet’. The English describes a different physical action from the one the game asks for, and the next line (谁第一个做对，… | on 脚 everyone takes two steps. |
| R5-C015 | U5 | translation | 别人问你：“你属什么？”你说：“我属马。” | ‘I am a horse’ says the speaker is a horse and drops the zodiac frame that 属 carries; the model answer students will copy is therefore wrong in English. | “Which zodiac animal are you?” — “I was born in the Year of the Horse.” (or “I'm a Horse.”) |
| R5-C019 | U7 | grammar | 书打开，笔拿到， | 笔拿到 is not a complete predicate: 拿到 needs an object or a result complement (拿到笔／笔拿到了). As printed the line has no grammatical reading, though the rhyme require… | 书打开，笔拿好， (bǐ ná hǎo, ‘pens held ready’), which keeps the ǎo rhyme with 好／笑. |
| R5-C021 | U8 | fact | 今天是春节。……奶奶和妈妈在做年夜饭。 | 年夜饭 is eaten on 除夕 (New Year's Eve), not on 春节 day (正月初一). The text puts the eve's dinner, the red packet and the fireworks on 春节 itself, so the story's timeli… | Open with 今天是除夕。明天就是春节。 and keep the rest, or 今天是春节，昨天晚上我们吃了年夜饭。 |
| R5-C022 | U8 | fact | 年糕 niángāo — sticky New Year cake — 糕 sounds like 高, 'tall', so it means growing up | The 糕/高 wordplay is 年年高 — ‘higher every year’ (rising, progressing, 步步高升), not ‘growing up’; and 高 is ‘high/tall’, not the verb ‘grow’. As glossed the symbol i… | Gloss: 年糕 — sticky New Year cake; 糕 sounds like 高 ‘high’, from 年年高 — a little higher every year (progress, better fortune). |
| R5-C023 | U8 | translation | 中国有十二个生肖，一年一个：鼠、牛、虎、兔、龙、蛇、马、羊、猴、鸡、狗、猪。 | The English list drops six animals (rat, tiger, snake, monkey, rooster, pig) and trails off in an ellipsis, so a reader working from the English never sees the… | Print all twelve in the same order: rat, ox, tiger, rabbit, dragon, snake, horse, goat, monkey, rooster, dog, pig. |

### Book 2 (14)

| ID | Unit | Cat | Quote | Issue | Fix |
|---|---|---|---|---|---|
| R5-C027 | U1 | idiom | 我爱吃蛋，也爱吃面包。 | Bare 蛋 for “egg” is not the normal word in this context; 蛋 on its own is a bound morpheme (鸡蛋, 鸭蛋) and in colloquial use can read as slang. The parallel struct… | “我爱吃鸡蛋，也爱吃面包。” |
| R5-C029 | U2 | idiom | 前面是老师，后面是我们的中文书，一本一本，放好了。 | The sentence reads as nonsense: the teacher is at the front, so 后面 should describe what is behind the students (a shelf, the back of the room), but the text si… | “前面是老师的桌子。后面有一个书架，我们的中文书一本一本放在上面，放得很好。” |
| R5-C030 | U3 | pinyin | 节气 jiéqi / 二十四节气 èrshísì jiéqi | 节气 is jiéqì with a full fourth tone on 气; the term list gives the neutral-tone reading jiéqi, which is not in the standard dictionary and is not how it is taug… | “节气 jiéqì”, “二十四节气 èrshísì jiéqì”. |
| R5-C033 | U4 | consistency | 他说：“天天动一动，比什么都好。” | 王老师 is female throughout the series (U2: “我们的老师是王老师，她教我们中文”; U4 speaking model: “王老师说，天天动一动…”), but the answer key to exercise 8 uses 他. Students writing 他 in … | “她说：“天天动一动，比什么都好。”” |
| R5-C034 | U4 | consistency | 星期六早上，我们在学校踢足球。（听力第2句，答案：在学校踢足球。） | The unit text and speaking model both fix 星期六早上 as “爸爸带我去跑步”, and the text places 踢足球 at break time (“下课的时候…有人打球”). The listening script moves soccer to Saturd… | Change the script to “下课的时候，我们在学校踢足球。” and adjust the key to “踢足球”; or keep Saturday and make it 跑步, matching the text. |
| R5-C035 | U4 | fact | 澳式足球用手也用脚，所以中文叫“澳式足球”，不叫“足球”。 | The causal link is invented: the name 澳式足球 marks a different football code, not the use of hands (soccer also prohibits hands, and rugby league — also hand-and… | “澳式足球是澳洲的一种足球，用手也用脚，和足球不一样。中文也叫它‘澳式橄榄球’。” — describing the difference rather than deriving the name from it. |
| R5-C036 | U4 | grammar | 她一唱，我们跑得就快了一点。 | 就 is placed after the 得-complement instead of before the verb. In a 一…就… sentence the adverb must precede the verb phrase: 我们就跑得快了一点. As written the sentence r… | “她一唱，我们就跑得快了一点。” |
| R5-C038 | U5 | exercise | 大海离我家不远，开车半个小时就到。／问：开车到海边要几分钟？ | The question asks 几分钟 (“how many minutes”) but the only correct answer is 半个小时 — thirty minutes. The stem's unit of measure does not fit its own key, and the s… | Ask “开车到海边要多长时间？” in both places, or “开车到海边要几十分钟？” if a minute figure is wanted. |
| R5-C039 | U5 | idiom | 上一个星期，王老师要我们画一张地图……王老师说：“地图上，上面是北，下面是南，记住这一个。” | Two collocations are off. 上一个星期 is not idiomatic for “last week” — it is 上个星期 (or 上星期). 记住这一个 uses 这一个 where the demonstrative pronoun 这一点 is required (“rememb… | “上个星期，王老师让我们画一张地图……” and “记住这一点。” |
| R5-C041 | U6 | idiom | 我不买＿＿了，因为我最要的是＿＿。 | 最要的 is not Chinese. 要 as “want” cannot take 最 + 的 as a nominalised “the thing I want most”; the verb needed is 想要 (or 需要). The scaffold is the last line studen… | “我不买＿＿了，因为我最想要的是＿＿。” |
| R5-C042 | U6 | translation | 妈妈在市场买了什么？一共多少钱？ | 市场 is a market, not a “little shop” — and the passage itself says 市场不大, so “little” is doing work the Chinese does not do. The comprehension question sends stu… | “What did Mum buy at the market, and how much did it come to?” |
| R5-C043 | U7 | pinyin | 过 guò — to pass; to have done before | The entry fuses the verb 过 (guò, “to pass / to spend [a festival]”) with the aspect particle 过 (guo, neutral tone, “have done before”). The text uses the parti… | Split it: “过 guò — to pass; to spend (a festival)” and “过 guo — (after a verb) have done something before”, with the example 吃过 c… |
| R5-C044 | U7 | translation | 农历 → the moon calendar | “the moon calendar” is not English. The standard term is “the lunar calendar”, which is exactly what the unit's culture term list uses (“农历 nónglì — the lunar … | “农历 — the lunar calendar”. |
| R5-C047 | U8 | idiom | 我自己想：有朋友，什么事情都好过一点。 | 好过 is used for comparing two situations (“better off than”), not for “things go more smoothly”. The unit's own text has the natural form: “有朋友，什么事都好办。” The spe… | “我自己想：有朋友，什么事情都好办。” |

### Book 3 (16)

| ID | Unit | Cat | Quote | Issue | Fix |
|---|---|---|---|---|---|
| R5-C050 | U2 | idiom | 走完了，爷爷很渴，先喝一大口水。 | 先 promises a second step that never comes, and the paragraph has already used 先 for the drink before walking (“他先喝很多水，然后去公园锻炼身体”). The natural connector for th… | 走完了，爷爷很渴，就喝了一大口水。 |
| R5-C051 | U3 | consistency | 我会说出行方式：坐车、骑车、开车、坐地铁、坐火车。 | The Chinese lists five ways and the English claims eight. The unit's own vocabulary offers 飞机/火车/汽车/公交车/地铁/自行车/骑车/开车, so neither count matches the list printed… | Make both say five: 我会说五种出行方式… / I can name five ways of travelling — or list all eight in the Chinese. |
| R5-C052 | U3 | idiom | 因为车站离家常常比较远。 | 常常 is placed inside the 离…比较远 predicate, where it has nothing to modify; the frequency adverb belongs before the whole predicate. Read aloud, 离家常常比较远 sounds li… | 因为车站常常离家比较远。 |
| R5-C053 | U4 | consistency | 北方人说的话跟普通话差不多；南方有的地方，说的话很不一样。南方人说的也是汉语，可是南方很多地方说的话跟普通话很不一样。 | The same point is made twice in consecutive sentences (南方…说的话很不一样 / 南方很多地方说的话跟普通话很不一样). The second adds nothing, so the paragraph reads as two drafts spliced t… | Delete the clause 南方有的地方，说的话很不一样。 so it reads: 北方人说的话跟普通话差不多；南方很多地方说的话跟普通话很不一样。南方人说的也是汉语…… |
| R5-C054 | U4 | exercise | 澳大利亚的首都是哪个城市？很多人为什么会说错？ | The second half asks why many people get it wrong, but the dialogue only says 很多人以为首都是悉尼，其实不是 — no reason is given anywhere in the unit (the Culture note expla… | Change to 很多人以为澳大利亚的首都是哪个城市？ (answerable: 悉尼), or add a reason to the dialogue, e.g. 悉尼最大，所以很多人以为它是首都。 |
| R5-C055 | U4 | fact | 首都就是一个国家最重要的城市。 | The definition is inaccurate and the paragraph then contradicts it two sentences later, when it says Australia's capital is not its biggest city (Sydney is). 首… | 首都就是一个国家政府所在的城市。 / 'A capital is the city where a country's government sits.' The Canberra example then follows without contradic… |
| R5-C056 | U5 | pinyin | 记住 jìzhu — to remember | 住 is a full fourth-tone resultative complement here (jìzhù), not a neutral-tone syllable. The same list correctly keeps full tones on the complements in 变成 bià… | 记住 jìzhù — to remember |
| R5-C059 | U6 | idiom | 用得久了，眼睛会不好，人也坐得太久，动得太少。 | 眼睛会不好 is a literal calque of 'your eyes will go bad'; Chinese says 对眼睛不好 or 眼睛会坏. It appears twice — here and in the Speaking model (“因为用得久了眼睛会不好”) — so studen… | 用得久了，对眼睛不好，人也坐得太久，动得太少。(and the same change in the Speaking model) |
| R5-C060 | U6 | idiom | 信到了中国，还要走两三个星期。 | As written the letter has already reached China and then takes another two or three weeks, which contradicts the comprehension question 从前，信到中国要走多长时间？ The inte… | 信寄到中国，要走两三个星期。 (等一个月才等得到回信 then follows naturally) |
| R5-C061 | U6 | level | 还有一个方法：用手在屏上写，电脑也能看出来你写的是哪一个字。 | 屏 is not a free noun in modern Mandarin — the word is 屏幕. The vocabulary list teaches 屏 píng — screen and the culture text then uses it bare, so students learn… | Teach 屏幕 píngmù as the vocabulary item (keep 屏 only as the bound form in 屏幕/触屏) and write 用手在屏幕上写. |
| R5-C064 | U7 | consistency | 这个袋子本来可以回收，可是它还在。可是它还在。很多很多年以后，它也还在。 | 可是它还在 is printed twice. The third clause already carries the point, so this is an uncorrected duplication left in the final text, not rhetorical repetition. | 这个袋子本来可以回收，可是它还在。很多很多年以后，它也还在。 |
| R5-C065 | U7 | grammar | 一条鱼看见了它，在水里一上一下，以为是吃的东西。 | The thing bobbing up and down is the bag, but the nearest noun is 鱼, so the sentence reads as the fish moving up and down; 以为是吃的东西 then has no clear subject ei… | 一条鱼看见了它。袋子在水里一上一下，鱼以为是吃的东西，开了口，一下就把它吃了进去。 |
| R5-C067 | U8 | grammar | 这三样，一年也没有少过。 | 一年 cannot be the subject of 少 for three things; the intended meaning is 'in no year have these three been missing'. As written it says 'one year also did not l… | 这三样，哪一年也没有少过。(or 这三样，一样也没有少过。/ 每年都没有少过。) |
| R5-C068 | U8 | idiom | “年”看见红的，听见大声的，很怕，就走了 / 老人跟大家说，“年”怕三样：红的、亮的、大声的。 | 大声 is an adverb/adjective ('loudly'), and cannot be nominalised with 的 to mean 'loud noises'. 看见红的 is fine (红的 = red things), but 听见大声的 / 怕…大声的 is not; a Chine… | 听见很响的声音 … 老人跟大家说，“年”怕三样：红的、亮的、很响的。 |
| R5-C069 | U8 | idiom | 大年第一天，我们去邻居家＿＿。（答案：拜年） | 大年第一天 is not a Chinese expression; the first day of the New Year is 大年初一 (or 正月初一). Students meet a phrase they will not find anywhere else and may reproduce i… | 大年初一，我们去邻居家拜年。 |
| R5-C070 | U8 | pinyin | 元宵节 yuánxiāojié — the Lantern Festival | Festival names are proper nouns and are capitalised elsewhere in this same list — 中秋节 Zhōngqiūjié, 端午节 Duānwǔjié, 春节 — but 元宵节 is written lower-case, as is 除夕 … | 元宵节 Yuánxiāojié; 除夕 Chúxī (keep all festival names capitalised in both books' vocabulary lists). |

### Book 4 (17)

| ID | Unit | Cat | Quote | Issue | Fix |
|---|---|---|---|---|---|
| R5-C071 | U1 | idiom | 大的梦想，先从小的计划做起。 | 从……做起 takes an action or task you do (从小事做起/从今天做起), not a thing you make; 计划 is something you 定/做, not something you start from. The same text gets it right tw… | 大的梦想，先要有一个小的计划。 (or: 大的梦想，也要从小事做起。) |
| R5-C072 | U1 | idiom | 大学毕业以后，她做过很多事：在饭馆里做过工，在书店里卖过书，也教过小朋友画画。 | 做工 means to do manual/workshop labour; for taking a casual job in a restaurant the verb is 打工 (打过工). 在饭馆里做过工 is not the collocation for student casual work — a… | 在饭馆里打过工 |
| R5-C073 | U2 | exercise | 电视上一个节目里有很多＿＿。 (options 电影/明星/广告/球迷; answer 广告) | 明星 fits the blank just as naturally ("电视上一个节目里有很多明星"), so a correct answer is marked wrong; only the "每个词用一次" constraint rescues the item, and students who fil… | 节目中间常常放很多＿＿，一个只有三十秒。 (forces 广告; 明星 no longer fits) |
| R5-C074 | U2 | idiom | 有的人写假新闻，就是要你快一点儿给别人看。 | A literal calque of "wants you to show it to others quickly". Chinese expresses sharing/forwarding with 转发/转给别人, and 快一点儿 cannot modify 给别人看 in this position, … | 有的人写假新闻，就是要你赶快转发给别人。 |
| R5-C075 | U3 | fact | 在澳大利亚，我们家门口一般也是三个桶：可回收物、花园垃圾和一般垃圾；有的地方也有一个厨余桶。 | This does not describe Victorian kerbside collection: food scraps go into the green garden-organics (FOGO) bin, not a separate food bin, and the fourth bin bei… | ……三个桶：可回收物、花园垃圾（厨余也可以放进去）和一般垃圾；有的地方还有一个玻璃桶。 Then make the speaking model say 三个桶 or 四个桶 consistently. |
| R5-C076 | U3 | idiom | 他要的不只是东西，还有别人也把他看成一个人。 | 看成 means "mistake X for / regard X as": 把他看成一个人 literally says "takes him for a person", which is nonsense because he is one. The intended sense is "treats him… | 还有别人也把他当一个人看。 (or: 把他当人看。) |
| R5-C077 | U3 | level | 故宫在北京，是明朝的皇帝建造的皇宫，明清两朝的皇帝都以此为住处。 | 以……为…… (and the literary 明清两朝) is well above the B4 band and is unglossed, in a reading students are meant to do on their own. | 明清两朝的皇帝都住在这里。 (and gloss 明朝/清朝 in the margin) |
| R5-C080 | U4 | exercise | 秦朝的第一个皇帝是＿＿。 (answer: 秦始皇) | 填一填 asks for one character per blank (史/绸/产 in the other three), but this blank needs a three-character name, and 始 is not a character taught in the unit — the… | 秦朝的第一个皇＿＿叫秦始皇。 (answer 帝, a core character of this unit) |
| R5-C081 | U4 | pinyin | 秦朝 Qín cháo — the Qin dynasty / 丝绸之路 Sīchóu zhī Lù — the Silk Road | Dynasty names are one word in pinyin (Qíncháo, Hàncháo, Tángcháo, Míngcháo); splitting 朝 makes it look like the common noun 朝代 and models wrong segmentation fo… | Qíncháo / Hàncháo / Tángcháo / Míngcháo; Sīchóu Zhī Lù (or Sīchóuzhīlù). |
| R5-C084 | U5 | fact | 每小时十五块 (招聘启事; also exercise 5: 这份工作的薪水是每小时十五块。) | $15 an hour is well below the Australian national minimum wage (about $24, more for casuals), so the model advertisement in a unit about students' first casual… | 每小时二十五块 (and change the matching stem in exercise 5). |
| R5-C085 | U5 | grammar | 我姐姐今年十八岁，在一家中文学校做兼职老师，一个星期六上午三个小时。 | With no 每, 一个星期六上午三个小时 reads as "one Saturday morning, three hours", not a weekly job — and the answer key then says 一个星期三个小时, so the passage and its own key d… | 每个星期六上午三个小时 (or 一个星期三个小时, matching the key). |
| R5-C086 | U5 | grammar | 因为我读书读得快，会用中文和英文和客人说话，我妈妈的店我也帮过。 | 和……和…… in one clause makes the conjunction ambiguous for learners (is 客人 coordinated with 英文?), and 和客人说话 is not the verb for talking with customers. | 会用中文和英文跟客人说话 |
| R5-C087 | U5 | idiom | 她说：“对了。不知道没有什么，不问才要出事。” | 不知道没有什么 is not a Chinese sentence — it reads "not knowing has nothing". The intended meaning is 不知道没关系. | 不知道没关系，不问才要出事。 |
| R5-C089 | U6 | translation | 来到的年代不同，坐的是飞机不是船，带的是书不是行李卷。 | 来到的年代不同 means "they arrived in a different era (from the gold-rush generation)" — i.e. recently. "It was another age" says the opposite and puts the plane arri… | "They came in a different era: by plane, not by ship, carrying books rather than a bedroll." |
| R5-C092 | U8 | exercise | 下面的人笑了。“我”为什么不难过，心里的东西还下来了？ | 心里的东西还下来了 is garbled — the passage says 心里那块石头一下子落了地. As written the question has no clear meaning, so students cannot tell what they are being asked. | 下面的人笑了。“我”为什么不难过，反而觉得心里的一块石头落了地？ |
| R5-C093 | U8 | grammar | 王老师说明明去。 | 说明明 is a garden path: 说明 ("explain") + 明明 (the adverb "obviously/clearly") is a legal reading, so the first sentence of the text can be misparsed by learners. … | 王老师让明明去。 |
| R5-C094 | U8 | idiom | 演讲就是把话说给多一点的人听。 | 多一点的人 is not a Chinese quantity phrase for "more people" (more people = 更多的人/人多一点), so the definition of 演讲 is unidiomatic at the exact point the unit defines … | 演讲就是把话说给更多的人听。 |

## 5. Cross-cutting patterns

### 5.1 Pinyin is not a transcription of the characters

Six lines in five findings, all the same failure: the pinyin line was written from an earlier draft or from meaning rather than from the printed characters.

| Unit | Characters | Pinyin prints | Should be |
|---|---|---|---|
| B1U5 | 我们常常带着狗到外面走一走 | Wǒmen chángcháng qù wàimiàn zǒu yi zǒu, gǒu gēnzhe wǒ | Wǒmen chángcháng dàizhe gǒu dào wàimiàn zǒu yi zǒu |
| B1U7 | 前面是门，后面是黑板 | mén zài jiàoshì de qiánmiàn (后面是黑板 missing) | qiánmiàn shì mén, hòumiàn shì hēibǎn |
| B2U6 | 不一定 | bù dōu (都不) | bù yídìng |
| B2U8 | 一样的地方 | yíyàng de (地方 missing) | yíyàng de dìfang |
| B2U8 | 还教我写字 | yě bāng wǒ xiě zì (也帮我写字) | hái jiāo wǒ xiě zì |
| B3U2 | 也不会常常生病 | rén yě bú huì (人也不会) | yě bú huì |

This is exactly the class R3 P3 named (“pinyin word-division drift”) but the R3 fix was about spelling, not transcription. A check that compares the pinyin token count and the character count per line would catch the omissions; a check that compares the pinyin to a generated reading would catch the substitutions.

### 5.2 Keys contradict the stem or the text

| Unit | Item | Problem |
|---|---|---|
| B1U3 | 写：我喜欢＿＿色。 | Key 红色 cannot fill a blank already followed by 色 (红色色). |
| B1U8 | 写：今年是＿＿年。 | Key 马年; unit says 龙年 twice. |
| B2U2 | 上课的时候，我们＿＿，然后老师就开始讲了。 | Key 听 produces “we listen, then the teacher starts” — the order is inverted. |
| B2U5 | 按课文排一排，连成一句话。 | Rubric belongs to reorder; item is true/false. |
| B4U4 | 王老师写了四个朝代的名称。 | Text says four dynasties; key marks ✗. |
| B4U5 | 这家书店在招聘＿＿店员。 | Key 聘 produces 招聘聘. |

The common cause is that the key was written before the stem was edited (or vice versa). A cold-solve pass over every item — answer the item from the stem alone, then compare with the key — would catch all six.

### 5.3 Quantities and identities drift between parallel passages

| Pair | One says | The other says |
|---|---|---|
| B1U2 reading vs B1U3 text | 小红家 lists five people, then says grandparents live there; question 几口人 has no single answer | 小红说我家有七口人 |
| B1U7 text/keys vs speaking/reading | 三本中文书 | 两本中文书 (speaking and reading) |
| B2U4 activity vs B2U2 text | three teams of three or four (9–12 students) | 我们班有二十个同学 |
| B2U4 key vs series | 他说 for 王老师 | 王老师 is 她 throughout |

These are not language errors; they are continuity errors. They matter more than a minor idiom because a student who answers from the text is marked wrong by the key, or cannot complete the activity.

### 5.4 English and Chinese diverge

| Unit | Chinese | English | Problem |
|---|---|---|---|
| B2U1 | 中国的爷爷奶奶也早就起来了 | the grandparents in China are still asleep | Opposite; the English is right (8:45 Melbourne = 5:45–6:45 China). |
| B2U4 | 有的个头高，有的个头矮 | some are old, some young | 个头 is stature, not age. |
| B3U7 | three bins | usually four bins, paper/plastic vs glass | Invents a fourth bin and a split Victoria does not use. |
| B4U4 | 有的个头高，有的个头矮 | some are old, some young | Same stature/age error. |
| B4U8 | 气口 = the places to stop | 一口气 = one breath; “run through without a break” | Drops the term and states the opposite rule. |

The English is not a translation of the Chinese in these places; it is a parallel text written from the same plan. A bilingual read-aloud check (read the Chinese, then the English, and ask “does the English say this?”) would catch them.

### 5.5 Duplicated clauses

- B3U4 reading: 北方人说的话跟普通话差不多；南方有的地方，说的话很不一样。南方人说的也是汉语，可是南方很多地方说的话跟普通话很不一样。 — the same point twice.
- B3U7 reading: 可是它还在。可是它还在。 — duplicated sentence.
- B4U5 culture: 但是不允许女性应考——但是女性不能应考——一千三百年里… — duplicated clause inside empty dashes.

These are copy-edit leftovers. They are the clearest evidence that the series has not had a final read-through after the last round of edits.

### 5.6 Cultural facts that need a decision, not just a fix

| Unit | Claim | Problem | Recommendation |
|---|---|---|---|
| B1U3 | 八 and 发 “说出来很像” | Not in Putonghua (bā vs fā); the pun is Cantonese/southern. | Say it is a meaning association (发财), note the southern origin. |
| B1U4 | 手足 = brothers and sisters | 手足 is brothers (兄弟), not sisters. | Gloss as brothers; add 姐妹 separately. |
| B1U8 | 年夜饭 on 春节 day | 年夜饭 is 除夕. | Open with 今天是除夕。明天就是春节。 |
| B1U8 | 年糕 = growing up | The pun is 年年高 (higher every year), not 长大. | Gloss as 年年高 — a little higher every year. |
| B3U4 | 首都是最重要的城市 | Then the text says Canberra is the capital but not the biggest. | 首都是政府所在的城市. |
| B4U3 | three bins | Victorian kerbside is three bins (recycling, FOGO, landfill), with glass being rolled out separately. | Match the Victorian scheme exactly. |

## 6. Verification notes

- **Blockers:** all six reproduced from the source JSON. The B1U3 卡片 count, B2U4 世界, B2U1 十分, B3U8 反过来, B4U4 朝代 and B4U5 招聘 entries were read directly.
- **Majors:** twelve spot-checked, including B1U7 book count, B1U8 马年/龙年, B1U5 pinyin, B1U2 family count, B2U1 time zone, B2U4 class size, B2U6 不一定, B2U8 一样的地方, B3U2 rén, B3U6 measure words, B4U6 去及格, B4U8 气口. All reproduced.
- **Dropped:** a B2U5 claim that 南京 is not in the south (not defensible); a B1U4 手足 “sisters” claim kept as minor rather than major; a B2U4 澳式足球 etymology kept as minor.
- **Not checked line by line:** the remaining 59 minors. They are reviewer judgments with quotes; treat them as a fix list, not as confirmed blockers.

## 7. Fix order

1. **Six blockers.** Local edits; no authoring.
2. **Pinyin transcription (5 findings / 6 lines).** Regenerate the affected lines from the characters.
3. **Key/stem contradictions (6).** Cold-solve each item; fix key or stem.
4. **Continuity (4).** Fix the number of books, the family count, the class size, 王老师’s pronoun.
5. **English/Chinese divergence (5).** Rewrite the English from the Chinese, not from the plan.
6. **Duplicated clauses (3).** Delete.
7. **Cultural facts (6).** Decide the wording; some need your call (八/发, bins).
8. **The 59 minors.** Batch by category; most are one-line edits.

Do this before the structural rewrite of B3 review and B4 length, otherwise the same lines will be edited twice.

---

*End of content review. Structure findings are in CFCS_QA_R5_Structure_Audit.md; decisions are in CFCS_QA_R5_Questionnaire.md.*
