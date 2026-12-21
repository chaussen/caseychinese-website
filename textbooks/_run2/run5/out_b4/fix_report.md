# Run 5 fix round · Book 4

Worked only in /home/user/run5/fix_b4/textbooks/. Changed: `content_b4.json`, records `vcaa/units/b4u01, 02, 03, 06, 07, 08.json`. Generated file also refreshed: `support_pinyin.json` (two new supported characters, 血 xuè and 拖 tuō; rerun `pinyin_gen.py --support content_b*.json` at merge). No git, no ledger, no progression file.

## A
| Locator | Disposition |
|---|---|
| B4U2 item 15 · b4u02 exercise_map n15 | Fixed as wanted: codes VC2LC10C02, VC2LC10U01, VCE U1 AOS1 KK5, VCE U1 AOS1 KS7; elaborations VC2LC10C02/e2, VC2LC10U01/e1; exercise_path step 15 codes matched. |

## B
| Locator | Disposition |
|---|---|
| B4U1 item 16 | Rebuilt one step above B3U8 item 17. prompt_en word for word as wanted; prompt_zh to match; stem_zh uses 我说得不顺的地方：……　我可以说：…… (the wanted 卡住 breaks the closed vocabulary, 卡 is not available in B4U1); new sample answers and answer_note (stall transcribed, repaired with an item 11 or 13 move, re-recorded). |
| b4u01 builds_on n1, n3, n6, culminating_task | Fixed with the wanted text; same text in exercise_path steps 1, 3, 6. n16 now names B3U8 item 17; culminating_task description updated for the new self-review. Note: if the Book 3 fixer renumbers B3U8 items 10, 16 or 17, these references need the new numbers. |
| B4U6 课文 paragraph 3 (华裔) | Fixed as wanted: “华裔”是有中国血统、国籍不是中国的人。 To keep the official wording, a vocabulary row 血统 xuètǒng “descent, ancestry” (tier L) was added (血 is not otherwise available in B4U6). 华裔 gloss now “of Chinese descent, with a non-Chinese nationality”. Flag for John with the 华侨 ruling. |
| B4U6 侨 card | Fixed as wanted: sentence on everyday 老华侨 appended to etymology zh and en. |
| B4U6 item 14 stem_zh[0], [2] | Fixed as wanted; answers unchanged. |
| B4U2 item 10 | Q5 and its answer printed as wanted; answer_note updated for Q5. KS3 claim kept and now met; exercise_path step 10 wording updated. |
| B4U3 item 16 · record | KS5 removed (map and path). |
| B4U8 item 7 · record | KS1 → KK5 (map and path). |

## C (all taken)
- B4U6 item 1 Q2, answer and note; 课文 after_task 3: four terms named (外籍华人 added); key's 华裔 example fits the official sense.
- B4U6 item 6 script_zh[5]: 是澳大利亚国籍 added.
- B4U4 item 6 answer: 1855 and £10 poll tax in the model retelling; note lists 十英镑.
- B4U4 item 15 answer_note: 尝/试/努力 and 签名/信号 explained (zh and en).
- B4U7 item 8 record: C03/e9 → C03/e1.
- B4U1 item 10 Q3: now a thinking-aloud line and a checking line (answer updated); exercise_path step 10 updated.
- B4U8 items 3 and 8 builds_on: both already name B4U1 item 7 and B4U6 item 14; no change needed.

## Checks (fix_b4 copy)
exercise_check --book 4: 0 fail, 0 advisory · vcaa_check 4: 0 fail · validate_governance content_b4.json: 0 errors (it also reported s_support/appendix stale on arrival in U1–U3, U5; build_backmatter regenerated them) · r5_check: 0 · cfcs_ladder_check: 0 FAIL (counts 16,16,17,16,16,17,16,17) · pedagogy_check: 0 · r6_structure_check: 0 (after support_pinyin refresh) · pinyin_sync: 0 drift · build_backmatter twice: second run identical.

Student-facing changes: 32 strings in `changed_fix.jsonl`.
