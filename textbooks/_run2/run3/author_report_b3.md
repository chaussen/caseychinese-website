# Book 3 · exercise-design review and redesign (run 3)

Author and reviewer: one subagent session (model Opus 5.5), working only in `/home/user/run3/work_b3/textbooks/content_b3.json`. Under contract §2 this is **self-review**: the exercise-design side stays provisional until an independent reader confirms it, and every changed string goes to the language reviewer (`changed.jsonl`, 1118 rows: 597 new, 93 edited, 428 removed).

## 1. Review findings before the change

### Across the book (the unit-1 pattern, repeated in all eight units)

Every unit used the same 15 slots in the same order: 1 UL · 2 RM · 3 RC · 4 fill_blank · 5 choose · 6 UT · 7 reorder · 8 SI · 9 UR · 10 DL · 11 WS · 12 ME (written) · 13 WS or FG (appended) · 14 SI "问同学，再告诉大家" (appended) · 15 WT. `exercise_check.py --book 3`: **79 fail, 1 advisory**.

| # | Sev | Finding |
|---|---|---|
| X1 | E-A | **John's B1U1 defect recurs in all eight units.** Item 14 (问一问同学，再告诉大家) is a second SI that asks item 8's questions again; in several units item 13 (WS) asks them a third time in writing. Exact: B3U2 8 and 14 both 你一个星期运动几次？. Disguised: B3U1 8 你家离学校近不近？/你常常去哪儿？ ~ 13 从你家到超市远不远？/大家常常去哪儿？ ~ 14 那个地方离你家远不远？; B3U3 8 你怎么去学校？/从你家到城里要多长时间？ ~ 10 (route home→school) ~ 13 从你家到学校，要……; B3U4 8 你觉得澳洲跟中国最大的不同是什么？ ~ 14 你觉得澳洲和中国最不一样的地方是什么？, 8 你家里的人都住在哪儿？ ~ 14 你家里的人，谁在中国？谁在澳洲？; B3U5 8 你听过哪一个中国的老故事？ ~ 14 你听过什么老故事？; B3U6 8 ~ 14 (ED8, 0.65) 你每天用多长时间的电脑或者手机？ ~ 你每天用多长时间的手机或者电脑？; B3U7 8 为了保护环境，你还能做哪一样事？ ~ 13 为了保护环境，我们可以做什么？ ~ 14 你们家为了保护环境做了什么？; B3U8 8 你家过哪几个节日？/过年的时候，你家吃什么？ ~ 13 节日那一天，你们吃什么？ ~ 14 你家过什么节日？/你们家吃什么？ |
| X2 | E-A | **Stage order broken in every unit (ED4, 48 fails).** DL (stage 5) sits at item 10, then WS, ME, an FG copy task (U3–U6 item 13 照样子写) and SI follow it; UR (stage 3) sits after SI. The set ends with practice after free production. |
| X3 | E-A | **Listening and speaking thin (ED6, 8 fails):** 3 of 15 items 听说 (UL, SI, SI) where 5 are needed; no spoken production beyond interaction (the "report to the class" part of item 14 was labelled SI). |
| X4 | E-A | **Translation items could not be done as printed.** Item 12 (翻译成中文) kept its English in `stem_en`, which the reader never printed before today, so students saw only the instruction. Even printed, the answers were the item-7 reorder sentences back-translated (U1 我们常常在公园里踢球; U5 很久很久以前，天上有一位仙女; U6 我每天用电脑半个小时 / 机器不能给我一个真的朋友; U7 保护环境是每一个人的事 / 地球只有一个; U8 过年送红包是中国人的风俗 / 全世界的中国人都在这一天庆祝), and in U4 the answer 两个国家的人都爱自己的家人。 is printed in item 5 (ED2). |
| X5 | E-A | **Purpose collisions (ED3, 21 fails):** two FW items (fill_blank + choose) in U2, U5, U6, U7, U8; two WS (11, 13) in U1, U2, U7, U8; two FG (7, 13) in U3–U6; two SI in all units. |
| X6 | E-B | **Draw-and-label (item 10) is below band for Years 6–8 and repeats other blocks:** U1 画一画你的社区，写上五个地方 = the activity (画社区地图，画上六个地方); U2 healthy-lunch drawing = the activity 健康午饭我来做 (draw a lunchbox, label four parts); U6–U8 share one template (再用中文写上你画的东西，至少五样). |
| X7 | E-B | **Earlier items print later items' answers:** U1 item 4 医院在社区的＿＿边 vs item 6 医院在社区的北边; U1 item 4 邮局在图书馆的＿＿边 vs item 7 answer 邮局就在图书馆的左边; U2 item 5 蔬菜有很多＿＿ vs item 7 蔬菜有很多营养; U3 item 4 爷爷喜欢＿＿自行车去买菜 vs item 7 爷爷骑自行车去买菜; U7 item 4 保护＿＿是每一个人的事 vs item 7 保护环境是每一个人的事; U8 item 4 过年送红包，是中国人的＿＿ vs item 7 the same sentence; U6 item 4 网上的＿＿很多，可是不是每一条都是真的 vs item 7 网上的信息不是每一条都是真的. |
| X8 | E-B | **Labels contradict the task:** U1 13 label 说一说我的社区 and U2 13 说一说什么好、什么不好 are writing tasks. |
| X9 | E-B | **Same item shape in every unit:** the three "good/bad" judgement items (U2 健康/不健康, U6 对身体好/不好, U7 对环境好/不好) and the DL template; prompts identical across units. Students stop reading the prompt. |
| X10 | E-C | Writing demand flat across the book (WT 6–8 sentences in all units); the ladder raises it only in B4. Logged for John. |

### Unit by unit (beyond the book-wide pattern)

| Unit · item | Sev | Finding (current text) |
|---|---|---|
| U1 4 | E-B | 看图，读课文，填一填 — there is no picture in the book; prompt cannot be followed as printed. |
| U1 4/6/7/12 | E-C | The same fact (邮局在图书馆左边) is practised in items 4, 7 and 12. |
| U2 4/5 | E-A | Both FW; item 13 (对……好) and item 11 (健康·觉得·常常·得) both WS. |
| U3 4 | E-B | 坐 · 骑 · 开 · 到 · 乘: 我天天＿＿公交车上学 and 我们＿＿飞机去北京 both take 坐 or 乘; 爸爸自己＿＿车去上班 takes 开 or 坐. Two keys, unfair. |
| U3 9 | E-C | Q 下午谁到火车站？ answered 妈妈开车去。 (does not answer "who"). |
| U4 3 | E-A | 找一找：下面哪些字左边有“木” — key includes 本, which has 木 but not on the left. Wrong key. |
| U4 5/12 | E-A | ED2: 两个国家的人都爱自己的家人。 in item 5 stem and item 12 answer. |
| U4 13 | E-B | Sample 我的城市很大，可是那个城市比我的城市小 — 可是 contrast does not hold. |
| U4/U5/U8 11 | E-C | answer_note "in the student own words" (missing 's); zh 句子完整可以 (missing 就). |
| U5 5 | E-B | 天上/人间 choose repeats the item-6 true/false (牛郎住在天上). |
| U5 9/14 | E-B | UR q4 你家里有人会说老故事吗？ repeats item 8/14 (你听过…老故事？). |
| U6 5 | E-B | Two lines are one: 看半个小时的中文视频，就出去跑一跑 / 玩了半个小时游戏，就去外面跑一跑. |
| U6 8 | E-B | 一天不上网，你会做什么？ is the activity block's question (问同学：“一天不上网，你会做什么？”). |
| U6 9 | E-B | Key 因为他说读课文… — the narrator is 我. UR q4 你每天用电脑多长时间？ repeats item 8. |
| U7 11 | E-C | Samples copy the reorder answers (保护环境是每一个人的事). |
| U8 4/7/11/12 | E-B | 过年送红包是中国人的风俗 appears in four items (4 stem, 7, 11, 12). |


## 2. The new set for each unit

Format: n · kind · purpose · skill · follows · stream · what it is for.

**B3U1 我的社区**

- 1 · listen_answer · RL · 听说 · — · core · hear five of the unit's words in new sentences and number them (words: 银行、商场、邻居、附近、餐厅; two unread distractors)
- 2 · listen_answer · UL · 听说 · — · core · listen to a short passage read by the teacher, answer three questions
- 3 · match · RM · 读写 · — · core · match 6 unit words to English
- 4 · find_radical · RC · 读写 · — · L · spot a component: 下面哪些字有“辶”
- 5 · fill_blank · FC · 读写 · — · core · write a character in context: 左 · 右 · 北 · 离（“离”用两次）。
- 6 · choose · FW · 读写 · — · core · words in context: 近 / 远
- 7 · reorder · FG · 读写 · — · core · build three sentences from tiles; one of them is the model for item 8
- 8 · write_sentence · FG · 读写 · follows 7 · core · apply the pattern ……就在……的……边 in own sentences
- 9 · true_false · UT · 读写 · — · core · true/false on the 课文
- 10 · read_answer · UR · 读写 · — · L · read a new short passage, answer questions
- 11 · translate · ME · 听说 · — · L · say four English sentences in Chinese, in pairs (mediation, spoken)
- 12 · write_sentence · WS · 读写 · — · L · write one sentence with each of: 附近 · 邻居 · 离 · 常常
- 13 · ask_answer · SI · 听说 · — · core · pair interview, answers written down: 你家住在哪儿？离学校远不远？ / 你们社区里，你最喜欢什么地方？为什么？ / 你常常跟谁一起去那儿？怎么去？ / 你想在社区里再有一个什么地方？为什么？
- 14 · speak · SP · 听说 · follows 13 · core · report the partner's answers from item 13 to the class, with frames
- 15 · write_paragraph · WT · 读写 · — · L · write a text: 给新邻居的邮件

**B3U2 饮食和健康**

- 1 · listen_answer · RL · 听说 · — · core · hear five of the unit's words in new sentences and number them (words: 牛奶、零食、生病、早饭、饭盒; two unread distractors)
- 2 · listen_answer · UL · 听说 · — · core · listen to a short passage read by the teacher, answer three questions
- 3 · match · RM · 读写 · — · core · match 7 unit words to English
- 4 · find_radical · RC · 读写 · — · L · spot a component: 下面哪些字有“饣”
- 5 · fill_blank · FC · 读写 · — · core · write a character in context: 鲜 · 得 · 养 · 常 · 康（“得”用两次）
- 6 · choose · FW · 读写 · — · core · words in context: 健康 / 不健康
- 7 · reorder · FG · 读写 · — · core · build three sentences from tiles; one of them is the model for item 8
- 8 · write_sentence · FG · 读写 · follows 7 · core · apply the pattern 对身体好 / 对身体不好 in own sentences
- 9 · true_false · UT · 读写 · — · core · true/false on the 课文
- 10 · read_answer · UR · 读写 · — · L · read a new short passage, answer questions
- 11 · translate · ME · 听说 · — · L · say four English sentences in Chinese, in pairs (mediation, spoken)
- 12 · write_sentence · WS · 读写 · — · L · write one sentence with each of: 健康 · 觉得 · 习惯 · 重要
- 13 · ask_answer · SI · 听说 · — · core · pair interview, answers written down: 你今天早饭和午饭吃了什么？ / 你觉得你今天吃得健康吗？为什么？ / 你一个星期运动几次？做什么运动？ / 你想怎么让自己更健康？
- 14 · speak · SP · 听说 · follows 13 · core · report the partner's answers from item 13 to the class, with frames
- 15 · write_paragraph · WT · 读写 · — · L · write a text: 一周的健康计划

**B3U3 旅行**

- 1 · listen_answer · RL · 听说 · — · core · hear five of the unit's words in new sentences and number them (words: 护照、行李、座位、地铁、车站; two unread distractors)
- 2 · listen_answer · UL · 听说 · — · core · listen to a short passage read by the teacher, answer three questions
- 3 · match · RM · 读写 · — · core · match 6 unit words to English
- 4 · find_radical · RC · 读写 · — · L · spot a component: 下面哪些字有“钅”
- 5 · fill_blank · FC · 读写 · — · core · write a character in context: 坐 · 骑 · 开 · 到 · 乘（每个字用一次）
- 6 · choose · FW · 读写 · — · core · words in context: 快 / 慢
- 7 · reorder · FG · 读写 · — · core · build three sentences from tiles; one of them is the model for item 8
- 8 · write_sentence · FG · 读写 · follows 7 · core · apply the pattern 从……到……要…… in own sentences
- 9 · true_false · UT · 读写 · — · core · true/false on the 课文
- 10 · read_answer · UR · 读写 · — · L · read a new short passage, answer questions
- 11 · translate · ME · 听说 · — · L · say four English sentences in Chinese, in pairs (mediation, spoken)
- 12 · write_sentence · WS · 读写 · — · L · write one sentence with each of: 出发 · 旅途 · 乘客 · 安全
- 13 · ask_answer · SI · 听说 · — · core · pair interview, answers written down: 你去过哪儿旅行？跟谁一起去的？ / 你们是怎么去的？路上要多长时间？ / 你在那儿看到了什么？ / 你下一次想去哪儿？为什么？
- 14 · speak · SP · 听说 · follows 13 · core · report the partner's answers from item 13 to the class, with frames
- 15 · write_paragraph · WT · 读写 · — · L · write a text: 旅行的邮件

**B3U4 中国和澳大利亚**

- 1 · listen_answer · RL · 听说 · — · core · hear five of the unit's words in new sentences and number them (words: 首都、英语、人口、文化、世界; two unread distractors)
- 2 · listen_answer · UL · 听说 · — · core · listen to a short passage read by the teacher, answer three questions
- 3 · match · RM · 读写 · — · core · match 7 unit words to English
- 4 · find_radical · RC · 读写 · — · L · spot a component: 下面哪些字左边有“木”
- 5 · fill_blank · FC · 读写 · — · core · write a character in context: 东 · 南 · 西 · 北（每个字用一次，“南”用两次）
- 6 · choose · FW · 读写 · — · core · words in context: 一样 / 不一样
- 7 · reorder · FG · 读写 · — · core · build three sentences from tiles; one of them is the model for item 8
- 8 · write_sentence · FG · 读写 · follows 7 · core · apply the pattern 越……越…… in own sentences
- 9 · true_false · UT · 读写 · — · core · true/false on the 课文
- 10 · read_answer · UR · 读写 · — · L · read a new short passage, answer questions
- 11 · translate · ME · 听说 · — · L · say four English sentences in Chinese, in pairs (mediation, spoken)
- 12 · write_sentence · WS · 读写 · — · L · write one sentence with each of: 比 · 最 · 跟…一样 · 差不多
- 13 · ask_answer · SI · 听说 · — · core · pair interview, answers written down: 你觉得澳洲和中国最不一样的地方是什么？ / 你觉得两个国家有什么一样的地方？ / 你家里的人，谁在中国？谁在澳洲？ / 你最想让中国的朋友看看澳洲的什么？为什么？
- 14 · speak · SP · 听说 · follows 13 · core · report the partner's answers from item 13 to the class, with frames
- 15 · write_paragraph · WT · 读写 · — · L · write a text: 给中国朋友的邮件

**B3U5 故事和传说**

- 1 · listen_answer · RL · 听说 · — · core · hear five of the unit's words in new sentences and number them (words: 神话、传说、勇敢、生气、记住; two unread distractors)
- 2 · listen_answer · UL · 听说 · — · core · listen to a short passage read by the teacher, answer three questions
- 3 · match · RM · 读写 · — · core · match 7 unit words to English
- 4 · find_radical · RC · 读写 · — · L · spot a component: 下面哪些字左边有“纟”
- 5 · fill_blank · FW · 读写 · — · core · words in context: 从前 · 后来 · 变成 · 以前 · 完（每个词用一次）
- 6 · choose · FC · 读写 · — · core · choose between look-alike/sound-alike characters (久、事、成、传、前)
- 7 · reorder · FG · 读写 · — · core · build three sentences from tiles; one of them is the model for item 8
- 8 · write_sentence · FG · 读写 · follows 7 · core · apply the pattern ……变成了…… in own sentences
- 9 · true_false · UT · 读写 · — · core · true/false on the 课文
- 10 · read_answer · UR · 读写 · — · L · read a new short passage, answer questions
- 11 · translate · ME · 听说 · — · L · say four English sentences in Chinese, in pairs (mediation, spoken)
- 12 · write_sentence · WS · 读写 · — · L · write one sentence with each of: 很久很久以前 · 后来 · 勇敢 · 生气
- 13 · ask_answer · SI · 听说 · — · core · pair interview, answers written down: 你听过什么老故事？是谁说给你听的？ / 故事里有谁？他们做了什么？ / 最后怎么样了？ / 你为什么喜欢这个故事？
- 14 · speak · SP · 听说 · follows 13 · core · report the partner's answers from item 13 to the class, with frames
- 15 · write_paragraph · WT · 读写 · — · L · write a text: 我说的故事

**B3U6 科技和生活**

- 1 · listen_answer · RL · 听说 · — · core · hear five of the unit's words in new sentences and number them (words: 充电、号码、视频、聊天、游戏; two unread distractors)
- 2 · listen_answer · UL · 听说 · — · core · listen to a short passage read by the teacher, answer three questions
- 3 · match · RM · 读写 · — · core · match 8 unit words to English
- 4 · find_radical · RC · 读写 · — · L · spot a component: 下面哪些字里有“目”
- 5 · fill_blank · FW · 读写 · — · core · words in context: 电脑 · 电视 · 手机 · 上网 · 信息（每个词用一次）
- 6 · choose · FC · 读写 · — · core · choose between look-alike/sound-alike characters (玩、完、视、息、气)
- 7 · reorder · FG · 读写 · — · core · build three sentences from tiles; one of them is the model for item 8
- 8 · write_sentence · FG · 读写 · follows 7 · core · apply the pattern 很有用，可是…… in own sentences
- 9 · true_false · UT · 读写 · — · core · true/false on the 课文
- 10 · read_answer · UR · 读写 · — · L · read a new short passage, answer questions
- 11 · translate · ME · 听说 · — · L · say four English sentences in Chinese, in pairs (mediation, spoken)
- 12 · write_sentence · WS · 读写 · — · L · write one sentence with each of: 能 · 不能 · 上网 · 发信息
- 13 · ask_answer · SI · 听说 · — · core · pair interview, answers written down: 你每天用多长时间的手机或者电脑？ / 你最常用它做什么？说出三样。 / 你觉得它有什么好处？ / 你觉得它有什么不好的地方？
- 14 · speak · SP · 听说 · follows 13 · core · report the partner's answers from item 13 to the class, with frames
- 15 · write_paragraph · WT · 读写 · — · L · write a text: 手机和电脑，这样用

**B3U7 保护环境**

- 1 · listen_answer · RL · 听说 · — · core · hear five of the unit's words in new sentences and number them (words: 地球、草地、玻璃、分类、大自然; two unread distractors)
- 2 · listen_answer · UL · 听说 · — · core · listen to a short passage read by the teacher, answer three questions
- 3 · match · RM · 读写 · — · core · match 9 unit words to English
- 4 · find_radical · RC · 读写 · — · L · spot a component: 下面哪些字左边有“土”
- 5 · fill_blank · FW · 读写 · — · core · words in context: 环境 · 垃圾桶 · 空气 · 塑料袋 · 节约 · 干净（每个词用一次）
- 6 · choose · FC · 读写 · — · core · choose between look-alike/sound-alike characters (境、净、静、树、草)
- 7 · reorder · FG · 读写 · — · core · build three sentences from tiles; one of them is the model for item 8
- 8 · write_sentence · FG · 读写 · follows 7 · core · apply the pattern ……以前，要先…… in own sentences
- 9 · true_false · UT · 读写 · — · core · true/false on the 课文
- 10 · read_answer · UR · 读写 · — · L · read a new short passage, answer questions
- 11 · translate · ME · 听说 · — · L · say four English sentences in Chinese, in pairs (mediation, spoken)
- 12 · write_sentence · WS · 读写 · — · L · write one sentence with each of: 保护 · 分类 · 节约 · 污染 · 回收
- 13 · ask_answer · SI · 听说 · — · core · pair interview, answers written down: 你家有几个垃圾桶？各放什么？ / 你们家为了保护环境做了什么？ / 你觉得学校还可以做什么？ / 你想跟同学一起去收垃圾吗？为什么？
- 14 · speak · SP · 听说 · follows 13 · core · report the partner's answers from item 13 to the class, with frames
- 15 · write_paragraph · WT · 读写 · — · L · write a text: 给老师的一封信

**B3U8 节日文化**

- 1 · listen_answer · RL · 听说 · — · core · hear five of the unit's words in new sentences and number them (words: 舞狮、礼物、红包、鞭炮、庆祝; two unread distractors)
- 2 · listen_answer · UL · 听说 · — · core · listen to a short passage read by the teacher, answer three questions
- 3 · match · RM · 读写 · — · core · match 7 unit words to English
- 4 · find_radical · RC · 读写 · — · L · spot a component: 下面哪些字左边有“礻”
- 5 · fill_blank · FC · 读写 · — · core · write a character in context: 夕 · 联 · 拜 · 俗 · 饺 · 祝（每个字用一次）
- 6 · choose · FW · 读写 · — · core · words in context: 这一样是哪一个节日的？
- 7 · reorder · FG · 读写 · — · core · build three sentences from tiles; one of them is the model for item 8
- 8 · write_sentence · FG · 读写 · follows 7 · core · apply the pattern 先……，再…… in own sentences
- 9 · true_false · UT · 读写 · — · core · true/false on the 课文
- 10 · read_answer · UR · 读写 · — · L · read a new short passage, answer questions
- 11 · translate · ME · 听说 · — · L · say four English sentences in Chinese, in pairs (mediation, spoken)
- 12 · write_sentence · WS · 读写 · — · L · write one sentence with each of: 庆祝 · 送礼物 · 风俗 · 祝你…… · 反过来
- 13 · ask_answer · SI · 听说 · — · core · pair interview, answers written down: 你家过哪几个节日？ / 你最喜欢哪一个节日？那一天你们家做什么、吃什么？ / 你有过压岁钱吗？你用它做了什么？ / 你最喜欢这个节日的什么？为什么？
- 14 · speak · SP · 听说 · follows 13 · core · report the partner's answers from item 13 to the class, with frames
- 15 · write_paragraph · WT · 读写 · — · L · write a text: 过节的邮件

## 3. What changed and why

**One design, applied to every unit** (counts kept: 15 items, 10 core / 5 L, 5 open items per unit so the ladder's B3 open share stays 33%, 40 of 120):

| Stage | Items | Change |
|---|---|---|
| 1 notice | 1 RL (new), 2 UL, 3 RM, 4 RC | New listening item 1 (`listen_answer`, P15 bars `listen_point` in B3): the teacher reads five new sentences, each with one unit word; the student numbers the words (7 printed, 2 unread, printed order shuffled). It replaces the draw-and-label item (X6). RC moves to L: radical spotting has run through B1–B2 and the extension's radical corner; listening needed the core slot. |
| 2 practise | 5–6 FC + FW, 7 FG reorder, 8 FG follows 7 | One FC and one FW per unit (X5). Where both were word items, one became character work: U2 and U8 fill-ins now blank the unit's core character inside the word (新＿＿ → 鲜, 除＿＿ → 夕); U5, U6, U7 choose items became 选字 (sound-alike / look-alike characters: 久/九, 玩/完, 境/静/净, 草/早). Item 8 is the old item 13 pattern task, rebuilt as "第7题第N句用了X，你也用它写" so it builds on a reorder sentence instead of reprinting a model (ED7 names 第7题). |
| 3 understand | 9 UT, 10 UR | Kept; give-aways from earlier items removed (X7). |
| 4 guided use | 11 ME (spoken), 12 WS, 13 SI | ME now 用中文说一说 in pairs, four **new** sentences in `stem_en` (none is an answer elsewhere in the unit), skill 听说. WS keeps 用下面的词各写一句话 but its word list no longer overlaps item 8 or the take-home. SI merges the best questions of old 8 and 14 into one interview, answers written down. |
| 5 freer use | 14 SP (new `speak`, follows 13), 15 WT | SP: report the partner's answers to the class in the third person, with frames; replaces the duplicate SI (X1, X3). WT kept. |

Result per unit: 听说 5 of 15 (RL, UL, ME, SI, SP), 读写 10 of 15; every stage present; no purpose twice except FG 7→8 and nothing at all repeats a question line.

**Per unit, beyond the common design**

- **U1** — removed 看图 from item 5; item 5 line 1 now 邮局在超市的＿＿边，中间是图书馆 and line 3 明明家＿＿小红家很近 (were giving away items 7 and 6); item 9 line 4 now 坐车的地方在银行门口 (was answered by item 5); WS list 附近 · 邻居 · 离 · 常常 (take-home day 3 already drills 旁边、离、远、近); FG 8: ……就在……的……边.
- **U2** — fill-in → FC on 鲜/得/养/常/康; reorder 3 now 吃太多糖对身体不好 (model for item 8: 对身体好/不好 with four new situations); WS list 健康 · 觉得 · 习惯 · 重要.
- **U3** — item 5 bank 坐 · 骑 · 开 · 到 · 乘 now has one key per blank (乘 inside 乘客); reorder 2 now 飞机飞得很高 (was printed in item 5), reorder 3 从我家到学校要坐二十分钟的公交车 (model for item 8, four destinations); UR key 3 now 妈妈。她开车到火车站。; SI is about a trip only (commuting is items 7–8 and the UR passage).
- **U4** — RC key fixed (本 now a fair distractor, 校 added; note explains); reorder 3 now 我们这儿越往北越热, item 8 practises the unit's new 越……越……; ME sentences no longer reprint item 6.
- **U5** — 天上/人间 choose (repeat of item 9) replaced by 选字; item 8 practises 变成 (from reorder 2); WS list 很久很久以前 · 后来 · 勇敢 · 生气 (变成 moved to item 8); UR q4 now 你觉得那只猫是神仙变的吗？为什么？ (was a copy of the SI question).
- **U6** — choose (two identical lines) replaced by 选字 玩/完 视/是 息/西 气/汽; reorder 2 now 看到一条信息，要先想一想 (old one was printed in item 5), reorder 3 手机很有用，可是用得久了对眼睛不好 (model for item 8); UR key 2 他 → 我, UR q4 now 你觉得妈妈做得对吗？为什么？; SI drops the activity's question 一天不上网，你会做什么？; WS list 能 · 不能 · 上网 · 发信息; WT prompt reworded (two colons).
- **U7** — 对环境好/不好 choose replaced by 选字 境/静/净, 数/树, 早/草; reorder 1 now 保护环境不是一件大事，是很多很多小事 (old one was printed in item 5); item 8 ……以前，要先……; WS sample 1 rewritten.
- **U8** — fill-in → FC on 夕/联/拜/俗/饺/祝, line 4 no longer prints the reorder answer; reorder 1 now 除夕那一天，我们先做大扫除，再贴春联 (model for item 8, 先……，再……); WS samples 1 and 3 no longer copy the reorder.

Characters: no new supported character in the book. The regenerated `s_support` only moved 告诉 (U1→U2), 线 (U3→U5) and 另 (U3→U7) to where they are now first used; 翻译 and 语 left because the written-translation instruction went. `review.recycle_words` (generated) gained 差不多 in U6 and 玩 in U8.

## 4. Check results (last line of each, in `/home/user/run3/work_b3/textbooks`)

| Check | Result |
|---|---|
| `python3 exercise_check.py --book 3` | `Book 3: 0 fail, 0 advisory (0 without a verdict)` / `TOTAL: 0 fail, 0 advisory without a verdict` (was 79 fail, 1 advisory) |
| `python3 validate_governance.py content_b3.json` | `0 error(s), 0 warning(s)` |
| `python3 r5_check.py` | `0 failure(s)` |
| `python3 cfcs_ladder_check.py` | `FAIL count: 0` (B3 items 15 ×8 PASS; open share 33%, 40 of 120 PASS; grammar first-use 0 items PASS) |
| `python3 pedagogy_check.py` | `0 location(s) for the pedagogy reviewer (12 waived …)` (M10 clean) |
| `/home/user/venv-py/bin/python r6_structure_check.py` | `0 failure(s), 0 note(s)` |
| `/home/user/venv-py/bin/python pinyin_sync.py content_b3.json` | `content_b3.json: 1674 pairs, 0 sandhi change(s), 0 drifted string(s)` |
| `python3 build_backmatter.py content_b3.json` ×2 | second run byte-identical |

No ED8/ED9 advisory remains, so `exercise_design_waivers.json` was not needed.

## 5. Not resolved, or rules I would question

1. **Independent read needed.** This session wrote and reviewed the change (contract §2: `self-review`). The gate side stays provisional until another reader confirms, and the language reviewer's verdict on the 597 new and 93 edited strings outranks mine.
2. **The 1/3 听说 floor forced a structural choice.** With 15 items, the existing kinds gave only UL + SI + one more. I reached 5 by making translation spoken, adding SP, and adding a listening item in the draw-and-label slot. DL is gone from Book 3; if John wants drawing kept, it can only come back by giving up another item or raising the count.
3. **RC moved to L** to keep 10 core / 5 L with the new core listening item. Counts are unchanged, but which items are optional did change; John may prefer RL as L and RC core.
4. **`listen_point` is barred in B3 (P15)**, so the word-recognition item (RL) uses `listen_answer` with `script_zh` and printed word options. The contract table lists RL's usual kind as `listen_point`; the two rules should say the same thing.
5. **ED2 cannot see answers.** Most of the leaks in X4/X7 were answer-to-stem or answer-to-answer copies (reorder answers reprinted as fill-in stems or translation answers). A check that compares each item's stems with earlier items' answers would catch them; suggested for `exercise_check.py`.
6. **Take-home** day 3 of U1 (用“旁边、离、远、近”各写一句话) duplicated the old WS item; I changed the exercise, not the take-home. Other units' take-home tracks were not reviewed for overlap with the new items.
7. **Writing ramp across the book** (X10): WT stays 6–8 sentences in all eight units. Not changed; a ladder question for John.
8. **Teacher-facing English** in old answer notes ("student own words") fixed only where I touched the item (U4, U5, U8 item 12).
