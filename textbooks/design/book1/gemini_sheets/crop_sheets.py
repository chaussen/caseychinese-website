"""Cut Gemini sheets into the book's picture files.
usage: python3 crop_sheets.py sheets.json manifest.json SHEET_DIR OUT_DIR [--native]
SHEET_DIR holds one image per sheet, named <sheet>.png/.jpg (e.g. half_03.png).
Panels are found from the white gutters; if that fails the grid is split evenly.
Each panel is centre-cropped to its placement's aspect and resized up to at least
the manifest's pixel size (Lanczos); --native keeps each panel's own pixels (no upscaling: smaller files, same print). Output: OUT_DIR/<id>.png, reference sheets in OUT_DIR/reference/.
A sheet entry may carry "deframe": true, for panels with a drawn frame line: each panel is cut inside the line. Later sheets in the list overwrite earlier ones (fix sheets come last)."""
import json, sys, os, glob
from PIL import Image
import numpy as np
sheets = json.load(open(sys.argv[1]))['sheets']; man = json.load(open(sys.argv[2]))
src, out = sys.argv[3], sys.argv[4]; NATIVE = '--native' in sys.argv; os.makedirs(out + '/reference', exist_ok=True)
px = {x['id']: x['pixel_size'] for x in man['images']}
for r in man['reference_sheets']: px[r['id']] = [int(v) for v in r['size'].split('x')]
def bands(profile, n):
    """split positions along one axis using gutter (near-white) runs; fallback even split"""
    L = len(profile); white = profile > 0.985
    runs, i = [], 0
    while i < L:
        if white[i]:
            j = i
            while j < L and white[j]: j += 1
            runs.append((i, j)); i = j
        else: i += 1
    inner = [r for r in runs if r[0] > 0 and r[1] < L and (r[1]-r[0]) > L*0.006]
    inner.sort(key=lambda r: -(r[1]-r[0]))
    cuts = sorted(inner[:n-1])
    if len(cuts) == n-1:
        edges = [0] + [c for r in cuts for c in r] + [L]
        segs = [(edges[2*k], edges[2*k+1]) for k in range(n)]
    else:
        segs = [(round(k*L/n), round((k+1)*L/n)) for k in range(n)]
    out = []
    for a, b in segs:   # trim white margins inside each segment
        w = white[a:b]; nz = np.where(~w)[0]
        out.append((a + nz[0], a + nz[-1] + 1) if len(nz) else (a, b))
    return out
def deframe(a, x0, y0, x1, y1):
    """move each edge inward past any dark straight line (a drawn frame) in its outer 8%, plus a small margin"""
    def edge(prof, rev):
        idx = range(len(prof) - 1, -1, -1) if rev else range(len(prof))
        last = None
        for k, i in enumerate(idx):
            if k > len(prof) * .08: break
            if prof[i] < .80: last = k
        return 0 if last is None else last + 6
    p = a[y0:y1, x0:x1]
    t, b = edge(p.mean(axis=1), False), edge(p.mean(axis=1), True)
    l, r = edge(p.mean(axis=0), False), edge(p.mean(axis=0), True)
    return x0 + l, y0 + t, x1 - r, y1 - b
for s in sheets:
    f = [p for p in glob.glob(os.path.join(src, s['sheet'] + '.*'))]
    if not f: print('missing sheet', s['sheet']); continue
    im = Image.open(f[0]).convert('RGB'); a = np.asarray(im).astype(float).mean(axis=2) / 255
    rows, cols = s['grid']
    ys = bands(a.mean(axis=1), rows); xs = bands(a.mean(axis=0), cols)
    for k, i in enumerate(s['ids']):
        y0, y1 = ys[k // cols]; x0, x1 = xs[k % cols]
        if i not in px: print(s['sheet'], '->', i, 'skipped: no longer in the book'); continue
        if s.get('deframe'):      # panels with a drawn frame line: cut inside it on every side
            x0, y0, x1, y1 = deframe(a, x0, y0, x1, y1)
        p = im.crop((x0, y0, x1, y1)); W, H = px[i]; tr = W / H; w, h = p.size
        if w / h > tr: nw = round(h * tr); p = p.crop(((w-nw)//2, 0, (w-nw)//2 + nw, h))
        else: nh = round(w / tr); p = p.crop((0, (h-nh)//2, w, (h-nh)//2 + nh))
        if p.size[0] < W and not NATIVE: p = p.resize((W, H), Image.LANCZOS)
        dst = os.path.join(out, 'reference' if i.startswith('ref_') else '', i + '.png')
        p.save(dst); print(s['sheet'], '->', i, p.size)
