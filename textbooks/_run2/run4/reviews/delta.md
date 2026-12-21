# Run 4 · delta check after fix round 2 (Books 1 and 4)

Scope: only the rows in `out_b1/changed_fix2.jsonl` (39 content rows, 72 manifest rows) and `out_b4/changed_fix2.jsonl` (32 rows), checked against the confirm findings they answer. I read the books in the repo copy (`textbooks/content_b1.json`, `content_b4.json`; md5 identical to the work copies) and the records in `vcaa/units/`. I checked the B1 picture manifest's new and changed entries only. Nothing was edited, and no git was run. Findings with exact wanted text are in `delta.jsonl`.

## Book 1

The confirm findings are answered. These were checked and hold:
- U6 item 9 is now ask_answer/SI. It renders as speech bubbles, and the record's builds_on matches.
- U5 item 7 is now choose 会/不会. Every row prints (　), so no key shows. The new animal picture shows the animals at rest.
- U5 item 14 has the 马/妈 repeat removed, and its record and culminating task match.
- U7 item 12 now uses a new partner, so the information gap is back.
- U6 item 8 menu line kělè now has a cola picture.
- U2 item 2, U3 item 3, U8 day-5 Chinese and all the C wordings are natural. Their Pinyin is right and in book style (nǎ xiē, dì-èr).
- U1 item 2 tone rows print through the renderer's new stem branch.
- No unit repeats a title.

Of the new pictures, these match their items and give nothing away: the greeting cards, family photo, bar grid, body, comparison panels (stimulus, by design), scene cards, monsters A–C, food and loan-word cards, where-panels, desks A–C (only C fits the script), classroom plan, photos and map, and sequence panels (tile order, not story order). Every prompt ends with the no-text clause.

| Sev | Where | Finding |
|---|---|---|
| B | U4 item 2, U5 item 3 · new pictograph strips | The strips print in the same order as the character column, so picture k answers character k. The renderer also rotates the English meanings, so the strip does not line up with what the child matches. Reorder each strip to the printed meaning order: U4 person, mouth, eye, ear, hand, foot; U5 bird, fish, worm, horse. |
| B | U8 take-home day 4 | 家里的一个人 … 他们可以用英文回答 uses an English singular "they". Wanted: 回答可以用英文. |
| C | U1 take-home day 4 | 写一句话 introduces two sentences. Wanted: 写两句话. |
| C | U5 item 14 answer_note.zh | It leaves out "says it back with the right tone". |
| C | U8 item 2 | The map dots are unlabelled, so the teacher should name each dot before listening. Add a line to the note. |

Not findings, for the run lead and John:
- The ladder row "open share non-decreasing" now fails at 34% → 33%. The cause is U6 item 9's true label. The rule should change, not the label.
- John still has to rule on the stroke order of 有.
- Book 1 needs a full layout round, because of the word-space check and about 20 new strips.

**Book 1: NOT YET (A 0, B 3)**

## Book 4

Every confirm finding is answered.
- The B1 claim is now true: 希望 is in the item 7 passage, and the other five words are in the 课文.
- The U4 item 4 reply no longer prints 过.
- `answer_lang: en` prints ruled lines in all three renderer branches.
- The U6 item 10 and U8 item 7 kinds are true. U8 item 7 prints one box row sized from the sample, and U8 keeps four 听说 items.
- The U6 items 10–12 build-on is restored. The model has 293 Han characters.
- The record builds_on fixes in exercise_map are correct.
- The U5 culture line matches LEDGER-0189 and body_en.
- All C wordings are natural. The U5 timeline now works (28 Dec email, then Saturday 9 Jan).
- The new U2 extension now builds on its own reading 我家的三个人.

| Sev | Where | Finding |
|---|---|---|
| B | U5 culture body_zh | 科举后来没有了，可是它给我们的东西还在 keeps 可是 in this very block, against LEDGER-0189. Wanted: 科举后来被取消了，但是它留下的东西还在. |
| C | U6 item 10 (now speak) and item 12 | The speak item prints no writing space, but item 12 says 用第10题写好的那一段. Wanted: 写在本子上. |
| C | U7 item 9 answer[1] | 水气 should be 水汽. |
| C | Records: exercise_path | The exercise_path rows still carry the old builds_on and codes that this round fixed in exercise_map (b4u01 s3, b4u03 s1 and s5, b4u04 s4 and s10, b4u08 s12 and s13). |

**Book 4: NOT YET (A 0, B 1)**
