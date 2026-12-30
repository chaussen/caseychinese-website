"""Quick preview: only the named exercises, in the book's own styles, with no page planning.

    python design/preview.py OUT.pdf 1:1-3 2:2 3:w      (unit:exercise numbers or a range; w = 拓展写作)

Page breaks here are not the book's. Run render_design.py for the real pages.
"""
import logging
import os
import sys

from lxml import html as lx
from weasyprint import HTML

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_design as R   # noqa: E402


def wanted(args):
    want = {}
    for a in args:
        unit, spec = a.split(':')
        for part in spec.split(','):
            lo, _, hi = part.partition('-')
            want.setdefault(int(unit), set()).update(['w'] if lo == 'w' else range(int(lo), int(hi or lo) + 1))
    return want


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    out, want = argv[0], wanted(argv[1:])
    R.setup(1)
    R.G['ONLY'] = set(want)
    root = lx.fromstring(R.build_html(None))
    keep = set()
    missing = []
    for unit, numbers in want.items():
        for n in sorted(numbers, key=str):
            found = root.xpath(f'//div[@id="w{unit}"]' if n == 'w' else f'//div[@id="x{unit}-{n}"]')
            if not found:
                missing.append(f'{unit}:{n}')
            for el in found:
                keep.update(el.iter())
                keep.update(el.iterancestors())
    if missing:
        sys.exit('no such exercise: ' + ', '.join(missing))
    body = root.find('body')
    drop = [el for el in body.iter() if el not in keep and el is not body and el.getparent() in keep | {body}
            and el.tag not in ('style', 'svg', 'defs')]
    for el in drop:
        el.getparent().remove(el)
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    logging.getLogger('fontTools').setLevel(logging.ERROR)
    doc = HTML(string=lx.tostring(root, encoding='unicode'), base_url=R.G['DIR'] + os.sep).render()
    doc.write_pdf(out)
    print(f'wrote {out}: {len(doc.pages)} page(s)')


if __name__ == '__main__':
    main(sys.argv[1:])
