#!/usr/bin/env python3
"""Does any exercise, 拓展阅读 or 拓展写作 run over a page turn (from an odd page to the even page behind it),
or does a 拓展 exercise or a sentence-writing exercise break over two pages at all?

    python3 design/page_turn_check.py --book 1

Lays the book out from its saved plan (bookN/layout_plan.json) as the PDF is laid out, and writes nothing. A full
render makes the same check on its own pages. Exit code 1 when something does. To fix one, keep the item whole or
move a page break in bookN/plan_seeds.json, then render again.
"""
import logging
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_design as R


def broken(facts):
    """(page, item) for each exercise that must stay whole (render_design.kept_whole) and stands on two pages."""
    whole = {f'x{u["unit_number"]}-{i["n"]}' for u in R.G['BD']['units'] for b in u['blocks']
             if b['type'] == 'exercises' for i in b['items'] if R.kept_whole(i)}
    return [(q, i) for q in range(1, len(facts)) for i in sorted(facts[q - 1]['ids'] & facts[q]['ids'] & whole, key=R._nat)]


def apart(facts):
    """(item, source) for each exercise that must see an earlier one (needs_sight_of) and starts where it cannot: not on
    the page where the source ends, nor on the page facing it (an even page and the odd page after it)."""
    pages = {}
    for p, f in enumerate(facts, 1):
        for i in f['ids']:
            pages.setdefault(i, []).append(p)
    out = []
    for u in R.G['BD']['units']:
        for b in u['blocks']:
            for i in b['items'] if b['type'] == 'exercises' else []:
                if not i.get('needs_sight_of'):
                    continue
                x, s = (f'x{u["unit_number"]}-{k}' for k in (i['n'], i['needs_sight_of']))
                a, c = pages.get(s), pages.get(x)
                if not a or not c or not (a[-1] == c[0] or a[-1] // 2 == c[0] // 2):
                    out.append((f'{x} p{c and c[0]}', f'{s} p{a and a[-1]}'))
    return out


def main(argv):
    if len(argv) != 2 or argv[0] != '--book' or not argv[1].isdigit():
        sys.exit(__doc__)
    from weasyprint import HTML
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    R.setup(int(argv[1]))
    if not os.path.exists(R.G['OUT_HTML']):
        print(f'book {argv[1]}: no page design yet')
        return 0
    doc = HTML(filename=R.G['OUT_HTML'], base_url=R.G['DIR'] + os.sep).render()
    bad, runs = R.leaf_turns(R.page_facts(doc))
    print(f'book {argv[1]}: {len(doc.pages)} pages; running blocks over a page turn (allowed): {len(runs)}')
    for q, i in bad:
        print(f'  FAIL p{q}-{q + 1}: {i}')
    split = broken(R.page_facts(doc))
    for q, i in split:
        print(f'  FAIL p{q}-{q + 1}: {i} is one box or one writing task and breaks over two pages')
    parted = apart(R.page_facts(doc))
    for x, s in parted:
        print(f'  FAIL {x} has to be seen beside {s}')
    print(f'page_turn_check: {len(bad) + len(split) + len(parted)} failure(s)')
    return 1 if bad or split or parted else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
