# Run 3b · Book 2 take-home redesign (N = 2)

Author: run-3b author b2 (Claude Opus 5.5, `claude-opus-5-5`). Worked only in `home_b2/textbooks/`, on `content_b2.json`. This is a self-review: the exercise-design side for B2 take-home stays provisional until an independent reader confirms it (Reviewer §2). All new Chinese is unsigned and has not been through the language agent.

## 1. Findings before the change

Baseline `exercise_check.py --book 2`: 54 fail, 2 open TH7 advisories (U3 听说 d3, U8 读写 d3).

**E-A (blocks publication)**

1. **The 听说 week ran backwards in U2–U8 and repeated a purpose in all eight units.** Day 4 was always "读课文，找一找…，再自己说一遍" (HA, a reading-and-finding task) after a speaking day. Day 5 was a one-line set sentence (HS), so the week never reached real use or a talk. U1 had HA on days 1 and 3. (TH3 ×15, TH4 ×7, TH5 ×7.)
2. **The 读写 week ended on a labelled drawing (HM) after the writing day in all eight units.** U2 had no writing of the child's own at all (TH4 ×14, TH5 ×9). In U1, day 5 only asked the child to draw a clock and copy 八点半.
3. **Days that set a class item again:**
   - U2 读写 d3 (write your name and class on a card, bring it to school) = activity 我们班的名字, steps 1–2.
   - U3 读写 d5 (seven boxes of weather labelled 晴/阴/雨) = activity 七天的天气. It also could not be done in one 10–15-minute day.
   - U5 读写 d5 (map with 北/南, write where you live) = activity 画一张我家的地图.
   - U7 读写 d3 (your family's festival, which day, what you eat, what you like) = the extension writing task.
   - U3 听说 d3 ≈ 课文 Q3 (今天的天气怎么样, TH7 0.50).
   - U5 听说 d3 and 读写 d3 (what is east/west/north/south of your home) ≈ 课文 Q3 and the extension writing scaffold.
   - U8 读写 d3 (how you and your friend differ) ≈ item 13 (TH7 0.53) and 课文 Q2.
4. **The day-4 听说 tasks were 课文 questions in disguise.** Examples: U1 d3 "明明几点起床、几点睡觉" = 课文 Q1; U3 d4 "明明最爱哪个季节、为什么" = 课文 Q2; U7 d4 = 课文 Q2 / item 8. These were reading tasks on the speaking track.
5. **U8 TH2:** "也可以自己录一遍" was set on two days.

**E-B**

6. **读写 d2 had no purpose of its own.** In every unit it asked the child to circle four characters that day 1 had just had them write.
7. **读写 d4 ("回答后面的问题") did not say what to produce.** The third 拓展阅读 question is always a 说一说.
8. **U6 读写 d3 could not be done as intended.** It asked the child to copy three items from a home receipt, which in Melbourne is in English, so there was no Chinese to copy.
9. **Several days had no stated product.** U4 听说 d3 (go out and move, say what you did) and U2 听说 d5 (favourite lesson and why) were each one line of speech.
10. **The English differed from the Chinese:**
    - U1–U6 听说 d2: 读 was translated as "Say".
    - U3 读写 d5: 圈 was translated as "boxes".
    - U6 听说 d5: 我今天要买 was translated as "what you would buy".
    - U1 读写 d3: the Chinese is "写一写：…再写你自己的", while the English says "Copy the sentence".
11. **Every 读写 day 5 was disconnected from days 1–4.** It was a drawing on the unit topic that used neither the day-4 reading nor the day-3 writing.

**E-C**

12. **The front matter 带回家 convention (generated and shared by all four books) says "Your teacher will share the recordings."** This contradicts M8 (no recordings exist). It also says "Day 4 is always the extension reading." I kept HE on 读写 day 4 so that the second statement stays true. I did not change the front matter (it is outside take-home, and no check forces the change). This is for John or the structure lead.
13. **Every unit repeated the same day templates.** 读写 d1 (HC), d4 (HE) and 听说 d2 (HR) are worded alike in all eight units. These are routine slots, and the reader decides whether that is too uniform.

## 2. The new week per unit

Pattern in every unit:

- **听说:** HA (stage 1) → HR (1) → HS (2) → HD or HQ (3) → HP (4).
- **读写:** HC (1) → HF (1) → HM (2) → HE (2, day 4 as the front matter promises) → HT (4).

No purpose appears twice in a track, so TH3 needs no `follows`. `follows` is set only where the wording names the earlier day.

### B2U1 我的一天
- 听说 · 1 · HA · – · read the 课文; on the second read, answer Mingming's closing 你呢？
- 听说 · 2 · HR · – · 长歌行 three times, then once without the book (to family or recorded)
- 听说 · 3 · HS · – · three own 先…然后 sentences (morning, after school, evening), self-recorded
- 听说 · 4 · HQ · – · ask a family member their getting-up and bedtimes (English allowed), say them in Chinese
- 听说 · 5 · HP · – · talk "我家的早上" (4–5 sentences) from days 3–4
- 读写 · 1 · HC · – · nine characters, one line each, then each once from memory
- 读写 · 2 · HF · – · circle and count the times of day in the 课文
- 读写 · 3 · HM · – · four pictures of the morning, each labelled with own time
- 读写 · 4 · HE · – · 《王老师的星期六》, first two questions answered in writing
- 读写 · 5 · HT · 3 · note to the family about tomorrow morning (times, 先…然后), from the day-3 pictures

### B2U2 我的学校
- 听说 · 1 · HA · – · read the 课文; Teacher Wang's lines in a teacher's voice
- 听说 · 2 · HR · – · 观书有感, then once without the book
- 听说 · 3 · HS · – · three own sentences about your Chinese class, self-recorded
- 听说 · 4 · HD · – · use 我去上学了 / 我回来了 / 请你教我 for real at home
- 听说 · 5 · HP · – · play teacher: a five-minute lesson for someone at home (recorded if no one is free)
- 读写 · 1 · HC · – · nine characters plus self-test
- 读写 · 2 · HF · – · circle and count 说 听 问 答 读
- 读写 · 3 · HM · – · three classroom-language cards for the day-5 lesson
- 读写 · 4 · HE · – · 《我们的教室》, two answers in writing
- 读写 · 5 · HT · – · note to your Chinese teacher about the unit's characters, brought to school

### B2U3 天气和季节
- 听说 · 1 · HA · – · read the 课文, voicing 因为 / 所以 / 但是
- 听说 · 2 · HR · – · 江雪, then once without the book
- 听说 · 3 · HS · – · three own 因为…所以 sentences about weather, self-recorded
- 听说 · 4 · HD · – · tell the family today's weather and whether to take an umbrella
- 听说 · 5 · HP · – · weather talk for yesterday / today / tomorrow with 因为…所以
- 读写 · 1 · HC · – · nine characters plus self-test
- 读写 · 2 · HF · – · circle the four seasons; which comes up most (秋天, 5)
- 读写 · 3 · HM · – · labelled picture of your favourite season
- 读写 · 4 · HE · – · 《王老师的冬天》, two answers in writing
- 读写 · 5 · HT · – · note to Teacher Wang: winter here vs winter in China, with 但是

### B2U4 活动和运动
- 听说 · 1 · HA · – · read the 课文; Xiaohong's lines in her voice
- 听说 · 2 · HR · – · 登鹳雀楼, then once without the book
- 听说 · 3 · HS · – · three own 得 sentences about yourself, self-recorded
- 听说 · 4 · HD · – · move with someone at home, using 一、二、三，跑！/ 你跑得真快！
- 听说 · 5 · HP · 4 · talk about that outing (who ran faster, who jumped higher)
- 读写 · 1 · HC · – · nine characters plus self-test
- 读写 · 2 · HF · – · circle each 得 phrase and count them (4)
- 读写 · 3 · HM · – · picture of your favourite sport with two own sentences
- 读写 · 4 · HE · – · 《小红的运动会》, two answers in writing
- 读写 · 5 · HT · – · card to Xiaohong responding to the day-4 reading

### B2U5 在澳大利亚
- 听说 · 1 · HA · – · read the 课文 twice, faster the second time
- 听说 · 2 · HR · – · 望天门山, then once without the book
- 听说 · 3 · HS · – · own sentences with 住在 / 离 / 从…到…要, self-recorded
- 听说 · 4 · HQ · – · a family member's childhood city and how far it is (English allowed), said with 离
- 听说 · 5 · HP · – · guided walk outside home, five sentences (fallback: talk over a little map, recorded)
- 读写 · 1 · HC · – · nine characters plus self-test
- 读写 · 2 · HF · – · circle 东西南北; find what is north and south of Mingming's home
- 读写 · 3 · HM · – · card: 我住在… plus one labelled nearby place and its direction
- 读写 · 4 · HE · – · 《小红的地图》, two answers in writing
- 读写 · 5 · HT · – · card to Xiaohong about an outing (direction, distance, what you did)

### B2U6 购物
- 听说 · 1 · HA · – · read the dialogue with a voice for each speaker
- 听说 · 2 · HR · – · 金缕衣, then once without the book
- 听说 · 3 · HS · – · rehearse buyer and seller alone (多少钱, price, 一共/找你), self-recorded
- 听说 · 4 · HD · – · read a real receipt aloud in Chinese (how many things, total)
- 听说 · 5 · HP · – · run a little shop with someone at home (they may speak English; recorded fallback)
- 读写 · 1 · HC · – · nine characters plus self-test
- 读写 · 2 · HF · – · circle and count the money amounts in the 课文
- 读写 · 3 · HM · – · three price tags for things at home
- 读写 · 4 · HE · – · 《小红的小红包》, two answers in writing
- 读写 · 5 · HT · – · door notice for your own shop, modelled on item 10 (named: 照第十题的样子)

### B2U7 中秋与端午
- 听说 · 1 · HA · – · read the 课文 twice, faster the second time
- 听说 · 2 · HR · – · 十五夜望月, then once without the book
- 听说 · 3 · HS · – · three 吗 questions with own answers, self-recorded
- 听说 · 4 · HQ · – · a family member's childhood festival and food (English allowed), said in Chinese
- 听说 · 5 · HP · – · then-and-now festival talk from day 4
- 读写 · 1 · HC · – · nine characters plus self-test
- 读写 · 2 · HF · – · circle and count 圆 (5); find what is round
- 读写 · 3 · HM · – · draw tonight's moon and write whether it is round and bright
- 读写 · 4 · HE · – · 《屈原和粽子》, two answers in writing
- 读写 · 5 · HT · – · card explaining 端午节 and 粽子 to a friend who does not keep it

### B2U8 我的朋友
- 听说 · 1 · HA · – · read the dialogue with three voices
- 听说 · 2 · HR · – · 赠汪伦, then once without the book, to a friend or recorded
- 听说 · 3 · HS · – · three own 比 sentences about people at home, self-recorded
- 听说 · 4 · HD · – · thank people at home three times with 谢谢你帮我…
- 听说 · 5 · HP · – · talk about a friend outside your class (5 sentences)
- 读写 · 1 · HC · – · nine characters plus self-test
- 读写 · 2 · HF · – · circle and count 比 (3) and 会 (6)
- 读写 · 3 · HM · – · friend card: picture, name, two describing words
- 读写 · 4 · HE · – · 《新同学》, two answers in writing
- 读写 · 5 · HT · 3 · card to that friend (better at, alike, want to do together)

### Constraints held

- **No 听说 day asks the child to listen to a recording (M8).**
- **No day uses an r5 `FAMILY` phrase.** Family days say the person may answer in English, or have a "record yourself" fallback (P8). The HD days in U2, U3, U4 and U8 need someone at home to speak to, but that person may know no Chinese (see §4).
- **Every day uses only characters already taught (W) or recognised (R) in Book 2, the support list (S) or the instruction lexicon.** I reworded to avoid 拼, 背, 告诉, 如, 报告, 导, 拿 and similar characters.
- **No pattern is used before its unit.** 得 first appears in U4 and 过 in U7.
- **Only take-home changed by hand.** No exercises, texts or other blocks were edited. `build_backmatter.py` then regenerated three things:
  - `s_support`: 久 moves from U5 to U7 (the old U5 take-home had 要多久).
  - `review.recycle_words` / `recycle_pinyin` in U3–U8.
  - The appendix `s_support_index`.
- **No waivers were needed.** Both open TH7 advisories went away with the redesign, so `exercise_design_waivers.json` is unchanged.

## 3. Check results (last line of each)

- `python3 exercise_check.py --book 2` → `TOTAL: 0 fail, 0 advisory without a verdict` (Book 2: 0 fail, 2 advisory, both pre-existing ED10/ED12 items with verdicts)
- `python3 validate_governance.py content_b2.json` → `0 error(s), 0 warning(s)`
- `python3 r5_check.py` → `0 failure(s)`
- `python3 cfcs_ladder_check.py` → `FAIL count: 0`
- `python3 pedagogy_check.py` → `0 location(s) for the pedagogy reviewer (12 waived by a reader verdict in pedagogy_waivers.json)`
- `r6_structure_check.py` (venv) → `0 failure(s), 0 note(s)`. It asked for no support readings, so `pinyin_gen.py --support` was not run.
- `pinyin_sync.py content_b2.json` (venv) → `content_b2.json: 2104 pairs, 0 sandhi change(s), 0 drifted string(s)`
- `python3 build_backmatter.py content_b2.json`:
  - The first run regenerated `s_support`, `recycle_words` and the appendix.
  - The second run changed nothing (md5 `3e6918809babe40494602275a6a38659` before and after).

## 4. Left for John

1. **Front matter 带回家 convention (all books, generated).** "Your teacher will share the recordings" contradicts M8. "Day 4 is always the extension reading" now constrains the 读写 week (kept true here). Wording change: John's call, or the structure lead's.
2. **Sign-off on 80 new take-home days (160 strings, plus `purpose`).** Wording is plain Book-2 register but unreviewed by the language agent.
3. **An independent exercise-design reader is still needed for B2 take-home.** This is a self-review.
4. **Days that need a person at home:**
   - **HD days (U2, U3, U4, U8):** real use with someone at home. That person may speak only English, and these days have no recorded fallback by design.
   - **HP days in U2, U5 and U6:** each has a recorded fallback.
5. **`build_backmatter.py` matches recycle words by substring.** "对了" is now listed in U3–U8 because of 说对了没有. I avoided the worse cases (小时 from 小时候, 十分 from 十分钟, 比 from 比如) by rewording. A generator fix is for whoever owns the script.
6. **读写 day 1 asks for the nine core characters only.** The four 拓展 characters are left optional, as the conventions say. Say if Stream L should write all thirteen.
7. **Weather-dependent tasks:** U7 读写 d3 (draw tonight's moon) and U3 听说 d4 (look outside) depend on the sky. Acceptable, but noted.
