# Run 3b · Book 3 take-home review and redesign

Author: run-3b author b3 (Opus subagent). Date 2026-12-19. Scope: the `take_home` block of all eight B3 units in `/home/user/run3/home_b3/textbooks/content_b3.json`. All new Chinese is **unsigned** and has not been read by the language agent. This is the author's own review (`self-review` under §2), so the exercise-design side stays provisional until an independent reader confirms it.

## 1. Findings before the change

Baseline: `exercise_check.py --book 3` gave **34 fails** (TH3, TH4, TH5), 0 advisories. The checker misses repeats that use different wording. Reading each week as a parent or child would found more.

### E-A (blocks publication)

| # | Where | Finding |
|---|---|---|
| A1 | All 8 units, 听说 | The order goes backwards (TH4). The poem day (`HR`, stage 1) sits on day 3 or 4, after the child has already said their own sentences. `HS` comes twice with no link (TH3). |
| A2 | All 8 units, 读写 | Day 4 (the extension reading, `HE`, stage 2) comes after day 3's own sentences (`HW`, stage 3), so the order goes backwards (TH4). |
| A3 | U4–U8, 听说 day 5 | The week ends on "说给自己听" or a short stage-2 utterance (TH5): day 5 does not use the week. In U5 the 读写 track has `HW` twice (d3, d5). |
| A4 | U5 读写 d3 | "用很久很久以前、后来、变成、从…到…各写一句话" sets the same words as exercise 12 (很久很久以前 · 后来 · 勇敢 · 生气). The class item is set again at home. |
| A5 | U4 读写 d5 | "比一比你住的城市和澳洲别的一个城市" is the extension writing task ("比一比两个地方…也可以是两个城市"). Exercise 15 sets the same comparison a third time. The checker missed it because the bigram overlap was below 0.5. |
| A6 | U8 读写 d5 | "在澳洲过中国的节日，跟在中国过有什么不一样？" asks 课文 question 4 again ("在澳洲过春节，哪一样跟在中国不一样？"). The checker missed this. |

### E-B (weak design a teacher would notice)

| # | Where | Finding |
|---|---|---|
| B1 | U1–U7 读写 d2 | "把有'辶/饣/钅/木/纟/目/土'的字圈出来" is exercise 4's radical hunt again, with the same radical. Day 2 practised nothing that day 5 uses. |
| B2 | U1, U3, U4 读写 d3 | "用 A、B、C、D 各写一句话" has the same shape as exercise 12, with other words. It is a repeat in disguise. |
| B3 | U3 听说 d2 | "你怎么上学？要多长时间？" is exercise 8's task ("从你家到下面的地方，要多长时间？怎么去？") said aloud. In U1, d2 "你家在哪儿？旁边有什么？" is close to exercise 13 Q1. |
| B4 | U3 听说 d5 | "做机场工作人员，问他们四个问题" repeats the class airport role-play (activity). It also needs a partner at home to answer. |
| B5 | U5 读写 d5 | Writing down the partner's story from exercise 13 repeats exercise 14, which already retells that story. It is also the third 8–10-sentence story in the unit, after exercise 15 and the extension writing task. |
| B6 | U7 听说 d2 | "数一数今天你家用了几个塑料袋" is activity step 1. The activity's own home follow-up (a week without plastic bags, reported "下个星期六") had no support in the week. |
| B7 | U1–U3, U7, U8 听说 d5 | These talk-to-family days are not alone-safe (P8). U1–U3 allow English but give no "or record yourself". U7 ("用中文跟家里人说三句话") and U8 d5 need a listener and give no fallback. |
| B8 | U7, U8 听说 d5 | The English and Chinese differ. The English adds "If no one at home speaks Chinese, do it in English and bring the answer back in Chinese", which is not in the Chinese and cannot be done as written. |
| B9 | All units 读写 d1; U6 读写 d3 | "写这一课的十六个字" does not say which sixteen. The i_can line says "十一个字", and U6 d3 says "这一课的十一个字". The intended set is the 11 core characters plus the 5 extension characters (front matter: Stream L adds the extension characters). |
| B10 | All units 读写 d4 | "回答后面的问题" does not say what to produce: written, spoken, or how much. |

### E-C (suggestions)

| # | Where | Finding |
|---|---|---|
| C1 | All 8 units 听说 d1 | Every unit has the identical line "大声读课文两遍，第二遍读得快一点". It has no focus, and children stop reading a prompt that never changes. |
| C2 | U2 听说 d3 | "拍着手读" repeats the poem's own follow-along line ("拍手读，一句四拍"). |
| C3 | U6 听说 d2 | "看一个中文视频" (`HL`) leaves the child to find a suitable video alone. Its three sentences are open. |
| C4 | U8 听说 d3 / 读写 d3 | These assume the family keeps Spring Festival and give no fallback for families who do not. |

## 2. Design choice

The front matter's 带回家 convention says "Day 4 is always the extension reading". I kept it. That fixes 读写 day 4 as `HE` (stage 2), so TH4 needs 读写 days 1–3 at stage 1–2. Each 读写 week therefore runs `HC → HF → HM → HE → HT`:

- write the characters;
- find the unit's pattern in the 课文;
- make something with Chinese words on it;
- read the extension text and write the answers;
- write a text of the child's own that uses day 3, day 2 or day 4.

Each 听说 week runs `HA → HR → HS → HD/HQ → HP`:

- read the 课文 aloud with a focus;
- learn the poem by heart;
- say set sentences of the child's own with the unit's pattern, to a mirror or a recording;
- use the Chinese at home, or ask someone at home (English answers allowed) and say it in Chinese;
- give a one-minute talk built on days 3–4.

Every talk-to-family day offers "可以用英文解释，也可以录下来". No day needs a Chinese-speaking adult. No day uses an r5 `FAMILY` phrase. No day asks the child to listen to a recording (M8). Day 5 of 读写 is brought "下个星期六" to read to the class.

## 3. The new week per unit

Format: track · day · purpose · follows · what the day is for.

**B3U1 我的社区**
- 听说 · 1 · HA · – · read the dialogue in two roles; reread any sentence that did not come out smoothly
- 听说 · 2 · HR · – · learn 《寻隐者不遇》 by heart; record and listen back
- 听说 · 3 · HS · – · three sentences about one's own front door with 旁边/左边/右边 (mirror or recording)
- 听说 · 4 · HD · – · on a real trip out, name each place passed; say which places are near and which are far
- 听说 · 5 · HP · 4 · a one-minute "社区小导游" of the real neighbourhood for someone at home; or record yourself
- 读写 · 1 · HC · – · write the 11 core + 5 extension characters three times each, with pinyin
- 读写 · 2 · HF · – · number the 课文 sentences that say where a place is; circle the place names
- 读写 · 3 · HM · – · a labelled map of the way from home to school (five places)
- 读写 · 4 · HE · – · read 《我们的社区中心》 and write the answers
- 读写 · 5 · HT · 3 · five or six sentences on the way to school, using the day-3 map; read to the class next Saturday

**B3U2 饮食和健康**
- 听说 · 1 · HA · – · read the dialogue in two roles, saying each food and drink a little louder
- 听说 · 2 · HR · – · learn the chant 《身体好》 by heart; record and listen back
- 听说 · 3 · HS · – · three sentences of the child's own with 吃得/睡得/跑得
- 听说 · 4 · HD · – · at dinner, name five foods and say which one is good for you and why
- 听说 · 5 · HP · 4 · "小医生" for one minute: eat more of what, less of what, and why; or record yourself
- 读写 · 1 · HC · – · the sixteen characters, three times each, with pinyin
- 读写 · 2 · HF · – · circle and count 常常, 觉得 and 吃得 in the 课文
- 读写 · 3 · HM · – · a four-row "what I ate today" sheet, with the healthy items ticked
- 读写 · 4 · HE · – · read 《爷爷的一天》 and write the answers
- 读写 · 5 · HT · 3 · ask an adult about childhood snacks (English fine); five sentences comparing them with the day-3 sheet

**B3U3 旅行**
- 听说 · 1 · HA · – · read paragraph by paragraph; after each one, say what they travelled in
- 听说 · 2 · HR · – · learn 《早发白帝城》 by heart; record and listen back
- 听说 · 3 · HS · – · one sentence each with 坐/骑/开 about how one's own family gets around
- 听说 · 4 · HQ · – · someone at home tells about their first flight (English fine); the child says it in Chinese
- 听说 · 5 · HP · 3 · a one-minute "旅行小导游" for a trip the child would like to take the family on; or record yourself
- 读写 · 1 · HC · – · the sixteen characters, three times each, with pinyin
- 读写 · 2 · HF · – · circle the vehicles; number the sentences that say how long a journey takes
- 读写 · 3 · HM · – · make a train or plane ticket (from, to, departure, arrival)
- 读写 · 4 · HE · – · read 《爷爷的火车》 and write the answers
- 读写 · 5 · HT · 3 · six to eight sentences on a trip with a friend from China, using the day-3 ticket

**B3U4 中国和澳大利亚**
- 听说 · 1 · HA · – · read the dialogue in two roles, saying the numbers and city names a little louder
- 听说 · 2 · HR · – · learn 《回乡偶书》 by heart; record and listen back
- 听说 · 3 · HS · – · three 比 sentences comparing oneself with someone in the family
- 听说 · 4 · HD · – · look up today's temperature in Beijing and at home; two 比 sentences
- 听说 · 5 · HP · 4 · a one-minute weather report for the two cities from day 4; or record yourself
- 读写 · 1 · HC · – · the sixteen characters, three times each, with pinyin
- 读写 · 2 · HF · – · number the same/different sentences; circle 最, 跟 and 越…越…
- 读写 · 3 · HM · – · a map of China and Australia with 东南西北, Beijing, Shanghai and the child's own city
- 读写 · 4 · HE · – · read 《中国的南方和北方》 and write the answers
- 读写 · 5 · HT · 3 · a "which city?" puzzle in five or six sentences for classmates to answer next Saturday

**B3U5 故事和传说**
- 听说 · 1 · HA · – · read in two roles; read Grandma's story slowly, as if to a young child
- 听说 · 2 · HR · – · learn 《乞巧》 by heart; record and listen back
- 听说 · 3 · HS · – · retell 牛郎织女 without the book in five sentences, with 从前 and 后来
- 听说 · 4 · HQ · – · someone at home tells a story from their own childhood (English fine); three sentences in Chinese
- 听说 · 5 · HP · 4 · tell that family story in Chinese (很久很久以前 … 后来 … what it is about); or record yourself
- 读写 · 1 · HC · – · the sixteen characters, three times each, with pinyin
- 读写 · 2 · HF · – · circle 从前, 后来 and 变成; underline where Grandma tells the legend
- 读写 · 3 · HM · – · the legend as a four-picture strip with one sentence under each picture
- 读写 · 4 · HE · – · read 《叶公好龙》 and write the answers
- 读写 · 5 · HT · 4 · six to eight sentences written to the Weaver Maid or to Lord Ye: did they do right, and what would you tell them

**B3U6 科技和生活**
- 听说 · 1 · HA · – · read paragraph by paragraph; after each one, say what it said
- 听说 · 2 · HR · – · learn the chant 《电脑歌》 by heart; record and listen back
- 听说 · 3 · HS · – · four sentences with 能 and 不能 about the family's computer or phone
- 听说 · 4 · HD · – · before gaming, say in Chinese how long and what comes next; then switch off
- 听说 · 5 · HP · 3 · a one-minute "小老师" talk on one device at home; or record yourself
- 读写 · 1 · HC · – · the sixteen characters, three times each, with pinyin
- 读写 · 2 · HF · – · underline and count the 课文 sentences with 能 and with 可是
- 读写 · 3 · HM · – · Chinese name labels for the computer, TV and phones at home
- 读写 · 4 · HE · – · read 《从前没有电脑》 and write the answers
- 读写 · 5 · HT · 2 · eight to ten sentences on phones in twenty years, using 能 and 可是 (may be typed with pinyin)

**B3U7 保护环境**
- 听说 · 1 · HA · – · read twice; read the teacher's closing words the way a teacher would say them
- 听说 · 2 · HR · – · learn 《春晓》 by heart; record and listen back
- 听说 · 3 · HS · – · three sentences with 先…再…最后… on what to do with an empty plastic bottle
- 听说 · 4 · HD · – · take up the class "no plastic bags" week; say each day how many bags were used (supports the activity's Saturday report)
- 听说 · 5 · HP · 4 · a one-minute "环保小老师": three things our family can do; or record yourself
- 读写 · 1 · HC · – · the sixteen characters, three times each, with pinyin
- 读写 · 2 · HF · – · underline what people did for the environment; circle 保护, 节约 and 干净
- 读写 · 3 · HM · – · Chinese labels for the bins at home
- 读写 · 4 · HE · – · read 《一个塑料袋走了多远》 and write the answers
- 读写 · 5 · HT · – · a notice for the neighbours (six to eight sentences): a local problem, what to do, and a call to join in

**B3U8 节日文化**
- 听说 · 1 · HA · – · read paragraph by paragraph; read the greetings happily
- 听说 · 2 · HR · – · learn 《元日》 by heart; record and listen back
- 听说 · 3 · HS · – · four 祝你… wishes for four different people (mirror or recording)
- 听说 · 4 · HQ · – · an adult tells how they kept Spring Festival as a child, or another festival (English fine); three sentences in Chinese
- 听说 · 5 · HP · 4 · a one-minute comparison of that festival with this year's at home, using 跟…一样; or record yourself
- 读写 · 1 · HC · – · the sixteen characters, three times each, with pinyin
- 读写 · 2 · HF · – · underline the family's greetings; circle the foods
- 读写 · 3 · HM · – · a festival card with a 祝你… wish, given to someone at home
- 读写 · 4 · HE · – · read 《"年"是什么》 and write the answers
- 读写 · 5 · HT · 4 · eight to ten sentences: if Nian came to where you live today (先…再…), and what matters most at New Year

Each finding is resolved as follows:

- A1–A3 by the new order;
- A4, B2 and B3 by own-sentence days built on new contexts;
- A5, A6 and B5 by new day-5 genres (a puzzle, a festival scenario, a letter to a character);
- B1 by the pattern hunt;
- B4 and B6 by days that build on the class activity and name it;
- B7 and B8 by the record-yourself option and English rewritten to match the Chinese;
- B9 by naming 11 + 5;
- B10 by "write one or two sentences per question";
- C1–C4 by a focus of its own for each unit's day 1, a new HR wording, dropping the video day, and a festival fallback.

## 4. Check results (last line of each, final file)

- `python3 exercise_check.py --book 3` → `TOTAL: 0 fail, 0 advisory without a verdict` (no TH7 or ED advisory, so `exercise_design_waivers.json` was not changed)
- `python3 validate_governance.py content_b3.json` → `0 error(s), 0 warning(s)`
- `python3 r5_check.py` → `0 failure(s)`
- `python3 cfcs_ladder_check.py` → `FAIL count: 0`
- `python3 pedagogy_check.py` → `0 location(s) for the pedagogy reviewer (12 waived by a reader verdict in pedagogy_waivers.json)`
- `venv python r6_structure_check.py` → `0 failure(s), 0 note(s)` (no support readings asked for; `pinyin_gen.py --support` not run)
- `venv python pinyin_sync.py content_b3.json` → `content_b3.json: 1674 pairs, 0 sandhi change(s), 0 drifted string(s)`
- `python3 build_backmatter.py content_b3.json` twice → the second run changed nothing (md5 `ff906cc46a87fc76cc127dcb720775d0` both times)

The first run of `build_backmatter.py` regenerated some generated fields:

- `s_support`: U1 drops 机 and U2 drops 拍, because the new take-home no longer uses them.
- The `review.recycle_words` / `recycle_pinyin` of U3–U8: earlier-unit words such as 导游, 地图, 比较 and 高兴 that the new take-home reuses.
- The appendix `s_support_index`, and the total from 235 to 233.

No exercise, 课文, extension or other hand-written block was changed.

`changed.jsonl` has 226 lines:

- 207 take-home fields: 80 `task_zh`, 80 `task_en`, 32 `purpose` and 15 `follows`;
- 19 generated fields.

## 5. Left for John

1. **Front matter contradicts M8.** The B3 带回家 convention (`bands[0].front_matter.conventions`, English) says "Your teacher will share the recordings." No recordings exist (M8). I did not edit it because front matter is outside this brief. It probably needs the same fix in every book. The same note also fixes "Day 4 is always the extension reading", which this redesign keeps.
2. **New Chinese is unread.** All 80 new `task_zh` strings are unsigned and the language agent has not read them. Wording choices to look at:
   - "名字条" (U6);
   - "说一分钟天气" (U4; 报/视 are not yet licensed in U4, so "天气报告" and "电视上" could not be used);
   - "做一做课上说的'不要塑料袋'" (U7; 试 is not licensed).
3. **The review needs an independent reader.** This is a self-review, so the exercise-design side for B3 take-home stays provisional until an independent reader records no open E-A or E-B finding.
4. **Some days need someone at home to answer or listen.** U2 d5, U3 d4, U5 d4 and U8 d4 ask someone at home, with English allowed (P8). The 听说 day-5 talks need a listener, or a recording instead. If John wants every day fully solo, the asking days should become `bonus`.
5. **读写 day 3 is `HM` in every unit.** This follows from keeping "Day 4 is always the extension reading". If John drops that convention, day 3 could become `HW` and the extension reading could move to day 2.
