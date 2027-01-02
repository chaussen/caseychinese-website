#!/usr/bin/env python3
"""Print copies of a book's pictures: paper colour removed, edges soft.

usage: python3 soften_images.py --book 1
Reads bookN/images/<id>.png (never changed) and writes bookN/images_print/<id>.png
with a transparent background. The cover and the unit openers are left as they
are: openers keep their paper and get a brushed lower edge in render_design.py.
"""
import hashlib, json, os, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {'cover', 'opener'}


def paper_by_column(a):
    """paper colour for each column, read from the top and bottom rows (panels of
    one composite picture can sit on different paper tones)"""
    h, w, _ = a.shape
    n = max(3, h // 16)
    edge = np.concatenate([a[:n], a[-n:]], axis=0)
    chroma = edge.max(axis=2) - edge.min(axis=2)
    light = (edge.min(axis=2) > 185) & (chroma < 62)
    overall = np.median(edge[light], axis=0) if light.any() else np.array([250., 247., 238.])
    cols = np.empty((w, 3))
    for x in range(w):
        px = edge[:, x][light[:, x]]
        cols[x] = np.percentile(px, 60, axis=0) if len(px) > n // 2 else overall
    k = max(3, w // 60) | 1
    pad = np.pad(cols, ((k // 2, k // 2), (0, 0)), mode='edge')
    cols = np.stack([np.convolve(pad[:, c], np.ones(k) / k, mode='valid') for c in range(3)], axis=1)
    return np.clip(cols, [215, 208, 188], 255)


def soften(src):
    im = Image.open(src).convert('RGBA')
    rgba = np.asarray(im).astype(float)
    a, a0 = rgba[:, :, :3], rgba[:, :, 3] / 255
    a = a * a0[:, :, None] + 255 * (1 - a0[:, :, None])
    h, w, _ = a.shape
    paper = paper_by_column(a)[None, :, :]
    lv = np.clip(a * (255.0 / (paper - 3)), 0, 255)
    dark = 255 - lv.min(axis=2)
    # background = paper-like pixels connected to the border; whites inside a
    # drawing (shirts, eyes, plates) stay solid
    m = Image.new('L', (w + 2, h + 2), 255)
    m.paste(Image.fromarray(np.where(dark < 26, 255, 0).astype(np.uint8)), (1, 1))
    ImageDraw.floodfill(m, (0, 0), 128)
    bg = np.asarray(m)[1:-1, 1:-1] == 128
    alpha = np.where(bg, np.clip((dark - 9) / 17, 0, 1), 1.0)
    # soft edge: the outer 6% fades, so a wash that runs off the picture has no hard line
    f = max(2, round(0.06 * min(w, h)))
    rx = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1]) / f, 0, 1)
    ry = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / f, 0, 1)
    alpha = alpha * np.outer(ry * ry * (3 - 2 * ry), rx * rx * (3 - 2 * rx))
    out = np.dstack([np.where(alpha[:, :, None] > 0, lv, 255), alpha * 255])
    return Image.fromarray(out.round().astype(np.uint8), 'RGBA')


def brush_edge(w=2551, h=106, seed=7):
    """white, ragged along the top like the end of a dry brush stroke: laid over
    the foot of an opener picture, 216 x 9 mm at 300 dpi"""
    rng = np.random.default_rng(seed)

    def noise(step, amp):
        pts = rng.uniform(-1, 1, w // step + 2)
        return amp * np.interp(np.arange(w) / step, np.arange(len(pts)), pts)

    line = h * 0.52 + noise(420, h * 0.16) + noise(90, h * 0.11) + noise(17, h * 0.07) + noise(4, h * 0.035)
    y = np.arange(h)[:, None]
    alpha = np.clip((y - line) / 2.5 + 0.5, 0, 1)
    # a few dry streaks just above the edge
    streak = (np.clip(noise(60, 1.6), 0, 1) * np.clip(noise(3, 1.4), 0, 1))[None, :]
    near = np.clip(1 - (line - y) / (h * 0.2), 0, 1) * (y < line)
    alpha = np.maximum(alpha, near * streak * 0.8)
    rgba = np.full((h, w, 4), 255, np.uint8)
    rgba[:, :, 3] = (alpha * 255).round().astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA')


def main():
    book = int(sys.argv[sys.argv.index('--book') + 1]) if '--book' in sys.argv else 1
    root = os.path.join(HERE, f'book{book}')
    man = json.load(open(os.path.join(root, 'illustrations', 'manifest.json')))
    out = os.path.join(root, 'images_print')
    os.makedirs(out, exist_ok=True)
    n = 0
    made = {}  # picture id -> sha256 of the source its print copy was made from
    for e in man['images']:
        src = os.path.join(root, 'images', e['id'] + '.png')
        if e['placement'] in SKIP or not os.path.exists(src):
            continue
        soften(src).save(os.path.join(out, e['id'] + '.png'), optimize=True)
        made[e['id']] = hashlib.sha256(open(src, 'rb').read()).hexdigest()
        n += 1
    with open(os.path.join(out, 'sources.json'), 'w') as f:
        json.dump(made, f, indent=1, sort_keys=True)
        f.write('\n')
    brush_edge().save(os.path.join(out, 'brush_edge.png'), optimize=True)
    print(f'{n} print copies and the opener brush edge written to {out}')


if __name__ == '__main__':
    main()
