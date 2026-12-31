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
    print(f'page_turn_check: {len(bad) + len(split)} failure(s)')
    return 1 if bad or split else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
