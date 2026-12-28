# Run 5 · Book 2 · exercise-design and pedagogy review (independent)

Reviewer: independent subagent (Opus), not an author of Book 2. Read-only. Lanes: `CFCS_Exercise_Design_Reviewer.md` (with the run-4 changes) and `CFCS_Pedagogy_Reviewer.md`. Idiom and naturalness are left to John's later language review; only plainly wrong Chinese or keys are flagged.

Source read: `/home/user/caseychinese-website/textbooks/content_b2.json` (all eight units: every exercise item, activity, speaking model, i_can, both take-home tracks, the extension reading and writing task, and the 课文 questions), the Unit of Work records `vcaa/units/b2u01–08.json` (`exercise_map` against `vc2_elaborations.json`), the author report `/home/user/run5/out_b2/report.md`, and Book 1 (`content_b1.json`) for repeats and the start level. I also checked how the student renderer (`render_r5.py`) prints items: `stem_zh`, `questions_zh`, `passages` and `options` go on the student page; `script_zh`, `answer` and `answer_note` do not.

Findings: `design_b2.jsonl` (43: **16 A, 16 B, 11 C**). Each one gives the exact current text and the wanted text.

## Machine checks

| Check | Result |
|---|---|
| `exercise_check.py --book 2` | 0 fail, 0 advisory |
| `vcaa_check.py 2` | 0 fail, 0 advisory |
| `pedagogy_check.py` | 0 locations (10 earlier waivers) |

The checkers are clean. Every A finding below is a defect they cannot see: they compare strings, so they miss a question that asks the same thing in different words, an answer printed elsewhere on the page, or a repeat of Book 1.

## Verdict

**Exercise-design side: BLOCK** (16 E-A open). **Pedagogy side: PASS_WITH_WAIVERS** on form and level (no P-A; the two P-level points, 是……的 samples in U8 and the U7 length jump, are C). The D14 sequence logic holds: B2U1 reviews B1U8, and no block uses a later unit.

Overall design is a real improvement on the old template. Every unit builds towards a culminating task that suits its topic (timeline talk, welcome note, forecast, invitation, map talk with a route, market, gallery walk, partner profile). Items name the item they build on, and grammar climbs (先……然后 → 在/有 → 因为……所以/但是 → 得/比 → 离/往 → 如果……就 → 吗 → 比/都/可是). Listening scripts get longer: Grandma's call is about 60 characters and the U8 phone call about 120. The A findings are local and each has a small fix.

## The A findings, grouped

1. **The same fact asked again under other words (ED11/ED2 that the checker misses).**
   - U1 item 9: five of its six clock answers are the times item 2 already has the child say. The 课文 question and item 10 ask them again, so the same facts come up four times.
   - U2 item 2 Q4 is the 课文 question 学校里有几个班？.
   - U5: the walk to school and the drive to the beach are asked in the 课文 question, item 4, item 8 (which uses the 课文 sentence), item 14 and the extension questions.
   - U6 item 8's receipt asks both 课文 questions again.
   - U8 item 7's Venn diagram is the 课文 question 哪些地方不一样？哪些地方一样？.
   - The U2 and U5 extension writing tasks repeat item 15 and item 16, scaffold lines included.
2. **Answers visible on the page, so the listening is not real.**
   - U2 item 13 prints, in `stem_zh`, the timetable the partner "reads quickly".
   - U3 item 13's radio forecast uses exactly the numbers printed in item 10's chart, and the answer note says so.
3. **A claim that cannot be met as printed.** U4 item 4 (skipping rhyme) and U8 item 1 (找朋友) tell children to learn or sing "from the Pinyin", and the records claim VC2LC4U01/e1 "reading lyrics in Pinyin". The student page prints no Pinyin.
4. **Repeats of Book 1.** B1U7 already drills 起立、坐下、看书 (item 1), acts the 上课—起立—老师好—请坐 routine (item 12) and has a child lead it (activity 我来做老师). B2U2 repeats this four times: item 1, item 12, the activity 老师说 and take-home 听说 day 5. I graded the activity and day 5 A (nothing new) and item 12 B (it adds roll call and 请 requests).
5. **Take-home repeating the class writing.** U1 读写 day 5 (My Sunday) repeats item 14 (My Saturday). U3 读写 day 5 (a journal entry) repeats item 16.
6. **Wrong or ambiguous key.** U1 item 5 asks for the tone of 一 in 一点 and keys it yì. In a unit about clock times, a child hears 一点 as one o'clock (yī diǎn). Fix: use 一起.

## B findings, in short

Each B finding is a weakness a teacher would notice.

- **U1 item 10:** print Mingming's column.
- **U1 item 12:** labelled MZ but is English → Chinese (ME 读写), with a culture question tacked on.
- **U2 item 4:** the printed characters let a child answer without listening.
- **U2 item 10:** the eye-exercise "listening" is a count, and its questions cannot be answered from what is heard.
- **U2 读写 day 3:** the labels 这是我的书 are Book 1 sentences.
- **U3 item 9:** two statements re-ask 课文 questions.
- **U3 extension writing:** a retelling of the 课文.
- **U4:** the phone-number drill (item 6) comes after the full voicemail (item 5). 读写 day 5 is a second copy of item 17.
- **U5:** the red-packet hunt appears three times (activity, item 12, 听说 day 5).
- **U6:** item 14's 元/角 board breaks the unit's 块-only rule (LEDGER-0099). 读写 day 2 repeats item 8.
- **U7 extension writing:** repeats items 13 and 15 and ignores the 屈原 reading.
- **One exercise_map claim:** b2u04 n6 cites C04/e4 (属/岁/马马虎虎) for a phone-number item.
- **Book-level template feel in the take-home:** in all eight units, 读写 day 1 is "write nine characters, circle the radical", 听说 day 2 is "read the poem three times", and 读写 day 2 is "circle the grammar words".

## Reading as a teacher: the questions asked

- **One clear purpose per item:** yes, except U1 item 12 (two purposes) and U2 item 10 (a routine labelled as listening).
- **Can a child of 8 to 10 do and mark it as printed?** Yes, except U4 item 4, U8 item 1 (no Pinyin printed) and U2 item 13 (needs cards off the page). U7 item 18 asks for 9–12 sentences, which is heavy (C).
- **Does the set climb to the culminating task?** Yes in every unit; the U4 items 5 and 6 are the one step backwards.
- **Repeats across the whole unit:** see A1, A5 and the B list. Most come from the 课文 questions and the extension writing task, which the authors seem to have written without checking them against the exercises.
- **Repeats with Book 1:** B2U2's classroom routine (A). Smaller ones are C: B2U4 item 1 (喜欢/不喜欢) and B2U8 item 12 (你属什么, from B1U5).
- **Listening items really listening:** all scripts stay off the student page, except the two A cases and U2 item 4 (B).
- **Keys visible on the page:** U2 item 13 and U3 item 13 (A). Match columns are rotated by the renderer (accepted convention).
- **Kind labels true:** U1 item 12 and U2 item 10 (B); U4 item 15 and U5 item 11 (C).
- **Does the book climb from Unit 1 to 8 and start above Book 1?** Yes for topics, grammar, listening length and text types. Book 1 had no 几点, no weather, no 得/比 and no 往……走, so B2U1 starts above B1U8. The exception is the B2U2 classroom routine.
- **Template feel:** the exercise sequences differ (ED13 passes) and the culminating chains vary. The take-home is the remaining template (B).
- **exercise_map against VCAA wording:** most claims are close to the elaboration text (e.g. U4 item 1 = C02/e4 word for word; U8 item 15 = U04/e3 language portrait; U5 items 10–11 = U04/e1). There is one wrong fit (U4 item 6, B), two weak fits (U1 item 9, U2 item 9, C), and two claims not met as printed (U4 item 4, U8 item 1, A).

## Checks I made that found nothing wrong

- **Dates:**
  - Weekdays: 6 March 2027 is a Saturday, 12 March a Friday, 2–4 March Tuesday to Thursday, 14 March a Sunday, 8 July a Thursday and 15 September a Wednesday.
  - 2027 festival dates: Spring Festival 6 Feb, Lantern Festival 20 Feb, Dragon Boat 9 Jun, Mid-Autumn 15 Sep.
- **Time difference:** Melbourne is 2 hours ahead of China in winter and 3 in summer.
- **Copying task:** the square counts in U2 item 7 are 19 and 26.
- **Arithmetic:** the money sums in U6 items 7, 9 and 11 are right.
- **Radicals and etymology:** the radical sets in U1 item 4, U3 item 3, U5 item 3 and U6 item 1, and the etymology claims for 朋, 友, 吗 and 讠.
- **Acknowledgement of Country:** Bunurong for the school in Casey, with the City of Melbourne names in the teacher note only.

## For the memory of the run (not for the book)

The near-duplicate scan I used (bigram overlap ≥ 0.55 across 课文 questions, exercise stems and questions, extension questions and writing tasks, take-home and review prompts) found most of the A1 cases that `exercise_check.py` passes. That tool could adopt it as an advisory pass across blocks.
