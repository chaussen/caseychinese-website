# Run 3b · Book 4 take-home redesign (author b4, 19 Dec 2026)

Scope: the `take_home` block of all eight B4 units, `content_b4.json` only. No exercise, text or other authored block was changed. The waivers file was not needed because no TH7 advisory came up. One generated field changed (B4U5 `review.recycle_words`, see below). Everything here is unsigned until John reads it. The ledger and the progression file are untouched.

Severity: **E-A** means a child or parent cannot do the task as written, or the task breaks a rule (P8, M8, wrong English). **E-B** is a design defect: a repeat, the wrong order, the wrong label, or no own production. **E-C** is polish.

## 1. Findings before the change

Machine baseline (`exercise_check.py --book 4`): 36 fails and 1 TH7 advisory without a verdict. The fails were TH4 ×27, TH3 ×10 (some days had both) and TH5 ×2.

### E-A
- **B4U2 读写 d2** "找出课文里的三个问句". The text has more than three questions (小红's two, 明明's, 王老师's, and the closing 你呢…), so "the three questions" cannot be found as stated.
- **B4U8 听说 d3** "对着家里的人说三分钟". This reads to family but has no "or record yourself" (P8). Three minutes is also long for an unscripted talk.
- **B4U6 读写 d3** "写下你的中文名，一个字一个字说一说它是什么意思". A child without a Chinese name, or who does not know what it means, needs a Chinese-speaking adult (P8). It also repeats EX14 (name story) and 拓展阅读 question 5.
- **English differs from the Chinese** in four places:
  - U1 读写 d5 and U5 读写 d5: the English adds sentence counts that the Chinese lacks.
  - U2 听说 d3: "grandparents' day" for 爷爷那时候 (grandfather).
  - U6 听说 d4: the English does not name the poem.
- **Outside my scope, not edited:** the front-matter convention 带回家 says in English "Your teacher will share the recordings". This contradicts M8 (no recordings exist). Left for John.

### E-B (all eight units unless named)
- **Recitation on day 4.** Each 听说 week had 背诗 on day 4, after stage-3/4 talks. This was TH4 in every unit.
- **Reading after writing.** 读写 day 4 (拓展阅读) came after a day-3 "write sentences" day. This was TH4 in every unit; U4 also had HM after HW.
- **Day 5 finished or rewrote a class item.** It set nothing new and the child made nothing of their own: EX15 in U1–U4, U6 and U7, EX16 in U5, EX14 in U8. U8 听说 d5 also rehearsed the EX14 speech that EX15 delivers in class.
- **Same purpose twice without a link, and weeks that end early:**
  - Without `follows` (TH3): HP in U1, U3, U4 and U8; HS three times in U6; HW three times in U6 and U8, twice in U7.
  - Weeks ending on a stage-1/2 day (TH5): U5 (HL) and U6 (HS).
- **Days that repeat a class item:**
  - U1 听说 d2 ≈ EX10 Q1; d5 ≈ EX14 and 课文 Q5.
  - U2 听说 d3 ≈ EX10 Q1.
  - U3 听说 d2 ≈ EX10; d5 restates the 课文's own question; 读写 d3 is the activity's question.
  - U4 读写 d2 = 课文 Q1, and d3 (timeline of the same four dynasties) repeats d2 inside the week; 听说 d2 and d5 ≈ EX15 and the activity.
  - U5 读写 d3 = activity step 2 (TH7 0.71); 听说 d5 re-asks EX13.
  - U6 听说 d3 ≈ activity step 4 and the extension writing task; 读写 d2 = 课文 Q3.
  - U7 听说 d2–d3 ≈ EX10 Q1; d5 ≈ EX10 Q2.
  - U8 读写 d2 = 课文 Q2; 读写 d3 = activity step 2.
- **Wrong labels:**
  - U2 听说 d2 was HD but is listening; U8 听说 d2 was HP but is listening.
  - U5 听说 d5 was HL but is speaking; U7 听说 d2 was HL but is reading lyrics.
  - U4, U6 and U8 读写 d2 were HW but are find-and-copy tasks.
- **Hard to do alone.** U2 读写 d3 asks the child to read real Chinese news alone and summarise it in writing.
- **Home used only as an audience.** No day asked the child to use Chinese with someone at home and bring something back (HQ/HD) except U8 d3.

### E-C
- 听说 d1 was the same line in all eight units ("大声读课文两遍，第二遍读得快一点") and never pointed at what the text is for.
- 读写 d1: 19 characters × 5 with pinyin (95 characters) is at the top of the 15 minutes and has no self-check.
- "回答后面的问题" did not say whether to answer aloud or in writing.
- U1 and U3 读写 d2 ("王老师说的三句/两句话") were open, with no clear product.

## 2. Design

Each track is a designed week, the same shape in every unit, with each unit's own content:

- **听说 (for everyone): HA → HR → HS → HQ/HD → HP.** Read the 课文 with a focus, recite the poem, say set sentences of your own with the unit's pattern, use Chinese at home, then a one-minute talk of your own that uses day 3 or 4.
  - HQ days let the person at home answer in English, and the child does the Chinese (P8).
  - Every day that speaks to family also says 也可以只录下来 or 家里没有人的时候，就录下来.
  - No day asks the child to listen to a recording (M8).
  - The 听说 track never depends on 读写, because Stream S children do only 听说.
- **读写 (Stream L and anyone who wants more): HC → HF → HM → HE → HT.**
  - The 拓展阅读 stays on day 4, as the front matter promises ("Day 4 is always the extension reading"). So day 3 is a stage-2 "make something with words" (HM) that prepares day 5, and the child's own sentences come in the day-5 text (HT, stage 4).
  - Day 5 always builds on day 3 (`follows: 3`) and has a real reader: a friend, a parent, a classmate, a writer or a worker.
- Days 1 and 4 of 读写 keep one routine line across units. Day 1: 19 characters ×3, then once from memory, circling errors. Day 4: answer the reading's questions in writing.
- Building on a class item happens once, by naming it: U4 听说 d4 retells the EX16 home interview in Chinese.

## 3. The new week per unit
Format: track · day · purpose · follows · what it is for.

**B4U1 我的未来**
- 听说 · 1 · HA · – · read the 课文; Ms Wang's lines, slow on the 只要……就…… sentence
- 听说 · 2 · HR · – · recite 登飞来峰, record, re-recite the weak line ×3
- 听说 · 3 · HS · – · three own sentences with 只要……就……, recorded
- 听说 · 4 · HQ · – · ask someone at home their childhood dream and what they did (English OK); retell in Chinese
- 听说 · 5 · HP · 4 · one-minute talk: their dream, my dream, one 只要……就…… step for next month
- 读写 · 1 · HC · – · 19 characters ×3, once from memory, circle errors
- 读写 · 2 · HF · – · find and count the 一步一步 sentences; copy a favourite
- 读写 · 3 · HM · – · "我的半年计划" sheet: goal plus three weekly actions
- 读写 · 4 · HE · – · 《王老师的两条路》, answers in writing
- 读写 · 5 · HT · 3 · letter to a friend (6–8 sentences) about the plan, asking them to check in monthly

**B4U2 媒体和流行文化**
- 听说 · 1 · HA · – · read the 课文; pause after Ms Wang's three points
- 听说 · 2 · HR · – · recite 题西林壁, record, fix wrong characters
- 听说 · 3 · HS · – · watch one Chinese news item (3 min); two own sentences with 虽然……但是……
- 听说 · 4 · HD · 3 · at dinner tell the news in Chinese, then English (record if no one is home)
- 听说 · 5 · HP · – · one-minute "我家新闻": three true items from home, as a newsreader
- 读写 · 1 · HC · – · as U1
- 读写 · 2 · HF · – · find, count and sort the media words (old and new media)
- 读写 · 3 · HM · – · "我的一天和媒体" log: media used yesterday, time, content
- 读写 · 4 · HE · – · 《我家的三个人》, answers in writing
- 读写 · 5 · HT · 3 · paragraph (6–8 sentences): my media day, what is useful, what to do less and more

**B4U3 社会议题**
- 听说 · 1 · HA · – · read the 课文; two voices for the two views
- 听说 · 2 · HR · – · recite 悯农（其一）, record, then recite without the book
- 听说 · 3 · HS · – · housework question: one 我支持……因为…… and one 我反对……因为……
- 听说 · 4 · HQ · 3 · ask someone at home their view and reason (English OK); report it in Chinese
- 听说 · 5 · HP · 4 · one-minute talk: their view, mine, a plan we both accept
- 读写 · 1 · HC · – · as U1
- 读写 · 2 · HF · – · find one sentence each for 责任, 义务 and 应该, and who says it
- 读写 · 3 · HM · – · labelled map: three places where someone works for everyone
- 读写 · 4 · HE · – · 《星期六的食物银行》, answers in writing
- 读写 · 5 · HT · 3 · thank-you note (5–6 sentences) to one person from the map

**B4U4 历史和文化**
- 听说 · 1 · HA · – · read the 课文; dynasty names and 丝绸之路 slow and firm
- 听说 · 2 · HR · – · recite 乌衣巷, record, recite again pausing per line
- 听说 · 3 · HS · – · something I use or eat that came from far away: three sentences with 不但……而且……
- 听说 · 4 · HQ · – · after EX16 (the home interview), retell the old object's story in Chinese
- 听说 · 5 · HP · 3 · one-minute "一样东西的旅行" (the day-3 thing or the day-4 object)
- 读写 · 1 · HC · – · as U1
- 读写 · 2 · HF · – · find and copy the time words in the 课文
- 读写 · 3 · HM · – · family timeline: five years and five events; a question mark where unknown
- 读写 · 4 · HE · – · 《奶奶的一块丝绸》, answers in writing
- 读写 · 5 · HT · 3 · "我家的历史" paragraph (6–8 sentences) with 以前, 后来 and 现在

**B4U5 学习和工作**
- 听说 · 1 · HA · – · read the letter aloud as Mingming, to the manager
- 听说 · 2 · HR · – · recite 冬夜读书示子聿, record, slowest line ×3
- 听说 · 3 · HS · – · three things I can do, with 第一/第二/第三 and an example each
- 听说 · 4 · HQ · – · someone at home tells about their first job (English OK); retell in Chinese
- 听说 · 5 · HP · 3 · one-minute interview self-introduction for that job, using day 3
- 读写 · 1 · HC · – · as U1
- 读写 · 2 · HF · – · find how the letter opens and closes
- 读写 · 3 · HM · – · own advert: tutoring children (what, when, price)
- 读写 · 4 · HE · – · 《第一天上班》, answers in writing
- 读写 · 5 · HT · 3 · email reply to a parent who saw the advert (6–8 sentences), closing as found on day 2

**B4U6 跨文化身份**
- 听说 · 1 · HA · – · read the 课文; slow, with pauses, at 华人, 华侨 and 华裔
- 听说 · 2 · HR · – · recite 九月九日忆山东兄弟, record, fix errors
- 听说 · 3 · HS · – · at festival time, whom I miss most and why (from the poem): three sentences
- 听说 · 4 · HQ · – · how someone at home celebrated as a child (English OK); retell in Chinese
- 听说 · 5 · HP · 4 · one-minute talk: their festivals and mine, same and different, ending with 既……也……
- 读写 · 1 · HC · – · as U1
- 读写 · 2 · HF · – · find place names in the 课文 and whose each is
- 读写 · 3 · HM · – · own labelled tree (the 课文's image): three roots and three things here
- 读写 · 4 · HE · – · 《我有两个名字》, answers in writing
- 读写 · 5 · HT · 3 · note to a classmate newly arrived from China (5–6 sentences)

**B4U7 文学和艺术**
- 听说 · 1 · HA · – · read the 课文 with rhythm (long sentences slow, short ones quick)
- 听说 · 2 · HR · – · recite 论诗（其二） with the 4+3 pause, record
- 听说 · 3 · HS · – · four 好像……一样 comparisons about things at home
- 听说 · 4 · HQ · – · someone at home names a line they love (English OK); say in Chinese why it is good
- 听说 · 5 · HP · 3 · one-minute spoken description of a place at home, with the day-3 comparisons and without 美丽 or 好看
- 读写 · 1 · HC · – · as U1
- 读写 · 2 · HF · – · find every comparison in the 课文; note what is compared to what
- 读写 · 3 · HM · – · "我的好句子": three good sentences from books, each with why
- 读写 · 4 · HE · – · 《我写的第一首诗》, answers in writing
- 读写 · 5 · HT · 3 · letter to the writer of one of those sentences (5–6 sentences)

**B4U8 演讲和表达**
- 听说 · 1 · HA · – · read the speech standing, as at the contest, really pausing at （停一下）
- 听说 · 2 · HR · – · recite 别董大, record, least clear line ×3
- 听说 · 3 · HS · – · how I do something, with 首先……例如……最后……
- 听说 · 4 · HD · – · tell someone at home one true thing from this week, for one minute without notes, then again more clearly (record if no one is home)
- 听说 · 5 · HP · 4 · one-minute toast for someone: a true opening, one example, a good wish
- 读写 · 1 · HC · – · as U1
- 读写 · 2 · HF · – · find the speech's three examples and 最后; count the sentences in each
- 读写 · 3 · HM · – · "上台以前" sheet: three things to do before speaking
- 读写 · 4 · HE · – · 《我不敢的那一年》, answers in writing
- 读写 · 5 · HT · 3 · note to a nervous classmate (5–6 sentences): three tips and encouragement

Reader checks on the new weeks:
- Every day can be done alone in 10–15 minutes and says what to produce.
- No day needs a Chinese-speaking adult, and none uses the r5_check FAMILY phrases.
- Each day 5 uses the week.
- Every `task_en` says what its `task_zh` says.
- Every new task is under 0.3 bigram overlap with every exercise line, 课文 question, activity step, extension writing task and 拓展阅读 question (my own scan; TH7 starts at 0.5).

While drafting, two fixes were forced by checks:
- ED11: "学到了什么？" was also EX13's question, so U5 d4 became a statement.
- validate_governance closed-vocabulary: unknown characters were reworded away. These were 卡, 抄, 合(U3–U4), 感, 刚, 棵, 迎, 拍, 轻, 忘, 秒, 补, 例(U1), 告, 诉, 熟, 像(U2), 懂, 改, 表 and 白.

No `s_support` was added.

## 4. Check results (last line of each)
- `python3 exercise_check.py --book 4` → `TOTAL: 0 fail, 0 advisory without a verdict` (the one advisory is the existing ED12 on B4U5 item 10, which already had a verdict)
- `python3 validate_governance.py content_b4.json` → `0 error(s), 0 warning(s)`
- `python3 r5_check.py` → `0 failure(s)`
- `python3 cfcs_ladder_check.py` → `FAIL count: 0`
- `python3 pedagogy_check.py` → `0 location(s) for the pedagogy reviewer (12 waived by a reader verdict in pedagogy_waivers.json)`
- `/home/user/venv-py/bin/python r6_structure_check.py` → `0 failure(s), 0 note(s)` (no support readings asked for, so `pinyin_gen.py --support` was not run)
- `/home/user/venv-py/bin/python pinyin_sync.py content_b4.json` → `content_b4.json: 1957 pairs, 0 sandhi change(s), 0 drifted string(s)`
- `python3 build_backmatter.py content_b4.json`:
  - Run 1 changed one generated field: B4U5 `review.recycle_words` gains 广告 (with an empty `recycle_pinyin` slot), because the new U5 读写 d3 uses that U2 word.
  - Run 2 changed nothing.

`changed.jsonl` has 212 lines: task_zh 80, task_en 80, purpose 33, follows 17, plus the 2 generated review fields.

## 5. Left for John
1. **Front matter, 带回家 convention (English):** "Your teacher will share the recordings" contradicts M8. Suggested replacement: "Read the text aloud yourself; there are no recordings." Not edited, because it is outside the take-home block.
2. **Day 5 no longer says "finish exercise 15/16/14".** If teachers want the long class writing (EX15/EX16, 10–16 sentences) finished at home, that has to be said in class or in the exercise. The take-home now sets a short text of the child's own instead.
3. **读写 day 1 still asks for all 19 characters** (13 core plus 6 extension). This matches "Stream L adds the extension characters", and the stated count is now explicit. Say if B4 should ask for the 13 only.
4. **Keeping "Day 4 is always the extension reading" fixes the 读写 shape** with no separate HW day. Own sentences come in the day-5 text. If the convention can go, a HW day could come before the reading.
5. **B4U6 听说 d3 ("whom do you miss most at festival time")** follows the poem but may touch on loss for some children. The teacher may want to offer "or someone far away".
6. **B4U4 听说 d4 depends on EX16 (core, 这一题回家做)** being done first that week.
7. All provisional and unsigned. Ledger and progression files untouched. No git was run.
