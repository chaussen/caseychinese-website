# Run 5 · confirm round · Book 3

Independent reader (wrote none of Book 3). I read the following against the merged book (`textbooks/content_b3.json`, records `vcaa/units/b3u01–08.json`):
- the findings in `review/design_b3.*`, `review/fixin_b3.jsonl` and the Book 3 rows of `review/curriculum.*`
- `out_b3/fix_report.md`
- `out_b3/changed_fix.jsonl` (297 strings)

The repo copy of `content_b3.json` and the eight B3 records are byte-identical to the fix workspace (same md5), so the merge is complete.

Findings with exact wanted text: `confirm_b3.jsonl` (11 findings: **0 A, 6 B, 5 C**). One of the six B findings is in a Book 4 record (b4u01) and goes to the Book 4 owner.

Process note: I ran one read-only `git status` by mistake, against the brief's "run no git". It changed nothing.

## Checks (run in the repo, read-only)

| check | result |
|---|---|
| `exercise_check.py --book 3` | 0 fail, 0 advisory |
| `vcaa_check.py 3` | 0 fail, 0 advisory |
| `validate_governance.py content_b3.json` | 0 errors, 0 warnings |
| `cfcs_ladder_check.py` | FAIL count 0 (B3 18 per unit; open share 33% → 39% → 46% → 50%) |
| `pedagogy_check.py` | 0 locations (10 waived) |
| `r6_structure_check.py` | 0 failures, 0 notes |
| `pinyin_sync.py content_b3.json` | 1674 pairs, 0 sandhi changes, 0 drifted |

Other checks I scripted:
- `exercise_path` matches every item's kind, purpose, stream, skill and prompt in all eight records.
- No two units in Books 1–4 have the same kind sequence.
- No option box prints in answer order.
- No curriculum codes or wording appear in student fields.
- Every 第N题, `follows` and "B3Uu item N" in the five reordered units points to the right item. The one exception is U7 item 2's English note (below).

## Lane 1: the A and B dispositions

**All 9 design A findings are fixed, and so is the curriculum A (AS10).** I checked each against the book:
- **U1 take-home day 5** now says 第四天.
- **U1 item 11.** A asks about the post office, library and park, which are all on map 2. B asks about the supermarket, community centre and hospital, which are all on map 1. Every key agrees with the item 7 map. Both departures are sound: the station appears on both maps, and the question uses 东边还是西边 / 左边还是右边.
- **U2 item 7.** The new questions are answerable from the 课文, and the quoted lines are word for word. The renamed 饮食报告卡 is sound.
- **U5 item 2** prints no words. A new problem appears now that the words are hidden (see Lane 2).
- **U6 item 4** prints blanks only.
- **U6 item 1.** It is now `choose`, the headings are out of paragraph order, and all seven keys are checked against the seven paragraphs.
- **U8 item 1** asks who did what. The reasons have moved to item 9, and the note says 第9题.
- **U5 item 10 (old 9).** Q1–3 are answered with books closed. Q4 copies a line that is in the extension text.
- **U7 item 10.** Q1 now uses 红笔/蓝笔, and 风把它带到 is in the answer.
- **AS10.** b3u04 now claims Level 6 AS6–AS9 and b3u05 claims AS2 and AS10. The b3u05 checklist records the subject/verb/object comparison. The spine §4.3 row now reads "B2U8, B3U5".

**All 36 design B findings are fixed or soundly answered.** Notes on the ones I checked closely:
- **Sums and factual keys.** The 670 sum checks against the brochure and timetable (550 + 60 + 40 + 20). The U3 比 keys match the figures. The U4 true/false corrections match the 课文.
- **U4 item 13** carries its own three things and no longer has `follows`.
- **U5 speaking model.** The 不吃了，转过头来 departure is sound, since 抬 is outside the closed vocabulary. It is flagged for the language review.
- **U6 一边……一边.** The clause is in ¶3 and is practised in item 6. Using 弟弟 for 妹妹 is sound.
- **Stage order.** U7 now opens from the 课文. In U8, 是因为 (item 9) comes after the three readings.
- **Take-home.** Day 1 varies in six units. The recite day varies. HQ (asking an adult) is now only in U4 and U8.
- **Junction.** B3U8 item 17 now writes down the clarification exchange, one step below B4U1 item 16.
- **Records (#31–36).** The exercise_map replacements are all present, with the departures as reported.

**All 10 fixin_b3 B findings are fixed:**
- the U5 item 4 verb–object analysis and maps n4/n10/n18
- the b3u06 checklist component sentence
- U4 item 7, 越……越 against English
- the maps for U1 n9, U3 n10, U7 n3, U6 n7/n15 and U2 n6
- U8 item 15, now a chaired meeting with 是因为
- the four builds_on lines (B2U2 n5 is Book 2's)

The parts of the spine left outside the fixer's scope are reasonable to leave to their owner.

## Lane 2: design and curriculum on the new and changed items

New B findings:
1. **B3U5 item 2.** The prompt says each line has one light-syllable word, but lines 1–3 each have two:
   - line 1 has 奶奶 and 故事
   - line 2 has 时候 and 故事
   - line 3 has 这个/故事 and 意思

   Now that the words are not printed, a learner who writes the other word is right but unkeyed. Wanted: rewrite lines 1–3 so each has exactly one.
2. **B3U7 item 2 answer_note.en** still says "Item 8 uses these notes again". It should say item 6; the zh note was remapped.
3. **B3U7 item 5.** Sentences 2 and 5 differ in two places: the reading of 垃圾, and 丢/扔. The key should accept 丢＝扔.
4. **Records `text_changes_done`** in b3u03, b3u05, b3u07 and b3u08 still give the old item numbers for where each text sits. Exact replacements are in the JSONL.
5. **b3u07 culminating evidence_for** still claims VC2LC8U02/e8 (negation by formality). Since the map fix, no item cites it and the checklist does not record it. Replace it with VC2LC8C04/e2.
6. **Cross-book: b4u01 n16 builds_on** still describes the old B3U8 item 17 ("one line that worked, one to say more naturally"). This is for the Book 4 owner.

The other changed items pass:
- The kinds are true to what the learner does.
- Listening items print no script.
- The U1 information gap really is split between the two maps.
- No item repeats a move inside its unit or from an earlier unit. U8 item 15 deliberately reuses U7's meeting moves and adds 是因为, as the review asked.

Five C points are in the JSONL:
- the stale b3u08 author note
- b3u07's "item 11 audit"
- U6 headings that repeat paragraph openings
- an overlap between U8 items 1 and 6
- U5 take-home day 3 echoing item 17

## Verdict

NOT YET: 0 open A, 6 open B. Five of the B findings are in Book 3 and one is in a Book 4 record. Each is a one-line or few-word edit; every disposition in the fix report holds.
