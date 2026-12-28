# Book 1, run 4 · exercise-design and pedagogy review

Reviewer: independent reader (Opus subagent), 20 December 2026. I did not write Book 1. Read under `CFCS_Exercise_Design_Reviewer.md` (ED3 and ED4 retired in run 4; ED13 in force) and `CFCS_Pedagogy_Reviewer.md`, with `CFCS_John_Observations.md` (O1–O18), `john_wording_rulings.md`, the spine and the author report. Files read: `/home/user/run4/work_b1/textbooks/content_b1.json` (all blocks of all eight units) and `vcaa/units/b1u01–08.json` (`exercise_map` against `vcaa/vc2_elaborations.json`). Nothing was edited. Findings, one per line with locator, current and wanted text: `design_b1.jsonl`.

**Verdict: not yet PASS.** The checkers are clean, but there are 7 A, 24 B and 12 C findings. The A findings are three exercise defects (one listening item that can be answered by reading, one answer key that contradicts the 课文, one repeat across blocks) and four record claims the items do not meet. All of them are small field patches.

## 1. Machine checks (run in `/home/user/run4/work_b1/textbooks`)

| Check | Output |
|---|---|
| `python3 exercise_check.py --book 1` | `Book 1: 0 fail, 0 advisory (0 without a verdict)` |
| `python3 vcaa_check.py 1` | `0 fail, 0 advisory` (no codes or curriculum wording in the student book; confirmed by reading) |
| `python3 pedagogy_check.py` | `0 location(s) … (12 waived by a reader verdict)` |

A clean ED run does not mean no repeats. ED11 compares near-identical strings, so it missed 谁天天刷牙？ (B1U4 item 6 against the 拓展阅读 question). It also cannot see repeats of a *task* in other words: the same 女 search in the review and in item 3, the same name exchange in item 10 and in the activity. ED13 compares whole kind sequences only, so it passes U4 and U7 even though their last six items are the same six moves (§4).

## 2. What is good

- The 18-item template has gone. Each unit now builds towards its own culminating task, and `follows` and 第N题 are used honestly: name card → greeting circle, survey → tally → report, drawing → sentences → information gap, model card → own card → 拜年.
- The tasks come from the F–2 elaborations and suit young children: sign numbers with one hand, Simon says (老师说), make 大 and 小 with the body, animal sounds, 妈/马, chopsticks and ⺮, 福倒了/福到了, a class colour graph.
- The writing climbs as the spine sets out: trace (U1), copy and change (U2–U4), three or four modelled sentences (U5 riddle, U6 order, U7 plan, U8 card). Nothing asks a child for free writing.
- The new texts give Book 1 real variety of text type: two family texts, a menu, a diary and a card.
- Book 1 gets harder from U1 to U8. Speaking moves from a one-line greeting, to a report on a survey, to a two-way information gap, to a role-play with refusal and thanks. Reading moves from 对/不对 to two texts in one table, then scanning a menu and ordering the events of a diary. U8's culminating task is lighter than U6's or U7's, which is reasonable for a festival unit that closes the book.

## 3. Unit by unit (teacher planning the lesson)

**U1 你好.** The opening listening items, the name card and the greeting circle work well. Item 2 is not a tone task as printed: the child circles one of eight different syllables, which are printed in script order with tone-marked Pinyin. Circle the tone mark instead; that is what the record's U01/e5 says (B). The activity repeats item 10's name exchange (B). The read-write week writes 我叫…… on three days, and day 3 is a second copy of item 11. Listen-speak day 4 says different things in Chinese and English (B).

**U2 我的家.** This is the strongest unit: the two-text table, the interview drawn by the partner, then the labelled family drawing → sentences → show and tell. Item 2 can be answered by reading, because the neutral tone shows as a missing tone mark in the printed Pinyin options (A). The review block and item 3 both search for 女 (B). Item 7 re-asks two facts item 5 has just set (B).

**U3 数字与颜色.** The sequence is good: sign the numbers, read them on cards, colour sounds by ear, trace, the bar chart from the 课文, the culture lines, a survey, a tally and the report. In item 3 the Chinese and English questions ask different things, and the key wants a Pinyin analysis in Chinese from a six-year-old (B). Item 5 puts two grammar points in one item, solvable by elimination (C).

**U4 我的身体.** The work on pictographs, 目→眼睛 and 很长 without 是 is well judged. Item 6 brings the extension text into the core and repeats its questions (A). The same monster (three eyes, two big ears, long red hair) appears in the activity, the speaking model and item 10's model line, so the information gap in item 11 loses its gap (B).

**U5 动物朋友.** Animal sounds, 犭, the old drawings, 妈/马, 会/不会 and 谁爱谁 are all good. Item 5's key, 一条虫子, contradicts the 课文's 一只小虫子 (A). The zodiac order that item 9 asks children to hear is printed in the culture box (B). The riddle task has a zodiac line tacked on (B). The sample riddle is the speaking model word for word (C).

**U6 好吃的.** The polite formulas → menu → written order → café sequence is a real progression. The menu prints as one run-on line (B). The role-play asks for a loan-word order that is not on the menu (B). The chopstick relay practises numbers rather than this unit's language (acceptable as culture).

**U7 我的教室.** 黑板在前面 / 门在后面 is asked or modelled four times (items 4, 6 and 10, and the speaking model), and item 10's sample answers copy the 课文 although the item is meant to describe the child's own drawing (B). Item 11 says it uses item 10's sentences but prints different ones (B). Starting a lesson is acted three times: item 7, the activity and take-home day 5 (B). The 拓展阅读 copies 课文 paragraph 3 and its question (B).

**U8 春节.** The diary order, the card model → own card → 拜年 is a good build. Item 2 (match photos to places) cannot be worked out as printed (B). The model has the child say 谢谢您 while *giving* a card (B). The extension writing re-asks items 5 and 8 (B). The take-home week copies B1U3 and B1U5 homework (red things, zodiac questions, zodiac list) without saying so (B).

## 4. Does it still feel like a template?

Yes, in the second half of most units. The kinds differ, but the moves are the same: read the 课文 and answer → say a culture-box line in English → ask a partner → draw and label → copy-and-change sentences → speak. U4 items 6–11 and U7 items 6–11 have the identical kind sequence, and U2 ends with the same draw → write → speak chain. Six units have a "read the culture box lines, say them in English" item at position 7–9. The culminating items also gather coverage add-ons that are not part of the task: U5's zodiac line, U7's "say how you wrote a label", U3's sound-alike colour game. Both points are B, but given O17 ("standardized templates are NOT applicable any more"), I would fix them before John reads the book. The jsonl gives concrete changes for U7, U4 and the add-ons.

## 5. Listening items: really listening?

| Item | Verdict |
|---|---|
| U1-1, U2-1, U3-1, U3-3, U4-1, U5-1, U5-4, U6-1, U7-1, U8-1 | Real listening. Some print the options in script order (C). |
| U1-2 | Listening happens (tone arms), but the printed circle task does not test tone (B). |
| U2-2 | Can be answered by reading the Pinyin options (A). |
| U5-9 | The order is printed in the culture box, and the story is told in English (B). |
| U6-2 | Real listening, but the Pinyin options are in script order (C). |
| U8-3 | A demonstration of a homophone rather than a test, which is fine. The identical Pinyin printed in the prompt gives the answer away, but that is the point being taught. |

## 6. Answers checkable?

Closed items have keys and are markable, except two. U5 item 5 has a key that contradicts the text (A). U8 item 2 has no basis the child can use (B). Open items carry sample answers and checklists. U1 item 4's options (汉字 / 拼音 / 英文) cannot be read by a five-year-old in week 1, so they need icons (C).

## 7. Records: does each item do what its `exercise_map` claims?

I read each entry against the content description and the elaboration wording in `vcaa/vc2_elaborations.json`. Most claims hold, and several are exact: C02/e4 for the class graph, C04/e2 for the café, U03/e4 for 筷 and bamboo, U04/e7 for 我爱妈妈/妈妈爱我, U04/e9 for 我今年八岁了, C03/e5 for ordering cards from a story.

The content description is not met (A):

| Record | Item | Claimed but not done |
|---|---|---|
| b1u01 | 4 | U06 |
| b1u02 | 4 | C05 and C05/e1 on a match item |
| b1u03 | 2 | C01/e6; that elaboration is the activity 数字排队 |
| b1u08 | 4 | Map copied from item 3: E04/e6 and U01/e4 on the 火 item |

The elaboration is not met (B):

| Record | Item | Problem |
|---|---|---|
| b1u08 | 8 | Copied from item 9: U05/e9 and U05/e3 |
| b1u05 | 12 | E04/e5 (acting the zodiac legend) is item 9 and the activity, not the riddle. Spine §3.1's "E04 assessed in U5" rests on this entry. |
| b1u03 | 4 | U03/e3 (plasticine, sandpit) on a tracing item |
| b1u01 | 2 | U01/e5 is not met as printed (see §3) |

Six further loose elaboration citations are listed as C. In each, the content description is met but the elaboration describes another activity, usually the unit's activity block, which has no map of its own.

## 8. Item count: 11–12 against the 18 target (J3)

Book 1 does not need 18 items a unit. Padding to 18 would bring back the 18-item template John objected to; the old U4 and U7 had the same 18 kinds. 11–12 large, playful items fill four to six printed pages for this age. The ladder's 18 and validate_governance's floor of 12 are template-era numbers, and I agree with the author that the floor should return to 10.

But three gaps are real, and closing them would genuinely help:

1. **In-class character writing.** Only U1 (item 6), U3 (item 4) and U7 (item 5) have a class item where the unit's characters are written in stroke order. U5, U6 and U8 hold the hardest characters in the book (鸟 鱼 喝 菜 龙 春), and their writing is left to take-home day 1, done without a Chinese-speaking adult. Add a 田字格 item in U5, U6 and U8. The old book had WC and WP in every unit; run 4 dropped them without putting stroke-order practice anywhere else.
2. **Listening to a connected message.** Every listening item is word-level, apart from one story told largely in English. By U4–U8 children can hear two or three sentences and show understanding with pictures (C03/e3, e7). Add one short heard message in U4, U6, U7 and U8.
3. **U6: hear an order before the role-play.** C04/e2 describes exactly this step: hear a food order and choose the pictures. It is the missing rehearsal between the menu (item 7) and the learner's written order (item 10).

That gives 12–13 items in U4–U8 and leaves U1–U3 as they are. Concrete stems are in the jsonl.

## 9. Pedagogy lane (D11, D13, D14)

- **Form (D11).** The new texts read as their labels. 外公和外婆 and the extension texts are prose, the menu is a menu (once laid out as one), and the card has the card's three parts. Every 课文 keeps a single form. The U2, U4 and U5 presentations end by addressing the class, which a presentation is allowed to do.
- **Level (D13).** Turns stay single-idea and formulaic. The one structure the unit has not modelled that I saw is U1 item 12's ＿＿就是“你好” (C). The U5 zodiac script (很久以前……看谁先过河) is above the band, and the note's English telling is the right workaround (folded into the B finding).
- **Sequence (D14).** U1 has no review block and no review wording. Each later review points at the previous unit. The B1U2 review's 女 search clashes with item 3 (B). The U8 review is the third unit running to search for ⺮ (C).

## 10. To reach PASS

1. Fix the three A exercise defects:
   - U2 item 2: print numbered boxes instead of Pinyin options.
   - U5 item 5: drop 虫子 from the 只/条 stems.
   - U4 item 6: give it new questions so it no longer repeats the 拓展阅读's.
2. Correct the four A record entries and re-run `gen_units.py`, so spine §3.1's coverage reflects the corrections (E04 in U5, C01 in U3).
3. Answer or fix the 24 B findings. In priority order: the template tail and add-ons (§4), the U7 repeats, the U8 card pragmatics, the U8 take-home copies, and the practice gaps in §8.
4. Send the new Chinese in the wanted texts to the language reviewer. Its verdict on wording outranks this reader's.
