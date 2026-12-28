# Brief: series pass (round 10)
Read `/home/user/work/AUTHOR_BRIEF.md` (rules, item fields, patch format; all still hold) and the digests of your units (fresh). Write one patch a unit, `/home/user/work/patches/ser_bNuM.json` (indices and item numbers of the CURRENT digest), `try` them together until every check is clean for your units, and read the changed parts in `tried_*.json`. Repository READ ONLY, no `mcp__hearthbot__` tool, no other agents, no installs, no git. Two whole-series faults are being cured:

**A. Characters the plan missed.** The recognise schedule has 31 dated additions (marked in your digests as recognise characters of the unit). Each needs in its unit: a word row (exists sometimes), a natural sentence (课文 or 拓展阅读 if it goes in well, else culture / example / speaking), and real work in at least one exercise (in the content, used to get an answer, not only in the instruction), and to be met twice outside the lists. Prefer to work it into existing lines and items by small changes. No stuffing.
**B. What the reader of all 32 units found**, listed per unit below. The proposals are proposals: write the best line, keep lengths (课文 B1 120–176, B2 180–264, B3 280–385, B4 400–550), and change pinyin, English, questions, answers, notes, speaking model and take-home with the text.

General decisions (all units): the culture section is called 文化角 when a prompt or note names it (not 文化园地, 文化小知识, 文化短文); radicals are named as in `textbooks/radical_names.json` (走之底, 三点水, 竖心旁, 禾木旁, 绞丝旁, 言字旁, 提手旁, 衣字旁), never by a bare glyph + 旁; 五月五日 is wǔyuè wǔrì. 小文 is a girl, 明明's and 小红's classmate since Book 2. 文文 is a classmate in Melbourne. 明明: older brother, younger brother; father's parents now live in China, mother's parents (外公外婆) in Melbourne. 小红 lives with her father's parents (爷爷奶奶) in Melbourne; her mother's mother lives elsewhere in Melbourne.

Core sentences (Books 3 and 4): most 核心句型 of these books are in neither the 课文 nor an exercise. For each unit: every core sentence must be a pattern that stands in the unit's 课文 (or 拓展阅读) and is used by the student in at least one exercise. Keep the unit's best advanced pattern, put it once into the 课文 naturally and once into an existing exercise; replace a core sentence that has no life in the unit by a good line that is already in the 课文 and practised. Keep their number, `pattern_note_en` and shape. An exercise may use a pattern only if a 课文 up to that unit has it (cfcs_ladder_check).

## Per unit
B1U1: ex5 needs three scripts read by a five-year-old: make it a task done with the teacher reading. ex10: 再完整抄写一遍 → 再读一读 (not four copied sentences in the first unit).
B1U2: 小红's older sister 小文 → 大红 (ex16, 姐 card, wherever). ex5: the teacher reads the English.
B1U8: additions 闹 (热闹) and 挂 (挂红灯笼). ex17: 听老师读，再排一排.
B2U1: addition 刻 (一刻钟 / 三点一刻). ex14: the girl who walks half an hour is 文文, not 小红 (小红 lives ten minutes from school, U5), all places.
B2U2: addition 迎 (欢迎).
B2U3: addition 刚 (刚下过雨 / 刚才). The 课文 need not open with 我叫明明.
B2U4: addition 练 (练习 / 练跑步). The 课文 need not open with 我叫明明.
B2U5: addition 靠 (row exists; use it in an exercise answer).
B2U6: addition 具 (玩具).
B2U7: addition 初 (初一, 初五, 五月初五).
B2U8: additions 介 绍 (介绍, fits the unit). 小明 in ex2 is 明明's little brother's name: another name. 课文 你坐在我的左边 → 后面 (as in U2 and Book 1). Activity: 属狗 → 属猪; ex12: 去购物中心买衣服 (characters of earlier units return).
B3U1: additions 排 (排队) and 互 (互相), rows exist. ex17: 外面又打雷又下大雨.
B3U2: addition 颗 (一颗草莓). 课文: 因为……所以…… once (因为零食里油、糖和盐都很多……所以对身体不好); 明明 played a lot of sport in Book 2: 以前常常打球，最近不太运动了. Core sentences 应该 and 坚持 have no life in the unit. ex3: 小星/other people outside Melbourne must not be classmates' names (文文 in 新加坡 → another name).
B3U3: additions 忘 (难忘 row exists; 别忘了……) and 换 (换车／换乘). ex11: 刮大风的时候. Text: 广州、西安我都还没去过 sits badly with 明明's family from 广东: another city that keeps 州.
B3U4: additions 正 (正好) and 堂 (食堂). Text: 但是 once (Book 3 has 可是 100 times and 但是 never). Core sentence 除了……以外 is used nowhere. 小红 was born in Beijing and must not sound as if she had never heard that it is the capital.
B3U5: addition 男 (男孩). Core 虽然……可是…… is used nowhere.
B3U6: addition 另 (另一个／另一边). ex12: 小红 要去奶奶家 → 外婆家. ex15: 打篮球.
B3U7: additions 组 (分组／一组) and 敬 (尊敬的). Text: 但是 once. Core sentence 用……代替……: in the 课文 too.
B3U8: addition 旧 (旧的一年 / 旧春联). ex13: 奶奶胃不好，菜里的油和盐要少. ex9: 小文 is 她. Check that 明明's brothers agree everywhere.
B4U1: additions 束 (结束) and 级 (年级). ex18: 150–180 characters, with 为什么选这个目标 and 没做到怎么办, new sample; 拓展阅读 and ex12 tell Ms Wang's story twice: give ex12 a different passage (another adult with a different path, for example 高老师 or 李小姐's friend; keep the item's kind, questions about it and answers rewritten). 不是A而是B stands five times in this unit: at most two. 难道 is asked for in ex9–11 but in no 课文: put one natural 难道 question into the 课文. 李文 (Book 3's pen friend in Beijing) is here a Melbourne classmate: rename 李天.
B4U2: additions 费 (免费／费时间) and 原 (原因／原来). Text and ex3: 上网搜 (character of B3U6 returns).
B4U3: addition 规 (规则). 课文: 王老师 says 一方面……另一方面……; an exercise makes students use it (ex7 is a good place) and one NEW listening item is added. Speaking model: the unit's own topic (food bank, why some people cannot eat their fill), not the bins again: about 160 characters, with 一方面……另一方面…… . The unit repeats Book 3 Unit 7 (litter): move what you can of the school notice chain (ex9, 10, 12–14, 16, 19) from litter to a school food collection for the food bank, keeping the kinds, skills and text types; if a part works only with litter, leave it and say so. 李文 → 李天.
B4U4: no addition. Core 仍然 has no life in the unit.
B4U5: must-know 练习 comes back (add it; keep 合作 as well if the checks allow 19, otherwise 练习 replaces 合作), and is used in the unit. Core 既能……又能 and 不管……都: into the 课文 and an exercise. ex19: 150–180 characters, new sample. ex8: the 17- and 14-year-olds need new names (大卫 and 安娜 are 小红's age).
B4U6: addition 族 (民族); must-know 民族 comes back (keep 语言 if 19 are allowed). 小红 came to Australia at two, not seven (text, ex17 and note). 明明: 我爷爷奶奶从广东来 (text, ex1). 李文 → 李天. One NEW listening item.
B4U7: additions 叶 (树叶／叶子) and 部 (一部作品／一部电影). Core 虽然……却…… into the 课文 and ex16. One NEW listening item, with one sentence that practises 被 if natural.
B4U8: must-know 结束 comes back (keep 解释 if 19 are allowed). 总的来说 into the 课文 and an exercise; 由此可见 is suggested in ex20 but taught in no 课文: replace it. ex9: 小文的哥哥 → 表哥. ex7: name some examples in the question (兵马俑、孔子的一句话、唐人街的老牌子).

Final message: per unit what you changed (one line each), for each added character its word, its sentence and its exercise, what did not work out, and faults seen elsewhere.
