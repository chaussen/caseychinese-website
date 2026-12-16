#!/usr/bin/env python3
"""Aggregate the eight hot-pass judgment files into a compact digest.

Read-only. Prints counts per book and every non-OK locator with its evidence.
"""
import json
import os
from collections import Counter

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_r6_exercise_audit')


def main():
    total = Counter()
    rows = []
    for b in range(1, 5):
        for p in (1, 2):
            path = os.path.join(BASE, f'judge_b{b}_p{p}.json')
            if not os.path.exists(path):
                print(f'MISSING judge_b{b}_p{p}.json')
                continue
            d = json.load(open(path, encoding='utf-8'))
            for u, items in d.items():
                assert set(items) == {str(i) for i in range(1, 13)}, (path, u, set(items))
                for n, rec in items.items():
                    v = rec['v']
                    total[v] += 1
                    if v != 'OK':
                        rows.append((f'B{b}{u}#{n}', v, rec.get('s', '')))
    print('COUNTS', dict(total), 'TOTAL', sum(total.values()))
    for loc, v, s in rows:
        print(f'{loc:10s} {v:16s} {s}')


if __name__ == '__main__':
    main()
