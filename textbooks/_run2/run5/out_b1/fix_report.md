# Run 5 fix round · Book 1

Copy: `/home/user/run5/fix_b1/textbooks/`. Edited: `content_b1.json`, `vcaa/units/b1u01–b1u06.json` and `b1u08.json`, `design/book1/illustrations/manifest.json`. Every changed string is in `changed_fix.jsonl` (49 lines). Each changed record has a new `fix5_changes_run5` note. There were no cross-book lines for Book 1 (`fixin_cross.jsonl` is empty), and there was no A finding.

## B findings (all fixed)

| Locator | Disposition |
|---|---|
| B1U2 item 12 (C16: true/false on the 课文 in U1, U2 and U8) | **Fixed.** `true_false` → `draw_label`, with the reviewer's task and key: colour the five people in Mingming's home, star the people the 课文 says are Chinese (爸爸, 爷爷, 奶奶), and link 阿姨 to 妈妈. I shortened the reviewer's prompt_zh to 读《我的家》，在图上涂颜色、画星、连线。 (prompt_zh 读《我的家》，在图上涂一涂、画一画、连一连。 also works, but pinyin_sync wrongly wants the 一 there as yì). The three steps are printed as stem lines with pinyin. The prompt_en is the reviewer's wording. The true/false move is now in two units (U1, U8). New picture `b1_u02_ex12_colour_family` in the manifest: an uncoloured 白描 line drawing of the eight 课文 people in mixed order, so the child can colour it and it does not group the answers. I added it to the manifest only; `prompts.csv` is outside my edit scope and still needs a row for it. Record: step 15 and exercise_map n12 rewritten. |
| B1U1 item 9 (near-duplicate of item 8) | **Fixed.** The prompt is now "trace, then write into sentences", with answer 叫/是/人/再 and the note added. I changed the reviewer's sentences: 我＿明明 / 我＿学生 would have pre-written item 10's 我是学生 and 他叫明明. The item now uses other 课文 lines: 我＿小红。我＿中文老师。我是澳大利亚＿。王老师，＿见！ Record step 13 and n9 updated. |
| B1U1 item 13 (repeated the extension reading 《我们班》) | **Fixed** exactly as wanted. The text now has 喜欢 and 我的中文老师. The questions are 是不是 / 喜欢什么 / 谁的老师. Pinyin regenerated. Record step 15 and n13 updated. |
| B1U4 item 13 (same frame as item 17) | **Fixed** as wanted. It is now the written form of item 12's comparison, with `follows: 12`. Two small changes from the reviewer's text: prompt_zh 照样子，把第十二题比的写下来。 (it names 第十二题), and 同学 is used instead of 同桌. Knock-on: the U4 extension writing_task (你和你的同学，哪里一样？) would now repeat item 13 (run-lead repeat ruling). It is now a response to 《我的弟弟》: 写一写：小明长大了，他是什么样子？ with three scaffold lines. Record steps 15–16 and n13/n14 builds_on updated. |
| B1U8 item 9 line 4 (阿姨回家了 + 再见) | **Fixed:** 吃了年夜饭，阿姨要回家了：“阿姨，＿＿！” (pinyin … āyí yào huí jiā le …). |

## C findings (all taken)

- **B1U5 item 9:** answer[2] is now 小鸟会飞，不会说中文。
- **B1U3 item 7:** the model in the prompt is now 二加一是三.
- **B1U2 item 7:** the prompt now refers to the three printed scenes and says "classmate". prompt_zh 看卡片，演一演 → 演一演 (there are no cards). The note says classmate.
- **B1U2 item 16:** the prompt now ends "How does she finish? (Point to it.)"
- **B1U5 item 11:** 袋鼠很大，跑得很快，不会飞。 The English note says kangaroos hop. The Chinese note gets nothing about hopping, because 跳 has no support reading.
- **B1U2 item 3:** a teacher note says 文文 is not 小红's sister 小文.
- **B1U6 n16 record:** codes are now U04 + C02, elaborations U04/e4 + C02/e2.

## Checks (Book 1, in the copy)

All clean:
- exercise_check --book 1: 0 fail, 0 advisory
- vcaa_check 1: 0/0
- validate_governance: 0 errors
- r5_check: 0
- cfcs_ladder_check: 0 FAIL
- pedagogy_check: 0 locations
- r6_structure_check: 0
- pinyin_sync: 0 sandhi, 0 drift
- build_backmatter: the second run changed nothing

Exercise counts stay at 18 per unit.

## For the lead / John

- `prompts.csv` needs a row for the new picture `b1_u02_ex12_colour_family`; its prompt is in the manifest entry. John also needs to generate this one extra image.
- New Chinese strings for the language review: U2 item 12 (prompt, stems, note), U1 items 9 and 13, U4 item 13 and the U4 extension writing task, U8 item 9 line 4, U5 item 11.
