# Book 4 · fix round 2 report

Scope: every finding in `confirm1/confirm_b4.md` / `confirm_b4.jsonl` (A 0 · B 8 · C 10). Workspace `work_b4/textbooks` only; renderer not edited. Changed strings: `changed_fix2.jsonl` (32 rows). Pre-round copy of the book: `out_b4/content_b4.before_fix2.json`.

## B findings (all fixed)

| ID | Locator | Disposition |
|---|---|---|
| B1 | B4U1 item 3 prompt_zh/en | Fixed with the reader's wording: 这些词在课文或者第7题的短文里都能找到。… (checked: 希望 is in the item 7 passage, the other five in the 课文). |
| B2 | B4U4 item 4 stem 1 | Fixed: 你以前去＿＿西安吗？——去年夏天去的。 The reply no longer prints 过; 过 is still the only word in the box that fits. |
| B3 | B4U5 item 3; B4U6 item 2 | Fixed with the new renderer flag: `"answer_lang": "en"` on both, so they print ruled English lines. Scanned the whole book: these are the only two items that keep Chinese prompts/stems with English answers (all other English-answer items already use `questions_en`; translate items are spoken). |
| B4 | listen_answer with questions_zh (U2 i1, U4 i10, U6 i3, U7 i1) | Fixed by the run lead's renderer change: open listen_answer questions now print character boxes sized from each answer (U4 i10 Q5 gets boxes for its text message). All four are answered in Chinese, so no `answer_lang` needed. No content change. |
| B5 | B4U6 item 10; B4U8 item 7 kinds | Relabelled. U6 i10 → `speak` (ME, 听说; spoken explanation checked by the partner). U8 i7 → `write_sentence`, skill 读写 (ME). Because write_sentence prints one box row per stem, U8 i7 now has one stem (我选的词：＿＿＿＿　我要说的两句话：) and one sample answer; the other two samples (面子, 拜年) moved into answer_note. Records b4u06/b4u08 exercise_path kinds updated. Counting rows after relabel: ladder open share 52% (53 of 102), FAIL 0; exercise_check (ED6, ED13) 0 fail. U8 keeps four 听说 items (1, 9, 10, 11). No counting row fails. |
| B6 | B4U6 items 11–12 | Fixed as wanted: item 11 answer[4] 要给读者解释的一个词：根（第10题已经写好）; item 12 stem_zh[3] 一个“你知道吗？”：用第10题写好的那一段（小名或者根）; model's 华裔 sentence replaced by the item 10 根 box. Model now 293 Han characters (250–300). Record b4u06 culminating_task description updated (小名 or 根, from item 10). |
| B7 | records builds_on | Fixed: b4u03 n1 → B4U1 item 2; b4u03 n5 → B4U2 item 4 (precise English, and 赶快); b4u04 n4 → B4U1 items 9 and 10 (打算); b4u08 n12 → B4U7 item 9. |
| B8 | B4U5 culture body_zh | Fixed with the reader's wording: 但是那个时候，女性不允许应考，整整一千多年里，没有一个女性参加过。考第一名的人叫“状元”。 Matches LEDGER-0189 and body_en. |

## C findings

| Locator | Disposition |
|---|---|
| U1 i5 answer[3] | Taken: 难道我们不想走一条自己喜欢的路吗？ |
| U3 i12 questions_zh[2] | Taken: D 段用了哪些话，… |
| U5 i12 / i13 dates | Taken: email 十二月二十八日; journal 一月九日　星期六. |
| U5 i4 answer | Taken: adds 地点还是在书店二楼 (place set in item 2's dialogue). |
| U7 i9 model vs i11 review | Taken: model is now a 山水画 photo and 留白 (ties to the U7 culture block); 感动 kept in the model so the must-know word stays practised (pedagogy M10). build_backmatter added 画家 to the U7 review recycle list (generated). |
| U2 take-home day 5 vs extension writing | Taken: extension now 说一说你家里人看的东西和你看的有什么不一样，你怎么看。 New en and scaffold. |
| U6 extension writing_task | Taken: adds 如果你们家没有这样的东西，可以写一个朋友家的，或者写你们家自己的一个习惯。 (+ en). |
| U8 take-home LS day 3 | Taken: 在提纲上记下：比三分钟多了还是少了，多（少）了多少。 |
| U8 extension after_tasks[2] | Taken: “我”为什么不但不难过，心里的石头反而落了地？ |
| Records b4u04 n10, b4u08 n13 elaborations | Taken: n10 claims VC2LC10U01/e8 only (with a note that 出来/走过去 are heard, not produced); n13 claims VC2LC10C05/e4 only. |

## Other brief items
- Illustrations manifest `design/book4/illustrations/manifest.json`: 34 entries, none anchored to an exercise item (opener, text, culture, recite, extension, cover only). Nothing stale; unchanged.
- 有 stroke-order note: Book 1 only; not in Book 4.
- Records: author_changes in b4u03, b4u04, b4u06, b4u07, b4u08 note this round.

## Checks (work_b4/textbooks)
| Check | Result |
|---|---|
| exercise_check.py --book 4 | 0 fail, 0 advisory |
| vcaa_check.py 4 | 0 fail, 0 advisory |
| validate_governance.py content_b4.json | 0 errors, 0 warnings |
| r5_check.py | 0 failures |
| cfcs_ladder_check.py | FAIL count 0 (B4 12,12,13,13,13,13,13,13; open share 52%) |
| pedagogy_check.py | 0 locations (12 waived) |
| r6_structure_check.py | 0 failures, 0 notes |
| pinyin_sync.py content_b4.json | 1958 pairs, 0 changes, 0 drift |
| build_backmatter.py ×2 | second run changed nothing (md5 identical) |

## For John (unchanged)
Acknowledgement wording (U4 item 13, U8 item 6) and the 华侨 sentence in the U6 课文 still wait for his confirmation.
