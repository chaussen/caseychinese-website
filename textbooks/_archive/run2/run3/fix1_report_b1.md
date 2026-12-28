# Run 3 · round 1 fixes · Book 1

Fixer: run-3 fix b1 subagent (Opus 5.5), 19 Dec 2026. Copy: `/home/user/run3/fix_b1/textbooks/`. Files changed: `content_b1.json` (210 student/teacher-facing strings, listed in `changed.jsonl`; then the generated blocks via `build_backmatter.py`) and `exercise_design_waivers.json` (one verdict). `support_pinyin.json` did not need regenerating. No item counts, streams, purposes, kinds or open share changed.

## 1. Language reader (A and B)

| Locator | Sev | Outcome |
|---|---|---|
| B1U1 ex 7 prompt_pinyin | A | applied (xuǎn yi xuǎn) |
| B1U1 ex 11 prompt_pinyin | A | applied (Dú kèwén, xuǎn yi xuǎn) |
| B1U2 ex 7 prompt_pinyin | A | applied |
| B1U2 ex 11 prompt_pinyin | A | applied |
| B1U3 ex 11 prompt_pinyin | A | applied |
| B1U4 ex 8 prompt_pinyin | A | applied |
| B1U4 ex 11 prompt_pinyin | A | applied |
| B1U6 ex 7 prompt_pinyin | A | applied |
| B1U7 ex 7 prompt_pinyin | A | applied |
| B1U8 ex 7 prompt_pinyin | A | applied |
| B1U8 ex 13 questions_pinyin[1] | A | applied (guò bu guò) |
| B1U3 ex 6 prompt_pinyin | A | applied (shù) |
| B1U1 ex 8 prompt_zh (写成) | B | applied, pinyin with it |
| B1U2 ex 8 prompt_zh | B | applied, pinyin with it (nǎli too) |
| B1U3 ex 8 prompt_zh | B | applied |
| B1U6 ex 8 prompt_zh | B | applied |
| B1U7 ex 8 prompt_zh | B | applied |
| B1U8 ex 8 prompt_zh | B | applied; prompt_en changed from "say it" to "write them" to match |
| B1U1 ex 8 answer (add note 我是她同学) | B | applied |
| B1U1 ex 12 stem_pinyin[3] | B | applied (zàijiàn) |
| B1U1 ex 16 stem_zh[1] (姓 first) | B | applied |
| B1U2 ex 16 stem_zh / stem_pinyin | B | applied; pinyin written Tā (tā) for 他（她）, the form pinyin_sync expects |
| B1U2 ex 16 answer | B | applied |
| B1U2 ex 18 answer (drop 和我) | B | applied |
| B1U3 ex 3 questions_zh[1] (no 很) | B | applied; answer kept |
| B1U5 ex 16 prompt_zh (不要写) | B | applied (bú yào xiě) |
| B1U6 ex 17 answer (no 一个晚饭) | B | applied |
| B1U7 ex 14 answer[2] (我的书包) | B | applied |

## 2. Design reader (E-B; no E-A was recorded)

| Locator | Outcome |
|---|---|
| B1U1 text after_tasks 3 | applied: 说一说：王老师姓什么？ |
| B1U1 extension after_tasks 2 | applied: 王老师说“同学们好！”，我们说什么？ |
| B1U1 extension writing_task | applied as proposed (写一写你们班) |
| B1U1 activity steps 4 | applied differently: 再问一个同学 (去 is not yet taught in U1, validate_governance closed-vocabulary) |
| B1U1 ex 3 questions_zh | applied: 文文学什么？ / 她学中文。 |
| B1U1 ex 10 stem_zh | applied (你好！我叫小红。我不是老师。老师再见！) |
| B1U1 ex 14 stem_en[3] | applied: Nice to meet you! / 很高兴认识你！ |
| B1U2 text after_tasks 3 + extension after_tasks 3 | applied (明明的弟弟叫什么名字？ / 小红的姐姐叫什么名字？她是不是学生？) |
| B1U2 extension writing_task | applied (one person in the family) |
| B1U2 ex 5 options | applied (妈 姐 奶 妹 among 爸 哥 口 家) |
| B1U2 ex 10 stem_zh[0] | applied (我有爸爸，也有妈妈。) |
| B1U2 ex 17 stem_zh | applied differently: two rows (grandparents incl. 外公/外婆 above; parents and children below), not a three-level tree, because 棵/树/中间 are not yet taught; 家人 kept (must-know, pedagogy M10) |
| B1U3 text after_tasks 3 + activity step 4 | after_task applied (白色的卡片有几张？); activity applied differently: 四个人一起数一数：我们有多少张卡片？ (step 2 already counts red; 放 not yet taught) |
| B1U3 ex 10 stem_zh[0] | applied (六张) |
| B1U4 text after_tasks 3, activity step 4, extension writing | all applied as proposed |
| B1U4 extension after_tasks 1 | applied: 谁天天刷牙？ |
| B1U5 activity steps | applied (movement game; title 学一学动物 / Move Like the Animals); step 4 adds 它爱吃＿＿ so the step meets the activity's own `minimum` |
| B1U5 extension writing_task | applied differently: 选一个动物，兔子、羊、牛都可以 and scaffold 我写的动物是＿＿, because the proposed 一只兔子（或羊、牛）/ 这是一只＿＿ would give 一只牛 (a cow is 一头牛) |
| B1U6 ex 6 stem_zh[2] | applied (小红＿＿牛奶。) |
| B1U6 text after_tasks 3 + extension after_tasks 3 | applied |
| B1U6 extension writing_task | applied; comma in the frame 我家，＿＿会做饭 dropped (我家＿＿会做饭。) |
| B1U7 ex 6 stem_zh | applied |
| B1U7 ex 13 questions_zh (seating) + 课文 after_tasks 3 + extension writing | all applied (你用什么写字？ / 下课了，小红说什么？ / 写一写你的书包) |
| B1U8 ex 13 questions_zh + 课文 after_tasks 3 + activity step 4 | applied (过年的时候，你到谁家去？ / 外面有什么？ / 新年快乐！今年是＿＿年。); activity `minimum` changed to match, since it still required 我今年＿＿岁 |

Readers did not conflict on any wording here; where both touched a line (U1 item 16, U7 item 13 note) both changes are in.

## 3. ED11 fixes (14 fails before, 0 after)

- U1 13 你叫什么名字: 课文 after-task 3 → 王老师姓什么; extension writing → 写一写你们班.
- U2 13 你家有几口人 / 你有没有哥哥、姐姐: 课文 after-task 3, extension after-task 3 and writing replaced (above); take-home read_write day 5 → 读一读：把你写的“我的家”读给家里人听 (builds on item 18 by its title; 八 in 第十八题 is not yet taught in U2).
- U3 3 红色的有几张: item 3 now asks 文文有几张红色的卡片？ (about the listening speaker); the 课文 check keeps its own question.
- U3 13 你喜欢什么颜色: 课文 after-task 3 replaced.
- U4 13 你的手大不大: 课文 after-task 3 and extension writing replaced; activity step 4 (ED12) replaced too.
- U5 13 你属什么: take-home listen_speak day 4 → 说给家里人听，也录下来：“我属＿＿。”说三遍。 (rehearses the answer; asking the family was tried but r5 P8 bars a home task that needs a Chinese answer from the family).
- U6 13 你最爱吃什么: 课文 after-task 3 replaced.
- U8 13 你今年几岁: item 13 question 1 replaced; 课文 after-task 3 replaced.

## 4. Waivers written

- `B1U3|3|13|文文喜欢什么颜色|你喜欢什么颜色` (ED8): intended — item 3 asks what the listening speaker likes (answered from the script), item 13 asks the partner about themselves: input, then output.

No ED10 or ED12 advisory remains.

## 5. C findings

Applied (quick and safe): U1–U8 item 9 抄写 prompt (no comma; kèwén); kèwén in U5–U8 item 11 and U8 item 8 pinyin; U3 item 17 and U4 item 18 → 把……读给大家听; U4 items 17/18 model with 他; U6 item 14 面真好吃！; U8 item 3 给了; U8 item 16 两个人一组，演拜年; U5 item 2/3 script, third 它 dropped; U2 item 13 我没有哥哥，也没有姐姐; háishi in U5/U6/U8 item 13; nǎli in U2 item 8, U6 item 2, U7 items 2 and 16; U7 item 13 note (now about speaking). Design E-C applied: U1 item 7 lines decided by their own sentence (purpose kept FW: choosing 是/不是 in context; FG would clash with item 8 under ED3); U1 item 15 prompt (one sentence per pair); U1 item 13 note accepts 我是澳大利亚人，也是中国人; U1 item 18 labels 我 / 我同学; U1 take-home listen_speak day 5 (老师好、谢谢、再见); U2 item 3 note on the first 还是; U3 extension scaffold 最 → 很 (and 有＿＿个 → 张); U5 item 6 line 3 → 我家有一＿＿狗; U5 课文 after-task 2 → 猫是什么颜色的？; U6 take-home read_write day 3 → 把第十八题写的话读给家里人听; U7 item 13 你家里有没有书桌？ (information gap); U8 take-home read_write day 3 task_en says it prepares the activity.

Logged for John (not changed): U8 item 6 line order (both orders give one blank away; acceptable at B1); U3 take-home listen_speak day 5 你最喜欢什么颜色 (最 registered from U6, pedagogy lane); take-home and other non-exercise pinyin still writes kè wén, shuí, lù xià lái etc. (outside the exercise block; not in the readers' findings); U8 extension writing still asks 你几岁 (not an exact repeat; design did not propose a change); the contract rule in the design reader's book-wide E-C is already in place (ED11/ED12).

## 6. Book-wide (same template, no rise)

Done within units, no count/stream/open-share change: listening scripts grow in U5 (4 sentences, 3 questions, body words recycled), U7 (4 lines, 3 questions) and U8 (4 lines, 3 questions); 用中文怎么说 has a two-clause idea in U7 (上课了，请打开书。) and U8 (妈妈在包饺子，我也在包。); 造句 uses a pair or a pattern in U7 (前面和后面; ……里有……，还有……) and U8 (给……一个……). Needs John: whether to vary the item-1–15 template itself across units (slot order and prompts are identical in all eight units), longer copy passages, and whether U5–U8 should carry fewer 连一连/找一找 items in favour of a read-a-new-passage (UR) item, which changes the template.

## 7. Check results (last line of each, run in this copy)

- `exercise_check.py --book 1`: TOTAL: 0 fail, 0 advisory without a verdict
- `validate_governance.py content_b1.json`: 0 error(s), 0 warning(s)
- `r5_check.py`: 0 failure(s)
- `cfcs_ladder_check.py`: FAIL count: 0
- `pedagogy_check.py`: 0 location(s) for the pedagogy reviewer (12 waived by a reader verdict in pedagogy_waivers.json)
- `r6_structure_check.py`: 0 failure(s), 0 note(s)
- `pinyin_sync.py content_b1.json`: 2064 pairs, 0 sandhi change(s), 0 drifted string(s)
- `build_backmatter.py content_b1.json` twice: second run changed nothing

New pinyin was written by hand in book style (xuǎn yi xuǎn, V不V with bu, 一/不 sandhi, lowercase after a colon).

## 8. For John

- Sign the one new waiver (B1U3 ED8).
- New Chinese in non-exercise blocks (课文 and 拓展 after-tasks, extension writing tasks, activity steps for U1/U3/U4/U5/U8, U5 activity title, take-home tasks) has had no language-reader pass yet; it is in `changed.jsonl`.
- The template question in §6.
