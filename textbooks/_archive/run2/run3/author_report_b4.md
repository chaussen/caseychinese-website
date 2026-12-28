# Book 4 · exercise-design review and redesign (run 3)

Reviewer and author: exercise-design subagent, model Opus 5.5 (claude-opus-5-5). This is a **self-review**: the same session wrote the change, so under contract §2 this side stays provisional until an independent reader confirms it.
Working copy: `/home/user/run3/work_b4/textbooks/content_b4.json` (the only file edited). Every student-facing string changed is in `changed.jsonl` (519 rows) for the language reviewer.

## 1. Review findings before the change

The eight B4 units carried **one identical 16-item template** (1 listen · 2 match · 3 choose · 4 fill · 5 choose · 6 true/false · 7 reorder · 8 ask · 9 read · 10 words-to-sentences · 11 translate · 12 write_paragraph · 13 pattern drill · 14 ask · 15 write_paragraph · 16 write_paragraph). Items 13–16 were appended in the ladder run to reach 16, and that is where most of the defects are. So nearly every finding below is a book-wide pattern, not a one-unit slip (John's point about unit 1). Baseline: `exercise_check.py --book 4` gave 90 fails and 1 advisory.

### Across the book (all eight units unless a unit is named)

| # | Sev | Finding (quoted) |
|---|---|---|
| X1 | E-A | **Three written texts with no link between them (items 12, 15, 16, all WT).** Some pairs are near-duplicates. U1 12 《十年以后的我》 ("写你在哪儿、做什么工作、为什么选它") and U1 15 "给十年以后的自己写信，说一说你现在的目标、你的计划" are the same task. U8 12 and U8 15 are both "三分钟的演讲稿（十四到十六句）" with the same frame (ED2: "第一个例子：……"). Several "speeches" were written and never spoken: U1 16 "准备一分钟的小演讲"; U4 15, a museum guide's talk; U3 16, an opinion statement. ED3 fails 8 of 8. |
| X2 | E-A | **Listening and speaking was too thin.** Only 3 of 16 items were 听说 (items 1, 8, 14), and item 11 (translate) was tagged 读写. No unit had spoken production beyond pair work (no SP; ED5 was met only because 11 is ME). ED6 failed in 8 of 8 units. |
| X3 | E-A | **Item 14 repeats item 8 in disguise.** U2 8 "你一天在手机上用多长时间？" / 14 "你一天看多长时间的手机？"; U2 8 "你在哪儿看新闻？" / 14 "你在哪儿看新闻？你相信它吗？为什么？". U6 8 "你家里说几种话？" / 14 "你家里说什么话？你说得怎么样？", and both items ask "有人问你“你是哪里人”…". U7 8 "你最喜欢的一首歌…哪一句最好？好在哪儿？" / 14 "你最喜欢哪一首诗或者哪一首歌？…它好在哪儿？". U5 8 "你做过什么工作？" / 14 "你做过什么？". U3 8 "这个问题是谁的责任？…你有什么解决的办法？" / 14 "学校的垃圾，是谁的责任？…最后，你们有什么办法？". U4 8 "你想去中国的哪一个古迹？" / 14 "你去过哪一个历史的地方？". This is the B1U1 10/16 defect in Book 4. |
| X4 | E-A | **Item 11 (translate) could be copied from the same page.** Each English line's Chinese answer is printed in another item of the unit. U2 11: 报纸和电视都是媒体 / 这首歌今年很流行 / 这条新闻是假的 = items 4 ("报纸和电视都是＿＿体"), 3, 4 and 7. U1 11 "这是我今年的目标" = item 4 "这是我今年的目＿＿". U3 11 "每个人都有说话的权利" = item 4. U6 11 "我们家的根在广东" = items 4 and 7. U7 11: all four lines are 课文 lines, also in items 6 and 7. U8 11 "你说的话要有根据", "清楚比好听更重要" = item 7. Also, `stem_en` was never printed before today, so as printed the item had nothing to translate. |
| X5 | E-A | **The order goes backwards (ED4: 4 per unit).** 7 reorder (stage 2) comes after 6 true/false (stage 3). 9 read (stage 3) comes after 8 pair talk (stage 4). 13 pattern drill (stage 2) comes after 12 free writing (stage 5). 14 pair talk (stage 4) comes after 12. The pattern drill that should prepare the writing came after it. |
| X6 | E-B | **Two word-choice items (3 and 5), same shape and purpose (ED3).** Some words appear in both: U5 适合; U6 移民 and 华裔; U7 描写. **Item 3 lists its options in exact answer order in all eight units** (U1 3: options 将来 · 目标 · 努力 · 实现, answers 将来 / 目标 / 努力 / 实现), so the answers are given away. |
| X7 | E-B (U4 E-A) | **Item 1 "你先指出听到的词" had no key for the pointing half.** In U4 none of the six option words (历史 文化 朝代 皇帝 丝绸 遗产) is in the script, so the task cannot be done. U2 and U3 have one heard word in six. |
| X8 | E-B | **Listening answers printed elsewhere on the page.** U1 1 "明明今年的目标是什么？" is answered by item 6 ("明明的目标是这半年里画二十个动物") and by the 课文. U7 1 "这一课说的是什么？" is answered by the unit title (文学和艺术), and U7 1 Q2 "好的描写是什么样的？" by items 6 and 7 ("好的描写是让读的人自己看见"). U6 1 "班上说了哪三个词？" is answered by items 3, 5 and 6 and by the 课文. |
| X9 | E-B | **One sentence reused in 3 to 5 items of a unit.** U2 "这首歌今年很流行" appears in items 3, 4, 7, 10 (sample) and 11. U7 "散文没有韵，可是也有律": items 4, 6, 7, 11. U4 "中国的历史很长" and "长城是世界文化遗产": 4, 7, 10. U6 "澳大利亚是一个移民国家" and "我们家的根在广东": 4, 7, 11. U3 "人和人是平等的": 4, 7, 10. U5 "这份工作很适合你": 4, 7. |
| X10 | E-B | **Blanks with more than one answer.** U7 4 "这一句写得很＿＿，可是我不知道好在哪儿" (美 or 好). U6 4 "他一步就＿＿过了那条小河" (跨, 走 or 迈). U8 4 "这次演讲比赛，他最＿＿拿了第一名" (终 or 后). |
| X11 | E-B | **Questions with nothing to answer.** U1 14 "你同意吗？为什么？" gives no statement to agree with. U3 8 "你支持还是反对？为什么？" names no proposal. |
| X12 | E-B | **Take-home repeats an in-class item.** U1 read_write day 3 "用“希望、努力、选择、目标”各写一句话" repeats item 10 "希望 · 努力 · 选择 · 实现" (three of four words the same). |
| X13 | E-C | U1 4 answer note "第一题填“未”或“将”都对" means sentence 1, but reads as item 1, and ED7 parses it that way. |
| X14 | E-C | Recycling across units is not stated: every unit's item 13 drills a pattern its own 课文 uses, but nothing links it to a reorder or to the writing. |

### Unit-specific

| Unit | Sev | Finding |
|---|---|---|
| U1 | E-B | ED8: 1 "明明今年的目标是什么？" ~ 8 "你今年的目标是什么？" (0.70). The listening and the pair question are about the same thing. |
| U5 | E-B | 16 "工作的建议" is a third text on the same narrow theme as 12 (application) and 15 (résumé). 12 asks for the application letter before the résumé that the letter encloses (the 课文 says "我还把我的简历放在信里了"). |
| U8 | E-B | 3 (开始/中间/最后) uses an invented speech that contradicts the 课文. It places "去年，我奶奶在医院里…" at 开始 and "第三个例子，是我奶奶住院的那件事" at 中间 (one incident in two places), and "第二个例子，是我去年在中文学校做小老师的时候" is not in the 课文. |
| U8 | E-B | 15 sets 《我为什么学中文》, which is the 课文's own topic (明明's speech), so the student rewrites the model. |
| U8 | E-C | i_can says "我会用“首先”“例如”“而且”“最后”把话说得有顺序", but 首先 was practised in no item. |
| U4 | E-C | 16 (interview an older relative) needs a family member, and nothing says the interview may be done in English (P8 spirit). |
| U6 | E-C | 10 asks for seven words where other units ask four or five (the M10 additions). Kept. |

## 2. The new set for each unit

Format: n · kind · purpose · skill · follows · stream · (source) what it is for. Every unit keeps 16 items, 10 core and 6 L, and 7 open items (ladder open share 44%, 56 of 128). 听说 is 5 of 16 and 读写 11 of 16 in every unit. Stage order is non-decreasing.

**B4U1 我的未来**

- 1 · listen_answer · UL · 听说 · - · core · (old 1) listen to a short passage, point to words, answer: 听一听，指一指，再答一答
- 2 · match · RM · 读写 · - · core · (old 2) word to meaning: 连一连
- 3 · choose · FW · 读写 · - · core · (old 3 + old 5, merged) words in context: 选一选
- 4 · fill_blank · FC · 读写 · - · core · (old 4) characters in context: 填一填
- 5 · reorder · FG · 读写 · - · core · (old 7) grammar pattern, controlled: 把词排成一句话
- 6 · write_sentence · FG · 读写 · follows 5 · core · (old 13) grammar pattern, controlled: 只要……就……
- 7 · true_false · UT · 读写 · - · core · (old 6) understanding the 课文: 读课文，对的打“✓”，错的打“✗”
- 8 · read_answer · UR · 读写 · - · L · (old 9) read a new passage and answer: 读一读，用中文回答问题
- 9 · translate · MZ · 读写 · - · core · (new) read 课文 lines, say them in English: 读一读课文里的这几句话，用英文说出它们的意思
- 10 · ask_answer · SI · 听说 · - · core · (old 8) spoken interaction: 问一问，答一答
- 11 · write_sentence · WS · 读写 · - · L · (old 10) guided sentences of one's own: 用下面的词各写一句话
- 12 · translate · ME · 听说 · - · L · (old 11) English to Chinese, said aloud: 你的朋友不会说中文，他想跟王老师说下面这些话
- 13 · ask_answer · SI · 听说 · follows 10 · L · (old 14) spoken interaction: 说一说你的看法
- 14 · speak · SP · 听说 · - · core · (old 16) speak to the class: 一分钟的小演讲
- 15 · write_paragraph · WT · 读写 · - · L · (old 12) write a text: 写一段话（十到十二句）
- 16 · write_paragraph · WT · 读写 · follows 15 · L · (old 15) write a text: 给自己的一封信

**B4U2 媒体和流行文化**

- 1 · listen_answer · UL · 听说 · - · core · (old 1) listen to a short passage, point to words, answer: 听一听，指一指，再答一答
- 2 · match · RM · 读写 · - · core · (old 2) word to meaning: 连一连
- 3 · choose · FW · 读写 · - · core · (old 3 + old 5, merged) words in context: 选一选
- 4 · fill_blank · FC · 读写 · - · core · (old 4) characters in context: 填一填
- 5 · reorder · FG · 读写 · - · core · (old 7) grammar pattern, controlled: 把词排成一句话
- 6 · write_sentence · FG · 读写 · follows 5 · core · (old 13) grammar pattern, controlled: 虽然……但是……
- 7 · true_false · UT · 读写 · - · core · (old 6) understanding the 课文: 读课文，对的打“✓”，错的打“✗”
- 8 · read_answer · UR · 读写 · - · L · (old 9) read a new passage and answer: 读一读，用中文回答问题
- 9 · translate · MZ · 读写 · - · core · (new) read 课文 lines, say them in English: 读一读课文里的这几句话，用英文说出它们的意思
- 10 · ask_answer · SI · 听说 · - · core · (old 8) spoken interaction: 问一问，答一答
- 11 · write_sentence · WS · 读写 · - · L · (old 10) guided sentences of one's own: 用下面的词各写一句话
- 12 · translate · ME · 听说 · - · L · (old 11) English to Chinese, said aloud: 你在手机上看到一条英文新闻，想告诉奶奶
- 13 · ask_answer · SI · 听说 · follows 10 · L · (old 14) spoken interaction: 说一说你的看法
- 14 · speak · SP · 听说 · - · L · (old 15) speak to the class: 一分钟的新闻播报
- 15 · write_paragraph · WT · 读写 · - · L · (old 12) write a text: 写一段话（十到十二句）
- 16 · write_paragraph · WT · 读写 · follows 15 · core · (old 16) write a text: 给朋友的一封邮件

**B4U3 社会议题**

- 1 · listen_answer · UL · 听说 · - · core · (old 1) listen to a short passage, point to words, answer: 听一听，指一指，再答一答
- 2 · match · RM · 读写 · - · core · (old 2) word to meaning: 连一连
- 3 · choose · FW · 读写 · - · core · (old 3 + old 5, merged) words in context: 选一选
- 4 · fill_blank · FC · 读写 · - · core · (old 4) characters in context: 填一填
- 5 · reorder · FG · 读写 · - · core · (old 7) grammar pattern, controlled: 把词排成一句话
- 6 · write_sentence · FG · 读写 · follows 5 · core · (old 13) grammar pattern, controlled: 支持和反对
- 7 · true_false · UT · 读写 · - · core · (old 6) understanding the 课文: 读课文，对的打“✓”，错的打“✗”
- 8 · read_answer · UR · 读写 · - · L · (old 9) read a new passage and answer: 读一读，用中文回答问题
- 9 · translate · MZ · 读写 · - · core · (new) read 课文 lines, say them in English: 读一读课文里的这几句话，用英文说出它们的意思
- 10 · ask_answer · SI · 听说 · - · core · (old 8) spoken interaction: 问一问，答一答
- 11 · write_sentence · WS · 读写 · - · L · (old 10) guided sentences of one's own: 用下面的词各写一句话
- 12 · translate · ME · 听说 · - · L · (old 11) English to Chinese, said aloud: 社区开会，你的邻居不会说中文
- 13 · ask_answer · SI · 听说 · follows 10 · L · (old 14) spoken interaction: 小讨论
- 14 · speak · SP · 听说 · - · core · (old 16) speak to the class: 一分钟说看法
- 15 · write_paragraph · WT · 读写 · - · L · (old 12) write a text: 写一段话（十二到十四句）
- 16 · write_paragraph · WT · 读写 · follows 15 · L · (old 15) write a text: 给校长的一封信

**B4U4 历史和文化**

- 1 · listen_answer · UL · 听说 · - · core · (old 1) listen to a short passage, point to words, answer: 听一听，指一指，再答一答
- 2 · match · RM · 读写 · - · core · (old 2) word to meaning: 连一连
- 3 · choose · FW · 读写 · - · core · (old 3 + old 5, merged) words in context: 选一选
- 4 · fill_blank · FC · 读写 · - · core · (old 4) characters in context: 填一填
- 5 · reorder · FG · 读写 · - · core · (old 7) grammar pattern, controlled: 把词排成一句话
- 6 · write_sentence · FG · 读写 · follows 5 · core · (old 13) grammar pattern, controlled: 不但……而且……
- 7 · true_false · UT · 读写 · - · core · (old 6) understanding the 课文: 读课文，对的打“✓”，错的打“✗”
- 8 · read_answer · UR · 读写 · - · L · (old 9) read a new passage and answer: 读一读，用中文回答问题
- 9 · translate · MZ · 读写 · - · core · (new) read 课文 lines, say them in English: 读一读课文里的这几句话，用英文说出它们的意思
- 10 · ask_answer · SI · 听说 · - · core · (old 8) spoken interaction: 问一问，答一答
- 11 · write_sentence · WS · 读写 · - · L · (old 10) guided sentences of one's own: 用下面的词各写一句话
- 12 · translate · ME · 听说 · - · L · (old 11) English to Chinese, said aloud: 你带一个不会说中文的朋友去唐人街
- 13 · ask_answer · SI · 听说 · follows 10 · L · (old 14) spoken interaction: 说一说你的看法
- 14 · speak · SP · 听说 · - · L · (old 15) speak to the class: 博物馆的小导游
- 15 · write_paragraph · WT · 读写 · - · L · (old 12) write a text: 写一段话（十二到十四句）
- 16 · write_paragraph · WT · 读写 · follows 15 · core · (old 16) write a text: 一件老东西的采访

**B4U5 学习和工作**

- 1 · listen_answer · UL · 听说 · - · core · (old 1) listen to a short passage, point to words, answer: 听一听，指一指，再答一答
- 2 · match · RM · 读写 · - · core · (old 2) word to meaning: 连一连
- 3 · choose · FW · 读写 · - · core · (old 3 + old 5, merged) words in context: 选一选
- 4 · fill_blank · FC · 读写 · - · core · (old 4) characters in context: 填一填
- 5 · reorder · FG · 读写 · - · core · (old 7) grammar pattern, controlled: 把词排成一句话
- 6 · write_sentence · FG · 读写 · follows 5 · core · (old 13) grammar pattern, controlled: 适合，不适合
- 7 · true_false · UT · 读写 · - · core · (old 6) understanding the 课文: 读课文，对的打“✓”，错的打“✗”
- 8 · read_answer · UR · 读写 · - · L · (old 9) read a new passage and answer: 读一读，用中文回答问题
- 9 · translate · MZ · 读写 · - · core · (new) read 课文 lines, say them in English: 读一读课文里的这几句话，用英文说出它们的意思
- 10 · ask_answer · SI · 听说 · - · core · (old 8) spoken interaction: 问一问，答一答
- 11 · write_sentence · WS · 读写 · - · L · (old 10) guided sentences of one's own: 用下面的词各写一句话
- 12 · translate · ME · 听说 · - · L · (old 11) English to Chinese, said aloud: 你的朋友想在书店打工，可是他不会说中文
- 13 · ask_answer · SI · 听说 · follows 10 · L · (old 14) spoken interaction: 面试
- 14 · speak · SP · 听说 · follows 13 · L · (slot of old 16, new task) speak to the class: 面试以后
- 15 · write_paragraph · WT · 读写 · - · core · (old 15) write a text: 我的简历
- 16 · write_paragraph · WT · 读写 · follows 15 · L · (old 12) write a text: 书店在招聘周末的店员

**B4U6 跨文化身份**

- 1 · listen_answer · UL · 听说 · - · core · (old 1) listen to a short passage, point to words, answer: 听一听，指一指，再答一答
- 2 · match · RM · 读写 · - · core · (old 2) word to meaning: 连一连
- 3 · choose · FW · 读写 · - · core · (old 3 + old 5, merged) words in context: 选一选
- 4 · fill_blank · FC · 读写 · - · core · (old 4) characters in context: 填一填
- 5 · reorder · FG · 读写 · - · core · (old 7) grammar pattern, controlled: 把词排成一句话
- 6 · write_sentence · FG · 读写 · follows 5 · core · (old 13) grammar pattern, controlled: 既……也……
- 7 · true_false · UT · 读写 · - · core · (old 6) understanding the 课文: 读课文，对的打“✓”，错的打“✗”
- 8 · read_answer · UR · 读写 · - · L · (old 9) read a new passage and answer: 读一读，用中文回答问题
- 9 · translate · MZ · 读写 · - · core · (new) read 课文 lines, say them in English: 读一读课文里的这几句话，用英文说出它们的意思
- 10 · ask_answer · SI · 听说 · - · core · (old 8) spoken interaction: 问一问，答一答
- 11 · write_sentence · WS · 读写 · - · L · (old 10) guided sentences of one's own: 用下面的词各写一句话
- 12 · translate · ME · 听说 · - · L · (old 11) English to Chinese, said aloud: 你的同学不会说中文，他想问一位从中国来的老奶奶几个问题
- 13 · ask_answer · SI · 听说 · follows 10 · L · (old 14) spoken interaction: 说一说你的看法
- 14 · speak · SP · 听说 · - · core · (old 16) speak to the class: 我的名字的故事
- 15 · write_paragraph · WT · 读写 · - · L · (old 12) write a text: 写一段话（十四到十六句）
- 16 · write_paragraph · WT · 读写 · follows 15 · L · (old 15) write a text: 给报纸的一封读者来信

**B4U7 文学和艺术**

- 1 · listen_answer · UL · 听说 · - · core · (old 1) listen to a short passage, point to words, answer: 听一听，指一指，再答一答
- 2 · match · RM · 读写 · - · core · (old 2) word to meaning: 连一连
- 3 · choose · FW · 读写 · - · core · (old 3 + old 5, merged) words in context: 选一选
- 4 · fill_blank · FC · 读写 · - · core · (old 4) characters in context: 填一填
- 5 · reorder · FG · 读写 · - · core · (old 7) grammar pattern, controlled: 把词排成一句话
- 6 · write_sentence · FG · 读写 · follows 5 · core · (old 13) grammar pattern, controlled: 比喻
- 7 · true_false · UT · 读写 · - · core · (old 6) understanding the 课文: 读课文，对的打“✓”，错的打“✗”
- 8 · read_answer · UR · 读写 · - · L · (old 9) read a new passage and answer: 读一读，用中文回答问题
- 9 · translate · MZ · 读写 · - · core · (new) read 课文 lines, say them in English: 读一读课文里的这几句话，用英文说出它们的意思
- 10 · ask_answer · SI · 听说 · - · core · (old 8) spoken interaction: 问一问，答一答
- 11 · write_sentence · WS · 读写 · - · L · (old 10) guided sentences of one's own: 用下面的词各写一句话
- 12 · translate · ME · 听说 · - · L · (old 11) English to Chinese, said aloud: 你的同学不会说中文
- 13 · ask_answer · SI · 听说 · follows 10 · L · (old 14) spoken interaction: 说一说你的看法
- 14 · speak · SP · 听说 · - · L · (old 15) speak to the class: 一分钟的介绍
- 15 · write_paragraph · WT · 读写 · - · L · (old 12) write a text: 写一段话（十四到十六句）
- 16 · write_paragraph · WT · 读写 · follows 15 · core · (old 16) write a text: 仿写

**B4U8 演讲和表达**

- 1 · listen_answer · UL · 听说 · - · core · (old 1) listen to a short passage, point to words, answer: 听一听，指一指，再答一答
- 2 · match · RM · 读写 · - · core · (old 2) word to meaning: 连一连
- 3 · choose · FW · 读写 · - · core · (old 5) words in context: 选一选
- 4 · fill_blank · FC · 读写 · - · core · (old 4) characters in context: 填一填
- 5 · reorder · FG · 读写 · - · core · (old 7) grammar pattern, controlled: 把词排成一句话
- 6 · write_sentence · FG · 读写 · follows 5 · L · (slot of old 10, new task) grammar pattern, controlled: 首先、例如、而且、最后
- 7 · true_false · UT · 读写 · - · core · (old 6) understanding the 课文: 读课文，对的打“✓”，错的打“✗”
- 8 · choose · UT · 读写 · follows 7 · core · (old 3, rebuilt from the 课文) understanding the 课文: 第7题看的是课文说了什么，这一题看课文是怎么安排的
- 9 · read_answer · UR · 读写 · - · L · (old 9) read a new passage and answer: 读一读，用中文回答问题
- 10 · ask_answer · SI · 听说 · - · core · (old 8) spoken interaction: 问一问，答一答
- 11 · write_sentence · WS · 读写 · - · core · (old 13) guided sentences of one's own: 演讲的第一句
- 12 · translate · ME · 听说 · - · L · (old 11) English to Chinese, said aloud: 一位英文老师来给大家说怎么演讲
- 13 · ask_answer · SI · 听说 · follows 10 · L · (old 14) spoken interaction: 练习演讲
- 14 · write_paragraph · WT · 读写 · - · L · (old 12) write a text: 写一个三分钟的演讲稿（十四到十六句），题目自己定
- 15 · speak · SP · 听说 · follows 14 · L · (slot of old 15, new task) speak to the class: 三分钟演讲
- 16 · write_paragraph · WT · 读写 · follows 14 · core · (old 16) write a text: 给演讲的人写几句话


## 3. What changed and why

**Book-wide template (U1–U7; U8 adapted, below).** One rule: one purpose per item, each stage feeds the next, and a deliberate pair is linked with `follows` and 第N题.

1. **3 = old 3 + old 5 merged** into one word-choice item (8 words; U6 6, U7 7). Options are reordered so they no longer give the answers. Words that were in both items appear once. The freed core slot becomes **9 MZ**: four lines of the 课文 said in English. This is a stage-3 understanding check and the "Chinese to English" half of mediation. The sentences are the 课文's own, so there is no new Chinese to review.
2. **5 reorder → 6 pattern drill (follows 5).** Old 13's 照样子 drill moves from after the free writing to stage 2. The reorder now contains the pattern, and the drill names it ("第5题的第二句用了“只要……就……”。照这个样子…"). The patterns: U1 只要…就, U2 虽然…但是, U3 我支持…因为, U4 不但…而且, U5 适合, U6 既…也, U7 好像…一样, U8 首先. Reorder lines that copied another item were replaced.
3. **7 true/false, 8 read** now sit in stage 3, before any production.
4. **10 pair talk → 13 discussion (follows 10).** Item 13 no longer re-asks item 10. It builds on it: U1 restate the partner's point with 你的意思是…; U3 each brings their item-10 problem to a group of four; U5 interview role play using the item-10 answers; U8 a one-minute practice talk on the event chosen in 10. Repeated and vague questions were rewritten (X3, X11).
5. **12 ME is now said aloud (听说)** in a real mediation situation: tell Teacher Wang what a friend wants to say; tell grandma a news story; speak for a neighbour at a community meeting; ask a Chinatown shop or an elderly woman questions politely with 您; pass on a visiting teacher's speaking tips. The new English lines are not printed in Chinese anywhere in the unit (X4).
6. **14 SP (new kind `speak`)**, using the speech that had been written as write_paragraph where there was one: U1 one-minute talk 《我的小目标》 (old 16); U2 one-minute news report (old 15); U3 one-minute opinion on phones at school (old 16); U4 museum guide (old 15); U6 the story of my name (old 16); U7 a one-minute talk on a song, film or book (old 15, was a written review). U5 and U8 are below. Each has frames and a model talk in `answer`.
7. **15 WT (the main text, which take-home day 5 sets) → 16 WT (follows 15).** The second text now builds on the first instead of repeating it. U1: 《十年以后的我》, then a letter from today's self to that future self. U2: how I check what's online, then an email to a friend applying those checks. U3: the issue I care about, then a letter to the principal. U4: an old thing in my family, then an interview about it (asking in English is allowed). U6: 《我是哪里人》, then a reader's letter. U7: 《好在哪儿》 (analyse a work), then 仿写 (write by the same method).
8. **Item 1 (listening):** every unit now has an answer note naming the words to point to. U1, U4, U6 and U7 scripts and questions changed so that the answers are not printed on the page and at least two option words are heard (X7, X8).
9. **Smaller fixes:** ambiguous blanks in U6, U7 and U8 rewritten (X10). WS sample answers that copied other items replaced. U1 11 words changed to 理想 · 兴趣 · 愿意 · 成功 so take-home day 3 is no longer a repeat (X12). U1 4 note now says 第一句 (X13).
10. **Take-home read_write day 5** renumbered: 第十二题 → 第十五题 (U1, U3, U4, U6, U7), 第十六题 (U5), 第十四题 (U8). `task_en` updated where it names the exercise number.

**U5:** the text order is now résumé (15, old 15), then the application letter that encloses it (16, old 12, follows 15). The interview role play is 13 (follows 10). The new SP 14 is "ask, then report": as the owner, tell the class whom you interviewed in item 13 and whether you would take them on. Old 16 (advice to a friend) was dropped to make room. It was the third text on the same narrow theme.

**U8:** the two choose items were different, so nothing was merged. Old 5 (connectives) is FW 3. Old 3 is rebuilt from the 课文's own lines as UT 8 (follows 7: "第7题看的是课文说了什么，这一题看课文是怎么安排的"), which fixes the U8 contradiction found in §1. Old 10 (words to sentences) becomes FG 6, a 首先 / 例如 / 而且 / 最后 drill after the reorder; this closes the i_can gap. The sequence is now: openings (WS 11) → one-minute pair practice (SI 13) → script (WT 14, the take-home task) → **give the speech (SP 15, follows 14; old 15's duplicate script removed)** → written feedback on a classmate's speech judged by item 14's three rules (WT 16, follows 14).

## 4. Check results (last line of each, in the working copy)

```
python3 exercise_check.py --book 4            TOTAL: 0 fail, 0 advisory without a verdict   (baseline 90 fail, 1 advisory)
python3 validate_governance.py content_b4.json 0 error(s), 0 warning(s)
python3 r5_check.py                           0 failure(s)
python3 cfcs_ladder_check.py                  FAIL count: 0   (B4 items 16 ×8; open share 44%, 56 of 128; grammar patterns 0 items)
python3 pedagogy_check.py                     0 location(s) for the pedagogy reviewer (12 waived ...)   (M10 clean)
venv r6_structure_check.py                    0 failure(s), 0 note(s)
venv pinyin_sync.py content_b4.json           content_b4.json: 1957 pairs, 0 sandhi change(s), 0 drifted string(s)
python3 build_backmatter.py content_b4.json   regenerated; a second run changes nothing (byte-identical)
```
No new S-tier character was introduced: comparing `s_support` before and after, the only differences are 译 now declared first in U2 instead of U1 (U2's culture body already uses it) and 妹 no longer needed in U5. Characters that would have needed new support (告诉, 讨论 in U1; 懂, 轻 in U2; 推荐, 低, 稿 and others) were replaced with in-palette wording. The reader (`render_r5.py`, run in a scratch copy) renders the new `speak` items and the MZ and ME items.

## 5. Not resolved, and rules to question

- **Self-review only.** The same session wrote and reviewed. An independent exercise-design reader must confirm before this side can sign PASS (§2, §7). No ED8 or ED9 advisory remains, so no waiver was needed; `exercise_design_waivers.json` was not created.
- **Language review pending.** Every new or changed string is in `changed.jsonl`. Most new Chinese is in the ME answers, the SP model talks, the listening scripts and the reworked discussion questions. The MZ items reuse 课文 lines verbatim.
- **听说 sits exactly at the floor (5 of 16) in every unit.** Raising it within the fixed counts would mean turning a 读写 item into speech. I judged every remaining 读写 item necessary for the 读写 floor and the stage coverage. If John wants more speaking in B4, ED6's one-third floor could rise for Band 4, or the item count could change. That is not changed here.
- **The renderer draws writing lines under `stem_en`** for every translate item, including the spoken ME items. This is minor; it belongs to the render owner.
- **ME is spoken in all eight units.** The written ME variant (翻译成中文, 写出来) no longer appears in B4. If the lead wants one written translation per book for VCE-style practice, one unit's ME can switch to 读写 without breaking ED6 (读写 has room; 听说 does not).
- **Take-home, outside my brief:** some listen_speak days are writing tasks (U2 day 3 "写三句话", U6 days 2 and 5, U8 day 5 "写三句话"). Logged as E-C for the take-home owner; not changed.
- **U5 old 16 (advice to a friend) was removed** to make room for SP. Counts are unchanged, and must-know words are still met (M10 clean).
- **Rule question (ED3):** the contract caps a purpose at two and requires `follows` for the second. A unit with three written genres (letter, report, speech), which the ladder asks B4 to cover, must turn one into SP or link it artificially. That worked here, but WT may deserve its own allowance in Band 4. For John, not changed.
