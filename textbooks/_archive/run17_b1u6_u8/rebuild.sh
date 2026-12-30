set -e
cd /home/user/caseychinese-website/textbooks
git reset -q
git checkout -q f8872d0 -- content_b*.json vcaa recognise_schedule.json character_progression_v2.json design/book1 design/strokes support_approved.json support_pinyin.json exercise_design_waivers.json
git reset -q
sed -i 's/"B1U3|3|17|/"B1U3|4|17|/; s/"B1U1|19|22|/"B1U1|21|24|/' exercise_design_waivers.json
/home/user/venv-py/bin/python _archive/run16_b1u1_u3/patch_b1u123.py
/home/user/venv-py/bin/python _archive/run17_b1u6_u8/patch_b1u678.py
/home/user/venv-py/bin/python _archive/run17_b1u6_u8/openers.py
bash /home/user/checks.sh > /home/user/checks.log 2>&1 || true
/home/user/venv-py/bin/python render_r5.py --teacher >/dev/null 2>&1
git checkout -q 25e35f2 -- design/book1/layout_plan.json
/home/user/venv-py/bin/python design/render_design.py --book 1 --html-only > /home/user/htmlonly.log 2>&1
git reset -q
grep "FAIL\|ERROR\|ailure\|selftest" /home/user/checks.log
/home/user/venv-py/bin/python design/item_fields_check.py | tail -2
