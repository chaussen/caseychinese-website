#!/usr/bin/env python3
"""Does any exercise, 拓展阅读 or 拓展写作 run over a page turn (from an odd page to the even page behind it),
or does a 拓展 exercise or a sentence-writing exercise break over two pages at all? And on any page break:
does a sub-item part from its ticks, options or boxes, or is one sub-item left alone on the next page?
(John, 2 Jan 2027: Book 1 U3 items 15 and 19.)

    python3 design/page_turn_check.py --book 1

Lays the book out from its saved plan (bookN/layout_plan.json) as the PDF is laid out, and writes nothing. A full
render makes the same check on its own pages. Exit code 1 when something does. To fix one, keep the item whole or
move a page break in bookN/plan_seeds.json, then render again.
"""
import logging
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_design as R


def broken(facts):
    """(page, item) for each exercise that must stay whole (render_design.kept_whole) and stands on two pages."""
    whole = {f'x{u["unit_number"]}-{i["n"]}' for u in R.G['BD']['units'] for b in u['blocks']
             if b['type'] == 'exercises' for i in b['items'] if R.kept_whole(i)}
    return [(q, i) for q in range(1, len(facts)) for i in sorted(facts[q - 1]['ids'] & facts[q]['ids'] & whole, key=R._nat)]


def apart(facts):
    """(item, source) for each exercise that names another (第N题) and starts where its reader cannot see it: not on the
    page where that one ends, nor on the page facing it (an even page and the odd page after it). `follows` counts as
    naming. The child's own card, table or drawing is still on another page, so it is no exemption (John, 1 Jan 2027);
    only ref_apart: printed_here, where the item prints what it needs itself, is one."""
    pages = {}
    for p, f in enumerate(facts, 1):
        for i in f['ids']:
            pages.setdefault(i, []).append(p)
    out = []
    for u in R.G['BD']['units']:
        for b in u['blocks']:
            for i in b['items'] if b['type'] == 'exercises' else []:
                named = [_cn(m) for m in re.findall(r'第([一二三四五六七八九十]+)题', i.get('prompt_zh') or '')]
                if i.get('ref_apart') == 'printed_here':
                    continue
                if i.get('follows'):
                    named = sorted(set(named) | {i['follows']})
                for src in named:
                    x, s = (f'x{u["unit_number"]}-{k}' for k in (i['n'], src))
                    a, c = pages.get(s), pages.get(x)
                    if src != i['n'] and (not a or not c or not (a[-1] == c[0] or a[-1] // 2 == c[0] // 2)):
                        out.append((f'{x} p{c and c[0]}', f'{s} p{a and a[-1]}'))
    return out


def _cn(s):
    digits = '零一二三四五六七八九十'
    a, t, c = s.partition('十')
    return (digits.index(a) if a else 1) * 10 + (digits.index(c) if c else 0) if t else digits.index(s)


def sub_items(doc):
    """{(item id, sub-item number): {page: (has a line to read, has a row of squares)}} for every exercise sub-item."""
    out, order = {}, {}

    def walk(box, page, item, sub):
        el = getattr(box, 'element', None)
        if el is not None:
            eid = el.get('id') or ''
            if re.fullmatch(r'x\d+-\d+', eid):
                item = eid
            if el.tag == 'li' and 'si' in (el.get('class') or '').split() and item:
                seen = order.setdefault(item, [])
                if el not in seen:
                    seen.append(el)
                sub = (item, seen.index(el) + 1)
        if sub and type(box).__name__ in ('LineBox', 'BlockReplacedBox', 'InlineReplacedBox'):
            line, rows = out.setdefault(sub, {}).get(page, (False, False))
            out[sub][page] = (True, rows)
        if sub and el is not None and 'tz' in (el.get('class') or '').split():
            line, rows = out.setdefault(sub, {}).get(page, (False, False))
            out[sub][page] = (line, True)
        for c in getattr(box, 'children', ()) or ():
            walk(c, page, item, sub)

    for p, page in enumerate(doc.pages, 1):
        walk(page._page_box, p, None, None)
    return out


def parted_subs(subs):
    """(page, message). A writing frame may run on by whole rows once its sentence and first row stand together."""
    out, items = [], {}
    for (item, k), pages in subs.items():
        for p in pages:
            items.setdefault(item, {}).setdefault(p, set()).add(k)
        if len(pages) > 1:
            first = pages[min(pages)]
            writing = any(rows for _, rows in pages.values())
            if not writing or not first[1]:
                out.append((min(pages), f'{item} sub-item ({k}) is split from its ticks, options or squares'))
    for item, pages in items.items():
        total = len(set().union(*pages.values()))
        if total >= 3 and len(pages) > 1:
            for p in sorted(pages):
                if len(pages[p]) == 1 and (p == min(pages) or pages[p] - pages.get(p - 1, set())):
                    out.append((p, f'{item} leaves sub-item ({min(pages[p])}) alone on its page'))
    return out


def boxes_over(facts, subs):
    """(page, message) for an exercise that runs on to the next page with no numbered sub-item there: a lone box or line
    under no instruction (Book 1 U8 item 6)."""
    pages = {}
    for p, f in enumerate(facts, 1):
        for i in f['ids']:
            if re.fullmatch(r'x\d+-\d+', i):
                pages.setdefault(i, []).append(p)
    with_sub = {(item, p) for (item, _), on in subs.items() for p in on}
    return [(p, f'{item} runs on here with no numbered sub-item') for item, on in pages.items()
            for p in sorted(on)[1:] if (item, p) not in with_sub]


def spills(doc):
    """(page, class, mm, text) for text in a table cell that runs past the cell's edge, into its neighbour."""
    from weasyprint.formatting_structure import boxes as B

    def walk(box):
        yield box
        for c in getattr(box, 'children', ()) or ():
            yield from walk(c)
    out = []
    for p, page in enumerate(doc.pages, 1):
        for cell in walk(page._page_box):
            if isinstance(cell, B.TableCellBox):
                right = cell.border_box_x() + cell.border_width()
                over = [(t.position_x + t.width - right, t.text) for t in walk(cell) if isinstance(t, B.TextBox) and t.text.strip()]
                worst, text = max(over, default=(0, ''))
                if worst > 3.8:                       # 1 mm
                    el = cell.element
                    out.append((p, el.get('class') if el is not None else None, round(worst * 25.4 / 96, 1), text[:30]))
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
    subs = sub_items(doc)
    orphans = parted_subs(subs) + boxes_over(R.page_facts(doc), subs)
    for p, message in orphans:
        print(f'  FAIL p{p}: {message}')
    with open(R.G['OUT_HTML'], encoding='utf-8') as f:
        twice = len(re.findall(r'class="rb"><span class="hz hzi"', f.read()))        # 例子 lìzi lìzi
    if twice:
        print(f'  FAIL {twice} small tag(s) print their reading twice')
    over = spills(doc)
    for p, cls, mm, text in over:
        print(f'  FAIL p{p}: {text!r} runs {mm} mm out of its cell ({cls})')
    print(f'page_turn_check: {len(bad) + len(split) + len(parted) + len(over) + len(orphans) + bool(twice)} failure(s)')
    return 1 if bad or split or parted or over or orphans or twice else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
