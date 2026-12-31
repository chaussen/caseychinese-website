#!/usr/bin/env python3
"""In the 会认字 section of a V3 unit every character is printed once, and every character of the two data lists
(characters_core.recognise_row and extension.cards) is there."""
import json, os, re, sys
from collections import Counter
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.dirname(HERE)


def main():
    soup = BeautifulSoup(open(os.path.join(HERE, 'book1', 'book1_design.html'), encoding='utf-8').read(), 'lxml')
    book = json.load(open(os.path.join(TB, 'content_b1.json'), encoding='utf-8'))
    fails = []
    for u in (x for band in book['bands'] for x in band['units']):
        n = u['unit_number']
        B = {b['type']: b for b in u['blocks']}
        want = list(B['characters_core']['recognise_row']) + [c['character'] for c in B['extension']['cards']]
        got = Counter()
        for i in (f'rg{n}', f'rg{n}b', f'wm{n}'):
            box = soup.find(id=i)
            if box is None:
                continue
            for cell in box.select('td.rk-g, td.wm-c'):
                got[re.sub(r'\s.*', '', cell.find('svg')['aria-label']) if cell.find('svg') else cell.get_text().strip()[:1]] += 1
        for ch, k in got.items():
            if k > 1:
                fails.append(f'U{n}: {ch} is printed {k} times')
        for ch in want:
            if ch not in got:
                fails.append(f'U{n}: {ch} is missing')
    for f in fails:
        print('FAIL', f)
    print(f'print_once_check: {len(fails)} failures')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
