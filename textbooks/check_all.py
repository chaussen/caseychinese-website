#!/usr/bin/env python3
"""Runs every CFCS check and says which failed or could not run. Changes no file.

    cd textbooks && python3 check_all.py            # all four books
Not included: pinyin_sync / build_backmatter / render_r5 (they write files; run them first after a content
edit) and pedagogy_check (it locates places for a reader; it is not a pass/fail).
A check that cannot run (missing module, missing render) counts as NOT RUN, never as a pass.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKS = [f'validate_governance.py content_b{n}.json' for n in range(1, 5)] + [
    'promotion_check.py', 'r5_check.py', 'writing_plan_check.py', 'level_marks_check.py', 'answer_check.py',
    'instruction_check.py', 'radical_check.py', 'exercise_check.py --selftest', 'exercise_check.py',
    'vcaa_check.py 1 2 3 4', 'r6_structure_check.py', 'cfcs_ladder_check.py --strict',
    'exercise_page_check.py --selftest', 'exercise_page_check.py',
    # these read rendered HTML: after a content edit they judge the OLD pages until the render is redone
    'page_reading_check.py', 'design/item_fields_check.py', 'design/print_once_check.py',
    'design/writing_space_check.py', 'design/page_turn_check.py --book 1', 'design/print_copy_check.py --book 1',
]


def main():
    bad = []
    for cmd in CHECKS:
        p = subprocess.run([sys.executable, *cmd.split()], cwd=HERE, capture_output=True, text=True)
        out = (p.stdout + p.stderr).strip()
        missing = re.search(r"(ModuleNotFoundError: .*|FileNotFoundError: .*)", out)
        state = 'NOT RUN' if missing else ('ok' if p.returncode == 0 else 'FAIL')
        if state == 'ok' and re.search(r'[1-9]\d* advisory without a verdict', out):
            state = 'OPEN'  # passes, but a reader still has to judge some items
        note = missing.group(1) if missing else (out.splitlines()[-1] if out else '')
        print(f'{state:8}{cmd:48}{note[:110]}')
        if state != 'ok':
            bad.append(cmd)
    print(f'\n{len(CHECKS) - len(bad)} of {len(CHECKS)} passed' + (f'; look at: {", ".join(bad)}' if bad else ''))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
