# Book 4 · confirm round 1 (independent reader)

Scope: `out_b4/fix1_report.md` (every A and B disposition), every string in `out_b4/changed_fix1.jsonl` (998 rows) read in its item, design and curriculum checks on new and changed items, and the seven checks. Book: `work_b4/textbooks/content_b4.json`; records `vcaa/units/b4u01–08.json`; renderer read in `design/render_design.py` (the Book 4 HTML in `design/book4/` predates run 4, so "as printed" is judged from the renderer code). Nothing was edited.

**Counts: A 0 · B 8 (all new in this round) · C 10.** Machine list: `confirm_b4.jsonl`.

## 1. A and B dispositions (fix1_report.md)

All 3 language A, 8 design A and 1 curriculum A are fixed in the book as it stands. Of the B findings, 40 language, 33 design and 10 curriculum are fixed as the report says. The "answered" parts hold:

| ID | What I checked | Verdict |
|---|---|---|
| L1/D6/K1 | B4U3 item 3: 能不能请你先听我说完？ = 比较客气; 你必须多想一想 = 很直接; note puts 你最好/你应该 in between | fixed |
| L2/L23/D23 | B4U5 item 3 is now dictionary sense-checking; the 職/驗 etymologies are gone; 薪 = firewood is a documented sense | fixed (see B3 for the printed form) |
| L3 | 秦朝统一了货币, note glosses 货币 | fixed |
| L4 | U4 item 13 and U8 item 6 use the reviewer's acknowledgement wording | fixed; John to confirm |
| L5/L6 + culture | 新金山/金山/旧金山 order right in U4 items 8 and 13 and in the U6 culture block; 发现了金矿 | fixed |
| L7/D5 | U5 item 8 has its own Chinese-only report (高考这一天); culture zh and en now say a whole year of Year 12 work | fixed |
| L11 | 华侨 per LEDGER-0191 in the 课文, item 1 key, vocab row, card compound and etymology | fixed; John to confirm the 课文 sentence |
| L19/D14 | 概括的说法 · 具体的事实; 快的不一定是真的 correctly 概括 | fixed differently; reason sound |
| L27/D40 | Model lengths: U2 82, U6 276, U7 207 Han characters, all in range | fixed |
| L30 (conflict 8) | Report register in; 被 avoided because the ladder needs it in a 课文 first (U4 has 被写了下来) | sound |
| L43 (conflict 12) | 记下第四天你问的三个问题和听到的回答 | sound |
| D2/K7 | U8 item 2 is a speech-device item; no clash with after_tasks 0 and 2 | fixed |
| D3/D4 | Word lists printed out of answer order (U4 item 4, U6 item 5) | fixed |
| D8/D9/D18/D19/D37 | 课文 items no longer repeat after_tasks | fixed |
| D26 | Answered: after_tasks[2] asks the difference, item 1 Q2 asks for examples | sound (but see B6: item 12 brings the 华裔 definition back) |
| D34 | Answered for U7 (poem, lyric) and U8 (storyteller) | sound; U4, U5 and U6 now have dialogues |
| D35 | Answered: no blog in Book 4 | sound |
| D36 (3) | Answered: three survey/interview reports do different work | sound |
| D41 | Six real items added; J3 restatement is John's | sound |
| K3/K4/K11, D17/D27/D29 | Records checked: b4u01 n5/n8/n9, b4u02 n11 (no KS4) and AS10, b4u06 n4 and evidence_note, b4u07 n1, b4u08 AS12 | fixed |
| K6 (conflict 13) | U6 item 10 kept spoken "to keep four 听说 items" | reason only partly sound: see B5 |

## 2. Language (changed strings)

The new Chinese reads well. The report, notice, leaflet and letter registers are now right (本报讯, 广为流传, 请于……前, 周一闭馆, 请勿, 编辑：您好！). The new dialogues (U4 directions, U5 interview time, U6 radio interview) are natural, and the directions are geographically right (Swanston St south to Little Bourke, Chinatown arch on the left). The four style paragraphs in U3 item 12 are clean. Open items:

- **B8 · B4U5 culture body_zh** (changed this round): 但是那个时候，女性不允许应考。一千三百年里，没有出过一个女状元。考第一名的人叫“状元”。 This uses 状元 one sentence before it is defined. It also says less than John's ruling LEDGER-0189 (没有女性参加过) and less than its own body_en ("not one woman did"). Wanted: 但是那个时候，女性不允许应考，整整一千多年里，没有一个女性参加过。 Then keep 考第一名的人叫“状元”。
- C items: U1 item 5 subject switch; U3 item 12 Q2 (哪两个词 for a phrase); U8 take-home LS day 3 wording; U8 extension after-task 心里的东西还下来了 (unchanged string, outside this round's scope).

## 3. Design and curriculum (new and changed items)

- **B1 · B4U1 item 3 prompt**: says the six words are in the 课文 and also in item 7. That is false. 希望 is not in the 课文, and 努力, 选择, 挑战 and 将来 are not in item 7. Wanted: 这些词在课文或者第7题的短文里都能找到。先找到它们所在的句子，……
- **B2 · B4U4 item 4 stem 1**: 你去＿＿西安吗？——去过，…… The reply prints the answer (过). Wanted: 你以前去＿＿西安吗？——去年夏天去的。 This keeps 过 as the only fit and no longer prints it.
- **B3 · B4U5 item 3 and B4U6 item 2**: both are answered in English, but the renderer gives them rows of Chinese character boxes sized to the answer length. For U5 this is `read_answer` with `questions_zh`; for U6 it is `write_sentence` (`hanlen` counts every character). As printed, students write English into Kai grids. Wanted: print English lines for these items (move the prompts to `questions_en`, or give the renderer an English-answer flag). The other option is to add 写在本子上 to both prompts.
- **B4 · listen_answer items answered in Chinese** (B4U4 item 10 new; B4U6 item 3 changed; also B4U2 item 1 and B4U7 item 1): `ex_body` prints `questions_zh` with no writing space. Only `questions_en` get ruled lines. B4U4 item 10 Q5 asks for a 3–4 sentence text message with nowhere to write it. Wanted: answer boxes for `questions_zh` in listen_answer, as `read_answer` has. The other option is to end each prompt with 答案写在本子上。
- **B5 · kind labels**: B4U6 item 10 and B4U8 item 7 are labelled `translate`, but neither involves translation. Both are a term explained in Chinese, to a partner or to young listeners. U6 item 10 keeps the 听说 label to keep U6 at four 听说 items (fix report, conflict 13), which is the mislabel the brief describes. U8 item 7 also asks students to write two sentences, and `translate` prints no writing space. Wanted: U6 item 10 kind `speak` (the spoken explanation, checked by the partner, is what is done here; the writing happens in item 12). U8 item 7 kind `write_sentence`, skill 读写, so the two sentences get boxes; U8 still has four 听说 items (1, 9, 10, 11).
- **B6 · B4U6 items 10–12**: the chain is broken. Item 10 has students write a 你知道吗？ box on 小名 or 根 "for your item 12 article". But the item 11 model plans 华裔, the item 12 checklist offers 华裔, and the item 12 model explains 华裔. That reopens D26 (华裔 defined again in the unit) and leaves item 10's product unused. Wanted in the jsonl (the model becomes 293 characters, inside 250–300).
- **B7 · records builds_on** that no longer match the renumbered or rebuilt items:
  - b4u03 n1 "B4U1 item 3 (reading a dialogue…)" should be item 2.
  - b4u03 n5 "item 3 (words that push readers)": that is item 4 (赶快).
  - b4u04 n4 "B4U1 items 5 and 6 (future and intention)": these are now question forms. Should be items 9 and 10.
  - b4u08 n12 "B4U7 item 8 (responding to others’ work)" should be item 9.
- Checked and fine: no VCAA codes or curriculum wording in any student-facing string; answer keys and notes are not rendered; choose options are stored out of answer order (U1 item 4, U2 item 3, U5 item 6, U6 item 4, U7 item 3) and match pairs are shuffled by `student_pairs`; every 第N题 reference points at the right item; ED13 passes; no repeats inside a unit apart from B6; new items' elaborations are met (U3 n12 U03/e1–e2, U5 n13 U02/e5, U6 n13 U01/e7 and U02/e9, U7 n11 C04/e6 and C03/e3). Weak claims are listed as C.

## 4. Checks (run in `work_b4/textbooks`)

| Check | Result |
|---|---|
| `exercise_check.py --book 4` | 0 fail, 0 advisory |
| `vcaa_check.py 4` | 0 fail, 0 advisory |
| `validate_governance.py content_b4.json` | 0 errors, 0 warnings |
| `cfcs_ladder_check.py` | FAIL count 0 (B4 12,12,13,13,13,13,13,13; open share 50%) |
| `pedagogy_check.py` | 0 locations (12 waived) |
| `r6_structure_check.py` | 0 failures, 0 notes |
| `pinyin_sync.py content_b4.json` | 1958 pairs, 0 changes, 0 drift |

## For John (unchanged from the fix report)

The acknowledgement wording (U4 item 13, U8 item 6) and the 华侨 sentence in the U6 课文 still wait for his confirmation.

NOT YET: 0 open A, 8 open B (B1–B8 above; every earlier A and B is fixed or soundly answered).
