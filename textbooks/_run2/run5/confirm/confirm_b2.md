# Run 5 · confirm round · Book 2

Reader: independent, wrote none of this. Read-only: nothing in the repo edited, no git.
Inputs: fix_report.md, changed_fix.jsonl (382 lines), design_b2.jsonl, fixin_b2.jsonl (fixin_cross.jsonl is empty), current content_b2.json and vcaa/units/b2u01–08.json.

## Checks (repo copy, Book 2)

| Check | Result |
|---|---|
| exercise_check.py --book 2 | 0 fail, 0 advisory |
| vcaa_check.py 2 | 0 fail, 0 advisory |
| validate_governance.py content_b2.json | 0 errors, 0 warnings (18 items in every unit) |
| cfcs_ladder_check.py | FAIL count 0 (open share 33 → 39 → 46 → 50%) |
| pedagogy_check.py | 0 locations (10 waived) |
| r6_structure_check.py | 0 failures, 0 notes |
| pinyin_sync.py content_b2.json | 2103 pairs, 0 sandhi, 0 drift |

All eight Book 2 kind sequences are different. The dates I checked fall on the weekdays printed: 6 March 2027 is a Saturday, 12 March a Friday, 14 March a Sunday, and 15 September a Wednesday.

## Lane 1 · A and B dispositions checked against the book

**design_b2 A (16):** all fixed in the book.
- #0: 一起 is keyed yì, which is right.
- #1: item 9 now asks only things item 2 does not.
- #2: RW day 5 now uses 奶奶的一天.
- #3: Q4 asks for the number of classmates and teachers.
- #4: the stems are blank and both cards are in the note. Changing 唱歌 to 画画 is sound.
- #5: the activity is now 传话.
- #6: LS day 5 now uses the item 13 timetable.
- #7: the extension task now covers the gate, break and the way home.
- #8: the forecast is for 17 January and its numbers differ from item 10.
- #9: RW day 5 now works from the booklet.
- #10 and #11: the Pinyin lines are printed.
- #12: item 4 now asks about the park and Saturday, and item 8 line 2 is 方方, one hour.
- #14 and #15: the 课文 questions are new.
- #13: only half done. The zh task dropped the time question, but the English still asks "how long each takes", and the reading gives a time only for the school. This is the open B below.

**design_b2 B (16):** all fixed in the book.
- #16: Mingming's column is printed.
- #17: purpose is ME and the culture line is gone.
- #18: initials only.
- #19: item 10 is now listen_point RL with a Chinese partner talk. Not adding an English question to item 9 is a sound call.
- #20: roll call and 请 only.
- #21: 在/有 labels.
- #22: the new statements are keyed 对/对, correctly.
- #23: the extension task uses 王老师的冬天.
- #24: items swapped and the record swapped too.
- #25: a second time added.
- #26: the route is now drawn.
- #27: 块 only.
- #28: circle the bargaining phrases.
- #29: 屈原 retold.
- #30: codes corrected.
- #31: RW day 1 and day 2 now vary by unit. 组词 appears twice and the poem day was kept, which is within the cap.

Several records still describe the removed designs (#6, #17, #21, #26, #27). This is open B 6 below.

**fixin_b2 (1 A, 8 B):**
- #0 A: fixed. b2u08 keeps AS10 with the new checklist line, b3u04 drops it and b3u05 gains it. The spine §4.3 row now reads "B2U8, B3U5".
- #1 to #4 and #8: fixed as wanted. B1U8 item 11 is the diary, so #8's link is right.
- #5: fixed in the book. Culture answered in English is now only in B2U5 item 11 and B2U7 item 11. The spine §6.1 wording was left to the run lead and is still stale (C).
- #6: B2U7 item 12 now uses the poster and B2U3 item 15 is a pair decision. But b2u03 n15 still cites the old mingle elaborations (open B 4), and b2u07 n12 calls a non-split task an information gap (open B 5).
- #7: B2U8 item 5 is now human sentences, but its prompt prints all three answers (open A 1).

**"Not done" and "for the run lead" answers:**
- C #9 (keep the true/false) and C #11 (spine): both sound.
- Spine edits outside the fixer's edit list: a sound scope answer. §4.3 is done; §6.1 and the kind table remain (C).

## Lane 2 · design and curriculum on new and changed items

Open findings (exact wanted text in confirm_b2.jsonl):

1. **A · B2U8 item 5, prompt_en.** The human-sentence instruction prints every answer in Chinese order: 小红 · 比 · 明明 · 高 · 一点, then 今天比昨天冷 and 方方跑得比我快. The reorder rows can be copied from the instruction, so the key is visible on the page.
2. **B · B2U5 extension writing_task.en.** It asks "how long each takes", which can't be done from 小红的地图 for the park or the street, and the zh task doesn't ask it.
3. **B · B2U8 LS day 1 task_en, and the b2u08 take_home_intent.** Both still say "a younger child", while the zh says 家里的一个人.
4. **B · b2u03 n15 map and path.** They cite VC2LC4C02/e4 (the 喜欢/不喜欢 card) and C02/e8 (surveys), and builds_on still names the B1U3 survey. The item is a pair deciding with reasons.
5. **B · b2u07 n12 builds_on.** It says "information gap", but both partners have read the poster and the questions are printed, so nothing is split.
6. **B · stale teacher-side records** that contradict the book:
   - b2u01 step 12 still has the 午时 question.
   - b2u06 step 2 still has 六十元五角.
   - b2u06 step 14 still writes prices in 元 and 角.
   - b2u07 step 18 still says three classmates.
   - b2u08 step 11 still says "say in English".
   - The b2u02 take_home_intent still has the class opening and the 这是……的 labels.
   - The b2u05 take_home_intent still has the hidden-object hunt.

**Also checked, no finding:**
- Listening items don't print what is heard: U2 item 4 (characters removed), U2 item 13 (cards only in the note), U3 item 13 (new numbers), U5 items 4 and 8.
- The Pinyin lyrics are correct and match the elaboration (VC2LC4U01/e1) for U4 item 4 and U8 item 1.
- No curriculum wording or codes on student pages.
- New Book 2 cross-references are right:
  - U1 item 14 follows 10.
  - U3 item 13 follows 10, and RW day 5 follows day 3.
  - U4 item 13 follows 6.
  - U6 item 14 follows 13.
  - U7 items 12 and 17 refer to items 10 and 16.
  - U8 item 17 refers to item 16.
- Keys are right on the items checked:
  - U3 item 9 against the 课文.
  - U6 item 8: 35.5 + 25 = 60.5, and 50 − 25 = 25.
  - U6 items 11 and 16.
  - U7 item 12: the poster says 星期三.
  - U1 items 9 and 10.
- Elaborations newly cited match what the items do: C03/e9, C05/e3, C01/e2/e5, U04/e9, U04/e10, U03/e3, C03/e3 and C02/e3.

C (no publication effect):
- spine §6.1 and the kind table;
- b2u01 path step 9 still cites C03/e2;
- B2U6 RW day 1 price cards and LS day 3 spoken prices make the same move in the same week.

**Verdict: NOT YET: 1 A and 5 B open** (A: U8 item 5 key in the prompt; B: U5 extension en, U8 LS day 1 en, b2u03 n15 codes, b2u07 n12 claim, stale records). Each needs a single wording edit. No B disposition was unsound, but three fixes were left incomplete.
