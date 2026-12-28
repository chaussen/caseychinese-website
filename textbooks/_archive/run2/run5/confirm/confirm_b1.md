# Run 5 confirm · Book 1

Reader: independent; wrote none of this. Read-only. The repo files (`content_b1.json`, `vcaa/units/b1u01–08.json`) are the same as the fix copy (`/home/user/run5/fix_b1/textbooks/`).

## Checks (repo, read-only)

| Check | Result |
|---|---|
| exercise_check.py --book 1 | 0 fail, 0 advisory |
| vcaa_check.py 1 | 0 fail, 0 advisory |
| validate_governance.py content_b1.json | 0 errors, 0 warnings |
| cfcs_ladder_check.py | FAIL count 0 |
| pedagogy_check.py | 0 locations (10 waived) |
| r6_structure_check.py | 0 failures, 0 notes |
| pinyin_sync.py content_b1.json | 2334 pairs, 0 sandhi, 0 drift |

## Lane 1 · the fix report's dispositions

There were no A findings. All five B findings are marked fixed, and no B was answered or left undone.

| Finding | Verdict |
|---|---|
| B1U2 item 12 (C16, true/false on the 课文 in U1, U2 and U8) | **Fixed in content.** It is now `draw_label` (colour the five, star the Chinese, link 阿姨 to 妈妈). The key matches the 课文 (五口人: 爸爸、妈妈、哥哥、弟弟、我; 爸爸、爷爷、奶奶 are 中国人; 阿姨 is 妈妈的同学). True/false is now the move in U1 and U8 only. The shortened prompt_zh is fine. The record (n12, step 15, fix5 note) is updated. **But see the new B below:** as rendered, the item gets an unused drawbox and writing row, and its stems print without pinyin. The new picture is in the manifest only (C, lead action). |
| B1U1 item 9 (near-duplicate of item 8) | **Fixed.** Item 9 is now trace, then write into four 课文 sentences (我叫小红 / 我是中文老师 / 澳大利亚人 / 王老师再见, all lines from the 课文). Using other sentences than the reviewer's is sound: 我是学生 and 他叫明明 are item 10's reorder keys. Small marking note in C. |
| B1U1 item 13 (repeated 《我们班》) | **Fixed as wanted.** It now has 喜欢, 我的中文老师 and the 是不是 question. The questions and keys are right and no longer overlap the extension reading or its after_tasks. |
| B1U4 item 13 (same frame as item 17) | **Fixed.** It is now the written form of item 12, with `follows: 12`. The prompt names 第十二题, and the record's n13/n14 are updated. The knock-on change to the U4 extension writing (now a response to 《我的弟弟》) is sound and is not a repeat of item 13. One sample answer leaves item 12's body parts (C). |
| B1U8 item 9 line 4 (阿姨回家了 + 再见) | **Fixed:** 阿姨要回家了, and the pinyin matches. |
| C findings (U5 i9, U3 i7, U2 i7, U2 i16, U5 i11, U2 i3, U6 n16) | All taken and checked in the book. U3 i7's model 二加一是三 is not one of the five sums. U6 n16 is now C02 with C02/e2. |

## Lane 2 · design and curriculum on the changed items

- **Can it be done and marked as printed?** Yes for every changed item, except the U2 item 12 render problem below.
- **Repeats:** no kind sequence is repeated across the eight units. U2 items 12 and 15 are both `draw_label`, but the moves differ (a 课文 picture worked on vs. drawing your own family). The U2 item 12 colouring move is new to the book; U3 item 11 colours a bar chart.
- **Kind labels:** these are true to what the child does. `draw_label` is the closest kind the schema allows for U2 item 12.
- **Listening:** no listening item changed, apart from a teacher note in U2 item 3.
- **exercise_map:** the claims for U1 n9/n13, U2 n7/n12, U4 n13/n14, U6 n16 and U8 n9 are true to the items. U2 n12 keeps C03/e2 ("responding … with simple words") from the true/false. The content description itself (respond using images) covers the new item, so I raise no finding on it.
- **Student pages:** no VCAA codes or curriculum wording anywhere in content_b1.json.
- **Keys on the page:** none showing. The U4 i13 model line is meant to be copied. U8 i9 has a word bank by design.
- **No Chinese is plainly wrong** in the changed strings.

## Findings (confirm_b1.jsonl)

- **B · B1U2 item 12, rendering.** This is the only `draw_label` in Book 1 with its own picture. render_design.py prints every `draw_label` as a drawbox of at least 45 mm, with the stems inside and no pinyin, and then a row of 田字格. Under the colouring picture that gives an unused frame and writing row, and three Chinese lines without pinyin. The fix report says the stems print with pinyin, which is not true as the renderer stands. Wanted: a draw_label item that has its own picture prints its stems as numbered lines with pinyin and no drawbox or boxes. Then re-render the U2 pages.
- **C · B1U2 item 12 picture.** It is in the manifest only, not in prompts.csv or in any Gemini sheet in sheets.json. The lead needs to add it, and John needs to generate one extra line-art image.
- **C · B1U4 item 13 answer[2]:** 我们的眼睛一样大。 → 我们的脚一样大。 (item 12 compares hair, hands and feet).
- **C · B1U1 item 9 answer_note:** add that each character is used once (我是小红 is also correct, but 叫 can only go in line 1).
- **C · B1U2 item 12 answer_note.en:** "it does not say for the children" → "it says nothing about the children".

Verdict: NOT YET — 0 A open, 1 B open (B1U2 item 12 renders with an unused drawbox and writing row, and its stems print without pinyin; a renderer fix, no content change needed).
