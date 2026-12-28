# Run 5 · second fix pass (FIX5B) · report

All four books. Checks clean on all four (exercise_check 0 fail x4; vcaa_check 0/0; validate_governance 0 errors x4; r5_check 0; cfcs_ladder 0 FAIL; pedagogy 0; r6_structure 0; pinyin_sync 0 drift x4; pinyin_gen --support ran (support_pinyin.json unchanged); build_backmatter run twice, second run changed nothing).
Student-facing string changes: changed.jsonl (32 lines). Record and spine changes: /home/user/run5/scripts_fix5b/records_log.json (25) plus the spine diff below. Scripts: /home/user/run5/scripts_fix5b/ (apply.py, records.py, spine.py).

## Book 1 (confirm_b1)
- B1U2 item 12, renderer draw_label (B) · FIXED · render_design.py: a draw_label item with its own exercise picture (ex_pics not empty) now prints its stems as numbered sub-items with stem_pinyin, no drawbox and no writing row; draw_label items without a picture are unchanged. Three planner guards added (the drawbox grow/shrink levers skip a draw_label that has no drawbox), so a full render does not count space it cannot use. Checked with `render_design.py --book 1 --units 2` (no --help option exists; `--help` starts a full render, which I stopped before it wrote anything): p17 shows the 171 x 76 mm picture slot, then (1)(2)(3) with pinyin, nothing else. The partial HTML/PDF were then replaced by the previous book1_design.html/.pdf and layout_plan.json was not touched, so Book 1 needs a full re-render by the run lead to re-sign the B1U2 exercise pages.
- B1U2 item 12 picture (C) · PARTLY TAKEN · prompts.csv row added (b1_u02_ex12_colour_family, 2126x945, manifest prompt and negative_prompt), after b1_u02_ex06. sheets.json is outside my edit list: run lead to add it to a Book 1 Gemini sheet (or a 1x1 sheet, 9:4) and tell John it is one extra line-art image.
- B1U4 item 13 answer[2] (C) · FIXED · 我们的脚一样大。
- B1U1 item 9 answer_note (C) · FIXED · wanted zh and en appended.
- B1U2 item 12 answer_note.en (C) · FIXED · "it says nothing about the children, so stars go on those three only".

## Book 2 (confirm_b2)
- B2U8 item 5 prompt_en (A) · FIXED · wanted text; no answer printed in the instruction now.
- B2U5 extension writing_task.en (B) · FIXED · "which way to go … and what is there".
- B2U8 take_home LS day 1 task_en + b2u08 take_home_intent (B) · FIXED · "with someone at home" in both.
- b2u03 map n15 / path step 15 (B) · FIXED · elaborations [] (the record does not list VC2LC6C02, so the optional e4 alternative was not used); path codes and builds_on as wanted.
- b2u07 map n12 builds_on (B) · FIXED · no longer called an information gap.
- b2u01/02/05/06/07/08 records (B) · FIXED · b2u01 step 12, b2u06 steps 2 and 14, b2u07 step 18, b2u08 step 11, b2u02 and b2u05 take_home_intent, all with the wanted text.
- Spine B2_B3 §6.1 culture bullet and kind table (C) · FIXED · bullet as wanted; the kind-sequence table regenerated from the books (B2U2, B2U4 and all eight Book 3 rows were stale after the reorders; B3U3's 听说 count is 7, not 8). Still no two units of a book share a sequence.
- b2u01 path step 9 codes (C) · FIXED · ["VC2LC4C03"].
- B2U6 take_home LS day 3 (C) · TAKEN, slightly changed · zh 拿着第一天做的三张价钱卡… / en names "day 1 (read and write)" so the child knows which track's cards are meant.

## Book 3 (confirm_b3)
- B3U5 item 2 script_zh[0..2] (B) · FIXED · wanted sentences; each now has one light-syllable word (故事, 时候, 意思); answer and note unchanged. The item has no script pinyin field, so nothing to regenerate.
- B3U7 item 2 answer_note.en (B) · FIXED · Item 6.
- B3U7 item 5 answer[1] and answer_note (B) · FIXED · 丢＝扔 credited in key and both notes.
- b3u03/05/07/08 text_changes_done (B) · FIXED · item numbers remapped as wanted (each checked against the book).
- b3u07 culminating evidence_for (B) · FIXED · VC2LC8U02/e8 replaced by VC2LC8C04/e2.
- b3u08 notes_for_author (C) · FIXED · listen-back is one step below B4U1 item 16.
- b3u07 culminating description (C) · FIXED · "the item 14 photo".
- B3U6 item 1 stem_zh (C) · FIXED · seven new headings, answers unchanged; new Chinese for the language review.
- B3U8 item 6 answer[2] (C) · FIXED · 一家人一起包饺子 (Melbourne side).
- B3U5 take_home LS day 3 (C) · FIXED · Lord Ye's line in a frightened voice; day 4 still holds.
- b4u01 item-16 junction (B, also in confirm_b4) · FIXED once, see Book 4.

## Book 4 (confirm_b4)
- b4u01 map n16 + path step 16 builds_on (B) · FIXED once, against B3U8 item 17 as it now stands: "B3U8 item 17 (listen back to the item 16 recording and write down the three or four lines where meaning was checked)". The b4 confirmer's "what was understood before and after" was left out because the item does not ask for it.
- B4U6 item 14 order (B) · FIXED · stems reordered as wanted; key now 有关, 没有, 没有, 有关, 有关, 没有.
- B4U6 item 15 answer[1] (C) · FIXED · paraphrased evidence.
- B4U4 item 6 answer[0] (C) · FIXED · 当时，维多利亚在一八五五年通过了一条法律：
- B4U4 item 15 answer_note (C) · FIXED · 访问 explained in zh and en.
- B4U6 extension 裔 card 华裔 meaning_en (C) · FIXED · official sense.
- b3u08 spine_exercise_path step 17 "prepares B4U1 step 12" (C, cross-book) · NOT CHANGED in spine_exercise_path: that list is the spine's original design kept for the record (its step 17 still describes the old task too), and the live exercise_path/exercise_map step 17 already say "one step below Book 4 Unit 1". Fixed instead where it misleads: notes_for_author (above) and the spine B2_B3 §1 junction row ("B4U1 step 12 … B3U8 step 17 (the same move)" → "B4U1 item 16: transcribe your own stalls … | B3U8 item 17 (… one step below)").

## For the run lead
- Re-render Book 1 in full (renderer change; B1U2 exercise pages lose a ~45 mm drawbox and a grid row, so the layout plan will move).
- Add b1_u02_ex12_colour_family to gemini_sheets/sheets.json; tell John it is one extra image.
- New Chinese for the later language review: B3U5 item 2 lines 1–3, B3U6 item 1 headings, B3U5 take-home day 3, B2U6 take-home day 3, B4U6 item 15 answer[1], B4U4 item 15 note.
