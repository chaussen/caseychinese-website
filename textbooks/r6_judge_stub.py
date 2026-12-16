#!/usr/bin/env python3
"""Round 6 hot-pass helper: print a cold answer next to the stored key.

Read-only. For the reviewer, not for printing. Usage:
    python3 r6_judge_stub.py BOOK UNIT
"""
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))


def main():
    if len(sys.argv) != 3:
        sys.exit('usage: r6_judge_stub.py BOOK UNIT  (BOOK 1-4, UNIT 1-8)')
    b, u = int(sys.argv[1]), int(sys.argv[2])
    d = json.load(open(os.path.join(BASE, f'content_b{b}.json'), encoding='utf-8'))
    unit = next(x for x in d['bands'][0]['units'] if x['unit_number'] == u)
    cold = json.load(open(os.path.join(BASE, '_r6_exercise_audit', f'cold_b{b}.json'), encoding='utf-8'))[f'U{u}']
    ex = next(x for x in unit['blocks'] if x['type'] == 'exercises')
    out = []
    for it in ex['items']:
        n = str(it['n'])
        out.append({
            'n': n,
            'kind': it.get('kind'),
            'prompt_zh': it.get('prompt_zh'),
            'stems': it.get('stem_zh') or it.get('questions_zh'),
            'cold_answer': cold.get(n),
            'stored_answer': it.get('answer'),
            'stored_note': it.get('answer_note'),
            'script_zh': it.get('script_zh'),
            'options': it.get('options'),
        })
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
