cd /home/user/caseychinese-website/textbooks; PY=/home/user/venv-py/bin/python
for n in 1 2 3 4; do $PY pinyin_sync.py content_b$n.json --fix | tail -1; done
for k in 1 2; do for n in 1 2 3 4; do $PY build_backmatter.py content_b$n.json >/dev/null; done; done
$PY pinyin_gen.py --support content_b*.json >/dev/null; for n in 1 2 3 4; do $PY pinyin_sync.py content_b$n.json --fix >/dev/null; done
for k in 1 2; do for n in 1 2 3 4; do $PY build_backmatter.py content_b$n.json >/dev/null; done; done
for n in 1 2 3 4; do $PY validate_governance.py content_b$n.json | grep "ERROR\|WARN" | head -30; done
for c in promotion_check r5_check writing_plan_check level_marks_check instruction_check exercise_check r6_structure_check cfcs_ladder_check; do echo "== $c"; $PY $c.py | grep "FAIL\|ailure\|TOTAL\|advisory" | head -30; done
$PY vcaa_check.py 1 2 3 4 | tail -5
for c in writing_plan_check level_marks_check; do $PY $c.py --selftest | tail -1; done; $PY design/item_fields_check.py | tail -8
