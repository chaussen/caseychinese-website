#!/usr/bin/env python3
"""An A4 copy of a design PDF, without its 3 mm bleed.

    python3 design/trim_a4.py IN.pdf OUT.pdf

The print PDF has a 216 x 303 mm page box with an A4 TrimBox. Here every page box is set to that TrimBox, so the
page opens and prints at 210 x 297 mm. Nothing is scaled. Keep the untrimmed file for a printer that wants bleed.
"""
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

A4 = (595.276, 841.89)      # pt


def main(argv):
    if len(argv) != 2:
        sys.exit(__doc__)
    w = PdfWriter(clone_from=PdfReader(argv[0]))
    for k, p in enumerate(w.pages, 1):
        t = p.trimbox
        size = float(t.width), float(t.height)
        if any(abs(a - b) > 1 for a, b in zip(size, A4)):
            sys.exit(f'page {k}: the TrimBox is {size[0]:.1f} x {size[1]:.1f} pt, not A4; nothing written')
        # exactly A4 (the TrimBox may be a hundredth of a point off), centred on the TrimBox
        cx, cy = (float(t.left) + float(t.right)) / 2, (float(t.bottom) + float(t.top)) / 2
        box = [round(v, 3) for v in (cx - A4[0] / 2, cy - A4[1] / 2, cx + A4[0] / 2, cy + A4[1] / 2)]
        for name in ('mediabox', 'cropbox', 'bleedbox', 'trimbox', 'artbox'):
            setattr(p, name, RectangleObject(box))
    w.write(argv[1])
    print(f'wrote {argv[1]}: {len(w.pages)} pages, all A4')


if __name__ == '__main__':
    main(sys.argv[1:])
