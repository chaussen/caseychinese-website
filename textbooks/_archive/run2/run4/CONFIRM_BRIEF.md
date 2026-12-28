# Run 4 · confirm round (one book per reader)

Read /home/user/run4/REVIEW_COMMON.md first (context, files, severity, rules). You are an independent reader who wrote none of this. Book N was rewritten, reviewed by three reviewers (language, design, curriculum; /home/user/run4/review1/*_bN.* and curriculum.md), then fixed. Fix report: /home/user/run4/out_bN/fix1_report.md; strings changed in the fix: /home/user/run4/out_bN/changed_fix1.jsonl. Current book: /home/user/run4/work_bN/textbooks/content_bN.json; records /home/user/run4/work_bN/textbooks/vcaa/units/.

Do all three lanes, in this order:
1. **Verify every A and B disposition** in fix1_report.md against the book as it now stands: is the finding really fixed; is each "answered" reason sound?
2. **Language**: read every string in changed_fix1.jsonl (these have had no language review yet) and the items they belong to. Natural, idiomatic, correct, right register; John's wording rulings; pinyin style (Book 1); answer keys right.
3. **Design and curriculum on the new and changed items**: can each be done and marked as printed; no repeats in the unit; kind labels true to what the student does (a role-play labelled as a listening item to satisfy a counting check is a mislabel: say so); exercise_map claims true; no curriculum wording on student pages; no two units with the same kind sequence; keys not visible on the page.
4. Run in /home/user/run4/work_bN/textbooks: python3 exercise_check.py --book N; python3 vcaa_check.py N; python3 validate_governance.py content_bN.json; python3 cfcs_ladder_check.py; python3 pedagogy_check.py; /home/user/venv-py/bin/python r6_structure_check.py; /home/user/venv-py/bin/python pinyin_sync.py content_bN.json.

Write /home/user/run4/confirm1/confirm_bN.md and confirm_bN.jsonl ({"locator","severity","issue","current","wanted"} with exact wanted text). End the md with a verdict line: PASS (no A, every B fixed or soundly answered) or NOT YET with the count of open A and B.
