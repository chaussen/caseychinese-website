#!/usr/bin/env python3
"""Book 1 design render: student edition, A4, from content_b1.json.

    /home/user/venv-py/bin/python textbooks/design/render_design.py            # HTML + PDF
    /home/user/venv-py/bin/python textbooks/design/render_design.py --html-only
    /home/user/venv-py/bin/python textbooks/design/render_design.py --status   # which images exist

Reads (never writes): textbooks/content_b1.json, textbooks/design/book1/
illustrations/manifest.json, textbooks/design/book1/images/<id>.png.
Writes: textbooks/design/book1/book1_design.html and book1_design.pdf.

Rules (DESIGN_SYSTEM.md): every word on the page comes from a typed content
field, except Design's fixed block headers and page furniture; pictures carry no
text; answers, answer notes, listening scripts, exercise purposes and teacher
notes are never printed. Every manifest image is placed at its anchor and its
placement size: the PNG if it exists, otherwise a labelled placeholder box.
The HTML is deterministic: the same inputs give byte-identical output.
"""
import collections
import html as _html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))           # textbooks/design
TB = os.path.dirname(HERE)                                   # textbooks
BOOK = os.path.join(HERE, 'book1')
IMG_DIR = os.path.join(BOOK, 'images')
OUT_HTML = os.path.join(BOOK, 'book1_design.html')
OUT_PDF = os.path.join(BOOK, 'book1_design.pdf')
CONTENT = os.path.join(TB, 'content_b1.json')
MANIFEST = os.path.join(BOOK, 'illustrations', 'manifest.json')

sys.dont_write_bytecode = True             # write nothing outside textbooks/design
sys.path.insert(0, TB)
import render_r5 as r5                      # noqa: E402  (helpers only; never modified)
from pinyin_align import align              # noqa: E402

NBSP = '\u00a0'
BAND = 1


def esc(s):
    return _html.escape(str(s if s is not None else ''), quote=True)


# --------------------------------------------------------------------------
# Colour and fixed Design words (DESIGN_SYSTEM.md §3, §6)
# --------------------------------------------------------------------------
ACCENT = {  # unit: (accent, dark, tint)
    0: ('#C8102E', '#8E1B1B', '#FBE7E5'),
    1: ('#E2725B', '#A63F2A', '#FCEDE9'),
    2: ('#EF8A17', '#A85A00', '#FDF0E0'),
    3: ('#E3B008', '#7D6000', '#FCF5DC'),
    4: ('#4C9F50', '#2E6B32', '#EAF4EA'),
    5: ('#17877F', '#0D5B55', '#E3F2F1'),
    6: ('#9B4F96', '#6E3069', '#F3E8F2'),
    7: ('#2F72B8', '#1E4F85', '#E6EEF8'),
    8: ('#C62828', '#8E1B1B', '#FBE7E5'),
}
BACK_ACCENT = ('#6B5B95', '#4E4170', '#F1EEF6')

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
BUBBLE = {'明明': '#FFF5CC', '小红': '#FDE3E1', '王老师': '#E4F2E1', '小红妈妈': '#FBE4EC'}
SWATCH = {'红色': '#D7263D', '黄色': '#F2C200', '蓝色': '#1E63C7', '绿色': '#2E9E44',
          '白色': '#FFFFFF', '黑色': '#1A1A1A'}
CONV_ICON = {'写一写': 'tian', '认一认': 'eye', '诵读': 'seal', '拓展': 'stair',
             '带回家': 'house', '这一课我会': 'star'}
MEET_NAMES = ['明明', '小红', '文文', '王老师']          # §8.3, names only
TOTAL_LABEL = {
    'core_W': ('会写的字（核心）', 'Characters to write (core)'),
    'extension_W': ('会写的字（拓展）', 'Characters to write (extension)'),
    'band_W_total': ('会写的字（一共）', 'Characters to write (total)'),
    'recognise_R': ('会认的字', 'Characters to recognise'),
    'vocabulary_rows': ('词语', 'Words'),
    'distinct_W_cumulative_end_of_band': ('学完这一本，会写的字', 'Characters you can write by the end of the book'),
}


def cn_num(n):
    n = int(n)
    if n <= 10:
        return CN_NUM[n]
    if n < 20:
        return '十' + (CN_NUM[n - 10] if n > 10 else '')
    return CN_NUM[n // 10] + '十' + (CN_NUM[n % 10] if n % 10 else '')


# --------------------------------------------------------------------------
# Icons: simple vector line drawings, no letters (§4)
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
                '<rect x="3" y="3" width="18" height="18" rx="3" fill="#C8102E" stroke="none"/>'
                '<path d="M7.5 10.5c1.5 4.5 7.5 4.5 9 0" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>')
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_IC[name]}</svg>')


# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------
D = json.load(open(CONTENT, encoding='utf-8'))
BD = D['bands'][0]
MAN = json.load(open(MANIFEST, encoding='utf-8'))
IMAGES = collections.OrderedDict((e['id'], e) for e in MAN['images'])
PLACED = collections.Counter()
CUR = {'unit': 0}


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


def brief(e):
    s = (e.get('purpose') or e.get('alt_en') or '').strip()
    m = re.match(r'^(.+?[.!?])(\s|$)', s)
    return m.group(1) if m else s


def fig(img_id, cls=''):
    """The image at its exact printed size, or a labelled placeholder of the same size."""
    e = IMAGES[img_id]
    PLACED[img_id] += 1
    w, h = e['print_size_mm']
    pl = e['placement']
    pw, ph = e['pixel_size']
    alt = f"{e.get('alt_zh', '')} / {e.get('alt_en', '')}"
    has = image_ok(os.path.join(IMG_DIR, img_id + '.png'))
    small = min(w, h) < 40
    classes = f'fig fig-{pl} {"has-img" if has else "no-img"} {cls}'.strip()
    out = [f'<figure class="{classes}" data-img="{esc(img_id)}" style="width:{w}mm;height:{h}mm">']
    if has:
        out.append(f'<img src="images/{esc(img_id)}.png" alt="{esc(alt)}" '
                   "onerror=\"this.parentNode.classList.add('broken')\">")
    out.append(f'<div class="ph{" ph-sm" if small else ""}" title="{esc(brief(e))}" role="img" aria-label="{esc(alt)}">')
    if not small:
        out.append(icon('picture', 'ph-glyph'))
    out.append(f'<span class="ph-id">{esc(img_id)}</span>')
    out.append(f'<span class="ph-px">{pw} × {ph} px · {esc(pl)}</span>')
    if not small:
        out.append(f'<span class="ph-brief">{esc(brief(e))}</span>')
    out.append('</div></figure>')
    return ''.join(out)


def imgs(unit, block, pred=None):
    return [e['id'] for e in IMAGES.values()
            if e['unit'] == unit and e['block'] == block and (pred is None or pred(e))]


def _anchor_index():
    """(unit, item n, option text) -> image id, from manifest anchors and reused_at."""
    opt, speaker = {}, {}
    for e in IMAGES.values():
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
    return opt, speaker


OPT_IMG, SPEAKER_IMG = _anchor_index()
SPEAK_AVATAR = next((e['id'] for e in IMAGES.values()
                     if any(r.startswith('speaking block') for r in e.get('reused_at') or [])), None)


def _readings():
    """char -> reading, taken from the book's own aligned word pinyin (vocabulary first)."""
    rd = {}

    def add(zh, py):
        if not zh or not py:
            return
        al = align(zh, py)
        if not al:
            return
        for i, s, e in al:
            rd.setdefault(zh[i], py[s:e].lower())
    for u in BD['units']:
        for b in u['blocks']:
            if b['type'] == 'vocabulary':
                for r in b['rows']:
                    add(r['word'], r.get('pinyin'))
    for u in BD['units']:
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


READING = _readings()


def _names():
    nm = {}
    for u in BD['units']:
        for b in u['blocks']:
            if b['type'] == 'text':
                for t in b.get('turns') or []:
                    nm.setdefault(t['speaker_zh'], t.get('speaker_pinyin'))
            if b['type'] == 'exercises':
                for i in b['items']:
                    for o, p in zip(i.get('options') or [], i.get('options_pinyin') or []):
                        nm.setdefault(o, p)
    return nm


NAME_PY = _names()


# --------------------------------------------------------------------------
# Chinese with ruby pinyin
# --------------------------------------------------------------------------
OPEN_P = set('“‘《（(「『〈【[')
CLOSE_P = set('，。、；：？！”’》）)」』〉】],.;:?!…—·%％')


def blank_html(style='line'):
    if style == 'tz3':
        return '<span class="bl-tz">' + '<span class="tz tz-s"></span>' * 3 + '</span>'
    if style == 'tz2':
        return '<span class="bl-tz">' + '<span class="tz tz-s"></span>' * 2 + '</span>'
    if style == 'tz1':
        return '<span class="bl-tz">' + '<span class="tz tz-s"></span>' + '</span>'
    if style == 'paren':
        return '<span class="bl-paren">（<span class="bl-gap"></span>）</span>'
    return '<span class="bl-line"></span>'


def _rb(base, top):
    return f'<ruby><rb>{base}</rb><rt>{esc(top) if top else NBSP}</rt></ruby>'


def zh(text, py=None, size='r16', blank='line', blanks=None, cls=''):
    """A paragraph of Chinese. With pinyin that aligns: ruby over each character.
    Without pinyin: plain characters. Punctuation is kept off the start of a line."""
    text = text or ''
    al = align(text, py) if py else None
    bl = iter(blanks or [])
    if al is None:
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
        out = f'<p class="zh {size} {cls}" lang="zh-Hans">{"".join(parts)}</p>'
        if py:
            out += f'<p class="pyl" lang="zh-Latn-pinyin">{esc(py)}</p>'
        return out
    m = {i: (s, e) for i, s, e in al}
    units, i = [], 0
    while i < len(text):
        ch = text[i]
        if i in m:
            s, e = m[i]
            units.append(('h', _rb(esc(ch), py[s:e])))
            i += 1
        elif ch == '＿':
            j = i
            while j < len(text) and text[j] == '＿':
                j += 1
            units.append(('h', _rb(blank_html(next(bl, blank)), None)))
            i = j
        elif ch.isspace():
            units.append(('sp', ' '))
            i += 1
        elif ch.isascii() and ch.isalnum():
            j = i
            while j < len(text) and text[j].isascii() and (text[j].isalnum() or text[j] in "'-"):
                j += 1
            units.append(('h', _rb(esc(text[i:j]), None)))
            i = j
        else:
            k = 'o' if ch in OPEN_P else 'c' if ch in CLOSE_P else 'h'
            units.append((k, _rb(esc(ch), None)))
            i += 1
    groups, pend = [], []
    for k, u in units:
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
        else:
            groups.append(pend + [u])
            pend = []
    if pend:
        groups.append(pend)
    body = ''.join(g if isinstance(g, str) else (g[0] if len(g) == 1 else '<span class="nw">' + ''.join(g) + '</span>')
                   for g in groups)
    return f'<p class="zh rp {size} {cls}" lang="zh-Hans">{body}</p>'


def en(text, cls='en'):
    return f'<p class="{cls}" lang="en-AU">{esc(text)}</p>' if text else ''


def pyl(text, cls='pyl'):
    return f'<p class="{cls}" lang="zh-Latn-pinyin">{esc(text)}</p>' if text else ''


def hz(text, cls=''):
    return f'<span class="hz {cls}" lang="zh-Hans">{esc(text)}</span>'


def pill(skill):
    k = 'listen' if skill == '听说' else 'write'
    ic = 'ear' if k == 'listen' else 'book'
    return f'<span class="pill pill-{k}">{icon(ic, "ic-s")}{esc(skill)}</span>'


def ext_badge():
    return f'<span class="badge-ext">{icon("stair", "ic-s")}拓展</span>'


def tz(char='', cls=''):
    g = f'<span class="g">{esc(char)}</span>' if char else ''
    return f'<span class="tz {cls}">{g}</span>'


def tz_rows(n, per=10, cls=''):
    rows = []
    while n > 0:
        k = min(per, n)
        rows.append('<div class="tzrow">' + ''.join(tz(cls=cls) for _ in range(k)) + '</div>')
        n -= k
    return ''.join(rows)


def tick():
    return '<span class="tick"></span>'


def header(btype):
    z, e, ic = HEAD[btype]
    i = icon(ic, 'ic-h') if ic else ''
    return (f'<div class="bh"><span class="tab">{i}<span class="tab-zh" lang="zh-Hans">{esc(z)}</span></span>'
            f'<span class="bh-en" lang="en-AU">{esc(e)}</span></div>')


def ncircle(n, cls='ncirc'):
    return f'<span class="{cls}">{esc(n)}</span>'


def hanlen(s):
    return len([c for c in s if not c.isspace()])


# --------------------------------------------------------------------------
# Character cards (§6.3)
# --------------------------------------------------------------------------
def char_card(c, anchor=False, small=False):
    ch = c['character']
    et = c.get('etymology') or {}
    out = [f'<div class="ccard{" sm" if small else ""}">']
    out.append('<div class="cc-top">' + ('<span class="anchor-star">' + icon('star', 'ic-s') + '</span>' if anchor else '')
               + f'<span class="cc-py" lang="zh-Latn-pinyin">{esc(c["pinyin"])}</span>'
               + f'<span class="cc-pills"><span class="tpill">{esc(c["stroke_count"])}画</span>'
               + f'<span class="tpill">部首 {esc(c["radical"])}</span></span></div>')
    cmps = c.get('compounds') or []
    out.append('<table class="cc-main"><tr><td class="cc-glyph">' + tz(ch, 'tz-big') + '</td><td class="cc-info">')
    out.append(f'<div class="cc-mean" lang="en-AU">{esc(c.get("meaning_en"))}</div>')
    if cmps:
        out.append('<div class="cmps">' + ''.join(
            f'<div class="cmp">{hz(x["word"], "cmp-w")} <span class="cmp-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span> '
            f'<span class="cmp-en" lang="en-AU">{esc(x.get("meaning_en"))}</span></div>' for x in cmps) + '</div>')
    out.append('</td></tr></table>')
    if et.get('zh'):
        lab, ic = ('字源', 'seal') if et.get('kind') == 'documented' else ('记一记', 'bulb')
        out.append(f'<div class="ety"><span class="ety-lab">{icon(ic, "ic-s")}{lab}</span> '
                   f'<span lang="zh-Hans">{esc(et["zh"])}</span></div>')
        out.append(en(et.get('en'), 'ety-en'))
    n = int(c.get('stroke_count') or 0)
    # No stroke data is wired in yet: the strip is n empty numbered boxes with a caption (see DESIGN_SYSTEM note 5).
    out.append('<div class="strokes"><span class="s-cap"><span lang="zh-Hans">笔顺</span> '
               '<span lang="en-AU">stroke order (to come)</span></span>' + ''.join(
        f'<span class="sbox"><span class="sn">{k}</span></span>' for k in range(1, n + 1)) + '</div>')
    ex = c.get('example_sentence') or {}
    if ex.get('zh'):
        out.append('<div class="cc-ex"><span class="ex-lab">例句</span>'
                   + zh(ex['zh'], ex.get('pinyin'), 'r14') + en(ex.get('en'), 'en-s') + '</div>')
    out.append('<div class="trace">' + tz(ch, 'tz-trace') + tz(ch, 'tz-trace') + ''.join(tz() for _ in range(4)) + '</div>')
    out.append('</div>')
    return ''.join(out)


def card_grid(cards, anchor=None, small=False, extra=None):
    cells = [char_card(c, c['character'] == anchor, small) for c in cards]
    if extra:
        cells.append(extra)
    rows = []
    for i in range(0, len(cells), 2):
        pair = cells[i:i + 2]
        rows.append('<tr>' + ''.join(f'<td>{x}</td>' for x in pair) + ('<td></td>' if len(pair) == 1 else '') + '</tr>')
    return '<table class="cardgrid">' + ''.join(rows) + '</table>'


def char_circles(chars, with_py=False, cls='rcirc'):
    out = []
    for ch in chars:
        p = READING.get(ch) if with_py else None
        out.append(f'<span class="{cls}"><span class="rc-g" lang="zh-Hans">{esc(ch)}</span>'
                   + (f'<span class="rc-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '') + '</span>')
    return '<div class="rrow">' + ''.join(out) + '</div>'


# --------------------------------------------------------------------------
# Unit blocks
# --------------------------------------------------------------------------
def b_review(b, u):
    n = u['unit_number']
    out = [header('review'), '<div class="box-tint review">']
    out.append(char_circles(b.get('read_chars') or []))
    rw = b.get('recycle_words') or []
    if rw:
        rp = b.get('recycle_pinyin') or []
        out.append('<div class="chips recycle">' + ''.join(
            f'<span class="chip">{hz(w)}<span class="chip-py" lang="zh-Latn-pinyin">{esc(rp[k] if k < len(rp) else "")}</span></span>'
            for k, w in enumerate(rw)) + '</div>')
    pics = imgs(n, 'review')
    say = '<div class="say">' + pill('听说') + ''.join(
        '<div class="bubble">' + zh(s.get('zh'), s.get('pinyin'), 'r16') + en(s.get('en'), 'en-s') + '</div>'
        for s in b.get('say_prompts') or []) + '</div>'
    if pics:
        out.append('<table class="split"><tr><td>' + say + '</td><td class="side">'
                   + ''.join(fig(p) for p in pics) + '</td></tr></table>')
    else:
        out.append(say)
    ft = b.get('find_task')
    if ft:
        out.append('<div class="find">' + pill('读写') + zh(ft.get('zh'), ft.get('pinyin'), 'r16') + en(ft.get('en'), 'en-s') + '</div>')
    out.append('</div>')
    return ''.join(out)


def b_recite(b, u):
    n = u['unit_number']
    kind = b.get('kind', '')
    if kind == 'classical':
        meta = f"{b.get('dynasty', '')} · {b.get('author', '')}"
    else:
        meta = f"{b.get('author', '')} · {b.get('dynasty', '')}"
    # Lines never wrap (DR-03), so the size steps down with the longest line to keep the 7 + 5 split inside
    # the text block (about 80 mm beside the 87 mm picture cell): 26 pt up to 6 characters (punctuation
    # counted), 24 pt at 7, 20 pt at 8, 18 pt at 9, 16 pt beyond.
    longest = max((hanlen(l.get('zh') or '') for l in b.get('lines') or []), default=0)
    size = {7: 'r24', 8: 'r20', 9: 'r18'}.get(longest, 'r26' if longest <= 6 else 'r16')
    lines = ''.join(zh(l.get('zh'), l.get('pinyin'), size, cls='rline') for l in b.get('lines') or [])
    left = (f'<div class="rec-title"><span class="rt-zh" lang="zh-Hans">{esc(b.get("title_zh"))}</span>'
            f'<span class="rt-en" lang="en-AU">{esc(b.get("title_en"))}</span></div>'
            f'<div class="rec-meta" lang="zh-Hans">{esc(meta)}</div>'
            f'<div class="rec-lines rec-{esc(kind)}">{icon("seal", "rec-seal")}{lines}</div>')
    pics = ''.join(fig(p) for p in imgs(n, 'recite'))
    out = [header('recite'), f'<table class="split recite"><tr><td class="rec-l">{left}</td><td class="side">{pics}</td></tr></table>']
    if b.get('gloss_en'):
        out.append(f'<div class="cream">{en(b["gloss_en"], "gloss")}</div>')
    fa = b.get('follow_along') or []
    if fa:
        icons = ['speech', 'mic', 'house']
        out.append('<ol class="steps follow">' + ''.join(
            f'<li>{ncircle(k + 1)}{icon(icons[k % 3], "ic-s")}' + zh(s.get('zh'), None, 'r14') + en(s.get('en'), 'en-s') + '</li>'
            for k, s in enumerate(fa)) + '</ol>')
    return ''.join(out)


def b_chars(b, u):
    rec = b.get('recognise_row') or []
    panel = ('<div class="recog">' + f'<div class="recog-h">{icon("eye", "ic-h")}<span lang="zh-Hans">认一认</span></div>'
             + char_circles(rec, with_py=True) + '</div>') if rec else ''
    cards = b.get('cards') or []
    out = [header('characters_core')]
    if len(cards) % 2 == 1 and panel:
        out.append(card_grid(cards, b.get('anchor'), extra=panel))
    else:
        out.append(card_grid(cards, b.get('anchor')) + panel)
    return ''.join(out)


def vocab_strip(n):
    """Units 5–8: the listen-and-point cards with the word set in type under each."""
    ex = next((x for x in next(bb for bb in CUR['blocks'] if bb['type'] == 'exercises')['items'] if x['n'] == 1), None)
    if not ex:
        return ''
    rows = {r['word']: r for bb in CUR['blocks'] if bb['type'] == 'vocabulary' for r in bb['rows']}
    cells = []
    opy = ex.get('options_pinyin') or []
    for k, o in enumerate(ex.get('options') or []):
        iid = OPT_IMG.get((n, 1, o))
        if not iid or IMAGES[iid]['placement'] != 'card':
            continue
        py = (rows.get(o) or {}).get('pinyin') or (opy[k] if k < len(opy) else '')
        cells.append(f'<div class="pcard">{fig(iid)}<div class="pc-w" lang="zh-Hans">{esc(o)}</div>'
                     f'<div class="pc-py" lang="zh-Latn-pinyin">{esc(py)}</div></div>')
    return '<div class="cardstrip">' + ''.join(cells) + '</div>' if cells else ''


def b_vocab(b, u):
    n = u['unit_number']
    mk = set(b.get('must_know') or [])
    rows = []
    for r in b.get('rows') or []:
        cls = ['vr']
        if r.get('word') in mk:
            cls.append('must')
        if r.get('tier') == 'L':
            cls.append('tierL')
        star = icon('star', 'ic-s vstar') if r.get('word') in mk else ''
        badge = ext_badge() if r.get('tier') == 'L' else ''
        note = f'<div class="vnote" lang="en-AU">{esc(r["note_en"])}</div>' if r.get('note_en') else ''
        rows.append(f'<tr class="{" ".join(cls)}"><td class="vw">{star}{hz(r.get("word"))}</td>'
                    f'<td class="vp" lang="zh-Latn-pinyin">{esc(r.get("pinyin"))}</td>'
                    f'<td class="ve" lang="en-AU">{esc(r.get("meaning_en"))}{note}</td><td class="vb">{badge}</td></tr>')
    table = '<table class="vocab">' + ''.join(rows) + '</table>'
    out = [header('vocabulary')]
    if n >= 5:
        out.append(vocab_strip(n))
    side = imgs(n, 'vocabulary')
    if side:   # unit 4: the body picture centred above the table, so the rows are never inside a nested cell
        out.append('<div class="vpic">' + ''.join(fig(p) for p in side) + '</div>')
    out.append(table)
    return ''.join(out)


def after_tasks(tasks, title_zh='读后'):
    if not tasks:
        return ''
    items = []
    for t in tasks:
        p = pill('听说') if (t.get('zh') or '').startswith('说一说') else ''
        items.append(f'<li>{p}' + zh(t.get('zh'), t.get('pinyin'), 'r16') + en(t.get('en'), 'en-s') + '</li>')
    return f'<div class="after"><div class="after-h" lang="zh-Hans">{esc(title_zh)}</div><ol>{"".join(items)}</ol></div>'


def b_text(b, u):
    n = u['unit_number']
    show_py = r5.render_text_pinyin(BAND, b)
    scene = imgs(n, 'text', lambda e: e['placement'] == 'full-width')
    spots = {}
    for iid in imgs(n, 'text', lambda e: e['placement'] == 'quarter'):
        m = re.search(r'paragraph (\d+)', IMAGES[iid]['anchor'])
        if m:
            spots.setdefault(int(m.group(1)), []).append(iid)
    out = [header('text')]
    out += [fig(p, 'scene') for p in scene]
    out.append(f'<div class="t-title" lang="zh-Hans">{esc(b.get("title_zh"))}</div>')
    st = b.get('setting') or {}
    if st.get('zh'):
        out.append(zh(st['zh'], None, 'r12', cls='setting-zh'))
    if st.get('en'):
        out.append(en(st['en'], 'setting-en'))
    if b.get('form') == 'dialogue':
        rows = []
        for t in b.get('turns') or []:
            sp = t.get('speaker_zh', '')
            av = SPEAKER_IMG.get(sp)
            chip = fig(av) if av else f'<span class="av-none" lang="zh-Hans">{esc(sp[:1])}</span>'
            line = zh(t.get('line_zh'), t.get('line_pinyin') if show_py else None, 'r20')
            bg = BUBBLE.get(sp, '#F1EEE8')
            rows.append(f'<tr><td class="spk">{chip}<div class="spk-zh" lang="zh-Hans">{esc(sp)}</div>'
                        f'<div class="spk-py" lang="zh-Latn-pinyin">{esc(t.get("speaker_pinyin"))}</div></td>'
                        f'<td class="turn"><div class="tb" style="background:{bg}">{line}</div></td></tr>')
        out.append('<table class="dialogue">' + ''.join(rows) + '</table>')
    else:
        pys = b.get('paragraphs_pinyin') or []
        out.append('<div class="prose">')
        for k, z in enumerate(b.get('paragraphs_zh') or [], 1):
            sp = ''.join(fig(p, 'float-r') for p in spots.get(k, []))
            out.append(sp + zh(z, pys[k - 1] if show_py and k - 1 < len(pys) else None, 'r20', cls='para'))
        out.append('</div>')
    out.append(after_tasks(b.get('after_tasks')))
    return ''.join(out)


def glossary(rows, cls='terms'):
    if not rows:
        return ''
    return f'<table class="{cls}">' + ''.join(
        f'<tr><td class="g-zh">{hz(x.get("zh"))}</td><td class="g-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</td>'
        f'<td class="g-en" lang="en-AU">{esc(x.get("en"))}</td></tr>' for x in rows) + '</table>'


def b_culture(b, u):
    n = u['unit_number']
    first = zh(b.get('body_zh'), b.get('body_pinyin'), 'r16')
    rest = en(b.get('body_en'), 'en-body') + glossary(b.get('terms'))
    gl = b.get('glossed') or []
    if gl:
        rest += '<div class="glossed">' + ''.join(
            f'<div class="gl">{hz(x.get("zh"))} <span lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span> — '
            f'<span lang="en-AU">{esc(x.get("en"))}</span></div>' for x in gl) + '</div>'
    ids = imgs(n, 'culture')
    if len(ids) > 1:   # two pictures (unit 5): side by side above the text; see Implementation notes
        top = '<div class="pic-row">' + ''.join(fig(p) for p in ids) + '</div>'
    else:
        top = '<div class="side-r">' + ''.join(fig(p) for p in ids) + '</div>'
    # The header, the picture and the Chinese body form one unbreakable box (no header above an empty
    # frame at a page foot); the English, the terms and the glossed rows continue in a second tinted box
    # that may start on the next page. Every Book 1 body_zh runs past the bottom of its picture.
    return ('<div class="keep">' + header('culture')
            + f'<div class="culture box-tint edge c-top">{top}{first}<div class="clear"></div></div></div>'
            + f'<div class="culture box-tint edge c-rest">{rest}<div class="clear"></div></div>')


# --- exercises ------------------------------------------------------------
def opt_tiles(opts, pys, swatch=False):
    tiles = []
    for k, o in enumerate(opts):
        sw = ''
        if swatch and o in SWATCH:
            sw = f'<span class="sw" style="background:{SWATCH[o]}"></span>'
        p = pys[k] if k < len(pys) else ''
        tiles.append(f'<span class="tile">{sw}<span class="tile-zh" lang="zh-Hans">{esc(o)}</span>'
                     + (f'<span class="tile-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '') + '</span>')
    return '<div class="tiles">' + ''.join(tiles) + '</div>'


def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


def stem_lines(i, kind):
    stems = as_list(i.get('stem_zh'))
    spy = as_list(i.get('stem_pinyin'))
    return stems, spy


def ex_body(i, n):
    kind = i.get('kind')
    opts = i.get('options') or []
    opy = i.get('options_pinyin') or []
    stems, spy = stem_lines(i, kind)
    out = []
    # full-width picture anchored to this item (unit 2 item 1)
    for iid in imgs(n, 'exercises', lambda e: re.match(rf'^exercises item {i["n"]} \(', e['anchor'])):
        out.append(fig(iid, 'scene'))
    if kind == 'listen_point':
        card_ids = [OPT_IMG.get((n, i['n'], o)) for o in opts]
        if opts and all(card_ids) and all(IMAGES[c]['placement'] == 'card' for c in card_ids):
            out.append('<div class="cardstrip">' + ''.join(f'<div class="pcard">{fig(c)}</div>' for c in card_ids) + '</div>')
        else:
            out.append(opt_tiles(opts, opy, swatch=(n == 3)))
    elif kind == 'listen_answer':
        qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin'))
        for k, q in enumerate(qs):
            out.append('<div class="q">' + zh(q, qpy[k] if k < len(qpy) else None, 'r16') + '</div>')
        if opts:
            chips = []
            for k, o in enumerate(opts):
                iid = OPT_IMG.get((n, i['n'], o))
                pic = fig(iid) if iid else ''
                p = opy[k] if k < len(opy) else ''
                chips.append(f'<span class="ochip">{pic}<span class="oc-row"><span class="tickc"></span>'
                             f'<span class="tile-zh" lang="zh-Hans">{esc(o)}</span></span>'
                             + (f'<span class="tile-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '') + '</span>')
            out.append('<div class="ochips">' + ''.join(chips) + '</div>')
    elif kind == 'match':
        CUR_r5_unit(n)
        pairs = r5.student_pairs(i)
        out.append('<table class="match">' + ''.join(
            f'<tr><td class="ml" lang="zh-Hans">{esc(p["left"])}</td><td class="md"><span class="dot"></span></td>'
            f'<td class="mgap"></td><td class="md"><span class="dot"></span></td><td class="mr" lang="en-AU">{esc(p["right"])}</td></tr>'
            for p in pairs) + '</table>')
    elif kind == 'fill_blank':
        ans = as_list(i.get('answer'))
        nblank = sum(s.count('＿＿') for s in stems if isinstance(s, str))
        styles = []
        if len(ans) == nblank:
            styles = ['tz1' if isinstance(a, str) and len(a) == 1 else 'line' for a in ans]
        k0 = 0
        rows = []
        for k, s in enumerate(stems):
            c = s.count('＿＿')
            st = styles[k0:k0 + c] if styles else []
            k0 += c
            rows.append(f'<li><span class="sn-n">({k + 1})</span>' + zh(s, spy[k] if k < len(spy) else None, 'r18', blanks=st) + '</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'choose':
        if opts:
            out.append(opt_tiles(opts, opy))
        out.append('<ol class="stems">' + ''.join(
            f'<li><span class="sn-n">({k + 1})</span>' + zh(s, spy[k] if k < len(spy) else None, 'r18', blank='paren') + '</li>'
            for k, s in enumerate(stems)) + '</ol>')
    elif kind == 'reorder':
        rows = []
        for k, s in enumerate(stems):
            toks = s if isinstance(s, list) else [s]
            nbox = sum(hanlen(t) for t in toks) + 1
            rows.append(f'<li><span class="sn-n">({k + 1})</span><div class="rtiles">'
                        + ''.join(f'<span class="rtile" lang="zh-Hans">{esc(t)}</span>' for t in toks) + '</div>'
                        + tz_rows(nbox) + '</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'write_sentence':
        ans = as_list(i.get('answer'))
        rows = []
        for k, s in enumerate(stems):
            a = ans[k] if k < len(ans) and isinstance(ans[k], str) else s
            nbox = hanlen(a) + 2
            if re.search(r'[\u4e00-\u9fff]', s or ''):
                line = zh(s, spy[k] if k < len(spy) else None, 'r18')
            else:
                line = pyl(s, 'pyl stem-py')
            rows.append(f'<li><span class="sn-n">({k + 1})</span>{line}{tz_rows(nbox)}</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'write_paragraph':
        out.append('<div class="scaffold">' + ''.join(zh(s, None, 'r14') for s in stems) + '</div>')
        out.append(tz_rows(40))
    elif kind == 'draw_label':
        out.append('<div class="drawbox">' + ''.join(zh(s, None, 'r14') for s in stems) + '</div>')
        out.append(tz_rows(10))
    elif kind == 'translate':
        rows = []
        stems_en = as_list(i.get('stem_en'))
        if stems:
            for k, s in enumerate(stems):
                rows.append(f'<li><span class="sn-n">({k + 1})</span>{icon("speech", "ic-s say-ic")}'
                            + zh(s, spy[k] if k < len(spy) else None, 'r18') + '</li>')
        for k, s in enumerate(stems_en, len(rows)):
            rows.append(f'<li><span class="sn-n">({k + 1})</span>{icon("speech", "ic-s say-ic")}{en(s, "stem-en")}</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'ask_answer':
        qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin'))
        out.append('<div class="ask">' + icon('people', 'ic-b') + ''.join(
            '<div class="bubble">' + zh(q, qpy[k] if k < len(qpy) else None, 'r18') + '</div>'
            for k, q in enumerate(qs)) + '</div>')
    elif kind == 'speak':
        if stems:
            out.append('<div class="script">' + icon('mic', 'ic-b') + ''.join(
                zh(s, spy[k] if k < len(spy) else None, 'r16') for k, s in enumerate(stems)) + '</div>')
        else:
            out.append('<div class="script empty">' + icon('mic', 'ic-b') + '</div>')
    elif kind == 'find_radical':
        out.append('<div class="tiles chars">' + ''.join(
            f'<span class="tile ctile" lang="zh-Hans">{esc(o)}</span>' for o in opts) + '</div>')
        out.append(tz_rows(len(opts) if opts else 6))
    elif kind == 'true_false':
        labels = opts if len(opts) == 2 else ['对', '不对']
        out.append('<ol class="stems tf">' + ''.join(
            f'<li><span class="sn-n">({k + 1})</span>' + zh(s, spy[k] if k < len(spy) else None, 'r18')
            + f'<span class="tfbox">{tick()}<span lang="zh-Hans">{esc(labels[0])}</span>{tick()}<span lang="zh-Hans">{esc(labels[1])}</span></span></li>'
            for k, s in enumerate(stems)) + '</ol>')
    elif kind == 'read_answer':
        qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin'))
        out.append('<ol class="stems">' + ''.join(
            f'<li><span class="sn-n">({k + 1})</span>' + zh(q, qpy[k] if k < len(qpy) else None, 'r18') + tz_rows(10) + '</li>'
            for k, q in enumerate(qs)) + '</ol>')
    else:
        for k, s in enumerate(stems):
            out.append(zh(s if isinstance(s, str) else ' '.join(s), spy[k] if k < len(spy) else None, 'r18'))
    return ''.join(out)


def CUR_r5_unit(n):
    r5.CURRENT_BAND[0] = BAND
    r5.CURRENT_UNIT[0] = n


def b_exercises(b, u):
    n = u['unit_number']
    out = [header('exercises')]
    for i in b.get('items') or []:
        prompt = i.get('prompt_zh') or ''
        label = i.get('label_zh')
        if not label:
            dflt = KIND_LABEL.get(i.get('kind'), '')
            starts_verb = len(prompt) > 2 and prompt[1] == '一' and prompt[0] == prompt[2]   # 听一听, 说一说 …
            label = None if (starts_verb or any(prompt.startswith(x) for x in dflt.split(' / ') if x)) else dflt
        if label and prompt.startswith(label.rstrip('。')):
            label = None
        head = [ncircle(i.get('n'))]
        if i.get('stream') == 'L':
            head.append(ext_badge())
        if i.get('follows'):
            head.append(f'<span class="follows">{icon("arrow", "ic-s")}第{esc(i["follows"])}题</span>')
        if label:
            head.append(f'<span class="ex-label" lang="zh-Hans">{esc(label)}</span>')
        head.append(pill(r5.skill_of(i)))
        out.append(f'<div class="ex kind-{esc(i.get("kind"))}"><div class="ex-head">{"".join(head)}</div>'
                   f'<div class="ex-main">' + zh(prompt, i.get('prompt_pinyin'), 'r16', cls='prompt')
                   + en(i.get('prompt_en'), 'prompt-en') + ex_body(i, n) + '</div></div>')
    return ''.join(out)


def b_activity(b, u):
    n = u['unit_number']
    steps = ''.join(f'<li>{ncircle(k)}<div>' + zh(s.get('zh'), s.get('pinyin'), 'r14') + en(s.get('en'), 'en-s') + '</div></li>'
                    for k, s in enumerate(b.get('steps') or [], 1))
    sm = b.get('say_model')
    say = ('<div class="bubble">' + zh(sm.get('zh'), sm.get('pinyin'), 'r16') + en(sm.get('en'), 'en-s') + '</div>') if sm else ''
    pics = ''.join(fig(p) for p in imgs(n, 'activity'))
    mn = b.get('minimum') or {}
    minimum = (f'<div class="minimum">{icon("check", "ic-h")}<div>' + zh(mn.get('zh'), mn.get('pinyin'), 'r14')
               + en(mn.get('en'), 'en-s') + '</div></div>') if mn else ''
    return (header('activity') + '<div class="activity box-tint">'
            + f'<div class="act-band"><span class="act-zh" lang="zh-Hans">{esc(b.get("title_zh"))}</span>'
            f'<span class="act-en" lang="en-AU">{esc(b.get("title_en"))}</span></div>'
            + f'<div class="side-r">{pics}</div><ol class="steps">{steps}</ol>{say}<div class="clear"></div>'
            + minimum + '</div>')


def b_speaking(b, u):
    m = b.get('model') or {}
    av = fig(SPEAK_AVATAR) if SPEAK_AVATAR else ''
    return (header('speaking') + '<table class="speakcard"><tr><td class="spk">' + av + '</td><td>'
            + f'<div class="sc-head">{icon("mic", "ic-h")}{pill("听说")}</div>'
            + zh(m.get('zh'), m.get('pinyin'), 'r18') + en(m.get('en'), 'en-s') + '</td></tr></table>')


def b_ican(b, u=None):
    items = ''.join(f'<li>{tick()}<div>' + zh(s.get('zh'), s.get('pinyin'), 'r14') + en(s.get('en'), 'en-s') + '</div></li>'
                    for s in b.get('statements') or [])
    close = ''
    if b.get('closing_line_zh'):
        close = '<div class="closing">' + zh(b['closing_line_zh'], b.get('closing_line_pinyin'), 'r16', blank='tz3') + '</div>'
    return header('i_can') + f'<ul class="ican">{items}</ul>{close}'


def b_home(b, u):
    tracks = {t.get('stream'): t for t in b.get('tracks') or []}
    ls, rw = tracks.get('listen_speak', {}), tracks.get('read_write', {})
    days = sorted({d['day'] for t in (ls, rw) for d in t.get('days', [])})

    def cell(t, day):
        d = next((x for x in t.get('days', []) if x['day'] == day), None)
        if not d:
            return '<td></td>'
        return (f'<td><div class="day">{icon("sun", "ic-sun")}<span class="day-n">{day}</span></div>'
                + zh(d.get('task_zh'), d.get('task_pinyin'), 'r13') + en(d.get('task_en'), 'en-xs') + f'<div class="th-tick">{tick()}</div></td>')
    rows = ''.join(f'<tr>{cell(ls, d)}{cell(rw, d)}</tr>' for d in days)
    strip = ('<tr class="did"><td>' + ''.join(f'<span class="did-d">{tick()}{d}</span>' for d in days) + '</td><td>'
             + ''.join(f'<span class="did-d">{tick()}{d}</span>' for d in days) + '</td></tr>')
    return (header('take_home') + '<table class="home"><thead><tr>'
            f'<th class="th-l">{pill("听说")}<span lang="en-AU">Listen &amp; Speak — for everyone</span></th>'
            f'<th class="th-w">{pill("读写")}{ext_badge()}<span lang="en-AU">Read &amp; Write — Stream L and anyone who wants more</span></th>'
            f'</tr></thead><tbody>{rows}{strip}</tbody></table>')


KEEP_READING_MAX = 180       # characters; a 拓展阅读 up to this length is kept whole with its header
TOP_RADICALS = '艹⺮宀亠冖'   # radicals that sit high in the em box (DR-04)


def b_extension(b, u):
    n = u['unit_number']
    out = [header('extension'), '<div class="extp">']
    cards = b.get('cards') or []
    if cards:
        out.append(card_grid(cards, None, small=True))
    rc = b.get('radical_corner')
    if rc:
        spot = ''.join(fig(p) for p in imgs(n, 'extension', lambda e: e['anchor'].startswith('radical corner')))
        fam = ''.join(f'<span class="fchip">{hz(x.get("character"), "fc-g")}<span class="fc-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>'
                      f'<span class="fc-en" lang="en-AU">{esc(x.get("meaning_en"))}</span></span>' for x in rc.get('family') or [])
        out.append('<div class="radcorner"><table class="split"><tr><td class="rc-spot">' + spot + '</td>'
                   f'<td class="rc-rad"><span class="radc{" top" if rc.get("radical") in TOP_RADICALS else ""}" lang="zh-Hans">'
                   f'<span>{esc(rc.get("radical"))}</span></span></td><td>'
                   + zh(rc.get('explain_zh'), rc.get('explain_pinyin'), 'r14') + en(rc.get('explain_en'), 'en-s')
                   + f'<div class="fam">{fam}</div></td></tr></table></div>')
    rd = b.get('reading')
    if rd:
        pics = imgs(n, 'extension', lambda e: e['anchor'].startswith('拓展阅读'))
        out.append('<div class="ext-reading">')
        # The label, title, picture and opening text form one unbreakable box so that the header never
        # sits alone at a page foot. A short reading (all Book 1 readings) goes in whole, so that the
        # text keeps wrapping beside the floated picture; a long one keeps only its first paragraph.
        keep = [f'<div class="er-h">{icon("book", "ic-h")}<span lang="zh-Hans">拓展阅读</span></div>']
        wide = [p for p in pics if IMAGES[p]['placement'] == 'full-width']
        keep += [fig(p, 'scene') for p in wide]
        keep.append(zh(rd.get('title_zh'), rd.get('title_pinyin'), 'r20', cls='t-title'))
        keep += [fig(p, 'float-r') for p in pics if p not in wide]
        pys = rd.get('paragraphs_pinyin') or []
        paras = [zh(z, pys[k] if k < len(pys) else None, 'r18', cls='para') for k, z in enumerate(rd.get('paragraphs_zh') or [])]
        nkeep = len(paras) if sum(hanlen(z) for z in rd.get('paragraphs_zh') or []) <= KEEP_READING_MAX else 1
        out.append('<div class="keep">' + ''.join(keep) + ''.join(paras[:nkeep]) + '<div class="clear"></div></div>')
        out += paras[nkeep:]
        if rd.get('notes'):
            out.append(en(r5.fmt_answer(rd['notes']), 'en-s'))
        out.append('<div class="clear"></div>' + after_tasks(rd.get('after_tasks')) + '</div>')
    wt = b.get('writing_task')
    if wt:
        out.append(f'<div class="wtask"><div class="er-h">{icon("pencil", "ic-h")}<span lang="zh-Hans">写一写</span></div>'
                   + zh(wt.get('zh'), wt.get('pinyin'), 'r16') + en(wt.get('en'), 'en-s')
                   + '<div class="scaffold">' + ''.join(zh(s, None, 'r14') for s in wt.get('scaffold_zh') or []) + '</div>'
                   + tz_rows(40) + '</div>')
    out.append('</div>')
    return ''.join(out)


BLOCKS = {
    'review': b_review, 'recite': b_recite, 'characters_core': b_chars, 'vocabulary': b_vocab,
    'text': b_text, 'culture': b_culture, 'exercises': b_exercises, 'activity': b_activity,
    'speaking': b_speaking, 'i_can': b_ican, 'take_home': b_home, 'extension': b_extension,
}


def opener(u):
    n = u['unit_number']
    B = {b['type']: b for b in u['blocks']}
    art = ''.join(fig(p) for p in imgs(n, 'opener'))
    cc = (B.get('characters_core') or {}).get('cards') or []
    rec = B.get('recite') or {}
    tx = B.get('text') or {}
    chips = ''.join(f'<span class="op-chip" lang="zh-Hans">{esc(c["character"])}</span>' for c in cc)
    return (f'<section class="opener u{n}" id="u{n}">'
            f'<div class="op-art">{art}</div>'
            f'<div class="op-band"><span class="op-num" lang="zh-Hans">第{cn_num(n)}课</span>'
            f'<div class="op-titles"><div class="op-zh" lang="zh-Hans">{esc(u.get("title_zh"))}</div>'
            f'<div class="op-en" lang="en-AU">{esc(u.get("title_en"))}</div></div></div>'
            f'<div class="op-strip">'
            f'<div class="op-row">{icon("tian", "ic-h")}{chips}</div>'
            f'<div class="op-row">{icon("seal", "ic-h")}<span class="op-t" lang="zh-Hans">{esc(rec.get("title_zh"))}</span>'
            f'<span class="op-te" lang="en-AU">{esc(rec.get("title_en"))}</span></div>'
            f'<div class="op-row">{icon("book", "ic-h")}<span class="op-t" lang="zh-Hans">{esc(tx.get("title_zh"))}</span></div>'
            f'</div></section>')


def render_unit(u):
    n = u['unit_number']
    CUR['unit'] = n
    CUR['blocks'] = u['blocks']
    CUR_r5_unit(n)
    out = [opener(u), f'<section class="unit u{n}">']
    for b in u['blocks']:
        fn = BLOCKS.get(b.get('type'))
        if fn:
            out.append(f'<div class="block b-{esc(b["type"])}">' + fn(b, u) + '</div>')
    out.append('</section>')
    return '\n'.join(out)


# --------------------------------------------------------------------------
# Front matter (§8)
# --------------------------------------------------------------------------
def title_block(cls):
    t = D.get('series_title_zh', '中文课本')
    return (f'<div class="{cls}"><div class="ct-zh" lang="zh-Hans">{esc(t)}</div>'
            f'<div class="ct-py" lang="zh-Latn-pinyin">Zhōngwén kèběn</div>'
            f'<div class="ct-book" lang="zh-Hans">第一册 · {esc(BD.get("band_name_zh"))}</div>'
            f'<div class="ct-en" lang="en-AU">Book 1 · {esc(BD.get("band_name_en"))}</div></div>')


def front_matter():
    fm = BD.get('front_matter', {})
    out = []
    cover = ''.join(fig(p) for p in imgs(0, 'cover'))
    out.append(f'<section class="cover"><div class="cover-art">{cover}</div>{title_block("cover-title")}'
               f'<div class="cover-foot" lang="en-AU">Casey Foundation Chinese School</div></section>')
    out.append(f'<section class="fm titlepage">{title_block("tp-title")}{icon("seal", "tp-seal")}'
               f'<div class="tp-school" lang="en-AU">Casey Foundation Chinese School</div></section>')
    fms = {e['anchor']: e['id'] for e in IMAGES.values() if e['unit'] == 0 and e['block'] == 'front_matter'}
    meet = next((v for k, v in fms.items() if k.startswith('meet-the-children')), None)
    names = ''.join(f'<span class="mname"><span lang="zh-Hans">{esc(x)}</span><span class="mn-py" lang="zh-Latn-pinyin">{esc(NAME_PY.get(x, ""))}</span></span>'
                    for x in MEET_NAMES)
    out.append('<section class="fm meet">' + fm_head('认识一下', 'Meet the children')
               + (fig(meet, 'scene') if meet else '') + f'<div class="mnames">{names}</div></section>')
    ds = fm.get('dear_student') or {}
    dpic = next((v for k, v in fms.items() if k == 'dear_student'), None)
    pys = ds.get('paragraphs_pinyin') or []
    paras = ''.join(zh(z, pys[k] if k < len(pys) else None, 'r18', cls='para') for k, z in enumerate(ds.get('paragraphs') or []))
    out.append('<section class="fm dear">' + fm_head('亲爱的同学', 'Dear student')
               + (fig(dpic, 'float-r') if dpic else '') + paras + '<div class="clear"></div>'
               + (f'<div class="cream">{en(ds.get("en"), "en-body")}</div>' if ds.get('en') else '') + '</section>')
    cv = fm.get('conventions') or []
    rows = ''.join(f'<tr><td class="cv-ic">{icon(CONV_ICON[x["zh"]], "ic-h") if x.get("zh") in CONV_ICON else ""}</td>'
                   f'<td class="cv-zh">{zh(x.get("zh"), None, "r16")}</td><td class="cv-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</td>'
                   f'<td class="cv-en" lang="en-AU">{esc(x.get("en"))}</td></tr>' for x in cv)
    out.append('<section class="fm conv">' + fm_head('怎么用这本书', 'How to use this book') + f'<table class="conv-t">{rows}</table></section>')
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
        out.append('<section class="fm pinyinp">' + fm_head(pp.get('title_zh'), pp.get('title_en')) + body
                   + '<div class="tones">' + ''.join(cells) + '</div><div class="tones neutral">' + ''.join(neutral) + '</div></section>')
    ip = fm.get('instruction_page')
    if ip:
        grid = ''.join(f'<span class="icell"><span class="ic-g" lang="zh-Hans">{esc(x.get("zh"))}</span>'
                       f'<span class="ic-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span></span>' for x in ip.get('rows') or [])
        out.append('<section class="fm instr">' + fm_head(ip.get('title_zh'), ip.get('title_en'))
                   + zh(ip.get('note_zh'), ip.get('note_pinyin'), 'r16') + en(ip.get('note_en'), 'en-body')
                   + f'<div class="igrid">{grid}</div></section>')
    ct = (fm.get('contents') or {}).get('rows') or []
    rows = []
    for r in ct:
        n = r.get('unit_number')
        a, d, t = ACCENT.get(n, ACCENT[0])
        chips = ''.join(f'<span class="op-chip sm" lang="zh-Hans">{esc(c)}</span>' for c in r.get('core_characters') or [])
        rows.append(f'<tr style="--ac:{a};--ad:{d};--at:{t}"><td class="ct-n"><span class="ucirc">{n}</span></td>'
                    f'<td class="ct-t"><div class="ct-tz" lang="zh-Hans">{esc(r.get("title_zh"))}</div><div class="ct-te" lang="en-AU">{esc(r.get("title_en"))}</div></td>'
                    f'<td class="ct-x">{icon("book", "ic-s")}<span lang="zh-Hans">{esc(r.get("text_title_zh"))}</span><br>'
                    f'{icon("seal", "ic-s")}<span lang="zh-Hans">{esc(r.get("recite_zh"))}</span> <span class="en-xs" lang="en-AU">{esc(r.get("recite_en"))}</span></td>'
                    f'<td class="ct-c">{chips}</td></tr>')
    out.append('<section class="fm contents">' + fm_head('目录', 'Contents') + '<table class="toc">' + ''.join(rows) + '</table></section>')
    return '\n'.join(out)


TONE_PATH = {'ˉ': 'M4 12H44', 'ˊ': 'M8 20L40 4', 'ˇ': 'M8 4L24 20L40 4', 'ˋ': 'M8 4L40 20'}


def tone_mark(mark):
    """The content's tone mark, drawn large as a stroke: the modifier-letter glyphs are only a few points
    high in any font. The mark itself stays in the HTML as text for screen readers and text checks."""
    mark = (mark or '').strip()
    d = TONE_PATH.get(mark)
    if not d:
        return f'<div class="tone-mark" lang="zh-Latn-pinyin">{esc(mark)}</div>'
    return (f'<div class="tone-mark drawn"><svg class="tm-svg" viewBox="0 0 48 24" aria-hidden="true">'
            f'<path d="{d}" fill="none" stroke="#2B2622" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
            f'</svg><span class="tm-t" lang="zh-Latn-pinyin">{esc(mark)}</span></div>')


def fm_head(z, e):
    return (f'<div class="fm-h"><span class="fm-zh" lang="zh-Hans">{esc(z)}</span> '
            f'<span class="fm-en" lang="en-AU">{esc(e)}</span></div>')


# --------------------------------------------------------------------------
# Back matter (§9)
# --------------------------------------------------------------------------
def back_review(rv):
    out = ['<section class="back backreview">', fm_head(rv.get('title_zh'), rv.get('title_en'))]
    out += [fig(p) for p in imgs(0, 'back_matter')]
    for b in rv.get('blocks') or []:
        t = b.get('type')
        note = zh(b.get('note_zh'), b.get('note_pinyin'), 'r14') + en(b.get('note_en'), 'en-s') if b.get('note_zh') else ''
        if t == 'review':
            out.append('<div class="block">' + header('review') + '<div class="box-tint review">'
                       + char_circles(b.get('read_chars') or [], cls='rcirc grid')
                       + '<div class="say">' + pill('听说') + ''.join(
                           '<div class="bubble">' + zh(s.get('zh'), s.get('pinyin'), 'r16') + en(s.get('en'), 'en-s') + '</div>'
                           for s in b.get('say_prompts') or []) + '</div>')
            ft = b.get('find_task')
            if ft:
                out.append('<div class="find">' + pill('读写') + zh(ft.get('zh'), ft.get('pinyin'), 'r16') + en(ft.get('en'), 'en-s') + '</div>')
            out.append('</div></div>')
        elif t == 'recite_index':
            rows = ''.join(f'<tr style="{unit_vars(x.get("unit"))}"><td><span class="ucirc">{esc(x.get("unit"))}</span></td>'
                           f'<td>{icon("seal", "ic-s")}<span class="ri-zh" lang="zh-Hans">{esc(x.get("title_zh"))}</span></td>'
                           f'<td lang="en-AU">{esc(x.get("title_en"))}</td>'
                           f'<td lang="zh-Hans">{esc(x.get("dynasty"))} · {esc(x.get("author"))}</td><td>{tick()}</td></tr>'
                           for x in b.get('items') or [])
            out.append('<div class="block">' + header('recite') + note + f'<table class="ridx">{rows}</table></div>')
        elif t == 'character_recall':
            rows = ''.join(f'<tr style="{unit_vars(x.get("unit"))}"><td><span class="ucirc">{esc(x.get("unit"))}</span></td>'
                           f'<td class="cr-t" lang="zh-Hans">{esc(x.get("title_zh"))}</td>'
                           f'<td>' + ''.join(f'<span class="rchip">{tick()}{hz(c)}</span>' for c in x.get('core') or [])
                           + '</td><td>' + ''.join(f'<span class="rchip ext">{tick()}{hz(c)}</span>' for c in x.get('extension') or [])
                           + '</td></tr>' for x in b.get('rows') or [])
            out.append('<div class="block">' + header('characters_core') + note
                       + f'<table class="recall"><thead><tr><th></th><th></th><th>{icon("tian", "ic-s")}</th><th>{ext_badge()}</th></tr></thead>{rows}</table></div>')
        elif t == 'vocabulary_review':
            st = b.get('say_task') or {}
            units = ''.join(f'<div class="vr-unit" style="{unit_vars(x.get("unit"))}"><div class="vr-h"><span class="ucirc">{esc(x.get("unit"))}</span>'
                            f'<span lang="zh-Hans">{esc(x.get("title_zh"))}</span></div><div class="chips">'
                            + ''.join(f'<span class="chip">{hz(w.get("word"))}<span class="chip-py" lang="zh-Latn-pinyin">{esc(w.get("pinyin"))}</span></span>'
                                      for w in x.get('words') or []) + '</div></div>' for x in b.get('units') or [])
            out.append('<div class="block">' + header('vocabulary') + note
                       + ('<div class="find">' + pill('听说') + zh(st.get('zh'), st.get('pinyin'), 'r16') + en(st.get('en'), 'en-s') + '</div>' if st else '')
                       + units + '</div>')
        elif t == 'i_can':
            out.append('<div class="block">' + b_ican(b) + '</div>')
    out.append('</section>')
    return '\n'.join(out)


def unit_vars(n):
    a, d, t = ACCENT.get(int(n) if str(n).isdigit() else 0, ACCENT[0])
    return f'--ac:{a};--ad:{d};--at:{t}'


def appendix(ap):
    def tbl(heads, rows, cls='apx'):
        return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in heads) + '</tr></thead><tbody>'
                + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')

    def h2(z, e):
        return f'<h2 class="apx-h"><span lang="zh-Hans">{esc(z)}</span> <span class="en-h" lang="en-AU">{esc(e)}</span></h2>'
    out = ['<section class="back appendix">', fm_head('附录', 'Appendix')]
    for key, z, e in (('core_characters', '会写的字（核心）', 'Core characters'),
                      ('extension_characters', '会写的字（拓展）', 'Extension characters')):
        items = ap.get(key) or []
        if items:
            out.append(h2(z, e) + tbl(['#', '字', 'pinyin', 'English', '画', '部首', '课'], [
                [esc(x.get('n')), hz(x.get('character'), 'apx-zh'), f'<span lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>',
                 f'<span lang="en-AU">{esc(x.get("meaning_en"))}</span>', esc(x.get('strokes')), hz(x.get('radical')), esc(x.get('unit'))]
                for x in items]))
    rc = ap.get('recognise_characters') or []
    if rc:
        by = collections.OrderedDict()
        for x in rc:
            by.setdefault(x.get('unit'), []).append(x.get('character'))
        out.append(h2('会认的字', 'Characters to recognise') + tbl(['课', '字'], [
            [esc(k), ' '.join(f'<span class="apx-rc">{hz(c, "apx-zh")}<span class="apx-py" lang="zh-Latn-pinyin">{esc(READING.get(c, ""))}</span></span>' for c in v)]
            for k, v in by.items()], 'apx apx-rec'))
    vi = ap.get('vocabulary_index') or []
    if vi:
        out.append(h2('词语索引', 'Word index') + tbl(['词', 'pinyin', 'English', '', '课'], [
            [hz(x.get('word'), 'apx-zh'), f'<span lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>',
             f'<span lang="en-AU">{esc(x.get("meaning_en"))}</span>', ext_badge() if x.get('tier') == 'L' else '',
             esc(', '.join(str(k) for k in x.get('units') or []))] for x in vi], 'apx apx-voc'))
    po = ap.get('poems') or []
    if po:
        out.append(h2('诵读', 'Poems and chants') + tbl(['课', '篇名', 'English', '作者', '朝代'], [
            [esc(x.get('unit')), hz(x.get('title_zh'), 'apx-zh'), f'<span lang="en-AU">{esc(x.get("title_en"))}</span>',
             hz(x.get('author')), hz(x.get('dynasty'))] for x in po]))
    rcs = ap.get('radical_corners') or []
    if rcs:
        out.append(h2('部首', 'Radical corners') + tbl(['课', '部首', '同族字'], [
            [esc(x.get('unit')), hz(x.get('radical'), 'apx-zh'), ' '.join(hz(c, 'apx-zh') for c in x.get('family') or [])] for x in rcs]))
    tot = ap.get('totals') or {}
    rows = [[f'<span lang="zh-Hans">{esc(TOTAL_LABEL[k][0])}</span>', f'<span lang="en-AU">{esc(TOTAL_LABEL[k][1])}</span>', esc(v)]
            for k, v in tot.items() if k in TOTAL_LABEL]
    if rows:
        out.append(h2('总计', 'Totals') + tbl(['', '', ''], rows, 'apx apx-tot'))
    out.append('</section>')
    return '\n'.join(out)


# --------------------------------------------------------------------------
# CSS
# --------------------------------------------------------------------------
KAI = '"LXGW WenKai GB", "LXGW WenKai", "FZKai-Z03", "STKaiti", "KaiTi", "WenQuanYi Zen Hei", sans-serif'
SONG = '"Source Han Serif SC", "Noto Serif CJK SC", "Songti SC", "WenQuanYi Zen Hei", serif'
HEI = '"Source Han Sans SC", "Noto Sans CJK SC", "WenQuanYi Zen Hei", sans-serif'
PY = '"Andika", "Andika New Basic", "DejaVu Sans", sans-serif'
ENB = '"Andika", "DejaVu Sans", sans-serif'
ENH = '"Nunito", "Andika", "DejaVu Sans", sans-serif'


def page_css():
    out = []
    verso = f'第一册 · {BD.get("band_name_zh", "")} {BD.get("band_name_en", "")}'
    folio = ('content: counter(page); width: 9mm; height: 9mm; border-radius: 4.5mm; text-align: center; '
             f'vertical-align: middle; font: 800 11pt {ENH}; color: #2B2622; margin-top: 5mm;')
    head = f'vertical-align: bottom; padding-bottom: 4mm; font: 9pt {HEI};'   # text 7 mm or more inside trim
    for n in range(1, 9):
        a, d, t = ACCENT[n]
        u = next(x for x in BD['units'] if x['unit_number'] == n)
        recto = f'第 {n} 课 · {u.get("title_zh", "")}  {u.get("title_en", "")}'
        out.append(f'@page u{n}:left {{ @top-left {{ content: "{verso}"; color: #5E5751; {head} }}'
                   f' @bottom-left {{ {folio} background: {t}; }} }}')
        out.append(f'@page u{n}:right {{ @top-right {{ content: "{recto}"; color: {d}; {head} }}'
                   f' @bottom-right {{ {folio} background: {t}; }} }}')
        out.append(f'@page u{n}o {{ margin: 0 0 18mm 0; }}')
        out.append(f'.u{n} {{ --ac: {a}; --ad: {d}; --at: {t}; }}')
    a, d, t = BACK_ACCENT
    out.append(f'@page back:left {{ @top-left {{ content: "{verso}"; color: #5E5751; {head} }} @bottom-left {{ {folio} background: {t}; }} }}')
    out.append(f'@page back:right {{ @top-right {{ content: string(backhead); color: {d}; {head} }} @bottom-right {{ {folio} background: {t}; }} }}')
    a0, d0, t0 = ACCENT[0]
    out.append(f'@page front:left {{ @bottom-left {{ {folio} background: {t0}; }} }}')
    out.append(f'@page front:right {{ @bottom-right {{ {folio} background: {t0}; }} }}')
    out.append(f'.back {{ --ac: {a}; --ad: {d}; --at: {t}; }} .fm, .cover {{ --ac: {a0}; --ad: {d0}; --at: {t0}; }}')
    return '\n'.join(out)


CSS = """
@page { size: A4; bleed: 3mm; margin: 15mm 15mm 18mm 20mm; }
@page :left { margin-left: 15mm; margin-right: 20mm; }
@page :right { margin-left: 20mm; margin-right: 15mm; }
@page cover { margin: 0; }
* { box-sizing: border-box; }
html { color: #2B2622; font-family: %(ENB)s; font-size: 11pt; line-height: 1.36; }
body { margin: 0; }
p { margin: 0; }
figure { margin: 0; }
table { border-collapse: collapse; }
td, th { vertical-align: top; padding: 0; }
.clear { clear: both; }

/* --- type --- */
.zh { font-family: %(KAI)s; }
.hz { font-family: %(KAI)s; }
.en, .en-s, .en-xs, .en-body, .prompt-en, .gloss, .ety-en, .setting-en, .stem-en { font-family: %(ENB)s; color: #5E5751; }
.en { font-size: 11pt; }
.en-body { font-size: 11pt; line-height: 15pt; color: #2B2622; margin: 2mm 0; }
.en-s { font-size: 10pt; margin-top: .5mm; }
.en-xs { font-size: 9.5pt; }
.pyl { font-family: %(PY)s; font-size: 10pt; color: #5E5751; }
.r12 { font-size: 12pt; } .r13 { font-size: 13pt; } .r14 { font-size: 14pt; } .r16 { font-size: 16pt; }
.r18 { font-size: 18pt; } .r20 { font-size: 20pt; } .r22 { font-size: 22pt; } .r24 { font-size: 24pt; } .r26 { font-size: 26pt; }

/* ruby: inline tables so that the pinyin row sits above each character in print and on screen */
.rp { line-height: 1.12; }
.rp ruby { display: inline-table; text-align: center; vertical-align: baseline; padding: 0 0 .28em; margin: 0 .1em; border-collapse: collapse; border-spacing: 0; text-indent: 0; }
.rp rb { display: table-row-group; font-family: %(KAI)s; }
.rp rt { display: table-header-group; font-family: %(PY)s; color: #5E5751; font-size: 9pt; line-height: 1.15; }
.r20 rt { font-size: 10pt; } .r22 rt, .r24 rt { font-size: 11pt; } .r26 rt { font-size: 12pt; } .r18 rt, .r16 rt, .r14 rt, .r13 rt, .r12 rt { font-size: 9pt; }
.nw { white-space: nowrap; }

/* blanks */
.bl-line { display: inline-block; width: 3em; border-bottom: 1pt solid #2B2622; height: 1em; vertical-align: baseline; }
.bl-paren { white-space: nowrap; }
.bl-gap { display: inline-block; width: 2em; }
.bl-tz { display: inline-block; white-space: nowrap; vertical-align: -0.25em; }

/* 田字格 */
.tz { position: relative; display: inline-block; width: 16mm; height: 16mm; border: .75pt solid var(--ad, #2B2622);
      margin: 0 -.75pt -.75pt 0; vertical-align: top; text-align: center; background: #fff; }
.tz::before { content: ""; position: absolute; left: 0; right: 0; top: 50%%; border-top: .6pt dashed #E7A9A9; }
.tz::after { content: ""; position: absolute; top: 0; bottom: 0; left: 50%%; border-left: .6pt dashed #E7A9A9; }
.tz .g { position: relative; z-index: 2; font-family: %(KAI)s; }
.tz-s { width: 9mm; height: 9mm; }
.tz-big { width: 30mm; height: 30mm; border-width: 1pt; }
.tz-big .g { font-size: 72pt; line-height: 30mm; }
.tz-trace .g { color: #C9C2B8; font-size: 30pt; line-height: 12mm; }
.trace .tz { width: 12mm; height: 12mm; }
.tzrow { margin: 1.5mm 0 1mm; white-space: nowrap; }

/* --- figures and placeholders --- */
.fig { position: relative; display: block; overflow: hidden; page-break-inside: avoid; break-inside: avoid; }
.fig img { display: block; width: 100%%; height: 100%%; object-fit: cover; }
.fig-card img, .fig-icon img { object-fit: contain; }
.fig-avatar { border-radius: 50%%; }
.fig .ph { display: none; }
.fig.no-img .ph, .fig.broken .ph { display: block; }
.fig.broken img { display: none; }
.ph { position: absolute; left: 0; top: 0; right: 0; bottom: 0; background: var(--at, #FBE7E5);
      border: 1pt dashed var(--ad, #8E1B1B); color: var(--ad, #8E1B1B); text-align: center; padding: 2mm;
      font-family: "DejaVu Sans", sans-serif; overflow: hidden;
      background-image: repeating-linear-gradient(45deg, rgba(255,255,255,0) 0, rgba(255,255,255,0) 4mm, rgba(255,255,255,.45) 4mm, rgba(255,255,255,.45) 8mm); }
.fig-avatar .ph { border-radius: 50%%; padding: 5mm 1.5mm 0; }
.ph-glyph { display: block; width: 12mm; height: 12mm; margin: 3mm auto 1.5mm; }
.ph span { display: block; }
.ph-id { font-size: 8pt; font-weight: bold; word-break: break-all; }
.ph-px { font-size: 8pt; }
.ph-brief { font-size: 8pt; font-style: italic; margin-top: 1mm; color: #5E5751; white-space: normal; overflow-wrap: anywhere; }
.ph { white-space: normal; }
.ph-sm .ph-id { font-size: 6pt; margin-top: 2mm; } .ph-sm .ph-px { font-size: 5.5pt; }
.fig-avatar .ph-sm .ph-id, .fig-avatar.ph-sm .ph-id { margin-top: 0; }
.fig-cover .ph, .fig-opener .ph { padding-top: 0; }
.fig-cover .ph { padding-top: 205mm; }
.fig-opener .ph { padding-top: 104mm; }
.fig.scene { margin: 3mm 0 4mm; }
.fig.float-r { float: right; margin: 1mm 0 3mm 5mm; }
.side-r { float: right; width: 85mm; margin: 0 0 3mm 5mm; }
.side-r .fig { margin: 0 0 3mm; }
.pic-row { margin: 0 -5mm 3mm -5mm; white-space: nowrap; }
.pic-row .fig { display: inline-block; margin-right: 3mm; vertical-align: top; }
.pic-row .fig + .fig { margin-right: 0; }
.extp .fig-full-width { margin-left: -8mm; }

/* --- block headers --- */
.block { margin: 0 0 7mm; }
.bh { margin: 2mm 0 3.5mm; break-after: avoid; page-break-after: avoid; border-bottom: 1.2pt solid var(--ac); }
.tab { display: inline-block; background: var(--ac); color: #fff; border-radius: 3mm 3mm 0 0; padding: 0 4mm 0 3mm;
       height: 10mm; font: bold 20pt/10mm %(SONG)s; vertical-align: bottom; }
.tab .ic-h { color: #fff; width: 6mm; height: 6mm; vertical-align: -1mm; margin-right: 2mm; }
.bh-en { display: inline-block; margin-left: 3mm; font: bold 11pt %(ENH)s; font-variant: small-caps; letter-spacing: .04em; color: #5E5751; }
.ic, .ic-h { width: 7mm; height: 7mm; color: var(--ad); vertical-align: middle; }
.ic-s { width: 4mm; height: 4mm; vertical-align: -0.6mm; margin-right: 1mm; }
.ic-b { width: 9mm; height: 9mm; color: var(--ad); float: left; margin: 0 3mm 0 0; }
.ic-big { width: 16mm; height: 16mm; color: var(--ad); }

.box-tint { background: var(--at); border-radius: 3mm; padding: 4mm 5mm; }
.edge { border-left: 2mm solid var(--ac); }
.cream { background: #FBF6EA; border-radius: 2mm; padding: 3mm 4mm; margin: 3mm 0; }
table.split { width: 100%%; }
table.split td { vertical-align: top; }
table.split td.side { width: 87mm; padding-left: 3mm; }
table.split td.side .fig { margin: 0 0 3mm auto; }

/* pills and badges */
.pill { display: inline-block; border-radius: 3mm; padding: .4mm 2.2mm; color: #fff; font: 9pt %(HEI)s; vertical-align: middle; white-space: nowrap; }
.pill .ic-s { color: #fff; }
.pill-listen { background: #1F6F8B; } .pill-write { background: #8A5A2B; }
.badge-ext { display: inline-block; border-radius: 3mm; padding: .4mm 2mm; background: #6B5B95; color: #fff; font: 9pt %(HEI)s; white-space: nowrap; vertical-align: middle; }
.badge-ext .ic-s { color: #fff; }
.tpill { display: inline-block; background: var(--at); color: var(--ad); border-radius: 2.5mm; padding: .3mm 2mm; margin-left: 1.5mm; font: 10pt %(HEI)s; }
.ncirc { display: inline-block; width: 9mm; height: 9mm; line-height: 9mm; border-radius: 4.5mm; background: var(--ac); color: #fff;
         text-align: center; font: 800 12pt/9mm %(ENH)s; margin-right: 2mm; vertical-align: middle; }
.ucirc { display: inline-block; width: 8mm; height: 8mm; line-height: 8mm; border-radius: 4mm; background: var(--ac); color: #fff; text-align: center; font: 800 11pt/8mm %(ENH)s; }
.tick { display: inline-block; width: 5mm; height: 5mm; border: 1pt solid #5E5751; border-radius: 1.2mm; vertical-align: middle; margin: 0 1.5mm; background: #fff; }
.tickc { display: inline-block; width: 5mm; height: 5mm; border: 1pt solid #5E5751; border-radius: 2.5mm; vertical-align: middle; margin-right: 1.5mm; background: #fff; }

/* review */
.rrow { margin: 0 0 2mm; }
.rcirc { display: inline-block; width: 16mm; height: 16mm; border-radius: 8mm; background: #fff; border: 1pt solid var(--ac);
         text-align: center; margin: 0 2mm 2mm 0; vertical-align: top; position: relative; }
.rc-g { display: block; font: 32pt/15mm %(KAI)s; }
.rc-py { display: block; font: 10pt %(PY)s; color: #5E5751; margin-top: 1.5mm; }
.recog .rcirc { margin-bottom: 7mm; }
.rcirc.grid { width: 15mm; height: 15mm; } .rcirc.grid .rc-g { font-size: 28pt; line-height: 14mm; }
.chips { margin: 1mm 0 3mm; }
.chip { display: inline-block; background: #fff; border: .6pt solid var(--ac); border-radius: 2mm; padding: .6mm 2mm; margin: 0 1.5mm 1.5mm 0; text-align: center; font-size: 12pt; vertical-align: top; }
.chip-py { display: block; font: 9pt %(PY)s; color: #5E5751; }
.recycle .chip { font-size: 11pt; }
.say, .find { margin: 2mm 0; }
.say > .pill, .find > .pill { margin-bottom: 1.5mm; }
.bubble { background: #fff; border-radius: 4mm; padding: 2mm 4mm; margin: 0 0 2.5mm; border: .6pt solid var(--ac); }

/* recite */
.rec-l { padding-right: 3mm; }
.rec-title .rt-zh { font: bold 22pt %(SONG)s; color: var(--ad); margin-right: 3mm; }
.rec-title .rt-en { font: 11pt %(ENH)s; color: #5E5751; }
.rec-meta { font: 11pt %(HEI)s; color: #5E5751; margin: 1mm 0 3mm; }
.rec-lines { position: relative; text-align: center; padding: 2mm 0 2mm 4mm; }
.rec-classical { border-left: 1.2pt solid #C8102E; }
.rec-original_rhyme { border-left: 1.2pt dashed #C8102E; }
.rec-seal { position: absolute; top: 0; right: 0; width: 8mm; height: 8mm; opacity: .45; }
.rline { margin: 0 0 1.5mm; white-space: nowrap; }
table.recite tr, table.split tr { break-inside: avoid; page-break-inside: avoid; }
.gloss { font-size: 10pt; font-style: italic; }
ol.steps { list-style: none; padding: 0; margin: 2mm 0; }
ol.steps li { margin: 0 0 2.5mm; position: relative; padding-left: 12mm; min-height: 9.5mm; }
ol.steps li .ncirc { position: absolute; left: 0; top: 0; }
ol.follow li { padding-left: 19mm; }
ol.follow li .ic-s { position: absolute; left: 11mm; top: 2.5mm; width: 5mm; height: 5mm; color: var(--ad); }

/* character cards */
table.cardgrid { width: 100%%; border-collapse: separate; border-spacing: 0 4mm; margin-top: -4mm; }
table.cardgrid td { width: 50%%; padding-right: 2.5mm; }
table.cardgrid td + td { padding-right: 0; padding-left: 2.5mm; }
table.cardgrid tr { page-break-inside: avoid; break-inside: avoid; }
.ccard { border: 1pt solid var(--ac); border-radius: 3mm; padding: 3mm; background: #fff; min-height: 70mm; position: relative; }
.cc-ex .zh { margin-top: .5mm; }
.cc-top { margin-bottom: 1.5mm; }
.cc-py { font: 16pt %(PY)s; color: var(--ad); }
.cc-pills { float: right; }
.anchor-star { color: var(--ac); }
.anchor-star .ic-s { width: 5mm; height: 5mm; color: var(--ac); fill: var(--ac); }
table.cc-main { width: 100%%; }
td.cc-glyph { width: 32mm; }
td.cc-info { padding-left: 1mm; }
.cc-mean { font: bold 11pt %(ENB)s; margin-bottom: 1mm; }
.ety { font: 11pt/1.35 %(KAI)s; margin-top: 1.5mm; }
.ety-lab { display: inline-block; font: 9pt %(HEI)s; color: var(--ad); background: var(--at); border-radius: 2mm; padding: 0 1.5mm; margin-right: 1mm; }
.ety-lab .ic-s { width: 3.4mm; height: 3.4mm; color: var(--ad); }
.ety-en { font-size: 9pt; margin-top: .8mm; }
.strokes { margin: 2mm 0 1.5mm; }
.s-cap { display: block; font: 9pt %(HEI)s; color: #5E5751; margin-bottom: .8mm; }
.s-cap span[lang="en-AU"] { font: italic 9pt %(ENB)s; }
.sbox { display: inline-block; width: 7mm; height: 7mm; border: .6pt dashed #BDB4A7; border-radius: 1mm; margin: 0 .8mm .8mm 0;
        text-align: center; vertical-align: top; background: #fff; }
.sn { display: block; font: bold 9pt/7mm %(ENH)s; color: #A39A8E; }
.cmps { margin: 1mm 0 0; }
.cmp { margin: 0 0 .6mm; font-size: 9pt; line-height: 1.25; }
.cmp-w { font-size: 13pt; }
.cmp-py { font: 9pt %(PY)s; color: var(--ad); }
.cmp-en { font: 9pt %(ENB)s; color: #5E5751; }
.cc-ex { margin: 1.5mm 0; }
.ex-lab { display: inline-block; font: 9pt %(HEI)s; color: var(--ad); background: var(--at); border-radius: 2mm; padding: 0 1.5mm; margin-bottom: .5mm; }
.trace { margin-top: 2mm; white-space: nowrap; }
.ccard.sm { min-height: 0; }
.ccard.sm .tz-big { width: 26mm; height: 26mm; } .ccard.sm .tz-big .g { font-size: 60pt; line-height: 26mm; }
.ccard.sm td.cc-glyph { width: 28mm; }
.recog { border: 1pt dashed var(--ac); border-radius: 3mm; padding: 3mm; background: #fff; }
.recog-h { font: bold 14pt %(SONG)s; color: var(--ad); margin-bottom: 2mm; }

/* vocabulary */
table.vocab { width: 100%%; }
table.vocab tr:nth-child(odd) { background: var(--at); }
table.vocab td { padding: 1mm 2mm; vertical-align: middle; }
table.vocab tr { break-inside: avoid; page-break-inside: avoid; }
.vpic { margin: 0 0 3mm; }
.vpic .fig { margin: 0 auto; }
td.vw { font: 18pt %(KAI)s; width: 34mm; white-space: nowrap; }
td.vp { font: 11pt %(PY)s; width: 38mm; }
td.ve { font: 10pt %(ENB)s; }
td.vb { width: 15mm; text-align: right; }
tr.must td.vw { font-weight: bold; }
tr.tierL td { color: #5E5751; }
.vstar { color: var(--ac); fill: var(--ac); }
.vnote { font-size: 9pt; color: #5E5751; }
.cardstrip { margin: 0 0 4mm; }
.pcard { display: inline-block; width: 38mm; margin: 0 3.5mm 3mm 0; vertical-align: top; text-align: center; }
.pc-w { font: 18pt %(KAI)s; margin-top: 1mm; }
.pc-py { font: 10pt %(PY)s; color: #5E5751; }

/* text */
.t-title { font: bold 24pt %(SONG)s; color: var(--ad); margin: 1mm 0 1mm; }
.setting-zh { color: #5E5751; margin: 1mm 0 0; }
.setting-en { font-size: 10pt; font-style: italic; margin: .5mm 0 4mm; }
table.dialogue { width: 100%%; border-collapse: separate; border-spacing: 0 2.5mm; }
table.dialogue tr { page-break-inside: avoid; break-inside: avoid; }
td.spk { width: 30mm; text-align: center; padding-right: 3mm; }
td.spk .fig { margin: 0 auto; }
.spk-zh { font: bold 14pt %(SONG)s; margin-top: 1mm; }
.spk-py { font: 9pt %(PY)s; color: #5E5751; }
.av-none { display: inline-block; width: 24mm; height: 24mm; border-radius: 12mm; background: var(--at); font: 30pt/24mm %(KAI)s; }
.tb { border-radius: 5mm; padding: 3mm 5mm 1.5mm; }
.para { text-indent: 2em; margin: 0 0 4mm; }
.rp ruby { text-indent: 0; }
.after { background: var(--at); border-radius: 3mm; padding: 3mm 5mm; margin: 3mm 0; page-break-inside: avoid; }
.after-h { font: bold 14pt %(SONG)s; color: var(--ad); }
.after ol { margin: 1mm 0 0 5mm; padding: 0; }
.after li { margin: 0 0 2mm; }
.after li .pill { float: right; }

/* culture */
table.terms { width: 100%%; margin: 3mm 0 2mm; background: #fff; border-radius: 2mm; }
table.terms td { padding: 1mm 2mm; border-bottom: .5pt solid #D9D2C7; }
td.g-zh { font-size: 14pt; white-space: nowrap; } td.g-py { font: 10pt %(PY)s; color: #5E5751; white-space: nowrap; } td.g-en { font-size: 10pt; }
.glossed { margin-top: 2mm; }
.gl { font-size: 9pt; color: #5E5751; }

/* exercises */
.ex { margin: 0 0 6mm; page-break-inside: avoid; break-inside: avoid; }
.kind-write_sentence, .kind-write_paragraph, .kind-reorder, .kind-read_answer,
.kind-fill_blank { page-break-inside: auto; break-inside: auto; }
.ex-main > .prompt, .ex-main > .prompt-en { break-after: avoid; page-break-after: avoid; }
.ex-head { overflow: hidden; margin-bottom: 1mm; break-after: avoid; page-break-after: avoid; }
.ex-head > .pill { float: right; margin-top: 2mm; }
.ex-label { font: bold 13pt %(SONG)s; color: var(--ad); margin-left: 2mm; vertical-align: middle; }
.follows { display: inline-block; font: 9pt %(HEI)s; color: var(--ad); border: .6pt solid var(--ac); border-radius: 2.5mm; padding: .2mm 2mm; margin-left: 2mm; vertical-align: middle; }
.follows .ic-s { color: var(--ad); }
.ex-head .badge-ext { margin-left: 1mm; }
.ex-main { margin-left: 10mm; }
.ex-main > .fig-full-width { margin-left: -10mm; }   /* a full-width picture in an item keeps to the text block */
.prompt { margin: 0 0 .5mm; }
.prompt-en { font-size: 10pt; font-style: italic; margin-bottom: 2.5mm; }
.tiles { margin: 1mm 0 2mm; }
.tile { display: inline-block; min-width: 26mm; text-align: center; border: .8pt solid var(--ac); border-radius: 2.5mm; padding: 1.5mm 2mm;
        margin: 0 3mm 3mm 0; background: #fff; vertical-align: top; }
.tile-zh { font: 18pt %(KAI)s; }
.tile-py { display: block; font: 10pt %(PY)s; color: #5E5751; }
.sw { display: block; width: 5mm; height: 5mm; border-radius: 2.5mm; border: .6pt solid #5E5751; margin: 0 auto 1mm; }
.ctile { font: 22pt %(KAI)s; min-width: 16mm; }
.ochips { margin: 2mm 0; }
.ochip { display: inline-block; text-align: center; margin: 0 6mm 2mm 0; vertical-align: top; }
.ochip .fig { margin: 0 auto 1.5mm; }
.oc-row { white-space: nowrap; }
.q { margin: 1mm 0 2mm; }
table.match { margin: 1mm 0 2mm; }
table.match td { padding: 1.4mm 0; vertical-align: middle; }
td.ml { font: 18pt %(KAI)s; width: 30mm; }
td.md { width: 6mm; } td.mgap { width: 45mm; }
.dot { display: inline-block; width: 2.6mm; height: 2.6mm; border-radius: 1.3mm; background: var(--ad); }
td.mr { font: 11pt %(ENB)s; padding-left: 2mm; }
ol.stems { list-style: none; margin: 0; padding: 0; }
ol.stems > li { margin: 0 0 2.5mm; position: relative; padding-left: 7mm; clear: both; overflow: hidden; page-break-inside: avoid; break-inside: avoid; }
.sn-n { position: absolute; left: 0; top: 4.3mm; font: bold 11pt %(ENH)s; color: var(--ad); }
.rtiles { margin: 1mm 0; }
.rtile { display: inline-block; border: 1pt dashed var(--ac); border-radius: 2mm; padding: 1mm 3mm; margin: 0 2mm 1mm 0; font: 18pt %(KAI)s; background: #fff; }
.stem-py { font-size: 13pt; margin: 2mm 0 0; color: #2B2622; }
.stem-en { font-size: 12pt; color: #2B2622; padding-top: 1mm; }
.say-ic { float: left; width: 6mm; height: 6mm; margin: 3.5mm 2mm 0 0; color: var(--ad); }
.scaffold .zh { color: #5E5751; margin: 0 0 1.5mm; }
.drawbox { border: 1.2pt dashed var(--ac); border-radius: 4mm; height: 70mm; padding: 3mm 4mm; margin: 1mm 0 2mm; }
.drawbox .zh { color: #5E5751; }
.ask { overflow: hidden; }
.ask .bubble { margin-left: 12mm; }
.script { background: #fff; border: .8pt solid var(--ac); border-radius: 3mm; padding: 3mm 4mm; overflow: hidden; }
.script .zh { margin-left: 12mm; margin-bottom: 1mm; }
.script.empty { min-height: 14mm; }
ol.tf li .zh { display: inline-block; }
.tfbox { float: right; margin-top: 4mm; font: 14pt %(KAI)s; white-space: nowrap; }

/* activity */
.act-band { background: var(--ac); color: #fff; border-radius: 3mm 3mm 0 0; margin: -4mm -5mm 3mm; padding: 2mm 5mm; }
.act-zh { font: bold 20pt %(SONG)s; margin-right: 3mm; } .act-en { font: bold 11pt %(ENH)s; }
.minimum { break-inside: avoid; page-break-inside: avoid; border: 1.2pt solid #C9A227; border-radius: 3mm; background: #FFF9E8; padding: 2mm 4mm; margin-top: 2mm; overflow: hidden; }
.minimum .ic-h { float: left; color: #8A6D0B; margin: 1mm 3mm 0 0; }
.minimum > div { margin-left: 10mm; }

/* speaking */
table.speakcard { width: 100%%; background: var(--at); border-radius: 4mm; table-layout: fixed; }
table.speakcard td { padding: 4mm; vertical-align: top; }
table.speakcard tr { break-inside: avoid; page-break-inside: avoid; }
table.speakcard td.spk { width: 32mm; }
.sc-head { margin-bottom: 1mm; } .sc-head .pill { margin-left: 2mm; }

/* i can */
ul.ican { list-style: none; margin: 0; padding: 0; }
ul.ican li { margin: 0 0 2.5mm; overflow: hidden; page-break-inside: avoid; }
ul.ican li > .tick { float: left; width: 6mm; height: 6mm; margin: 4mm 3mm 0 0; }
ul.ican li > div { margin-left: 10mm; }
.closing { border-top: .6pt solid #D9D2C7; padding-top: 2mm; margin-top: 2mm; }

/* take home */
table.home { width: 100%%; border: .8pt solid #D9D2C7; table-layout: fixed; }
table.home th { text-align: left; padding: 2mm 3mm; font: bold 10pt %(ENH)s; width: 50%%; }
table.home th .pill, table.home th .badge-ext { margin-right: 1.5mm; }
th.th-l { background: #E5F0F4; } th.th-w { background: #F3EBE3; }
table.home td { padding: 2.5mm 3mm; border-top: .6pt solid #D9D2C7; width: 50%%; position: relative; }
table.home td + td { border-left: .6pt solid #D9D2C7; }
table.home tr { page-break-inside: avoid; break-inside: avoid; }
.day { position: relative; width: 9mm; height: 9mm; float: left; margin: 0 2mm 1mm 0; color: #C9A227; }
.ic-sun { width: 9mm; height: 9mm; color: #C9A227; }
.day-n { position: absolute; left: 0; top: 0; width: 9mm; text-align: center; font: 800 10pt/9mm %(ENH)s; color: #2B2622; }
.th-tick { text-align: right; }
tr.did td { background: #FBF6EA; }
.did-d { display: inline-block; margin-right: 2mm; font: 9pt %(ENH)s; }

/* extension */
.extp { border-left: 3mm solid #6B5B95; background: #F1EEF6; border-radius: 0 3mm 3mm 0; padding: 4mm 5mm; }
.extp .ccard { border-color: #6B5B95; }
.radcorner { background: #fff; border-radius: 3mm; padding: 3mm; margin: 2mm 0 4mm; page-break-inside: avoid; }
td.rc-spot { width: 43mm; } td.rc-rad { width: 26mm; text-align: center; vertical-align: middle; }
.radc { display: inline-block; width: 22mm; height: 22mm; border-radius: 11mm; background: var(--ac); color: #fff; font: 56pt/22mm %(KAI)s; text-align: center; }
.radc.top > span { position: relative; top: .3em; }
.fam { margin-top: 2mm; }
.fchip { display: inline-block; text-align: center; border: .6pt solid var(--ac); border-radius: 2mm; padding: 1mm 2mm; margin: 0 2mm 1mm 0; background: #fff; vertical-align: top; }
.fc-g { display: block; font-size: 20pt; } .fc-py { display: block; font: 9pt %(PY)s; color: #5E5751; } .fc-en { display: block; font: 9pt %(ENB)s; color: #5E5751; }
.ext-reading { margin: 2mm 0 4mm; }
.er-h { font: bold 16pt %(SONG)s; color: #4E4170; margin: 0 0 2mm; }
.er-h, .t-title, .rec-title, .act-band { break-after: avoid; page-break-after: avoid; }
.setting-zh, .setting-en { break-after: avoid; page-break-after: avoid; }
.review .find { break-inside: avoid; page-break-inside: avoid; }
.er-h .ic-h { color: #4E4170; }
/* a header kept with the start of its block: an inline-block cannot split across pages in WeasyPrint */
.keep { display: inline-block; width: 100%%; vertical-align: top; }
.c-top { border-radius: 3mm 3mm 0 0; padding-bottom: 2mm; }
.c-rest { border-radius: 0 0 3mm 3mm; padding-top: 1mm; }
.wtask { background: #fff; border-radius: 3mm; padding: 3mm 4mm; page-break-inside: avoid; }

/* opener */
.opener { page-break-before: left; break-before: left; }
.op-art { margin: -3mm -3mm 0 -3mm; }
.op-band { padding: 6mm 20mm 0 15mm; height: 40mm; }
.op-num { float: left; width: 30mm; height: 30mm; border-radius: 15mm; background: var(--ac); color: #fff; text-align: center;
          font: 900 21pt/30mm %(SONG)s; margin-right: 6mm; }
.op-zh { font: 900 44pt/1.15 %(SONG)s; color: var(--ad); }
.op-en { font: 800 20pt %(ENH)s; }
.op-strip { padding: 2mm 20mm 0 15mm; }
.op-row { margin: 0 0 3mm; }
.op-row .ic-h { margin-right: 3mm; }
.op-chip { display: inline-block; width: 13mm; height: 13mm; line-height: 13mm; text-align: center; border-radius: 2.5mm; background: var(--at);
           border: .8pt solid var(--ac); font: 24pt/13mm %(KAI)s; margin-right: 2mm; vertical-align: middle; }
.op-chip.sm { width: 8mm; height: 8mm; font-size: 14pt; line-height: 8mm; margin: 0 1mm 1mm 0; border-radius: 1.5mm; }
.op-t { font: bold 16pt %(SONG)s; margin-right: 3mm; vertical-align: middle; } .op-te { font: 11pt %(ENH)s; color: #5E5751; vertical-align: middle; }

/* front matter */
.cover { page: cover; position: relative; height: 296mm; }
.cover-art { position: absolute; left: -3mm; top: -3mm; }
.cover-title { position: absolute; left: 0; right: 0; top: 28mm; text-align: center; }
.ct-zh { font: 900 60pt/1.1 %(SONG)s; color: #C8102E; }
.ct-py { font: 16pt %(PY)s; color: #2B2622; }
.ct-book { font: bold 28pt %(SONG)s; margin-top: 4mm; }
.ct-en { font: 800 18pt %(ENH)s; color: #5E5751; }
.cover-foot { position: absolute; left: 0; right: 0; bottom: 0; height: 16mm; line-height: 16mm; background: #fff; text-align: center; font: 800 14pt/16mm %(ENH)s; }
.fm { page: front; page-break-before: always; break-before: page; }
.titlepage { text-align: center; padding-top: 60mm; }
.tp-title .ct-zh { color: #2B2622; }
.tp-seal { width: 16mm; height: 16mm; margin: 14mm auto 4mm; display: block; }
.tp-school { font: 800 14pt %(ENH)s; }
.fm-h { border-bottom: 1.2pt solid var(--ac); margin: 0 0 5mm; padding-bottom: 1.5mm; break-after: avoid; string-set: backhead content(); }
.fm-zh { font: bold 26pt %(SONG)s; color: var(--ad); margin-right: 4mm; }
.fm-en { font: 800 14pt %(ENH)s; color: #5E5751; }
.mnames { margin: 0; }
.mname { display: inline-block; width: 25%%; text-align: center; font: bold 20pt %(KAI)s; }
.mn-py { display: block; font: 11pt %(PY)s; color: #5E5751; font-weight: normal; }
table.conv-t { width: 100%%; }
table.conv-t td { padding: 2.5mm 2mm; border-bottom: .5pt solid #D9D2C7; vertical-align: top; }
td.cv-ic { width: 10mm; } td.cv-zh { width: 34mm; } td.cv-py { width: 26mm; font: 11pt %(PY)s; color: #5E5751; padding-top: 4mm; } td.cv-en { font-size: 10.5pt; }
.tones { margin: 5mm 0 0; text-align: center; }
.tone { display: inline-block; width: 40mm; vertical-align: top; text-align: center; margin: 0 1mm 4mm; }
.tone .fig { margin: 0 auto; }
.tone-mark { position: relative; z-index: 3; font: 28pt/1.3 %(PY)s; margin-top: 3mm; }
.tone-mark.drawn { height: 10mm; margin: 3mm 0 1mm; }
.tm-svg { display: block; width: 20mm; height: 10mm; margin: 0 auto; }
.tm-t { position: absolute; left: 0; top: 0; width: 1px; height: 1px; overflow: hidden; color: transparent; font-size: 1pt; } .tone-ex { font: 28pt %(PY)s; line-height: 1.1; } .tone-en { font: bold 11pt %(ENB)s; } .tone-sh { font: 9pt %(ENB)s; color: #5E5751; }
.tones.neutral .tone { width: 80mm; }
.tone-ic { height: 38mm; padding-top: 10mm; }
.igrid { margin-top: 4mm; }
.icell { display: inline-block; width: 16mm; height: 20mm; border: .6pt solid var(--ac); margin: 0 -.6pt -.6pt 0; text-align: center; vertical-align: top; background: #fff; }
.ic-g { display: block; font: 22pt/12mm %(KAI)s; } .ic-py { display: block; font: 9pt %(PY)s; color: #5E5751; }
table.toc { width: 100%%; }
table.toc td { padding: 3mm 2mm; border-bottom: .5pt solid #D9D2C7; vertical-align: top; }
td.ct-n { width: 12mm; } td.ct-t { width: 42mm; } .ct-tz { font: bold 16pt %(SONG)s; color: var(--ad); } .ct-te { font: 10pt %(ENH)s; }
td.ct-x { font: 12pt %(KAI)s; width: 62mm; } td.ct-c { }

/* back matter */
.back { page: back; page-break-before: always; break-before: page; }
.back > .fig { margin: 0 0 4mm; }
table.ridx, table.recall { width: 100%%; margin-top: 2mm; }
table.ridx td, table.recall td { padding: 2mm 1.5mm; border-bottom: .5pt solid #D9D2C7; vertical-align: middle; }
.ri-zh { font: 16pt %(KAI)s; }
.cr-t { font: 14pt %(KAI)s; width: 28mm; }
.rchip { display: inline-block; font-size: 16pt; margin: 0 1.5mm 1mm 0; white-space: nowrap; }
.rchip .tick { width: 4mm; height: 4mm; margin: 0 .8mm 0 0; }
.rchip.ext { color: #4E4170; }
.vr-unit { margin: 0 0 2mm; page-break-inside: avoid; }
.vr-h { font: bold 13pt %(SONG)s; margin-bottom: 1mm; }
.vr-h .ucirc { margin-right: 2mm; }
h2.apx-h { font: bold 16pt %(SONG)s; color: var(--ad); margin: 5mm 0 2mm; break-after: avoid; page-break-after: avoid; }
.en-h { font: 800 11pt %(ENH)s; color: #5E5751; }
table.apx { width: 100%%; font-size: 10pt; }
table.apx th { text-align: left; font: bold 9pt %(HEI)s; color: #5E5751; border-bottom: .8pt solid var(--ac); padding: 1mm 1.5mm; }
table.apx td { padding: .8mm 1.5mm; border-bottom: .4pt solid #E6E0D6; vertical-align: middle; }
table.apx tr { page-break-inside: avoid; }
.apx-zh { font-size: 13pt; }
.apx-rc { display: inline-block; text-align: center; margin-right: 2.5mm; }
.apx-py { display: block; font: 9pt %(PY)s; color: #5E5751; }

/* screen only */
.screen-note { display: none; }
@media screen {
  html { background: #FFFDF7; }
  body { max-width: 200mm; margin: 0 auto; padding: 8mm 6mm 30mm; }
  .screen-note { display: block; font: 10pt "DejaVu Sans", sans-serif; background: #fff; border: 1pt solid #D9D2C7; border-radius: 2mm; padding: 3mm 4mm; margin-bottom: 8mm; }
  .opener, .fm, .back, .unit { margin-top: 18mm; }
  .cover { height: auto; min-height: 303mm; }
  .fig.scene, .op-art .fig, .cover-art .fig { max-width: 100%%; }
}
@media print { .unit { page-break-before: auto; } }
""" % dict(KAI=KAI, SONG=SONG, HEI=HEI, PY=PY, ENB=ENB, ENH=ENH)

UNIT_PAGE_CSS = '\n'.join(f'.opener.u{n} {{ page: u{n}o; }} .unit.u{n} {{ page: u{n}; }}' for n in range(1, 9))


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------
def build_html():
    PLACED.clear()
    body = [front_matter()]
    for u in BD['units']:
        body.append(render_unit(u))
    bm = BD.get('back_matter') or {}
    body.append(back_review(bm.get('review') or {}))
    body.append(appendix(bm.get('appendix') or {}))
    present = [i for i in IMAGES if image_ok(os.path.join(IMG_DIR, i + '.png'))]
    note = (f'<div class="screen-note">CFCS 中文课本 第一册 · design render, student edition. '
            f'Pictures: {len(present)} of {len(IMAGES)} in place; the rest are labelled placeholders '
            f'(id · pixel size · brief). Drop <code>images/&lt;id&gt;.png</code> in and re-run '
            f'<code>render_design.py</code>.</div>')
    title = f'{D.get("series_title_zh", "")} 第一册 · Book 1 {BD.get("band_name_en", "")} (design render)'
    return ('<!DOCTYPE html>\n<html lang="zh-Hans"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(title)}</title><style>{CSS}\n{page_css()}\n{UNIT_PAGE_CSS}</style></head>'
            f'<body>{note}\n' + '\n'.join(body) + '\n</body></html>\n')


def status():
    present, missing = [], []
    for i, e in IMAGES.items():
        (present if image_ok(os.path.join(IMG_DIR, i + '.png')) else missing).append(e)
    print(f'Book 1 images: {len(present)} present, {len(missing)} missing, {len(IMAGES)} in the manifest '
          f'(+{len(MAN.get("reference_sheets", []))} reference sheets, not printed)')
    print('\nPRESENT')
    for e in present:
        print(f'  {e["id"]:36s} {e["placement"]:10s} {e["size"]}')
    print('\nMISSING')
    for e in missing:
        print(f'  {e["id"]:36s} {e["placement"]:10s} {e["size"]}  {brief(e)}')
    refs = MAN.get('reference_sheets', [])
    if refs:
        print('\nREFERENCE SHEETS (images/reference/, not printed)')
        for r in refs:
            p = os.path.join(BOOK, r.get('file', ''))
            print(f'  {r["id"]:36s} {"present" if os.path.isfile(p) else "missing"}')


def main(argv):
    if '--status' in argv:
        status()
        return 0
    html = build_html()
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)
    unplaced = [i for i in IMAGES if not PLACED[i]]
    print(f'wrote {os.path.relpath(OUT_HTML, TB)}  ({len(html):,} bytes)')
    print(f'images placed: {sum(1 for i in IMAGES if PLACED[i])} of {len(IMAGES)} ids '
          f'({sum(PLACED.values())} placements); unplaced: {", ".join(unplaced) if unplaced else "none"}')
    if '--html-only' in argv:
        return 0
    import logging
    from weasyprint import HTML
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    logging.getLogger('fontTools').setLevel(logging.ERROR)
    doc = HTML(string=html, base_url=BOOK + os.sep).render()
    doc.write_pdf(OUT_PDF)
    print(f'wrote {os.path.relpath(OUT_PDF, TB)}  ({len(doc.pages)} pages)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
