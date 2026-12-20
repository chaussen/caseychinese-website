#!/usr/bin/env python3
"""CFCS 中文课本 design render (series design system v2.0, round 2): student edition, A4.

    /home/user/venv-py/bin/python textbooks/design/render_design.py --book 1            # HTML + PDF
    /home/user/venv-py/bin/python textbooks/design/render_design.py --book 4 --html-only
    /home/user/venv-py/bin/python textbooks/design/render_design.py --book 4 --status   # which images exist

--book defaults to 1. Reads (never writes): textbooks/content_bN.json,
textbooks/design/bookN/illustrations/manifest.json, textbooks/design/bookN/images/<id>.png,
textbooks/design/strokes/stroke-data.json. Writes: textbooks/design/bookN/bookN_design.html and .pdf.

Rules (textbooks/design/DESIGN_SYSTEM.md): every word on the page comes from a typed content field,
except Design's fixed block headers and page furniture; pictures carry no text; answers, answer notes,
listening scripts, exercise purposes and teacher notes are never printed. Every learnable Chinese
string is set in Kaiti (checked by a scan of the HTML on every run). Every character card carries the
rainbow stroke-order cell, drawn here as static SVG exactly as the original stroke-cell.js draws it.
Every manifest image is placed at its anchor and its size class: the PNG if it exists, otherwise a
labelled placeholder box. The HTML is deterministic: the same inputs give byte-identical output.
"""
import collections
import colorsys
import html as _html
import json
import math
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))           # textbooks/design
TB = os.path.dirname(HERE)                                   # textbooks

sys.dont_write_bytecode = True             # write nothing outside textbooks/design
sys.path.insert(0, TB)
import render_r5 as r5                      # noqa: E402  (helpers only; never modified)
from pinyin_align import align              # noqa: E402

NBSP = '\u00a0'


def esc(s):
    return _html.escape(str(s if s is not None else ''), quote=True)


# --------------------------------------------------------------------------
# Series furniture: band colours (DESIGN_SYSTEM §2) and covers (§6.2)
# --------------------------------------------------------------------------
BANDS = {
    1: dict(book_zh='第一册', book_en='Book 1', pigment='朱', pig_py='zhū', pig_en='Cinnabar',
            title=[('启', 'qǐ'), ('蒙', 'méng')], subtitle='Band 1 · Foundation', years='Prep – Year 2',
            align=['Aligned to and exceeding VCAA Foundation–Level 2', 'F–10 Sequence v2.0'],
            ac='#C0432B', ad='#82210E', at='#FFEBE3', at2='#FFD5C5', ar='#E9BFB5'),
    2: dict(book_zh='第二册', book_en='Book 2', pigment='青', pig_py='qīng', pig_en='Celadon',
            title=[('初', 'chū'), ('级', 'jí')], subtitle='Band 2 · Elementary', years='Year 3 – 4',
            align=['Aligned to and exceeding VCAA Levels 3 & 4', 'F–10 Sequence v2.0'],
            ac='#217969', ad='#045248', at='#E1F5F0', at2='#C1EAE0', ar='#B7D1C9'),
    3: dict(book_zh='第三册', book_en='Book 3', pigment='靛', pig_py='diàn', pig_en='Indigo',
            title=[('中', 'zhōng'), ('级', 'jí')], subtitle='Band 3 · Intermediate', years='Year 5 – 6',
            align=['Aligned to and exceeding VCAA Levels 5 & 6', 'F–10 Sequence v2.0'],
            ac='#2D62AF', ad='#183E7D', at='#E6F1FF', at2='#CCE1FF', ar='#BAC9DF'),
    4: dict(book_zh='第四册', book_en='Book 4', pigment='黛', pig_py='dài', pig_en='Aubergine',
            title=[('高', 'gāo'), ('级', 'jí')], subtitle='Band 4 · Senior', years='Year 9 – 10',
            align=['Aligned to VCAA Levels 9 & 10 · F–10 Sequence v2.0', '读写作业 includes VCE-style preparation'],
            ac='#833A7B', ad='#5D2255', at='#FAEBF7', at2='#F3D5ED', ar='#D6BDCF'),
}
SCHOOL_EN = 'Casey Foundation Chinese School'
SCHOOL_ZH = [('凯', 'Kǎi'), ('西', 'xī'), ('中', 'Zhōng'), ('文', 'wén'), ('学', 'xué'), ('校', 'xiào')]
SERIES_LINE = '中文课本　CHINESE\u2002LANGUAGE\u2002SERIES'
COVER_EN = 'Chinese Language Textbook · Simplified · Putonghua'
NEUTRAL = dict(paper='#FDFAF6', paper2='#F7F4EE', paper3='#F0ECE5', ink='#2A241F', soft='#5C5550',
               faint='#8B8580', rule='#D9D3CC', rule2='#E6E2DC', halo='#FFFDF8')

# Sizes (§3.3): Book 1 is the youngest end, Book 4 the senior end. Books 2–3 provisional (B1 −1 / B4 +1).
SIZES = {
    1: dict(ruby=True, unit_zh=30, unit_en=15, tab_zh=14, tab_en=9.5, text=16, text_title=18, speaker=12,
            recite=20, cell=27, num_pt=7.5, card_py=13, card_en=9, ety_zh=10.5, ety_en=8, cmp=13, cmp_py=8.5,
            exs=13, rec_cell=13, rec_g=24, rec_py=9, voc_w=15, voc_py=9.5, voc_en=8.5, prompt=14, prompt_en=8.5,
            stem=15, cult=14, cult_en=9, body=14, body_en=8.5, home=13, home_py=8.5, home_en=8, en_body=9.5,
            en_lead=13, label=8.5, box=14, gap=5, pad=3, cards=2, voc_cols=2, ncirc=7, ncirc_pt=10,
            op_circ=20, op_h=120, chip=9, chip_pt=18, trace_n=(2, 4), trace_box=12, card_pad=2.5, min_pt=8,
            narrow_stem=18, two_max=14, review_circ=12, review_g=22, text_lh=2.15, lh=1.5),
    4: dict(ruby=False, unit_zh=26, unit_en=13, tab_zh=12, tab_en=8.5, text=12, text_title=14, speaker=10.5,
            recite=15, cell=24, num_pt=7, card_py=10.5, card_en=8, ety_zh=9.5, ety_en=7.5, cmp=11, cmp_py=7.5,
            exs=11, rec_cell=10, rec_g=16, rec_py=7.5, voc_w=11.5, voc_py=8, voc_en=8, prompt=11.5, prompt_en=8,
            stem=11.5, cult=11.5, cult_en=8.5, body=11.5, body_en=8, home=11, home_py=7.5, home_en=8, en_body=9,
            # Cards two to a row, not three (§7.2): Book 4's etymologies run 3–4 lines, so a 57 mm card made
            # rows about 120 mm high. Two to a row, with the trace boxes under the stroke cell and the
            # English etymology beside it, rows are about 55–75 mm.
            en_lead=12, label=7.5, box=9, gap=4, pad=2.5, cards=2, voc_cols=3, ncirc=6, ncirc_pt=9,
            op_circ=18, op_h=108, chip=7, chip_pt=13, trace_n=(1, 1), trace_box=10, card_pad=2.2,
            min_pt=7.5,
            narrow_stem=26, two_max=21, review_circ=9, review_g=16, text_lh=1.85, lh=1.6),
}
SIZES[2] = dict(SIZES[1], text=15, recite=19, body=13, cult=13, prompt=13, stem=14, home=12)
SIZES[3] = dict(SIZES[4], text=13, recite=16, body=12.5, cult=12.5, prompt=12.5, stem=12.5, home=12)

HEAD = {
    'review': ('复习', 'Review', 'loop'),
    'recite': ('诵读', 'Read Aloud', 'seal'),
    'characters_core': ('写一写 · 认一认', 'Write It · Know It by Sight', 'tian'),
    'vocabulary': ('词语', 'Words', None),
    'text': ('课文', 'Text', 'book'),
    'culture': ('文化', 'Culture', 'lantern'),
    'exercises': ('练习', 'Exercises', 'pencil'),
    'activity': ('活动', 'Activity', 'people'),
    'speaking': ('说一说', 'Speaking', 'speech'),
    'i_can': ('这一课我会', 'What I Can Do Now', 'star'),
    'take_home': ('带回家', 'Take Home', 'house'),
    'extension': ('拓展', 'Going Further', 'stair'),
}
KIND_LABEL = {
    'listen_point': '听一听，指一指', 'listen_answer': '听一听', 'match': '连一连',
    'fill_blank': '填一填', 'choose': '选一选', 'reorder': '排一排', 'write_sentence': '写一写',
    'write_paragraph': '写一写', 'translate': '说一说 / 读一读', 'ask_answer': '问一问', 'speak': '说一说',
    'find_radical': '找一找', 'true_false': '对不对', 'read_answer': '读一读，答一答',
    'draw_label': '画一画，写一写',
}
CN_NUM = '零一二三四五六七八九十'
SWATCH = {'红色': '#D62828', '黄色': '#F2C300', '蓝色': '#1F5FBF', '绿色': '#2E9B47', '白色': '#FFFFFF', '黑色': '#1A1A1A',
          '红': '#D62828', '黄': '#F2C300', '蓝': '#1F5FBF', '绿': '#2E9B47', '白': '#FFFFFF', '黑': '#1A1A1A'}
CONV_ICON = {'写一写': 'tian', '认一认': 'eye', '诵读': 'seal', '拓展': 'stair', '带回家': 'house', '这一课我会': 'star'}
MEET_NAMES = ['明明', '小红', '文文', '王老师']          # names only, from the 课文 speakers
TOTAL_LABEL = {
    'core_W': ('会写的字（核心）', 'Characters to write (core)'),
    'extension_W': ('会写的字（拓展）', 'Characters to write (extension)'),
    'band_W_total': ('会写的字（一共）', 'Characters to write (total)'),
    'recognise_R': ('会认的字', 'Characters to recognise'),
    'vocabulary_rows': ('词语', 'Words'),
    'distinct_W_cumulative_end_of_band': ('学完这一本，会写的字', 'Characters you can write by the end of the book'),
}
TOP_RADICALS = '艹⺮宀亠冖'   # radicals that sit high in the em box: lowered .3 em in the radical circle


def cn_num(n):
    n = int(n)
    if n <= 10:
        return CN_NUM[n]
    if n < 20:
        return '十' + CN_NUM[n - 10]
    return CN_NUM[n // 10] + '十' + (CN_NUM[n % 10] if n % 10 else '')


# --------------------------------------------------------------------------
# Per-book state (set by setup())
# --------------------------------------------------------------------------
G = {}          # BOOK, CFG, S, D, BD, MAN, IMAGES, paths ...
PLACED = collections.Counter()
CUR = {'unit': 0, 'blocks': []}
KAI_SIZES = set()


def setup(book):
    bookdir = os.path.join(HERE, f'book{book}')
    content = os.path.join(TB, f'content_b{book}.json')
    manifest = os.path.join(bookdir, 'illustrations', 'manifest.json')
    for p in (content, manifest):
        if not os.path.isfile(p):
            sys.exit(f'Book {book}: {os.path.relpath(p, TB)} not found; only books with a content file and a manifest can be rendered.')
    G.clear()
    G.update(BOOK=book, CFG=BANDS[book], S=SIZES[book], DIR=bookdir, IMG_DIR=os.path.join(bookdir, 'images'),
             OUT_HTML=os.path.join(bookdir, f'book{book}_design.html'),
             OUT_PDF=os.path.join(bookdir, f'book{book}_design.pdf'))
    G['D'] = json.load(open(content, encoding='utf-8'))
    G['BD'] = G['D']['bands'][0]
    G['MAN'] = json.load(open(manifest, encoding='utf-8'))
    G['IMAGES'] = collections.OrderedDict((e['id'], e) for e in G['MAN']['images'])
    G['STROKES'] = json.load(open(os.path.join(HERE, 'strokes', 'stroke-data.json'), encoding='utf-8'))
    G['OPT_IMG'], G['SPEAKER_IMG'], G['VOCAB_IMG'] = _anchor_index()
    G['SPEAK_AVATAR'] = next((e['id'] for e in G['IMAGES'].values()
                              if any(r.startswith('speaking block') for r in e.get('reused_at') or [])), None)
    G['READING'] = _readings()
    G['NAME_PY'] = _names()
    r5.CURRENT_BAND[0] = book
    PLACED.clear()
    KAI_SIZES.clear()
    G['MISSING_STROKES'] = set()


def S(k):
    return G['S'][k]


def P(py):
    """Running-text pinyin: printed as ruby in Books 1–2, withdrawn from Band 3 on (§3.3)."""
    return py if S('ruby') else None


# --------------------------------------------------------------------------
# Icons: simple vector line drawings, no letters (§5.4)
# --------------------------------------------------------------------------
_IC = {
    'ear': '<path d="M7 9.5a5 5 0 0 1 10 0c0 3.2-3.2 4.2-3.2 7.2a2.6 2.6 0 0 1-5.2.2"/><path d="M10 10a2 2 0 0 1 4 0c0 1.4-1.4 1.8-1.4 3"/>',
    'book': '<path d="M2.5 5.5h7a2.5 2.5 0 0 1 2.5 2.5v11a2 2 0 0 0-2-2h-7.5z"/><path d="M21.5 5.5h-7A2.5 2.5 0 0 0 12 8v11a2 2 0 0 1 2-2h7.5z"/>',
    'pencil': '<path d="M4 20l1-4.5L16 4.5l3.5 3.5L8.5 19z"/><path d="M14 7l3.5 3.5"/>',
    'tian': '<rect x="3.5" y="3.5" width="17" height="17" rx="1.5"/><path d="M12 3.5v17M3.5 12h17" stroke-dasharray="2 1.6"/>',
    'eye': '<path d="M2 12s3.8-6.5 10-6.5S22 12 22 12s-3.8 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'stair': '<path d="M3.5 20h5v-5h5v-5h5V5h2"/>',
    'house': '<path d="M3 11.5L12 4l9 7.5"/><path d="M5.5 9.8V20h13V9.8"/><path d="M10 20v-5.5h4V20"/>',
    'star': '<path d="M12 3.2l2.6 5.6 6.1.7-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6-4.5-4.2 6.1-.7z"/>',
    'lantern': '<path d="M12 2.5v2.5"/><ellipse cx="12" cy="12" rx="6.5" ry="6.5"/><path d="M12 5.5c-2.5 2-2.5 11 0 13M12 5.5c2.5 2 2.5 11 0 13"/><path d="M9.5 18.5h5M12 18.5v3"/>',
    'people': '<circle cx="8" cy="7" r="2.6"/><circle cx="16.5" cy="7" r="2.6"/><path d="M3.5 20v-3.5a4.5 4.5 0 0 1 9 0V20"/><path d="M12 20v-3.5a4.5 4.5 0 0 1 9 0V20"/>',
    'speech': '<path d="M4 5h16v10.5H10l-4.5 3.8V15.5H4z"/>',
    'loop': '<path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M19.8 3.8v3.4h-3.4"/><path d="M12 9.3l.9 1.8 2 .3-1.4 1.4.3 2-1.8-.9-1.8.9.3-2-1.4-1.4 2-.3z"/>',
    'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7"/>',
    'sun': '<circle cx="12" cy="12" r="5"/><path d="M12 1.8v2.4M12 19.8v2.4M1.8 12h2.4M19.8 12h2.4M4.8 4.8l1.7 1.7M17.5 17.5l1.7 1.7M4.8 19.2l1.7-1.7M17.5 6.5l1.7-1.7"/>',
    'check': '<path d="M4.5 12.5l4.5 4.5L19.5 6.5"/>',
    'bulb': '<path d="M9 17.5h6M10 21h4"/><path d="M8.2 14.5A6 6 0 1 1 15.8 14.5c-.8.7-.8 1.6-.8 3H9c0-1.4 0-2.3-.8-3z"/>',
    'picture': '<rect x="2.5" y="4.5" width="19" height="15" rx="1.5"/><circle cx="8" cy="9.5" r="1.8"/><path d="M3 18l6-6 4 4 3-3 5 5"/>',
    'arrow': '<path d="M20 12H5M10 6.5L4.5 12 10 17.5"/>',
}


def icon(name, cls='ic'):
    if name == 'seal':
        return (f'<svg class="{cls} seal" viewBox="0 0 24 24" aria-hidden="true">'
                f'<rect x="3" y="3" width="18" height="18" rx="3" fill="{G["CFG"]["ac"]}" stroke="none"/>'
                '<path d="M7.5 10.5c1.5 4.5 7.5 4.5 9 0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>')
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_IC[name]}</svg>')


# --------------------------------------------------------------------------
# Rainbow stroke-order cell (§7.1, exactly as reference_original/assets/stroke-cell.js)
# --------------------------------------------------------------------------
def stroke_palette(n):
    out = []
    for i in range(n):
        t = 0 if n <= 1 else i / (n - 1)
        r, g, b = colorsys.hls_to_rgb(round(8 + t * 282, 1) / 360, 0.45, 0.70)
        out.append('#%02x%02x%02x' % (round(r * 255), round(g * 255), round(b * 255)))
    return out


def layout_numbers(medians, R=96, lo=48, hi=976):
    orig = [[m[0][0], 900 - m[0][1]] for m in medians]
    pos = [p[:] for p in orig]
    for _ in range(90):
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                d = math.hypot(dx, dy) or 0.01
                if d < R:
                    push = (R - d) / 2
                    dx /= d
                    dy /= d
                    pos[i][0] -= dx * push
                    pos[i][1] -= dy * push
                    pos[j][0] += dx * push
                    pos[j][1] += dy * push
        for i in range(len(pos)):
            pos[i][0] += (orig[i][0] - pos[i][0]) * 0.06
            pos[i][1] += (orig[i][1] - pos[i][1]) * 0.06
    return [[max(lo, min(hi, x)), max(lo, min(hi, y))] for x, y in pos]


def stroke_cell_svg(ch, data, cell_mm, min_pt):
    fs = max(80, math.ceil(min_pt * 25.4 / 72 / cell_mm * 1024))
    k = fs / 80
    cols = stroke_palette(len(data['s']))
    paths = ''.join(f'<path d="{p}" fill="{cols[i]}"/>' for i, p in enumerate(data['s']))
    nums = ''
    for i, (x, y) in enumerate(layout_numbers(data['m'], 96 * k, 48 * k, 1024 - 48 * k)):
        a = (f'x="{x:.0f}" y="{y + 0.35 * fs:.0f}" text-anchor="middle" font-size="{fs}" '
             f'font-weight="800" font-family="Schibsted Grotesk, Inter, sans-serif"')
        nums += (f'<text {a} fill="#fffdf8" stroke="#fffdf8" stroke-width="{15 * k:.0f}" '
                 f'stroke-linejoin="round">{i + 1}</text><text {a} fill="{cols[i]}">{i + 1}</text>')
    return (f'<svg class="strokediagram" viewBox="0 0 1024 1024" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{esc(ch)} stroke order"><g transform="translate(0,900) scale(1,-1)">'
            f'{paths}</g><g class="nums">{nums}</g></svg>')


def stroke_cell(ch):
    data = G['STROKES'].get(ch)
    if not data:
        G['MISSING_STROKES'].add(ch)
        return f'<div class="scell"><span class="hz scell-g" lang="zh-Hans">{esc(ch)}</span></div>'
    return f'<div class="scell">{stroke_cell_svg(ch, data, S("cell"), S("num_pt"))}</div>'


# --------------------------------------------------------------------------
# Images: placed at the size class, or a labelled placeholder (§11)
# --------------------------------------------------------------------------
def image_ok(path):
    """True when the PNG exists and opens; a broken file falls back to the placeholder."""
    if not os.path.isfile(path):
        return False
    try:
        from PIL import Image
        with Image.open(path) as im:
            im.verify()
        return True
    except Exception:
        print('warning: cannot read', os.path.relpath(path, TB), '- placeholder drawn instead', file=sys.stderr)
        return False


_OK_CACHE = {}


def has_png(img_id):
    if img_id not in _OK_CACHE:
        _OK_CACHE[img_id] = image_ok(os.path.join(G['IMG_DIR'], img_id + '.png'))
    return _OK_CACHE[img_id]


def brief(e):
    s = (e.get('purpose') or e.get('alt_en') or '').strip()
    m = re.match(r'^(.+?[.!?])(\s|$)', s)
    return m.group(1) if m else s


def fig(img_id, cls='', size=None):
    """The image at its printed size (size overrides it for reuses such as 11 mm thumbnails)."""
    e = G['IMAGES'][img_id]
    PLACED[img_id] += 1
    w, h = size or e['print_size_mm']
    pl = e['placement']
    pw, ph = e['pixel_size']
    alt = f"{e.get('alt_zh', '')} / {e.get('alt_en', '')}"
    has = has_png(img_id)
    small = min(w, h) < 40
    tiny = min(w, h) < 15
    classes = f'fig fig-{pl} {"has-img" if has else "no-img"} {cls}'.strip()
    out = [f'<figure class="{classes}" data-img="{esc(img_id)}" style="width:{w}mm;height:{h}mm">']
    if has:
        out.append(f'<img src="images/{esc(img_id)}.png" alt="{esc(alt)}" '
                   "onerror=\"this.parentNode.classList.add('broken')\">")
    out.append(f'<div class="ph{" ph-sm" if small else ""}{" ph-xs" if tiny else ""}" title="{esc(img_id)} · {esc(brief(e))}" '
               f'role="img" aria-label="{esc(alt)}">')
    if tiny:
        out.append(icon('picture', 'ph-glyph-xs'))
    else:
        if not small:
            out.append(icon('picture', 'ph-glyph'))
        out.append(f'<span class="ph-id">{esc(img_id)}</span>')
        out.append(f'<span class="ph-px">{pw} × {ph} px · {esc(pl)}</span>')
        if not small:
            out.append(f'<span class="ph-brief">{esc(brief(e))}</span>')
    out.append('</div></figure>')
    return ''.join(out)


def imgs(unit, block, pred=None):
    return [e['id'] for e in G['IMAGES'].values()
            if e['unit'] == unit and e['block'] == block and (pred is None or pred(e))]


def _anchor_index():
    """Option pictures (unit, item, option), speaker avatars and vocabulary thumbnails from the manifest."""
    opt, speaker, vocab = {}, {}, {}
    for e in G['IMAGES'].values():
        m = re.match(r'^exercises item (\d+) option (.+)$', e['anchor'])
        if m:
            opt[(e['unit'], int(m.group(1)), m.group(2).strip())] = e['id']
        m = re.match(r'^text speaker chip (.+)$', e['anchor'])
        if m:
            speaker[m.group(1).strip()] = e['id']
        for r in e.get('reused_at') or []:
            m = re.match(r'^unit (\d+) exercises item (\d+) option (.+)$', r)
            if m:
                opt[(int(m.group(1)), int(m.group(2)), m.group(3).strip())] = e['id']
            m = re.match(r'^vocabulary row (\S+)', r)
            if m:
                vocab[(e['unit'], m.group(1))] = e['id']
    return opt, speaker, vocab


def _readings():
    """char -> reading, taken from the book's own aligned word pinyin (vocabulary first)."""
    rd = {}

    def add(zh_, py):
        if not zh_ or not py:
            return
        al = align(zh_, py)
        if not al:
            return
        for i, s, e in al:
            rd.setdefault(zh_[i], py[s:e].lower())
    units = G['BD']['units']
    for u in units:
        for b in u['blocks']:
            if b['type'] == 'vocabulary':
                for r in b['rows']:
                    add(r['word'], r.get('pinyin'))
    for u in units:
        for b in u['blocks']:
            if b['type'] in ('characters_core', 'extension'):
                for c in b.get('cards', []):
                    rd.setdefault(c['character'], c['pinyin'])
                    for x in c.get('compounds', []):
                        add(x['word'], x.get('pinyin'))
            if b['type'] == 'text':
                for t in b.get('turns') or []:
                    add(t['line_zh'], t.get('line_pinyin'))
                for z, p in zip(b.get('paragraphs_zh') or [], b.get('paragraphs_pinyin') or []):
                    add(z, p)
    return rd


def _names():
    nm = {}
    for u in G['BD']['units']:
        for b in u['blocks']:
            if b['type'] == 'text':
                for t in b.get('turns') or []:
                    nm.setdefault(t['speaker_zh'], t.get('speaker_pinyin'))
            if b['type'] == 'exercises':
                for i in b['items']:
                    for o, p in zip(i.get('options') or [], i.get('options_pinyin') or []):
                        nm.setdefault(o, p)
    return nm


# --------------------------------------------------------------------------
# Chinese with ruby pinyin (round-1 inline-table ruby, §12)
# --------------------------------------------------------------------------
OPEN_P = set('“‘《（(「『〈【[')
CLOSE_P = set('，。、；：？！”’》）)」』〉】],.;:?!…—·%％')


def kcls(size):
    KAI_SIZES.add(size)
    return 'k' + str(size).replace('.', '_')


def blank_html(style='line'):
    if style == 'box1':
        return '<span class="bl-box"><span class="tz tz-in"></span></span>'
    if style == 'box3':
        return '<span class="bl-box">' + '<span class="tz tz-in"></span>' * 3 + '</span>'
    if style == 'paren':
        return '<span class="bl-paren">（<span class="bl-gap"></span>）</span>'
    return '<span class="bl-line"></span>'


def _rb(base, top):
    return f'<ruby><rb>{base}</rb><rt>{esc(top) if top else NBSP}</rt></ruby>'


# A closing quote followed by an opening quote or a Chinese character has no line-break opportunity
# under UAX 14 (QU), so “春”“门”“新” ran out of its box (DB-01). A zero-width space after the closing
# quote allows the break there and keeps the quote at the line end (标点禁则 still hold).
_QBREAK = re.compile(r'([”’」』])(?=[“‘「『\u3400-\u9fff])')


def qbreak(text):
    return _QBREAK.sub('\\1\u200b', '' if text is None else str(text))


def _word_gap(gap):
    """True when the pinyin between two syllables marks a word boundary (a space or punctuation)."""
    return bool(re.search(r"[^\w'’\-]", gap))


def zh(text, py=None, size=None, blank='line', blanks=None, cls='', tag='p'):
    """A run of learnable Chinese in Kaiti. With pinyin that aligns: ruby over each character, the
    characters of one pinyin word kept together on a line, a small space between words (DB-05).
    Without pinyin: plain characters. Punctuation is kept off the start of a line."""
    size = size or S('body')
    text = text or ''
    al = align(text, py) if py else None
    bl = iter(blanks or [])
    kc = kcls(size)
    if al is None:
        text = qbreak(text)
        parts, i = [], 0
        while i < len(text):
            if text[i] == '＿':
                j = i
                while j < len(text) and text[j] == '＿':
                    j += 1
                parts.append(blank_html(next(bl, blank)))
                i = j
                continue
            parts.append(esc(text[i]))
            i += 1
        out = f'<{tag} class="zh {kc} {cls}" lang="zh-Hans">{"".join(parts)}</{tag}>'
        if py:
            out += f'<p class="pyl" lang="zh-Latn-pinyin">{esc(py)}</p>'
        return out
    m = {i: (s, e) for i, s, e in al}
    # units: (kind, html, joins) — joins: a character in the same pinyin word as the character before it
    units, i, prev_e, prev_i = [], 0, None, None
    while i < len(text):
        ch = text[i]
        if i in m:
            s, e = m[i]
            joins = prev_i == i - 1 and prev_e is not None and not _word_gap(py[prev_e:s])
            units.append(('h', _rb(esc(ch), py[s:e]), joins))
            prev_e, prev_i = e, i
            i += 1
        elif ch == '＿':
            j = i
            while j < len(text) and text[j] == '＿':
                j += 1
            units.append(('h', _rb(blank_html(next(bl, blank)), None), False))
            i = j
        elif ch.isspace():
            units.append(('sp', ' ', False))
            i += 1
        elif ch.isascii() and ch.isalnum():
            j = i
            while j < len(text) and text[j].isascii() and (text[j].isalnum() or text[j] in "'-"):
                j += 1
            units.append(('h', _rb(esc(text[i:j]), None), False))
            i = j
        else:
            k = 'o' if ch in OPEN_P else 'c' if ch in CLOSE_P else 'h'
            units.append((k, _rb(esc(ch), None), False))
            i += 1
    groups, pend = [], []
    for k, u, joins in units:
        if k == 'sp':
            if pend:
                groups.append(pend)
                pend = []
            groups.append(' ')
        elif k == 'o':
            pend.append(u)
        elif k == 'c':
            if pend:
                pend.append(u)
            elif groups and isinstance(groups[-1], list):
                groups[-1].append(u)
            else:
                groups.append([u])
        elif joins and not pend and groups and isinstance(groups[-1], list):
            groups[-1].append(u)
        else:
            groups.append(pend + [u])
            pend = []
    if pend:
        groups.append(pend)
    # A zero-width space between word groups gives WeasyPrint a break point, so
    # ruby text can wrap beside a floated picture (round-2 verify V-01); each
    # group stays nowrap, so no word splits.
    parts = []
    for i, g in enumerate(groups):
        if not isinstance(g, str) and i and not isinstance(groups[i - 1], str):
            parts.append('\u200b')
        parts.append(g if isinstance(g, str) else '<span class="nw pw">' + ''.join(g) + '</span>')
    body = ''.join(parts)
    return f'<{tag} class="zh rp {kc} {cls}" lang="zh-Hans">{body}</{tag}>'


def en(text, cls='en'):
    return f'<p class="{cls}" lang="en-AU">{esc(text)}</p>' if text else ''


def pyl(text, cls='pyl'):
    return f'<p class="{cls}" lang="zh-Latn-pinyin">{esc(text)}</p>' if text else ''


def hz(text, cls='', size=None):
    """Inline learnable Chinese (Kai)."""
    k = (' ' + kcls(size)) if size else ''
    return f'<span class="hz{k} {cls}" lang="zh-Hans">{esc(qbreak(text) if text is not None else text)}</span>'


def pill(skill):
    k = 'listen' if skill == '听说' else 'write'
    ic = 'ear' if k == 'listen' else 'pencil'
    return f'<span class="pill pill-{k}">{icon(ic, "ic-s")}{esc(skill)}</span>'


def ext_badge():
    return f'<span class="badge-ext">{icon("stair", "ic-s")}拓展</span>'


def tz(char='', cls=''):
    g = f'<span class="g hz" lang="zh-Hans">{esc(char)}</span>' if char else ''
    return f'<span class="tz {cls}">{g}</span>'


def boxes(n, width_mm, cls=''):
    """n writing boxes (田字格 in Books 1–2, 方格 from Band 3) in rows that fit width_mm."""
    b = S('box')
    per = max(1, int((width_mm + 0.01) // b))
    grid = 'tz' if G['BOOK'] <= 2 else 'tz gz'
    rows = []
    while n > 0:
        k = min(per, n)
        rows.append(f'<div class="tzrow">' + ''.join(f'<span class="{grid} {cls}"></span>' for _ in range(k)) + '</div>')
        n -= k
    return f'<div class="tzrows">{"".join(rows)}</div>'


def answer_boxes(alen, width_mm):
    """Full rows of writing boxes for an answer of alen characters plus one for its full stop
    (the answer is read for its length only, never printed)."""
    per = max(1, int((width_mm + 0.01) // S('box')))
    return boxes(math.ceil((alen + 1) / per) * per, width_mm)


def tick():
    return '<span class="tick"></span>'


KWN = '<div class="kwn"></div>'     # keep-with-next spacer: a heading needs 24 mm of its content below it (DB-03)


def keep(head, mm=None):
    """A heading kept with the next 24 mm: the spacer must fit on the page with the heading, then its
    negative margin lets the content run up under the heading. WeasyPrint ignores break-after: avoid
    before tinted boxes, tables and floats, so this is how a heading never ends a page."""
    sp = KWN if mm is None else f'<div class="kwn" style="height:{mm}mm;margin-bottom:-{mm}mm"></div>'
    return f'<div class="keepgrp">{head}{sp}</div>'


def header(btype, extra='', kept=True):
    z, e, ic = HEAD[btype]
    i = icon(ic, 'ic-h') if ic else ''
    if btype == 'extension':
        h = (f'<div class="bh bh-ink"><span class="tab-ink">{i}<span class="tab-zh" lang="zh-Hans">{esc(z)}</span></span>'
             f'<span class="bh-en" lang="en-AU">{esc(e)}</span></div>')
    else:
        h = (f'<div class="bh"><span class="tab">{i}<span class="tab-zh" lang="zh-Hans">{esc(z)}</span></span>'
             f'<span class="bh-en" lang="en-AU">{esc(e)}</span>{extra}</div>')
    return keep(h) if kept else h


def ncircle(n, cls='ncirc'):
    return f'<span class="{cls}">{esc(n)}</span>'


def hanlen(s):
    return len([c for c in (s or '') if not c.isspace()])


def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


_FONTS = {}


def text_mm(s, pt, bold=False):
    """Width of a Latin/pinyin string in mm, measured with the proof pinyin face (Inter) and 8 % added
    for Andika, the production face, which runs wider. Deterministic; used to size table columns."""
    key = (pt, bold)
    if key not in _FONTS:
        from PIL import ImageFont
        path = '/usr/share/fonts/opentype/inter/Inter-%s.otf' % ('Bold' if bold else 'Regular')
        try:
            _FONTS[key] = ImageFont.truetype(path, 1000)
        except OSError:
            _FONTS[key] = None
    f = _FONTS[key]
    if f is None:
        return len(s or '') * pt * 0.3528 * 0.58
    return f.getlength(s or '') / 1000 * pt * 0.3528 * 1.08


def W(name):
    """Text widths in mm."""
    return {'full': 180.0, 'col': 88.0, 'third': 57.33, 'two3': 118.67}[name]


# --------------------------------------------------------------------------
# Character cards (§7.2)
# --------------------------------------------------------------------------
# Card variants (§7.2, DB-06). Every card is laid out in each variant its book allows, measured in
# WeasyPrint once per render (measure_cards), and printed in the shortest:
#   row   – trace row full width at the foot (Book 1's classic card)
#   under – trace boxes under the stroke cell (two a line), the column beside the cell holds more
# plus, beside the cell, the English etymology (en), the 组词 (cmp) and the 例句 (ex) when that makes the card shorter.
CARD_VARIANTS = {1: [('row', False, False, False), ('row', True, False, False), ('under', True, False, False),
                     ('under', True, True, False), ('under', True, True, True)],
                 4: [('under', True, False, False), ('under', False, False, False), ('under', True, True, False),
                     ('under', True, True, True)]}
CARD_VARIANTS[2], CARD_VARIANTS[3] = CARD_VARIANTS[1], CARD_VARIANTS[4]


def char_card(c, anchor=False, variant=None):
    """Two to a row in every book (§7.2): the rainbow stroke cell at the top left, pinyin, meaning, chips
    and the 字源/记一记 beside it; the English etymology, 组词, 例句 and the trace boxes placed by the variant."""
    ch = c['character']
    et = c.get('etymology') or {}
    mode, en_side, cmp_side, ex_side = variant or G.get('CARD_VAR', {}).get(ch) or CARD_VARIANTS[G['BOOK']][0]
    under = mode == 'under'
    out = [f'<div class="ccard{" ccard-c" if under else ""}" data-card="{esc(ch)}">']
    if anchor:
        out.append(f'<span class="anchor-star">{icon("star", "ic-star")}</span>')
    chips = (f'<span class="tpill">{esc(c["stroke_count"])}画</span>'
             f'<span class="tpill">部首 <span class="hz" lang="zh-Hans">{esc(c["radical"])}</span></span>')
    ety_zh = ''
    if et.get('zh'):
        lab, ic = ('字源', 'seal') if et.get('kind') == 'documented' else ('记一记', 'bulb')
        ety_zh = (f'<div class="ety"><span class="ety-lab">{icon(ic, "ic-s")}{lab}</span>'
                  f'<span class="hz {kcls(S("ety_zh"))}" lang="zh-Hans">{esc(qbreak(et["zh"]))}</span></div>')
    ident = (f'<div class="cc-id"><span class="cc-py" lang="zh-Latn-pinyin">{esc(c["pinyin"])}</span> '
             f'<span class="cc-mean" lang="en-AU">{esc(c.get("meaning_en"))}</span></div>'
             f'<div class="cc-chips">{chips}</div>')
    nt, ne = S('trace_n')
    tb = [tz(ch, 'tz-trace') for _ in range(nt)] + [tz('', 'tz-tr') for _ in range(ne)]
    if under:       # two boxes a line under the stroke cell
        trace = '<div class="trace">' + ''.join(f'<div class="trow">{"".join(tb[i:i + 2])}</div>' for i in range(0, len(tb), 2)) + '</div>'
    else:
        trace = '<div class="trace">' + ''.join(tb) + '</div>'
    ety_en = en(et.get('en'), 'ety-en')
    cmps = c.get('compounds') or []
    cmp = ('<div class="cc-row"><span class="ex-lab">组词</span>' + ''.join(
        f'<span class="cmp">{hz(x["word"], "cmp-w", S("cmp"))}<span class="cmp-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>'
        f'<span class="cmp-en" lang="en-AU">{esc(x.get("meaning_en"))}</span></span>' for x in cmps) + '</div>') if cmps else ''
    ex = c.get('example_sentence') or {}
    exs = ('<div class="cc-row cc-ex"><span class="ex-lab">例句</span>'
           + zh(ex['zh'], P(ex.get('pinyin')), S('exs'), tag='span')
           + (f' <span class="ex-en en" lang="en-AU">{esc(ex["en"])}</span>' if ex.get('en') else '') + '</div>') if ex.get('zh') else ''
    side = ident + ety_zh + (ety_en if en_side else '') + (cmp if cmp_side else '') + (exs if ex_side else '')
    out.append(f'<table class="cc-top"><tr><td class="cc-cellw">{stroke_cell(ch)}{trace if under else ""}</td>'
               f'<td class="cc-side">{side}</td></tr></table>')
    if not en_side:
        out.append(ety_en)
    if not cmp_side:
        out.append(cmp)
    if not ex_side:
        out.append(exs)
    if not under:
        out.append(trace)
    out.append('</div>')
    return ''.join(out)


def measure_cards():
    """Lay every card of the book out in each variant (88 mm wide) and keep the shortest. Deterministic:
    the same content and CSS always give the same choice, so the HTML stays byte-identical."""
    from weasyprint import HTML
    import logging
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    cards = []
    for u in G['BD']['units']:
        for b in u['blocks']:
            if b['type'] in ('characters_core', 'extension'):
                cards += b.get('cards') or []
    vars_ = CARD_VARIANTS[G['BOOK']]
    G['CARD_VAR'] = {}
    if len(vars_) == 1 or not cards:
        return
    cw = (180 - 4 * (S('cards') - 1)) / S('cards') - 2      # the card inside its grid cell
    parts = []
    for k, c in enumerate(cards):
        for v, var in enumerate(vars_):
            parts.append(f'<div class="mcard" id="m{k}_{v}" style="width:{cw}mm">{char_card(c, False, var)}</div>')
    doc = HTML(string=f'<html><head><style>{css()}\n{kai_css()}\n@page {{ size: 200mm 2000mm; margin: 0 }}'
                      '.mcard { break-inside: avoid; }</style></head><body>' + ''.join(parts) + '</body></html>',
               base_url=G['DIR'] + os.sep).render()
    h = {}

    def walk(box):
        el = getattr(box, 'element', None)
        if el is not None and (el.get('class') or '') == 'mcard' and el.get('id') not in h:
            h[el.get('id')] = box.margin_height()
            return
        for ch in getattr(box, 'children', []) or []:
            walk(ch)
    for pg in doc.pages:
        walk(pg._page_box)
    for k, c in enumerate(cards):
        best = min(range(len(vars_)), key=lambda v: (round(h.get(f'm{k}_{v}', 1e9), 1), v))
        G['CARD_VAR'][c['character']] = vars_[best]
    PLACED.clear()


def card_grid(cards, anchor=None, extra=None, cls='', head=''):
    """Card rows, one table per row so that a page breaks cleanly between rows. head (a block header) is
    kept with the first row, so a header never ends a page above a row that moved on (DB-03)."""
    per = S('cards')
    cells = [char_card(c, c['character'] == anchor) for c in cards]
    rows = []
    for i in range(0, len(cells), per):
        row = cells[i:i + per]
        tds = ''.join(f'<td class="cg-td">{x}</td>' for x in row)
        if len(row) < per:
            if extra and i + per >= len(cells):
                tds += f'<td class="cg-td cg-extra" colspan="{per - len(row)}">{extra}</td>'
                extra = None
            else:
                tds += ''.join('<td class="cg-td"></td>' for _ in range(per - len(row)))
        rows.append(f'<table class="cardgrid cg{per} {cls}"><tr>{tds}</tr></table>')
    if head:
        rows[0] = f'<div class="keepgrp">{head}{rows[0]}</div>' if rows else head
    out = ''.join(rows)
    if extra:
        out += extra
    return out


def char_circles(chars, with_py=False, cls='rcirc'):
    out = []
    for ch in chars:
        p = G['READING'].get(ch) if with_py else None
        out.append(f'<span class="{cls}"><span class="rc-o"><span class="rc-g hz" lang="zh-Hans">{esc(ch)}</span></span>'
                   + (f'<span class="rc-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '') + '</span>')
    return '<div class="rrow">' + ''.join(out) + '</div>'


# --------------------------------------------------------------------------
# Unit blocks
# --------------------------------------------------------------------------
def b_review(b, u):
    n = u['unit_number']
    left = [char_circles(b.get('read_chars') or [], cls='rcirc rv')]
    rw = b.get('recycle_words') or []
    if rw:
        rp = b.get('recycle_pinyin') or []
        left.append('<div class="chips recycle">' + ''.join(
            f'<span class="chip">{hz(w)}<span class="chip-py" lang="zh-Latn-pinyin">{esc(rp[k] if k < len(rp) else "")}</span></span>'
            for k, w in enumerate(rw)) + '</div>')
    sp = b.get('say_prompts') or []
    if sp:
        left.append('<div class="say">' + pill('听说') + '<div class="say-grid">' + ''.join(
            '<div class="saychip">' + zh(s.get('zh'), P(s.get('pinyin')), S('body')) + en(s.get('en'), 'en-s') + '</div>'
            for s in sp) + '</div></div>')
    ft = b.get('find_task')
    if ft:
        left.append('<div class="find">' + pill('读写') + zh(ft.get('zh'), P(ft.get('pinyin')), S('body'), cls='inl')
                    + en(ft.get('en'), 'en-s') + '</div>')
    pics = imgs(n, 'review')
    side = ''.join(fig(p, 'fr') for p in pics)
    ph = max([G['IMAGES'][p]['print_size_mm'][1] + 14 for p in pics] + [22])
    return keep(header('review', kept=False), ph) + f'<div class="box-tint review">{side}{"".join(left)}<div class="clear"></div></div>'


def b_recite(b, u):
    n = u['unit_number']
    kind = b.get('kind', '')
    meta = (f"{b.get('dynasty', '')} · {b.get('author', '')}" if kind == 'classical'
            else f"{b.get('author', '')} · {b.get('dynasty', '')}").strip(' ·')
    longest = max((hanlen(l.get('zh') or '') for l in b.get('lines') or []), default=0)
    size = S('recite')
    if S('ruby'):     # lines never wrap: step down for long lines (two-thirds width, ruby)
        size = size if longest <= 11 else size - 2 if longest <= 13 else size - 4
    lines = ''.join(zh(l.get('zh'), P(l.get('pinyin')), size, cls='rline') for l in b.get('lines') or [])
    left = (f'<div class="rec-title">{zh(b.get("title_zh"), P(b.get("title_pinyin")), S("text_title"), cls="rt-zh", tag="span")}'
            f'<span class="rt-en" lang="en-AU">{esc(b.get("title_en"))}</span></div>'
            + (f'<div class="rec-meta hz" lang="zh-Hans">{esc(meta)}</div>' if meta else '')
            + f'<div class="rec-lines rec-{esc(kind)}">{lines}</div>')
    side = [fig(p) for p in imgs(n, 'recite')]
    if b.get('gloss_en'):
        side.append(en(b['gloss_en'], 'gloss'))
    ap = b.get('appreciation_prompt')
    if ap:
        left += ('<div class="apprec">' + icon('bulb', 'ic-s') + zh(ap.get('zh'), P(ap.get('pinyin')), S('body'), cls='inl')
                 + en(ap.get('en'), 'en-s') + '</div>')
    fa = b.get('follow_along') or []
    foot = ''
    if fa:
        foot = ('<ol class="steps follow">' + ''.join(
            f'<li>{ncircle(k + 1, "ncirc ncs")}' + zh(s.get('zh'), P(s.get('pinyin')), S('body') - 1) + en(s.get('en'), 'en-s') + '</li>'
            for k, s in enumerate(fa)) + '</ol>')
    # the poem never splits; its header stays with it; the follow-along steps may go to the next page (DB-06)
    return ('<div class="keepgrp">' + header('recite', kept=False) + f'<div class="recite-p{" rp-open" if foot else ""}"><table class="recite"><tr><td class="rec-l">{left}</td>'
            f'<td class="rec-r">{"".join(side)}</td></tr></table></div></div>'
            + (f'<div class="recite-p rp-foot">{foot}</div>' if foot else ''))


def b_chars(b, u):
    rec = b.get('recognise_row') or []
    panel = ('<div class="recog">' + f'<div class="recog-h">{icon("eye", "ic-h")}<span lang="zh-Hans">认一认</span>'
             f'<span class="recog-en" lang="en-AU">Know it by sight</span></div>'
             + char_circles(rec, with_py=True) + '</div>') if rec else ''
    cards = b.get('cards') or []
    return card_grid(cards, b.get('anchor'), extra=panel, head=header('characters_core', kept=False))


def b_vocab(b, u):
    n = u['unit_number']
    mk = set(b.get('must_know') or [])
    rows_data = b.get('rows') or []
    thumbs = any((n, r.get('word')) in G['VOCAB_IMG'] for r in rows_data)
    b4 = S('voc_cols') == 3
    swatches = G['BOOK'] == 1 and n == 3 and any(r.get('word') in SWATCH for r in rows_data)
    # Column widths from the content (DB-02): the longest word (Kai, 1 em a character) plus the star,
    # the swatch and the cell padding; the pinyin column is as wide as the longest pinyin, at least its
    # longest unbroken word, and wraps at spaces beyond 26 mm.
    em = S('voc_w') * 0.3528
    wmax = max((hanlen(r.get('word')) for r in rows_data), default=2)
    vw = round(wmax * em + (3.6 if mk else 0) + (4.6 if swatches else 0) + 3.2, 1)
    pys = [r.get('pinyin') or '' for r in rows_data]
    tok = max((text_mm(w, S('voc_py')) for p in pys for w in p.split()), default=10)
    full = max((text_mm(p, S('voc_py')) for p in pys), default=10)
    vp = round(min(max(full, tok) + 2.6, max(26, tok + 2.6)), 1)
    if not b4:          # the English column keeps at least 26 mm; the pinyin wraps at its spaces instead
        room = 88 - (12.5 if thumbs else 0) - vw - 26
        vp = round(max(tok + 2.6, min(vp, room)), 1)

    def row(k, r):
        w = r.get('word')
        cls = ['vr', 'z' if k % 2 == 0 else 'nz']
        if r.get('tier') == 'L':
            cls.append('tierL')
        star = icon('star', 'ic-s vstar') if w in mk else ''
        badge = ext_badge() if r.get('tier') == 'L' else ''
        note = f'<div class="vnote" lang="en-AU">{esc(r["note_en"])}</div>' if r.get('note_en') else ''
        th = ''
        if thumbs:
            iid = G['VOCAB_IMG'].get((n, w))
            th = '<td class="vt">' + (fig(iid, 'thumb', (11, 11)) if iid else '') + '</td>'
        sw = f'<span class="sw" style="background:{SWATCH[w]}"></span>' if (swatches and w in SWATCH) else ''
        if b4:
            return (f'<table class="{" ".join(cls)}"><tr><td class="vw" style="width:{vw}mm">{star}{hz(w)}</td>'
                    f'<td class="vpe"><span class="vp" lang="zh-Latn-pinyin">{esc(r.get("pinyin"))}</span> '
                    f'<span class="ve" lang="en-AU">{esc(r.get("meaning_en"))}</span>{badge}{note}</td></tr></table>')
        return (f'<table class="{" ".join(cls)}"><tr>{th}<td class="vw" style="width:{vw}mm">{sw}{star}{hz(w)}</td>'
                f'<td class="vp" style="width:{vp}mm" lang="zh-Latn-pinyin">{esc(r.get("pinyin"))}</td>'
                f'<td class="ve" lang="en-AU">{esc(r.get("meaning_en"))}{badge}{note}</td></tr></table>')
    rows = [row(k, r) for k, r in enumerate(rows_data)]
    head = header('vocabulary', '<span class="bh-note" lang="en-AU">' + icon('star', 'ic-s vstar') + 'must know</span>' if mk else '', kept=False)
    out = []
    side = imgs(n, 'vocabulary')
    if side:
        # Unit 4: the body figure at the top of the right column; the first rows run beside it (§8).
        e = G['IMAGES'][side[0]]
        k = max(1, int(e['print_size_mm'][1] // 9.2))
        out.append(f'<div class="keepgrp">{head}<table class="vtop"><tr><td class="vtop-l">{"".join(rows[:k])}</td>'
                   f'<td class="vtop-r">{"".join(fig(p) for p in side)}</td></tr></table></div>')
        rows = rows[k:]
    else:
        out.append(keep(head, 30))      # at least three rows a column under the header
    out.append(f'<div class="vocab vc{S("voc_cols")}">' + ''.join(rows) + '</div>')
    return ''.join(out)


def after_tasks(tasks, title_zh='读后'):
    if not tasks:
        return ''
    items = []
    for t in tasks:
        p = pill('听说') if (t.get('zh') or '').startswith('说一说') else ''
        items.append(f'<li>{p}' + zh(t.get('zh'), P(t.get('pinyin')), S('body')) + en(t.get('en'), 'en-s') + '</li>')
    return (f'<div class="after"><div class="after-h"><span class="lbl" lang="zh-Hans">{esc(title_zh)}</span>'
            f'<span class="lbl-en" lang="en-AU">After reading</span></div><ol class="after-ol">{"".join(items)}</ol></div>')


def speaker_grounds(turns):
    order = []
    for t in turns:
        sp = t.get('speaker_zh', '')
        if sp not in order:
            order.append(sp)
    cfg = G['CFG']
    mid = _mix(cfg['at2'], '#ffffff', .5)
    grounds = [(cfg['at'], 'none'), (NEUTRAL['paper2'], 'none'), (mid, 'none'), (cfg['at'], 'none')]
    out, k = {}, 0
    for sp in order:
        if '老师' in sp:
            out[sp] = (NEUTRAL['paper2'], cfg['ar'])
        else:
            out[sp] = grounds[k % len(grounds)]
            k += 1
    return out


def _mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(x * t + y * (1 - t)) for x, y in zip(a, b))


def b_text(b, u):
    n = u['unit_number']
    show_py = r5.render_text_pinyin(G['BOOK'], b) and S('ruby')
    wide = imgs(n, 'text', lambda e: e['placement'] == 'wide')
    scene = imgs(n, 'text', lambda e: e['placement'] == 'scene')
    # a header keeps the picture with it: a float that cannot fit would take the text with it (DB-03)
    ph = max([G['IMAGES'][p]['print_size_mm'][1] + 14 for p in scene] + [22])
    out = ['<div class="keepgrp">' + header('text', kept=False) + ''.join(fig(p, 'wide-pic') for p in wide) + KWN + '</div>'
           if wide else keep(header('text', kept=False), ph)]
    out += [fig(p, 'fr scene-r') for p in scene]
    out.append(zh(b.get('title_zh'), P(b.get('title_pinyin')), S('text_title'), cls='t-title'))
    st = b.get('setting') or {}
    if st.get('zh'):
        out.append(zh(st['zh'], P(st.get('pinyin')), S('body') - 1, cls='setting-zh'))
    if st.get('en'):
        out.append(en(st['en'], 'setting-en'))
    if b.get('form') == 'dialogue':
        turns = b.get('turns') or []
        gr = speaker_grounds(turns)
        rows = []
        for t in turns:
            sp = t.get('speaker_zh', '')
            line = zh(t.get('line_zh'), t.get('line_pinyin') if show_py else None, S('text'), cls='tline')
            if S('ruby'):
                av = G['SPEAKER_IMG'].get(sp)
                chip = fig(av) if av else ''
                bg, ring = gr.get(sp, (NEUTRAL['paper2'], 'none'))
                bord = f';border:.75pt solid {ring}' if ring != 'none' else ''
                name = zh(sp, t.get('speaker_pinyin'), S('speaker'), cls='spk-zh', tag='div')
                rows.append(f'<div class="turn"><div class="spk">{chip}{name}</div>'
                            f'<div class="tb" style="background:{bg}{bord}">{line}</div></div>')
            else:
                rows.append(f'<div class="turn turn-s"><div class="spk"><div class="spk-zh hz {kcls(S("speaker"))}" lang="zh-Hans">{esc(sp)}</div></div>'
                            f'<div class="tb-s">{line}</div></div>')
        out.append('<div class="dialogue">' + ''.join(rows) + '</div>')
    else:
        pys = b.get('paragraphs_pinyin') or []
        out.append('<div class="prose">')
        for k, z in enumerate(b.get('paragraphs_zh') or [], 1):
            out.append(zh(z, pys[k - 1] if show_py and k - 1 < len(pys) else None, S('text'), cls='para'))
        out.append('</div>')
    out.append('<div class="clear"></div>')
    out.append(after_tasks(b.get('after_tasks')))
    return ''.join(out)


def glossary(rows, cols=2):
    if not rows:
        return ''
    return f'<div class="terms tc{cols}">' + ''.join(
        f'<div class="term">{hz(x.get("zh"), "g-zh")} <span class="g-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span> '
        f'<span class="g-en" lang="en-AU">{esc(x.get("en"))}</span></div>' for x in rows) + '</div>'


def b_culture(b, u):
    n = u['unit_number']
    ids = imgs(n, 'culture')
    scene = [p for p in ids if G['IMAGES'][p]['placement'] in ('scene', 'wide')]
    pics = ''.join(fig(p) for p in ids)
    side_cls = 'cside-col' if scene else 'cside-third'
    side = f'<div class="cside {side_cls}">{pics}</div>' if ids else ''
    body = zh(b.get('body_zh'), P(b.get('body_pinyin')), S('cult'), cls='cbody')
    en_cls = 'en-body cen' + ('' if S('ruby') else ' cen2')
    rest = en(b.get('body_en'), en_cls)
    rest += glossary(b.get('terms'), 2 if S('ruby') else 3)
    gl = b.get('glossed') or []
    if gl:
        rest += glossary(gl, 2 if S('ruby') else 3)
    ph = max([G['IMAGES'][p]['print_size_mm'][1] + 14 for p in ids[:1]] + [22])
    return (keep(header('culture', kept=False), ph) + f'<div class="culture box-tint edge">{side}{body}{rest}<div class="clear"></div></div>')


# --- exercises ------------------------------------------------------------
def opt_tiles(opts, pys, swatch=False, cls=''):
    tiles = []
    for k, o in enumerate(opts):
        sw = f'<span class="sw" style="background:{SWATCH[o]}"></span>' if swatch and o in SWATCH else ''
        p = pys[k] if k < len(pys) else ''
        tiles.append(f'<span class="tile {cls}">{sw}{hz(o, "tile-zh", S("stem"))}'
                     + (f'<span class="tile-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '') + '</span>')
    return '<div class="tiles">' + ''.join(tiles) + '</div>'


def item_is_wide(i, n):
    kind = i.get('kind')
    opts = i.get('options') or []
    stems = [s for s in as_list(i.get('stem_zh'))]
    if imgs(n, 'exercises', lambda e: re.match(rf'^exercises item {i["n"]} \(', e['anchor'])):
        return True
    if kind == 'find_radical':
        return len(opts) > 8
    if kind in ('listen_point', 'reorder', 'write_sentence', 'write_paragraph', 'draw_label'):
        return True
    if kind == 'match':
        return len(i.get('pairs') or []) > 10
    if kind == 'listen_answer':
        return len(opts) > 6
    if kind == 'read_answer':
        passage = i.get('stem_zh') if isinstance(i.get('stem_zh'), str) else ''
        return len(as_list(i.get('questions_zh'))) > 3 or hanlen(passage) > 40
    if kind == 'fill_blank':
        return any(isinstance(s, str) and hanlen(s) > S('narrow_stem') for s in stems)
    return False


def ex_body(i, n, width):
    kind = i.get('kind')
    opts = i.get('options') or []
    opy = i.get('options_pinyin') or [] if S('ruby') else []
    stems = as_list(i.get('stem_zh'))
    spy = as_list(i.get('stem_pinyin')) if S('ruby') else []
    st = S('stem')
    out = []
    for iid in imgs(n, 'exercises', lambda e: re.match(rf'^exercises item {i["n"]} \(', e['anchor'])):
        out.append(fig(iid, 'ex-wide'))
    if kind == 'listen_point':
        card_ids = [G['OPT_IMG'].get((n, i['n'], o)) for o in opts]
        if opts and all(card_ids) and all(G['IMAGES'][c]['placement'] == 'card' for c in card_ids):
            out.append('<div class="cardstrip">' + ''.join(f'<span class="pcard">{fig(c)}</span>' for c in card_ids) + '</div>')
        else:
            out.append(opt_tiles(opts, opy, swatch=(G['BOOK'] == 1 and n == 3)))
    elif kind == 'listen_answer':
        qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin')) if S('ruby') else []
        for k, q in enumerate(qs):
            out.append('<div class="q">' + (f'<span class="sn-n">({k + 1})</span>' if len(qs) > 1 else '')
                       + zh(q, qpy[k] if k < len(qpy) else None, st) + '</div>')
        if opts:
            chips = []
            for k, o in enumerate(opts):
                iid = G['OPT_IMG'].get((n, i['n'], o))
                pic = fig(iid) if iid else ''
                p = opy[k] if k < len(opy) else ''
                chips.append(f'<span class="ochip">{pic}<span class="oc-row"><span class="tickc"></span>{hz(o, "tile-zh", st)}</span>'
                             + (f'<span class="tile-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '') + '</span>')
            out.append('<div class="ochips">' + ''.join(chips) + '</div>')
    elif kind == 'match':
        r5.CURRENT_BAND[0] = G['BOOK']
        r5.CURRENT_UNIT[0] = n
        pairs = r5.student_pairs(i)
        out.append('<table class="match">' + ''.join(
            f'<tr><td class="ml">{hz(p["left"], "", st)}</td><td class="md"><span class="dot"></span></td>'
            f'<td class="mgap"></td><td class="md"><span class="dot"></span></td><td class="mr" lang="en-AU">{esc(p["right"])}</td></tr>'
            for p in pairs) + '</table>')
    elif kind == 'fill_blank':
        ans = as_list(i.get('answer'))
        nblank = sum(s.count('＿＿') for s in stems if isinstance(s, str))
        styles = []
        if len(ans) == nblank:     # the answer is read for its length only, never printed
            styles = ['box1' if isinstance(a, str) and len(a) == 1 else 'line' for a in ans]
        k0, rows = 0, []
        for k, s in enumerate(stems):
            c = s.count('＿＿')
            sty = styles[k0:k0 + c] if styles else []
            k0 += c
            rows.append(f'<li><span class="sn-n">({k + 1})</span>' + zh(s, spy[k] if k < len(spy) else None, st, blanks=sty) + '</li>')
        out.append(stem_list(rows, stems, width))
    elif kind == 'choose':
        if opts:
            out.append(opt_tiles(opts, opy))
        rows = [f'<li><span class="sn-n">({k + 1})</span>' + zh(s, spy[k] if k < len(spy) else None, st, blank='paren') + '</li>'
                for k, s in enumerate(stems)]
        out.append(stem_list(rows, stems, width))
    elif kind == 'reorder':
        ans = as_list(i.get('answer'))
        rows = []
        for k, s in enumerate(stems):
            toks = s if isinstance(s, list) else [s]
            nbox = sum(hanlen(t) for t in toks) + 1
            if k < len(ans) and isinstance(ans[k], str):
                nbox = max(nbox, hanlen(ans[k]))
            rows.append(f'<li><span class="sn-n">({k + 1})</span><div class="rtiles">'
                        + ''.join(f'<span class="rtile">{hz(t, "", st)}</span>' for t in toks) + '</div>'
                        + answer_boxes(nbox - 1, width - 7) + '</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'write_sentence':
        ans = as_list(i.get('answer'))
        rows = []
        for k, s in enumerate(stems):
            a = ans[k] if k < len(ans) and isinstance(ans[k], str) else s
            nbox = hanlen(a) + 1      # answer read for length only
            if re.search(r'[\u4e00-\u9fff]', s or ''):
                line = zh(s, spy[k] if k < len(spy) else None, st)
            else:
                line = pyl(s, 'pyl stem-py')
            rows.append(f'<li><span class="sn-n">({k + 1})</span>{line}{answer_boxes(nbox, width - 7)}</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'write_paragraph':
        out.append('<div class="scaffold">' + ''.join(zh(s, None, st - 1, tag='span', cls='scf') for s in stems) + '</div>')
        if S('ruby'):
            ans = as_list(i.get('answer'))
            per = int(width // S('box'))
            alen = max((hanlen(a) for a in ans if isinstance(a, str)), default=0)
            nrows = max(3, math.ceil((alen + 6) / per))
            out.append(boxes(nrows * per, width))
        else:
            per = int(width // S('box'))
            out.append(boxes(6 * per, width))
    elif kind == 'draw_label':
        out.append('<div class="drawbox">' + ''.join(zh(s, None, st - 1) for s in stems) + '</div>')
        out.append(boxes(int(width // S('box')), width))
    elif kind == 'translate':
        rows = []
        stems_en = as_list(i.get('stem_en'))
        for k, s in enumerate(stems):
            rows.append(f'<li><span class="sn-n">({k + 1})</span>{icon("speech", "ic-s say-ic")}'
                        + zh(s, spy[k] if k < len(spy) else None, st) + '</li>')
        for k, s in enumerate(stems_en, len(rows)):
            rows.append(f'<li><span class="sn-n">({k + 1})</span>{icon("speech", "ic-s say-ic")}{en(s, "stem-en")}</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'ask_answer':
        qs = as_list(i.get('questions_zh')) or stems
        qpy = (as_list(i.get('questions_pinyin')) or spy) if S('ruby') else []
        out.append('<div class="ask">' + icon('people', 'ic-b') + '<div class="ask-qs">' + ''.join(
            '<div class="bubble">' + zh(q, qpy[k] if k < len(qpy) else None, st) + '</div>'
            for k, q in enumerate(qs)) + '</div></div>')
    elif kind == 'speak':
        out.append('<div class="script">' + icon('mic', 'ic-b') + '<div class="script-l">' + ''.join(
            zh(s, spy[k] if k < len(spy) else None, st) for k, s in enumerate(stems)) + '</div></div>')
    elif kind == 'find_radical':
        out.append('<div class="tiles chars">' + ''.join(
            f'<span class="tile ctile">{hz(o, "", S("stem") + 5)}</span>' for o in opts) + '</div>')
        out.append(boxes(len(opts) if opts else 6, width))
    elif kind == 'true_false':
        labels = opts if len(opts) == 2 else None
        rows = []
        for k, s in enumerate(stems):
            if labels:
                box = (f'<span class="tfbox">{tick()}{hz(labels[0])}{tick()}{hz(labels[1])}</span>')
            else:
                box = '<span class="tfbox"><span class="ansbox"></span></span>'
            rows.append(f'<li class="tf"><span class="sn-n">({k + 1})</span>{box}'
                        + zh(s, spy[k] if k < len(spy) else None, st, cls='tf-s') + '</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'read_answer':
        passage = i.get('stem_zh') if isinstance(i.get('stem_zh'), str) else None
        if passage:
            out.append('<div class="passage">' + zh(passage, P(i.get('stem_pinyin') if isinstance(i.get('stem_pinyin'), str) else None),
                                                    st, cls='para') + '</div>')
        qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin')) if S('ruby') else []
        ans = as_list(i.get('answer'))
        rows = []
        for k, q in enumerate(qs):
            alen = hanlen(ans[k]) if k < len(ans) and isinstance(ans[k], str) else 10
            rows.append(f'<li><span class="sn-n">({k + 1})</span>' + zh(q, qpy[k] if k < len(qpy) else None, st)
                        + answer_boxes(alen + 1, width - 7) + '</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    else:
        for k, s in enumerate(stems):
            out.append(zh(s if isinstance(s, str) else ' '.join(s), spy[k] if k < len(spy) else None, st))
    return ''.join(out)


def stem_list(rows, stems, width):
    """Short stems in a full-width item run in two columns."""
    short = all(isinstance(s, str) and hanlen(s) <= S('two_max') for s in stems)
    two = width > 100 and short and len(rows) >= 3
    return f'<ol class="stems{" two" if two else ""}">' + ''.join(rows) + '</ol>'


def ex_item(i, n, width):
    prompt = i.get('prompt_zh') or ''
    label = i.get('label_zh')
    if not label:
        dflt = KIND_LABEL.get(i.get('kind'), '')
        starts_verb = len(prompt) > 2 and prompt[1] == '一' and prompt[0] == prompt[2]   # 听一听, 说一说 …
        label = None if (starts_verb or any(prompt.startswith(x) for x in dflt.split(' / ') if x)) else dflt
    if label and prompt.startswith(label.rstrip('。')):
        label = None
    head = [ncircle(i.get('n'))]
    if label:
        head.append(hz(label, 'ex-label'))
    if i.get('stream') == 'L':
        head.append(ext_badge())
    if i.get('follows'):
        head.append(f'<span class="follows">{icon("arrow", "ic-s")}第{esc(i["follows"])}题</span>')
    head.append(pill(r5.skill_of(i)))
    kind = i.get('kind')
    splittable = kind in ('write_paragraph', 'write_sentence', 'reorder', 'read_answer') and width > 100
    return (f'<div class="ex kind-{esc(kind)}{" ex-split" if splittable else ""}"><div class="ex-top"><div class="ex-head">{"".join(head)}</div>'
            + zh(prompt, P(i.get('prompt_pinyin')), S('prompt'), cls='prompt')
            + en(i.get('prompt_en'), 'prompt-en') + '</div>' + ex_body(i, n, width) + '</div>')


def b_exercises(b, u):
    n = u['unit_number']
    items = b.get('items') or []
    # Runs of narrow items flow in two columns (each item kept whole); wide items, and a narrow item
    # standing alone between two wide ones, take the full width.
    segs, pend = [], []
    for i in items:
        if item_is_wide(i, n):
            if pend:
                segs.append(pend)
                pend = []
            segs.append([i])
        else:
            pend.append(i)
    if pend:
        segs.append(pend)
    out = []
    for k, its in enumerate(segs):
        if len(its) > 1:
            if k == 0:      # the header keeps the first pair of items with it (DB-03)
                out.append('<div class="keepgrp">' + header('exercises', kept=False) + '<div class="excols">'
                           + ''.join(ex_item(i, n, W('col')) for i in its[:2]) + '</div></div>')
                its = its[2:]
                if not its:
                    continue
            out.append('<div class="excols">' + ''.join(ex_item(i, n, W('col')) for i in its) + '</div>')
        else:
            item = ex_item(its[0], n, W('full'))
            if k == 0:
                out.append(header('exercises') if 'ex-split' in item[:120] else
                           '<div class="keepgrp">' + header('exercises', kept=False) + item + '</div>')
            else:
                out.append(item)
    return ''.join(out)


def b_activity(b, u):
    n = u['unit_number']
    steps = ''.join(f'<li>{ncircle(k, "ncirc ncs")}' + zh(s.get('zh'), P(s.get('pinyin')), S('body')) + en(s.get('en'), 'en-s') + '</li>'
                    for k, s in enumerate(b.get('steps') or [], 1))
    sm = b.get('say_model')
    say = ('<div class="bubble say-model">' + icon('speech', 'ic-s') + zh(sm.get('zh'), P(sm.get('pinyin')), S('body'))
           + en(sm.get('en'), 'en-s') + '</div>') if sm else ''
    pics = ''.join(fig(p, 'fr') for p in imgs(n, 'activity'))
    mn = b.get('minimum') or {}
    minimum = (f'<div class="minimum">{icon("check", "ic-h")}<div class="min-t">' + zh(mn.get('zh'), P(mn.get('pinyin')), S('body'))
               + en(mn.get('en'), 'en-s') + '</div></div>') if mn else ''
    ol_cls = 'steps' + ('' if S('ruby') else ' steps2')
    ph = max([G['IMAGES'][p]['print_size_mm'][1] + 14 for p in imgs(n, 'activity')] + [40])
    return (keep(header('activity', kept=False), ph) + '<div class="activity box-tint">'
            + f'<div class="act-band">{hz(b.get("title_zh"), "act-zh", S("body") + 1)}'
            f'<span class="act-en" lang="en-AU">{esc(b.get("title_en"))}</span></div>'
            + f'{pics}<ol class="{ol_cls}">{steps}</ol>{say}<div class="clear"></div>'
            + minimum + '</div>')


def b_speaking(b, u):
    m = b.get('model') or {}
    av = fig(G['SPEAK_AVATAR'], 'fl av-l') if G['SPEAK_AVATAR'] else ''
    return ('<div class="keepgrp">' + header('speaking', kept=False) + f'<div class="speakcard">{av}'
            + f'<div class="sc-head">{icon("mic", "ic-h")}{pill("听说")}</div>'
            + zh(m.get('zh'), P(m.get('pinyin')), S('body')) + en(m.get('en'), 'en-s') + '<div class="clear"></div></div></div>')


def b_ican(b, u=None):
    lis = [f'<li>{tick()}<div class="ic-t">' + zh(s.get('zh'), P(s.get('pinyin')), S('body')) + en(s.get('en'), 'en-s') + '</div></li>'
           for s in b.get('statements') or []]
    close = ''
    if b.get('closing_line_zh'):
        close = ('<div class="closing">' + zh(b['closing_line_zh'], P(b.get('closing_line_pinyin')), S('body'), blank='box3')
                 + '</div>')
    body = f'<ul class="ican">{"".join(lis)}</ul>{close}'
    if close and lis:      # the closing line never stands alone at a page top: it keeps the last statement
        body = (f'<ul class="ican">{"".join(lis[:-1])}</ul>' if len(lis) > 1 else '') + \
               f'<div class="keepgrp"><ul class="ican">{lis[-1]}</ul>{close}</div>'
    return header('i_can') + f'<div class="ican-box">{body}</div>'


def b_home(b, u):
    tracks = {t.get('stream'): t for t in b.get('tracks') or []}
    ls, rw = tracks.get('listen_speak', {}), tracks.get('read_write', {})
    days = sorted({d['day'] for t in (ls, rw) for d in t.get('days', [])})

    def cell(t, day):
        d = next((x for x in t.get('days', []) if x['day'] == day), None)
        if not d:
            return '<td class="hc"></td>'
        fol = (f'<span class="follows">{icon("arrow", "ic-s")}{esc(d["follows"])}</span>' if d.get('follows') else '')
        return (f'<td class="hc"><span class="h-tick">{tick()}</span>{fol}'
                + zh(d.get('task_zh'), P(d.get('task_pinyin')), S('home')) + en(d.get('task_en'), 'en-xs') + '</td>')
    rows = ''.join(f'<tr><td class="hday"><span class="dayc">{icon("sun", "ic-sun")}<span class="day-n">{d}</span></span></td>'
                   f'{cell(ls, d)}{cell(rw, d)}</tr>' for d in days)
    return (keep(header('take_home', kept=False), 70 if S('ruby') else 45) + '<table class="home"><thead><tr><th class="th-d"></th>'
            f'<th class="th-l">{pill("听说")}<span class="th-en" lang="en-AU">Listen &amp; Speak · for everyone</span></th>'
            f'<th class="th-w">{pill("读写")}{ext_badge()}<span class="th-en" lang="en-AU">Read &amp; Write · Stream L and anyone who wants more</span></th>'
            f'</tr></thead><tbody>{rows}</tbody></table>')


def b_extension(b, u):
    n = u['unit_number']
    inner = W('full') - 2 * 3.5
    out = []
    cards = b.get('cards') or []
    rc = b.get('radical_corner')
    spot = fam = ''
    if rc:
        spot = ''.join(fig(p) for p in imgs(n, 'extension', lambda e: e['anchor'].startswith('radical corner')))
        fam = ''.join(f'<span class="fchip">{hz(x.get("character"), "fc-g")}<span class="fc-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>'
                      f'<span class="fc-en" lang="en-AU">{esc(x.get("meaning_en"))}</span></span>' for x in rc.get('family') or [])
    radc = (f'<span class="radc{" top" if rc.get("radical") in TOP_RADICALS else ""}">'
            f'<span class="hz" lang="zh-Hans">{esc(rc.get("radical"))}</span></span>') if rc else ''
    # the ink header bar sits inside the ink frame and is kept with the first card row (DB-03)
    head = header('extension', kept=False)
    out.append('<div class="extp">')
    if cards and rc and len(cards) % S('cards'):
        # the radical corner fills the empty place beside the last extension card
        cell = ('<div class="radcell"><div class="rc-lab"><span lang="zh-Hans">部首</span> <span lang="en-AU">Radical corner</span></div>'
                f'<table class="rc-top"><tr><td class="rc-spot">{spot}</td><td class="rc-rad">{radc}</td></tr></table>'
                + zh(rc.get('explain_zh'), P(rc.get('explain_pinyin')), S('body') - 2) + en(rc.get('explain_en'), 'en-s')
                + f'<div class="fam">{fam}</div></div>')
        out.append(card_grid(cards, None, extra=cell, cls='ext-cards', head=head))
        rc = None
    elif cards:
        out.append(card_grid(cards, None, cls='ext-cards', head=head))
    else:
        out.append(keep(head))
    rd = b.get('reading')
    if rd:
        pics = imgs(n, 'extension', lambda e: e['anchor'].startswith('拓展阅读'))
        wide = [p for p in pics if G['IMAGES'][p]['placement'] == 'wide']
        out.append('<div class="ext-reading">')
        sub = (f'<div class="sub-h">{icon("book", "ic-h")}<span lang="zh-Hans">拓展阅读</span>'
               f'<span class="sub-en" lang="en-AU">Extra reading</span></div>')
        fr = [p for p in pics if p not in wide]
        if wide:
            out.append('<div class="keepgrp">' + sub + ''.join(fig(p, 'wide-pic') for p in wide) + KWN + '</div>')
        else:
            out.append(keep(sub, max([G['IMAGES'][p]['print_size_mm'][1] + 14 for p in fr] + [22])))
        out += [fig(p, 'fr') for p in pics if p not in wide]
        out.append(zh(rd.get('title_zh'), P(rd.get('title_pinyin')), S('text_title'), cls='t-title'))
        pys = rd.get('paragraphs_pinyin') or []
        out += [zh(z, P(pys[k] if k < len(pys) else None), S('text'), cls='para') for k, z in enumerate(rd.get('paragraphs_zh') or [])]
        if rd.get('notes'):
            out.append(en(r5.fmt_answer(rd['notes']), 'en-s'))
        out.append('<div class="clear"></div>' + after_tasks(rd.get('after_tasks')) + '</div>')
    wt = b.get('writing_task')
    if wt:
        sc = wt.get('scaffold_zh') or []
        if S('ruby'):
            nbox = 3 * int(inner // S('box'))
        else:
            per = int(inner // S('box'))
            # 160 boxes (was 200): the 200th box pushed Book 4 Unit 7's grid onto a
            # page of its own (round-2 verify V-03); the line below the grid says
            # where to finish a longer answer.
            nbox = math.ceil(160 / per) * per
        out.append(f'<div class="wtask">' + keep(f'<div class="sub-h">{icon("pencil", "ic-h")}<span lang="zh-Hans">写一写</span>'
                   f'<span class="sub-en" lang="en-AU">Writing</span>{pill("读写")}</div>')
                   + zh(wt.get('zh'), P(wt.get('pinyin')), S('body')) + en(wt.get('en'), 'en-s')
                   + ('<div class="scaffold">' + ''.join(zh(s, None, S('home'), tag='span', cls='scf') for s in sc) + '</div>' if sc else '')
                   + boxes(nbox, inner)
                   + ('' if S('ruby') else en('写不完的，写在练习本上。 Finish in your exercise book if you need more room.', 'en-s'))
                   + '</div>')
    out.append('</div>')
    return ''.join(out)


BLOCKS = {
    'review': b_review, 'recite': b_recite, 'characters_core': b_chars, 'vocabulary': b_vocab,
    'text': b_text, 'culture': b_culture, 'exercises': b_exercises, 'activity': b_activity,
    'speaking': b_speaking, 'i_can': b_ican, 'take_home': b_home, 'extension': b_extension,
}


OP_STRIP = 80        # mm: the opener's strip of core characters, recite and 课文 titles


def opener(u):
    n = u['unit_number']
    B = {b['type']: b for b in u['blocks']}
    art = ''.join(fig(p) for p in imgs(n, 'opener'))
    cc = (B.get('characters_core') or {}).get('cards') or []
    rec = B.get('recite') or {}
    tx = B.get('text') or {}
    chips = ''.join(f'<span class="op-chip hz" lang="zh-Hans">{esc(c["character"])}</span>' for c in cc)
    # DB-08: the title never wraps. The band is a fixed table (number · title · strip); the title steps
    # down from unit_zh only if its characters (1 em each) would not fit its cell.
    title_w = 180 - (S('op_circ') + 4) - OP_STRIP - 3
    nz = max(1, hanlen(u.get('title_zh')))
    tsize = min(S('unit_zh'), math.floor(title_w / (nz * 0.3528) * 2) / 2)
    return (f'<div class="opener" id="u{n}">'
            f'<div class="op-art">{art}</div>'
            f'<table class="op-band"><tr><td class="op-nc"><span class="op-num" lang="zh-Hans">第{cn_num(n)}课</span></td>'
            f'<td class="op-titles"><div class="op-zh" lang="zh-Hans" style="font-size:{tsize}pt">{esc(u.get("title_zh"))}</div>'
            f'<div class="op-en" lang="en-AU">{esc(u.get("title_en"))}</div></td>'
            f'<td class="op-strip"><div class="op-row">{icon("tian", "ic-s")}{chips}</div>'
            f'<div class="op-row">{icon("seal", "ic-s")}{hz(rec.get("title_zh"), "op-t")}'
            f'<span class="op-te" lang="en-AU">{esc(rec.get("title_en"))}</span></div>'
            f'<div class="op-row">{icon("book", "ic-s")}{hz(tx.get("title_zh"), "op-t")}</div></td></tr></table>'
            f'</div>')


def render_unit(u):
    n = u['unit_number']
    CUR['unit'] = n
    CUR['blocks'] = u['blocks']
    r5.CURRENT_UNIT[0] = n
    out = [f'<section class="unit u{n}" data-unit="{n}">', opener(u)]
    blocks = u['blocks']
    k = 0
    while k < len(blocks):
        b = blocks[k]
        t = b.get('type')
        if t == 'speaking' and k + 1 < len(blocks) and blocks[k + 1].get('type') == 'i_can':
            out.append(f'<table class="pair2 block b-speak-ican" id="b{n}-speaking"><tr><td class="p2l">{b_speaking(b, u)}</td>'
                       f'<td class="p2r">{b_ican(blocks[k + 1], u)}</td></tr></table>')
            k += 2
            continue
        fn = BLOCKS.get(t)
        if fn:
            out.append(f'<div class="block b-{esc(t)}" id="b{n}-{esc(t)}">' + fn(b, u) + '</div>')
        k += 1
    out.append('</section>')
    return '\n'.join(out)


# --------------------------------------------------------------------------
# Cover, imprint, front matter (§6, §11)
# --------------------------------------------------------------------------
def ruby_word(pairs, cls=''):
    return ''.join(f'<ruby class="{cls}"><rb>{esc(z)}</rb><rt>{esc(p)}</rt></ruby>' for z, p in pairs)


def cover():
    c = G['CFG']
    child = ''.join(fig(p, 'cover-child') for p in imgs(0, 'cover'))
    tpy = ''.join(f'<td class="cv-tpy" lang="zh-Latn-pinyin">{esc(p)}</td>' for _, p in c['title'])
    tzh = ''.join(f'<td class="cv-tzh">{esc(z)}</td>' for z, _ in c['title'])
    school_zh = (ruby_word(SCHOOL_ZH, 'cv-r') if G['BOOK'] <= 2 else esc(''.join(z for z, _ in SCHOOL_ZH)))
    return (f'<section class="cover" id="cover"><div class="cv-ground"></div><div class="cv-lines"></div><div class="cv-glow"></div>'
            f'<div class="cv-school"><div class="cv-school-en" lang="en-AU">{esc(SCHOOL_EN)}</div>'
            f'<div class="cv-school-zh" lang="zh-Hans">{school_zh}</div></div>'
            f'<div class="cv-pig"><div class="cv-glyph" lang="zh-Hans">{esc(c["pigment"])}</div>'
            f'<div class="cv-pig-py" lang="zh-Latn-pinyin">{esc(c["pig_py"])}</div><div class="cv-pig-en" lang="en-AU">{esc(c["pig_en"])}</div></div>'
            f'<div class="cv-window">{child}</div>'
            f'<div class="cv-titleblock"><div class="cv-series" lang="zh-Hans">{esc(SERIES_LINE)}</div>'
            f'<table class="cv-title" lang="zh-Hans"><tr>{tpy}</tr><tr>{tzh}</tr></table>'
            f'<div class="cv-sub" lang="en-AU">{esc(c["subtitle"])}</div>'
            f'<div class="cv-en" lang="en-AU">{esc(COVER_EN)}</div></div>'
            f'<div class="cv-bottom"><div class="cv-years" lang="en-AU">{esc(c["years"])}</div>'
            f'<div class="cv-level" lang="en-AU">{"<br>".join(esc(x) for x in c["align"])}</div></div>'
            '</section>')


def imprint():
    c = G['CFG']
    bd = G['BD']
    return (f'<section class="fm imprint">'
            f'<div class="imp-mark"><span lang="zh-Hans">{esc(c["pigment"])}</span></div>'
            f'<div class="imp-title" lang="zh-Hans">{esc(G["D"].get("series_title_zh", "中文课本"))} {esc(c["book_zh"])} · '
            f'{esc(bd.get("band_name_zh"))}</div>'
            f'<div class="imp-en" lang="en-AU">{esc(c["book_en"])} · {esc(bd.get("band_name_en"))} · {esc(c["subtitle"])}</div>'
            f'<dl class="imp-dl" lang="en-AU">'
            f'<dt>School</dt><dd>{esc(SCHOOL_EN)}, Melbourne, Victoria</dd>'
            f'<dt>Series</dt><dd>中文课本 Chinese Language Series, Books 1–4</dd>'
            f'<dt>Edition</dt><dd>Student edition · design proof, round 2 (December 2026)</dd>'
            f'<dt>ISBN</dt><dd>to be assigned</dd>'
            f'<dt>Years</dt><dd>{esc(c["years"])} · {esc(" / ".join(c["align"]))}</dd>'
            f'<dt>Stroke order</dt><dd>Stroke outlines from Make Me a Hanzi (hanzi-writer-data), Arphic Public License.</dd>'
            f'<dt>Pictures</dt><dd>Placeholders mark where each illustration goes; see PROMPT_PACKAGE.md.</dd>'
            f'</dl></section>')


def fm_head(z, e, sid=None):
    i = f' id="{sid}"' if sid else ''
    return keep(f'<div class="fm-h"{i}><span class="fm-zh" lang="zh-Hans">{esc(z)}</span> '
                f'<span class="fm-en" lang="en-AU">{esc(e)}</span></div>')


TONE_PATH = {'ˉ': 'M4 12H44', 'ˊ': 'M8 20L40 4', 'ˇ': 'M8 4L24 20L40 4', 'ˋ': 'M8 4L40 20'}


def tone_mark(mark):
    mark = (mark or '').strip()
    d = TONE_PATH.get(mark)
    if not d:
        return f'<div class="tone-mark" lang="zh-Latn-pinyin">{esc(mark)}</div>'
    return (f'<div class="tone-mark drawn"><svg class="tm-svg" viewBox="0 0 48 24" aria-hidden="true">'
            f'<path d="{d}" fill="none" stroke="{NEUTRAL["ink"]}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
            f'</svg><span class="tm-t" lang="zh-Latn-pinyin">{esc(mark)}</span></div>')


def front_matter():
    fm = G['BD'].get('front_matter', {})
    out = [cover(), imprint()]
    fms = {e['anchor']: e['id'] for e in G['IMAGES'].values() if e['unit'] == 0 and e['block'] == 'front_matter'}
    meet = next((v for k, v in fms.items() if k.startswith('meet-the-children')), None)
    sec = ['<section class="fm fm-new">']
    if meet:
        names = ''.join(f'<span class="mname"><span class="hz" lang="zh-Hans">{esc(x)}</span>'
                        f'<span class="mn-py" lang="zh-Latn-pinyin">{esc(G["NAME_PY"].get(x, ""))}</span></span>' for x in MEET_NAMES)
        sec.append(fm_head('认识一下', 'Meet the children') + fig(meet, 'wide-pic') + f'<div class="mnames">{names}</div>')
    ds = fm.get('dear_student') or {}
    if ds:
        dpic = next((v for k, v in fms.items() if k == 'dear_student'), None)
        pys = ds.get('paragraphs_pinyin') or []
        paras = ''.join(zh(z, P(pys[k] if k < len(pys) else None), S('body'), cls='para') for k, z in enumerate(ds.get('paragraphs') or []))
        # the Kai in two columns; the picture sits beside the English note, not in the Kai (DC-04)
        sec.append('<div class="dear">' + fm_head('亲爱的同学', 'Dear student') + f'<div class="dear-cols">{paras}</div>'
                   + '<table class="dear-foot"><tr>' + (f'<td class="df-pic">{fig(dpic)}</td>' if dpic else '')
                   + (f'<td class="df-en"><div class="cream">{en(ds.get("en"), "en-body")}</div></td>' if ds.get('en') else '')
                   + '</tr></table></div>')
    sec.append('</section>')
    out.append(''.join(sec))
    cv = fm.get('conventions') or []
    ip = fm.get('instruction_page')
    sec = ['<section class="fm fm-flow">']
    if cv:
        rows = ''.join(f'<tr><td class="cv-ic">{icon(CONV_ICON[x["zh"]], "ic-h") if x.get("zh") in CONV_ICON else ""}</td>'
                       f'<td class="cv-zh">{zh(x.get("zh"), None, S("body"))}</td><td class="cv-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</td>'
                       f'<td class="cv-en" lang="en-AU">{esc(x.get("en"))}</td></tr>' for x in cv)
        sec.append(fm_head('怎么用这本书', 'How to use this book') + f'<table class="conv-t">{rows}</table>')
    if ip:
        grid = ''.join(f'<span class="icell"><span class="ic-g hz" lang="zh-Hans">{esc(x.get("zh"))}</span>'
                       f'<span class="ic-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span></span>' for x in ip.get('rows') or [])
        sec.append('<div class="instr keepgrp">' + fm_head(ip.get('title_zh'), ip.get('title_en'))
                   + zh(ip.get('note_zh'), P(ip.get('note_pinyin')), S('body')) + en(ip.get('note_en'), 'en-body')
                   + f'<div class="igrid">{grid}</div></div>')
    sec.append('</section>')
    out.append(''.join(sec))
    pp = fm.get('pinyin_page')
    if pp:
        body = ''.join(en(x, 'en-body') for x in str(pp.get('body_en', '')).split('\n\n'))
        tone_imgs = {}
        for k, v in fms.items():
            m = re.match(r'^pinyin_page tones: (\S+)', k)
            if m:
                tone_imgs[m.group(1)] = v
        cells, neutral = [], []
        for t in pp.get('tones') or []:
            iid = tone_imgs.get(t.get('example'))
            pic = fig(iid) if iid else f'<div class="tone-ic">{icon("speech", "ic-big")}</div>'
            cell = (f'<div class="tone">{pic}{tone_mark(t.get("mark"))}'
                    f'<div class="tone-ex" lang="zh-Latn-pinyin">{esc(t.get("example"))}</div>'
                    f'<div class="tone-en" lang="en-AU">{esc(t.get("meaning_en"))}</div>'
                    f'<div class="tone-sh" lang="en-AU">{esc(t.get("shape_en"))}</div></div>')
            (cells if iid else neutral).append(cell)
        out.append('<section class="fm fm-flow pinyinp"><div class="keepgrp">' + fm_head(pp.get('title_zh'), pp.get('title_en'))
                   + f'<div class="pp-body">{body}</div>'
                   + '<div class="tones">' + ''.join(cells) + ''.join(neutral) + '</div></div></section>')
    ct = (fm.get('contents') or {}).get('rows') or []
    rows = []
    for r in ct:
        n = r.get('unit_number')
        chips = ''.join(f'<span class="op-chip sm hz" lang="zh-Hans">{esc(c)}</span>' for c in r.get('core_characters') or [])
        rows.append(f'<tr><td class="ct-n"><span class="ucirc">{n}</span></td>'
                    f'<td class="ct-t"><div class="ct-tz" lang="zh-Hans">{esc(r.get("title_zh"))}</div><div class="ct-te" lang="en-AU">{esc(r.get("title_en"))}</div></td>'
                    f'<td class="ct-x"><div>{icon("book", "ic-s")}{hz(r.get("text_title_zh"))}</div>'
                    f'<div>{icon("seal", "ic-s")}{hz(r.get("recite_zh"))} <span class="en-xs" lang="en-AU">{esc(r.get("recite_en"))}</span></div></td>'
                    f'<td class="ct-c">{chips}</td></tr>')
    out.append('<section class="fm fm-flow contents">' + fm_head('目录', 'Contents') + '<table class="toc">' + ''.join(rows) + '</table></section>')
    return '\n'.join(out)


# --------------------------------------------------------------------------
# Back matter (§11)
# --------------------------------------------------------------------------
def back_review(rv):
    out = ['<section class="back backreview" id="back">', fm_head(rv.get('title_zh'), rv.get('title_en'))]
    out += [fig(p, 'fr') for p in imgs(0, 'back_matter')]
    for b in rv.get('blocks') or []:
        t = b.get('type')
        note = zh(b.get('note_zh'), P(b.get('note_pinyin')), S('body')) + en(b.get('note_en'), 'en-s') if b.get('note_zh') else ''
        if t == 'review':
            out.append('<div class="block">' + header('review') + '<div class="box-tint review">'
                       + char_circles(b.get('read_chars') or [], cls='rcirc rv')
                       + '<div class="say">' + pill('听说') + '<div class="say-grid">' + ''.join(
                           '<div class="saychip">' + zh(s.get('zh'), P(s.get('pinyin')), S('body')) + en(s.get('en'), 'en-s') + '</div>'
                           for s in b.get('say_prompts') or []) + '</div></div>')
            ft = b.get('find_task')
            if ft:
                out.append('<div class="find">' + pill('读写') + zh(ft.get('zh'), P(ft.get('pinyin')), S('body'), cls='inl') + en(ft.get('en'), 'en-s') + '</div>')
            out.append('<div class="clear"></div></div></div>')
        elif t == 'recite_index':
            rows = ''.join(f'<tr><td><span class="ucirc">{esc(x.get("unit"))}</span></td>'
                           f'<td>{icon("seal", "ic-s")}{hz(x.get("title_zh"), "ri-zh")}</td>'
                           f'<td lang="en-AU">{esc(x.get("title_en"))}</td>'
                           f'<td>{hz(str(x.get("dynasty") or "") + " · " + str(x.get("author") or ""))}</td><td>{tick()}</td></tr>'
                           for x in b.get('items') or [])
            out.append('<div class="block">' + header('recite') + note + f'<table class="ridx">{rows}</table></div>')
        elif t == 'character_recall':
            rows = ''.join(f'<tr><td><span class="ucirc">{esc(x.get("unit"))}</span></td>'
                           f'<td class="cr-t">{hz(x.get("title_zh"))}</td>'
                           f'<td>' + ''.join(f'<span class="rchip">{tick()}{hz(c)}</span>' for c in x.get('core') or [])
                           + '</td><td>' + ''.join(f'<span class="rchip ext">{tick()}{hz(c)}</span>' for c in x.get('extension') or [])
                           + '</td></tr>' for x in b.get('rows') or [])
            out.append('<div class="block">' + header('characters_core') + note
                       + f'<table class="recall"><thead><tr><th></th><th></th><th>{icon("tian", "ic-s")}</th><th>{ext_badge()}</th></tr></thead>{rows}</table></div>')
        elif t == 'vocabulary_review':
            st = b.get('say_task') or {}
            units = ''.join(f'<div class="vr-unit"><div class="vr-h"><span class="ucirc">{esc(x.get("unit"))}</span>'
                            f'{hz(x.get("title_zh"))}</div><div class="chips">'
                            + ''.join(f'<span class="chip">{hz(w.get("word"))}<span class="chip-py" lang="zh-Latn-pinyin">{esc(w.get("pinyin"))}</span></span>'
                                      for w in x.get('words') or []) + '</div></div>' for x in b.get('units') or [])
            out.append('<div class="block">' + header('vocabulary') + note
                       + ('<div class="find">' + pill('听说') + zh(st.get('zh'), P(st.get('pinyin')), S('body'), cls='inl') + en(st.get('en'), 'en-s') + '</div>' if st else '')
                       + f'<div class="vr-units">{units}</div></div>')
        elif t == 'i_can':
            out.append('<div class="block ican2">' + b_ican(b) + '</div>')      # two columns: no near-empty last page (DB-07)
    out.append('</section>')
    return '\n'.join(out)


def appendix(ap):
    def tbl(heads, rows, cls='apx'):
        return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in heads) + '</tr></thead><tbody>'
                + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')

    def h2(z, e):
        return keep(f'<h2 class="apx-h"><span lang="zh-Hans">{esc(z)}</span> <span class="en-h" lang="en-AU">{esc(e)}</span></h2>')

    def th(z):
        return f'<span lang="zh-Hans">{esc(z)}</span>'
    out = ['<section class="back appendix">', fm_head('附录', 'Appendix')]
    for key, z, e in (('core_characters', '会写的字（核心）', 'Core characters'),
                      ('extension_characters', '会写的字（拓展）', 'Extension characters')):
        items = ap.get(key) or []
        if items:
            out.append(h2(z, e) + '<div class="apx-cols">' + tbl(['#', th('字'), 'pinyin', 'English', th('画'), th('部首'), th('课')], [
                [esc(x.get('n')), hz(x.get('character'), 'apx-zh'), f'<span lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>',
                 f'<span lang="en-AU">{esc(x.get("meaning_en"))}</span>', esc(x.get('strokes')), hz(x.get('radical')), esc(x.get('unit'))]
                for x in items]) + '</div>')
    rc = ap.get('recognise_characters') or []
    if rc:
        by = collections.OrderedDict()
        for x in rc:
            by.setdefault(x.get('unit'), []).append(x.get('character'))
        out.append(h2('会认的字', 'Characters to recognise') + tbl([th('课'), th('字')], [
            [esc(k), ' '.join(f'<span class="apx-rc">{hz(c, "apx-zh")}<span class="apx-py" lang="zh-Latn-pinyin">{esc(G["READING"].get(c, ""))}</span></span>' for c in v)]
            for k, v in by.items()], 'apx apx-rec'))
    vi = ap.get('vocabulary_index') or []
    if vi:
        out.append(h2('词语索引', 'Word index') + '<div class="apx-cols">' + tbl([th('词'), 'pinyin', 'English', '', th('课')], [
            [hz(x.get('word'), 'apx-zh'), f'<span lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>',
             f'<span lang="en-AU">{esc(x.get("meaning_en"))}</span>', ext_badge() if x.get('tier') == 'L' else '',
             esc(', '.join(str(k) for k in x.get('units') or []))] for x in vi], 'apx apx-voc') + '</div>')
    po = ap.get('poems') or []
    if po:
        out.append(h2('诵读', 'Poems and chants') + tbl([th('课'), th('篇名'), 'English', th('作者'), th('朝代')], [
            [esc(x.get('unit')), hz(x.get('title_zh'), 'apx-zh'), f'<span lang="en-AU">{esc(x.get("title_en"))}</span>',
             hz(x.get('author')), hz(x.get('dynasty'))] for x in po]))
    rcs = ap.get('radical_corners') or []
    if rcs:
        out.append(h2('部首', 'Radical corners') + tbl([th('课'), th('部首'), th('同族字')], [
            [esc(x.get('unit')), hz(x.get('radical'), 'apx-zh'), ' '.join(hz(c, 'apx-zh') for c in x.get('family') or [])] for x in rcs]))
    tot = ap.get('totals') or {}
    rows = [[hz(TOTAL_LABEL[k][0]), f'<span lang="en-AU">{esc(TOTAL_LABEL[k][1])}</span>', esc(v)]
            for k, v in tot.items() if k in TOTAL_LABEL]
    if rows:
        out.append(h2('总计', 'Totals') + tbl(['', '', ''], rows, 'apx apx-tot'))
    out.append('</section>')
    return '\n'.join(out)


# --------------------------------------------------------------------------
# CSS
# --------------------------------------------------------------------------
KAI = '"FZKai-Z03S", "FZKai-Z03", "STKaiti", "KaiTi", "AR PL UKai CN", serif'
SONG = '"Source Han Serif SC", "Noto Serif CJK SC", "Songti SC", "WenQuanYi Zen Hei", serif'
HEI = '"Source Han Sans SC", "Noto Sans CJK SC", "WenQuanYi Zen Hei", sans-serif'
PY = '"Andika", "Andika New Basic", "Inter", "DejaVu Sans", sans-serif'
ENH = '"Nunito", "Inter", "DejaVu Sans", sans-serif'
NUM = '"Schibsted Grotesk", "Inter", sans-serif'


def enb():
    return ('"Andika", "DejaVu Sans", sans-serif' if G['BOOK'] <= 2
            else '"Source Serif 4", "DejaVu Serif", "Liberation Serif", serif')


def page_css():
    c, bd = G['CFG'], G['BD']
    verso = f'{c["book_zh"]} · {bd.get("band_name_zh", "")} {bd.get("band_name_en", "")}'
    folio = (f'content: counter(page); width: 7mm; height: 7mm; border-radius: 3.5mm; text-align: center; '
             f'font: 800 9pt/7mm {ENH}; color: {NEUTRAL["ink"]}; background: {c["at"]}; margin-top: 1mm;')
    head = f'vertical-align: top; padding-top: 6.2mm; font: 8.5pt {HEI};'
    out = []
    for u in bd['units']:
        n = u['unit_number']
        recto = f'第 {n} 课 · {u.get("title_zh", "")}  {u.get("title_en", "")}'
        out.append(f'@page u{n}:left {{ @top-left {{ content: "{verso}"; color: {NEUTRAL["soft"]}; {head} }}'
                   f' @bottom-left {{ {folio} }} }}')
        out.append(f'@page u{n}:right {{ @top-right {{ content: "{recto}"; color: {c["ad"]}; {head} }}'
                   f' @bottom-right {{ {folio} }} }}')
        out.append(f'@page :nth(1 of u{n}) {{ margin: 0 15mm 15mm 15mm; @top-left {{ content: none; }} @top-right {{ content: none; }} }}')
        out.append(f'.unit.u{n} {{ page: u{n}; }}')
    out.append(f'@page back:left {{ @top-left {{ content: "{verso}"; color: {NEUTRAL["soft"]}; {head} }} @bottom-left {{ {folio} }} }}')
    out.append(f'@page back:right {{ @top-right {{ content: string(backhead); color: {c["ad"]}; {head} }} @bottom-right {{ {folio} }} }}')
    out.append(f'@page front:left {{ @bottom-left {{ {folio} }} }}')
    out.append(f'@page front:right {{ @bottom-right {{ {folio} }} }}')
    return '\n'.join(out)


def kai_css():
    out = []
    for s in sorted(KAI_SIZES):
        rt = 10 if s >= 20 else 9 if s >= 14 else 8.5
        if not S('ruby'):
            rt = 7.5
        out.append(f'.{kcls(s)} {{ font-size: {s}pt; }} .{kcls(s)} rt {{ font-size: {rt}pt; }}')
    return '\n'.join(out)


def css():
    c = G['CFG']
    s = G['S']
    d = dict(KAI=KAI, SONG=SONG, HEI=HEI, PY=PY, ENH=ENH, ENB=enb(), NUM=NUM, **NEUTRAL,
             ac=c['ac'], ad=c['ad'], at=c['at'], at2=c['at2'], ar=c['ar'], **{k: v for k, v in s.items() if not isinstance(v, (tuple, bool))})
    d['cellmm'] = s['cell']
    d['cellw'] = s['cell'] + 2.5
    d['cw'] = (180 - 4 * (s['cards'] - 1)) / s['cards']
    d['side'] = 52 if s['cards'] == 2 else 28
    d['box_in'] = round(s['box'] * 0.62, 1)
    d['plain_lh'] = s['lh']
    d['op_band'] = 26 if s['cards'] == 2 else 22
    d['op_nc_w'] = s['op_circ'] + 4
    d['op_strip'] = OP_STRIP
    return CSS_TEMPLATE % d


CSS_TEMPLATE = """
@page { size: A4; bleed: 3mm; margin: 14mm 13mm 15mm 17mm; }
@page :left { margin-left: 13mm; margin-right: 17mm; }
@page :right { margin-left: 17mm; margin-right: 13mm; }
@page cover { margin: 0; }
* { box-sizing: border-box; }
/* WeasyPrint's default stylesheet sets ol, ul { break-before: avoid }, which kept
   recite steps from leaving the poem panel (round-2 verify V-02). */
ol, ul { break-before: auto; page-break-before: auto; }
table.conv-t tr, table.toc tr { break-inside: avoid; page-break-inside: avoid; }
.keepgrp { break-inside: avoid; page-break-inside: avoid; }
.kwn { height: 24mm; margin-bottom: -24mm; }
html { color: %(ink)s; font-family: %(ENB)s; font-size: %(en_body)spt; line-height: 1.32; }
body { margin: 0; --ac: %(ac)s; --ad: %(ad)s; --at: %(at)s; --at2: %(at2)s; --ar: %(ar)s; }
p { margin: 0; } figure { margin: 0; } ol, ul { margin: 0; padding: 0; list-style: none; }
table { border-collapse: collapse; } td, th { vertical-align: top; padding: 0; }
.clear { clear: both; }

/* --- type: Kai for every learnable string (§3.1) --- */
.zh, .hz, .kai { font-family: %(KAI)s; font-weight: normal; font-style: normal; }
.zh { line-height: %(plain_lh)s; }
.en, .en-s, .en-xs, .en-body, .prompt-en, .gloss, .ety-en, .ex-en, .setting-en, .stem-en { font-family: %(ENB)s; color: %(soft)s; }
.en-body { font-size: %(en_body)spt; line-height: %(en_lead)spt; color: %(ink)s; margin: 1.5mm 0; }
.en-s { font-size: %(body_en)spt; line-height: 1.3; margin-top: .3mm; }
.en-xs { font-size: %(home_en)spt; line-height: 1.25; }
.pyl { font-family: %(PY)s; font-size: 8.5pt; color: %(soft)s; }
.rp { line-height: 1.1; }
.rp ruby { display: inline-table; text-align: center; vertical-align: baseline; padding: 0 0 .2em; margin: 0 .03em; border-collapse: collapse; border-spacing: 0; text-indent: 0; }
.rp rb { display: table-row-group; font-family: %(KAI)s; }
.rp rt { display: table-header-group; font-family: %(PY)s; color: %(soft)s; line-height: 1.1; }
.nw { white-space: nowrap; }
.rp .pw { margin-right: .08em; }
.zh, .hz { overflow-wrap: break-word; }
.inl { display: inline; }

/* blanks */
.bl-line { display: inline-block; width: 3em; border-bottom: .8pt solid %(ink)s; height: 1em; vertical-align: baseline; }
.bl-paren { white-space: nowrap; }
.bl-gap { display: inline-block; width: 2.2em; }
.bl-box { display: inline-block; white-space: nowrap; vertical-align: -0.3em; }

/* writing boxes: 田字格 (Books 1–2), 方格 (Books 3–4) */
.tz { position: relative; display: inline-block; width: %(box)smm; height: %(box)smm; border: .75pt solid %(ad)s;
      margin: 0 -.75pt -.75pt 0; vertical-align: top; text-align: center; background: #fff; }
.tz::before { content: ""; position: absolute; left: 0; right: 0; top: 50%%; border-top: .5pt dashed %(ar)s; }
.tz::after { content: ""; position: absolute; top: 0; bottom: 0; left: 50%%; border-left: .5pt dashed %(ar)s; }
.tz.gz::before, .tz.gz::after { display: none; }
.tz .g { position: relative; z-index: 2; }
.tz-in { width: %(box_in)smm; height: %(box_in)smm; }
.tzrows { margin: 1mm 0 .5mm; }
.tzrow { white-space: nowrap; height: %(box)smm; }
.gz { border-color: %(ar)s; }
.tzrow + .tzrow { margin-top: .75pt; }

/* --- figures and placeholders (§11) --- */
.fig { position: relative; display: block; overflow: hidden; break-inside: avoid; }
.fig img { display: block; width: 100%%; height: 100%%; object-fit: cover; }
.fig-card img, .fig-icon img, .fig-avatar img, .fig-spot img { object-fit: contain; }
.fig-avatar { border-radius: 50%%; }
.fig .ph { display: none; }
.fig.no-img .ph, .fig.broken .ph { display: block; }
.fig.broken img { display: none; }
.ph { position: absolute; left: 0; top: 0; right: 0; bottom: 0; background-color: %(at)s;
      border: 1pt dashed %(ad)s; color: %(ad)s; text-align: center; padding: 2mm; white-space: normal;
      font-family: "DejaVu Sans", sans-serif; overflow: hidden;
      background-image: repeating-linear-gradient(45deg, rgba(255,255,255,0) 0, rgba(255,255,255,0) 3mm, rgba(255,255,255,.5) 3mm, rgba(255,255,255,.5) 6mm); }
.fig-avatar .ph { border-radius: 50%%; padding: 3.5mm .8mm 0; }
.ph-glyph { display: block; width: 9mm; height: 9mm; margin: 2mm auto 1mm; color: %(ad)s; }
.ph-glyph-xs { display: block; width: 6mm; height: 6mm; margin: 1.5mm auto 0; color: %(ad)s; }
.ph-xs { padding: 0; }
.ph span { display: block; }
.ph span.hz { display: inline; }
.ph-id { font-size: 8pt; font-weight: bold; overflow-wrap: anywhere; word-break: break-all; }
.ph-px { font-size: 7pt; }
.ph-brief { font-size: 7.5pt; font-style: italic; margin: 1mm auto 0; max-width: 150mm; color: %(soft)s; overflow-wrap: anywhere; }
.ph-sm { padding: 1mm; } .ph-sm .ph-id { font-size: 6pt; margin-top: 1mm; } .ph-sm .ph-px { font-size: 5.5pt; }
.fig-avatar .ph-sm .ph-id { font-size: 4.6pt; margin-top: 0; } .fig-avatar .ph-px { display: none; }
.fig-opener .ph { padding-top: 40mm; }
.fr { float: right; margin: 0 0 2.5mm 4mm; }
.fl { float: left; margin: 0 3mm 1.5mm 0; }
.wide-pic { margin: 0 0 3mm; }
.scene-r { border-left: 4mm solid #fff; border-bottom: 2mm solid #fff; margin: 0; box-sizing: content-box; }

/* --- block headers (§5.2) --- */
.block { margin: 0 0 %(gap)smm; }
.bh { margin: 1mm 0 2mm; break-after: avoid; page-break-after: avoid; border-bottom: 1pt solid %(ac)s; height: 7mm; }
.tab { display: inline-block; background: %(ac)s; color: #fff; border-radius: 2.5mm 2.5mm 0 0; padding: 0 3mm 0 2.5mm;
       height: 7mm; line-height: 7mm; vertical-align: bottom; }
.tab-zh { font: bold %(tab_zh)spt/7mm %(SONG)s; }
.tab .ic-h { color: #fff; width: 5mm; height: 5mm; vertical-align: -1.1mm; margin-right: 1.5mm; }
.bh-en { display: inline-block; margin-left: 2.5mm; font: bold %(tab_en)spt/7mm %(ENH)s; font-variant: small-caps; letter-spacing: .04em; color: %(soft)s; vertical-align: bottom; }
.bh-note { float: right; font: %(label)spt/7mm %(ENH)s; color: %(soft)s; }
.bh-ink { border-bottom: none; background: %(ink)s; border-radius: 2mm 2mm 0 0; height: 7.5mm; margin-bottom: 0; }
.tab-ink { display: inline-block; color: #fff; padding: 0 3mm; height: 7.5mm; line-height: 7.5mm; }
.tab-ink .ic-h { color: #fff; width: 5mm; height: 5mm; vertical-align: -1.1mm; margin-right: 1.5mm; }
.tab-ink .tab-zh { line-height: 7.5mm; }
.bh-ink .bh-en { color: #E9E4DE; line-height: 7.5mm; }
.ic, .ic-h { width: 5mm; height: 5mm; color: %(ad)s; vertical-align: middle; }
.ic-s { width: 3.6mm; height: 3.6mm; vertical-align: -0.6mm; margin-right: .8mm; color: %(ad)s; }
.ic-b { width: 7mm; height: 7mm; color: %(ad)s; float: left; margin: 0 2mm 0 0; }
.ic-big { width: 14mm; height: 14mm; color: %(ad)s; }

.box-tint { background: %(at)s; border-radius: 2.5mm; padding: %(pad)smm; border: .5pt solid %(ar)s; }
.edge { border-left: 2mm solid %(ac)s; }
.cream { background: %(paper2)s; border-radius: 2mm; padding: 2mm 3mm; margin: 2mm 0; }

/* pills and badges (§5.3) */
.pill { display: inline-block; border-radius: 2.5mm; padding: .2mm 2mm; font: %(label)spt/1.5 %(HEI)s; vertical-align: middle; white-space: nowrap; }
.pill-listen { background: %(at2)s; color: %(ad)s; } .pill-listen .ic-s { color: %(ad)s; }
.pill-write { background: %(ad)s; color: #fff; } .pill-write .ic-s { color: #fff; }
.badge-ext { display: inline-block; border-radius: 2.5mm; padding: .2mm 2mm; background: %(ink)s; color: #fff; font: %(label)spt/1.5 %(HEI)s; white-space: nowrap; vertical-align: middle; margin-left: 1mm; }
.badge-ext .ic-s { color: #fff; }
.tpill { display: inline-block; background: %(at2)s; color: %(ad)s; border-radius: 2.5mm; padding: 0 1.6mm; margin: 0 1mm .6mm 0; font: %(label)spt/1.5 %(HEI)s; white-space: nowrap; }
.ncirc { display: inline-block; width: %(ncirc)smm; height: %(ncirc)smm; border-radius: 50%%; background: %(ac)s; color: #fff;
         text-align: center; font: 800 %(ncirc_pt)spt/%(ncirc)smm %(ENH)s; margin-right: 1.5mm; vertical-align: middle; }
.ncs { width: 5mm; height: 5mm; font-size: 8pt; line-height: 5mm; }
.ucirc { display: inline-block; width: 8mm; height: 8mm; border-radius: 4mm; background: %(ac)s; color: #fff; text-align: center; font: 800 10pt/8mm %(ENH)s; }
.tick { display: inline-block; width: 4.5mm; height: 4.5mm; border: .75pt solid %(soft)s; border-radius: 1mm; vertical-align: middle; margin: 0 1mm; background: #fff; }
.tickc { display: inline-block; width: 4.5mm; height: 4.5mm; border: .75pt solid %(soft)s; border-radius: 2.25mm; vertical-align: middle; margin-right: 1mm; background: #fff; }
.follows { display: inline-block; font: %(label)spt/1.5 %(HEI)s; color: %(ad)s; border: .6pt solid %(ar)s; border-radius: 2.5mm; padding: 0 1.6mm; margin-left: 1mm; vertical-align: middle; white-space: nowrap; }
.lbl { font: bold %(label)spt %(HEI)s; color: %(ad)s; margin-right: 1.5mm; }
.lbl-en { font: %(label)spt %(ENH)s; color: %(soft)s; }

/* opener (§8) */
.opener { margin: 0 0 %(gap)smm; }
.op-art { margin: -3mm -18mm 0; height: %(op_h)smm; }
.op-art .fig { width: 216mm !important; }
table.op-band { width: 100%%; table-layout: fixed; margin-top: 3mm; border-bottom: 1pt solid %(ac)s; }
table.op-band td { vertical-align: middle; padding-bottom: 3mm; }
td.op-nc { width: %(op_nc_w)smm; padding-right: 4mm; }
.op-num { display: block; width: %(op_circ)smm; height: %(op_circ)smm; border-radius: 50%%; background: %(ac)s; color: #fff; text-align: center;
          font: 900 %(ncirc_pt)spt/%(op_circ)smm %(SONG)s; font-size: 13pt; }
.op-zh { font: 900 %(unit_zh)spt/1.15 %(SONG)s; color: %(ad)s; white-space: nowrap; }
.op-en { font: 800 %(unit_en)spt %(ENH)s; color: %(ink)s; }
td.op-titles { padding-right: 3mm; }
td.op-strip { width: %(op_strip)smm; }
.op-row { margin: .8mm 0; }
.op-row .ic-s { margin-right: 1.5mm; }
.op-chip { display: inline-block; width: %(chip)smm; height: %(chip)smm; text-align: center; border-radius: 1.5mm; background: %(at)s;
           border: .6pt solid %(ar)s; font-size: %(chip_pt)spt; line-height: %(chip)smm; margin-right: .8mm; vertical-align: middle; }
.op-chip.sm { width: 6.5mm; height: 6.5mm; font-size: 12pt; line-height: 6.5mm; margin: 0 .6mm .6mm 0; }
.op-t { font-size: %(body)spt; margin-right: 2mm; vertical-align: middle; } .op-te { font: %(label)spt %(ENH)s; color: %(soft)s; vertical-align: middle; }

/* review */
.review .fr { margin-left: 4mm; }
.rrow { margin: 0 0 1.5mm; }
.rcirc { display: inline-block; text-align: center; margin: 0 1.2mm 1mm 0; vertical-align: top; }
.rc-o { display: block; width: %(rec_cell)smm; height: %(rec_cell)smm; border-radius: 50%%; background: #fff; border: .75pt solid %(ac)s; }
.rc-g { display: block; font-size: %(rec_g)spt; line-height: %(rec_cell)smm; }
.rc-py { display: block; font: %(rec_py)spt %(PY)s; color: %(soft)s; margin-top: .3mm; }
.rcirc.rv .rc-o { width: %(review_circ)smm; height: %(review_circ)smm; }
.rcirc.rv .rc-g { font-size: %(review_g)spt; line-height: %(review_circ)smm; }
.chips { margin: 1mm 0 1.5mm; }
.chip { display: inline-block; background: #fff; border: .5pt solid %(ar)s; border-radius: 1.5mm; padding: .3mm 1.5mm; margin: 0 1mm 1mm 0; text-align: center; font-size: %(voc_w)spt; vertical-align: top; }
.chip-py { display: block; font: %(voc_py)spt %(PY)s; color: %(soft)s; }
.say, .find { margin: 1.5mm 0 0; }
.say-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 4mm; margin-top: 1mm; }
.saychip { background: #fff; border-radius: 2mm; padding: 1.2mm 2.5mm; margin: 0 0 1.5mm; break-inside: avoid; border: .5pt solid %(ar)s; break-inside: avoid; }
.find .pill { margin-right: 2mm; }
.bubble { background: #fff; border-radius: 3mm; padding: 1.2mm 3mm; margin: 0 0 1.5mm; border: .5pt solid %(ar)s; }

/* recite */
.recite-p { background: %(at)s; border: .75pt solid %(ar)s; border-radius: 2.5mm; break-inside: auto; }
.rp-open { border-bottom: none; border-radius: 2.5mm 2.5mm 0 0; }
.rp-foot { border-top: none; border-radius: 0 0 2.5mm 2.5mm; break-inside: avoid; }
table.recite, table.recite tr, .rec-lines, ol.follow { break-inside: avoid; page-break-inside: avoid; }
table.recite { width: 100%%; }
.recite-p ol.follow { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1fr); column-gap: 4mm; padding: 0 %(pad)smm %(pad)smm; }
td.rec-l { width: 66.6%%; padding: %(pad)smm; }
td.rec-r { padding: %(pad)smm %(pad)smm %(pad)smm 0; }
td.rec-r .fig { margin: 0 0 2mm; }
.rec-title { margin-bottom: .5mm; }
.rt-zh { color: %(ad)s; margin-right: 2mm; }
.rt-en { font: italic %(body_en)spt %(ENB)s; color: %(soft)s; }
.rec-meta { color: %(soft)s; font-size: %(body_en)spt; font-size: 10pt; margin: 0 0 1.5mm; }
.rec-lines { text-align: center; padding: 1mm 0; }
.rec-classical { border-left: 1.2pt solid %(ac)s; }
.rline { white-space: nowrap; margin: 0 0 .8mm; }
.gloss { font-size: %(body_en)spt; font-style: italic; line-height: 1.3; margin: 0 0 1.5mm; }
.apprec { background: #fff; border-radius: 2mm; padding: 1.5mm 2mm; margin: 1.5mm 0 0; text-align: left; }
ol.steps li { margin: 0 0 1.5mm; position: relative; padding-left: 7mm; break-inside: avoid; }
ol.steps li .ncirc { position: absolute; left: 0; top: .5mm; }
ol.follow li { padding-left: 6.5mm; }
ol.steps2 { column-count: 2; column-gap: 5mm; }

/* character cards (§7) */
table.cardgrid { width: 100%%; table-layout: fixed; border-collapse: separate; border-spacing: 0; margin: 0; }
table.cardgrid tr { break-inside: avoid; page-break-inside: avoid; }
td.cg-td { padding: 0 2mm 2.5mm 0; }
td.cg-td + td.cg-td { padding-left: 2mm; }
table.cg2 td.cg-td + td.cg-td { padding-right: 0; }
table.cg3 td.cg-td:last-child { padding-right: 0; }
.ccard { position: relative; border: .75pt solid %(rule)s; border-radius: 2.5mm; padding: %(card_pad)smm; background: %(paper2)s; }
.anchor-star { position: absolute; left: .8mm; top: .5mm; z-index: 3; }
.ic-star { width: 4mm; height: 4mm; color: %(ac)s; fill: %(ac)s; }
table.cc-top { width: 100%%; table-layout: fixed; }      /* ruby in the side column has no usable min-content width */
td.cc-cellw { width: %(cellw)smm; padding-right: 2.5mm; }
.scell { position: relative; width: %(cellmm)smm; height: %(cellmm)smm; background: %(paper)s; border: 1pt solid %(ac)s; border-radius: 1.5mm; overflow: hidden; }
.scell::before { content: ""; position: absolute; left: 0; right: 0; top: 50%%; border-top: .5pt dashed %(ar)s; }
.scell::after { content: ""; position: absolute; top: 0; bottom: 0; left: 50%%; border-left: .5pt dashed %(ar)s; }
.scell svg { position: absolute; left: 0; top: 0; width: 100%%; height: 100%%; z-index: 1; }
.scell-g { position: absolute; left: 0; right: 0; top: 0; text-align: center; font-size: 60pt; line-height: %(cellmm)smm; z-index: 1; }
.cc-py { font: bold %(card_py)spt %(PY)s; color: %(ad)s; }
.cc-mean { font: bold %(card_en)spt %(ENB)s; color: %(ink)s; }
.cc-id { margin-bottom: .6mm; line-height: 1.25; }
.cc-chips { margin-bottom: .5mm; }
.ety { line-height: 1.4; margin-top: .3mm; }
.ety-lab, .ex-lab { display: inline-block; font: %(label)spt/1.45 %(HEI)s; color: %(ad)s; background: %(at)s; border-radius: 1.5mm; padding: 0 1.2mm; margin-right: 1.2mm; white-space: nowrap; }
.ety-lab .ic-s { width: 3mm; height: 3mm; }
.ety-en { font-size: %(ety_en)spt; line-height: 1.3; margin: .8mm 0 0; }
.cc-row { margin: 1mm 0 0; line-height: 1.3; }
.cmp { margin: 0 1.5mm 0 0; }
.cmp-w, .cmp-py { white-space: nowrap; }
.cmp-py { font: %(cmp_py)spt %(PY)s; color: %(ad)s; margin-left: .8mm; }
.cmp-en { font: %(ety_en)spt %(ENB)s; color: %(soft)s; margin-left: .8mm; white-space: normal; }
.cc-ex .zh { display: inline; }
.cc-ex .ex-en { margin-left: .5mm; }
.ex-en { font-size: %(ety_en)spt; line-height: 1.25; }
.trace { margin-top: 1.2mm; white-space: nowrap; border-top: .5pt dashed %(rule)s; padding-top: 1.2mm; }
.ccard-c .trace { border-top: none; padding-top: 0; margin-top: 1.2mm; }
.trow { white-space: nowrap; height: %(trace_box)smm; }
.trow + .trow { margin-top: -.75pt; }
.cc-side .cc-row { margin-top: .8mm; }
.ccard-c .ety-en { margin-top: .6mm; }
.trace .tz { width: %(trace_box)smm; height: %(trace_box)smm; border-color: %(ar)s; border-width: 1pt; }
.tz-trace .g { color: %(ink)s; opacity: .3; font-size: %(trace_box)smm; line-height: %(trace_box)smm; }
.tz-trace .g { font-size: 0.78em; }
.trace .tz-trace .g { display: block; font-size: %(trace_box)smm; transform: scale(.82); }
.recog { border: 1pt dashed %(ar)s; border-radius: 2.5mm; padding: %(pad)smm; background: %(paper2)s; }
.recog-h { font: bold 10pt %(HEI)s; color: %(ad)s; margin-bottom: 1.5mm; }
.recog-en { font: %(label)spt %(ENH)s; color: %(soft)s; margin-left: 2mm; font-weight: normal; }
.recog .rcirc { margin: 0 1.5mm 1.5mm 0; width: %(rec_cell)smm; }
.ccard3 .ety { margin-top: 1mm; }
.ext-cards .ccard { background: #fff; }

/* vocabulary */
.vocab { column-gap: 4mm; }
.vc2 { column-count: 2; } .vc3 { column-count: 3; }
table.vr { width: 100%%; table-layout: fixed; break-inside: avoid; page-break-inside: avoid; }
table.vr td { padding: .6mm 1.2mm; vertical-align: middle; }
table.vr.z { background: %(at)s; }
td.vt { width: 12.5mm; padding: .5mm 0 .5mm .5mm; }
td.vw { font-size: %(voc_w)spt; white-space: nowrap; line-height: 1.2; }
td.vp { font: %(voc_py)spt %(PY)s; color: %(ad)s; }
td.ve { font: %(voc_en)spt/1.25 %(ENB)s; overflow-wrap: break-word; }
td.vpe { line-height: 1.2; }
.vp { font: %(voc_py)spt %(PY)s; color: %(ad)s; }
.ve { font: %(voc_en)spt %(ENB)s; }
.vr.tierL td.vw, .vr.tierL .ve, .vr.tierL td.ve { color: %(soft)s; }
.vstar { color: %(ac)s; fill: %(ac)s; width: 3mm; height: 3mm; margin-right: .5mm; }
.vnote { font-size: 7.5pt; color: %(soft)s; line-height: 1.2; }
.sw { display: inline-block; width: 3.5mm; height: 3.5mm; border-radius: 50%%; border: .5pt solid %(soft)s; margin-right: 1mm; vertical-align: middle; }
table.vtop { width: 100%%; table-layout: fixed; margin-bottom: 0; }
td.vtop-l { padding-right: 4mm; }
td.vtop-r { width: 88mm; }
td.vtop-l table.vr { width: 100%%; }

/* text (课文) */
.t-title { color: %(ad)s; margin: 0 0 .5mm; }
.setting-zh { color: %(soft)s; margin: 0; }
.setting-en { font-size: %(body_en)spt; font-style: italic; margin: .3mm 0 2mm; }
.turn { clear: left; min-height: 13mm; margin: 0 0 1.5mm; break-inside: avoid; }
.turn .spk { float: left; width: 35mm; }
.turn .tb { margin-left: 36mm; }
.turn .spk .fig { float: left; margin: 0 1mm 0 0; }
.turn .spk .spk-zh { padding-top: 1.5mm; white-space: nowrap; }
.spk-zh { color: %(ad)s; line-height: 1.2; margin-top: .3mm; }
.spk-py { font: 8.5pt %(PY)s; color: %(soft)s; }
.tb { border-radius: 3mm; padding: 1.2mm 3mm .6mm; }
.turn-s { min-height: 0; margin: 0; padding-top: 1mm; padding-bottom: 1mm; border-bottom: .5pt solid %(rule2)s; }
.turn-s .spk { width: 16mm; }
.turn-s .tb-s { margin-left: 17mm; }
.turn-s .spk-zh { padding-top: 0; }
.tb-s .zh { line-height: %(text_lh)s; }
.prose .zh:not(.rp) { line-height: %(text_lh)s; }
.para { text-indent: 2em; margin: 0 0 1.5mm; orphans: 1; widows: 1; }
.prose p { orphans: 1; widows: 1; }
.rp ruby { text-indent: 0; }
.after { background: %(at)s; border-radius: 2.5mm; padding: 2mm %(pad)smm; margin: 2mm 0 0; break-inside: avoid; }
.after-h { margin-bottom: 1mm; }
ol.after-ol { column-count: 2; column-gap: 5mm; counter-reset: aq; }
ol.after-ol li { break-inside: avoid; margin: 0 0 1.2mm; position: relative; padding-left: 5mm; counter-increment: aq; }
ol.after-ol li::before { content: counter(aq); position: absolute; left: 0; top: .3mm; font: 800 8.5pt %(ENH)s; color: %(ad)s; }
ol.after-ol li .pill { float: right; margin-left: 1mm; }

/* culture */
.culture .cside { float: right; margin: 0 0 2mm 4mm; }
.cside-third { width: 57mm; }
.cside-col { width: 86mm; }
.cside .fig { margin: 0 0 2mm; }
.cbody { margin-bottom: 1mm; }
.cen { font-size: %(cult_en)spt; color: %(soft)s; }
.cen2 { column-count: 2; column-gap: 5mm; }
.terms { margin: 1.5mm 0 0; column-gap: 4mm; }
.tc2 { column-count: 2; } .tc3 { column-count: 3; }
.term { break-inside: avoid; padding: .5mm 0; border-bottom: .4pt solid %(ar)s; line-height: 1.25; }
.g-zh { font-size: %(voc_w)spt; } .g-py { font: %(voc_py)spt %(PY)s; color: %(ad)s; } .g-en { font: %(voc_en)spt %(ENB)s; color: %(soft)s; }

/* exercises */
.excols { column-count: 2; column-gap: 5mm; }
.excols .ex { break-inside: avoid; }
table.expair td { width: 50%%; padding-right: 2mm; }
table.expair td + td { padding-right: 0; padding-left: 2mm; }
.ex { border-top: .6pt solid %(rule)s; padding: 1.2mm 0 1.8mm; break-inside: avoid; page-break-inside: avoid; }
.ex-split { break-inside: auto; page-break-inside: auto; }
.ex-top { break-inside: avoid; break-after: avoid; page-break-after: avoid; }
.ex-head { margin-bottom: .8mm; line-height: %(ncirc)smm; }
.ex-head > .pill { float: right; margin-top: .8mm; }
.ex-label { font-size: %(prompt)spt; color: %(ad)s; margin-right: 1mm; vertical-align: middle; }
.prompt { margin: 0 0 .3mm; }
.prompt-en { font-size: %(prompt_en)spt; font-style: italic; line-height: 1.25; margin-bottom: 1.2mm; }
.tiles { margin: .5mm 0 1mm; }
.tile { display: inline-block; min-width: 14mm; text-align: center; border: .6pt solid %(ar)s; border-radius: 2mm; padding: .6mm 1.5mm;
        margin: 0 1.5mm 1.5mm 0; background: #fff; vertical-align: top; }
.tile-py { display: block; font: 8.5pt %(PY)s; color: %(soft)s; }
.ctile { min-width: 11mm; padding: .3mm 1.5mm; }
.cardstrip { margin: 1mm 0; }
.pcard { display: inline-block; margin: 0 2.4mm 2.4mm 0; vertical-align: top; }
.ochips { margin: 1mm 0; }
.ochip { display: inline-block; text-align: center; margin: 0 3.5mm 1.5mm 0; vertical-align: top; }
.ochip .fig { margin: 0 auto 1mm; }
.oc-row { white-space: nowrap; }
.q { margin: .5mm 0 1mm; position: relative; }
.q .sn-n { position: static; margin-right: 1mm; }
table.match { margin: .5mm 0 1mm; }
table.match td { padding: .8mm 0; vertical-align: middle; }
td.ml { width: 26mm; } td.md { width: 5mm; } td.mgap { width: 18mm; }
.dot { display: inline-block; width: 2.4mm; height: 2.4mm; border-radius: 1.2mm; background: %(ad)s; }
td.mr { font: %(prompt_en)spt %(ENB)s; padding-left: 1.5mm; }
ol.stems > li { margin: 0 0 1.2mm; position: relative; padding-left: 6mm; break-inside: avoid; page-break-inside: avoid; }
ol.stems.two { column-count: 2; column-gap: 5mm; }
.sn-n { position: absolute; left: 0; top: .2em; font: bold 8.5pt %(ENH)s; color: %(ad)s; }
.rtiles { margin: .5mm 0; }
.rtile { display: inline-block; border: .75pt dashed %(ac)s; border-radius: 1.5mm; padding: .2mm 2mm; margin: 0 1.5mm 1mm 0; background: #fff; }
.stem-py { font-size: 11pt; margin: .5mm 0 0; color: %(ink)s; }
.stem-en { font-size: 10pt; color: %(ink)s; }
.say-ic { float: left; width: 4.5mm; height: 4.5mm; margin: .8mm 1.5mm 0 0; color: %(ad)s; }
.scaffold { color: %(soft)s; margin: .5mm 0 1mm; }
.scf { display: inline-block; margin-right: 4mm; color: %(soft)s; }
.drawbox { border: 1pt dashed %(ar)s; border-radius: 3mm; height: 45mm; padding: 2mm 3mm; margin: .5mm 0 1.5mm; background: #fff; }
.drawbox .zh { color: %(soft)s; }
.ask { overflow: hidden; }
.ask-qs { margin-left: 9mm; }
.script { background: #fff; border: .6pt solid %(ar)s; border-radius: 2.5mm; padding: 1.5mm 2.5mm; overflow: hidden; }
.script-l { margin-left: 9mm; min-height: 7mm; }
li.tf .tfbox { float: right; white-space: nowrap; margin-left: 2mm; }
.tfbox .hz { font-size: %(body)spt; }
.ansbox { display: inline-block; width: 9mm; height: 6mm; border: .75pt solid %(soft)s; border-radius: 1mm; background: #fff; vertical-align: middle; }
.passage { background: %(paper2)s; border-radius: 2mm; padding: 1.5mm 2.5mm; margin: 0 0 1.5mm; }
.passage .para { margin: 0; }

/* activity */
.act-band { background: %(ac)s; color: #fff; border-radius: 2.5mm 2.5mm 0 0; margin: -%(pad)smm -%(pad)smm 2mm; padding: 1.2mm %(pad)smm; }
.act-zh { margin-right: 2.5mm; } .act-en { font: bold %(tab_en)spt %(ENH)s; }
.activity .fr { margin-top: 0; }
.say-model { margin-top: 1mm; }
.say-model .ic-s { float: left; margin: 1mm 1.5mm 0 0; }
.minimum { break-inside: avoid; border: .75pt solid %(ac)s; border-radius: 2mm; background: #fff; padding: 1.2mm 2.5mm; margin-top: 1.5mm; position: relative; padding-left: 9mm; }
.minimum .ic-h { position: absolute; left: 2mm; top: 1.5mm; color: %(ad)s; }

/* speaking + I can, side by side */
table.pair2 { width: 100%%; table-layout: fixed; margin-bottom: %(gap)smm; }
td.p2l { width: 50%%; padding-right: 2mm; } td.p2r { padding-left: 2mm; }
.speakcard { break-inside: avoid; background: %(paper2)s; border-radius: 2.5mm; padding: %(pad)smm; border: .5pt solid %(rule)s; }
.speakcard .av-l { margin: 0 2.5mm 1mm 0; }
.sc-head { margin-bottom: 1mm; } .sc-head .pill { margin-left: 1.5mm; }
.ican-box { background: %(at)s; border-radius: 2.5mm; padding: %(pad)smm; border: .5pt solid %(ar)s; }
.ican2 ul.ican { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 5mm; }
ul.ican li { margin: 0 0 1.2mm; position: relative; padding-left: 7mm; break-inside: avoid; }
ul.ican li > .tick { position: absolute; left: 0; top: 1mm; margin: 0; }
.closing { border-top: .5pt solid %(ar)s; padding-top: 1.5mm; margin-top: 1mm; }

/* take home (§8: one compact table) */
table.home { width: 100%%; table-layout: fixed; border: .75pt solid %(ar)s; }
table.home th { text-align: left; padding: 1.2mm 2mm; font: bold %(label)spt %(ENH)s; color: #fff; }
table.home th.th-d { width: 10mm; padding-left: 0; padding-right: 0; background: %(ac)s; }
th.th-l { background: %(ac)s; } th.th-w { background: %(ad)s; }
.th-en { margin-left: 1.5mm; }
th.th-l .pill { background: #fff; }
th.th-w .pill { border: .5pt solid #fff; }
table.home td { padding: 1.2mm 2mm; border-top: .5pt solid %(rule)s; }
table.home td.hc + td.hc { border-left: .5pt solid %(rule)s; }
table.home tr { break-inside: avoid; page-break-inside: avoid; }
table.home td.hday { text-align: center; vertical-align: top; padding: 1mm 0 0; }
.dayc { position: relative; display: inline-block; width: 7.5mm; height: 7.5mm; }
.ic-sun { width: 7.5mm; height: 7.5mm; color: #C9A227; }
.day-n { position: absolute; left: 0; top: 0; width: 7.5mm; text-align: center; font: 800 8.5pt/7.5mm %(ENH)s; color: %(ink)s; }
.h-tick { float: right; margin: 0 0 1mm 1.5mm; }
.h-tick .tick { margin: 0; }
td.hc .follows { float: right; margin: 0 0 0 1mm; }

/* extension (§8) */
.extp { border: 1.5pt solid %(ink)s; border-top: none; border-radius: 2mm 2mm 3mm 3mm; padding: 0 2mm 2mm; }
.extp .bh-ink { margin: 0 -2.53mm 3mm; }
.radcorner { width: 100%%; background: %(paper2)s; border-radius: 2.5mm; margin: 0 0 3mm; break-inside: avoid; }
.radcorner td { padding: 2mm; vertical-align: middle; }
td.rc-spot { width: 34mm; } td.rc-rad { width: 22mm; text-align: center; }
td.rc-fam { width: 52mm; }
.radcell { background: %(paper2)s; border-radius: 2.5mm; padding: %(pad)smm; border: .75pt solid %(rule)s; }
table.rc-top { width: 100%%; margin: 0 0 1.5mm; } table.rc-top td { vertical-align: middle; }
.radcell .fam { margin-top: 1.5mm; }
.rc-lab { font: bold %(label)spt %(HEI)s; color: %(ad)s; margin-bottom: .5mm; }
.rc-lab span[lang="en-AU"] { font: %(label)spt %(ENH)s; color: %(soft)s; }
.radc { display: inline-block; width: 18mm; height: 18mm; border-radius: 9mm; border: 1.2pt solid %(ar)s; background: #fff; color: %(ad)s;
        font-size: 36pt; line-height: 18mm; text-align: center; }
.radc.top > span { position: relative; top: .3em; }
.fchip { display: inline-block; text-align: center; border: .5pt solid %(ar)s; border-radius: 1.5mm; padding: .5mm 1mm; margin: 0 1mm 1mm 0; background: #fff; vertical-align: top; width: 19mm; }
.fc-g { display: block; font-size: 16pt; line-height: 1.2; } .fc-py { display: block; font: 7.5pt %(PY)s; color: %(ad)s; } .fc-en { display: block; font: 7pt/1.15 %(ENB)s; color: %(soft)s; overflow-wrap: break-word; hyphens: auto; }
.ext-reading { margin: 0 0 3mm; }
.sub-h { font: bold 10pt %(HEI)s; color: %(ink)s; margin: 0 0 1.5mm; border-bottom: .75pt solid %(ink)s; padding-bottom: .5mm; break-after: avoid; }
.sub-h .ic-h { color: %(ink)s; width: 4.5mm; height: 4.5mm; margin-right: 1mm; }
.sub-en { font: %(label)spt %(ENH)s; color: %(soft)s; margin-left: 2mm; font-weight: normal; }
.sub-h .pill { float: right; }
.wtask { break-inside: auto; }
.wtask .tzrow { break-inside: avoid; }
.t-title, .sub-h, .rec-title, .act-band, .setting-zh, .setting-en, .after-h { break-after: avoid; page-break-after: avoid; }

/* cover (§6) */
.cover { page: cover; position: relative; width: 210mm; height: 297mm; overflow: hidden; color: #fff; break-after: page; }
.cv-ground { position: absolute; left: -3mm; top: -3mm; width: 216mm; height: 303mm;
             background: linear-gradient(160deg, %(ad)s 0%%, %(ac)s 78%%); }
.cv-lines { position: absolute; left: -3mm; top: -3mm; width: 216mm; height: 303mm;
            background: repeating-linear-gradient(0deg, rgba(255,255,255,0) 0, rgba(255,255,255,0) 9.7mm, rgba(255,255,255,.045) 9.7mm, rgba(255,255,255,.045) 10mm); }
.cv-glow { position: absolute; left: -3mm; top: -3mm; width: 216mm; height: 303mm;
           background: radial-gradient(circle at 86%% 8%%, rgba(255,255,255,.16) 0, rgba(255,255,255,0) 45%%); }
.cv-school { position: absolute; left: 20mm; top: 20mm; width: 120mm; }
.cv-school-en { font: 700 10.5pt %(ENH)s; letter-spacing: .06em; text-transform: uppercase; opacity: .92; }
.cv-school-zh { font: 500 9.5pt %(HEI)s; letter-spacing: .18em; opacity: .8; margin-top: 1.5mm; }
.cv-school-zh ruby { display: inline-table; text-align: center; width: 7mm; margin-right: .3mm; }
.cv-school-zh rb { display: table-row-group; } .cv-school-zh rt { display: table-header-group; font: 600 6.5pt %(ENH)s; letter-spacing: .02em; }
.cv-pig { position: absolute; right: 20mm; top: 20mm; width: 26mm; text-align: center; }
.cv-glyph { width: 20mm; height: 20mm; margin: 0 auto 1.5mm; border: 1.5pt solid rgba(255,255,255,.6); border-radius: 2mm;
            font: 900 30pt/20mm %(SONG)s; }
.cv-pig-py { font: 600 8.5pt %(ENH)s; letter-spacing: .14em; }
.cv-pig-en { font: 7.5pt %(ENH)s; letter-spacing: .22em; text-transform: uppercase; opacity: .8; }
.cv-window { position: absolute; left: 37mm; top: 46mm; width: 136mm; height: 136mm; border-radius: 68mm 68mm 4mm 4mm;
             border: 1.2mm solid rgba(255,255,255,.85); overflow: hidden; background: %(at)s; }
.cv-window .fig { position: absolute; left: -1.2mm; top: -1.2mm; }
.cv-window .ph { padding-top: 48mm; border: none; }
.cv-titleblock { position: absolute; left: 20mm; top: 188mm; width: 170mm; }
.cv-series { font: 500 10.5pt %(HEI)s; letter-spacing: .42em; opacity: .85; margin-bottom: 4mm; white-space: nowrap; }
table.cv-title { border-collapse: collapse; margin-left: -1.5mm; }
td.cv-tzh { font: 900 88pt/1.0 %(SONG)s; padding: 0 1.5mm; text-align: center; }
td.cv-tpy { font: 600 15pt/1.2 %(ENH)s; letter-spacing: .1em; text-align: center; color: rgba(255,255,255,.82); }
.cv-sub { font: 800 22pt/1.1 %(ENH)s; margin-top: 0; }
.cv-en { font: italic 11.5pt %(ENB)s; opacity: .86; margin-top: 1mm; }
.cv-bottom { position: absolute; left: 20mm; right: 20mm; top: 258mm; border-top: .75pt solid rgba(255,255,255,.32); padding-top: 4mm; }
.cv-years { float: left; font: 700 12.5pt %(ENH)s; }
.cv-level { float: right; width: 62%%; text-align: right; font: 600 8.5pt/1.45 %(ENH)s; opacity: .9; }

/* front matter */
.fm { page: front; }
.fm-new { break-before: page; }
.fm-flow { margin-top: 5mm; }
.dear-cols { column-count: 2; column-gap: 6mm; }
table.dear-foot { width: 100%%; margin-top: 1mm; }
td.df-pic { width: 61mm; padding-right: 4mm; vertical-align: middle; }
td.df-en { vertical-align: middle; }
table.dear-foot tr { break-inside: avoid; }
.imprint { padding-top: 150mm; font-size: 9pt; }
.imp-mark { width: 12mm; height: 12mm; border: 1.2pt solid %(ac)s; border-radius: 1.5mm; color: %(ac)s; text-align: center; font: 900 18pt/12mm %(SONG)s; margin-bottom: 4mm; }
.imp-title { font: bold 13pt %(SONG)s; color: %(ad)s; }
.imp-en { font: 700 10pt %(ENH)s; color: %(soft)s; margin: 1mm 0 4mm; }
dl.imp-dl { margin: 0; border-top: .5pt solid %(rule)s; }
dl.imp-dl dt { float: left; width: 30mm; clear: left; font: 700 8pt %(ENH)s; color: %(soft)s; text-transform: uppercase; letter-spacing: .05em; padding: 1.3mm 0; }
dl.imp-dl dd { margin: 0 0 0 32mm; padding: 1.2mm 0; border-bottom: .5pt solid %(rule2)s; font-size: 9pt; }
.fm-h { border-bottom: 1pt solid %(ac)s; margin: 0 0 3mm; padding-bottom: 1mm; break-after: avoid; string-set: backhead content(); }
.fm-zh { font: bold 18pt %(SONG)s; color: %(ad)s; margin-right: 3mm; }
.fm-en { font: 800 11pt %(ENH)s; color: %(soft)s; }
.mnames { margin: -1mm 0 4mm; }
.mname { display: inline-block; width: 25%%; text-align: center; font-size: 16pt; }
.mn-py { display: block; font: 9pt %(PY)s; color: %(soft)s; }
.dear { margin-top: 2mm; }
.dear .para { margin-bottom: 1.5mm; }
table.conv-t { width: 100%%; margin-bottom: 5mm; }
table.conv-t td { padding: 1.2mm 2mm; border-bottom: .5pt solid %(rule)s; vertical-align: middle; }
td.cv-ic { width: 8mm; } td.cv-zh { width: 36mm; } td.cv-py { width: 26mm; font: 9pt %(PY)s; color: %(soft)s; } td.cv-en { font-size: 9pt; }
.pp-body { column-count: 2; column-gap: 6mm; }
.tones { margin: 4mm 0 0; text-align: center; }
.tone { display: inline-block; width: 34mm; vertical-align: top; text-align: center; margin: 0 .5mm 3mm; }
.tone .fig { margin: 0 auto; }
.tone-mark { position: relative; font: 22pt/1.2 %(PY)s; margin-top: 1.5mm; }
.tone-mark.drawn { height: 10mm; margin: 1.5mm 0 .5mm; }
.tm-svg { display: block; width: 20mm; height: 10mm; margin: 0 auto; }
.tm-t { position: absolute; left: 0; top: 0; width: 1px; height: 1px; overflow: hidden; color: transparent; font-size: 1pt; }
.tone-ex { font: 22pt %(PY)s; line-height: 1.1; } .tone-en { font: bold 9pt %(ENB)s; } .tone-sh { font: 8pt %(ENB)s; color: %(soft)s; }
.tone-ic { height: 26mm; padding-top: 6mm; }
.instr { margin-top: 2mm; }
.igrid { margin-top: 2mm; }
.icell { display: inline-block; width: 13mm; height: 16mm; border: .5pt solid %(ar)s; margin: 0 -.5pt -.5pt 0; text-align: center; vertical-align: top; background: #fff; }
.ic-g { display: block; font-size: 20pt; line-height: 10.5mm; } .ic-py { display: block; font: 7.5pt %(PY)s; color: %(soft)s; }
table.toc { width: 100%%; }
table.toc td { padding: 2mm 1.5mm; border-bottom: .5pt solid %(rule)s; vertical-align: middle; }
td.ct-n { width: 10mm; } td.ct-t { width: 40mm; } .ct-tz { font: bold 13pt %(SONG)s; color: %(ad)s; } .ct-te { font: 8.5pt %(ENH)s; }
td.ct-x { width: 62mm; font-size: 11pt; line-height: 1.5; } td.ct-x .en-xs { font-size: 7.5pt; }

/* back matter */
.back { page: back; break-before: page; }
.back.appendix { break-before: auto; margin-top: 6mm; }      /* the appendix follows the review on the same page */
.back .block { margin-bottom: 4mm; }
table.ridx, table.recall { width: 100%%; margin-top: 1mm; }
table.ridx td, table.recall td { padding: 1mm 1.2mm; border-bottom: .5pt solid %(rule)s; vertical-align: middle; }
.ri-zh { font-size: 12pt; }
.cr-t { width: 26mm; font-size: 11pt; }
.rchip { display: inline-block; font-size: 13pt; margin: 0 1mm .5mm 0; white-space: nowrap; }
.rchip .tick { width: 3.5mm; height: 3.5mm; margin: 0 .5mm 0 0; }
.vr-units { column-count: 2; column-gap: 5mm; }
.vr-unit { margin: 0 0 2mm; break-inside: avoid; }
.vr-h { font-size: 11pt; margin-bottom: .5mm; } .vr-h .ucirc { margin-right: 1.5mm; width: 6mm; height: 6mm; line-height: 6mm; font-size: 8pt; }
.vr-unit .chip { font-size: 11pt; }
h2.apx-h { font: bold 12pt %(SONG)s; color: %(ad)s; margin: 4mm 0 1.5mm; break-after: avoid; }
.en-h { font: 800 9pt %(ENH)s; color: %(soft)s; }
.apx-cols { column-count: 2; column-gap: 5mm; }
table.apx { width: 100%%; font-size: 8pt; }
table.apx th { text-align: left; font: bold 7.5pt %(HEI)s; color: %(ad)s; background: %(at2)s; padding: .8mm 1mm; }
table.apx td { padding: .5mm 1mm; border-bottom: .4pt solid %(rule2)s; vertical-align: middle; }
table.apx tr { break-inside: avoid; }
.apx-zh { font-size: 11pt; }
table.apx-voc td:first-child { white-space: nowrap; width: 18mm; }
table.apx-voc td:nth-child(2) { width: 19mm; }
table.apx-voc td:nth-child(5) { width: 8mm; text-align: right; }
table.apx-voc .badge-ext { padding: 0 1mm; margin: 0; }
.apx-rc { display: inline-block; text-align: center; margin-right: 2mm; }
.apx-py { display: block; font: 7pt %(PY)s; color: %(soft)s; }

/* screen only */
.screen-note { display: none; }
@media screen {
  html { background: %(paper3)s; }
  body { max-width: 196mm; margin: 0 auto; padding: 8mm 8mm 30mm; background: %(paper)s; }
  .screen-note { display: block; font: 10pt "DejaVu Sans", sans-serif; background: #fff; border: 1pt solid %(rule)s; border-radius: 2mm; padding: 3mm 4mm; margin-bottom: 8mm; }
  .cover { margin: 0 auto 10mm; transform-origin: top left; }
  .unit, .fm-new, .back { margin-top: 16mm; }
  .op-art { margin: 0; }
  .op-art .fig, .wide-pic { max-width: 100%%; }
}
"""


# --------------------------------------------------------------------------
# Kaiti scan (§3.1): every Chinese run outside page furniture must sit in a Kai element
# --------------------------------------------------------------------------
KAI_CLASSES = {'zh', 'hz', 'kai'}
FURNITURE_CLASSES = {
    'tab-zh': 'block-header tab (Song)', 'op-num': 'unit number 第N课 (Song)', 'op-zh': 'unit title on opener (Song)',
    'fm-zh': 'section title (Song)', 'apx-h': 'appendix heading (Song)', 'ct-tz': 'unit title in contents (Song)',
    'pill': 'skill pill (Hei)', 'badge-ext': '拓展 badge (Hei)', 'tpill': 'stroke-count / radical chip (Hei)',
    'ety-lab': '字源 / 记一记 label (Hei)', 'ex-lab': '组词 / 例句 label (Hei)', 'follows': 'follow chip 第N题 (Hei)',
    'recog-h': '认一认 label (Hei)', 'sub-h': '拓展阅读 / 写一写 label (Hei)', 'lbl': '读后 label (Hei)',
    'rc-lab': '部首 label (Hei)', 'cv-school-zh': 'cover school name (Hei)', 'cv-glyph': 'cover pigment mark (Song)',
    'cv-series': 'cover series line (Hei)', 'cv-title': 'cover title (Song)', 'cv-level': 'cover alignment line',
    'imp-mark': 'imprint pigment mark (Song)', 'imp-title': 'imprint title (Song)', 'imp-dl': 'imprint',
}


class _Scan(HTMLParser):
    VOID = {'br', 'img', 'meta', 'link', 'input', 'hr', 'wbr', 'col', 'source'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.kai = 0
        self.furn = collections.Counter()
        self.bad = []

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        cls = set((dict(attrs).get('class') or '').split())
        self.stack.append((tag, cls, tag in ('style', 'title', 'svg', 'script', 'head') or 'screen-note' in cls))

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        while self.stack:
            if self.stack.pop()[0] == tag:
                break

    def handle_data(self, data):
        if any(x[2] for x in self.stack) or not re.search(r'[\u3400-\u9fff]', data):
            return
        for tag, cls, _ in reversed(self.stack):
            if cls & KAI_CLASSES:
                self.kai += 1
                return
            hit = next((c for c in cls if c in FURNITURE_CLASSES), None)
            if hit or tag == 'th':
                self.furn[(FURNITURE_CLASSES.get(hit, 'table head (Hei)'), data.strip()[:24])] += 1
                return
        self.bad.append((data.strip()[:40], [sorted(c) for _, c, _ in self.stack[-3:]]))


def kaiti_scan(html):
    s = _Scan()
    s.feed(html)
    return s


_CJK_RUN = re.compile(r'[\u2e80-\u2fdf\u3005\u3007\u3008-\u3011\u3021-\u3029\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]'
                      r'(?:[\u2e80-\u2fdf\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff01-\uff60…—·]*'
                      r'[\u2e80-\u2fdf\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff01-\uff60])?')
_TAG = re.compile(r'(<[^>]*>)')


def kai_wrap(html):
    """Chinese quoted inside English (glosses, notes, placeholders) is wrapped in Kai, so that no
    learnable character falls back to a non-Kai face. Returns the HTML and the number of runs wrapped."""
    stack, out, n = [], [], 0
    for tok in _TAG.split(html):
        if tok.startswith('<'):
            out.append(tok)
            m = re.match(r'<(/?)([a-zA-Z0-9]+)([^>]*?)(/?)>$', tok)
            if not m:
                continue
            close, tag, attrs, selfc = m.groups()
            tag = tag.lower()
            if tag in _Scan.VOID or selfc:
                continue
            if close:
                while stack:
                    if stack.pop()[0] == tag:
                        break
            else:
                cm = re.search(r'class="([^"]*)"', attrs)
                cls = set(cm.group(1).split()) if cm else set()
                skip = tag in ('style', 'title', 'svg', 'script', 'head') or 'screen-note' in cls
                stack.append((tag, cls, skip))
            continue
        if any(x[2] for x in stack) or not _CJK_RUN.search(tok):
            out.append(tok)
            continue
        ctx = None
        for tag, cls, _ in reversed(stack):
            if cls & KAI_CLASSES:
                ctx = 'kai'
                break
            if any(c in FURNITURE_CLASSES for c in cls) or tag == 'th':
                ctx = 'furn'
                break
        if ctx:
            out.append(tok)
            continue
        new, k = _CJK_RUN.subn(lambda m: f'<span class="hz" lang="zh-Hans">{m.group(0)}</span>', tok)
        n += k
        out.append(new)
    return ''.join(out), n


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------
def build_html():
    PLACED.clear()
    KAI_SIZES.clear()
    measure_cards()
    KAI_SIZES.clear()
    bd = G['BD']
    body = [front_matter()]
    for u in bd['units']:
        if not G.get('ONLY') or u['unit_number'] in G['ONLY']:
            body.append(render_unit(u))
    bm = bd.get('back_matter') or {}
    body.append(back_review(bm.get('review') or {}))
    body.append(appendix(bm.get('appendix') or {}))
    present = [i for i in G['IMAGES'] if has_png(i)]
    c = G['CFG']
    note = (f'<div class="screen-note">CFCS 中文课本 {c["book_zh"]} · {c["book_en"]} {esc(bd.get("band_name_en"))} · design render '
            f'(series design system v2.0), student edition. Pictures: {len(present)} of {len(G["IMAGES"])} in place; the rest are '
            f'labelled placeholders (id · pixel size · brief). Drop <code>images/&lt;id&gt;.png</code> in and re-run '
            f'<code>render_design.py --book {G["BOOK"]}</code>.</div>')
    title = f'{G["D"].get("series_title_zh", "")} {c["book_zh"]} · {c["book_en"]} {bd.get("band_name_en", "")} (design render)'
    body_html, G['WRAPPED'] = kai_wrap('\n'.join(body))
    style = css() + '\n' + page_css() + '\n' + kai_css()
    return ('<!DOCTYPE html>\n<html lang="zh-Hans"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(title)}</title><style>{style}</style></head>'
            f'<body data-band="{G["BOOK"]}">{note}\n' + body_html + '\n</body></html>\n')


def status():
    present, missing = [], []
    for i, e in G['IMAGES'].items():
        (present if has_png(i) else missing).append(e)
    print(f'Book {G["BOOK"]} images: {len(present)} present, {len(missing)} missing, {len(G["IMAGES"])} in the manifest '
          f'(+{len(G["MAN"].get("reference_sheets", []))} reference sheets, not printed)')
    print('\nPRESENT')
    for e in present:
        print(f'  {e["id"]:36s} {e["placement"]:8s} {e["size"]}')
    print('\nMISSING')
    for e in missing:
        print(f'  {e["id"]:36s} {e["placement"]:8s} {e["size"]}  {brief(e)}')
    refs = G['MAN'].get('reference_sheets', [])
    if refs:
        print('\nREFERENCE SHEETS (images/reference/, not printed)')
        for r in refs:
            p = os.path.join(G['DIR'], r.get('file', ''))
            print(f'  {r["id"]:36s} {"present" if os.path.isfile(p) else "missing"}')


HEADING_CLASSES = {'bh', 'act-band', 'sub-h', 'after-h', 'fm-h', 'apx-h'}
KEEP_MM = 20          # a heading must have at least this much of its own content under it on its page


def _cls(box):
    el = getattr(box, 'element', None)
    return set((el.get('class') or '').split()) if el is not None else set()


def _text(box, n=24):
    out = []

    def go(b):
        if type(b).__name__ == 'TextBox':
            out.append(b.text)
        for c in getattr(b, 'children', []) or []:
            if sum(len(x) for x in out) < n:
                go(c)
    go(box)
    return ''.join(out).replace('\u200b', '').strip()[:n]


def layout_report(doc):
    """Checks every page of the rendered PDF:
    - pages per unit (from the unit ids);
    - headings left at a page foot: a block header, activity band, sub-header or section title with less
      than 20 mm of its own content under it (content in the heading's own column, not itself a heading),
      when its block goes on to the next page;
    - lines or pictures past the bottom margin;
    - lines wider than their box (sideways overflow, more than 1 mm), with the page and the text;
    - character cards taller than the book's limit."""
    mm = 96 / 25.4                     # CSS px per mm
    first, page_els = {}, []
    stranded, overflow, side, tall = [], [], [], []
    card_h = []
    limit = {1: 82, 2: 82, 3: 75, 4: 75}[G['BOOK']]
    for pg, page in enumerate(doc.pages, 1):
        pb = page._page_box
        els = set()
        heads, content = [], []
        bottom = pb.margin_height() - pb.margin_bottom
        root = next((c for c in pb.children if type(c).__name__ != 'MarginBox'), None)
        page_right = (root.content_box_x() + root.width) if root is not None else 1e9

        def walk(box, anc):
            el = getattr(box, 'element', None)
            cls = _cls(box)
            name = type(box).__name__
            if el is not None:
                els.add(el)
                i = el.get('id')
                if i and i not in first:
                    first[i] = pg
            if name == 'MarginBox' or 'cover' in cls:
                return
            in_head = any(a[1] & HEADING_CLASSES for a in anc)
            if cls & HEADING_CLASSES and name in ('BlockBox', 'TableBox') and not in_head:
                blk = next((a[0] for a in reversed(anc) if a[1] & {'block', 'pair2', 'unit', 'fm', 'back', 'extp',
                                                                   'ext-reading', 'wtask', 'activity'}), None)
                heads.append((box, blk))
            if name in ('LineBox', 'BlockReplacedBox', 'InlineReplacedBox') and not in_head:
                content.append(box)
            if 'ccard' in cls and name == 'BlockBox':
                card_h.append((pg, round(box.margin_height() / mm, 1), box.element.get('data-card') or ''))
            if name == 'LineBox' and anc and not any(a[1] & {'op-art', 'cover'} for a in anc):
                par = anc[-1][2]
                # the line's own box, and the page's text block (a box can itself run off the page)
                right_edge = min(par.content_box_x() + par.width, page_right)
                kids = [c for c in box.children if hasattr(c, 'margin_width')]
                if kids:
                    r = max(c.position_x + c.margin_width() for c in kids)
                    if r > right_edge + 1 * mm:
                        side.append((pg, round((r - right_edge) / mm, 1), _text(box)))
            if name in ('LineBox', 'BlockReplacedBox', 'InlineReplacedBox') and pg > 1:
                y2 = box.position_y + box.height
                if y2 > bottom + 1.5 * mm:
                    overflow.append((pg, name, round((y2 - bottom) / mm, 1)))
            for ch in getattr(box, 'children', []) or []:
                walk(ch, anc + [(el, cls, box)])
        walk(pb, [])
        page_els.append(els)
        for hb, blk in heads:
            y_end = hb.position_y + hb.margin_height()
            x0, x1 = hb.position_x, hb.position_x + hb.margin_width()
            below = [c for c in content if c.position_y >= y_end - 0.5 * mm
                     and c.position_x < x1 - 1 and c.position_x + c.width > x0 + 1]
            room = (max(c.position_y + c.height for c in below) - y_end) / mm if below else 0
            if room < KEEP_MM:
                stranded.append((pg, _text(hb, 12), round(room, 1), blk))
    # a heading counts as stranded only when its block goes on to the next page
    out = []
    for pg, txt, room, blk in stranded:
        if blk is None or (pg < len(page_els) and blk in page_els[pg]):
            out.append((pg, txt, room))
    units = [u['unit_number'] for u in G['BD']['units'] if first.get(f"u{u['unit_number']}")]
    starts = [first.get(f'u{n}') for n in units] + [first.get('back')]
    counts = {n: (starts[k + 1] - starts[k]) for k, n in enumerate(units) if starts[k] and starts[k + 1]}
    tall = [c for c in card_h if c[1] > limit]
    return dict(u1=starts[0] if units else None, counts=counts, stranded=out, overflow=sorted(set(overflow))[:20], side=side[:40],
                tall=tall, card_max=max((c[1] for c in card_h), default=0), limit=limit)


def main(argv):
    book = 1
    if '--book' in argv:
        try:
            book = int(argv[argv.index('--book') + 1])
        except (IndexError, ValueError):
            sys.exit('usage: render_design.py [--book N] [--html-only | --status]')
    if book not in BANDS:
        sys.exit(f'--book must be 1–4 (got {book})')
    setup(book)
    if '--units' in argv:            # proofing aid: render only some units (output is then partial)
        G['ONLY'] = {int(x) for x in argv[argv.index('--units') + 1].split(',')}
    if '--status' in argv:
        status()
        return 0
    html = build_html()
    with open(G['OUT_HTML'], 'w', encoding='utf-8') as f:
        f.write(html)
    unplaced = [i for i in G['IMAGES'] if not PLACED[i]]
    print(f'wrote {os.path.relpath(G["OUT_HTML"], TB)}  ({len(html):,} bytes)')
    print(f'images placed: {sum(1 for i in G["IMAGES"] if PLACED[i])} of {len(G["IMAGES"])} ids '
          f'({sum(PLACED.values())} placements, {sum(1 for i in G["IMAGES"] if has_png(i))} with a PNG); '
          f'unplaced: {", ".join(unplaced) if unplaced else "none"}')
    if G['MISSING_STROKES']:
        print('warning: no stroke data for', ''.join(sorted(G['MISSING_STROKES'])), '- Kai glyph drawn in the cell', file=sys.stderr)
    sc = kaiti_scan(html)
    print(f'Kaiti scan: {sc.kai} Chinese runs in Kai ({G["WRAPPED"]} of them quoted inside English, wrapped in Kai); '
          f'{sum(sc.furn.values())} in headings/labels ({len(set(k for k, _ in sc.furn))} kinds); {len(sc.bad)} outside both')
    for t, ctx in sc.bad[:20]:
        print('   NOT KAI:', t, ctx)
    if '--scan' in argv:
        for (k, t), v in sorted(sc.furn.items()):
            print(f'   furniture [{k}] {t} ×{v}')
    if '--html-only' in argv:
        return 0 if not sc.bad else 1
    import logging
    from weasyprint import HTML
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    logging.getLogger('fontTools').setLevel(logging.ERROR)
    doc = HTML(string=html, base_url=G['DIR'] + os.sep).render()
    doc.write_pdf(G['OUT_PDF'])
    print(f'wrote {os.path.relpath(G["OUT_PDF"], TB)}  ({len(doc.pages)} pages)')
    try:
        r = layout_report(doc)
        print(f'front matter: {(r["u1"] or 1) - 1} pages; pages per unit: ' + ', '.join(f'U{k} {v}' for k, v in r['counts'].items()))
        print(f'headings with under {KEEP_MM} mm of their content below them at a page foot: '
              + (', '.join(f'p{p} {t!r} {m} mm' for p, t, m in r['stranded']) or 'none'))
        print(f'lines/images past the bottom margin: {r["overflow"] or "none"}')
        print(f'lines wider than their box (> 1 mm): '
              + (', '.join(f'p{p} +{d} mm {t!r}' for p, d, t in r['side']) or 'none'))
        print(f'character cards: tallest {r["card_max"]} mm (limit {r["limit"]} mm); over the limit: '
              + (', '.join(f'p{p} {t} {h} mm' for p, h, t in r['tall']) or 'none'))
    except Exception as ex:          # the report is a check, never a reason to fail the render
        print('layout report skipped:', repr(ex))
    return 0 if not sc.bad else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
