# Book 2 · exercise-design review and redesign (run 3)

Reviewer and author: Opus subagent (claude-opus-5-5), one session. This is **self-review** under contract §2: the same session reviewed and rewrote the sets, so the exercise-design side stays provisional until an independent reader confirms it. Working copy: `/home/user/run3/work_b2/textbooks/content_b2.json` (only file edited). Scratch scripts: `/home/user/run3/out_b2/_scratch/` (`build.py` rebuilds every set from the untouched copy `content_b2.before.json`; `pal.py`/`palcheck.py` test each new string against the unit palette, `script_zh` and `prompt_zh` included).

## 1. Review findings before the change

### Across the book: one template, copied eight times

Every unit had the same 15 slots in the same order: 1 listen_answer (UL) · 2 match (RM) · 3 fill_blank (FC) · 4 fill_blank (FC/FW) · 5 find_radical (RC) · 6 reorder (FG) · 7 true_false (UT) · 8 read_answer (UT) · 9 ask_answer (SI) · 10 choose (FW, L) · 11 write_sentence (WS, L) · 12 translate (ME, L) · 13 write_sentence 照样子 (FG) · 14 ask_answer "问同学，再告诉大家" (SI) · 15 write_paragraph (WT, L). Items 13 and 14 (and the L extras) were appended in the ladder run to reach 15; nobody read the set afterwards. So John's B1U1 defect is in all eight units of Book 2. `exercise_check.py --book 2` on the starting file: **71 fail, 6 advisory**.

| ID | Sev | Pattern (all units unless named) |
|---|---|---|
| B-1 | E-A | **Item 14 re-asks item 9.** Exact repeats: U1 你晚上几点睡觉？ (9, 14); U2 你们班有几个同学？; U4 你最喜欢什么运动？ and 你跑得快还是跳得高？; U6 你要几个？; U8 你们一起做什么？ and 你的朋友帮过你什么？. In disguise: U3 你最爱哪一个季节？ / 你最爱哪一个季节？为什么？; U5 你住在哪儿？ / 你住在哪个城市？, 你家的东边有什么？ / 你家的西边有什么？; U7 你家过中秋节吗？ / 你家过什么节？. Both items are labelled SI, neither names the other. The new half of item 14, "再告诉大家", is spoken production (SP) and was never labelled as such. Same defect as B1U1 items 10/16. |
| B-2 | E-A | **Order goes backwards.** Item 5 (RC, stage 1) after the fill-ins; items 10 (FW) and 13 (FG), both controlled practice, come after the pair work (SI, stage 4). The end of the set did not use what the start practised; it practised again. |
| B-3 | E-A | **Listening answerable by reading.** U1 item 1 asks 明明几点起床？ and item 7 prints 明明六点半起床。; U8 item 1 asks 小红很会做什么？ and item 7 prints 小红很会画画; U7 item 1 asks 端午节是哪一天？ and item 10 prints 五月五＿＿是端午节; U4 item 1 asks 王老师说什么最好？, which is a 课文 line printed on the same spread. The U1, U2, U4, U7, U8 scripts retell the 课文. |
| B-4 | E-A | **Strand balance.** 听说 was 4 of 15 in every unit (27%, needs 5). Items 2–8, 10, 11, 13, 15 were all 读写. |
| B-5 | E-B | **Two UT items on the same 课文.** Item 7 (对/不对) and item 8 (read_answer) both test 课文 detail, and item 8 overlaps the 课文 after-tasks (U1 明明几点上床睡觉？ vs after-task 明明几点起床？几点睡觉？) and item 1 (U4 王老师说什么？, U7 中秋节是哪一天？端午节是哪一天？, U8 小红很会做什么？明明很会做什么？ — four of the six ED8 advisories). No item read a new text. |
| B-6 | E-B | **Three fill-ins of one shape.** Items 3, 4 and 10 are each "four sentences, four words, use each once". U6 and U8 have two FW items (4 and 10); U8 items 4 and 10 both drill 和 and 会 (我不＿＿写的字，小红教我 / 我不＿＿写这个字). |
| B-7 | E-B | **照样子 (item 13) copied or repeated.** U6 prints 这一件太贵了，便宜一点好不好？ as its model and its key is 太贵了，便宜一点好不好？ (copying; also the item 9 question, ED8). U5 cues 你家的东边有什么？西边有什么？ repeat items 9 and 14. U8 cues repeat the 课文 after-task and item 8. U4 and U7 cues mix two instructions in one line (写一写：说一说…, 写一写：问一问同学…). U3 cue 因为我喜欢秋天，所以…… produces a circular sample (所以我最爱秋天的云). |
| B-8 | E-B | **Translation prints the wrong field.** The ME items keep English in `questions_zh`, so the reader prints "? I get up at seven o'clock." as a question. Brief: English goes in `stem_en`. Some ME keys repeat other items (U3 今天天气怎么样？ = item 9 question; U8 她比我高一点 = item 6). |
| B-9 | E-B | **Samples break their own count.** WT asks for 五到六句 and the sample has 4 sentences: U1, U5, U6, U8. U3 item 11 asks for 写四行, the note says 三行合起来要用上所有的字, and the 3-line sample leaves out 气, 秋 and 雨. |
| B-10 | E-B | **No climb from U1 to U8.** WT length runs 5–6, 4–5, 4–5, 4–5, 5–6, 5–6, 4–5, 5–6. The speaking and writing tasks are the same shape in U8 as in U1. |
| B-11 | E-C | **Same prompts in every unit** (连一连 / 填一填 / 问一问，答一答 …). A stable routine suits Years 3–5. The fault was that the content of each slot never changed. |

### Per unit (in addition to B-1 to B-11)

| Unit | Item | Sev | Finding |
|---|---|---|---|
| U1 | 10 | E-B | 先 / 然后 lines (起床以后，我＿＿刷牙。刷了牙，＿＿吃早饭。) are the same content as item 12 line 4 (I brush my teeth first, then I have breakfast) and item 13's model. One idea is used three times. |
| U2 | 10 | E-B | Lines print each other's answers: 老师＿＿，我们答。 / 老师问，我们＿＿。 and 老师＿＿，我们听。 sits next to the line whose answer is 听. |
| U2 | 1/9 | E-C | “我”在哪个班？ ~ 你在哪个班？ (ED8). Different purpose, but the script was the 课文 again. |
| U3 | 6 | E-B | Prompt 连一连，按课文说出这两句 / "make the two sentences" for a one-line reorder: wrong verb, wrong count. |
| U3 | 1 | E-C | Prompt 老师读三句，再读两个问题 differs from the other seven units for no reason. |
| U4 | 10 | E-B | 放学以后，我们＿＿去打球。 does not force 才 (跟 also fits). |
| U5 | 3 | E-A | 地图上，上面是北，下面是＿＿。 prints the answer to item 1's question 地图上面是哪一边？. |
| U5 | 10 | E-C | Two options for four blanks, "有的词可以用两次". The item is thin. |
| U6 | 3 | E-B | Prompt says 每个字用一次，“卖”用两次: both at once. |
| U6 | 9, 14 | E-A | Two buy-and-sell role-plays, both labelled SI. The answer_note on item 9 ("说出自己的真实情况") does not fit a role-play. |
| U7 | 13 | E-B | 你过过什么节？ asks with 过过, which is awkward, and the cue asks students to 问一问同学 in a writing item. |
| U8 | 2 | E-C | 14 pairs, including 很高 / very tall and 我和你 / you and I. These are kept for M10 (must-know words); a long list rather than a defect. |
| U8 | 4, 10 | E-A | Both are FW and both drill 和 and 会 (see B-6). |

## 2. The new set for each unit

Every unit now follows the same stage order, and the content of each slot is the unit's own: notice (RM, RL, UL, RC) → practise (FC, FW, FG reorder, FG 照样子 *follows 7*) → understand (UT on the 课文, UR on a new text) → guided use (ME, WS, SI) → freer use (SP *follows 13*, WT). Counts kept: 15 items, 11 core and 4 L in every unit, the same L slots as before (FW, ME, WS, WT); open items 5 per unit (40/120 = 33%, ladder unchanged). 听说 5/15 and 读写 10/15 in every unit.

Format: n · kind · purpose · skill · follows · stream · what it is for.

**B2U1 我的一天**

1 · match · RM · 读写 · – · core · meaning of the unit's words, word ↔ English (all must-know words stay here, M10)
2 · listen_point · RL · 听说 · – · core · hear the word: 起床、晚饭、下午、现在 among near-sound / near-meaning distractors 早饭、午饭、上床、上午
3 · listen_answer · UL · 听说 · – · core · three new sentences read by the teacher (not the 课文), two questions: 小红几点起床？ / 星期六早上，小红和谁一起去中文学校？
4 · find_radical · RC · 读写 · – · core · find the component 日 among characters already met (stage 1, before character fill-ins)
5 · fill_blank · FC · 读写 · – · core · six core characters in context: 天 · 早 · 晚 · 时 · 点 · 半
6 · choose · FW · 读写 · – · L · words in context, each used once (Stream L): 先、然后、现在、已经
7 · reorder · FG · 读写 · – · core · build the pattern: 每天早上六点半起床。 / 我先写汉字，然后看书。
8 · write_sentence · FG · 读写 · 7 · core · use item 7's pattern in own sentences (先……然后……)
9 · true_false · UT · 读写 · – · core · true / false on the 课文
10 · read_answer · UR · 读写 · – · core · read a new short account (明明的星期天); 4 questions
11 · translate · ME · 听说 · – · L · say four English ideas in Chinese (English now in stem_en)
12 · write_sentence · WS · 读写 · – · L · own sentences with the listed characters: 早 · 晚 · 时 · 点 · 半 · 起 · 睡
13 · ask_answer · SI · 听说 · – · core · pair interview, four questions: 你每天几点起床？ / 你早饭吃什么？ / 放学以后，你先做什么？ / 你晚上几点睡觉？
14 · speak · SP · 听说 · 13 · core · report the partner's day to the class
15 · write_paragraph · WT · 读写 · – · L · 我的一天: 四到五句

**B2U2 我的学校**

1 · match · RM · 读写 · – · core · meaning of the unit's words, word ↔ English (all must-know words stay here, M10)
2 · listen_point · RL · 听说 · – · core · hear the word: 学校、学生、下课、老师 among near-sound / near-meaning distractors 同学、上课、教室、中文
3 · listen_answer · UL · 听说 · – · core · three new sentences read by the teacher (not the 课文), two questions: 小红在哪个班？ / 五班的教室在大门的哪一边？
4 · find_radical · RC · 读写 · – · core · find the component 讠 among characters already met (stage 1, before character fill-ins)
5 · fill_blank · FC · 读写 · – · core · six core characters in context: 学 · 校 · 师 · 同 · 课 · 字
6 · choose · FW · 读写 · – · L · words in context, each used once (Stream L): 说、听、问、答、读
7 · reorder · FG · 读写 · – · core · build the pattern: 王老师教我们中文。 / 我们班有二十个同学。
8 · write_sentence · FG · 读写 · 7 · core · use item 7's pattern in own sentences (我们班)
9 · true_false · UT · 读写 · – · core · true / false on the 课文
10 · read_answer · UR · 读写 · – · core · read a new note from the teacher about a new classmate (models item 15); 3 questions
11 · translate · ME · 听说 · – · L · say four English ideas in Chinese (English now in stem_en)
12 · write_sentence · WS · 读写 · – · L · own sentences with the listed characters: 学 · 校 · 老 · 师 · 同 · 课 · 字
13 · ask_answer · SI · 听说 · – · core · pair interview, four questions: 你在哪个班？ / 你们班有几个同学？ / 你们的老师是谁？ / 上课的时候，你们做什么？
14 · speak · SP · 听说 · 13 · core · report the partner's school and class
15 · write_paragraph · WT · 读写 · – · L · 给新同学的一张条子: 四到五句

**B2U3 天气和季节**

1 · match · RM · 读写 · – · core · meaning of the unit's words, word ↔ English (all must-know words stay here, M10)
2 · listen_point · RL · 听说 · – · core · hear the word: 阴天、下雪、秋天、很热 among near-sound / near-meaning distractors 晴天、下雨、春天、很冷
3 · listen_answer · UL · 听说 · – · core · three new sentences read by the teacher (not the 课文), two questions: 这里的春天是哪三个月？ / 中国的夏天，这里是什么季节？
4 · find_radical · RC · 读写 · – · core · find the component 雨 among characters already met (stage 1, before character fill-ins)
5 · fill_blank · FC · 读写 · – · core · six core characters in context: 气 · 冷 · 热 · 风 · 雨 · 雪
6 · choose · FW · 读写 · – · L · words in context, each used once (Stream L): 因为、所以、但是、非常
7 · reorder · FG · 读写 · – · core · build the pattern: 昨天下大雨，今天出太阳了。 / 因为太冷了，所以我多穿一点。
8 · write_sentence · FG · 读写 · 7 · core · use item 7's pattern in own sentences (因为……所以……)
9 · true_false · UT · 读写 · – · core · true / false on the 课文
10 · read_answer · UR · 读写 · – · core · read a new note from a friend about the weather (models item 15); 3 questions
11 · translate · ME · 听说 · – · L · say four English ideas in Chinese (English now in stem_en)
12 · write_sentence · WS · 读写 · – · L · own sentences with the listed characters: 气 · 冷 · 热 · 风 · 雨 · 雪 · 夏 · 秋 · 冬
13 · ask_answer · SI · 听说 · – · core · pair interview, four questions: 今天天气怎么样？ / 你最爱哪一个季节？为什么？ / 这个季节你常常做什么？ / 下雨的时候，你带什么？
14 · speak · SP · 听说 · 13 · core · report the partner's favourite season with a reason
15 · write_paragraph · WT · 读写 · – · L · 天气小条子: 四到五句

**B2U4 活动和运动**

1 · match · RM · 读写 · – · core · meaning of the unit's words, word ↔ English (all must-know words stay here, M10)
2 · listen_point · RL · 听说 · – · core · hear the word: 篮球、唱歌、游泳、跳高 among near-sound / near-meaning distractors 打球、跑步、画画、足球
3 · listen_answer · UL · 听说 · – · core · three new sentences read by the teacher (not the 课文), two questions: 小红星期六早上做什么？ / 星期天下午，小红跟谁一起打网球？
4 · find_radical · RC · 读写 · – · core · find the component 𧾷 among characters already met (stage 1, before character fill-ins)
5 · fill_blank · FC · 读写 · – · core · six core characters in context: 打 · 踢 · 跑 · 跳 · 游 · 动
6 · choose · FW · 读写 · – · L · words in context, each used once (Stream L): 跟、比、才、得
7 · reorder · FG · 读写 · – · core · build the pattern: 星期六早上跟爸爸一起跑步。 / 小红画得很好。
8 · write_sentence · FG · 读写 · 7 · core · use item 7's pattern in own sentences (比一比)
9 · true_false · UT · 读写 · – · core · true / false on the 课文
10 · read_answer · UR · 读写 · – · core · read a new class sport plan for the week; 3 questions
11 · translate · ME · 听说 · – · L · say four English ideas in Chinese (English now in stem_en)
12 · write_sentence · WS · 读写 · – · L · own sentences with the listed characters: 打 · 球 · 跑 · 跳 · 游 · 泳 · 踢 · 运 · 动
13 · ask_answer · SI · 听说 · – · core · pair interview, four questions: 你最喜欢什么运动？ / 你一个星期运动几次？ / 你跟谁一起运动？ / 你会不会游泳？
14 · speak · SP · 听说 · 13 · core · report the partner's sport, then compare yourself (一样/不一样)
15 · write_paragraph · WT · 读写 · – · L · 请你来运动: 五到六句

**B2U5 在澳大利亚**

1 · match · RM · 读写 · – · core · meaning of the unit's words, word ↔ English (all must-know words stay here, M10)
2 · listen_point · RL · 听说 · – · core · hear the word: 西边、海边、城市、地图 among near-sound / near-meaning distractors 东边、南边、北边、公园
3 · listen_answer · UL · 听说 · – · core · three new sentences read by the teacher (not the 课文), two questions: 哪一个城市是中国的首都？ / 地图上面是哪一边？
4 · find_radical · RC · 读写 · – · core · find the component 氵 among characters already met (stage 1, before character fill-ins)
5 · fill_blank · FC · 读写 · – · core · six core characters in context: 北 · 西 · 东 · 住 · 离 · 到
6 · choose · FW · 读写 · – · L · measure words in context, each used three times (Stream L): 条、个
7 · reorder · FG · 读写 · – · core · build the pattern: 学校在我家的北边。 / 大海离我家不远。
8 · write_sentence · FG · 读写 · 7 · core · use item 7's pattern in own sentences (在哪儿？离多远？)
9 · true_false · UT · 读写 · – · core · true / false on the 课文
10 · read_answer · UR · 读写 · – · core · read a new message giving directions to a friend's home; 3 questions
11 · translate · ME · 听说 · – · L · say four English ideas in Chinese (English now in stem_en)
12 · write_sentence · WS · 读写 · – · L · own sentences with the listed characters: 在 · 住 · 澳 · 洲 · 海 · 山 · 城 · 市 · 地
13 · ask_answer · SI · 听说 · – · core · pair interview, four questions: 你住在哪儿？ / 你怎么去学校？ / 从你家到学校要几分钟？ / 你家的东边有什么？
14 · speak · SP · 听说 · 13 · core · report where the partner lives, then compare distances with 离
15 · write_paragraph · WT · 读写 · – · L · 我住的地方: 五到六句

**B2U6 购物**

1 · match · RM · 读写 · – · core · meaning of the unit's words, word ↔ English (all must-know words stay here, M10)
2 · listen_point · RL · 听说 · – · core · hear the word: 卖、四块、太贵了、一共 among near-sound / near-meaning distractors 买、十块、便宜、多少
3 · listen_answer · UL · 听说 · – · core · three new sentences read by the teacher (not the 课文), two questions: 这一本书多少钱？ / 他找了多少钱？
4 · find_radical · RC · 读写 · – · core · find the component 亻 among characters already met (stage 1, before character fill-ins)
5 · fill_blank · FC · 读写 · – · core · six core characters in context: 买 · 卖 · 要 · 找 · 贵 · 少
6 · choose · FW · 读写 · – · L · measure words in context, each used once (Stream L): 件、双、本、样
7 · reorder · FG · 读写 · – · core · build the pattern: 这一件衣服多少钱？ / 太贵了，便宜一点好不好？
8 · write_sentence · FG · 读写 · 7 · core · use item 7's pattern in own sentences (买东西)
9 · true_false · UT · 读写 · – · core · true / false on the 课文
10 · read_answer · UR · 读写 · – · core · read a new shop sign with prices and a sum to work out; 3 questions
11 · translate · ME · 听说 · – · L · say four English ideas in Chinese (English now in stem_en)
12 · write_sentence · WS · 读写 · – · L · own sentences with the listed characters: 买 · 卖 · 钱 · 多 · 少 · 块 · 元 · 贵 · 要
13 · ask_answer · SI · 听说 · – · core · pair interview, four questions: 你要买什么？ / 这一件多少钱？ / 太贵了，便宜一点好不好？ / 我给你五十块，你找我多少？
14 · speak · SP · 听说 · 13 · core · perform the item 13 role-play; listeners report item, price and change
15 · write_paragraph · WT · 读写 · – · L · 我去买东西: 五到六句

**B2U7 中秋与端午**

1 · match · RM · 读写 · – · core · meaning of the unit's words, word ↔ English (all must-know words stay here, M10)
2 · listen_point · RL · 听说 · – · core · hear the word: 月亮、咸的、端午节、粽子 among near-sound / near-meaning distractors 月饼、中秋节、龙舟、甜的
3 · listen_answer · UL · 听说 · – · core · three new sentences read by the teacher (not the 课文), two questions: 今年的中秋节，我们去谁家过节？ / 王老师家的月饼是甜的还是咸的？
4 · find_radical · RC · 读写 · – · core · find the component: “囗”
5 · fill_blank · FC · 读写 · – · core · six core characters in context: 圆 · 亮 · 甜 · 过 · 吗 · 船
6 · choose · FW · 读写 · – · L · date and festival words in context, some used twice (Stream L): 月、日、节、天
7 · reorder · FG · 读写 · – · core · build the pattern: 八月十五的月亮最圆。 / 你吃过月饼吗？
8 · write_sentence · FG · 读写 · 7 · core · use item 7's pattern in own sentences (你……过吗？)
9 · true_false · UT · 读写 · – · core · true / false on the 课文
10 · read_answer · UR · 读写 · – · core · read a new invitation note for Mid-Autumn (models item 15); 3 questions
11 · translate · ME · 听说 · – · L · say four English ideas in Chinese (English now in stem_en)
12 · write_sentence · WS · 读写 · – · L · own sentences with the listed characters: 月 · 饼 · 甜 · 船 · 圆 · 团 · 过 · 亮 · 吗
13 · ask_answer · SI · 听说 · – · core · pair interview, four questions: 你家过什么节？ / 这一天，你们吃什么？做什么？ / 你喜欢甜的月饼，还是咸的月饼？ / 你最喜欢哪一个节日？为什么？
14 · speak · SP · 听说 · 13 · core · report how the partner's family keeps a festival, then compare with your own
15 · write_paragraph · WT · 读写 · – · L · 请你来过节: 五到六句

**B2U8 我的朋友**

1 · match · RM · 读写 · – · core · meaning of the unit's words, word ↔ English (all must-know words stay here, M10)
2 · listen_point · RL · 听说 · – · core · hear the word: 很高、老朋友、聪明、画画 among near-sound / near-meaning distractors 很矮、好朋友、帮助、唱歌
3 · listen_answer · UL · 听说 · – · core · three new sentences read by the teacher (not the 课文), two questions: 大明比“我”高还是矮？ / 大明很会做什么？
4 · find_radical · RC · 读写 · – · core · find the component 又 among characters already met (stage 1, before character fill-ins)
5 · fill_blank · FC · 读写 · – · core · six core characters in context: 比 · 矮 · 朋 · 友 · 会 · 高
6 · choose · FW · 读写 · – · L · words in context, each used once (Stream L): 和、也、都、还
7 · reorder · FG · 读写 · – · core · build the pattern: 小红比我高一点。
8 · write_sentence · FG · 读写 · 7 · core · use item 7's pattern in own sentences (我比你……)
9 · true_false · UT · 读写 · – · core · true / false on the 课文
10 · read_answer · UR · 读写 · – · core · read a new thank-you note from a friend (models item 15); 3 questions
11 · translate · ME · 听说 · – · L · say four English ideas in Chinese (English now in stem_en)
12 · write_sentence · WS · 读写 · – · L · own sentences with the listed characters: 朋 · 友 · 高 · 矮 · 和 · 很 · 喜 · 欢 · 会
13 · ask_answer · SI · 听说 · – · core · pair interview, four questions: 你的好朋友叫什么名字？ / 你们一起做什么？ / 你的朋友帮过你什么？ / 你和你的朋友，有什么地方一样？
14 · speak · SP · 听说 · 13 · core · report the partner's good friend and how they help each other
15 · write_paragraph · WT · 读写 · – · L · 谢谢你，朋友: 六到七句

## 3. What changed and why

**The pattern (all eight units).**
- **Old items 9 and 14 are now one interview and one report.** Item 13 (SI) is one pair interview: the best four questions from old 9 and old 14, so nothing is asked twice. Item 14 is the new kind `speak` (SP), with `follows: 13`. Its prompt names 第13题 and it reprints none of 13's questions. It gives only report frames (他……), so the student moves from 你 to 他/她. From U4 on, item 14 adds one step: a comparison sentence (U4 一样/不一样, U5 离, U7 我家也/不). In U6 the report is a performance of the role-play, with listeners reporting the price and change. This fixes B-1, the B1U1 10/16 defect.
- **Controlled practice now comes before use.** The two fill-ins are merged into one six-blank character item (FC). The choose item (FW) moves up to 6, and the radical item (RC) moves to 4. The reorder (7) gains a second sentence that builds the unit's key pattern (先……然后……, 有 + number, 因为……所以……, V得, 离, 便宜一点好不好？, V过……吗？; U8 keeps its single 比 line). Item 8 (照样子) now `follows: 7`, names 第7题 and asks students to use that pattern in their own sentences instead of printing a model to copy. Fixes B-2, B-6 and B-7.
- **A word-listening item (RL, listen_point) is added at 2.** The teacher reads four sentences from a teacher-only `script_zh`. Students circle the word they hear among eight printed words, four of them near-sound or near-meaning distractors (上午/下午, 早饭/午饭/晚饭, 学校/学生/同学, 晴天/阴天, 四块/十块, 买/卖 …). With it, 听说 reaches 5 of 15 (B-4). `listen_point` is allowed in Books 1–2 (r5_check bans it only in B3–B4).
- **The listening scripts carry new facts** in U1, U2, U4, U7 and U8: 小红's day, 小红's class, 小红's weekend, the festival at 王老师's home, and a new friend 大明. The page can no longer answer them (B-3). The U3, U5 and U6 scripts already carried new facts and are kept.
- **Old item 8 (a second set of 课文 questions) is now UR**: a new short text in the unit's own words, with 3–4 questions. In U2, U3, U7 and U8 the text is a note of the same kind item 15 asks students to write, so they read a model before writing their own. U4 is a weekly plan, U5 a message with directions, U6 a shop sign with a sum to work out (B-5).
- **The translation items** (ME, item 11) moved their English to `stem_en`, and I replaced key lines that repeated another item (B-8).
- **The samples now match their counts** (B-9). The WT length now climbs through the book: U1–U3 four to five sentences, U4–U7 five to six, U8 six to seven (B-10).
- **Unchanged:** match (all pairs, so M10 holds), true/false on the 课文, WS, WT prompts and frames (except U7's first frame), every `stream`.

**Per unit, beyond the pattern.**
- U1: the FW lines stay. ME line 4 is changed so 先刷牙…吃早饭 appears only once. The reorder's second sentence is 我先写汉字，然后看书。 (from the 课文), not the teeth/breakfast line again. WT is now 四到五句, with a 5-sentence sample.
- U2: FW lines rewritten so no line answers another (王老师＿＿：“同学们好！” …). The UR is 王老师's note about a new classmate 小文, which models WT (a note to a new classmate). ME lines that repeated item 7 were replaced.
- U3: the reorder prompt is fixed (排一排, two sentences). Item 8 no longer leads to a circular answer. ME line 1 (今天天气怎么样？) was the SI question and is replaced. The WS sample and note now match 写四行 and use all nine characters.
- U4: FW line 4 now forces 才 (我们跑了很远，十点＿＿回家). Item 8 has one instruction per line (frames with 得 and 可是). WT is now 五到六句.
- U5: FC no longer prints 上面是北 (the item 3 answer). FW has six lines, three of each measure word. The item 8 cues no longer repeat the SI questions.
- U6: the contradictory FC prompt is gone. Item 8 is a transfer task (两本书一共多少钱 / 只有二十块) rather than copying its model. The SI answer_note fits a role-play.
- U7: the UL facts are new and do not contradict the UR invitation. Item 8 gives cue pairs (看 · 赛龙舟 / 吃 · 粽子) for 你V过……吗？ plus an answer. WT is now 五到六句, and its first frame no longer forces 中秋, so the sample does not copy the UR note.
- U8: FC and FW no longer overlap (FW is now 和 / 也 / 都 / 还). Item 8 makes two 比 sentences. WT is now 六到七句, with a 6-sentence sample.

Every changed student-facing string (400 entries, old items 4 recorded as removed) is in `changed.jsonl`, with before, after and reason. The renumbering is old → new: 2→1, (new)→2, 1→3, 5→4, 3+4→5, 10→6, 6→7, 13→8, 7→9, 8→10, 12→11, 11→12, 9→13, 14→14, 15→15. No unit or take-home text named 第N题 before the change, so ED7 had nothing to repair beyond the two new `follows` links per unit.

## 4. Check results (last line of each, in `/home/user/run3/work_b2/textbooks`)

```
python3 exercise_check.py --book 2          Book 2: 0 fail, 0 advisory (0 without a verdict)   [was 71 fail, 6 advisory]
python3 validate_governance.py content_b2.json   0 error(s), 0 warning(s)
python3 r5_check.py                         0 failure(s)
python3 cfcs_ladder_check.py                FAIL count: 0   (B2 15 per unit; open share 33% (40 of 120); exercise patterns 0 item(s))
python3 pedagogy_check.py                   0 location(s) for the pedagogy reviewer (12 waived by a reader verdict in pedagogy_waivers.json)
/home/user/venv-py/bin/python r6_structure_check.py   0 failure(s), 0 note(s)
/home/user/venv-py/bin/python pinyin_sync.py content_b2.json   content_b2.json: 2104 pairs, 0 sandhi change(s), 0 drifted string(s)
python3 build_backmatter.py content_b2.json  run 1 and run 2 changed the file, run 3 and run 4 changed nothing (see §5.1)
```

No ED8 or ED9 advisory remains, so nothing needed a waiver. M10: every must-know word is still met in its unit (pedagogy_check 0). Outside the exercises and generated fields, the content is byte-identical to the starting copy (checked by script). The generated fields that changed are `review.recycle_words`/`recycle_pinyin`, `s_support` and `back_matter.appendix`, which is built from them. For s_support, characters dropped out with the removed strings: U1 加告诉, U2 始讲, U3 思意按, U6 算. U2 gains 思意 (from 意思对就可以 in a teacher note) and U3 gains 始, which was already declared, so it only moves from U2 to U3.

## 5. Not resolved, and rules I think need a look

1. **`build_backmatter.py` is not idempotent after a change, and it prints words a unit does not contain** (structure agent's lane; I did not touch the generator). `recycle_words` tests each taught word against `''.join(strict_strings(u))`, with no separator. Characters at the end of one string and the start of the next make words that are not in the unit, and the list it has just written is itself part of `strict_strings`. So the second run finds new joined words (here 住在 in B2U8, from the adjacent recycle words 住 and 在). The file is stable from run 3. Fix: join with a separator (`'\n'.join`) and leave `review.recycle_words` out of the search. The defect predates this run. On the starting file B2U3–U8 already listed words that appear in no single string: B2U5, for example, lists 打球, 跑步, 游泳 and 唱歌, and B2U8 lists 白天, 学生 and 读一遍. After the change the spurious set differs slightly: U4 +放学 −一样 −请; U5 +上学 +比 +比一比; U7 +怎么 +只有 −明; U8 +住 +住在 +只有 +记住 +很快. These lists print in the student's 复习 block, so they need the generator fix before print.
2. **Self-review.** One session wrote and reviewed these sets (contract §2), so the exercise-design verdict is provisional until an independent reader confirms it. The language reviewer should read the new texts in particular: the 8 UR passages, the 5 rewritten UL scripts and the 8 RL scripts.
3. **Teacher notes feed `s_support`.** `build_backmatter.py` counts `answer_note` text when it builds s_support, but the schema says answer_note is teacher register and exempt from the palette. I reworded my notes so they add no new characters, apart from U2's 意思. Someone should decide whether answer_note belongs in s_support at all.
4. **ME prints a writing line.** The reader prints a writing line after every `stem_en` sentence, even for a spoken ME (用中文说一说). That is harmless, but a renderer could skip the line when the skill is 听说.
5. **Counts kept as decided.** I left the 15 / 11 core / 4 L split alone. The design above fits it without strain, so I do not propose a change.
