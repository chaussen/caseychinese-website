# Run 5 · Book 3 exercise-design and pedagogy review

Reviewer: independent subagent (Opus), read-only. Roles: `CFCS_Exercise_Design_Reviewer.md` (with the run-4 changes) and `CFCS_Pedagogy_Reviewer.md`. Book reviewed: `textbooks/content_b3.json` and records `vcaa/units/b3u01–08.json` on main. Author report: `/home/user/run5/out_b3/report.md`. Findings with exact wanted text: `design_b3.jsonl` (55 findings: **9 A, 36 B, 10 C**).

## Machine checks (run in the repo)

| check | result |
|---|---|
| `python3 exercise_check.py --book 3` | 0 fail, 0 advisory |
| `python3 vcaa_check.py 3` | 0 fail, 0 advisory |
| `python3 pedagogy_check.py` | 0 locations (10 waived earlier) |

The checks are clean, but they compare strings. Most findings below are repeats or design faults that no string check can see: the same question asked in different words, a listening item whose answers are printed, a key shown elsewhere on the page.

## Verdict

- **Exercise-design side: not PASS.** 9 E-A and 36 E-B findings are open.
- **Pedagogy side: PASS_WITH_WAIVERS is within reach.** Text forms are clear and varied: dialogue, narrative, essay and report in the 课文, plus notice, recipe, email, blog, chat, biography, minutes and programme in the items. D14 sequencing holds: U1 reviews B2U8, and nothing reaches forward across units. The pedagogy-lane points are one level note (把 in U2, C), the missing 比 in the U4 comparison 课文 (B), and the out-of-date B3 row in the D11 text-type table (C).

## What works

- Every unit climbs to a real culminating task, and the items before it feed it by name (第N题). Examples: U3 brochure + timetable → polite refusal → negotiated plan → itinerary → pitch; U7 interview + article → meeting moves → minutes → register rewrite → proposal letter → reading it to the "principal".
- The book climbs from Unit 1 to Unit 8. Writing goes from a 40-character text message to 150–220-character emails, blogs and letters with a stated reader. Listening goes from a 70-character voicemail to a phone-in, a meeting and an interview. Interaction goes from an information gap to a chaired, recorded meeting and a cue-card conversation. Unit 1 starts above the end of Book 2: B2U8 ends on a six-to-eight-sentence introduction, and B3U1 asks for a two-minute tour with unexpected questions.
- Register is taught on purpose: 叔叔/阿姨 (U1), 您 to an older patient (U2), waiter vs customer (U2), chat code rewritten for a teacher (U6), a casual note rewritten for the principal (U7).
- Intercultural items are well judged: two doctors (U2), 胡同/暖气 and explaining footy (U4), gender in old stories (U5), machine translation (U6), Aboriginal-origin words with the City of Melbourne's Chinese names (U7). No item makes a learner disclose family origins.
- Facts checked and right: the Shanghai–Hangzhou and Suzhou details, Monday closures, about 1,800 wild pandas, Beijing and Melbourne temperatures, the 万/亿 figures, the 青 family readings, and 驾/驶 with 马.

## The A findings (block publication)

1. **Keys or answers visible on the page.** In U5 item 2 the five neutral-tone words are printed and the answer is their second character. In U6 item 4 the six loanwords are printed, so the "listening" item is a reading task. In U6 item 1 the headings are printed in paragraph order, so the n-th heading is paragraph n.
2. **Repeats inside a unit** (ED11 class; the checker misses them because the wording differs). U2 item 7 re-asks the 课文 questions (lunch, problems, plan). U8 item 1 re-asks 课文 Q1–Q2, and the upside-down 福 reason is asked four times in the unit. U5 item 9 Q4 and U7 item 10 Q1 re-ask the extension readings' own questions.
3. **Cannot be done as printed.** In U1 item 11 the information-gap questions are not assigned to A or B, and two of them need both maps.
4. **Wrong reference.** U1 take-home, listen_speak day 5, sends the child to 第三天 (day 3); the walk is day 4, which is what `follows` and the English both say.

## The author's departures, judged

| departure | verdict |
|---|---|
| `listen_point` → `listen_answer` everywhere (r5_check P15) | **Accepted.** But three of the replacements stopped being listening tasks: U5 item 2, U6 item 4 and U7 item 4. They print the answers or need only prior knowledge. Fixed in the A/B findings. The spine §6.2 should drop `listen_point` (C). |
| 一边……一边 not practised (no Book 3 课文 has it) | **Not accepted as final.** The check is right, but the result is a series gap: no book ever practises the pattern, yet Book 4 uses it in the B4U8 课文 and the B4U2 extension reading, and VCAA 8U02/e7 names it. Make the one-clause 课文 change the author proposed (B3U6 paragraph 3: 一边看视频，一边学写字), and practise it in item 6 in place of ……的时候, which Book 2 already covered. Wanted text is in the JSONL. |
| 虽然……但是 not practised | **Accepted.** B4U2 introduces it with its own 课文 and items. Update the spine (C). |
| 净 etymology corrected (淨 has 氵) | **The content is correct.** The item still asks for the "meaning part" and keys 冫, while the note says this 冫 is not about ice. Ask for the left-hand part and make the exception the closing question (B). |
| 神话/传说 sort removed (LEDGER-0141) | Accepted. The 课文 still defines the two terms and its Q1 asks about them. That is reading, not an exercise sort, so it is within the ruling. |

## Book-wide B findings

- **Template feel at set level.** Seven of eight units run notice ×4 → practise ×2 → understand ×4 → guided ×5 → freer ×3. ED13 passes only because the kinds differ. Book 4 interleaves the stages, so Book 3 should start doing the same in U7–U8 (open from the text, practise after understanding).
- **Take-home is templated.** Day 1 of the read_write track is the same task in 8 of 8 units, and the recite day is word for word in 7 of 8. The "ask an adult, who may answer in English" day recurs in 7 of 8. Books 1 and 4 vary these days.
- **Lead-in to Book 4.** B3U8 items 16–17 nearly copy B4U1 items 15–16: a recorded three-minute conversation, then "listen back and write two sentences". As a result B4U1 does not climb. The fix proposed is to give B3U8 item 17 the narrower clarification step.
- **Cross-book repeat with Book 2.** B3U8 item 11 (show a festival object, answer two questions) repeats B2U7 item 13. Add the reason with 是因为 and a question back.
- **Purpose labels.** U2 item 14 (WS → FG) and U6 item 13 (WS → WP) are mislabelled. A core item depends on a stream-L item: U4 item 13 → item 11.
- **Records.** `exercise_map` cites the wrong elaboration in about 15 places in six records. Examples: Aboriginal loanwords cited for the rubbish-bin match, reading nursery rhymes aloud for a numbers dictation, "no articles / adjectives as verbs" for 越……越 and for "there is", tense for the blog items, negation for the register rewrite. The content descriptions are met; the elaborations need correcting (one finding per record, with the replacement codes).

## Other points worth John's eye

- U3 speaking model: 550 + 60 + 40 + 20 = 670, not 七百多块.
- U2 item 3: the key says Taipei's breakfast is hot, but the script never says so.
- U1 item 5: the key 哥哥 guesses a gender ("the older child").
- U6 item 5: a student asks a teacher using 你的电脑.
- U5: the speaking model retells 守株待兔 in exactly the shape of item 5's answer. A replacement model (对牛弹琴) is given; its new Chinese goes to the language review.
