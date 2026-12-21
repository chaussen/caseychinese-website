# Run 5 confirm round · Book 4

The reader wrote none of this book. Everything was read in /home/user/caseychinese-website/textbooks after the merge: `content_b4.json` and `vcaa/units/b4u01–08.json`. Nothing was edited and no git was run. The findings are in `confirm_b4.jsonl`.

## Checks (read-only, merged repo)
| Check | Result |
|---|---|
| exercise_check.py --book 4 | 0 fail, 0 advisory |
| vcaa_check.py 4 | 0 fail, 0 advisory |
| validate_governance.py content_b4.json | 0 errors, 0 warnings |
| cfcs_ladder_check.py | 0 FAIL (B4 counts 16,16,17,16,16,17,16,17) |
| pedagogy_check.py | 0 locations (10 waived) |
| r6_structure_check.py | 0 failures, 0 notes |
| pinyin_sync.py content_b4.json | 0 drift |

All eight units have different kind sequences. Back matter is current: 血统 and the new 华裔 gloss are in the vocabulary index.

## Lane 1: dispositions in fix_report.md
| Finding | Sev | Verdict |
|---|---|---|
| B4U2 item 15 map (codes/elaborations) | A | **Fixed.** Map and path step 15 now read C02, U01, U1 AoS1 KK5 and KS7, with C02/e2 and U01/e1. The item is a spoken role-play using 您 with a grandparent. C02/e2 covers politeness and assertiveness, and KS7 covers forms of address. Both are met. |
| B4U1 item 16 (self-review one step above B3U8) | B | **Fixed.** The student now transcribes two stalls word for word, repairs each with a move from item 11 or 13, and re-records them. It is one step above the merged B3U8 item 17, which only writes down the checking exchange. The fixer used 说得不顺 instead of 卡住, which is sound because 卡 is not available in B4U1. 拖 is supported in support_pinyin. U01/e6 (recording yourself and reflecting on fluency) and KS5/KS6 are met. |
| b4u01 builds_on n1, n3, n6, CT | B | **Fixed.** Every named Book 2–3 item exists with the move described: B3U6 item 10, B3U8 item 10, B3U5 item 3, B2U7 item 6, B3U3 item 11, and the B3U8 item 16 cue-card conversation. The n16 description of B3U8 item 17 is now stale, because Book 3 rebuilt that item in its own fix (new B finding 1). |
| B4U6 课文 para 3 (华裔) | B | **Fixed.** The paragraph now carries the official definition. The 血统 row (L) and the new 华裔 gloss are sound. Item 1, item 6, the i-can line and after_task 3 all use the same four definitions. |
| B4U6 侨 card | B | **Fixed.** The everyday sense of 老华侨 is named in both zh and en. |
| B4U6 item 14 stems [0], [2] | B | **Fixed.** Item 15's sample evidence is no longer handed over. Both new stems are true to the item 9 texts and both are relevant. The key still alternates strictly (new B finding 2). |
| B4U2 item 10 Q5 | B | **Fixed.** The answer key is correct against the 课文 and the script, so the KS3 claim is now met. The path wording was updated. |
| B4U3 item 16: KS5 removed | B | **Fixed** in both the map and the path. |
| B4U8 item 7: KS1 → KK5 | B | **Fixed** in both the map and the path. |
| C items | C | All were taken and verified: B4U6 item 1, item 6 script, after_task; B4U4 items 6 and 15; B4U7 item 8 e1; B4U1 item 10 Q3; B4U8 items 3 and 8 builds_on. |

## Lane 2: new and changed items
- **B4U1 item 10 Q3.** It now asks for a thinking-aloud line (嗯……我还在想) and a checking line, so it no longer re-asks item 5's turn-handing move. It can be done and marked.
- **B4U1 item 16.** It can be done and marked. The kind label write_sentence is true, since the written output is the product. It is not a repeat of item 13, which corrects given slips, while item 16 repairs the student's own speech.
- **B4U2 item 10 Q5.** It prints no script. The answer key is correct.
- **B4U6 items 1, 6 and 14.** No curriculum wording appears on student pages. Listening item 6 prints only the questions. Item 14 has one weakness: its key alternates (B, finding 2).
- **B4U4 items 6 and 15.** These changes touch the key only. One time phrase in item 6 is clumsy and 访问 is not explained in item 15 (both C).
- **Records.** No codes or curriculum wording leaked into any changed string.

## Open findings
- B1: the b4u01 n16 map and path still describe the old B3U8 item 17.
- B2: the key of B4U6 item 14 alternates. Reorder the stems.
- C: B4U6 item 15's sample evidence copies the letter; the item 6 time phrase in B4U4 is clumsy; 访问 is not explained in B4U4 item 15; the 裔 card's 华裔 gloss is the short one; a cross-book note for Book 3: b3u08 still says B4U1 repeats its listen-back move.

The fixes are complete, so lane 1 is clean. Both open B findings are cheap. Each is a single wording or order change, with the exact text in the jsonl.

**Verdict: NOT YET (0 open A, 2 open B)**
