"""Is there room to write? Counts the squares on the built Book 1 page (run render_design.py --html-only first).

Units 1-5: every sentence a child writes gets at least MIN squares, and every 拓展写作 frame at least as many
as its sentence starters need (their own characters and marks, plus four a blank). Trace rows are left out.
"""
import json
import os
import re
import sys

from lxml import html as lx

HERE = os.path.dirname(os.path.abspath(__file__))
MIN = 10                                     # 我不是澳大利亚人。 is nine
sq = lambda el: len(el.xpath('.//span[contains(concat(" ",@class," ")," tz ")]'))


def main():
    root = lx.parse(os.path.join(HERE, 'book1', 'book1_design.html')).getroot()
    with open(os.path.join(HERE, '..', 'content_b1.json'), encoding='utf-8') as f:
        units = json.load(f)['bands'][0]['units']
    bad, seen = [], 0
    for n, u in enumerate(units[:5], 1):
        for ex in root.xpath(f'//div[starts-with(@id,"x{n}-") and contains(@class,"kind-write_sentence")]'):
            for k, li in enumerate(ex.xpath('.//li[contains(@class,"si")]'), 1):
                if li.xpath('.//*[contains(@class,"tz-trace")]') or not sq(li):
                    continue
                seen += 1
                if sq(li) < MIN:
                    bad.append(f'{ex.get("id")} sentence {k}: {sq(li)} squares, needs {MIN}')
        w = next(b for b in u['blocks'] if b['type'] == 'extension').get('writing_task') or {}
        sc = w.get('scaffold_zh') or []
        sc = sc.split('\n') if isinstance(sc, str) else sc
        need = sum(len(re.sub(r'[（(][^）)]*[）)]|＿+|……', '', s)) + 4 * len(re.findall(r'＿+|……', s)) for s in sc)
        have = sum(sq(el) for el in root.xpath(f'//div[@id="w{n}"]'))
        seen += 1
        if not w.get('cells') and have < need:           # a hand-set 'cells' count is a decision already made
            bad.append(f'w{n}: {have} squares, the frame needs about {need}')
    for b in bad:
        print('FAIL', b)
    print(f'writing_space_check: {seen} writing places, {len(bad)} failure(s)')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
