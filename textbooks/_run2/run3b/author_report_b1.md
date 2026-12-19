# Run 3b · Book 1 take-home redesign (run-3b author b1, 19 Dec 2026, UNSIGNED)

Scope: the `take_home` block of all eight units of `content_b1.json` (80 days, 2 tracks × 5 days × 8 units). Nothing else was hand-edited. `build_backmatter.py` regenerated `review.recycle_words` / `recycle_pinyin` in U2–U8 because those lists are built from the unit's strings, take-home included (listed in `changed.jsonl`). `exercise_design_waivers.json` is unchanged: after the redesign there are no TH7 advisories to answer.

Severity: **E-A** the day cannot be done as written, or breaks a ruled check or rule (P8, TH fail). **E-B** design defect: repeats, wrong track or stage, no product, English differs from Chinese, wrong pinyin. **E-C** minor or a judgement call.

## 1. Findings before the change

| # | Sev | Where | Finding |
|---|---|---|---|
| F1 | E-A | 听说 day 1, all 8 units | "请家里人把课文读给你听，你再跟着读一遍" (U3: "请家里人把一到十说给你听"). It needs an adult who reads Chinese (P8). The no-adult fallback is only in `task_en`, and the child reads the Chinese. r5_check misses it because the phrase is not in `FAMILY`. |
| F2 | E-A | all 8 units | 37 machine fails. TH3 + TH4 + TH5 in every unit. No 听说 week built to a talk: 7 of 8 ended on an HS line (stage 2), and HR (stage 1) came after a stage-2 or stage-3 day in U1–U3. The U2 and U3 读写 weeks ended on stage 2, and U2 had no writing of the child's own. U6/U8 读写 set HW twice. |
| F3 | E-B | 17 days | "说给/读给家里人听，**也录下来**" means "and also record it". The English says "or record yourself" on 14 of these days, so the Chinese asks for both. On the U6–U8 recite days the English says "and record yourself", so those days required a recording (and an audience). |
| F4 | E-B | U1 读写 d3, U8 读写 d3, U7 听说 d5, U2 读写 d3 | These days repeat the class activity: the name card (activity step 1), 新年快乐 on red paper (step 1; the English even calls it "your sheet for the class activity"), "我坐在＿＿的前面…" (step 4, TH7 0.65), and the family cards. |
| F5 | E-B | U4 听说 d5; U5 听说 d4; U4 读写 d3; U5 读写 d3 | These days repeat other class items: the 课文 question 谁的头发长, item 13 你属什么 (我属＿＿ said three times), items 16–17 (draw and label a person), and item 18 (draw the animal). |
| F6 | E-B | U2 读写 d5, U6 读写 d3 | "Read item 18 aloud to family" is speaking set in the 读写 track. It is also a re-run of a class item and asks nothing new. |
| F7 | E-B | U3 读写 d2; U4 听说 d4; U3 听说 d1 | Mislabels: "写一到十，写两遍" is copying (stage 1) labelled HW. 刷牙/洗手 at home is real use (HD) labelled HS. Counting after an adult is HL/HA, labelled HS. |
| F8 | E-B | U2 听说 d5; U8 听说 d3; U7 听说 d3; U3 听说 d2 | No product, or not doable at home. U2 d5 says "tell a classmate next lesson", so nothing is done at home. U8 d3 asks for all twelve 生肖 in order, but their names are not taught in B1. U7 d3 is a quiz question with nothing to produce. U3 d2 counts the people at home, which is Unit 2 content. |
| F9 | E-B | U6 | The same frame is set twice in one week: 听说 d4 我爱吃/我不爱吃 and 读写 d5 我最爱吃/我不爱吃. |
| F10 | E-B | 听说 d1 all units; U4 听说 d2; U8 读写 d3; U2 读写 d5 | The English differs from the Chinese. Day 1 has a "read it to yourself" fallback that the Chinese lacks (F1). U4 lists head, hands, eyes and feet, but the Chinese has head and hands only. U8 adds "it is your sheet for the class activity". U2 names "item 18", which the Chinese does not (the Chinese says "你写的我的家"). |
| F11 | E-B | pinyin, many days | 一行 was given as yì xíng; it should be **yì háng** (8 strings). In U3, 圈出每一个数 had shǔ for the noun; it should be **shù**. 写一到十 had "yí dào shí", with wrong sandhi on a counted 一. Words were split against book style: kè wén, tuò zhǎn yuè dú, kǎ piàn, lù xià lái (should be lù xiàlai). The name 小红 was written uncapitalised as xiǎo hóng. |
| F12 | E-C | 读写 d1, all units | "这一课要写的字，每字写一行" does not name the characters, so a parent cannot check the work. |
| F13 | E-C | 读写 d2, all units | The HF days were "circle 我/你/她" and the like. They were not tied to the unit's pattern, and there was no count or check. |
| F14 | E-C | U1 | The S density was 59.0% against the 60% cap before the change, so there was almost no headroom for U1 wording. |

## 2. The new week per unit

Pattern in every unit. 听说 runs HA → HR → HS → HD/HQ → HP: read aloud, recite, set sentences of your own, real use at home, then a short talk. 读写 runs HC → HF → HE → HW → HT: write the characters, notice the unit pattern, read the 拓展阅读, write sentences of your own, then write a text. No purpose repeats in a track, no track goes back a stage, and day 5 of each track is the child's own product. Every read-to-family day also offers "也可以自己录一遍 / 也可以录下来" (P8). `follows` is set where a day says it uses an earlier day's output.

### U1 你好
- 听说 · 1 · HA · – · read the 课文 aloud twice; read the pinyin for any character you can't read
- 听说 · 2 · HR · – · 问好歌 three times, the third from memory
- 听说 · 3 · HS · – · three sentences about yourself (我叫 / 我姓 / 我是……人), said at home or recorded
- 听说 · 4 · HD · – · real greetings at home (早上好, 我回来了), kept from before
- 听说 · 5 · HP · 3 · say who you are: 你好 + the day-3 sentences + 再见
- 读写 · 1 · HC · – · write 你好我是叫人再, a line each
- 读写 · 2 · HF · – · circle every 叫 in the 课文 and read those sentences
- 读写 · 3 · HE · – · read 拓展阅读《我们班》 and answer its questions
- 读写 · 4 · HW · – · three sentences about a family member (他/她, 是不是, 哪国人)
- 读写 · 5 · HT · – · a card to 王老师 introducing yourself

### U2 我的家
- 听说 · 1 · HA · – · read the 课文 aloud twice; read once more any sentence you stumbled on
- 听说 · 2 · HR · – · 静夜思 three times, the third from memory
- 听说 · 3 · HS · – · three sentences about your family with 有/没有
- 听说 · 4 · HD · – · call family members by their Chinese kin terms
- 听说 · 5 · HP · 3 · talk about a family photo (or the item-17 drawing)
- 读写 · 1 · HC · – · write 的爸妈家有几口
- 读写 · 2 · HF · – · circle 也 and 都 in the 课文 and count each
- 读写 · 3 · HE · – · 拓展阅读《小红的家》
- 读写 · 4 · HW · – · two sentences about family, one with 也 and one with 都
- 读写 · 5 · HT · – · compare Mingming's family with yours (明明有……，我也有……)

### U3 数字与颜色
- 听说 · 1 · HA · – · read the 课文 aloud twice, counting each number on your fingers
- 听说 · 2 · HR · – · 山村咏怀 three times, the third from memory
- 听说 · 3 · HS · – · count the colours at home and say "红的有三个"
- 听说 · 4 · HQ · – · ask each person at home their favourite colour (English answers allowed) and say it in Chinese
- 听说 · 5 · HP · 4 · report the family's colours (我家有……口人。爸爸喜欢……)
- 读写 · 1 · HC · – · write 一二三四五六十
- 读写 · 2 · HF · – · circle every number and colour in the 课文
- 读写 · 3 · HE · – · 拓展阅读《小红的卡片》
- 读写 · 4 · HW · – · three sentences with 第一/第二/第三
- 读写 · 5 · HT · – · four sentences about yourself: name, family size, favourite colour, favourite number

### U4 我的身体
- 听说 · 1 · HA · – · read the 课文 aloud twice, pointing to each body part
- 听说 · 2 · HR · – · 身体歌 three times, the third from memory
- 听说 · 3 · HS · – · three sentences with 左手/右手 about what you do with each hand
- 听说 · 4 · HD · – · compare hands, feet and hair with someone at home, in Chinese
- 听说 · 5 · HP · 4 · describe a family member in five sentences
- 读写 · 1 · HC · – · write 头手目耳大小足
- 读写 · 2 · HF · – · find and circle 又……又…… and 不……也不……
- 读写 · 3 · HE · – · 拓展阅读《我们不一样》
- 读写 · 4 · HW · – · two sentences with 不……也不…… about yourself
- 读写 · 5 · HT · – · five sentences about yourself (body, what you do every day)

### U5 动物朋友
- 听说 · 1 · HA · – · read the 课文 aloud twice, acting out each animal
- 听说 · 2 · HR · – · 咏鹅 three times with a long 鹅, the third from memory
- 听说 · 3 · HS · – · four sentences with 会/不会 about four animals
- 听说 · 4 · HD · – · go outside and find animals, naming each in Chinese
- 听说 · 5 · HP · 4 · four sentences about one animal you found on day 4
- 读写 · 1 · HC · – · write 马鸟鱼虫猫狗爱
- 读写 · 2 · HF · – · circle 只 and 条 and see which animals follow each
- 读写 · 3 · HE · – · 拓展阅读《小红的三个朋友》
- 读写 · 4 · HW · – · three sentences with 一只/一条
- 读写 · 5 · HT · – · a card to an animal friend (小狗，你好！… 我爱你！)

### U6 好吃的
- 听说 · 1 · HA · – · read the dialogue twice, with a voice for each speaker
- 听说 · 2 · HR · – · 悯农（其二） three times, the third from memory
- 听说 · 3 · HS · – · 我最爱吃 / 我爱喝 / 我不爱吃
- 听说 · 4 · HD · – · name your food at a real meal and say 谢谢
- 听说 · 5 · HP · – · be the teacher: teach three food words at home (record yourself if nobody is home)
- 读写 · 1 · HC · – · write 吃喝米水果菜肉
- 读写 · 2 · HF · – · circle 吃 and 喝 and see what goes with each
- 读写 · 3 · HE · – · 拓展阅读《爸爸做的面》
- 读写 · 4 · HW · – · three sentences on what you ate and drank today
- 读写 · 5 · HT · – · a thank-you card to 小红的妈妈

### U7 我的教室
- 听说 · 1 · HA · – · read the 课文 aloud twice, using a teacher's voice for the teacher's lines
- 听说 · 2 · HR · – · 上课歌 three times, the third from memory
- 听说 · 3 · HS · – · four sentences with 上面/下面 about a real table
- 听说 · 4 · HD · – · 开门 / 关门 / 请坐 used for real at home
- 听说 · 5 · HP · – · five sentences about your Chinese classroom
- 读写 · 1 · HC · – · write 书笔门上下中看
- 读写 · 2 · HF · – · circle 上 and 下 and read the words they form
- 读写 · 3 · HE · – · 拓展阅读《我的书包》
- 读写 · 4 · HW · – · where your family sit at meals (坐在……前面)
- 读写 · 5 · HT · – · a note to 王老师 saying you will miss class next week, and why

### U8 春节
- 听说 · 1 · HA · – · read the 课文 aloud twice, the second time faster
- 听说 · 2 · HR · – · 元日 three times, the third from memory
- 听说 · 3 · HS · – · three sentences on what your family does at New Year
- 听说 · 4 · HD · – · New Year greetings to each person at home
- 听说 · 5 · HP · 3 · read the item-17 card at home and add two sentences of your own; can be recorded for the grandparents
- 读写 · 1 · HC · – · write 春节年红火乐龙
- 读写 · 2 · HF · – · circle and count the New Year things in the 课文
- 读写 · 3 · HE · – · 拓展阅读《学校里的舞龙》
- 读写 · 4 · HW · – · three sentences on the colours of New Year things
- 读写 · 5 · HT · – · explain Spring Festival to a classmate who has never had one

## 3. Check results (last line of each run)

- `exercise_check.py --book 1`: `TOTAL: 0 fail, 0 advisory without a verdict`. It was 37 fail and 1 TH7 before. The one remaining advisory is the earlier ED8 B1U3 3/13, which already had a verdict.
- `validate_governance.py content_b1.json`: `0 error(s), 0 warning(s)`. B1U1 S density is 59.7% against the 60% cap.
- `r5_check.py`: `0 failure(s)`
- `cfcs_ladder_check.py`: `FAIL count: 0`
- `pedagogy_check.py`: `0 location(s) for the pedagogy reviewer (12 waived by a reader verdict in pedagogy_waivers.json)`
- `r6_structure_check.py`: `0 failure(s), 0 note(s)`. It asked for no support readings, so `pinyin_gen.py` was not run.
- `pinyin_sync.py content_b1.json`: `content_b1.json: 2064 pairs, 0 sandhi change(s), 0 drifted string(s)`
- `build_backmatter.py content_b1.json` was run twice. The second run changed nothing: md5 `f4091721b3bd54a6d8b94d79ceb74473` before and after. `s_support` is unchanged in every unit (325 declared).
- I also checked every new syllable against dictionary readings. The only differences are deliberate neutral tones (学生, 名字, 喜欢, 时候, 东西, 出来/下来, V不V bu, V一V yi).

## 4. Left for John

1. **All new Chinese is unsigned** and has not been through the language agent: 80 days, 291 fields in `changed.jsonl`.
2. **The 拓展阅读 is set as homework (HE, day 3) in every unit.** If classes already read the 拓展阅读 and answer its questions in class, this is a repeat. The alternative is to replace HE with HM (make something with words on it).
3. **Some days need a family member present, but no Chinese from them:** U3 d4 HQ, U4 d4 HD, U6 d5 HP (a record-yourself fallback is given), U7 d4 HD and U8 d4 HD. This passes P8. A child who is alone at home could not do them.
4. **Recite day "the third time from memory"** may be too hard for 元日 and 悯农 at B1. It is phrased as an attempt.
5. **The B1U1 S-density headroom is 0.3%.** Any later U1 wording should use W/R characters.
6. **Tool limit.** `pinyin_align.REDUP_VERBS` lacks 叫 and 学, so `jiào yi jiào` / `xué yi xué` (correct V一V neutral yi) were flagged as sandhi errors. I reworded those days and did not use `--fix`.
7. **`review.recycle_words` changed in U2–U8.** These lists are generated, so the change follows the new take-home wording (for example, U2 no longer recycles 下次). Validator floors still pass.
