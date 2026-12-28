# Run 6 · layout fix round 2 (Books 1 and 4) — layout engineer

Read /home/user/run6/LAYOUT6_BRIEF.md (rules, files you may edit, how to render; ignore its Continuation section) and your predecessor's notes /home/user/run6/layout_fixes_r6.md. The independent reviewer did NOT sign: /home/user/run6/layout_review_r6.md and layout_review_r6.jsonl. Current state is committed in the repo (413b0d9).

Fix the 20 L-B findings outside the run-lead rule, by cause, in the renderer (not page by page):
1. Card text touching the writing row on 6 Book 1 cards (pp. 20, 25, 56, 92, 104 (包, worst), 139): keep the gap the design system sets between the card's text and its 田字格 row.
2. 字源 text starting in column 2 instead of under the card head on 4 Book 4 cards (pp. 38, 63, 82, 94): the cc-flow cards must start their text under the head and run on.
3. One tile or card alone on a row in 4 Book 1 items (pp. 45, 95 ×2, 131): balance the rows.
4. Pinyin set in Kai instead of the pinyin font on 6 Book 1 pages (pp. 32, 66, 95, 99, 117, 131): find the rule that misses and fix it.
Take cheap L-C findings too. Do not bring back any L-A, page-fill problem or other finding the review cleared.

After your last change, full renders of both books (not --from-plan), `python3 textbooks/vcaa_check.py 1 4` at 0 fail, and check each of the 20 locations on the new render (page numbers may move; find them by content). Write /home/user/run6/layout_fixes_r6b.md (each finding: cause, change, where it now sits and how it looks). Reply under 100 words.
