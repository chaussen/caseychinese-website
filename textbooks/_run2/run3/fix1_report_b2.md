# Run 3 · fix B2 · report (19 Dec 2026)

Worked only in `/home/user/run3/fix_b2/textbooks/`; edited `content_b2.json` (exercises, plus take-home day 3 in U6 and U8 and the extension writing task in U4 and U8) and appended one verdict to `exercise_design_waivers.json`. `support_pinyin.json` unchanged (no check asked for it). Every changed string is in `changed.jsonl` (193 lines).

## 1. Language findings (A/B), one line each

- B2U1 item 8 prompt_zh (B) · applied, prompt_en to match.
- B2U1 item 14 stem_zh[3] (B) · applied differently: the design E-A fix replaces item 13 Q3 with 你几点吃晚饭？, so the frame is now 他＿＿点吃晚饭。 and asks only for what the partner said; sample answer drops 她叫小红 as proposed.
- B2U2 item 3 script_zh (A) · applied (他们 in all three lines).
- B2U2 item 6 stem_zh[5th line] (B) · applied: 老师说：“大家一起＿＿一遍。”
- B2U2 item 10 stem_zh (B) · applied differently: 要来一个新同学 as proposed, but 等 is a closed-vocabulary breach in U2 (validate_governance), so 请大家到大门的左边去，带她到教室来; Q2 上课以前，大家要到哪里去？, answer 到大门的左边去。
- B2U2 item 14 answer (B) · applied differently: items 13/14 were rewritten for design E-B; the new sample answer has no bare-verb string.
- B2U3 item 3 script_zh[2] (B) · applied, question 2 to match.
- B2U3 item 5 stem_zh[6] (B) · applied.
- B2U3 item 10 stem_zh (B) · applied (要是……就……; 下午风也很大), answer 3 to match.
- B2U4 item 2 script_zh[4] (B) · applied (明明很会跳高).
- B2U4 item 2 options (B) · applied (打球 → 踢球; design E-C proposed changing the script instead; language reader wins).
- B2U4 item 3 script_zh[2] (B) · applied, question and answer 2 to match.
- B2U4 item 10 stem_zh (B) · applied.
- B2U5 item 10 stem_zh (B) · applied.
- B2U6 item 2 script_zh[4] (A) · applied with the language reader's wording 这两样东西，一共五块。 (design E-B proposed 这些东西一共二十五块).
- B2U6 item 3 script_zh[3] (B) · applied; the line stays last in the lengthened script (see §4).
- B2U6 item 11 answer[4] (B) · applied, answer_note adds 六十元五角.
- B2U6 item 13 prompt_zh (B) · applied.
- B2U6 item 14 prompt_zh (B) · applied.
- B2U6 item 15 answer (B) · applied.

C findings: applied U1 item 14 stem_zh[2], U1 item 10 Q4, item 3 prompt 三句话 in every unit (U6–U8 now 四句话/三个问题), U2 item 8, U3 item 7 (token 要多穿一点), U4 item 7 (我 token; answer_note accepts 星期六早上我… too), U4 item 15, U5 item 6, U5 item 8, U6 item 3 Q2, U7 item 8, U7 item 10 (哪一种), U8 item 8. Not applied: U6 item 10 笔两块一支 (支 is a closed-vocabulary breach in U6); U3 item 10 吃冰 kept as the reader suggested (logged for John).

## 2. Design findings (E-A/E-B), one line each

- B2U1 items 8/13/14 (E-A) · applied as proposed (item 13 Q3 你几点吃晚饭？, item 14 frame and answer to match).
- B2U1 items 9/10 才 (E-B) · applied; item 10 answer_note also loses 才.
- B2U1 item 15 (E-B) · applied (我的星期天, 照第10题的样子, new frames); sample answer written fresh so it does not copy item 10's passage.
- B2U2 items 13/14 (E-B) · applied differently: Q1–Q3 as proposed (你几点到学校？/你和谁一起来学校？/下课的时候，你和谁一起说话？); Q4 is 你在学校最爱做什么？ instead of 你会写几个中文字了？ (几 implies under ten and 多少 is not yet in U2). Also clears both ED11 fails and the ED12.
- B2U2 item 5 stem_zh[2] (E-B) · applied differently: 老＿＿写一遍，我跟着写一遍。 (another 课文 line), because the proposed 王老师说“读一遍” line now serves the language fix in item 6.
- B2U5 item 5 stem_zh[4] (E-B) · applied.
- B2U5 item 15 (E-B) · applied differently: directions from school to home modelled on item 10 (label 从学校到我家), with directions rather than the invitation as the focus so the book does not gain a fifth note-invitation; own sample answer and answer_note.
- B2U6 item 2 script_zh (E-B) · applied with the language reader's wording (see §1).
- B2U6 item 6 stem_zh[3] (E-B) · applied.
- B2U7 items 5/11 (E-B) · applied.
- B2U8 item 5 stem_zh[0] (E-B) · applied differently: 明明＿＿小红矮一点。 (third person, so it does not clash with line 2 我不矮).
- B2U8 item 7 (E-B) · applied; answer_note added because 小红画得比我好 is also right.

E-C: applied U1 item 2/6 give-away (item 6 line changed to ＿＿是十二点，我们吃午饭。), U3 item 13 Q1 (dropped; new Q4 太热的时候，你喝什么？ rather than 你最不爱哪一个季节, which would near-duplicate Q1), U3/U4 item 12 note (all-characters rule dropped), U4 items 7/9, U5 item 6 order, U5 item 3 Q2, U5 item 11, U7 item 13 Q3, U8 item 6, U2 activity overlap (gone with the item 13 change), U6 ED10 (concur, no change). U4 item 2 superseded by the language option change. Book-wide progression partly done (§4). Logged for John: see §6.

## 3. ED11 fixes

- U2 item 13 (你在哪个班？, 你们班有几个同学？ = extension writing task): item 13/14 rewritten (design E-B).
- U3 item 13 (今天天气怎么样？ = take-home): question dropped, new Q4.
- U4 item 13 (你最喜欢什么运动？ = extension writing task): extension writing task rewritten to build on its reading (运动会 / a day of sport with friends); it had repeated the item 13 interview and item 15.
- U5 item 13 (你家的东边有什么？ = take-home; 课文 and take-home also ask it): Q4 → 星期六，你常常去哪里？, item 14 to match.
- U6 item 8 (一共多少钱？ = 课文 question): stem → 你要买两本书，想知道一共要给多少钱。你怎么问？ (also stops printing the answer).
- U6 item 13 (你要买什么？ = take-home and extension writing task): role-play opens with the seller's 你好，你想买什么？ (item 14 frame/answer to match); take-home read-write day 3, which copied the extension writing questions, now reads a receipt at home.
- U8 item 13 (你们一起做什么？ = take-home and extension writing task): extension writing task rewritten to build on 《新同学》; take-home read-write day 3 → 写四行：你和你的好朋友，有什么地方不一样？

## 4. Book-wide progression (within units, no count/stream/open-share change)

- U6, U7, U8 item 3: four sentences, three questions, the third combining two facts (U6 a sum, U7 and U8 a why).
- U8 item 2: longer lines (each still holds one printed word; checked by script for all units).
- U8 item 10: passage longer (about 95 汉字) with a fourth question that combines two facts.
- Not done, needs John: identical prompts of items 1, 2, 9, 11, 13, 14 in all units; UR passages for U6–U7; FC always six lines.

## 5. Waivers written

- `B2U6|13|the activity|太贵了便宜一点好不好` (ED12): intended, item 13 rehearses the bargaining line in pairs and the classroom market uses it whole-class.
- Remaining advisory ED10 `B2U6|7|key|…` already had the lead's verdict. No ED8 advisories remain.

## 6. Check results (last line of each)

- exercise_check --book 2: `Book 2: 0 fail, 2 advisory (0 without a verdict)` / `TOTAL: 0 fail, 0 advisory without a verdict`
- validate_governance content_b2.json: `0 error(s), 0 warning(s)`
- r5_check: `0 failure(s)`
- cfcs_ladder_check: `FAIL count: 0` (B2 open share 33%, 40 of 120)
- pedagogy_check: `0 location(s) for the pedagogy reviewer (12 waived by a reader verdict in pedagogy_waivers.json)`
- r6_structure_check: `0 failure(s), 0 note(s)`
- pinyin_sync content_b2.json: `2104 pairs, 0 sandhi change(s), 0 drifted string(s)`
- build_backmatter content_b2.json twice: second run changed nothing (byte-identical).

## 7. For John / next readers

- New Chinese not yet seen by the language reader: U1 item 15, U2 items 5/10/13/14, U3 item 13 Q4, U4 extension writing task, U5 items 13/14/15, U6 items 3/6/8/13/14 and take-home d3, U7 items 3/5/11/13, U8 items 2/3/5/6/7/10, extension writing task and take-home d3. Worth one re-read.
- Not applied: 笔两块一支 (支 not allowed in U6); 吃冰 kept (Taiwan/southern usage; 冰淇淋 not taught).
- 吧 in item 10 (U3, U5) and item 15 answer (U4) has no 课文 model in B1–B2 (design E-C): pedagogy/language call.
- U4 item 6 tests 才 one unit before its first 课文 use (U4 recognise char): suggest a teacher-edition note.
- WT forms: U3, U4, U7 are invitation notes, U8 a thank-you note; varying one or two would need a new model in item 10.
- Extension writing tasks still overlap item 15 in content (different form) in U2, U6, U7; U1 activity repeats item 13 Q1/Q4 orally; U5 课文 after-task 3, take-home listen-speak day 3 and read-write day 3 all ask what lies around the student's home.
- Same template in all eight units (prompts of items 1, 2, 9, 11, 13, 14 identical); breaking it needs item-shape changes outside this fix.
