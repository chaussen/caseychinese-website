# Run 5 · second fix pass (all four books, one worker)

Read /home/user/run4/AUTHOR_BRIEF.md (rules, records, checks) and /home/user/run5/REVIEW5_COMMON.md for context. Work directly in /home/user/caseychinese-website/textbooks/ (the run lead has committed the current state; never run git). Edit only content_b1.json … content_b4.json, vcaa/units/*.json, vcaa/CFCS_Progression_Spine_B2_B3.md, design/render_design.py (only for the Book 1 U2 item 12 finding) and design/book1/illustrations/prompts.csv (only to add the one picture row). Never edit character_progression_v2.json or the ledger, never call any mcp__hearthbot__ tool.

Findings: /home/user/run5/confirm/confirm_b1.jsonl … confirm_b4.jsonl (details in confirm_bN.md). Fix every A and B with the wanted text (or better, if the wanted text breaks a check: say why); take every C that is cheap. The b4u01 item-16 finding appears in both confirm_b3 and confirm_b4: write it once, against B3U8 item 17 as it now stands. For the Book 1 renderer finding: make the draw_label colouring task print as the content says (pinyin on its instruction lines like other Book 1 lines; no writing row or empty drawing box it does not need) with the smallest change, then render only Book 1 U2 to check: `cd design && /home/user/venv-py/bin/python render_design.py --book 1 --help` shows the options; if a single-unit render is not available, check the generated HTML for that item instead of rendering the whole book.

Then run, until clean on all four books:
```
cd /home/user/caseychinese-website/textbooks
for n in 1 2 3 4; do python3 exercise_check.py --book $n; done
python3 vcaa_check.py 1 2 3 4
for n in 1 2 3 4; do python3 validate_governance.py content_b$n.json; done
python3 r5_check.py; python3 cfcs_ladder_check.py; python3 pedagogy_check.py
/home/user/venv-py/bin/python r6_structure_check.py
for n in 1 2 3 4; do /home/user/venv-py/bin/python pinyin_sync.py content_b$n.json; done
/home/user/venv-py/bin/python pinyin_gen.py --support content_b1.json content_b2.json content_b3.json content_b4.json
for n in 1 2 3 4; do python3 build_backmatter.py content_b$n.json; done   # twice; second run changes nothing
```
Write /home/user/run5/out_fix5b/report.md (each finding: locator, disposition, one line) and changed.jsonl (one object per changed student-facing string: locator, before, after, reason). Reply under 120 words.
