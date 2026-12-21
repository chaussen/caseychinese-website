# Run 5 fix round · Book 3

Workspace `/home/user/run5/fix_b3/textbooks/`. Files changed there: `content_b3.json` and `vcaa/units/b3u01.json` to `b3u08.json`. Nothing else was touched. Build scripts are outside the workspace in `/home/user/run5/scripts_fix_b3/`. `apply_fix.py` holds every edit, keyed by the old item numbers. `stage2.py` renumbers the five reordered units, rebuilds `exercise_path` from the items and the map, and adds the record notes. `install.py` writes the files, and `run_all.sh` runs all three. Changed student-facing strings are in `changed_fix.jsonl` (297 lines; old item numbers are shown where an item moved). Check output is in `fix_checks.txt`.

## Checks (Book 3, in this copy)

| check | result |
|---|---|
| `exercise_check.py --book 3` | 0 fail, 0 advisory |
| `vcaa_check.py 3` | 0 fail, 0 advisory |
| `validate_governance.py content_b3.json` | 0 errors, 0 warnings |
| `r5_check.py` | 0 failures |
| `cfcs_ladder_check.py` | 0 FAIL. B3: 18 items per unit; open share 46% (33% → 39% → 46% → 50%) |
| `pedagogy_check.py` | 0 locations |
| `r6_structure_check.py` | 0 failures |
| `pinyin_sync.py content_b3.json` | 1674 pairs, 0 sandhi changes, 0 drifted |
| `build_backmatter.py` twice | second run changes nothing (same md5) |

## New item numbers in reordered units (important for anyone who cites Book 3 items)

These units were reordered under the stage-order ruling:

| unit | old → new |
|---|---|
| B3U3 | 6 → 7, 7 → 6 |
| B3U4 | 6 → 7, 7 → 6 |
| B3U5 | 11 → 8, 8 → 9, 9 → 10, 10 → 11 |
| B3U7 | 7 → 1, 1 → 2, 2 → 3, 3 → 4, 4 → 5, 8 → 6, 5 → 7, 6 → 8 |
| B3U8 | 7 → 6, 8 → 7, 9 → 8, 6 → 9 |

All references inside each unit were remapped: 第N题, "item N", `follows`, `exercise_map`, `exercise_path`, and other B3 records' "B3Uu item N". The items the Book 4 fix names did not move: B3U3 item 11, B3U5 item 3, B3U6 item 10, and B3U8 items 10, 16 and 17. Not remapped, because they are outside my edit scope: `CFCS_Progression_Spine_B2_B3.md` and the records' historical `text_changes` and `author_changes` logs. Those use spine-step numbers.

## A findings

| # | locator | disposition |
|---|---|---|
| 1 | B3U1 take_home listen_speak day 5 | Fixed: 第三天 → 第四天. |
| 2 | B3U1 item 11 (information gap) | Fixed as wanted: A asks three and B asks three, and each question is answerable from one map. Answer note gives the map split. Two departures: (a) the station is drawn on both maps, because B's supermarket answer needs it; (b) 哪一边 became 东边还是西边 / 左边还是右边, because the ladder check reads two 哪一边 as 一边……一边. |
| 3 | B3U2 item 7 | Fixed as wanted. The card is renamed 饮食报告卡 so that the must-know word 饮食 is still used (pedagogy M10). |
| 4 | B3U5 item 2 | Fixed as wanted: no words printed; write the word heard, then circle the light syllable. |
| 5 | B3U6 item 4 | Fixed as wanted: no words printed; write the English heard, choose 音/意, then check the teacher's characters. |
| 6 | B3U6 item 1 | Fixed as wanted (choose, headings out of order, answers 第N段). One heading, 我的看法, became 我觉得科技怎么样, because ED2 matched item 14's 我的看法 line. |
| 7 | B3U8 item 1 | Fixed as wanted (who did what). Reasons are now asked once, in item 9 (old 6). |
| 8 | B3U5 item 9 (now item 10) | Fixed as wanted: Q1–3 with books closed; Q4 copies the line that shows Lord Ye's fear. |
| 9 | B3U7 item 10 Q1 | Fixed as wanted, with 红笔/蓝笔 for 颜色 and 带 for 吹, because 颜 and 吹 are outside the closed vocabulary. |
| curr. A | AS10 claim (b3u04, b3u05) | Fixed in the records: b3u04 is now AS6–AS9 and b3u05 is AS2 and AS10. Spine §4.3 is not my file: its AS10 row should read "B2U8, B3U5". |

## B findings: design review

| # | locator | disposition |
|---|---|---|
| 1 | B3U1 item 6 prompt | Fixed as wanted. |
| 2 | B3U1 item 5 stem 5 | Fixed (男孩子). |
| 3 | B3U1 item 10 | Fixed as wanted. The English culture question is deleted and the note updated. The prompt's last clause now says "answer her questions". Record n10 elaborations corrected. |
| 4 | B3U1 speaking / item 18 card | Fixed: the card is now 这里有没有学中文的地方？, with matching answer and note, and the record's culminating-task description is updated. |
| 5 | B3U2 item 3 | Fixed (热豆浆). |
| 6 | B3U2 item 6 | Fixed as wanted. |
| 7 | B3U2 item 11 Q4 | Fixed (你吃了肉没有？ / 吃了。). |
| 8 | B3U2 item 14 purpose | Fixed: FG. |
| 9 | B3U2 take-home read-write days 4–5 | Fixed: a two-day diary. |
| 10 | B3U3 speaking model | Fixed (六百七十块), with pinyin and English. |
| 11 | B3U3 take-home read-write day 4 English | Fixed. |
| 12 | B3U4 课文 turn 2 | Fixed: 中国的人口比澳洲多得多, with pinyin. |
| 13 | B3U4 item 7 (now item 6) stems 3 and 5 | Fixed as wanted. |
| 14 | B3U4 item 13 | Fixed: three things printed, `follows` removed, note and record updated. |
| 15 | B3U4 take-home read-write day 5 | Fixed as wanted (a new message). |
| 16 | B3U5 item 3 | Fixed: check in a dictionary. |
| 17 | B3U5 speaking model | Fixed: 对牛弹琴 model. One change from the wanted text: 抬起头来 → 不吃了，转过头来 (抬 has no support reading; r6). **New Chinese for the language review.** |
| 18 | B3U5 take-home read-write day 5 | Fixed: thank-you card. |
| 19 | B3U6 item 5 | Fixed (您的电脑). |
| 20 | B3U6 课文 ¶3 and item 6 | Fixed: the clause 一边看视频，一边学写字 is added, and item 6 practises 一边……一边 instead of ……的时候. 妹妹 → 弟弟 (妹 is outside the closed vocabulary). **Flag for John: one-clause 课文 change.** |
| 21 | B3U6 item 13 purpose | Fixed: WP. |
| 22 | B3U7 item 3 (now item 4) | Fixed as wanted. |
| 23 | B3U7 item 4 (now item 5) | Fixed as wanted (pair the sentences heard; regions afterwards). |
| 24 | B3U7 item 6 (now item 8) | Fixed as wanted: kind write_sentence, three ★ steps rewritten with 把. Record map and builds_on updated. |
| 25 | B3U8 item 6 (now item 9) | Fixed as wanted (中秋 stem, 新年好 stem); the note no longer points forward. |
| 26 | B3U8 课文 Q4 | Fixed as wanted. |
| 27 | B3U8 item 11 | Fixed: 是因为, plus a question back (你家有没有差不多的东西？). |
| 28 | B3U8 item 17 (junction) | Fixed as wanted: write down the exchange where meaning was checked. This is one step below the new B4U1 item 16 (stalls and self-correction). Record map, culminating-task description and the i-can line are updated. The B3U8 record names Book 4 Unit 1 in words (no "B4U1" in `builds_on`, so no V7). |
| 29 | Book 3 stage order | Fixed by the reorders above, plus B3U3 item 2 changed to reading (C finding). The run-length shapes of the purpose stages now all differ. The classic notice → practise → understand → guided → freer order remains only in U1 and U2 (U2 with FG at item 14). U7 opens from the 课文, and U8 puts 是因为 practice after its three readings, as asked. |
| 30 | Book 3 take-home templates | Fixed. Read-write day 1: the old form stays only in U1 and U3. U2 sorts the characters; U4 writes three traditional forms; U5 looks for 纟 at home; U6 types the characters; U7 looks for 氵/冫; U8 looks for 礻/衤 at home. Recite day: each unit now differs (only U1 and U2 keep "with the pinyin three times"). Ask-an-adult HQ day: now only U4 and U8. U2, U6 and U7 became HD (laying the table, interpreting phone prompts, counting own bags at the checkout); U3 and U5 became HS (U5 day 4 follows day 3). |
| 31–36 | records b3u01, b3u02, b3u03, b3u04, b3u06, b3u07 exercise_map | Fixed with the reviewers' replacements. b3u03 n10 keeps VC2LC8C03/e2 (curriculum review) and adds VC2LC6C02/e3 (design review). b3u04 n6 keeps VC2LC6U03/e3, because the item now compares 越……越 with English (curriculum review). |

## B findings: curriculum review (fixin_b3)

| locator | disposition |
|---|---|
| B3U5 item 4 / map n4, n9, n18 | Fixed: item 4 now analyses 画蛇添足 and 守株待兔 as verb + object, in Chinese and English, with the answer note. Maps n4, n9 and n18 are set as wanted. |
| b3u06 culminating-task checklist | Fixed: the component sentence is added. |
| B3U4 item 6 (越……越 vs English) | Fixed, in Chinese and English prompts plus the note. |
| B3U1 map n9 | Fixed. |
| B3U3 map n10 | Fixed (see design #31–36). |
| B3U7 map n2 | Fixed. |
| B3U6 map n7 | Fixed; n15 also drops VC2LC8U02/e5. |
| B3U2 map n6 | Fixed (VC2LC8U02 + VC2LC6U02/e5). |
| B3U8 item 15 | Fixed: it is now a chaired meeting with 是因为 proposals and minutes read back; builds_on names B3U7 items 12 and 16. Stays stream L. |
| builds_on B3U2 n10, B3U5 n10, B3U4 n6 | Fixed as wanted. B3U4 n6's link to B3U3 is now item 7, after the U3 reorder. B2U2 n5 belongs to Book 2. |

## Run-lead rulings

- **Listening must not print what is heard.** Besides the A fixes, B3U8 item 2 (lucky sounds) used to print the five pairs. Now the teacher reads 余/发/到/死/久 in mixed order, and the learner writes which printed character (八/九/四/鱼/倒) sounds like each one.
- **Options must not print in answer order.** Fixed in B3U1 item 5 (options), B3U4 item 4 (options), the B3U5 item 5 word box and the B3U6 item 2 word box.
- **一边……一边**: done (B3U6), flagged for John.
- **Junction**: done on the Book 3 side (B3U8 items 15 and 17).
- **Item counts**: 18 per unit, unchanged.

## C findings

- Taken: B3U1 item 1 note; B3U2 item 1 (多/少/中); B3U3 item 12 (only the first line printed); B3U5 item 6 stems; B3U6 speaking model reasons (足球课改了时间 / 找路, with pinyin); B3U7 item 17 (六年级); B3U7 i-can (now the core 氵/冫 line); B3U3 item 2 read, not heard; b3u06 evidence_for.
- Not taken: 把 in the U2 model and script (allowed from Band 3, so not a defect). Spine §6.2, spine line 477, spine §1.4, spine §4.3 and the pedagogy reviewer's D11 table are outside my edit scope and should be updated by whoever owns them.

## New Chinese for the language review

- The B3U5 speaking model (对牛弹琴).
- The B3U6 ¶3 clause and item 6 stems.
- B3U1 item 11.
- B3U2 item 7.
- B3U7 items 5 and 8 (old 4 and 6).
- B3U8 items 1, 2, 9 (old 6), 11, 15 and 17.
- All take-home days changed in this round.
