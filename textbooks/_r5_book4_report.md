# Band 4 (content_b4.json) — Round 5 fix pass

Scope: `textbooks/content_b4.json` only. No other content file, script, ledger, schema or
`character_progression_v2.json` was touched. Nothing is committed.

Final state:

```
python3 validate_governance.py content_b4.json   →  0 error(s), 0 warning(s)
python3 r5_check.py 4                            →  0 failure(s)
```

Per-unit figures after the pass (validator table): text 550 / 477 / 503 / 513 / 511 / 543 / 498 / 518;
extension reading 386 / 363 / 403 / 404 / 393 / 375 / 385 / 386 — all within the printed figure +10%
(text ceiling 550, reading ceiling 418). Culture body 233 / 244 / 261 / 310 / 298 / 288 / 283 / 343 Han,
six culture terms in every unit, speaking model 147 / 218 / 166 / 161 / 143 / 163 / 170 / 209 Han.
Every unit still has twelve exercises and the twelve canonical blocks in the canonical order.

## Change table

| unit | block | path | before | after | why |
|---|---|---|---|---|---|
| 1 | text | bands[0].units[0].blocks[4].paragraphs_zh[4] | 大的梦想，先从小的计划做起。 | 大的梦想，要有一个小的计划。 | C071: 从……做起 takes an action, not a 计划; the same paragraph already says 从每天的小事做起. |
| 1 | extension.reading | units[0].blocks[11].reading.paragraphs_zh[2] | 在饭馆里做过工 | 在饭馆里打过工 | C072: student casual work is 打工, and 打工 is a must-know word in U5. |
| 1 | culture | units[0].blocks[5].body_zh | 142 Han, 4 terms | 233 Han, 6 terms | P4 floor (>=230) and terms floor (>=6); new prose on 起名字/小名/大名, all in palette. |
| 1 | culture | units[0].blocks[5].body_en | (old 4 sentences) | rewritten sentence-for-sentence to match | F6 parity: every English sentence now says what the Chinese says. |
| 1 | culture.terms | units[0].blocks[5].terms | 4 entries | + 起名字 qǐ míngzi; 小名 xiǎomíng | P4 terms floor; both words occur in the new body. |
| 1 | speaking.model | units[0].blocks[8].model (zh/pinyin/en) | 76 Han | 147 Han | P4 speaking floor (>=140); the model also repeated the C071 sentence and now states the small-plan idea correctly. |
| 1 | review.find_task | units[0].blocks[0].find_task | 哪些字里有“力”？圈出来。 | 画出每一段的第一句（主题句），再写下你最喜欢的一句。 | P10/R3 P2(a): B4 teaches no radicals (LEDGER-0306); replaced with topic-sentence work. |
| 1 | take_home.listen_speak.d3 | units[0].blocks[10].tracks[0].days[2] | 问家里的大人：您小时候的梦想是什么…… | 录一段一分钟的话：说一说你小时候最想做的事…… | P8: the task needed a Chinese-speaking adult; now self-contained (record yourself). |
| 1 | take_home.listen_speak.d5 | units[0].blocks[10].tracks[0].days[4] | 用一分钟对家里人说你的半年目标…… | ……说给家里的人听，也可以录下来。 | P8: keeps the audience task, adds the record-yourself route. |
| 1 | take_home.read_write.d2 | units[0].blocks[10].tracks[1].days[1] | 读课文一遍，把有“力”的字圈出来。 | 读课文一遍，找出王老师说的三句话，写下来。 | P10/R3 P2(a): radical hunt removed; the task now re-reads the text for reported speech. |
| 1 | take_home.read_write.d5 (en) | units[0].blocks[10].tracks[1].days[4].task_en | same length as exercise 12 | the same length as exercise 12 (10 to 12 sentences) | P6: the count is now stated in the homework too. |
| 1 | ex1 | units[0].blocks[6].items[0] | 听一听，指一指。老师说一个词…… no script | 听一听，指一指，再答一答 + script_zh (91 Han) + 2 questions + 2 answers | P15: every listen_answer carries a script; recognise plus comprehension, as B2 does. |
| 1 | ex12 | units[0].blocks[6].items[11] | 写一段话（八十到一百个汉字） | 写一段话（十到十二句）+ matching answer_note | P6 ramp: U1-U2 = 10-12 sentences. |
| 1 | extension.writing_task | units[0].blocks[11].writing_task (zh/en) | 写一段话（八到十句） | 写一段话（十到十二句） | P6: the extension paragraph follows the unit ramp, not a shorter one. |
| 2 | text | units[1].blocks[4].paragraphs_zh[2] | 有的人写假新闻，就是要你快一点儿给别人看。 | 有的人写假新闻，就是要你赶快转发给别人。 | C074: calque; Chinese shares with 转发 and needs 赶快, not 快一点儿. |
| 2 | vocabulary.rows | units[1].blocks[3].rows | 43 rows | + 转发 zhuǎnfǎ (L); 赶快 gǎnkuài (L) | Rule 9: the C074 sentence needs both words, so they were taught rather than the sentence simplified. |
| 2 | ex5 (stem 1) | units[1].blocks[6].items[4].stem_zh[0] | 电视上一个节目里有很多＿＿。 | 节目中间常常放很多＿＿，一个只有半分钟。 | C073: 明星 also fitted the old blank; the new stem forces 广告 and no longer needs 秒. |
| 2 | culture | units[1].blocks[5].body_zh / body_en | 238 Han, 3 terms | 244 Han, 6 terms; added 这就是时差。 | P4 terms floor; the new term 时差 is now anchored in the body (F6 parity kept). |
| 2 | culture.terms | units[1].blocks[5].terms | 3 entries | + 除夕 Chúxī; 时差 shíchā; 包饺子 bāo jiǎozi | P4 terms floor; all three occur in the body. |
| 2 | speaking.model | units[1].blocks[8].model (zh/pinyin/en) | 90 Han | 218 Han | P4 speaking floor; extended with a concrete bookshop story that uses the unit language. |
| 2 | review.find_task | units[1].blocks[0].find_task | 哪些字里有“讠”？圈出来。 | 画出王老师说“怎么知道一条新闻是真的”的三句话，再写下来。 | P10/R3 P2(a): radical hunt replaced with evidence-finding in the text. |
| 2 | take_home.listen_speak.d3 | units[1].blocks[10].tracks[0].days[2] | 问家里人：他们小时候在哪儿看新闻？和你一样吗？ | 写三句话：你每天在哪儿看新闻？你的新闻和爷爷那时候有什么不一样？ | P8: no longer needs a Chinese-speaking adult. |
| 2 | take_home.listen_speak.d5 | units[1].blocks[10].tracks[0].days[4] | 用一分钟给家里人说一条今天的新闻…… | ……说给家里的人听，也可以录下来。 | P8: record-yourself route added. |
| 2 | take_home.read_write.d2 | units[1].blocks[10].tracks[1].days[1] | 读课文一遍，把有“讠”的字圈出来。 | 读课文一遍，找出课文里的三个问句，写下来。 | P10/R3 P2(a): radical hunt replaced with question-form work. |
| 2 | take_home.read_write.d5 | units[1].blocks[10].tracks[1].days[4] | （八十到一百个汉字） | （十到十二句） | P6: count stated consistently with exercise 12. |
| 2 | ex1 | units[1].blocks[6].items[0] | no script | script_zh 98 Han + 2 questions + 2 answers | P15. |
| 2 | ex12 | units[1].blocks[6].items[11] | 八十到一百个汉字 | 十到十二句 + matching answer_note | P6. |
| 2 | extension.writing_task | units[1].blocks[11].writing_task (zh/en) | 八到十句 | 十到十二句 | P6. |
| 3 | culture | units[2].blocks[5].body_zh | 195 Han; 三个桶…有的地方也有一个厨余桶 | 261 Han; 三个垃圾桶 + 花园桶里也可放厨余 + 有的地方还有一个专门放玻璃的桶 | C075/D6: Victorian three-bin scheme, food in the garden bin, glass bin stated as some councils only, never as a state requirement; full word 垃圾桶. |
| 3 | culture | units[2].blocks[5].body_en | four bins, glass split off | rewritten sentence-for-sentence to the new Chinese | D6/F6: English now matches the Chinese sentence for sentence. |
| 3 | culture.terms | units[2].blocks[5].terms | 3 entries | + 垃圾桶 lājītǒng; 厨余 chúyú; 玻璃 bōli | P4 terms floor; all three occur in the new body. |
| 3 | speaking.model | units[2].blocks[8].model (zh/pinyin/en) | 我家门口有四个桶 (124 Han) | 三个桶 (166 Han) | C075/D6: the model contradicted the culture card; now both say three bins. Also clears the P4 speaking floor. |
| 3 | extension.reading | units[2].blocks[11].reading.paragraphs_zh[4] | 还有别人也把他看成一个人。 | 还有别人也把他当一个人看。 | C076: 看成 means to mistake for; 当……看 is the intended sense. |
| 3 | review.find_task | units[2].blocks[0].find_task | 哪些字里有“扌”？圈出来。 | 找出用“可是”“所以”各一句，写下来。 | P10/R3 P2(a): replaced with connective work. |
| 3 | take_home.listen_speak.d2 | units[2].blocks[10].tracks[0].days[1] | 问家里人：他们觉得我们社区最大的问题是什么？ | 录一段一分钟的话：说一说你们社区最大的问题，再说一个可以做的办法。 | P8: rewritten as self-contained. |
| 3 | take_home.listen_speak.d5 | units[2].blocks[10].tracks[0].days[4] | 给家里人说一说你的观点…… | ……说给家里的人听，也可以录下来。 | P8: record-yourself route added. |
| 3 | take_home.read_write.d2 | units[2].blocks[10].tracks[1].days[1] | 读课文一遍，把有“扌”的字圈出来。 | 读课文一遍，找出王老师说的两句话，写下来。 | P10/R3 P2(a). |
| 3 | take_home.read_write.d5 (en) | units[2].blocks[10].tracks[1].days[4].task_en | the same length as exercise 12 | … (12 to 14 sentences) | P6. |
| 3 | ex1 | units[2].blocks[6].items[0] | no script | script_zh 101 Han + 2 questions + 2 answers | P15. |
| 3 | ex12 | units[2].blocks[6].items[11] | 一百到一百二十个汉字 | 十二到十四句 + matching answer_note | P6: U3-U5 = 12-14 sentences. |
| 3 | extension.writing_task | units[2].blocks[11].writing_task (zh/en) | 八到十句 | 十二到十四句 | P6. |
| 4 | ex4 | units[3].blocks[6].items[3].stem_zh[1] / answer[1] | 秦朝的第一个皇帝是＿＿。 answer 秦始皇 | 秦始皇是中国第一个皇＿＿。 answer 帝 | C080: the blank now asks for a taught character (帝) instead of a three-character name; the finding suggested 秦朝的第一个皇＿＿叫秦始皇, which repeats the name — this version does not. |
| 4 | ex9 | units[3].blocks[6].items[8].stem_zh | ……明清两朝的皇帝都以此为住处。 | ……明朝和清朝的皇帝都住在这里。 | C077: 以……为…… and 明清两朝 are above band; 明/清/朝 are all in the unit palette. |
| 4 | culture | units[3].blocks[5].body_en | Some are old, some young, some smiling | Some are tall, some short, some with a smile on their face | C079: 个头高/矮 is stature, not age; the English had invented an age contrast. |
| 4 | culture.terms | units[3].blocks[5].terms | 4 entries | + 工匠 gōngjiàng; 世界遗产 shìjiè yíchǎn | P4 terms floor; both occur in the body. |
| 4 | speaking.model | units[3].blocks[8].model (zh/pinyin/en) | 118 Han | 161 Han | P4 speaking floor; the museum visit now carries the paragraph. |
| 4 | review.find_task | units[3].blocks[0].find_task | 哪些字里有“辶”？圈出来。 | 找出写时间先后的三个词（后来、从前、现在），各写一句。 | P10/R3 P2(a): replaced with time-order work. |
| 4 | take_home.listen_speak.d2 | units[3].blocks[10].tracks[0].days[1] | 问家里最年长的人：他们小时候住的地方，现在还在吗？ | 录一段一分钟的话：你家里最老的一件东西是什么？它有多少年了？ | P8: self-contained, and tied to the unit text. |
| 4 | take_home.listen_speak.d5 | units[3].blocks[10].tracks[0].days[4] | 给家里人说一说你要带到班上的那件老东西…… | ……说给家里的人听，也可以录下来。 | P8. |
| 4 | take_home.read_write.d2 | units[3].blocks[10].tracks[1].days[1] | 读课文一遍，把有“辶”的字圈出来。 | 读课文一遍，把课文里的四个朝代按顺序写下来。 | P10/R3 P2(a). |
| 4 | take_home.read_write.d5 (en) | units[3].blocks[10].tracks[1].days[4].task_en | the same length as exercise 12 | … (12 to 14 sentences) | P6. |
| 4 | ex1 | units[3].blocks[6].items[0] | no script | script_zh 107 Han + 2 questions + 2 answers | P15. |
| 4 | ex12 | units[3].blocks[6].items[11] | 一百到一百二十个汉字 | 十二到十四句 + matching answer_note | P6. |
| 4 | extension.writing_task | units[3].blocks[11].writing_task (zh/en) | 八到十句 | 十二到十四句 | P6. |
| 5 | text | units[4].blocks[4].paragraphs_zh[0] | 每小时十五块 | 每小时二十五块 | C084/D5: fifteen dollars is below the lawful minimum for this age group; the ad is a model students are asked to apply for. |
| 5 | ex5 (stem 2) | units[4].blocks[6].items[4].stem_zh[1] | 这份工作的＿＿是每小时十五块。 | ……每小时二十五块。 | C084/D5: the exercise quotes the advertisement. |
| 5 | extension.cards (资) | units[4].blocks[11].cards[3].example_sentence | 这份工作的工资是每小时十五块 (zh/pinyin/en) | ……二十五块 / èrshíwǔ kuài / twenty-five dollars an hour | D5 answer: the third place the wage appears. |
| 5 | text | units[4].blocks[4].paragraphs_zh[4] | 会用中文和英文和客人说话 | 会用中文和英文跟客人说话 | C086: two 和 in one clause is ambiguous; 跟 is the verb for talking with a customer. |
| 5 | culture | units[4].blocks[5].body_zh | 但是不允许女性应考——但是女性不能应考——一千三百年里 | 但是不允许女性应考。一千三百年里 | C083/F5: the clause was printed twice inside empty dashes. |
| 5 | culture.terms | units[4].blocks[5].terms | 4 entries | + 做官 zuò guān; 选拔 xuǎnbá | P4 terms floor; both occur in the body. |
| 5 | ex9 | units[4].blocks[6].items[8].stem_zh | 一个星期六上午三个小时 | 每个星期六上午三个小时 | C085: without 每 it reads as one Saturday, and the key said 一个星期三个小时. |
| 5 | extension.reading | units[4].blocks[11].reading.paragraphs_zh[1] | 不知道没有什么，不问才要出事。 | 不知道没关系，不问才要出事。 | C087: 不知道没有什么 is not a sentence. |
| 5 | vocabulary.rows | units[4].blocks[3].rows | 44 rows | + 没关系 méi guānxi (L) | Rule 9: 没关系 is the correct phrase and was not in the book; teaching it was better than rewriting the line. |
| 5 | review.find_task | units[4].blocks[0].find_task | 哪些字是竹字头？圈出来。 | 找出写简历要写的三样，写下来。 | P10/R3 P2(a). |
| 5 | take_home.listen_speak.d2 | units[4].blocks[10].tracks[0].days[1] | 问家里的大人：他们的第一份工作是什么？那时候几岁？ | 录一段一分钟的话：说一说你想做的第一份工作，和你要会的东西。 | P8. |
| 5 | take_home.listen_speak.d5 | units[4].blocks[10].tracks[0].days[4] | 和家里人做一次面试：他们问三个问题…… | 和同学做一次面试：他问三个问题，你用中文答，录下来听一听。 | P8: the old task needed a Chinese-speaking adult to run the interview. |
| 5 | take_home.read_write.d2 | units[4].blocks[10].tracks[1].days[1] | 读课文一遍，把“竹”字头的字圈出来。 | 读课文一遍，找出明明的三句面试答话，写下最好的一句。 | P10/R3 P2(a). |
| 5 | take_home.read_write.d5 (en) | units[4].blocks[10].tracks[1].days[4].task_en | (no count) | … (12 to 14 sentences) | P6. |
| 5 | ex1 | units[4].blocks[6].items[0] | no script | script_zh 91 Han + 2 questions + 2 answers | P15. |
| 5 | ex12 | units[4].blocks[6].items[11] | 一百五十到一百八十个汉字 | 十二到十四句 + matching answer_note | P6. |
| 5 | extension.writing_task | units[4].blocks[11].writing_task (zh/en) | 八到十句 | 十二到十四句 | P6. |
| 6 | text | units[5].blocks[4].paragraphs_zh[3] | 身份不是一张证书，不需要你去考试、去及格。 | 身份不是一张证书，不需要你去考试，也不需要谁给你打分。 | C088: 去及格 is ungrammatical; this is a model line the students reproduce. |
| 6 | text.after_tasks | units[5].blocks[4].after_tasks[3] | quote of the same sentence | quote updated | C088: the question quotes the sentence in the text. |
| 6 | ex11 | units[5].blocks[6].items[10].stem_en[2] / answer[2] | Identity is not a certificate you have to pass a test for. | Identity is not a certificate: nobody has to examine you or give you a mark. / 身份不是一张证书，不需要你去考试，也不需要谁给你打分。 | C088: the translation item taught the same line. |
| 6 | culture | units[5].blocks[5].body_en | It was another age: they came by plane, not by ship… | They came in a different era: by plane, not by ship… | C089: 来到的年代不同 means the recent arrivals, not a distant age; the old English contradicted 飞机 in its own sentence. |
| 6 | culture.terms | units[5].blocks[5].terms | 4 entries | + 人头税 réntóushuì; 立法 lìfǎ | P4 terms floor; both occur in the body. |
| 6 | recite | units[5].blocks[1] | 回乡偶书 (贺知章) | 九月九日忆山东兄弟 (王维), gloss_signed_off false, new follow_along and appreciation_prompt | LEDGER-0317 remains fix-pending: the swap had never landed, yet i_can and take_home already named the Wang Wei poem, so the unit printed one poem and examined another. |
| 6 | review.find_task | units[5].blocks[0].find_task | 哪些字有“礻”？圈出来。 | 找出用“既……也……”的一句，写下来，再用它写一句你自己的。 | P10/R3 P2(a). |
| 6 | take_home.listen_speak.d2 | units[5].blocks[10].tracks[0].days[1] | 问家里的大人：他们来的第一年，最不习惯的是什么？ | 写三句话：你觉得一个人到了一个新的国家，最不习惯的是什么？ | P8. |
| 6 | take_home.listen_speak.d5 | units[5].blocks[10].tracks[0].days[4] | 问家里的大人：他们的家乡在哪里？让他们说一样…… | 写三句话：你家里的人的家乡在哪里？那里有什么，这里没有？ | P8. |
| 6 | take_home.read_write.d2 | units[5].blocks[10].tracks[1].days[1] | 读课文一遍，把有“礻”的字圈出来。 | 读课文一遍，把华人、华侨、华裔三个词和它们的解释写下来。 | P10/R3 P2(a). |
| 6 | take_home.read_write.d5 (en) | units[5].blocks[10].tracks[1].days[4].task_en | the same length as exercise 12 | … (14 to 16 sentences) | P6. |
| 6 | ex1 | units[5].blocks[6].items[0] | no script | script_zh 103 Han + 2 questions + 2 answers | P15. |
| 6 | ex12 | units[5].blocks[6].items[11] | 一百五十到一百八十个汉字 | 十四到十六句 + matching answer_note | P6: U6-U8 = 14-16 sentences. |
| 6 | extension.writing_task | units[5].blocks[11].writing_task (zh/en) | 八到十句 | 十四到十六句 | P6. |
| 7 | ex9 q4 | units[6].blocks[6].items[8].questions_zh[3] | 明明写得还是不好看，他为什么还每天写？ | “我”写得还是不好看，“我”为什么还每天写？ | C090: the passage is first person and never names 明明 (who is a different character); questions 1-3 already said 我/爷爷. |
| 7 | culture | units[6].blocks[5].body_zh | ……那一笔下去有没有力气。很多年来…… | ……有没有力气。写字用的是毛笔：笔头是软的，用多少力，都在手上。很多年来…… | Rule 9 / P4: the new term 毛笔 needed a sentence to stand on. |
| 7 | culture | units[6].blocks[5].body_en | (no brush sentence) | Characters are written with a brush, 毛笔: the tip is soft… | F6: English matches the new Chinese sentence. |
| 7 | culture.terms | units[6].blocks[5].terms | 5 entries | + 毛笔 máobǐ | P4 terms floor (6). |
| 7 | review.find_task | units[6].blocks[0].find_task | 哪些字有“忄”？圈出来。 | 找出王老师写的那两句话，写下来，画出让你看见东西的那一句。 | P10/R3 P2(a). |
| 7 | take_home.listen_speak.d5 | units[6].blocks[10].tracks[0].days[4] | 问家里的大人：他们会背的诗是哪一首？为什么是那一首？ | 录一段一分钟的话：背一首你会背的诗，再说一说你为什么喜欢它。 | P8. |
| 7 | take_home.read_write.d2 | units[6].blocks[10].tracks[1].days[1] | 读课文一遍，把有“忄”的字圈出来。 | 读课文一遍，找出课文里的一个比喻，写下来。 | P10/R3 P2(a). |
| 7 | take_home.read_write.d5 (en) | units[6].blocks[10].tracks[1].days[4].task_en | the same length as exercise 12 | … (14 to 16 sentences) | P6. |
| 7 | ex1 | units[6].blocks[6].items[0] | no script | script_zh 83 Han + 2 questions + 2 answers | P15. |
| 7 | ex12 | units[6].blocks[6].items[11] | 一百五十到一百八十个汉字 | 十四到十六句 + matching answer_note | P6. |
| 7 | extension.writing_task | units[6].blocks[11].writing_task (zh/en) | 八到十句 | 十四到十六句 | P6. |
| 8 | text | units[7].blocks[4].paragraphs_zh[0] | 王老师说明明去。 | 王老师让明明去。 | C093: 说明明 parses as 说明 + 明明. |
| 8 | text | units[7].blocks[4].paragraphs_zh[0] | 演讲就是把话说给多一点的人听。 | 演讲就是把话说给更多的人听。 | C094: 多一点的人 is not the quantity phrase for more people. |
| 8 | culture | units[7].blocks[5].body_en | The Chinese phrase is 一口气, one breath: a sentence should run through on a single breath, without a break in the middle. | Chinese speakers talk about 气口, the breathing points — the places in a sentence where you stop to take a breath… | C091/D14: the English dropped 气口 and stated the opposite of the Chinese; D14 also fixes the wording to breathing points, not breath gates. |
| 8 | culture.terms | units[7].blocks[5].terms | 4 entries | + 气口 qìkǒu; 叫好 jiàohǎo | C091/D14 (气口 must be glossed) and P4 terms floor; both occur in the body. |
| 8 | review.find_task | units[7].blocks[0].find_task | 哪些字有“口”？圈出来。 | 找出王老师写在纸上的三行，写下来。 | P10/R3 P2(a). |
| 8 | take_home.listen_speak.d5 | units[7].blocks[10].tracks[0].days[4] | 问家里的大人：他们在很多人面前说过话吗？…… | 写三句话：你在很多人面前说过话吗？那一次最难的是什么？下一次你想怎么做？ | P8. |
| 8 | take_home.read_write.d2 | units[7].blocks[10].tracks[1].days[1] | 读课文一遍，把有“口”的字圈出来。 | 读课文一遍，把王老师说的三个办法写下来。 | P10/R3 P2(a). |
| 8 | take_home.read_write.d5 (en) | units[7].blocks[10].tracks[1].days[4].task_en | (no count) | … (14 to 16 sentences) | P6. |
| 8 | ex1 | units[7].blocks[6].items[0] | 听一听，指一指 ……no script | prompt_zh/prompt_en rewritten; script_zh 102 Han; 2 questions; 2 answers | P15. |
| 8 | ex12 | units[7].blocks[6].items[11] | 一百八十到两百二十个汉字 | 十四到十六句 + matching answer_note | P6. |
| 8 | extension.writing_task | units[7].blocks[11].writing_task (zh/en) | 八到十句 | 十四到十六句 | P6. |
| all | generated | front_matter.contents, front_matter.s_support, back_matter.*, units[*].s_support, review.recycle_words | — | regenerated | build_backmatter.py content_b4.json, run last; a second run is byte-identical (md5 58ca7633…). |

## (a) Items I decided not to change, and why

| item | decision |
|---|---|
| C078 (B4U4 true/false key) | Already applied before this pass. The key for 王老师写了四个朝代的名称。 is ✓ and the text names four (秦、汉、唐、明). Verified, not touched. |
| C082 (B4U5 招聘 blank) | Already applied: the stem reads 这家书店在招＿＿周末的店员。 and is keyed 聘. Verified, not touched. |
| C092 (B4U8 garbled question about 心里的东西还下来了) | The string does not exist in the file. Item 9 already reads 后来老师问我：你说得比他多，为什么大家记住的是他的话？我说不出来。 and is answerable. Rewriting correct text would have been a change with no defect behind it. |
| P12 之/译 (U8 text), 落 (U8 reading), 片 (U7 text), 留/考 (U6 text), 管 (U6 item 3 stem), 始 (U5 item 3 stem) | Kept, per the ruling: these are 课文/reading/printed stems, not places the child must write the character. Support verified rather than assumed, per character: 考 留 片 译 通 sit in U1 s_support, 始 in U2, 管 in U3 (also 管理, a U3 row), 之 百 in U4, 落 in U7 (S is cumulative within a band); and 开始 (U5), 留学 and 考试 (U6), 照片 (U7), 之一, 翻译, 降落 and 片 (U8) are vocabulary rows of their own units. No W or R character was added or removed; the only P12 edit was the one place a child had to write a never-taught character (U4 item 4, 始 → 帝, under C080). |
| P10 部首 convention entry | Already deleted (no 部首 entry in front_matter.conventions). Only the two residual task types existed; both are replaced. |
| P13 optional field | No exercise item in B4 carries the field (r5_check passes). front_matter.conventions already describes the two streams (拓展 is "Stream L, and anyone who wants more"; 带回家 spells out Stream S and Stream L). I did not add a further sentence; if John wants the literal line "Stream S may skip L items", it is a one-line addition to the conventions page. |
| P3 text length | Nothing trimmed. Every unit is inside the ceiling; U1 sits exactly on it (550 of 550). |
| C077 margin gloss of 明朝 / 清朝 | The passage fix is in (明清两朝…以此为住处 → 明朝和清朝的皇帝都住在这里), but the margin gloss was not added: the schema has no gloss mechanism for an exercise passage, and 明 / 清 / 朝 are all in the unit palette already (清 is in U4 s_support), so the passage is readable without one. Flagged for John rather than invented. |
| B4U1 item 4 answer_note (未 / 将 both accepted) | Untouched; still correct after the item was left alone. |
| B4U6 item 6 (true/false stem 要去考试、要合格) | Kept. The C088 fault was 去及格 — 及格 is a result, not an activity. 要合格 (must come up to standard) is grammatical, and the item is a false statement the class is asked to reject. |
| B4U2 culture time statement (three hours ahead of China) | Checked and kept: 春晚 is a New Year (summer, AEDT) broadcast, so three hours is right, and the sentence dates nothing. |
| extension.writing_task length | The extension paragraphs asked 八到十句 — below the new U1–U2 ramp. I set them to the unit figure so the book states one number. This goes slightly beyond the letter of P6; flagged for sign-off. |

## (b) New vocabulary rows and culture terms (Rule 9)

No textbook sentence was simplified or dropped to fit a word list; where the correct word was not
taught, the word was added.

**New vocabulary rows (L tier, with pinyin and English)**

| unit | word | pinyin | meaning_en | why |
|---|---|---|---|---|
| B4U2 | 转发 | zhuǎnfǎ | to forward or share something online | C074 needs 转发 (the ruled verb for sharing a post). |
| B4U2 | 赶快 | gǎnkuài | quickly, at once | C074: 快一点儿 cannot modify 给别人看 in that position. |
| B4U5 | 没关系 | méi guānxi | it does not matter; never mind | C087 needs 没关系; the old line was not a sentence and 系 was unlicensed. |

**New culture terms (each printed with pinyin and English, and each used in that unit body)**

| unit | terms added |
|---|---|
| B4U1 | 起名字 qǐ míngzi; 小名 xiǎomíng |
| B4U2 | 除夕 Chúxī; 时差 shíchā; 包饺子 bāo jiǎozi |
| B4U3 | 垃圾桶 lājītǒng; 厨余 chúyú; 玻璃 bōli |
| B4U4 | 工匠 gōngjiàng; 世界遗产 shìjiè yíchǎn |
| B4U5 | 做官 zuò guān; 选拔 xuǎnbá |
| B4U6 | 人头税 réntóushuì; 立法 lìfǎ |
| B4U7 | 毛笔 máobǐ |
| B4U8 | 气口 qìkǒu; 叫好 jiàohǎo |

No culture.glossed entry was added, removed or reworded; the existing gloss lists are unchanged
(U2 keeps 回放/音译/开始/编辑, U3 keeps its waste and bin words, U4 keeps its place names, and so on).
Because a term licenses its own characters, every new term also clears the characters it prints.

## (c) For John to sign off

1. **B4U6 recitation — I did touch recite, against the brief.** The brief said the Wang Wei swap was
   already in; it was not. The block still carried 回乡偶书 (贺知章) while i_can[4] and
   take_home d4 both named 《九月九日忆山东兄弟》 — the unit printed one poem and examined another.
   I applied LEDGER-0317 as ruled: 独在异乡为异客 / 每逢佳节倍思亲 / 遥知兄弟登高处 / 遍插茱萸少一人,
   author 王维, dynasty 唐, a new gloss_en, two new follow_along questions and a new appreciation_prompt
   (the old ones asked about 回乡偶书), with `gloss_signed_off: false`. The English gloss and the
   appreciation prompt are mine and unsigned. If you would rather keep 回乡偶书 at B4U6, the alternative
   is two lines — i_can[4] and take_home d4 — and recite stays as it is; say which and I will swap the
   other way.
2. **New print under Rule 9.** Three L-tier vocabulary rows and sixteen culture terms (section b).
   They are new words on a printed page and need your signature even though the validator is clean.
3. **P12 proposal (as asked, no change made).** If a never-taught character deserves a W slot, 考 is the
   strongest candidate: 考试 / 高考 / 考中 carry B4U5, B4U6 and B4U8, and 考 already appears in the U5
   culture card and the U6 exercise. Next is 片 (名片 / 照片 / 影片 / 一片). I do not think 百 (one
   appearance, in 飞入寻常百姓家) or 通 (supported in U1) earns a slot. Progression and recognise rows
   are untouched.
4. **Pinyin on four speaking models (U1–U4) is hand-authored.** I wrote it in the book style — word-level
   grouping, neutral tones (xǐhuan, biéren, dōngxi), 一/不 sandhi (yí gè, yì běn, bú dà, bú yìdìng) —
   because pinyin_gen.py never overwrites authored pinyin. Your pinyin pass will not touch these four
   blocks unless it is run with --force; either force those blocks or read them. Everything else new
   (culture bodies, prompts, take_home, i_can, find_task) has no pinyin field yet, so your pass fills it.
5. **Two wording decisions I made differently from the findings, both flagged above:** U4 item 4 is
   “秦始皇是中国第一个皇＿＿。” (答案 帝) rather than the suggested “秦朝的第一个皇＿＿叫秦始皇。”, which
   printed the name twice; and U4 item 9 says 明朝和清朝的皇帝都住在这里 without a margin gloss.
6. **U2 item 5 stem** now reads 节目中间常常放很多＿＿，一个只有半分钟。 — a 30-second ad slot. It kills
   the 明星 ambiguity C073 reported, but it is a new sentence and needs a read.

## Checks run

```
python3 build_backmatter.py content_b4.json    # run last, twice; md5 unchanged
python3 validate_governance.py content_b4.json # 0 error(s), 0 warning(s)
python3 r5_check.py 4                          # 0 failure(s)
```

Nothing outside `content_b4.json` was written except this report.