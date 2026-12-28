# Run 4 · fix round 2 (one book per session)

Read /home/user/run4/AUTHOR_BRIEF.md (rules, workspace, checks) and /home/user/run4/FIX_BRIEF.md (round-1 method). An independent confirm reader has checked your book after round 1: /home/user/run4/confirm1/confirm_bN.md and confirm_bN.jsonl. Fix every A and B there (C where cheap). Its "NOT YET" items are the whole job.

Renderer changes made by the run lead since round 1 (use them; do not edit the renderer):
- `listen_point` now prints its `stem_zh` rows under the options (rows starting with ①… are not renumbered; pinyin-only rows print as pinyin).
- `listen_answer` with questions and no options now prints room to write each answer: Chinese character boxes sized from the answer, or two ruled lines when the item has `"answer_lang": "en"`.
- `"answer_lang": "en"` on `read_answer` and `write_sentence` gives ruled English lines instead of character boxes. Use it on every item whose answers are written in English. `questions_en` already prints with lines.

Kind labels must be true to what the student does. Relabel every item the confirm reader names as mislabelled (Book 1 U6 item 9 is a role-play: `ask_answer` or `speak`; Book 4 U6 item 10 and U8 item 7 are not translation). If a counting check (ladder open share, ED6 strand balance) then fails, do not relabel or pad to pass it: fix the design if a genuine change helps, otherwise leave it failing and report the exact row and numbers; the run lead decides about the rule.

Book 1 only: the picture list `design/book1/illustrations/manifest.json` in your copy: make every entry anchored to an exercise item (`anchor` like "exercises item 7 (…)") point at the right new item with a description that matches it, add entries for new items that need a picture (same fields as neighbouring entries; prompt in the manifest's ink-and-wash style, no text in pictures), and mark entries whose item is gone with "dropped_run4": true instead of deleting them. Book 4: do the same in `design/book4/illustrations/manifest.json` if any exercise-anchored entry is stale.

Stroke order of 有 (confirm reader B on U2 item 5): keep the note consistent with the book's own stroke card (横 first, from the stroke data the cards use) and list it for John to rule; do not change the card.

Return /home/user/run4/out_bN/fix2_report.md (every confirm finding with its disposition; any check still failing with numbers) and /home/user/run4/out_bN/changed_fix2.jsonl. All checks clean except any counting row you report. Final reply under 120 words.
