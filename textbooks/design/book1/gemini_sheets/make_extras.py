#!/usr/bin/env python3
"""Book 1 pictures made without Gemini (run 7, 24 Dec 2026).

- b1_u03_ex07_bar_chart: an empty bar-chart grid, six columns of ten squares, a colour dot under each
  (red, yellow, green, blue, white, black), exactly as the manifest scene says. A diagram is exact in code.
- b1_u07_ex07_plan, b1_u07_ex12_plan: a classroom plan from above (blackboard on the top wall, teacher's
  desk, three rows of two desks with chairs, door in the bottom wall). Same picture for both items.
- b1_u05_ex07_animals: the four finished Unit 5 picture cards (bird, horse, fish, cat) side by side.
- b1_u06_ex08_kele_cola: the cola card, once it exists.

Plain ink lines on the cards' rice-paper colour, no text. usage: python3 make_extras.py IMAGE_DIR
"""
import os, sys, shutil, random
from PIL import Image, ImageDraw

D = sys.argv[1]
PAPER = (242, 238, 227)
INK = (52, 46, 42)
random.seed(7)


def wob(d, pts, w=4):
    """a slightly uneven brush line through the points"""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5 // 40))
        prev = (x0, y0)
        for k in range(1, n + 1):
            t = k / n
            p = (x0 + (x1 - x0) * t + (random.uniform(-.8, .8) if k < n else 0),
                 y0 + (y1 - y0) * t + (random.uniform(-.8, .8) if k < n else 0))
            d.line([prev, p], fill=INK, width=w + random.choice((0, 0, 1)))
            prev = p


def rect(d, x0, y0, x1, y1, w=4):
    wob(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w)


def bar_chart(path, W=1039, H=780):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    cols, rows = 6, 10
    cell = 56; gap = 50
    tw = cols * cell + (cols - 1) * gap
    x0 = (W - tw) // 2; y_base = 640
    for c in range(cols):
        x = x0 + c * (cell + gap)
        for r in range(rows):
            y = y_base - (r + 1) * cell
            rect(d, x, y, x + cell, y + cell, 3)
    wob(d, [(x0 - 30, y_base + 2), (x0 + tw + 30, y_base + 2)], 5)
    dots = [(200, 58, 46), (236, 190, 52), (88, 160, 96), (62, 104, 178), (255, 255, 255), (30, 28, 26)]
    for c, col in enumerate(dots):
        cx = x0 + c * (cell + gap) + cell // 2; cy = y_base + 50
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=col, outline=(150, 145, 138) if col == (255, 255, 255) else col, width=4)
    im.save(path)


def plan(path, W=1039, H=780):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    L, T, R, B = 150, 70, 890, 720
    door = (L + 30, L + 130)   # bottom-left, clear of the desks
    wob(d, [(door[0], B), (L, B), (L, T), (R, T), (R, B), (door[1], B)], 6)
    d.arc([door[0] - (door[1] - door[0]), B - (door[1] - door[0]), door[1], B + (door[1] - door[0])], 270, 360, fill=INK, width=3)
    wob(d, [(door[0], B), (door[0], B - (door[1] - door[0]))], 4)
    d.rectangle([L + 160, T + 8, R - 160, T + 30], fill=(74, 108, 92))       # blackboard on the top wall
    rect(d, (L + R) // 2 - 100, T + 85, (L + R) // 2 + 100, T + 150, 4)      # teacher's desk
    d.ellipse([(L + R) // 2 - 22, T + 158, (L + R) // 2 + 22, T + 202], outline=INK, width=3)
    dw, dh = 150, 60
    xs = [(L + R) // 2 - 70 - dw, (L + R) // 2 + 70]
    for r in range(3):
        y = T + 240 + r * 140
        for x in xs:
            rect(d, x, y, x + dw, y + dh, 4)
            cx = x + dw // 2
            rect(d, cx - 24, y + dh + 8, cx + 24, y + dh + 42, 3)            # chair behind each desk
    im.save(path)


def animals(path, W=2126, H=945):
    ids = ['b1_u05_card_niao_bird', 'b1_u05_card_ma_horse', 'b1_u05_card_yu_fish', 'b1_u05_card_mao_cat']
    im = Image.new('RGB', (W, H), PAPER)
    s = 470; gap = (W - 4 * s) // 5
    for k, i in enumerate(ids):
        c = Image.open(os.path.join(D, i + '.png')).convert('RGB').resize((s, s), Image.LANCZOS)
        im.paste(c, (gap + k * (s + gap), (H - s) // 2))
    im.save(path)


bar_chart(os.path.join(D, 'b1_u03_ex07_bar_chart.png'))
plan(os.path.join(D, 'b1_u07_ex07_plan.png'))
shutil.copy(os.path.join(D, 'b1_u07_ex07_plan.png'), os.path.join(D, 'b1_u07_ex12_plan.png'))
animals(os.path.join(D, 'b1_u05_ex07_animals.png'))
cola = os.path.join(D, 'b1_u06_card_kele_cola.png')
if os.path.exists(cola):
    shutil.copy(cola, os.path.join(D, 'b1_u06_ex08_kele_cola.png'))
print('made: bar chart, classroom plan (x2), animal strip' + (', cola' if os.path.exists(cola) else ''))
