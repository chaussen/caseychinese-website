#!/usr/bin/env python3
"""A light copy of a design PDF for reading on screen: the same pages, type and layout, pictures at about half resolution.

    python3 design/review_copy.py IN.pdf OUT.pdf [scale 0.5] [quality 70]

Text, line art and page boxes are not touched. Print from the full file, never from this copy.
"""
import io
import sys
import zlib

from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, NumberObject, StreamObject


def raw(img, mode, w, h):
    return Image.frombytes(mode, (w, h), img.get_data())


def main(argv):
    if len(argv) not in (2, 3, 4):
        sys.exit(__doc__)
    scale, q = float(argv[2]) if len(argv) > 2 else .5, int(argv[3]) if len(argv) > 3 else 70
    w = PdfWriter(clone_from=PdfReader(argv[0]))
    masks = {id(m['/SMask'].get_object()) for m in w._objects if isinstance(m, StreamObject) and '/SMask' in m}
    n = skipped = 0
    for o in list(w._objects):
        if not isinstance(o, StreamObject) or o.get('/Subtype') != '/Image' or '/ColorSpace' not in o:
            continue
        if id(o) in masks:
            continue                                    # a mask: done with its picture below
        W, H, cs = int(o['/Width']), int(o['/Height']), o['/ColorSpace']
        if o.get('/Filter') == '/DCTDecode':
            im = Image.open(io.BytesIO(o._data)).convert('RGB')
        elif cs in ('/DeviceRGB', '/DeviceGray') and int(o.get('/BitsPerComponent', 8)) == 8:
            im = raw(o, 'RGB' if cs == '/DeviceRGB' else 'L', W, H)
        else:
            skipped += 1
            continue
        size = (max(1, round(W * scale)), max(1, round(H * scale))) if min(W, H) > 120 else (W, H)
        buf = io.BytesIO()
        im.resize(size, Image.LANCZOS).save(buf, 'JPEG', quality=q, optimize=True)
        sm = o.get('/SMask')
        if sm is not None:
            sm = sm.get_object()
            m = raw(sm, 'L', int(sm['/Width']), int(sm['/Height'])).resize(size, Image.LANCZOS)
            sm._data = zlib.compress(m.tobytes(), 9)
            sm[NameObject('/Filter')] = NameObject('/FlateDecode')
            sm[NameObject('/Width')], sm[NameObject('/Height')] = NumberObject(size[0]), NumberObject(size[1])
            sm.pop('/DecodeParms', None)
        o._data = buf.getvalue()
        o[NameObject('/Filter')] = NameObject('/DCTDecode')
        o[NameObject('/Width')], o[NameObject('/Height')] = NumberObject(size[0]), NumberObject(size[1])
        o.pop('/DecodeParms', None)
        n += 1
    w.write(argv[1])
    print(f'wrote {argv[1]}: {len(w.pages)} pages, {n} pictures made smaller, {skipped} left as they were')


if __name__ == '__main__':
    main(sys.argv[1:])
