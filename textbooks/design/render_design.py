#!/usr/bin/env python3
"""CFCS 中文课本 design render (series design system v2.1, layout round 3): student edition, A4.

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

Layout round 3 (DESIGN_SYSTEM §0a, §4.2): measure() lays out cards, narrow items and boxes once; the fill
planner (fill_plan) lays every unit out and makes in-order changes until no unit page ends more than
30 mm short; its decisions go to bookN/layout_plan.json, which --html-only reads.
"""
import collections
import colorsys
import functools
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
from page_readings import COMPONENTS        # noqa: E402
import page_ruby                            # noqa: E402
from page_ruby import PageRuby, corner_name, covered, join, pinyin_line, radical_name, words      # noqa: E402

page_ruby.NAMES.add('中文')          # Zhōngwén, as the books' own lines write it

NBSP = '\u00a0'


def esc(s):
    return _html.escape(str(s if s is not None else ''), quote=True)


# --------------------------------------------------------------------------
# Series furniture: band colours (DESIGN_SYSTEM §2) and covers (§6.2)
# --------------------------------------------------------------------------
BANDS = {
    1: dict(book_zh='第一册', book_en='Book 1', pigment='朱', pig_py='zhū', pig_en='Cinnabar',
            title=[('启', 'qǐ'), ('蒙', 'méng')], subtitle='Band 1 · Foundation', years='Prep – Year 2',
            align=[],   # run 4: no curriculum wording in the student book (John, 20 Dec 2026)
            ac='#C0432B', ad='#82210E', at='#FFEBE3', at2='#FFD5C5', ar='#E9BFB5'),
    2: dict(book_zh='第二册', book_en='Book 2', pigment='青', pig_py='qīng', pig_en='Celadon',
            title=[('初', 'chū'), ('级', 'jí')], subtitle='Band 2 · Elementary', years='Year 3 – 4',
            align=[],   # run 4: no curriculum wording in the student book (John, 20 Dec 2026)
            ac='#217969', ad='#045248', at='#E1F5F0', at2='#C1EAE0', ar='#B7D1C9'),
    3: dict(book_zh='第三册', book_en='Book 3', pigment='靛', pig_py='diàn', pig_en='Indigo',
            title=[('中', 'zhōng'), ('级', 'jí')], subtitle='Band 3 · Intermediate', years='Year 5 – 6',
            align=[],   # run 4: no curriculum wording in the student book (John, 20 Dec 2026)
            ac='#2D62AF', ad='#183E7D', at='#E6F1FF', at2='#CCE1FF', ar='#BAC9DF'),
    4: dict(book_zh='第四册', book_en='Book 4', pigment='黛', pig_py='dài', pig_en='Aubergine',
            title=[('高', 'gāo'), ('级', 'jí')], subtitle='Band 4 · Senior', years='Year 9 – 10',
            align=[],   # run 4: no curriculum wording in the student book (John, 20 Dec 2026)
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
            op_circ=20, op_h=120, chip=9, chip_pt=18, trace_n=(2, 4), trace_box=12, card_pad=1.7, min_pt=8,
            narrow_stem=15, two_max=14, review_circ=10.5, review_g=20, text_lh=2.15, lh=1.5),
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
    'i_can': ('这一课我会', 'What I Can Do Now', 'tickbox'),     # tick box, not the star (layout review 3, L9)
    'self_check': ('升阶自查', 'Ready to Move Up?', 'tickbox'),
    'take_home': ('带回家', 'Take Home', 'house'),
    'extension': ('拓展', 'Going Further', 'stair'),
    'unit_test': ('闯关小挑战', 'Mini Challenge', 'pencil'),
}
CN_NUM = '零一二三四五六七八九十'
SWATCH = {'红色': '#D62828', '黄色': '#F2C300', '蓝色': '#1F5FBF', '绿色': '#2E9B47', '白色': '#FFFFFF', '黑色': '#1A1A1A',
          '红': '#D62828', '黄': '#F2C300', '蓝': '#1F5FBF', '绿': '#2E9B47', '白': '#FFFFFF', '黑': '#1A1A1A'}
CONV_ICON = {'写一写': 'tian', '认一认': 'eye', '诵读': 'seal', '拓展': 'stair', '带回家': 'house', '这一课我会': 'tickbox'}
MEET_NAMES = ['明明', '小红', '文文', '王老师']          # names only, from the 课文 speakers
TOTAL_LABEL = {
    'core_W': ('会写的字（核心）', 'Characters to write (core)'),
    'extension_W': ('会写的字（拓展）', 'Characters to write (extension)'),
    'band_W_total': ('会写的字（一共）', 'Characters to write (total)'),
    'recognise_R': ('会认的字', 'Characters to recognise'),
    'vocabulary_rows': ('词语', 'Words'),
    'distinct_W_cumulative_end_of_band': ('学完这一本，会写的字', 'Characters you can write by the end of the book'),
}
TOP_RADICALS = '艹⺮宀亠冖'   # radicals that sit high in the em box: kept at natural top position (no downward shift)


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
    G['CARD_PY'] = {c['character']: c['pinyin'] for u in G['BD']['units'] for b in u['blocks']
                    for c in (b.get('cards') or []) + (b.get('recognise_cards') or []) if c.get('pinyin')}
    G['NAME_PY'] = _names()
    G['WORDS'] = _book_words()
    G['PR'] = PageRuby(book)
    r5.CURRENT_BAND[0] = book
    r5.CURRENT_UNIT[0] = 0
    PLACED.clear()
    KAI_SIZES.clear()
    G['PARTS'] = json.load(open(os.path.join(HERE, 'strokes', 'parts.json'), encoding='utf-8'))['parts']
    G['MISSING_STROKES'] = set()


def S(k):
    return G['S'][k]


def plan(key, default=0):
    """A layout decision from the fill planner (bookN/layout_plan.json; see fill_plan())."""
    return G.get('PLAN', {}).get(key, default)


def unit_now():
    """The unit the page being set belongs to: 0 front matter, 9 back matter (page_ruby.PageRuby)."""
    return r5.CURRENT_UNIT[0]


def need(text):
    """The readings this text must carry at this unit, one a character (page_ruby.py; Books 1-2 only: the print
    design of Books 3-4 has no per-character readings yet)."""
    return G['PR'].need(text, unit_now()) if S('ruby') else [None] * len(text or '')


# The pinyin of the page furniture, in words (anything else is read by page_ruby.pinyin_line)
FURN_PY = {'听说': 'tīngshuō', '读写': 'dúxiě', '拓展': 'tuòzhǎn', '部首': 'bùshǒu', '组词': 'zǔcí', '例句': 'lìjù',
           '核心句型': 'héxīn jùxíng', '拓展阅读': 'tuòzhǎn yuèdú', '拓展写作': 'tuòzhǎn xiězuò', '读后': 'dú hòu',
           '写一写 · 认一认': 'xiě yi xiě · rèn yi rèn', '带回家': 'dài huí jiā', '画': 'huà', '课': 'kè', '字': 'zì', '词': 'cí',
           '目录': 'mùlù', '附录': 'fùlù', '词语索引': 'cíyǔ suǒyǐn', '同族字': 'tóngzú zì', '篇名': 'piānmíng',
           '会写的字（核心）': 'huì xiě de zì (héxīn)', '会写的字（拓展）': 'huì xiě de zì (tuòzhǎn)', '会认的字': 'huì rèn de zì',
           '怎么用这本书': 'zěnme yòng zhè běn shū', '亲爱的同学': "qīn'ài de tóngxué", '认识一下': 'rènshi yíxià',
           '必写字': 'bì xiě zì', '会认字': 'huì rèn zì', '拓展字': 'tuòzhǎn zì', '拓展写': 'tuòzhǎn xiě', '自己写': 'zìjǐ xiě',
           '闯关小挑战': 'chuǎngguān xiǎo tiǎozhàn', '例子': 'lìzi', '名字': 'míngzi', '中文课本': 'Zhōngwén kèběn', '第一册': 'dì-yī cè', '第二册': 'dì-èr cè', '启蒙': 'qǐméng', '初级': 'chūjí'}


PYDONE = ' data-py="1"'      # Chinese whose own pinyin is printed with it (page_ruby.annotate takes the mark off)


def furn_py(z, cls='fpy'):
    """The pinyin printed straight after a heading or label while it holds a character not yet taught."""
    if not any(need(z)):
        return ''
    return f' <span class="{cls}" lang="zh-Latn-pinyin">{esc(FURN_PY.get(z) or pinyin_line(z))}</span>'


def furn(z, cls='fpy'):
    """A heading or label with its pinyin after it."""
    py = furn_py(z, cls)
    return f'<span lang="zh-Hans"{PYDONE if py else ""}>{esc(z)}</span>' + py


def tag2(z):
    """A small tag (skill tag, 拓展): the pinyin over the characters, so the tag stays narrow."""
    if not any(need(z)):
        return esc(z)
    return (f'<span class="rw rw-tag"><span class="rt" lang="zh-Latn-pinyin">{esc(FURN_PY.get(z) or pinyin_line(z))}</span>'
            f'<span class="rb">{esc(z)}</span></span>')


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
    # version 2 of the B1U4 trial: parts of the body for the picture match, and the tab icon of 练习 and 闯关小挑战
    # which prints no pencil
    'mouth': '<path d="M2.5 11.5c3-3.6 6-4.6 7.6-3.9L12 8.4l1.9-.8c1.6-.7 4.6.3 7.6 3.9-2.6 4.6-6 6.6-9.5 6.6s-6.9-2-9.5-6.6z"/><path d="M2.5 11.5c5 1.5 14 1.5 19 0"/>',
    'hand': '<path d="M7.2 13.5V6.2a1.3 1.3 0 0 1 2.6 0V11M9.8 11V4a1.3 1.3 0 0 1 2.6 0v7M12.4 11V4.8a1.3 1.3 0 0 1 2.6 0V11.5M15 11.5V7.2a1.3 1.3 0 0 1 2.6 0V15c0 3.9-2.4 6.5-5.8 6.5-2.7 0-4.3-1.2-5.6-3.5l-2.7-4.7c-.9-1.7 1.2-2.7 2.2-1.4z"/>',
    'foot': '<path d="M8.3 2.5v9.3c0 1.7-2.6 3.4-2.6 5.9 0 2 1.3 3.3 3.3 3.3h9.6c1.8 0 2.9-1.1 2.9-2.4 0-1.5-1.2-2.1-2.7-2.4-2.9-.7-4.3-2.2-4.3-4.7v-9z"/><path d="M18.9 16.4v1.7M16.5 15.4v1.7"/>',
    'list': '<path d="M9.5 6h11M9.5 12h11M9.5 18h11"/><path d="M4.5 6h.1M4.5 12h.1M4.5 18h.1" stroke-width="3"/>',
    'tian': '<rect x="3.5" y="3.5" width="17" height="17" rx="1.5"/><path d="M12 3.5v17M3.5 12h17" stroke-dasharray="2 1.6"/>',
    'eye': '<path d="M2 12s3.8-6.5 10-6.5S22 12 22 12s-3.8 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'stair': '<path d="M3.5 20h5v-5h5v-5h5V5h2"/>',
    # groups of dots (count and match) and of people (a family's size): Book 1, Units 2 and 3
    **{f'dots{n}': ''.join(f'<circle cx="{3.4 + 4.3 * (k % 5)}" cy="{(12 if n <= 5 else 8.5) + 7 * (k // 5)}" r="1.75" fill="currentColor" stroke="none"/>' for k in range(n)) for n in range(1, 11)},
    **{f'ppl{n}': ''.join(f'<circle cx="{12 - 2.6 * (n - 1) + 5.2 * k:.1f}" cy="8" r="2"/><path d="M{12 - 2.6 * (n - 1) + 5.2 * k - 2.2:.1f} 18v-3.6a2.2 2.2 0 0 1 4.4 0V18"/>' for k in range(n)) for n in range(2, 6)},
    'house': '<path d="M3 11.5L12 4l9 7.5"/><path d="M5.5 9.8V20h13V9.8"/><path d="M10 20v-5.5h4V20"/>',
    'star': '<path d="M12 3.2l2.6 5.6 6.1.7-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6-4.5-4.2 6.1-.7z"/>',
    # 这一课我会 (layout review 3, L9): a tick box like the boxes of its own statements; the star means
    # must-know words only
    'tickbox': '<rect x="3.5" y="3.5" width="17" height="17" rx="2.5"/><path d="M7.5 12.3l3.2 3.2 6-6.5"/>',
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
    'anchor': ('<circle cx="12" cy="4.6" r="2"/><path d="M12 6.6V21M8.2 10.2h7.6"/>'
               '<path d="M4.6 13.6c0 4.2 3.3 7.4 7.4 7.4s7.4-3.2 7.4-7.4"/><path d="M2.8 15.4l1.8-1.8 1.8 1.8M17.6 15.4l1.8-1.8 1.8 1.8"/>'),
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


def _oklab(rgb):
    r, g, b = ((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in rgb)
    l, m, s = ((x if x > 0 else 0) ** (1 / 3) for x in (.4122214708 * r + .5363325363 * g + .0514459929 * b,
                                                       .2119034982 * r + .6806995451 * g + .1073969566 * b, .0883024619 * r + .2817188376 * g + .6299787005 * b))
    return (.2104542553 * l + .793617785 * m - .0040720468 * s, 1.9779984951 * l - 2.428592205 * m + .4505937099 * s,
            .0259040371 * l + .7827717662 * m - .808675766 * s)


PART_GAP = 3.5          # a step of colour between two parts of a character, in steps between two strokes


def rainbow(at):
    """The colours at the places `at` (0-1) of the rainbow of stroke_palette, its length measured as the eye sees it: equal
    steps of hue gave four or five greens that look the same."""
    if 'EVEN' not in G:
        curve = [colorsys.hls_to_rgb((8 + t * 282 / 600) / 360, 0.44, 0.74) for t in range(601)]
        lab, d = [_oklab(c) for c in curve], [0.0]
        for a, b in zip(lab, lab[1:]):
            d.append(d[-1] + math.dist(a, b))
        G['EVEN'] = curve, d
    curve, d = G['EVEN']
    return ['#%02x%02x%02x' % tuple(round(v * 255) for v in curve[min(range(601), key=lambda k: abs(d[k] - t * d[-1]))]) for t in at]


def part_palette(ch, n):
    """One colour a stroke, red first and purple last, with a larger step between two parts than inside one: the colours show
    the parts and roughly what comes first, not an exact stroke order (John, 30 Dec 2026)."""
    parts = G['PARTS'].get(ch) or [n]
    at, x = [], 0.0
    for k in parts:
        at += [x + i for i in range(k)]
        x += k - 1 + PART_GAP
    return rainbow([a / at[-1] if at[-1] else 0 for a in at])


def stroke_steps(ch, mm):
    """The strokes of a character to write in 拓展, one more in each cell: the new stroke dark, the earlier ones light. It holds
    in a black and white copy, and no number stands on a stroke."""
    data = G['STROKES'].get(ch)
    if not data:
        G['MISSING_STROKES'].add(ch)
        return ''
    out = []
    for k in range(len(data['s'])):
        ps = ''.join(f'<path d="{p}" fill="{"#1F6B63" if i == k else "#A9B4B1"}"/>' for i, p in enumerate(data['s'][:k + 1]))
        out.append(f'<svg class="stp" style="width:{mm}mm;height:{mm}mm" viewBox="0 0 1024 1024" xmlns="http://www.w3.org/2000/svg">'
                   f'<g transform="translate(0,900) scale(1,-1)">{ps}</g></svg>')
    return f'<span class="stps" role="img" aria-label="{esc(ch)} stroke order">{"".join(out)}</span>'


def stroke_plain(ch, mm):
    """The strokes of a character to read, in rainbow order with no numbers and no writing square (John, 30 Dec 2026): a
    thin white edge keeps strokes that touch or cross apart."""
    data = G['STROKES'].get(ch)
    if not data:
        G['MISSING_STROKES'].add(ch)
        return f'<span class="hz rkp" lang="zh-Hans" style="font-size:{mm * 2.5:.0f}pt">{esc(ch)}</span>'
    cols = part_palette(ch, len(data['s']))
    paths = ''.join(f'<path d="{p}" fill="#fff" stroke="#fff" stroke-width="16" stroke-linejoin="round"/><path d="{p}" fill="{cols[i]}"/>'
                    for i, p in enumerate(data['s']))
    return (f'<svg class="rkp" style="width:{mm}mm;height:{mm}mm" viewBox="30 30 964 964" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="{esc(ch)}"><g transform="translate(0,900) scale(1,-1)">{paths}</g></svg>')


def stroke_cell(ch, mm=None, pt=None, cls=''):
    data = G['STROKES'].get(ch)
    if not data:
        G['MISSING_STROKES'].add(ch)
        return f'<div class="scell{cls}"><span class="hz scell-g" lang="zh-Hans">{esc(ch)}</span></div>'
    return f'<div class="scell{cls}">{stroke_cell_svg(ch, data, mm or S("cell"), pt or S("num_pt"))}</div>'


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


def img_src(img_id):
    """the print copy (paper removed, soft edges; soften_images.py) when there is one, else the original"""
    printed = os.path.join(os.path.dirname(G['IMG_DIR'].rstrip('/')), 'images_print', img_id + '.png')
    return ('images_print/' if os.path.exists(printed) else 'images/') + esc(img_id) + '.png'


def brush_edge():
    """the brushed lower edge laid over a unit opener (soften_images.py draws it)"""
    edge = os.path.join(os.path.dirname(G['IMG_DIR'].rstrip('/')), 'images_print', 'brush_edge.png')
    return '<img class="brush" src="images_print/brush_edge.png" alt="">' if os.path.exists(edge) else ''


@functools.lru_cache(maxsize=None)
def ink_rows(path):
    """(width / height of a picture, the top and bottom of what is drawn in it as shares of its height)."""
    from PIL import Image
    with Image.open(path) as im:
        w, h = im.size
        im = im.convert('RGBA')
        im.thumbnail((400, 400))
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
        g = Image.alpha_composite(bg, im).convert('L').point(lambda v: 255 if v < 232 else 0)
        rows = [k for k in range(g.size[1]) if sum(1 for v in g.crop((0, k, g.size[0], k + 1)).tobytes() if v) >= 2]
    return w / h, rows[0] / g.size[1] if rows else 0, (rows[-1] + 1) / g.size[1] if rows else 1


# where a cut opener is cropped (object-position; 0 keeps the top, 100 the bottom), so that no head or face is cut
OPENER_Y = {'b1_u02_opener': 14, 'b1_u03_opener': 38, 'b1_u04_opener': 18, 'b1_u08_opener': 62}


def trimmed(img_id, w):
    """round 10: a wide exercise picture at width w: its height without the blank paper above and below what is drawn
    (some left half the slot empty), and the object-position that shows that part."""
    ar, a, b = ink_rows(os.path.join(G['DIR'], _html.unescape(img_src(img_id))))
    full = w / ar
    top, bot = max(0, a - .035) * full, min(1, b + .035) * full
    if bot - top > .93 * full:
        return round(full, 1), 50
    return round(bot - top, 1), round(top / (full - (bot - top)) * 100, 1)


def fig(img_id, cls='', size=None, shrunk=False):
    """The image at its printed size (size overrides it for reuses such as 11 mm thumbnails; shrunk: a
    picture card the fill planner sets smaller, same art, so its label keeps the art's own pixel size)."""
    e = G['IMAGES'][img_id]
    PLACED[img_id] += 1
    w, h = size or e['print_size_mm']
    if 'ex-wide' in cls.split() and w > W('full') - hang():
        # layout review run 4 (A2): a wide picture inside an item sits in the item body, under the
        # instruction's hanging indent, so it is fitted to the body width, same aspect
        k = (W('full') - hang()) / w
        w, h = round(w * k, 1), round(h * k, 1)
    pos = ''
    if e['placement'] == 'wide' and e['block'] in ('exercises', 'extension') and has_png(img_id):
        h, y = trimmed(img_id, w)
        pos = f' style="object-position: 50% {y}%"'
    if e['placement'] == 'opener' and img_id in OPENER_Y:
        pos = f' style="object-position: 50% {OPENER_Y[img_id]}%"'
    pl = e['placement']
    pw, ph = e['pixel_size']
    alt = f"{e.get('alt_zh', '')} / {e.get('alt_en', '')}"
    has = has_png(img_id)
    small = min(w, h) < 40
    tiny = min(w, h) < 15
    classes = f'fig fig-{pl} {"has-img" if has else "no-img"} {cls}'.strip()
    fid = f' id="f-{esc(img_id)}"' if pl == 'inset' else ''      # the fill planner finds insets by id (layout review 3)
    out = [f'<figure class="{classes}"{fid} data-img="{esc(img_id)}" style="width:{w}mm;height:{h}mm">']
    if has:
        out.append(f'<img src="{img_src(img_id)}" alt="{esc(alt)}"{pos} '
                   "onerror=\"this.parentNode.classList.add('broken')\">")
    for lab in e.get('labels') or []:          # names set over the art (x, y: per cent of its width and height)
        out.append(f'<span class="fig-lab" style="left:{lab["x"]}%;top:{lab["y"]}%">{esc(lab["text"])}</span>')
    out.append(f'<div class="ph{" ph-sm" if small else ""}{" ph-xs" if tiny else ""}" title="{esc(img_id)} · {esc(brief(e))}" '
               f'role="img" aria-label="{esc(alt)}">')
    if tiny:
        out.append(icon('picture', 'ph-glyph-xs'))
    else:
        if not small:
            out.append(icon('picture', 'ph-glyph'))
        # the id breaks only after an underscore, never inside a word (layout review 4, L18); in a narrow
        # slot it is set small enough that its longest part fits the width
        segs = img_id.split('_')
        base = 4.6 if pl == 'avatar' else 6.0 if small else 8.0
        fit = (w - (2.4 if small else 4.4)) / (max(len(x) + 1 for x in segs) * 0.62 * 0.3528)
        fs = f' style="font-size:{max(3.6, round(fit, 1))}pt"' if fit < base else ''
        out.append(f'<span class="ph-id"{fs}>{esc(img_id).replace("_", "_" + chr(0x200b))}</span>')
        sw, sh = slot_px(e, w, h)
        if shrunk:
            out.append(f'<span class="ph-px">{pw} × {ph} px · {esc(pl)}</span>')
        elif (sw, sh) != (pw, ph) and sw == pw:
            # a slot the fill planner cut (opener, layout review 3): the label gives the printed slot, and
            # the art size it is cropped from (top and bottom equally, so figures belong in the central band)
            out.append(f'<span class="ph-px">slot {pw} × {sh} px · {esc(pl)} · cropped from {pw} × {ph}: '
                       f'keep figures in the central band</span>')
            RESIZED[img_id] = ([w, h], [sw, sh], 'cropped')
        elif (sw, sh) != (pw, ph) and w < e['print_size_mm'][0] - .05:
            # a picture printed smaller than its class (a wide picture fitted to an item's body, or set beside
            # its sub-items by the fill planner, run 6): same aspect, the art's own size is more than enough
            out.append(f'<span class="ph-px">{sw} × {sh} px · {esc(pl)} printed at {w} × {h} mm</span>')
            RESIZED[img_id] = ([w, h], [sw, sh], 'printed smaller')
        elif (sw, sh) != (pw, ph):
            # an inset the fill planner prints one size up (layout review 3): same aspect, more pixels
            out.append(f'<span class="ph-px">{sw} × {sh} px · {esc(pl)} printed one size up ({w} × {h} mm)</span>')
            RESIZED[img_id] = ([w, h], [sw, sh], 'one size up')
        else:
            out.append(f'<span class="ph-px">{pw} × {ph} px · {esc(pl)}</span>')
        if not small:
            out.append(f'<span class="ph-brief">{esc(brief(e))}</span>')
    out.append('</div></figure>')
    return ''.join(out)


def slot_px(e, w_mm, h_mm):
    """The pixel size of a w_mm × h_mm slot at the picture's own resolution (the manifest's px per mm)."""
    pw, ph = e['pixel_size']
    W0, H0 = e['print_size_mm']
    if abs(w_mm - W0) < .05 and abs(h_mm - H0) < .05:
        return pw, ph
    for x in G['IMAGES'].values():   # a slot of another size class: that class's own pixel size
        if x['print_size_mm'] == [w_mm, h_mm] or tuple(x['print_size_mm']) == (w_mm, h_mm):
            return tuple(x['pixel_size'])
    k = pw / W0                      # px per mm from the width (300 dpi)
    return round(w_mm * k), round(h_mm * k)


# ids whose printed slot the fill planner changed: id -> (slot mm, slot px, how), for the manifests and the
# picture pack (layout review 3): openers cut top and bottom, insets printed one size up
RESIZED = {}


def big_size(img_id):
    """The printed size of an inset the fill planner sets one size up (the book's scene size, same 4:3), or
    None (layout review 3, B2: a lever before any justification)."""
    e = G['IMAGES'][img_id]
    if e['placement'] != 'inset' or plan('big-' + img_id) != 1:
        return None
    sc = next((x['print_size_mm'] for x in G['IMAGES'].values() if x['placement'] == 'scene'), [88, 66])
    return tuple(sc)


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
    nm.setdefault('文文', 'Wénwén')   # on the cast page though no 课文 turn or option carries the name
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
    if style.startswith('<'):
        return style
    if style == 'box1':
        return '<span class="bl-box"><span class="tz tz-in"></span></span>'
    if style == 'box3':
        return '<span class="bl-box">' + '<span class="tz tz-in"></span>' * 3 + '</span>'
    if style == 'paren':
        return '<span class="bl-paren">（<span class="bl-gap"></span>）</span>'
    if style == 'long':
        return '<span class="bl-line bl-long"></span>'
    return '<span class="bl-line"></span>'


def _blank_style(style, i, j):
    """A run of four or more ＿ is a longer blank (我的＿＿在＿＿＿＿。): it holds two or three characters."""
    return 'long' if style == 'line' and j - i >= 4 else style


def _rb(base, top):
    """One ruby word without pinyin (a blank or a Latin run): an empty pinyin row keeps the line even."""
    return f'<span class="rw"><span class="rt">{NBSP}</span><span class="rb">{base}</span></span>'


# A closing quote followed by an opening quote or a Chinese character has no line-break opportunity
# under UAX 14 (QU), so “春”“门”“新” ran out of its box (DB-01). A zero-width space after the closing
# quote allows the break there and keeps the quote at the line end (标点禁则 still hold).
_QBREAK = re.compile(r'([”’」』])(?=[“‘「『（\u3400-\u9fff])')   # run 6: also before （


# Run 6 (layout review r6b): an opening quote after a Chinese character or Chinese punctuation is also QU, so
# a line could not break before “ and card lines stopped two or three characters short. A zero-width space
# before the opening quote allows the break there; the quote still opens the next line (标点禁则 hold).
_QOPEN = re.compile(r'(?<=[\u3400-\u9fff，。、；：！？）])([“‘「『])')


def qbreak(text):
    t = _QBREAK.sub('\\1\u200b', '' if text is None else str(text))
    return _QOPEN.sub('\u200b\\1', t)


def _word_gap(gap):
    """True when the pinyin between two syllables marks a word boundary (a space or punctuation)."""
    return bool(re.search(r"[^\w'’\-]", gap))


def rt_pt(size):
    """Pinyin size over Kai of a given size (§3.3)."""
    if not S('ruby'):
        return 7.5
    return 10 if size >= 20 else 9 if size >= 14 else 8.5 if size >= 12 else 7.5


_PYFONT = {}


def py_mm(s, pt, bold=False):
    """Width of a pinyin string in mm, measured with Andika (the production and proof pinyin face)."""
    key = bold
    if key not in _PYFONT:
        from PIL import ImageFont
        path = '/usr/share/fonts/truetype/andika/Andika-%s.ttf' % ('Bold' if bold else 'Regular')
        try:
            _PYFONT[key] = ImageFont.truetype(path, 1000)
        except OSError:
            _PYFONT[key] = None
    f = _PYFONT[key]
    if f is None:
        return len(s or '') * pt * 0.3528 * 0.55
    return f.getlength(s or '') / 1000 * pt * 0.3528


RUBY_STATS = collections.Counter()


def condense(pinyin, rt, room):
    """Pinyin condensed to fit room mm if it can be (L10): first tighter letter-spacing, then a size
    down to the book's pinyin floor. Returns (pt, letter-spacing em, width mm)."""
    floor = min(rt, max(8 if S('ruby') else S('min_pt'), rt - 1))
    w0 = py_mm(pinyin, rt)
    if w0 <= room:
        return rt, 0, w0
    for pt in (rt, rt - 0.5, floor):
        for ls in (-0.02, -0.04):
            w = py_mm(pinyin, pt) + ls * pt * 0.3528 * len(pinyin)
            if w <= room:
                return pt, ls, w
    return floor, -0.05, py_mm(pinyin, floor) - 0.05 * floor * 0.3528 * len(pinyin)


RUBY_GAP = {'max': 0.0, 'over': 0, 'cases': []}      # the widest space between two words, how many exceed the cap, and which
RUBY_GAP_CAP = 1.5                         # mm: the most space a word boundary may carry (L10)
RUBY_SHIFT = 1.2                           # mm: how far a pinyin word may sit off the centre of its word


def ruby_layout(units, size, even=False):
    """Set every ruby word of a paragraph (L10, layout review 2). Each word's characters keep their
    natural set width and its pinyin sits over the word. Where two neighbouring pinyin words would
    touch, in this order:
      1. the pinyin is condensed (tighter letter-spacing, then a size down to the book's pinyin floor);
      2. it overhangs its word into the room its neighbours leave (their own pinyin being narrower, or
         punctuation, which carries none), and a pinyin word wider than its word may sit up to 1.2 mm
         off its word's centre, towards the side with room, while still spanning the whole word;
      3. only then is space added, and it is not put at the boundary alone: it is spread evenly over
         every character gap of the two words and the boundary between them (an even, slightly open
         setting rather than a hole between two words), so a boundary seldom carries more than 1.5 mm.
    Poem lines (even=True) take one even spacing between all their characters."""
    em = size * 0.3528
    rt = rt_pt(size)
    gap = rt * 0.3528 * 0.2                   # the space between pinyin words (Andika's own space is about .26 em)
    pad = 2 * 0.15 * rt * 0.3528              # the .rt side padding
    spec = []
    for k, u in units:
        if k == 'w':
            chars, pinyin = u
            hw = len(chars) * em
            pt, ls, pw = condense(pinyin, rt, hw)
            spec.append(dict(k=k, w=hw, n=len(chars), pw=pw, pt=pt, ls=ls, chars=chars, py=pinyin, extra=0.0, tr=0.0, o=0.0))
        elif k in ('o', 'c'):
            ch = _html.unescape(u)
            spec.append(dict(k=k, w=(0.35 if ch.isascii() or ch in '·“”‘’' else 1.0) * em, pw=0, html=u, extra=0.0))
        elif k == 'sp':
            spec.append(dict(k=k, w=0.35 * em, pw=0, html=u, extra=0.0))
        elif k == 't':                # a taught character in a line that carries readings: no pinyin over it
            spec.append(dict(k=k, w=em, pw=0, html=u, extra=0.0))
        else:
            spec.append(dict(k=k, w=1.2 * em, pw=0, html=u, extra=0.0))
    ws = [j for j, x in enumerate(spec) if x['k'] == 'w']

    def width(x):
        return x['w'] + (x['n'] - 1) * x['tr'] if x['k'] == 'w' else x['w']

    def centres():
        c, x0 = {}, 0.0
        for j, x in enumerate(spec):
            c[j] = x0 + width(x) / 2
            x0 += width(x) + x['extra']
        return c

    def room(a, b, c):
        """Clear space between the pinyin of words a and b (a before b), less the word space."""
        A, B = spec[a], spec[b]
        return (c[b] + B['o'] - B['pw'] / 2) - (c[a] + A['o'] + A['pw'] / 2) - gap

    def cap(x):
        # a pinyin word at least 0.7 of its word's width may sit up to 1.2 mm off the word's centre
        # (run 4) and a pinyin word wider than its word as far as it can while still spanning the whole word
        return max(RUBY_SHIFT if x['pw'] >= 0.7 * width(x) else 0.0, (x['pw'] - width(x)) / 2)
    pairs = list(zip(ws, ws[1:]))
    # 2. off-centre pinyin, where the neighbour on the other side leaves room
    for _ in range(6):
        c = centres()
        for q, (a, b) in enumerate(pairs):
            need = -room(a, b, c)
            if need <= 0.01:
                continue
            B = spec[b]
            right = room(b, pairs[q + 1][1], c) if q + 1 < len(pairs) else RUBY_SHIFT
            d = max(0.0, min(need, cap(B) - B['o'], right))
            B['o'] += d
            need -= d
            A = spec[a]
            left = room(pairs[q - 1][0], a, c) if q > 0 else RUBY_SHIFT
            d = max(0.0, min(need, cap(A) + A['o'], left))
            A['o'] -= d
    # 3. what is still needed goes evenly over the character gaps of both words and their boundary
    for a, b in pairs:
        c = centres()
        need = -room(a, b, c)
        if need <= 0.05:
            continue
        A, B = spec[a], spec[b]
        if need > 1.2 and S('ruby'):
            # a run of one-character words whose pinyin is nearly twice their width: the two pinyin words
            # go down to 7.5 pt before the boundary takes more than about 1.2 mm
            for x in (A, B):
                if x['pt'] > 7.5 and x['pw'] > x['w']:
                    x['pt'], x['ls'] = 7.5, -0.05
                    x['pw'] = py_mm(x['py'], 7.5) - 0.05 * 7.5 * 0.3528 * len(x['py'])
            need = -room(a, b, centres())
            if need <= 0.05:
                continue
        t = need * 2 / (A['n'] + B['n'])
        if A['n'] > 1:
            A['tr'] += t
        if B['n'] > 1:
            B['tr'] += t
        spec[b - 1]['extra'] += t                 # at the boundary: after the previous word or its punctuation
        RUBY_STATS['spaced'] += 1
    # (run 4) a run of words whose pinyin is wider than they are (门框上, 包装上找): a boundary that carries much
    # more space than the next one passes part of it on, the word between them moving towards the heavier side
    # while its pinyin stays where it is (off its word's centre, never past the word's own edge), so the space
    # spreads over the run instead of piling up at one boundary
    adj = [(a, b) for a, b in pairs if b == a + 1]
    for _ in range(40):
        moved = False
        for (a, b), (b2, c2) in zip(adj, adj[1:]):
            if b2 != b:
                continue
            B = spec[b]
            ea, eb = spec[a]['extra'], spec[b]['extra']
            if ea - eb > 0.05:
                d = min((ea - eb) / 2, cap(B) - B['o'])
                sgn = 1
            elif eb - ea > 0.05:
                d = min((eb - ea) / 2, cap(B) + B['o'])
                sgn = -1
            else:
                continue
            if d <= 0.01:
                continue
            spec[a]['extra'] -= sgn * d
            spec[b]['extra'] += sgn * d
            B['o'] += sgn * d
            moved = True
        if not moved:
            break
    if even:
        # a poem line (one syllable a word): the space it needs goes evenly between all its characters,
        # so the line reads as one even, slightly open line rather than as gaps here and there
        tot = max([x['extra'] for x in spec] + [0.0])
        if tot > 0.05 and len(ws) > 1:
            for x in spec:
                x['extra'] = 0.0
            for j in ws[:-1]:
                nxt = j + 1
                while nxt < len(spec) and spec[nxt]['k'] in ('c',):
                    nxt += 1
                spec[nxt - 1]['extra'] = tot
    else:
        for x in spec:
            RUBY_GAP['max'] = max(RUBY_GAP['max'], round(x['extra'], 2))
            RUBY_GAP['over'] += x['extra'] > RUBY_GAP_CAP
            if x['extra'] > RUBY_GAP_CAP:
                j = spec.index(x)
                RUBY_GAP['cases'].append(' '.join(f"{''.join(y['chars'])}/{y['py']}" for y in spec[max(0, j - 2):j + 3]
                                                  if y['k'] == 'w') + f' {x["extra"]:.2f} mm')
    out = []
    first = True
    for x in spec:
        if x['k'] == 'w':
            RUBY_STATS['words'] += 1
            bits = []
            if x['pt'] != rt:
                bits.append(f'font-size:{x["pt"]}pt')
            if x['ls']:
                bits.append(f'letter-spacing:{x["ls"]}em')
            if bits:
                RUBY_STATS['condensed'] += 1
            w = width(x)
            ov = max(0.0, (x['pw'] + pad - w) / 2)        # how far the pinyin row overhangs its word each side
            o = x['o']                                     # and how far it sits off the word's centre
            if abs(o) > 0.005:
                bits.append(f'margin:0 {-(ov + o):.2f}mm 0 {-(ov - o):.2f}mm')
            elif ov > 0.01:
                bits.append(f'margin:0 -{ov:.2f}mm')
            st = f' style="{";".join(bits)}"' if bits else ''
            lead_m = f' style="margin-left:{ov - o:.2f}mm"' if (first and ov - o > 0.01) else ''
            ch = x['chars']
            if x['tr'] > 0.005:
                RUBY_STATS['tracked'] += 1
                ch = [f'<span style="margin-right:{x["tr"]:.2f}mm">{c}</span>' for c in ch[:-1]] + ch[-1:]
            h = (f'<span class="rw"{lead_m}><span class="rt"{st}>{esc(x["py"])}</span>'
                 f'<span class="rb">{"".join(ch)}</span></span>')
        else:
            h = x['html']
        first = False
        if x['extra'] > 0.05:
            h += f'<span class="rgap" style="margin-right:{x["extra"]:.2f}mm"></span>'
        out.append((x['k'], h))
    return out


CLOSE_BR = set('”’》）)」』〉】]')
QUOTE_KEEP = 4        # a quoted or bracketed phrase of up to this many characters never breaks (L19)
END_KEEP = 3          # the last line of learner Chinese keeps at least this many characters (L19)
END_MAX = 8           # ... unless that would bind more than this many characters together


def _is_han(h):
    return bool(re.match(r'^[\u3400-\u9fff]$', h))


def bind_quotes(parts):
    """Plain Kai (no pinyin): a short quoted or bracketed phrase is set unbreakable (L19)."""
    out, i = [], 0
    while i < len(parts):
        if parts[i] in ('“', '‘', '（', '(', '「'):
            j = i + 1
            while j < len(parts) and parts[j] not in CLOSE_BR and j - i <= QUOTE_KEEP + 1:
                j += 1
            if j < len(parts) and parts[j] in CLOSE_BR and sum(_is_han(x) for x in parts[i:j]) <= QUOTE_KEEP:
                out.append('<span class="nw">' + ''.join(parts[i:j + 1]) + '</span>')
                i = j + 1
                continue
        out.append(parts[i])
        i += 1
    return out


def bind_words(parts):
    """Plain Kai has no pinyin to mark its words: a word of the book's own word lists (vocabulary, card
    compounds, culture terms; two to four characters) found in the text is set unbreakable, so a line
    never breaks inside 中文 or 老师 (L19, layout review 2). Longest match first."""
    words = G.get('WORDS') or set()
    out, i = [], 0
    while i < len(parts):
        hit = 0
        if _is_han(parts[i]):
            for k in (4, 3, 2):
                seg = parts[i:i + k]
                if len(seg) == k and all(_is_han(x) for x in seg) and ''.join(seg) in words:
                    hit = k
                    break
        if hit:
            out.append('<span class="nw">' + ''.join(parts[i:i + hit]) + '</span>')
            i += hit
        else:
            out.append(parts[i])
            i += 1
    return out


def _book_words():
    ws = set()
    for u in G['BD']['units']:
        for b in u['blocks']:
            for r in b.get('rows') or [] if b['type'] == 'vocabulary' else []:
                ws.add(r.get('word') or '')
            for c in b.get('cards') or [] if b['type'] in ('characters_core', 'extension') else []:
                ws.update(x.get('word') or '' for x in c.get('compounds') or [])
            for t in (b.get('terms') or []) + (b.get('glossed') or []) if b['type'] == 'culture' else []:
                ws.add(t.get('zh') or '')
    return {w for w in ws if 2 <= len(w) <= 4 and all(_is_han(c) for c in w)}


def bind_end(parts):
    """Plain Kai: the last three characters (with their punctuation, a blank counting two) go to the
    last line together, so a paragraph never ends with one or two characters alone (L19)."""
    n, k = 0, len(parts)
    while k > 0 and n < END_KEEP:
        k -= 1
        x = parts[k]
        n += 2 if 'bl-' in x and not x.startswith('<span class="nw">') else (
            1 if _is_han(x) else (hanlen(re.sub(r'<[^>]+>', '', x)) if x.startswith('<span class="nw">') else 0))
    if k >= len(parts) - 1 or len(parts) - k > END_MAX + 4:
        return parts
    return parts[:k] + ['<span class="nw">' + ''.join(parts[k:]) + '</span>']


_BR_PAIRS = {'（': '）', '(': ')'}


def _in_brackets(text, i, j, style):
    """True when the blank text[i:j] is a paren blank that already sits inside the stem's own brackets
    （＿＿） or (＿＿): the blank then replaces the brackets, so one pair prints (layout review 4, A2)."""
    return (style == 'paren' and i > 0 and j < len(text) and text[i - 1] in _BR_PAIRS
            and text[j] == _BR_PAIRS[text[i - 1]])


def some_pinyin(text):
    """A pinyin string holding only the readings this text must carry at this unit, and its alignment
    [(character, start, end)]: neighbouring characters of one word share one pinyin word."""
    nd, py, al = need(text), '', []
    if not any(nd):
        return None, None
    for a, b in words(text):
        prev = None
        for i in range(a, b):
            if not nd[i]:
                continue
            if prev == i - 1 and text[a:b] == '王老师' and i == a + 1:
                py += ' '                          # a surname and a title: two pinyin words, as the books write them
            elif prev == i - 1 and nd[i][:1].lower() in 'aāáǎàoōóǒòeēéěè':
                py += "'"
            al.append((i, len(py), len(py) + len(nd[i])))
            py += nd[i]
            prev = i
        py += ' '
    return py, al


def marked_pinyin(text, marks):
    """A pinyin string and its alignment for the given words only, each at its first place in the text:
    marks = [(word, pinyin)], the pinyin with one syllable a character."""
    out, al = '', []
    for w, p in sorted(marks, key=lambda x: text.index(x[0])):
        a = align(w, p)
        if not a:
            raise ValueError(f'pinyin does not spell its word: {w} {p}')
        k = text.index(w)
        al += [(k + i, len(out) + s, len(out) + e) for i, s, e in a]
        out += p + ' '
    return out, al


def zh(text, py=None, size=None, blank='line', blanks=None, cls='', tag='p', lead='', even=False, beside=None, force=False, marks=None):
    """A run of learnable Chinese in Kaiti. With pinyin that aligns: one ruby per pinyin word (L10),
    the word's characters at their natural spacing and its pinyin centred over it; punctuation stays
    with the word before it and never starts a line. Without pinyin: plain characters.
    lead: furniture set inline at the start of the first line (an item number, a sub-item number).
    Books 1-2 (round 10): without a pinyin line, or with one that does not spell the text, every character not
    taught by this unit carries its own reading, and the taught characters of the line keep an empty
    pinyin row, so all its lines stay evenly spaced. beside: pinyin printed next to the text in its own
    column (nothing is added when it spells the text). force: the empty row even when nothing needs a reading."""
    size = size or S('body')
    text = text or ''
    if marks is not None:                 # Books 3-4: only these words carry their reading (marked_pinyin)
        py, al = marked_pinyin(text, marks)
    else:
        al = align(text, py) if py else None
    mark = ' data-py="1"' if S('ruby') and beside and covered(text, beside) else ''
    part = False
    if S('ruby') and al is None and not mark:
        if py:
            print(f'warning: pinyin does not spell its line, readings set character by character: {text!r}', file=sys.stderr)
        py, al = some_pinyin(text)
        part = al is not None
        if force and al is None and text:
            py, al, part = '', [], True
    elif S('ruby') and al:            # a character part (亻) is named, never read
        al = [x for x in al if text[x[0]] not in COMPONENTS]
    bl = iter(blanks or [])
    kc = kcls(size)
    if al is None:
        text = qbreak(text).replace(' ·', NBSP + '·')      # the 间隔号 binds to the word before it (L19)
        parts, i = [], 0
        while i < len(text):
            if text[i] == '＿':
                j = i
                while j < len(text) and text[j] == '＿':
                    j += 1
                sty = next(bl, blank)
                if _in_brackets(text, i, j, sty) and parts:
                    parts.pop()            # the stem's own （ ）: the paren blank prints one pair (layout review 4)
                    j += 1
                parts.append(blank_html(_blank_style(sty, i, j)))
                i = j
                continue
            parts.append(esc(text[i]))
            i += 1
        parts = bind_end(bind_quotes(bind_words(parts)))
        out = ''
        if py and not S('ruby'):
            print(f'warning: pinyin align fallback for {text!r}', file=sys.stderr)
            out += f'<p class="pyl" lang="zh-Latn-pinyin">{esc(py)}</p>'
        out += f'<{tag} class="zh {kc} {cls}" lang="zh-Hans"{mark}>{lead}{"".join(parts)}</{tag}>'
        return out
    inword = {i for a, b in words(text) for i in range(a + 1, b)} if part else set()
    at = {}            # unit -> the text index it starts at
    m = {i: (s, e) for i, s, e in al}
    # units: (kind, payload); kind 'w' = a pinyin word [chars, pinyin], 'b' = a box without pinyin,
    # 'o'/'c' = opening/closing punctuation, 'sp' = a space
    units, i, prev_e, prev_i = [], 0, None, None
    while i < len(text):
        ch = text[i]
        if i in m:
            s, e = m[i]
            joins = prev_i == i - 1 and prev_e is not None and not _word_gap(py[prev_e:s])
            if joins and units and units[-1][0] == 'w':
                units[-1][1][0].append(esc(ch))
                units[-1][1][1] = units[-1][1][1] + py[prev_e:e]
            else:
                at[len(units)] = i
                units.append(('w', [[esc(ch)], py[s:e]]))
            prev_e, prev_i = e, i
            i += 1
        elif ch == '＿':
            j = i
            while j < len(text) and text[j] == '＿':
                j += 1
            sty = next(bl, blank)
            if _in_brackets(text, i, j, sty) and units and units[-1][0] == 'o':
                units.pop()                # the stem's own （ ）: the paren blank prints one pair (layout review 4)
                j += 1
            units.append(('b', _rb(blank_html(_blank_style(sty, i, j)), None)))
            i = j
        elif ch.isspace():
            units.append(('sp', ' '))
            i += 1
        elif ch.isascii() and ch.isalnum():
            j = i
            while j < len(text) and text[j].isascii() and (text[j].isalnum() or text[j] in "'-"):
                j += 1
            units.append(('b', _rb(esc(text[i:j]), None)))
            i = j
        else:
            k = 'o' if ch in OPEN_P else 'c' if ch in CLOSE_P else 't' if _is_han(ch) else 'b'
            if k == 'o' and ch in ('“', '‘') and units and units[-1][0] == 'w':
                units.append(('b', '<span class="qgap"></span>'))
            at[len(units)] = i
            units.append((k, esc(ch) if k in 'oc' else _rb(esc(ch), None)))
            i += 1
    # groups: [html list, hanzi count, the innermost quote or bracket it starts in]
    groups, pend = [], []
    stack, span_n, sid = [], {}, 0
    for j0, ((k0, u0), (k, u)) in enumerate(zip(units, ruby_layout(units, size, even))):
        cur = stack[-1] if stack else None
        if k == 'sp':
            if pend:
                groups.append([pend, 0, cur])
                pend = []
            groups.append(' ')
        elif k == 'o':
            sid += 1
            stack.append(sid)
            span_n[sid] = 0
            pend.append(u)
        elif k == 'c':
            if (_html.unescape(u0) == '·' and not pend and len(groups) > 1 and groups[-1] == ' '
                    and not isinstance(groups[-2], str)):
                # the 间隔号 of an option list (他 · 她 · 我) binds to the word before it, so a line never
                # starts with it (L19, layout review 4): the space before it becomes a no-break space
                groups.pop()
                groups[-1][0].append(NBSP + u)
                continue
            if pend:
                pend.append(u)
            elif groups and not isinstance(groups[-1], str):
                groups[-1][0].append(u)
            else:
                groups.append([[u], 0, cur])
            if stack and _html.unescape(u0) in CLOSE_BR:
                stack.pop()
        else:
            nh = len(u0[0]) if k0 == 'w' else 1 if k0 == 't' else 2
            for x in stack:
                span_n[x] += nh
            groups.append([pend + [u], nh, cur, at.get(j0)])
            pend = []
    if pend:
        groups.append([pend, 0, stack[-1] if stack else None])
    # A zero-width space between word groups is the only break point: a word never splits, and
    # punctuation stays with the word before it. L19 (layout review 2): no break inside a short quoted
    # or bracketed phrase (“不对”, （每个词用一次）), and the last line keeps at least three characters.
    brk = [False] * len(groups)
    for i, g in enumerate(groups):
        if not isinstance(g, str) and i and not isinstance(groups[i - 1], str):
            q = g[2]
            brk[i] = not (q is not None and q == groups[i - 1][2] and span_n.get(q, 99) <= QUOTE_KEEP)
            if len(g) > 3 and g[3] in inword:            # inside a word: 同|学
                brk[i] = False
    n_end, i = 0, len(groups) - 1
    while i > 0 and not isinstance(groups[i], str):
        n_end += groups[i][1]
        prev = groups[i - 1]
        if n_end >= END_KEEP or isinstance(prev, str) or n_end + prev[1] > END_MAX:
            break
        brk[i] = False            # this group goes to the line of the one before it
        i -= 1
    # groups that must stay on one line share one nowrap span: a line may break between two inline-blocks
    # even when each sits in its own nowrap span
    parts, run = [], None
    for i, g in enumerate(groups):
        if isinstance(g, str):
            if run is not None:
                parts.append('<span class="nw">' + ''.join(run) + '</span>')
                run = None
            parts.append(g)
            continue
        if run is not None and brk[i]:
            parts.append('<span class="nw">' + ''.join(run) + '</span>\u200b')
            run = None
        run = (run or []) + g[0]
    if run is not None:
        parts.append('<span class="nw">' + ''.join(run) + '</span>')
    body = ''.join(parts)
    return f'<{tag} class="zh rp {kc} {cls}" lang="zh-Hans">{lead}{body}</{tag}>'


def zh_lines(text, py=None, size=None, cls='', lead='', row=False):
    """A stem that holds full-width spaces where its lines break (render_r5.text_lines): one paragraph a line,
    the writer's name at the end of a message at the right. row: lines that start A, B (two sentences to choose
    from) stand side by side in columns, so that the A's and the B's of a list line up."""
    lines = r5.text_lines(text)
    if len(lines) < 2:
        return zh(text, py, size, cls=cls, lead=lead)
    al = align(text, py) if py else None
    pys, pos, starts = [], 0, []
    for x in lines:
        a = text.index(x, pos)
        pos = a + len(x)
        starts.append((a, pos))
    for a, b in starts:
        here = [(s, e) for i, s, e in al if a <= i < b] if al else []
        nxt = min((s for i, s, _ in al if i >= b), default=len(py)) if al else 0
        pys.append(py[here[0][0]:nxt].strip() if here else None)
    if row and all(re.match(r'[A-Z]\s', x) for x in lines):
        cut = lambda q: re.sub(r'^[A-Z]\s+', '', q or '') or None
        if py:          # the letters A, B upset the alignment of the whole line: one pinyin line a part
            ps = re.split(r5.FULL_SPACE + '+', py.strip())
            pys = ps if len(ps) == len(lines) else pys
        return ('<table class="abrow"><tr>' + (f'<td class="ab-n">{lead}</td>' if lead else '')
                + ''.join(f'<td class="ab-l">{x[0]}</td><td>' + zh(x[1:].strip(), cut(q), size) + '</td>' for x, q in zip(lines, pys))
                + '</tr></table>')
    sig = r5.is_signature(lines)
    greet = lines[0].endswith('：')
    return ''.join(zh(x, q, size, cls=cls + (' zh-sig' if sig and k == len(lines) - 1 else ' zh-greet' if greet and k == 0 else ''), lead=lead if k == 0 else '')
                   for k, (x, q) in enumerate(zip(lines, pys)))


def en(text, cls='en'):
    return f'<p class="{cls}" lang="en-AU">{esc(text)}</p>' if text else ''


def pyl(text, cls='pyl'):
    return f'<p class="{cls}" lang="zh-Latn-pinyin">{esc(text)}</p>' if text else ''


def hz(text, cls='', size=None, beside=None, force=False):
    """Inline learnable Chinese (Kai). beside: the pinyin printed next to it (in its own cell, under or after
    it). Otherwise, in Books 1-2, the characters not taught by this unit carry their readings (see zh())."""
    text = '' if text is None else str(text)
    if S('ruby') and beside and covered(text, beside):
        k = (' ' + kcls(size)) if size else ''
        return f'<span class="hz{k} {cls}" lang="zh-Hans" data-py="1">{esc(qbreak(text))}</span>'
    if any(need(text)) or (force and S('ruby')):
        return zh(text, None, size or 11, cls=f'hz {cls}', tag='span', force=force)
    k = (' ' + kcls(size)) if size else ''
    return f'<span class="hz{k} {cls}" lang="zh-Hans">{esc(qbreak(text))}</span>'


def part_html(glyph, cls=''):
    """A radical printed as a glyph: it is named beside it, never read (data-part tells the page check)."""
    return f'<span class="hz {cls}" lang="zh-Hans" data-part="1">{esc(glyph)}</span>'


def framed(s, py=None):
    """A sentence frame whose squares stand under it: its gaps print as ……, so the squares are the one place to write."""
    gap = lambda x: re.sub('[＿_]+', '……', x) if isinstance(x, str) else x
    return gap(s), gap(py)


def radical_name_html(glyph, character=None, en_too=True, family=None):
    """What a radical is called: 单人旁 dānrénpáng standing person. With a family: the name that fits all of it."""
    nm = corner_name(glyph, family) if family else radical_name(glyph, character)
    if not nm:
        return ''
    if not S('ruby'):
        return f'<span class="rn-zh hz" lang="zh-Hans">{esc(nm["zh"])}</span>'
    return (f'<span class="rn">{hz(nm["zh"], "rn-zh", beside=nm["pinyin"])} <span class="rn-py" lang="zh-Latn-pinyin">{esc(nm["pinyin"])}</span>'
            + (f' <span class="rn-en" lang="en-AU">{esc(nm["en"])}</span>' if en_too else '') + '</span>')


def v3_now():
    """Is the unit now being set one of the units rebuilt to writing table V3?"""
    return is_v3(CUR) if CUR.get('blocks') else False


def pill(skill):
    """Skill tag (L9): 听说 and 读写 share one outlined shape; the icon (ear, pencil) tells them apart. A V3 unit prints
    none: its subheadings and its instructions name the action (John, 30 Dec 2026)."""
    if v3_now():
        return ''
    k = 'listen' if skill == '听说' else 'write'
    return f'<span class="pill pill-{k}">{icon("ear" if k == "listen" else "pencil", "ic-s")}{tag2(skill)}</span>'


def subhead(z, py, e, sid='', right=''):
    """The one second-level heading of a V3 unit, the same bar wherever it stands: 必写字 / 会认字 / 拓展字, the groups of
    exercises, 说一说 and the parts of 拓展."""
    ident = f' id="{sid}"' if sid else ''
    return (f'<div class="subh"{ident}>{hz(z, "subh-z", 14, beside=py if S("ruby") else None)}'
            + (f'<span class="subh-p" lang="zh-Latn-pinyin">{esc(py)}</span>' if S('ruby') else '')
            + f'<span class="subh-en" lang="en-AU">{esc(e)}</span>{right}</div>')


def ext_badge():
    """The 拓展 mark (L9): optional material only; ink, unfilled, square-cornered with a dashed edge and
    the stair icon, so it never reads as a third skill or as a heavier grade of the skill tags."""
    return f'<span class="badge-ext">{icon("stair", "ic-s")}{tag2("拓展")}</span>'


def going_further_badge():
    """The one mark of a V3 unit for what is there for more: 拓展, on the pale green ground (John, 30 Dec 2026: colour
    and this short label, explained once in the front matter; no line on a page says how to use it)."""
    return f'<span class="badge-ch">{tag2("拓展")}</span>'


def ex_number(n):
    """The number of an exercise. In a V3 unit it is a plain numeral (John, 29 Dec 2026): what everyone does carries no
    mark, 拓展 has its one label and a light frame round the exercise, the skill stands in the section heading, and the
    exercises a child can do alone are listed on the teacher page only."""
    return ncircle(n, 'ncirc nplain' if v3_now() else 'ncirc')


def section_head(b, k, n):
    """The heading of the section that begins with exercise k (exercises.sections, V3 units)."""
    x = next((x for x in b.get('sections') or [] if x['before'] == k), None)
    if not x:
        return ''
    return subhead(x['zh'], x.get('pinyin'), x['en'], f'es{n}-{k}')


def is_v3(u):
    """A unit rebuilt to writing table V3 (writing_plan_v3.json): it ends with its unit_test block (闯关小挑战).
    A sample unit whose test is not written yet says so itself (v3_sample)."""
    return bool(u.get('v3_sample')) or any(b.get('type') == 'unit_test' for b in u['blocks'])


def ext_mark():
    """The 拓展 mark in a word list: in Books 1-2 the dashed stair alone, named once in the list's head, since the
    mark with its pinyin does not fit beside a meaning (round 10)."""
    return f'<span class="badge-ext badge-i">{icon("stair", "ic-s")}</span>' if S('ruby') else ext_badge()


def stepn(k):
    """Steps (activity, recite follow-along): a plain bold numeral with a full stop, set inline on the
    first Chinese baseline (L6); the filled circle is only for exercise items."""
    return f'<span class="stn">{esc(k)}.</span>'


def subn(k):
    """Sub-item number (1) (2), set inline on the first Chinese baseline of its line (L6)."""
    return f'<span class="sn">({esc(k)})</span>'


def tz(char='', cls=''):
    g = f'<span class="g hz" lang="zh-Hans">{esc(char)}</span>' if char else ''
    r = next((x for x in need(char) if x), None) if char else None
    if r:                # a trace box of a character not yet taught: its reading along the top of the box
        g = f'<span class="rw rw-tz"><span class="rt" lang="zh-Latn-pinyin">{esc(r)}</span>{g}</span>'
    return f'<span class="tz {cls}">{g}</span>'


def per_row(width_mm):
    """Writing boxes a row in width_mm (L12): neighbouring boxes share a .75 pt border, and 0.5 mm is
    kept clear at the right."""
    ov = 0.75 * 0.3528
    return max(1, int((width_mm - 0.5 - ov) // (S('box') - ov)))


def boxes(n, width_mm, cls='', wrap=''):
    """n writing boxes (田字格 in Books 1–2, 方格 from Band 3) in rows that fit width_mm. A count that
    needs more than one row is set in equal rows (L18, layout review 2), so no box stands alone on a
    second row; full rows (answer grids) are unchanged."""
    b = S('box')
    per = per_row(width_mm)
    nrows = max(1, math.ceil(n / per))
    per = math.ceil(n / nrows)
    grid = 'tz' if G['BOOK'] <= 2 else 'tz gz'
    rows = []
    while n > 0:
        k = min(per, n)
        rows.append(f'<div class="tzrow">' + ''.join(f'<span class="{grid} {cls}"></span>' for _ in range(k)) + '</div>')
        n -= k
    return f'<div class="tzrows {wrap}">{"".join(rows)}</div>'


def answer_boxes(alen, width_mm, more=0):
    """Full rows of writing boxes for an answer of alen characters plus one for its full stop
    (the answer is read for its length only, never printed). width_mm is the item body's measure: the
    grid starts at the body indent, not under the sub-item's text, so every grid in a column ends on
    the same right edge (L12, layout review 2)."""
    per = per_row(width_mm)
    return boxes((math.ceil((alen + 1) / per) + more) * per, width_mm, wrap='tz-out')


def tick():
    return '<span class="tick"></span>'


KWN = '<div class="kwn"></div>'     # keep-with-next spacer: a heading needs 24 mm of its content below it (DB-03)


def keep(head, mm=None):
    """A heading kept with the next 24 mm: the spacer must fit on the page with the heading, then its
    negative margin lets the content run up under the heading. WeasyPrint ignores break-after: avoid
    before tinted boxes, tables and floats, so this is how a heading never ends a page."""
    sp = KWN if mm is None else f'<div class="kwn" style="height:{mm}mm;margin-bottom:-{mm}mm"></div>'
    return f'<div class="keepgrp">{head}{sp}</div>'


def cmark(btype):
    """A zero-height marker after a block's header: it sets the running 'continued' label (L15) that the
    page's head shows on every later page the block runs onto (see page_css)."""
    return f'<div class="cmark cm-{btype}"></div>'


def header(btype, extra='', kept=True):
    z, e, ic = HEAD[btype]
    if ic == 'pencil' and v3_now():
        ic = 'list'
    # white on the tab: the PDF renderer does not carry the text colour into the drawing (it printed black)
    i = icon(ic, 'ic-h').replace('"currentColor"', '"#fff"') if ic else ''
    tp = furn_py(z, 'tab-py')
    if btype == 'extension':
        h = (f'<div class="bh bh-ink"><span class="tab-ink">{i}<span class="tab-zh" lang="zh-Hans"{PYDONE if tp else ""}>{esc(z)}</span>{tp}</span>'
             f'<span class="bh-en" lang="en-AU">{esc(e)}</span></div>')
    else:
        h = (f'<div class="bh"><span class="tab">{i}<span class="tab-zh" lang="zh-Hans"{PYDONE if tp else ""}>{esc(z)}</span>{tp}</span>'
             f'<span class="bh-en" lang="en-AU">{esc(e)}</span>{extra}</div>')
    h += cmark(btype)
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
    """Width of a pinyin string in mm (Andika, installed for the proof and the production face)."""
    return py_mm(s, pt, bold)


def W(name):
    """Text widths in mm."""
    return {'full': 180.0, 'col': 88.0, 'third': 57.33, 'two3': 118.67}[name]


# --------------------------------------------------------------------------
# Character cards (§7.2)
# --------------------------------------------------------------------------
# One card anatomy per book (L12, layout round 3): a full-width card, one to a row, at one fixed height
# for the whole book (measure() takes the tallest card and rounds it so that a whole number of rows
# fills a page). Left: the rainbow stroke cell. Right: the text in two balanced columns (pinyin and
# meaning, chips, 字源/记一记, the English note, 组词, 例句), so longer text uses the second column
# rather than making the card taller. Trace boxes: Book 1–2 a full row of 田字格 under the card at the
# book's writing-box size (two faded trace glyphs, then empty boxes); Book 3–4 one trace box and one
# empty 方格 under the stroke cell.
def trace_strip(ch, width_mm=None, trace_count=2):
    b = S('box')
    if G['BOOK'] <= 2:
        avail = width_mm if width_mm is not None else (W('full') - 2 * S('card_pad') - 1)
        n = max(trace_count, int(avail // b))
        cells = [tz(ch, 'tz-trace') for _ in range(trace_count)] + [tz('', 'tz-tr') for _ in range(max(0, n - trace_count))]
        return '<div class="trace">' + ''.join(cells) + '</div>'
    return '<div class="trace trace-u">' + tz(ch, 'tz-trace') + tz('', 'tz-tr') + '</div>'


def trace_boxes(text, width_mm, pad_empty=True):
    """Render faded 30% Kai trace glyphs (田字格 in Books 1–2, 方格 in Books 3–4) for every
    Han character in text, wrapped cleanly to width_mm rows for exercises with response_ui=='trace'."""
    chars = [c for c in (text or '') if '\u4e00' <= c <= '\u9fff']
    if not chars:
        return boxes(per_row(width_mm), width_mm, wrap='tz-out')
    per = per_row(width_mm)
    grid_cls = 'tz-trace' if G['BOOK'] <= 2 else 'tz-trace gz'
    empty_cls = 'tz-tr' if G['BOOK'] <= 2 else 'tz-tr gz'
    cells = [tz(c, grid_cls) for c in chars]
    if pad_empty and len(cells) < per:
        cells += [tz('', empty_cls) for _ in range(per - len(cells))]
    rows = []
    for k in range(0, len(cells), per):
        rows.append('<div class="tzrow">' + ''.join(cells[k:k + per]) + '</div>')
    return '<div class="tzrows trace-ex tz-out">' + ''.join(rows) + '</div>'


def char_card(c, anchor=False, height=None, trace=True):
    ch = c['character']
    et = c.get('etymology') or {}
    hs = f' style="height:{height}mm"' if height else ''
    # run 6: a card whose content is taller than the book's card limit lets its 字源 text and English note
    # run on from one text column into the next (cc-flow), so it keeps the block's height (L12)
    flow = ' cc-flow' if (r5.CURRENT_UNIT[0], ch) in G.get('CARD_FLOW', ()) else ''
    out = [f'<div class="ccard{" cc-tb" if G["BOOK"] <= 2 and trace else ""}{flow}" data-card="{esc(ch)}"{hs}>']
    if anchor:
        # the unit's key character (L9, layout review 2): its own mark, keyed in the front matter; the star
        # means 'must know' only, and 这一课我会 has a tick box (layout review 3)
        out.append(f'<span class="anchor-star">{icon("anchor", "ic-star")}</span>')
    rad = c['radical']
    if S('ruby'):
        # Books 1-2: the radical has a line of its own with its name; the notes print in English only
        chips = f'<span class="tpill">{esc(c["stroke_count"])} {furn("画")}</span>'
        radl = (f'<div class="cc-rad"><span class="tpill">{furn("部首")} {part_html(rad, "rn-g")}</span>'
                f'{radical_name_html(rad, ch)}</div>')
    else:
        chips = (f'<span class="tpill">{esc(c["stroke_count"])}画</span>'
                 f'<span class="tpill">部首 {part_html(rad)} {radical_name_html(rad, ch)}</span>')
        radl = ''
    parts = [f'<div class="cc-id"><span class="cc-py" lang="zh-Latn-pinyin">{esc(c["pinyin"])}</span> '
             f'<span class="cc-mean" lang="en-AU">{esc(c.get("meaning_en"))}</span>{chips}</div>{radl}']
    doc = et.get('kind') == 'documented'
    if S('ruby'):
        if et.get('en'):
            lab = 'Where it comes from' if doc else 'Memory tip'
            parts.append(f'<div class="ety"><span class="ety-lab" lang="en-AU">{icon("seal" if doc else "bulb", "ic-s")}{lab}</span>'
                         f'<span class="ety-en" lang="en-AU">{esc(et["en"])}</span></div>')
    else:
        if et.get('zh'):
            lab, ic = ('字源', 'seal') if doc else ('记一记', 'bulb')
            parts.append(f'<div class="ety"><span class="ety-lab">{icon(ic, "ic-s")}{lab}</span>'
                         f'<span class="hz {kcls(S("ety_zh"))}" lang="zh-Hans">{esc(qbreak(et["zh"]))}</span></div>')
        if et.get('en'):
            parts.append(en(et.get('en'), 'ety-en'))
    cmps = c.get('compounds') or []
    if cmps:
        parts.append(f'<div class="cc-row"><span class="ex-lab">{furn("组词")}</span>' + ''.join(
            f'<span class="cmp"><span class="nw">{hz(x["word"], "cmp-w", S("cmp"), beside=x.get("pinyin"))}<span class="cmp-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span></span>'
            f'<span class="cmp-en" lang="en-AU">{esc(x.get("meaning_en"))}</span></span> ' for x in cmps) + '</div>')
    ex = c.get('example_sentence') or {}
    if ex.get('zh'):
        parts.append('<div class="cc-row cc-ex">' + zh(ex['zh'], P(ex.get('pinyin')), S('exs'), cls='ex-zh',
                                                       lead=f'<span class="ex-lab">{furn("例句")}</span>')
                     + (en(ex['en'], 'ex-en') if ex.get('en') else '') + '</div>')
    # L12 (layout review 2): the trace boxes sit at the card's foot (Books 1–2 a full row, Books 3–4 under the
    # stroke-cell column), so a card taller than its content keeps its slack between the text and the
    # trace row, never below the trace row
    under = '' if G['BOOK'] <= 2 or not trace else '<div class="trace-sp"></div>'
    out.append(f'<table class="cc-top"><tr><td class="cc-cellw">{stroke_cell(ch, pt=None if trace or c["stroke_count"] < 11 else 6)}{under}</td>'
               f'<td class="cc-side"><div class="cc-cols">{"".join(parts)}</div></td></tr></table>')
    if trace:
        out.append(trace_strip(ch))
    out.append('</div>')
    return ''.join(out)


SPARE_MM = 3.0        # mm: the fill planner lays pages out this much shorter than they print (see _plan_one)
TEXT_H = 268.0 - SPARE_MM        # mm: the text block, as planned
CARD_LIMIT = {1: 82, 2: 82, 3: 75, 4: 75}       # mm: the tallest card a book should need (§7.2)
CARD_OF = {}
ROW_GAP = 2.0         # mm between card rows


def measure():
    """Lay out, each alone on a tall page, every element whose size decides the layout (L1, L2, L4,
    L12): every character card at full width, every narrow exercise item at column width, and the
    culture, activity, review, speaking and I-can boxes. Sets G['MH'] (mm by key) and G['CARD_H']
    (the book's one card height). Deterministic: same content and CSS, same numbers, same HTML."""
    from weasyprint import HTML
    import logging
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    G['MH'], G['CARD_H'], G['CARD_KEYS'], G['CARD_HB'] = {}, None, {}, {}
    G['CARD_FLOW'] = set()
    CARD_OF.clear()
    G['CARD_NEEDB'] = {}
    # measured without the fill planner's decisions, so --html-only (plan loaded first) and a full run
    # (plan made after measuring) measure the same boxes and write the same HTML
    saved_plan, G['PLAN'] = G.get('PLAN', {}), {}
    parts = []

    def add(key, width, html):
        parts.append(f'<div class="mwrap" id="w-{key}" data-unit="{unit_now()}" style="width:{width}mm">{html}</div>')
    k = 0
    for u in G['BD']['units']:
        n = u['unit_number']
        if G.get('ONLY') and n not in G['ONLY']:          # --units: only the boxes of the units being proofed
            continue
        r5.CURRENT_UNIT[0] = n
        B = {b['type']: b for b in u['blocks']}
        for b in u['blocks']:
            t = b['type']
            if t in ('characters_core', 'extension'):
                for c in [] if t == 'extension' and is_v3(u) else b.get('cards') or []:
                    CARD_OF[f'card{k}'] = c
                    add(f'card{k}', W('full'), char_card(c))
                    G['CARD_KEYS'].setdefault((n, t), []).append(f'card{k}')
                    k += 1
            elif t == 'exercises':
                for i in b.get('items') or []:
                    if not item_is_wide(i, n):
                        add(f'x{n}-{i["n"]}', W('col'), ex_item(i, n, W('col')))
                    elif i.get('kind') == 'draw_label':        # the planner may shrink its drawing box
                        add(f'x{n}-{i["n"]}', W('full'), ex_item(i, n, W('full'), wide=True))
                    elif not kept_whole(i):                                        # may it break at all?
                        add(f'sx{n}-{i["n"]}', W('full'), ex_item(i, n, W('full'), wide=True))
            elif t in ('culture', 'activity', 'review', 'recite'):
                add(f'{t}{n}', W('full'), BLOCKS[t](b, u))
        cc = B.get('characters_core') or {}
        if sight_cards(cc):
            add(f'panel-rg{n}', W('full'), read_only_panel(sight_cards(cc), n) if is_v3(u) else recog_panel(sight_cards(cc), n))
        ext = B.get('extension') or {}
        if ext.get('radical_corner'):
            add(f'panel-rc{n}', W('full'), radical_corners(ext['radical_corner'], n))
        if 'speaking' in B and 'i_can' in B:
            add(f'spk{n}c', W('col'), speak_card(B['speaking'], u, f'spk{n}c'))
            add(f'ican{n}c', W('col'), ican_box(B['i_can'], f'ican{n}c'))
            add(f'ican{n}', W('full'), ican_box(B['i_can'], f'ican{n}'))
    px = 96 / 25.4

    def lay(parts):
        doc = HTML(string=f'<html><head><style>{css()}\n{kai_css()}\n@page {{ size: 230mm 3000mm; margin: 0 }}'
                          '.mwrap { break-inside: avoid; }</style></head><body>'
                          # run 6b: measured as printed, with Chinese inside English and Latin inside Chinese
                          # set in their own faces (kai_wrap): the English notes of B1 cards measured
                          # about 1.5 mm short without it, so their last line ran onto the trace row
                          + kai_wrap(''.join(parts))[0] + '</body></html>',
                   base_url=G['DIR'] + os.sep).render()
        h = {}

        def walk(box, key=None):
            el = getattr(box, 'element', None)
            if el is not None:
                i = el.get('id') or ''
                if i.startswith('m-') and i[2:] not in h:
                    h[i[2:]] = box.border_height() / px
                elif i.startswith('w-') and (el.get('class') or '') == 'mwrap' and i[2:] not in h:
                    h[i[2:]] = box.height / px
                if i.startswith('w-'):
                    key = i[2:]
                c = (el.get('class') or '').split()
                if key and ('cc-id' in c or 'ety' in c) and (key, c[0]) not in ETYX:
                    ETYX[(key, 'ety' if 'ety' in c else 'cc-id')] = box.position_x / px
            for ch in getattr(box, 'children', []) or []:
                walk(ch, key)
        for pg in doc.pages:
            walk(pg._page_box)
        return h
    ETYX = {}
    h = lay(parts)
    # run 6b (L12): the 字源/记一记 block starts in the first text column under the card head. A card whose
    # balanced columns pushed it whole into the next column (B4 娱, 绸, 适, 简) lets it break instead
    # (cc-flow: kept with the head, two lines kept at a column break) and is measured again
    etyk = [key for key in CARD_OF if (key, 'ety') in ETYX and (key, 'cc-id') in ETYX
            and ETYX[(key, 'ety')] > ETYX[(key, 'cc-id')] + 5]
    ety_flow = set()
    if etyk:
        ety_flow = {(n, CARD_OF[key]['character']) for (n, t), keys in G['CARD_KEYS'].items() for key in keys if key in etyk}
        G['CARD_FLOW'] = set(ety_flow)
        parts2 = []
        for (n, t), keys in G['CARD_KEYS'].items():
            for key in keys:
                if key in etyk:
                    r5.CURRENT_UNIT[0] = n
                    parts2.append(f'<div class="mwrap" id="w-{key}" data-unit="{n}" style="width:{W("full")}mm">{char_card(CARD_OF[key])}</div>')
        h.update(lay(parts2))
    G['ETY_FLOW'] = sorted(ety_flow)
    # run 6: a card taller than the book's limit (CARD_LIMIT) is laid out again with its text flowing
    # from column to column (cc-flow); the flowing height is kept when it is lower
    # round 10: in Books 1-2 also a card too tall for four rows a page
    lim = CARD_LIMIT[G['BOOK']]
    if G['BOOK'] <= 2:
        lim = min(lim, (TEXT_H + ROW_GAP) / 4 - ROW_GAP)
    over_keys = set()
    over = [(key, n, c) for (n, t), keys in G['CARD_KEYS'].items() for key in keys
            for c in [CARD_OF[key]] if h.get(key, 0) > lim]
    if over:
        G['CARD_FLOW'] = ety_flow | {(n, c['character']) for key, n, c in over}
        parts2 = []
        for key, n, c in over:
            r5.CURRENT_UNIT[0] = n
            parts2.append(f'<div class="mwrap" id="w-{key}" data-unit="{n}" style="width:{W("full")}mm">{char_card(c)}</div>')
        h2 = lay(parts2)
        for key, n, c in over:
            if h2.get(key, 1e9) < h[key] - .5:
                h[key] = h2[key]
                over_keys.add(key)
            elif (n, c['character']) not in ety_flow:
                G['CARD_FLOW'].discard((n, c['character']))
    G['PLAN'] = saved_plan
    # a card's height is rounded up (run 6b): rounded to the nearest 0.1 mm its text could come 0.04 mm
    # inside the 1.5 mm kept above the trace row
    G['MH'] = {key: (math.ceil(v * 10 - 1e-6) / 10 if key.startswith('card') else round(v, 1)) for key, v in sorted(h.items())}
    G['CARD_NEEDB'], G['CARD_OWN'] = {}, {}
    for bk, keys in G['CARD_KEYS'].items():
        # run 6: a card that stood over the book's limit and flows its text (cc-flow) takes its own height
        # when the rest of its block is lower; the rest keep their own one height, as long as a page of
        # cards that holds it still holds as many rows (L1, L12)
        flowed = [x for x in keys if x in over_keys]
        rest = [x for x in keys if x not in flowed] or keys
        need = max(G['MH'][x] for x in rest)
        hb = card_rows_height(need)
        rows = int((TEXT_H + ROW_GAP) // (hb + ROW_GAP))
        for x in flowed:
            own = math.ceil(G['MH'][x] * 10) / 10
            if x in rest or own <= hb:
                continue
            if (rows - 1) * (hb + ROW_GAP) + own <= TEXT_H - 12:
                G['CARD_OWN'][(bk[0], CARD_OF[x]['character'])] = own
            else:
                need = max(need, G['MH'][x])
                hb = card_rows_height(need)
        G['CARD_NEEDB'][bk] = math.ceil(need * 10) / 10
        G['CARD_HB'][bk] = hb
    cards = [v for key, v in G['MH'].items() if key.startswith('card')]
    if cards:
        G['CARD_NEED'] = round(max(cards), 1)
        G['CARD_H'] = sorted(set(G['CARD_HB'].values()))
    PLACED.clear()


def card_rows_height(need):
    """The height of every card in a block (L12): at least its tallest card, and enough that the most
    rows a page can hold fill the page to within 30 mm (L1), so a page of cards ends full."""
    for rows in range(8, 1, -1):
        hmax = (TEXT_H + ROW_GAP) / rows - ROW_GAP
        if hmax >= need:
            hmin = (TEXT_H - 30 - (rows - 1) * ROW_GAP) / rows
            return math.ceil(max(need, hmin) * 10) / 10
    return math.ceil(need * 10) / 10


def card_grid(cards, anchor=None, head='', cls='', bkey=None, extra=''):
    """Cards one to a row, every card of the block at one height (L12); a page breaks only between
    rows. head (a block header) is kept with the first row."""
    H = G.get('CARD_HB', {}).get(bkey)
    if bkey and plan(f'cardfit-{bkey[0]}-{bkey[1]}'):          # the fill planner: cards at their own tallest height
        H = G.get('CARD_NEEDB', {}).get(bkey, H)
    rows = []
    for c in cards:
        if bkey and extra and plan(f'move-{bkey[0]}-{bkey[1]}') == c['character']:
            rows.append(extra)          # the 认一认 panel / radical corner moved up into a gap (L1)
            extra = ''
        cid = f'cr{bkey[0] if bkey else 0}-{c["character"]}'
        if H:
            H1 = max(H, G.get('CARD_OWN', {}).get((bkey[0] if bkey else 0, c['character']), 0), plan('ch-' + cid) or 0)
        h = round(H1 + plan('cg-' + cid), 1) if H else H        # the fill planner grows the cards of a page (L12)
        rows.append(f'<div class="cgrow {cls}" id="{esc(cid)}">{char_card(c, c["character"] == anchor, h)}</div>')
    if head and rows:
        rows[0] = f'<div class="keepgrp">{head}{rows[0]}</div>'
    return (''.join(rows) if rows else head) + extra


def char_circles(chars, with_py=False, cls='rcirc'):
    out = []
    for ch in chars:
        p = G['READING'].get(ch) if with_py else None
        out.append(f'<span class="{cls}"><span class="rc-o">{hz(ch, "rc-g", beside=p)}</span>'
                   + (f'<span class="rc-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '') + '</span>')
    return '<div class="rrow">' + ''.join(out) + '</div>'


# --------------------------------------------------------------------------
# Unit blocks
# --------------------------------------------------------------------------
def say_table(sp):
    """Say-prompts two to a row; a page may break between rows (L4). The 听说 label keeps the first row
    (L3, layout review 2): it is never left alone at a page foot."""
    three = len(sp) == 3
    # three prompts share one row; the tag sits in the first prompt, so the row needs no line above it (round 10)
    cells = ['<div class="saychip">' + zh(s.get('zh'), P(s.get('pinyin')), S('body'), lead=pill('听说') + ' ' if three and not k else '')
             + en(s.get('en'), 'en-s') + '</div>' for k, s in enumerate(sp)]

    def rows(cs):
        # an odd last prompt spans both columns, never alone beside an empty one (L2, layout review 4)
        return ''.join('<tr>' + (f'<td class="sp2" colspan="2">{cs[i]}</td>' if len(cs[i:i + 2]) < 2
                                 else ''.join(f'<td>{c}</td>' for c in cs[i:i + 2])) + '</tr>'
                       for i in range(0, len(cs), 2))
    if three:
        # three prompts in one row, so the review and its 读写 task stay on the unit's opening page
        # each column as wide as its prompt needs, so no prompt runs to a line more than its neighbours and the row is low
        ln = [hanlen(s.get('zh')) + (5 if not k else 0) for k, s in enumerate(sp)]
        ws = [max(26.0, min(44.0, 100 * x / sum(ln))) for x in ln]
        return ('<div class="keepgrp"><table class="say-t say-3"><tr>'
                + ''.join(f'<td style="width:{100 * w / sum(ws):.1f}%">{c}</td>' for c, w in zip(cells, ws)) + '</tr></table></div>')
    first = f'<div class="keepgrp">{pill("听说")}<table class="say-t">{rows(cells[:2])}</table></div>'
    return first + (f'<table class="say-t">{rows(cells[2:])}</table>' if len(cells) > 2 else '')


def recycle_chips(rw, rp):
    """The words carried over from earlier units: compact tiles (Kai over pinyin), so that a long
    cumulative list stays a short panel (L4, layout review 2)."""
    return ('<div class="chips recycle">' + ''.join(
        f'<span class="chip">{hz(w, beside=rp[k] if k < len(rp) else None)}<span class="chip-py" lang="zh-Latn-pinyin">{esc(rp[k] if k < len(rp) else "")}</span></span>'
        for k, w in enumerate(rw)) + '</div>')


def b_review(b, u):
    """复习 (L3/L4, layout review 2): a compact review band. The tinted panel holds the characters and words
    to read again (and the review picture); it never breaks. The 听说 prompts and the 读写 task follow
    unframed, so the review can run over a page only between whole prompt rows, with no box to cut
    or stretch."""
    n = u['unit_number']
    left = [char_circles(b.get('read_chars') or [], cls='rcirc rv'), sight_row(b.get('recognise_chars'))]
    # Books 1-2: the carried-over words are not listed. The unit meets them again anyway, and the list
    # pushed the review on to a near-empty page (round 9)
    rw = [] if S('ruby') else (b.get('recycle_words') or [])
    rp = b.get('recycle_pinyin') or []
    if rw:
        left.append(recycle_chips(rw, rp))
    pics = imgs(n, 'review')
    # the panel is as tall as its picture: at 30 mm it pushed the last task off the opening page
    side = ''.join(fig(p, 'fr', size=(16, 16) if S('ruby') else None) for p in pics)
    key = f'rev{n}'
    panel = f'<div class="box-tint review rv-panel {bxc(key)}" id="m-{key}">{side}{"".join(left)}<div class="clear"></div></div>'
    out = [f'<div class="keepgrp">{header("review", kept=False)}{panel}</div>']
    sp = b.get('say_prompts') or []
    if sp:
        out.append('<div class="say rv-say">' + say_table(sp) + '</div>')
    ft = b.get('find_task')
    if ft:
        out.append('<div class="find rv-find keepgrp">' + pill('读写') + zh(ft.get('zh'), P(ft.get('pinyin')), S('body'), cls='inl')
                   + en(ft.get('en'), 'en-s') + '</div>')
    return ''.join(out)


def b_recite(b, u):
    n = u['unit_number']
    kind = b.get('kind', '')
    meta = (f"{b.get('dynasty', '')} · {b.get('author', '')}" if kind == 'classical'
            else f"{b.get('author', '')} · {b.get('dynasty', '')}").strip(' ·')
    longest = max((hanlen(l.get('zh') or '') for l in b.get('lines') or []), default=0)
    size = S('recite')
    if S('ruby'):     # lines never wrap: step down for long lines (two-thirds width, ruby)
        size = size if longest <= 11 else size - 2 if longest <= 13 else size - 4
    lines = ''.join(zh(l.get('zh'), P(l.get('pinyin')), size, cls='rline', even=True) for l in b.get('lines') or [])
    left = (f'<div class="rec-title">{zh(b.get("title_zh"), P(b.get("title_pinyin")), S("text_title"), cls="rt-zh", tag="span")}'
            f'<span class="rt-en" lang="en-AU">{esc(b.get("title_en"))}</span></div>'
            + (f'<div class="rec-meta">{hz(meta, size=11)}</div>' if meta else '')
            + f'<div class="rec-lines rec-{esc(kind)}">{lines}</div>')
    side = [fig(p) for p in imgs(n, 'recite')]
    if b.get('gloss_en'):
        side.append(en(b['gloss_en'], 'gloss'))
    ap = b.get('appreciation_prompt')
    mid = ''
    if ap:
        mid = ('<div class="apprec">' + icon('bulb', 'ic-s') + zh(ap.get('zh'), P(ap.get('pinyin')), S('body'), cls='inl')
               + en(ap.get('en'), 'en-s') + '</div>')
    fa = b.get('follow_along') or []
    foot = ''
    if fa:
        # a long step would make a tall narrow column: then the steps stand one under another (Book 1)
        one = ' follow-1' if S('ruby') and any(hanlen(x.get('zh') or '') > 24 for x in fa) else ''
        foot = (f'<ol class="steps follow{one}">' + ''.join(
            '<li>' + zh(s.get('zh'), P(s.get('pinyin')), S('body') - 1, cls='sub', lead=stepn(k + 1)) + en(s.get('en'), 'en-s') + '</li>'
            for k, s in enumerate(fa)) + '</ol>')
    # L1/L4 (layout review 2): one panel in three parts that never split: the poem (with its picture and
    # gloss), the appreciation prompt, the follow-along steps. The panel may break between the parts;
    # each piece then closes at the foot and reopens with its own edge. The header keeps the poem.
    key = f'recA{n}'
    poem = (f'<table class="recite" id="m-{key}"><tr><td class="rec-l">{left}</td>'
            f'<td class="rec-r">{"".join(side)}</td></tr></table>')
    return ('<div class="recite-section">'
            + keep(header('recite', kept=False), (mh(key) or 60) + 1)
            + f'<div class="recite-p bx-break" id="rc-{n}">{poem}'
            + (f'<div class="rp-mid">{mid}</div>' if mid else '')
            + (f'<div class="rp-foot">{foot}</div>' if foot else '')
            + '</div></div>')


def sight_cards(b):
    """The recognise characters of a unit: the generated cards (character, reading, a word with its pinyin and
    English); a character without a card, or a card without a word, prints what it has."""
    return b.get('recognise_cards') or [dict(character=c, pinyin=G['READING'].get(c, '')) for c in b.get('recognise_row') or []]


def recog_panel(rec, n=0):
    """认一认 (round 10): one card a character in rows of equal cards, at most eight a row (11-16 cards make two
    rows, the second at most one short), the character with its reading over it, then a word it is met in."""
    if not rec:
        return ''
    per = math.ceil(len(rec) / math.ceil(len(rec) / 8))

    def card(c):
        w = ''
        if c.get('word'):
            w = (f'<div class="sg-w"><span class="sg-wp" lang="zh-Latn-pinyin">{esc(c.get("word_pinyin"))}</span>'
                 f'{hz(c["word"], "sg-wz", S("cmp"), beside=c.get("word_pinyin"))}'
                 f'<span class="sg-we" lang="en-AU">{esc(c.get("word_en"))}</span></div>')
        return (f'<td class="sg"><span class="sg-p" lang="zh-Latn-pinyin">{esc(c.get("pinyin"))}</span>'
                f'{hz(c["character"], "sg-c", beside=c.get("pinyin"))}{w}</td>')
    rows = [rec[k:k + per] for k in range(0, len(rec), per)]
    grid = ''.join('<tr>' + ''.join(card(c) for c in r) + '<td class="sg0"></td>' * (per - len(r)) + '</tr>' for r in rows)
    return (f'<div class="recog" id="rg{n}"><div class="recog-h">{icon("eye", "ic-h")}{furn("认一认")}'
            f'<span class="recog-en" lang="en-AU">Know it by sight</span></div><table class="sgrid">{grid}</table></div>')


RO_CELL = 15.0        # mm: a character everyone reads (five a row, no box: the large cards belong to 必写字)
RO_PER = 5
STEP = 6.8            # mm: a cell of the stroke steps of 拓展字


def read_only_panel(rec, n=0):
    """会认字 in a V3 unit: the characters everyone reads, in one light block with no level mark: rainbow strokes without
    numbers or writing square, the reading, the meaning, two words, and a hint on the structure where one helps."""
    if not rec:
        return ''
    per = RO_PER

    def card(c):
        ws = c.get('words') or ([dict(word=c['word'], pinyin=c.get('word_pinyin'), meaning_en=c.get('word_en'))] if c.get('word') else [])
        return (f'<td class="rk"><table class="rk-t"><tr><td class="rk-g">{stroke_plain(c["character"], RO_CELL)}</td>'
                f'<td class="rk-b"><div class="rk-p" lang="zh-Latn-pinyin">{esc(c.get("pinyin"))}</div>'
                f'<div class="rk-m" lang="en-AU">{re.sub(r"[一-鿿]+", lambda m: "<span class=nw>" + m[0] + "</span>", esc(c.get("meaning_en")))}</div></td></tr></table>'
                + ''.join(f'<div class="rk-w">{hz(w["word"], "rk-wz", 10.5, beside=w.get("pinyin"))} <span class="rk-wp" lang="zh-Latn-pinyin">{esc(w.get("pinyin"))}</span>'
                          f' <span class="rk-we" lang="en-AU">{esc(w.get("meaning_en"))}</span></div>' for w in ws)
                + (f'<div class="rk-hint" lang="en-AU">{icon("bulb", "ic-s")}{esc(c["hint_en"])}</div>' if c.get('hint_en') else '') + '</td>')
    rows = ['<tr class="rkr">' + ''.join(card(c) for c in rec[k:k + per]) + '<td class="rk0"></td>' * (per - len(rec[k:k + per])) + '</tr>'
            for k in range(0, len(rec), per)]
    bar = ''.join(f'<i style="background:{c}"></i>' for c in rainbow([i / 23 for i in range(24)]))
    head = subhead('会认字', FURN_PY['会认字'], 'Characters to read', f'sr{n}',
                   f'<span class="rbow" lang="en-AU">first <span class="rbow-b">{bar}</span> last</span>')
    cut = plan(f'rk-{n}') or len(rows)           # by eye: the rows that stand on the first page
    return head + ''.join(f'<div class="recog3" id="rg{n}{"b" if k else ""}"><table class="rkgrid">{"".join(r)}</table></div>'
                   for k, r in enumerate((rows[:cut], rows[cut:])) if r)


def write_more(cs, mm=STEP, in_sight=False):
    """拓展字: a line for each character to write in 拓展: the character, its reading, a word, and its strokes one at a time.
    in_sight: the lines that close 会认字. Everyone reads these characters, so this is the only place they stand there: no
    frame, the character drawn like its neighbours, both its words, and the tag says that only the writing is 拓展."""
    out = []
    for c in cs:
        ws = c.get('compounds') or [dict(word=c.get('word'), pinyin=c.get('word_pinyin'), meaning_en=c.get('word_en'))]
        w = ws[0]
        first = stroke_plain(c['character'], 12.0) if in_sight else hz(c['character'], '', 20, beside=c['pinyin'])
        tag = f'<div class="wm-t"><span class="badge-ch">{tag2("拓展写")}</span></div>' if in_sight else ''
        two = ''.join(f'<div>{hz(x["word"], "wm-w", 10.5, beside=x["pinyin"])} <span class="wm-wp" lang="zh-Latn-pinyin">{esc(x["pinyin"])}</span>'
                      f' <span class="wm-e" lang="en-AU">{esc(x.get("meaning_en"))}</span></div>' for x in ws[1:2]) if in_sight else ''
        out.append(f'<tr><td class="wm-c">{first}</td>'
                   f'<td class="wm-b"><span class="wm-p" lang="zh-Latn-pinyin">{esc(c["pinyin"])}</span> <span class="wm-m" lang="en-AU">{esc(re.sub(r"^[(]in [^)]*[)] ", "", c.get("short_en") or c["meaning_en"]))}</span>'
                   f'{tag}</td><td class="wm-d">{hz(w["word"], "wm-w", 10.5, beside=w["pinyin"])} <span class="wm-wp" lang="zh-Latn-pinyin">{esc(w["pinyin"])}</span>'
                   + (f' <span class="wm-e" lang="en-AU">{esc(c.get("word_en") or w.get("meaning_en"))}</span>' if c.get('word_en') or in_sight else '') + two + '</td>'
                   f'<td class="wm-s">{stroke_steps(c["character"], mm)}</td></tr>')
    return f'<table class="wm{" wm-in" if in_sight else ""}">{"".join(out)}</table>'


def reading_page(b, n):
    """拓展阅读 on one page, on the ground of 选做: the reading with its help beside it (the words of a paragraph
    stand beside that paragraph), the 拓展字 of the reading under it, then 读后. A child never turns a page to read it.
    The page says nothing about how to use it (John, 30 Dec 2026): the ground and the name 拓展 carry it, and the front
    matter explains them once."""
    rd = b['reading']
    py = lambda x: x.get('pinyin') if S('ruby') else None
    out = [subhead('拓展阅读', FURN_PY['拓展阅读'], 'Reading', f'sd{n}'),
           f'<div class="ext-reading chbox xr" id="er{n}">']
    pics = [] if rd.get('no_picture') else imgs(n, 'extension', lambda e: e['anchor'].startswith('拓展阅读'))
    pic = ''.join(fig(p, 'fr', size=rd.get('pic_mm') or big_size(p)) for p in pics)
    if not rd.get('pic_after'):
        out.append(pic)
    out.append(zh(rd.get('title_zh'), P(rd.get('title_pinyin')), S('text_title'), cls='t-title', marks=rd.get('title_marks')))
    bf = rd.get('before')
    if bf:
        out.append(f'<div class="xr-bf">{hz(bf["zh"], "", S("body"))} <span class="en-s" lang="en-AU">{esc(bf["en"])}</span></div>')
    pys = rd.get('paragraphs_pinyin') or []
    side = rd.get('help')                      # one list a paragraph: the words the point of the text hangs on
    rows = []
    for k, z in enumerate(rd['paragraphs_zh']):
        by = (rd.get('by') or [])[k:k + 1]
        p = (f'<div class="xr-by">{hz(by[0], "xr-byz", 12)}</div>' if by else '') + zh(
            z, P(pys[k] if k < len(pys) else None), S('text'), cls='para', marks=(rd.get('marks') or [None] * 99)[k])
        if side:
            h = ''.join(f'<div class="xr-w">{hz(w["zh"], "xr-wz", 12, beside=w["pinyin"])} <span class="xr-wp" lang="zh-Latn-pinyin">{esc(w["pinyin"])}</span>'
                        f' <span class="xr-we" lang="en-AU">{esc(w["en"])}</span></div>' for w in side[k])
            rows.append(f'<tr class="xr-r"><td class="xr-l">{p}</td><td class="xr-s">{h}</td></tr>')
        else:
            rows.append(p)
    if rd.get('pic_after'):              # the picture stands beside the later paragraphs, so the first keeps its line
        rows.insert(rd['pic_after'], pic)
    if rd.get('head'):                   # a forum: who posts, and the subject, over the posts
        out.append('<div class="xr-hd">' + ''.join(zh(h['zh'], None, S('body'), marks=h.get('marks')) for h in rd['head']) + '</div>')
    out.append('<table class="xr-t">' + ''.join(rows) + '</table>' if side else ''.join(rows))
    out.append('<div class="clear"></div>')

    if rd.get('strip'):                  # only when the reading has characters the class has not met
        out.append(f'<div class="xr-strip" id="cp{n}"><div class="xr-sh"><span class="lbl">{furn("拓展字")}</span> <span class="lbl-en" lang="en-AU">Characters from this reading</span></div>'
                   f'{write_more(rd["strip"], 6.6)}</div>')
    out.append(after_tasks(rd.get('after_tasks')) + '</div>')
    return ''.join(out)


SIGHT_LINE = 'Read each one. Not sure? Look it up at the back.'


def sight_row(chars):
    """Characters met by sight in earlier units, back in the review without readings: the point is to recall."""
    if not chars:
        return ''
    return (f'<div class="sight"><div class="sight-h"><span class="lbl">{furn("认一认")}</span>'
            f'<span class="lbl-en" lang="en-AU">Know these by sight</span>'
            + ('' if v3_now() else f'<span class="sight-l" lang="en-AU">{SIGHT_LINE}</span>') + '</div>'
            '<div class="sight-r">' + ''.join(f'<span class="sgt">{hz(c)}</span>' for c in chars) + '</div></div>')


def b_chars(b, u):
    cards = b.get('cards') or []
    rc = next((x.get('radical_corner') for x in u['blocks'] if x['type'] == 'extension'), None)     # core, not 拓展
    corner = radical_corners(rc, u['unit_number']) if rc else ''
    if is_v3(u):
        n = u['unit_number']
        sub = subhead('必写字', FURN_PY['必写字'], 'Characters to write', f'sw{n}')
        cs = next((x.get('cards') or [] for x in u['blocks'] if x['type'] == 'extension'), [])
        more = f'<div class="wmore" id="wm{n}">{write_more(cs, 6.2, in_sight=True)}</div>' if cs else ''
        return (card_grid(cards, b.get('anchor'), head=header('characters_core', kept=False) + sub, bkey=(n, 'characters_core'))
                + read_only_panel(sight_cards(b), n) + more + corner)
    return card_grid(cards, b.get('anchor'), head=header('characters_core', kept=False), bkey=(u['unit_number'], 'characters_core'),
                     extra=recog_panel(sight_cards(b), u['unit_number']) + corner)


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

    def row(k, r, z):
        w = r.get('word')
        cls = ['vr', 'z' if z else 'nz']
        if r.get('tier') == 'L':
            cls.append('tierL')
        star = icon('star', 'ic-s vstar') if w in mk else ''
        badge = NBSP + ext_mark() if r.get('tier') == 'L' else ''
        if r.get('review'):
            badge += NBSP + hz('复习', 'vrev')
        note = f'<div class="vnote" lang="en-AU">{esc(r["note_en"])}</div>' if r.get('note_en') else ''
        th = ''
        if thumbs:
            iid = G['VOCAB_IMG'].get((n, w))
            th = '<td class="vt">' + (fig(iid, 'thumb', (11, 11)) if iid else '') + '</td>'
        sw = f'<span class="sw" style="background:{SWATCH[w]}"></span>' if (swatches and w in SWATCH) else ''
        if b4:
            return (f'<table class="{" ".join(cls)}"><tr><td class="vw" style="width:{vw}mm">{star}{hz(w, beside=r.get("pinyin"))}</td>'
                    f'<td class="vpe"><span class="vp" lang="zh-Latn-pinyin">{esc(r.get("pinyin"))}</span> '
                    f'<span class="ve" lang="en-AU">{esc(r.get("meaning_en"))}</span>{badge}{note}</td></tr></table>')
        return (f'<table class="{" ".join(cls)}"><tr>{th}<td class="vw" style="width:{vw}mm">{sw}{star}{hz(w, beside=r.get("pinyin"))}</td>'
                f'<td class="vp" style="width:{vp}mm" lang="zh-Latn-pinyin">{esc(r.get("pinyin"))}</td>'
                f'<td class="ve" lang="en-AU">{esc(r.get("meaning_en"))}{badge}{note}</td></tr></table>')
    cols = S('voc_cols')
    side = imgs(n, 'vocabulary')
    k0 = 0
    if side:
        k0 = max(1, int(G['IMAGES'][side[0]]['print_size_mm'][1] // 9.2))
    # beside the figure one column (tinted every other row); then rows of cols words, reading left to
    # right, the tint every other grid row
    # words met before stand in one short strip under the table (word and Pinyin only), so the table holds the new ones
    again = [r for r in rows_data if r.get('review')]
    new = [r for r in rows_data if not r.get('review')]
    more_rows = []
    if G['BOOK'] == 1:
        t_ = next(x for x in u['blocks'] if x['type'] == 'text')
        met = ''.join([x['line_zh'] for x in t_.get('turns') or []] + (t_.get('paragraphs_zh') or []))
        main = [r for r in new if r['word'] in met or r['word'] in mk]      # said in a text: never under 更多词语
        main.sort(key=lambda r: met.find(r['word']) if r['word'] in met else len(met))
        more_rows = [r for r in new if r not in main]
        new = main
    rows = [row(k, r, (k % 2 == 0) if k < k0 else ((k - k0) // cols) % 2 == 0) for k, r in enumerate(new)]
    note = icon('star', 'ic-s vstar') + 'must know' if mk else ''
    if S('ruby') and any(r.get('tier') == 'L' for r in rows_data):
        note += ('\u2003' if note else '') + ext_mark() + ' going further'
    head = header('vocabulary', f'<span class="bh-note" lang="en-AU">{note}</span>' if note else '', kept=False)
    out = []
    if side:
        # Unit 4: the body figure at the top of the right column; the first rows run beside it (§8).
        out.append(f'<div class="keepgrp">{head}<table class="vtop"><tr><td class="vtop-l">{"".join(rows[:k0])}</td>'
                   f'<td class="vtop-r">{"".join(fig(p) for p in side)}</td></tr></table></div>')
        rows = rows[k0:]
    else:
        out.append(keep(head, 36 if S('ruby') else 30))      # at least three grid rows under the header (L3)
    # L3 (layout review 2): the words sit in grid rows (a page breaks only between rows, and the last row
    # never stands alone at a page head), not in CSS columns, which left one row alone overleaf
    grid = ''.join(f'<tr{" class=vz" if (i // cols) % 2 == 0 else ""}>' + ''.join(f'<td>{x}</td>' for x in rows[i:i + cols]) + '<td></td>' * (cols - len(rows[i:i + cols])) + '</tr>'
                   for i in range(0, len(rows), cols))
    out.append(f'<table class="vocab vc{cols}">{grid}</table>')
    if more_rows:
        cells = [row(k, r, (k // cols) % 2 == 0) for k, r in enumerate(more_rows)]
        grid2 = ''.join(f'<tr{" class=vz" if (i // cols) % 2 == 0 else ""}>' + ''.join(f'<td>{x}</td>' for x in cells[i:i + cols])
                        + '<td></td>' * (cols - len(cells[i:i + cols])) + '</tr>' for i in range(0, len(cells), cols))
        out.append(f'<div class="vmore">{subhead("更多词语", "gèng duō cíyǔ", "More words", f"vm{n}")}<table class="vocab vc{cols}">{grid2}</table></div>')
    if again:
        chips = ''.join(f'<span class="chip">{hz(r.get("word"), beside=r.get("pinyin"))}<span class="chip-py" lang="zh-Latn-pinyin">{esc(r.get("pinyin"))}</span></span>'
                        for r in again)
        out.append(f'<div class="keepgrp vagain"><div class="sub-h">{hz("复习")}<span class="sub-en" lang="en-AU">Words you have met</span></div>'
                   f'<div class="chips">{chips}</div></div>')
    return ''.join(out)


def after_tasks(tasks, title_zh='读后'):
    if not tasks:
        return ''
    # unframed, questions two to a row in reading order (left, right), plain numerals (L6); a page may
    # break between rows, so it carries no frame to cut (L4)
    cells = []
    for k, t in enumerate(tasks, 1):
        p = pill('听说') if (t.get('zh') or '').startswith('说一说') else ''
        pic = fig(t['picture']) if t.get('picture') in G['IMAGES'] else ''      # who the question is about
        cells.append('<div class="aq">' + (f'<span class="aq-pic">{pic}</span>' if pic else '')
                     + zh(t.get('zh'), P(t.get('pinyin')), S('body'), cls='sub', lead=stepn(k) + p, marks=t.get('marks'))
                     + en(t.get('en'), 'en-s') + '</div>')
    return (f'<div class="after"><div class="keepgrp"><div class="after-h"><span class="lbl">{furn(title_zh)}</span>'
            f'<span class="lbl-en" lang="en-AU">After reading</span></div>{pair_rows(cells[:2])}'
            # run 6 (B1 p87/88, L3): two rows never split, so the last question never stands alone overleaf
            + (f'{pair_rows(cells[2:])}</div>' if len(cells) <= 4 else f'</div>{pair_rows(cells[2:])}') + '</div>')


def pair_rows(cells, cls='prow'):
    """Cells two to a row (reading order left, right); a page may break between rows."""
    if not cells:
        return ''
    rows = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in cells[i:i + 2]) + ('<td></td>' if len(cells[i:i + 2]) < 2 else '') + '</tr>'
                   for i in range(0, len(cells), 2))
    return f'<table class="{cls}">{rows}</table>'


def speaker_grounds(turns):
    order = []
    for t in turns:
        sp = t.get('speaker_zh', '')
        if sp not in order:
            order.append(sp)
    cfg = G['CFG']
    # Clean two-tone alternation with uniform subtle border across all speakers;
    # teacher lines use neutral paper2 with the band's accent ring for clear distinction.
    grounds = [(cfg['at'], NEUTRAL['rule']), (NEUTRAL['paper2'], NEUTRAL['rule'])]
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


def en_foot(lines):
    """The English of a text, as one pale grey footer directly under it, numbered like the Chinese lines.
    (A page footnote would be truer to "footer", but WeasyPrint moves it to the next page when the page is full.)"""
    if not any(lines):
        return ''
    body = ' '.join(f'<span class="ef-n">{k}</span>\u00a0{esc(x)}' for k, x in enumerate(lines, 1) if x)
    return f'<p class="enfoot" lang="en-AU">{body}</p>'


def ln_mark(k):
    return f'<span class="ln-n">{k}</span>'


def dialogue_part(b, u):
    """The dialogue that stands before a passage: speaker, line, reading; no picture; English at the page foot."""
    n = u['unit_number']
    turns = b.get('turns') or []
    gr = speaker_grounds(turns)
    rows = []
    for tk, t in enumerate(turns, 1):
        sp = t.get('speaker_zh', '')
        line = zh(t.get('line_zh'), t.get('line_pinyin') if S('ruby') else None, S('text'), cls='tline')
        av = G['SPEAKER_IMG'].get(sp)
        chip = fig(av) if av else ''
        bg, ring = gr.get(sp, (NEUTRAL['paper2'], NEUTRAL['rule']))
        bord = f';border:.75pt solid {ring}' if ring != 'none' else ''
        name = zh(sp, t.get('speaker_pinyin'), S('speaker'), cls='spk-zh', tag='div')
        rows.append(f'<div class="turn" id="d{n}-{tk}"><div class="spk">{chip}{name}</div>'
                    f'<div class="tb" style="background:{bg}{bord}">{ln_mark(tk)}{line}</div></div>')
    return (subhead('对话', 'duìhuà', 'Dialogue', f'dl{n}')
            + zh(b['dialogue_title_zh'], b.get('dialogue_title_pinyin'), S('text_title'), cls='t-title')
            + en(b.get('dialogue_title_en'), 'setting-en') + '<div class="dialogue">' + ''.join(rows) + '</div>'
            + '<div class="clear"></div>' + en_foot([x.get('line_en') for x in turns]))


def b_text(b, u):
    n = u['unit_number']
    show_py = r5.render_text_pinyin(G['BOOK'], b) and S('ruby')
    wide = imgs(n, 'text', lambda e: e['placement'] == 'wide')
    scene = imgs(n, 'text', lambda e: e['placement'] == 'scene')
    # The picture opens the text, kept with the header. Where that leaves a short page, the fill
    # planner moves it down to just before turn k (tpic), so that the text starts on the page and the
    # picture heads the next one, as a typesetter floats a figure to the next page top (L1).
    ph = max([G['IMAGES'][p]['print_size_mm'][1] + 14 for p in scene] + [22])
    k_pic = plan(f'tpic-{n}')
    pic = (f'<div class="tpic" id="tp{n}">' + ''.join(fig(p, 'wide-pic') for p in wide) + ''.join(fig(p, 'fr scene-r') for p in scene)
           + '</div>') if (wide or scene) else ''
    if k_pic:
        out = [keep(header('text', kept=False))]
    else:
        out = ['<div class="keepgrp">' + header('text', kept=False) + pic + KWN + '</div>'
               if wide else keep(header('text', kept=False), ph) + pic]
    dual = bool(b.get('turns') and b.get('paragraphs_zh'))
    if dual:
        # the picture belongs to the passage: header, dialogue, then the passage under its own heading
        bar = subhead('短文', 'duǎnwén', 'Passage', f'ps{n}')
        out = [keep(header('text', kept=False), 45), dialogue_part(b, u),
               '<div class="keepgrp">' + bar + pic + KWN + '</div>' if wide else keep(bar, ph) + pic]
        k_pic = 0
    out.append(zh(b.get('title_zh'), P(b.get('title_pinyin')), S('text_title'), cls='t-title'))
    st = b.get('setting') or {}
    if st.get('zh'):
        out.append(zh(st['zh'], P(st.get('pinyin')), S('body') - 1, cls='setting-zh'))
    if st.get('en'):
        out.append(en(st['en'], 'setting-en'))
    # by eye (plan_seeds.json): the title and setting stand beside the scene, and the first turn starts below it,
    # at full width (on the next page if need be)
    below = b.get('form') == 'dialogue' and scene and not k_pic and plan(f'tclear-{n}')
    if below:
        out.append('<div class="clear brk-ok"></div>')
    foot_on = G['BOOK'] == 1
    if b.get('form') == 'dialogue' and not dual:
        turns = b.get('turns') or []
        gr = speaker_grounds(turns)
        rows = []
        for tk, t in enumerate(turns, 1):
            if k_pic == tk:
                rows.append(pic)
            sp = t.get('speaker_zh', '')
            line = zh(t.get('line_zh'), t.get('line_pinyin') if show_py else None, S('text'), cls='tline')
            if S('ruby'):
                # the turn beside the scene is set to the width left of it (its tint never runs under the picture),
                # and the next one starts below the picture
                beside = scene and not below and (k_pic or 1)
                mr = f';margin-right:{sum(G["IMAGES"][p]["print_size_mm"][0] for p in scene) + 5}mm' if beside == tk else ''
                clr = ' style="clear:both"' if beside and beside == tk - 1 else ''
                av = G['SPEAKER_IMG'].get(sp)
                chip = fig(av) if av else ''
                bg, ring = gr.get(sp, (NEUTRAL['paper2'], NEUTRAL['rule']))
                bord = f';border:.75pt solid {ring}' if ring != 'none' else ''
                name = zh(sp, t.get('speaker_pinyin'), S('speaker'), cls='spk-zh', tag='div')
                rows.append(f'<div class="turn" id="t{n}-{tk}"{clr}><div class="spk">{chip}{name}</div>'
                            f'<div class="tb" style="background:{bg}{bord}{mr}">{ln_mark(tk) if foot_on else ""}{line}</div></div>')
            else:
                rows.append(f'<div class="turn turn-s" id="t{n}-{tk}"><div class="spk"><div class="spk-zh hz {kcls(S("speaker"))}" lang="zh-Hans">{esc(sp)}</div></div>'
                            f'<div class="tb-s">{line}</div></div>')
        out.append('<div class="dialogue">' + ''.join(rows) + '</div>')
    else:
        pys = b.get('paragraphs_pinyin') or []
        out.append('<div class="prose">')
        for k, z in enumerate(b.get('paragraphs_zh') or [], 1):
            if k_pic == k:
                out.append(pic)
            paras = b.get('paragraphs_zh')
            mark = ln_mark(k) if foot_on and b.get('paragraphs_en') else ''
            out.append(f'<div id="t{n}-{k}">' + mark + zh(z, pys[k - 1] if show_py and k - 1 < len(pys) else None, S('text'), cls='para') + '</div>')
        out.append('</div>')
    out.append('<div class="clear"></div>')
    if foot_on:       # the faithful English of the text just printed (line_en or paragraphs_en)
        out.append(en_foot([t.get('line_en') for t in b.get('turns') or []] if b.get('form') == 'dialogue' and not dual
                           else b.get('paragraphs_en') or []))
    out.append(after_tasks(b.get('after_tasks')))
    return ''.join(out)


def glossary(rows, cols=2):
    if not rows:
        return ''
    return f'<div class="terms tc{cols}">' + ''.join(
        f'<div class="term">{hz(x.get("zh"), "g-zh", S("voc_w"), beside=x.get("pinyin"))} <span class="g-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span> '
        f'<span class="g-en" lang="en-AU">{esc(x.get("en"))}</span></div>' for x in rows) + '</div>'


HALF_PAGE = 120       # mm: a box under about half the text block (45 %) never breaks (L4)


def mh(key):
    """Measured height in mm of an element laid out alone (measure()), or None before measuring."""
    return G.get('MH', {}).get(key)


def bxc(key):
    """Break class of a framed or tinted box: 'bx-keep' (never breaks) when it is shorter than half a
    page, else 'bx-break': it may break between its parts, each fragment closed at the page foot and
    reopened at the head with its own top edge (box-decoration-break: clone), and the running head
    of the next page says 续 (L4, L15)."""
    h = mh(key)
    if plan('brk-' + key) == 1:          # by eye (plan_seeds.json)
        return 'bx-break'
    return 'bx-keep' if h is not None and h < HALF_PAGE else 'bx-break'



def boxed(key, head, box, first_mm=30):
    """A block header with its box: a short box and its header move as one; a long box keeps only its
    first part (first_mm) with the header."""
    if bxc(key) == 'bx-keep':
        return f'<div class="keepgrp">{head}{box}</div>'
    return keep(head, first_mm) + box


def b_culture(b, u):
    n = u['unit_number']
    ids = imgs(n, 'culture')
    scene = [p for p in ids if G['IMAGES'][p]['placement'] in ('scene', 'wide') or big_size(p)]
    pics = ''.join(fig(p, size=big_size(p)) for p in ids)
    side_cls = 'cside-col' if scene else 'cside-third'
    side = f'<div class="cside {side_cls}">{pics}</div>' if ids else ''
    body = zh(b.get('body_zh'), P(b.get('body_pinyin')), S('cult'), cls='cbody')
    # Book 4 sets the English in two columns; not beside a floated picture (run 4: WeasyPrint does not narrow
    # a multi-column box beside a float, so its second column ran under the picture), i.e. not when the
    # fill planner opens the box with its Chinese text and floats the picture beside the English
    beside = bool(ids) and plan(f'cpic-{n}') and bxc(f'cul{n}') == 'bx-break'
    en_cls = 'en-body cen' + ('' if S('ruby') or beside else ' cen2')
    rest = en(b.get('body_en'), en_cls)
    gl = b.get('glossed') or []
    # three columns in Book 4, and in Book 1 when the box glosses 8 or more words (layout review 3, B1 p59)
    cols = 3 if not S('ruby') or len(b.get('terms') or []) + len(gl) >= 8 else 2
    rest += glossary(b.get('terms'), cols)
    if gl:
        rest += glossary(gl, cols)
    ph = max([(big_size(p) or G['IMAGES'][p]['print_size_mm'])[1] + 14 for p in ids[:1]] + [22])
    key = f'cul{n}'
    if plan(f'cpic-{n}') and bxc(key) == 'bx-break':
        # the fill planner: the box opens with its Chinese text, the picture beside the English (L1)
        box = f'<div class="culture box-tint edge {bxc(key)}" id="m-{key}">{body}{side}{rest}<div class="clear"></div></div>'
        ph = 30
    elif len(ids) > 1 and bxc(key) == 'bx-break':
        # run 4 layout review (B1 p72): a column of stacked pictures that crosses a page kept the first
        # page's x on the facing page and ran into the gutter. Each picture floats on its own: the first
        # beside the Chinese, the next beside the English, so a float that starts on the next page is
        # placed on that page.
        one = lambda p: f'<div class="cside {side_cls}">{fig(p, size=big_size(p))}</div>'
        PLACED.subtract(ids)      # the column built above was not used
        box = (f'<div class="culture box-tint edge {bxc(key)}" id="m-{key}">{one(ids[0])}{body}'
               + ''.join(one(p) for p in ids[1:]) + f'{rest}<div class="clear"></div></div>')
    else:
        box = f'<div class="culture box-tint edge {bxc(key)}" id="m-{key}">{side}{body}{rest}<div class="clear"></div></div>'
    return boxed(key, header('culture', kept=False), box, ph)


# --- exercises ------------------------------------------------------------
def label_mm(s, pt):
    """The printed width of a label in learner Chinese: Kai characters (and full-width punctuation) at one
    em each, a Latin run in the pinyin or English face at its size inside Kai (.kpy .8 em, .ken .85 em;
    kai_wrap)."""
    w = 0.0
    for m in re.finditer(r"(" + _LAT + r"[^\u3000-\uffff]*)|(.)", _html.unescape(s or '')):
        if m.group(1):
            run = m.group(1).rstrip()
            w += py_mm(run, pt * (.8 if _TONED.search(run) else .85)) + (pt * .3528 * .3 if run != m.group(1) else 0)
        elif m.group(2) >= '\u2e80':
            w += pt * 0.3528
        else:
            w += pt * 0.3528 * .5
    return w


def balanced_rows(ws, avail):
    """run 6b (L18): how a set of tiles, chips or picture cards (outer widths ws, margins included) splits
    into rows within avail mm: one row when it fits; else the fewest rows of equal count (the last row may
    hold one fewer), so that no tile, chip or card stands alone on a row (5 + 5, not 9 + 1; 4 + 3, not
    6 + 1; 2 + 2, not 3 + 1). Returns the lists of indices a row."""
    n = len(ws)
    rows, cur = 1, 0.0
    for w in ws:
        if cur and cur + w > avail:
            rows, cur = rows + 1, 0.0
        cur += w
    if rows <= 1:
        return [list(range(n))]
    for r in range(rows, n + 1):
        sizes = [n // r + (1 if k < n % r else 0) for k in range(r)]
        ch, k0 = [], 0
        for z in sizes:
            ch.append(list(range(k0, k0 + z)))
            k0 += z
        if all(sum(ws[j] for j in c) <= avail for c in ch):
            return ch
    return [[k] for k in range(n)]


def join_rows(parts, ch):
    return '<br>'.join(''.join(parts[j] for j in c) for c in ch)


def opt_tiles(opts, pys, swatch=False, cls='', avail=None, ens=None, letters=False):
    """ens: the English under each tile (options_en), for the item a first-visit child does (hand-off 28, §4)."""
    ens = ens or []
    tiles, ws = [], []
    st = S('stem')
    if any(any(need(o)) for k, o in enumerate(opts) if not (k < len(pys) and pys[k])):
        # a tile without authored pinyin holds a character not yet taught: every tile of the set shows its pinyin
        pys = [pys[k] if k < len(pys) and pys[k] else pinyin_line(o) if any(need(o)) else ' ' for k, o in enumerate(opts)]
    for k, o in enumerate(opts):
        sw = f'<span class="sw" style="background:{SWATCH[o]}"></span>' if swatch and o in SWATCH else ''
        p = pys[k] if k < len(pys) else ''
        lt = f'<span class="opt-l" lang="en-AU">{chr(65 + k)}</span>' if letters and not re.match('[A-F] ', o) else ''
        tiles.append(f'<span class="tile {cls}">{lt}{sw}{hz(o, "tile-zh", st, beside=p)}'
                     + (f'<span class="tile-py" lang="zh-Latn-pinyin">{esc(p) if p.strip() else NBSP}</span>' if p else '')
                     + (f'<span class="tile-en" lang="en-AU">{esc(ens[k])}</span>' if k < len(ens) else '') + '</span>')
        # a tile: its content (at least 14 mm, WeasyPrint sets min-width on the content), padding 3 mm,
        # border .42 mm, margin 1.5 mm
        cw = max(label_mm(o, st) + (4.5 if sw else 0), py_mm(p, 8.5) if p else 0, py_mm(ens[k], 8.5) if k < len(ens) else 0)
        ws.append(max(14 if 'ctile' not in cls else 11, cw + .5 + (5 if lt else 0)) + 3.42 + 1.5)
    if avail is None:
        avail = W('full') - hang() - 1
    return '<div class="tiles">' + join_rows(tiles, balanced_rows(ws, avail)) + '</div>'


def card_labels(opts, pys):
    """The word under each picture card, with its pinyin (round 10: a picture never stands for a printed option)."""
    if any(any(need(o)) for k, o in enumerate(opts) if not (k < len(pys) and pys[k])):
        pys = [pys[k] if k < len(pys) and pys[k] else pinyin_line(o) if any(need(o)) else '' for k, o in enumerate(opts)]
    out = []
    for k, o in enumerate(opts):
        p = pys[k] if k < len(pys) else ''
        zh_ = hz(o, 'tile-zh', S('body') - 1, beside=p) if re.search('[\u4e00-\u9fff]', o) else f'<span class="pc-lat">{esc(o)}</span>'
        out.append(f'<span class="pclab">{zh_}' + (f'<span class="tile-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '') + '</span>')
    return out


def card_strip_ids(n, i):
    """The picture cards of a listen-and-point item, when every option has one (a picture-card strip)."""
    opts = i.get('options') or []
    ids = [G['OPT_IMG'].get((n, i['n'], o)) for o in opts]
    if opts and all(ids) and all(G['IMAGES'][c]['placement'] == 'card' for c in ids):
        return ids
    return None


CARD_MM, CARD_GAP, CARD_FLOOR = 26.0, 2.4, 18.0      # mm: a picture card, the gap after it, the least it shrinks to


def strip_options(nc):
    """The ways a strip of nc picture cards can be set smaller (layout review 4, B2): its height now, and
    for each row count the largest card that fits the item's width, with 1.5 mm gaps (1 mm when only
    that keeps the card at the 18 mm floor): [(rows, cards a row, gap, largest card)]."""
    A = W('full') - hang()
    per0 = max(1, int((A + CARD_GAP) // (CARD_MM + CARD_GAP)))
    r0 = math.ceil(nc / per0)
    out = []
    for r in range(1, r0 + 1):
        per = math.ceil(nc / r)
        for g in (1.5, 1.0):
            smax = min(CARD_MM, math.floor((A - (per - 1) * g) / per * 10) / 10)
            if smax >= CARD_FLOOR:
                out.append((r, per, g, smax))
                break
    return r0 * (CARD_MM + CARD_GAP), out


def item_is_wide(i, n):
    kind = i.get('kind')
    opts = i.get('options') or []
    stems = [s for s in as_list(i.get('stem_zh'))]
    if imgs(n, 'exercises', lambda e: re.match(rf'^exercises item {i["n"]} \(', e['anchor'])):
        return True
    what, arg = item_space(i, n)
    if what == 'tally' and arg[0] >= 4 or is_pairing(i) or (kind == 'match' and not i.get('pairs')):
        return True
    if kind == 'find_radical':
        return len(opts) > 8
    if kind == 'listen_point':
        # run 4: rows the child circles in (tone rows printed as pinyin), or a few short word tiles, fit a
        # half column, so the item pairs with its neighbour instead of standing alone with blank beside it
        if card_strip_ids(n, i):
            return True
        pyrows = stems and all(isinstance(x, str) and not re.search(r'[\u4e00-\u9fff]', x) and len(x) <= 24 for x in stems)
        few = not stems and len(opts) <= 6 and sum(hanlen(o) for o in opts) <= 12
        return not ((pyrows and not opts) or few)
    if kind in ('reorder', 'write_sentence', 'write_paragraph', 'draw_label'):
        return True
    if kind == 'match':
        # layout review 3 (B4 p128): a 连一连 whose meanings would wrap in a half column goes full width,
        # where every meaning takes one line
        return len(i.get('pairs') or []) > 10 or match_geom(i) is None
    if kind == 'listen_answer':
        return len(opts) > 6
    if kind == 'read_answer':
        passage = i.get('stem_zh') if isinstance(i.get('stem_zh'), str) else ''
        return (len(as_list(i.get('questions_zh'))) > 3 or hanlen(passage) > 40 or bool(i.get('passages'))
                or bool(i.get('questions_en')))
    if kind == 'choose' and S('ruby') and any(isinstance(s, str) and stem_mm(s) > W('col') - 3 - hang() - SUBIND for s in stems):
        return True             # round 10: a stem that would wrap in a half column
    if kind == 'fill_blank':
        return any(isinstance(s, str) and hanlen(s) > S('narrow_stem') for s in stems)
    if kind == 'true_false':
        # L19 (layout review 2): in a half column the 对/不对 boxes leave room for only a few characters;
        # a statement that would wrap takes the full width instead of breaking into one-character lines
        labels = opts if len(opts) == 2 else []
        boxw = (sum(hanlen(o) for o in labels) * S('body') * 0.3528 + 13) if labels else 9
        fit = (W('col') - hang() - SUBIND - boxw - 6) / (S('stem') * 0.3528)
        return any(isinstance(s, str) and hanlen(s) > fit for s in stems)
    return False


MATCH_ML, MATCH_MD, MATCH_GAP = 26.0, 5.0, 18.0      # mm: the 连一连 columns (left words, dots, gap)


def mean_mm(t):
    """Width of a 连一连 meaning in mm: English in the label face, Chinese in Kai one step larger (L11)."""
    t = t or ''
    cjk = sum(1 for c in t if _is_han(c) or c in '，。、；：？！（）')
    pt = S('prompt_en')
    zpt = max(10 if G['BOOK'] <= 2 else 9, pt * (1.25 if G['BOOK'] <= 2 else 1.2))
    return cjk * zpt * 0.3528 + py_mm(''.join(c for c in t if not (_is_han(c) or c in '，。、；：？！（）')), pt) * 1.1


def match_geom(i):
    """The half-column geometry of a 连一连: (left column, gap) in mm, or None when a meaning would wrap.
    The usual columns first; then the left column fitted to its words and a 12 mm gap (layout review 3:
    such a match may sit at half width beside the item before it)."""
    pairs = i.get('pairs') or []
    need = max((mean_mm(p.get('right')) for p in pairs), default=0)
    body = W('col') - hang() - 2 * MATCH_MD - 1.5 - 1
    if need <= body - MATCH_ML - MATCH_GAP:
        return MATCH_ML, MATCH_GAP
    ml = max(12.0, round(max((hanlen(p.get('left')) for p in pairs), default=2) * S('stem') * 0.3528 + 4, 1))
    if need <= body - ml - 12:
        return ml, 12.0
    return None


def ex_pics(i, n):
    return imgs(n, 'exercises', lambda e: re.match(rf'^exercises item {i["n"]} \(', e['anchor']))


SIDE_GRID = ('read_answer', 'write_sentence', 'reorder', 'listen_answer')     # kinds whose sub-items carry grids or lines


def _li_mm(h, w):
    """A rough height (mm) of one sub-item of an exercise at width w: its text lines, grid rows and ruled lines."""
    st = S('stem')
    txt = re.sub(r'<rt[^>]*>.*?</rt>|<span class="rt"[^>]*>.*?</span>|<[^>]+>', '', h)
    han = sum(1 for c in txt if _is_han(c) or c in '，。、；：？！“”（）')
    lat = sum(1 for c in txt if c.isascii() and c.isalpha())
    line = st * 0.3528 * (1.75 if S('ruby') else 1.6) + (rt_pt(st) * 0.3528 + 0.8 if S('ruby') and han else 0)
    nl = max(1, math.ceil((han * st * 0.3528 + lat * 1.6) / max(20, w - SUBIND)))
    return nl * line + h.count('class="tzrow"') * (S('box') + 0.27) + h.count('<span></span>') * 9 * (h.count('enlines') > 0) + 2.4


# How a task is answered (John, 31 Dec 2026): oral = said, pointed to or acted; the others name the mark the
# child makes. answer_check.py holds each kind to its modes and the instruction to the matching verb.
VALID_RESPONSE_UI = ('mixed', 'none', 'oral', 'blank', 'trace', 'grid', 'circle', 'tick', 'line', 'letter', 'number', 'draw', 'colour')


def resolve_response_ui(item, default='grid'):
    """Return the explicit response_ui (one of VALID_RESPONSE_UI) or a safe default."""
    raw = (item.get('response_ui') or '').strip().lower()
    if raw in VALID_RESPONSE_UI:
        return 'none' if raw == 'oral' else raw          # said, pointed to or acted: nothing to write on
    if item.get('answer_lang') == 'en' and default == 'grid':
        return 'blank'
    return default


def ex_body(i, n, width):
    """The body of an exercise item. Run 4: in a full-width item, a picture of the scene or inset size stands
    at the right of the body (a two-cell row), not alone at half width with blank paper beside it; the body
    beside it is set to the narrower measure. Where the sub-items carry grids or ruled lines, only the first
    sub-items that reach about the picture's height stand beside it; the rest follow at the full width."""
    side = ([p for p in ex_pics(i, n) if G['IMAGES'][p]['placement'] in ('scene', 'inset')]
            if width > 100 and plan(f'noside-x{n}-{i["n"]}') != 1 else [])
    spw = plan(f'spw-x{n}-{i["n"]}') or 1          # by eye (plan_seeds.json): the scale of the picture beside the questions
    size = {p: tuple(round(x * spw, 1) if spw != 1 else x for x in G['IMAGES'][p]['print_size_mm']) for p in side}
    # run 6 (B1 p80): the fill planner may set an item's one wide picture at two-thirds of the measure
    # beside its short sub-items (wside), same aspect, when that brings the item up onto a short page
    wpics = [p for p in ex_pics(i, n) if G['IMAGES'][p]['placement'] == 'wide']
    if (width > 100 and not side and len(wpics) == 1 and len(ex_pics(i, n)) == 1 and plan(f'wside-x{n}-{i["n"]}') == 1
            and not G['IMAGES'][wpics[0]].get('panels')):          # a panel strip stays over its cards
        p = wpics[0]
        w0, h0 = G['IMAGES'][p]['print_size_mm']
        wv = round(W('two3') - hang(), 1)
        longest = max([label_mm(x.replace('＿＿', '（　　）'), S('stem')) for x in as_list(i.get('stem_zh')) if isinstance(x, str)] + [0])
        wv = max(85.0, min(wv, round(width - 4 - longest - SUBIND - 3, 1)))      # round 10: no stem wraps beside the picture
        if reorder_tiles_only(i):
            wv = 100.0          # run 6: a 排一排's tiles need about 67 mm beside the picture (3-4 rows)
        side, size = [p], {p: (wv, round(h0 * wv / w0, 1))}
    wv_side = bool(side) and side[0] in wpics
    if not side:
        return ex_body_core(i, n, width)
    tops = ''.join(fig(p, 'ex-wide') for p in ex_pics(i, n) if p not in side)
    pw = max(size[p][0] for p in side)
    ph = sum(size[p][1] + 2 for p in side)
    wc = round(width - pw - 4, 1)
    narrow = ex_body_core(i, n, wc, skip=True).replace(PRE, '')
    below = ''
    if i.get('kind') in SIDE_GRID and re.search(r'<li class="si[ "]', narrow):
        full = ex_body_core(i, n, width, skip=True).replace(PRE, '')
        def parts(h):
            a = h.index('<ol class="stems')
            b = h.index('>', a) + 1
            e = h.rindex('</ol>')
            return h[:a], [x for x in re.split(r'(?=<li class="si[ "])', h[b:e]) if x], h[e + 5:]
        pre_n, lis_n, tail_n = parts(narrow)
        _, lis_f, tail_f = parts(full)
        if wv_side and reorder_tiles_only(i) and len(lis_n) == 1 and '<div class="rtiles' in lis_n[0]:
            # run 6: the tiles stand beside the picture; the answer grid follows at the full width
            def cut(li):
                a = li.index('<div class="rtiles')
                b = li.index('</div>', a) + 6
                return li[:b], li[b:]
            tl, _ = cut(lis_n[0])
            _, gr = cut(lis_f[0])
            return (f'<table class="exside"><tr><td class="exs-b">{pre_n}<ol class="stems nosub">{tl}</li></ol></td>'
                    f'<td class="exs-p" style="width:{pw}mm">' + ''.join(fig(p, size=size[p]) for p in side)
                    + f'</td></tr></table><ol class="stems nosub"><li class="si">{gr}</ol>{tail_f}')
        used = _li_mm(pre_n, wc) if pre_n else 0
        k = 0
        while k < len(lis_n) and (k == 0 or used + _li_mm(lis_n[k], wc) <= ph + 6):
            used += _li_mm(lis_n[k], wc)
            k += 1
        narrow = pre_n + '<ol class="stems">' + ''.join(lis_n[:k]) + '</ol>'
        if k < len(lis_f):
            below = '<ol class="stems">' + ''.join(lis_f[k:]) + '</ol>' + tail_f
        else:
            narrow += tail_n
    pics = ''.join(fig(p, size=size[p] if size[p] != tuple(G['IMAGES'][p]['print_size_mm']) else None) for p in side)
    # run 6 (B1 U8 item 2): a wide picture above a picture-beside-body row is a part of its own; an item the
    # fill planner lets break keeps that picture with its head (PRE) and may break before the row
    return (tops + (PRE if tops else '') + f'<table class="exside"><tr><td class="exs-b">{narrow}</td>'
            f'<td class="exs-p" style="width:{pw}mm">{pics}</td></tr></table>' + below)


def pic_cell(p):
    """The small picture before the word of a picture match: a drawn icon (pairs[].icon) or a picture of the book (pairs[].pic)."""
    if p.get('pic'):
        return f'<td class="mpic mpic-p">{fig(p["pic"], "mpic-f", size=(15, 15))}</td>'
    return f'<td class="mpic">{icon(p["icon"], "ic-pic")}</td>' if p.get('icon') else ''


def left_py(p):
    """The reading beside the word of a picture match: a child on a first visit has met none of the characters."""
    return (f' <span class="mpy" lang="zh-Latn-pinyin">{esc(p["left_pinyin"])}</span>') if p.get('left_pinyin') and S('ruby') else ''


def example_html(i, st):
    """R6: the model sentences of an item, apart from the numbered sub-items; and the words to copy, if any."""
    out = ''
    ex = [] if models_per_line(i) else i.get('example_zh') or []
    if ex:
        py = (i.get('example_pinyin') or []) if S('ruby') else []
        out += ('<table class="eg"><tr><td class="eg-t">' + tag2('例子') + '<span class="eg-en" lang="en-AU">Example</span></td><td>'
                + ''.join(zh(x, py[k] if k < len(py) and py[k] else None, st) for k, x in enumerate(ex)) + '</td></tr></table>')
    bank = i.get('bank_zh') or []
    if bank:
        py = (i.get('bank_pinyin') or []) if S('ruby') else []
        out += ('<div class="wbank">' + ''.join(zh(x, py[k] if k < len(py) else None, st - 1, tag='span', cls='wb')
                                                for k, x in enumerate(bank)) + '</div>')
    return out


def models_per_line(i):
    """A write item whose lines each have their own pattern has one model a line (EXAMPLE_STEM_ALIGN): the model
    then stands on its own line, not in one box above line (1)."""
    ex, st = i.get('example_zh') or [], as_list(i.get('stem_zh'))
    return i.get('kind') == 'write_sentence' and len(st) > 1 and len(ex) == len(st)


def line_model(i, k, st):
    py = (i.get('example_pinyin') or []) if S('ruby') else []
    return ('<div class="eg-line">' + zh(i['example_zh'][k], py[k] if k < len(py) else None, st - 1, cls='egl',
                                         lead=f'<span class="mdl">{tag2("例子")}</span>') + '</div>')


def reply_html(r, width, st):
    """R3: how one reading question is answered: tick one printed choice, or write the word in its squares."""
    if r['by'] == 'write':
        after = f'<span class="wr-a">{hz(r["after"], "", st)}</span>' if r.get('after') else ''
        return f'<div class="wr-r">{boxes(hanlen(r["key"]), width)}{after}</div>'
    return '<div class="treply">' + ''.join(
        '<span class="tk">' + tick() + (zh(o, None, st - 1, tag='span', cls='hz') if re.search('[\u4e00-\u9fff]', o)
                                        else f'<span class="tk-en" lang="en-AU">{esc(o)}</span>') + '</span>'
        for o in r['options']) + '</div>'


def stroke_line(s, k, i, st):
    """The head of a tracing row: each character with its strokes, one more in each cell, and (stroke_count_box) a box for
    the number of strokes the child counts. The squares to trace and write follow it."""
    groups = ''.join(f'<span class="sgrp">{hz(c, "", st)} {stroke_steps(c, 5.6)}</span>'
                     for c in s if '\u4e00' <= c <= '\u9fff')
    # the reading stands beside 笔: a ruby over it would make each of ten rows a line taller
    count = (f'<span class="scount"><span class="sbox"></span>{hz("笔", "", st, beside="bǐ")} <span class="mpy" lang="zh-Latn-pinyin">bǐ</span></span>'
             if i.get('stroke_count_box') else '')
    return f'<div class="sline">{subn(k + 1)}{groups}{count}</div>'


def chip_rows(stems, spy, st):
    """Rows of colour words to circle in (一：红色　黄色 …): each word a light chip, every other row tinted, so six rows of
    six words do not read as one wall (John, 2 Jan 2027). None where the rows are of another kind."""
    rows = []
    for k, x in enumerate(stems):
        m = re.fullmatch(r'([一二三四五六七八九十]：)((?:\S色[\s\u3000]*){5,})', x if isinstance(x, str) else '')
        if not m:
            return None
        words = m.group(2).split()
        py = (spy[k] if k < len(spy) and spy[k] else '').replace(':', ' ').replace('：', ' ').split()
        if len(py) != len(words) + 1:       # the label's reading, then one a word; none where the line has no Pinyin
            py = [None] * (len(words) + 1)
        rows.append(((m.group(1), py[0]), list(zip(words, py[1:]))))
    return '<table class="chiprows">' + ''.join(
        f'<tr><td class="chl">{subn(k + 1)}{zh(lab, lpy, st, tag="span")}</td><td>'
        + ''.join(f'<span class="cchip">{zh(w, wpy, st, tag="span")}</span>' for w, wpy in words) + '</td></tr>'
        for k, ((lab, lpy), words) in enumerate(rows)) + '</table>'


def colour_row(s, st):
    """第一排：三　三　三 — the label, then one box round each number, to colour."""
    m = re.fullmatch(r'(第.排)：((?:[一二三四五六七八九十][\s\u3000]*)+)', s or '')
    if not m:
        return None
    return (f'<table class="crow"><tr><td class="cr-l">' + zh(m.group(1) + '：', None, st, tag='span') + '</td>'
            + ''.join(f'<td class="cbox">{hz(c, "", st + 4)}</td>' for c in re.findall(r'\S', m.group(2))) + '</tr></table>')


def ex_body_core(i, n, width, skip=False):
    kind = i.get('kind')
    opts = i.get('options') or []
    opy = i.get('options_pinyin') or [] if S('ruby') else []
    stems = as_list(i.get('stem_zh'))
    spy = as_list(i.get('stem_pinyin')) if S('ruby') else []
    st = S('stem')
    out = []
    more = max(0, plan(f'grow-x{n}-{i["n"]}')) if kind in GRID_KINDS else 0      # a row more a sentence (layout review 3)
    # run 6: the fill planner may give only the last gl sub-items a row (or a ruled line) more, when a row more
    # for every sub-item does not fit the space at the page foot
    gl = max(0, plan(f'growl-x{n}-{i["n"]}') or 0)

    def mk(k, tot):
        return more + (1 if tot - k <= gl else 0)

    def enl(k, tot, base):
        last = plan(f'enlast-x{n}-{i["n"]}') if k == tot - 1 else 0        # by eye: fewer lines under the last, shortest answer
        return '<div class="enlines">' + '<span></span>' * (base - last + (1 if tot - k <= gl else 0)) + '</div>'

    pre_x, post_x = other_fields(i, n, width, spy)

    # a card-size picture of a read_answer with labelled panels stands in a panel (below), not alone above it
    inpanel = [p for p in ex_pics(i, n) if kind == 'read_answer' and i.get('passages')
               and G['IMAGES'][p]['placement'] in ('card', 'avatar')]
    for iid in ([] if skip else ex_pics(i, n)):
        if iid not in inpanel:
            sc = plan(f'wsc-x{n}-{i["n"]}')          # round 10: the planner may set a wide picture a little smaller
            wv = round((W('full') - hang()) * sc, 1) if isinstance(sc, float) and sc > 0 and G['IMAGES'][iid]['placement'] == 'wide' else 0
            out.append(f'<div class="wsc">{fig(iid, size=(wv, 0))}</div>' if wv else fig(iid, 'ex-wide'))
    out.append(pre_x)
    out.append(example_html(i, st))
    lines_ = item_space(i, n)[1] if item_space(i, n)[0] == 'lines' else 0
    if kind == 'listen_point':
        card_ids = card_strip_ids(n, i)
        labs = card_labels(opts, opy)
        pc = plan(f'pcs-x{n}-{i["n"]}')
        if card_ids and isinstance(pc, list):
            # layout review 4 (B2): the fill planner set the strip smaller (18 mm floor) so the next item
            # fits; rows are balanced (5 + 5, not 9 + 1) and the gaps sit only between cards
            sz, nr, g = pc
            per = math.ceil(len(card_ids) / nr)
            rows = [card_ids[k:k + per] for k in range(0, len(card_ids), per)]
            out.append('<div class="cardstrip cs-fit">' + ''.join(
                f'<div class="pcrow" style="margin-bottom:{g}mm">' + ''.join(
                    f'<span class="pcard" style="margin:0 {0 if k == len(r) - 1 else g}mm 0 0">'
                    f'{fig(c, size=(sz, sz), shrunk=True)}{labs[card_ids.index(c)]}</span>' for k, c in enumerate(r)) + '</div>'
                for r in rows) + '</div>')
        elif card_ids:
            # round 10: up to eight cards stand in one row when they stay 20 mm wide or more (with their words under
            # them two rows took a third of a page)
            nc, A = len(card_ids), width - 1
            one = min(CARD_MM, math.floor((A - (nc - 1) * 1.5) / nc * 10) / 10)
            fit1 = one if 20 <= one < CARD_MM or (one == CARD_MM and nc * (CARD_MM + CARD_GAP) > A) else None
            if plan(f'pc2-x{n}-{i["n"]}') == 1:
                fit1 = None          # the planner: two rows at full size fill the page better
            if fit1:
                card_html = [f'<span class="pcard" style="margin:0 {0 if k == nc - 1 else 1.5}mm 1mm 0">{fig(c, size=(fit1, fit1), shrunk=True)}{labs[k]}</span>'
                             for k, c in enumerate(card_ids)]
                out.append('<div class="cardstrip nowr">' + ''.join(card_html) + '</div>')
            # run 6b (L18): rows of picture cards balanced (4 + 3, not 6 + 1)
            ws = [G['IMAGES'][c]['print_size_mm'][0] + CARD_GAP for c in card_ids]
            if not fit1:
                out.append('<div class="cardstrip">' + join_rows([f'<span class="pcard">{fig(c)}{labs[k]}</span>' for k, c in enumerate(card_ids)],
                                                                 balanced_rows(ws, width - hang() - 1)) + '</div>')
        elif opts and all(re.fullmatch('[A-F]', o) for o in opts) and len(ex_pics(i, n)) == 1:
            # the letters stand under the parts of the item's one wide picture, in its width
            iid = ex_pics(i, n)[0]
            sc = plan(f'wsc-x{n}-{i["n"]}')
            pw = (W('full') - hang()) * sc if isinstance(sc, float) and sc > 0 else min(G['IMAGES'][iid]['print_size_mm'][0], width)
            out.append(f'<table class="letters" style="width:{pw:.1f}mm"><tr>' + ''.join(f'<td><span class="tile">{hz(o, "tile-zh", st)}</span></td>' for o in opts) + '</tr></table>')
        elif opts:
            out.append(opt_tiles(opts, opy, swatch=(G['BOOK'] == 1 and n == 3), avail=width - hang() - 1, ens=i.get('options_en')))
        chips_ = chip_rows(stems, spy, st) if stems and G['BOOK'] == 1 else None
        if chips_:
            out.append(chips_)
        elif stems:      # run 4: rows the child circles in (tone rows, picture-word rows)
            rr = []
            for k, x in enumerate(stems):
                x = x if isinstance(x, str) else ' '.join(x)
                # L6: a row numbered ① in the content takes the series' sub-item form (1), like every other sub-item
                x = re.sub(r'^[①-⑳][\s\u3000]*', '', x)
                lead = subn(k + 1)
                if re.search(r'[\u4e00-\u9fff]', x):
                    rr.append('<li class="si">' + zh_lines(x, spy[k] if k < len(spy) else None, st, cls='sub', lead=lead, row=True) + '</li>')
                else:      # pinyin-only rows (tones): printed as pinyin, not as learner Chinese
                    rr.append(f'<li class="si"><p class="pyl stem-py tone-row sub" lang="zh-Latn-pinyin">{lead}{esc(x)}</p></li>')
            # short rows to circle in (four colour words) stand two by two, as the tone rows do
            tones = len(rr) >= 6 and width > 100 and (all('tone-row' in x for x in rr)
                                                       or all(hanlen(x) <= 8 for x in stems))
            out.append(f'<ol class="stems{" two" if tones else ""}">' + ''.join(rr) + '</ol>')
    elif kind == 'listen_answer' and is_pairing(i):
        out.append(pairing_table(i, n, width))
    elif kind == 'listen_answer' and i.get('tick_each'):
        # one choice a question: every question has its own row of names to tick
        # the column of names states its width: with Pinyin it is measured without its ruby and runs off the page
        wide = (f' style="width:{round(sum(label_mm(o, st) + 8 for o in opts), 1)}mm"' if S('ruby') else '')
        out.append('<table class="tft tick3">' + ''.join(
            f'<tr class="tf"><td class="tf-s">{zh(q, qpy_, st, cls="sub", lead=subn(k + 1))}</td><td class="tfbox"{wide}>'
            + ''.join(tick() + zh(o, opy[j] if j < len(opy) else None, st, cls='hz', tag='span') + ' ' for j, o in enumerate(opts)) + '</td></tr>'
            for k, (q, qpy_) in enumerate(zip(i['questions_zh'], i.get('questions_pinyin') or [None] * 9))) + '</table>')
    elif kind == 'listen_answer':
        nbox = item_space(i, n)[0] == 'nbox'
        shown = resolve_response_ui(i, default='none' if opts else 'grid') != 'none' or G['BOOK'] != 1
        qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin')) if S('ruby') else []
        qrows = [f'<li class="si">' + zh(q, qpy[k] if k < len(qpy) else None, st, cls='sub' if len(qs) > 1 else '',
                                          lead=subn(k + 1) if len(qs) > 1 else '') + '</li>' for k, q in enumerate(qs)]
        if opts:      # the options serve every question, so they sit between the instruction and (1) (L7)
            chips = []
            pics = [G['OPT_IMG'].get((n, i['n'], o)) for o in opts]
            # run 6 (L18, B1 U8 item 3): picture chips that do not fit one row at the usual 3.5 mm gap first
            # close up to 1.5 mm; if they still do not fit, the rows are balanced (3 + 3, not 5 + 1)
            # run 6b: the chip's width is its picture's or its label's (tick circle, label), whichever is
            # wider, and rows are balanced for every option set (balanced_rows), plain or with pictures
            gap, ch = None, None
            A = width - hang() - 1
            if any(any(need(o)) for k, o in enumerate(opts) if not (k < len(opy) and opy[k])):
                opy = [opy[k] if k < len(opy) and opy[k] else pinyin_line(o) if any(need(o)) else '' for k, o in enumerate(opts)]
            cws, psz = [], None
            if any(pics) and width > 100:
                # round 10: picture chips all in one row when each picture stays 19 mm or more
                sz = math.floor((A - 1.5 * len(opts)) / len(opts) * 10) / 10 - .1
                if 19 <= sz < CARD_MM:
                    psz = (sz, sz)
            for k, o in enumerate(opts):
                lw = 5.8 + label_mm(o, st) + .5
                p = opy[k] if k < len(opy) else ''
                cws.append(max(psz[0] if psz and pics[k] else G['IMAGES'][pics[k]]['print_size_mm'][0] if pics[k] else 0, 0 if psz else lw, py_mm(p, 8.5) if p else 0))
            if sum(cws) + 3.5 * len(opts) > A:
                if any(pics) and sum(cws) + 1.5 * len(opts) <= A:
                    gap = 1.5
                else:
                    ch = balanced_rows([w + 3.5 for w in cws], A)
            for k, o in enumerate(opts):
                iid = pics[k]
                pic = fig(iid, size=psz, shrunk=bool(psz)) if iid else ''
                p = opy[k] if k < len(opy) else ''
                st_ = f' style="margin-right:{gap}mm"' if gap is not None else ''
                if gap is not None and k == len(opts) - 1:
                    st_ = ' style="margin-right:0"'
                chips.append(f'<span class="ochip"{st_}>{pic}<span class="oc-row">{'' if nbox or not shown else '<span class="tickc"></span>'}{hz(o, "tile-zh", st, beside=p)}</span>'
                             + (f'<span class="tile-py" lang="zh-Latn-pinyin">{esc(p)}</span>' if p else '')
                             + ('<span class="nbox"></span>' if nbox else '') + '</span>')
            out.append('<div class="ochips">' + (join_rows(chips, ch) if ch else ''.join(chips)) + '</div>' + PRE)
        # run 4: listening questions answered in English print in English, with ruled lines
        qen = as_list(i.get('questions_en'))
        tot = len(qs) + len(qen)
        ui = resolve_response_ui(i, default='none' if opts else 'grid')
        if i.get('reply'):
            qrows = [q[:-5].replace('<li class="si">', '<li class="si si-r">', 1) + reply_html(i['reply'][k], width, st) + '</li>'
                     for k, q in enumerate(qrows)]
        elif not opts and qs and lines_:
            qrows = [q[:-5] + enl(k, tot, lines_) + '</li>' for k, q in enumerate(qrows)]
        elif not opts and qs and ui != 'none':
            ans = as_list(i.get('answer'))
            for k in range(len(qrows)):
                a = ans[k] if k < len(ans) and isinstance(ans[k], str) else ''
                if ui == 'blank' or i.get('answer_lang') == 'en':
                    sp = enl(k, tot, 2)
                elif ui == 'trace':
                    sp = trace_boxes(a or qs[k], width)
                else:
                    sp = answer_boxes((hanlen(a) if a else 10) + 1, width, mk(k, tot))
                qrows[k] = qrows[k][:-5] + sp + '</li>'
        qrows += [f'<li class="si"><p class="sub enq" lang="en-AU">{subn(len(qs) + k + 1)}{esc(q)}</p>'
                  + enl(len(qs) + k, tot, 1) + '</li>' for k, q in enumerate(qen)]
        nq = len(qs) + len(qen)
        out.append(f'<ol class="stems{" nosub" if nq < 2 else ""}">' + ''.join(qrows) + '</ol>')
    elif kind == 'match' and not i.get('pairs'):
        out.append(picture_match(i, n, width))
    elif kind == 'match':
        r5.CURRENT_BAND[0] = G['BOOK']
        r5.CURRENT_UNIT[0] = n
        # run 4 (B1 U6 item 2): a match whose every option has a picture card (placement 'card') prints
        # the cards above the table (same strip as a listen-and-point item)
        card_ids = card_strip_ids(n, i)
        if card_ids:
            ws = [G['IMAGES'][c]['print_size_mm'][0] + CARD_GAP for c in card_ids]
            out.append('<div class="cardstrip">' + join_rows([f'<span class="pcard">{fig(c)}</span>' for c in card_ids],
                                                             balanced_rows(ws, width - hang() - 1)) + '</div>')
        pairs = r5.student_pairs(i)
        # at full width (L2, layout review 2) the table spans the measure: the meanings start at the right
        # column's text indent and the gap between the two rows of dots takes the rest
        solo = width > 100
        lw_ = 40 if solo and any(p.get('left_pinyin') for p in pairs) else MATCH_ML
        gap = f' style="width:{W("col") + 4 - hang() - lw_ - 10:.1f}mm"' if solo else ''
        ml = f' style="width:{lw_}mm"' if lw_ != MATCH_ML else ''
        geom = None if solo else match_geom(i)
        if geom and geom != (MATCH_ML, MATCH_GAP):      # half width, fitted columns (layout review 3)
            ml = f' style="width:{geom[0]}mm"'
            gap = f' style="width:{geom[1]}mm"'
        fl = any(any(need(p['left'])) and not p.get('left_pinyin') for p in pairs)       # or its reading stands beside it
        out.append(f'<table class="match{" match-w" if solo else ""}">' + ''.join(
            f'<tr>{pic_cell(p)}<td class="ml"{ml}>{hz(p["left"], "", st, force=fl, beside=p.get("left_pinyin"))}{left_py(p)}</td><td class="md"><span class="dot"></span></td>'
            f'<td class="mgap"{gap}></td><td class="md"><span class="dot"></span></td><td class="mr" lang="en-AU">{esc(p["right"])}</td></tr>'
            for p in pairs) + '</table>')
    elif kind == 'fill_blank':
        if i.get('stroke_ref'):
            cells = [f'<td class="sref-c">{hz(c, "", st + 4)}</td><td class="sref-s">{stroke_steps(c, 6.4)}</td>'
                     for c in i['stroke_ref']]
            per = 2 if width > 100 else 1
            cells += ['<td></td><td></td>'] * (-len(cells) % per)
            out.append('<table class="sref">' + ''.join(
                '<tr>' + ''.join(cells[k:k + per]) + '</tr>' for k in range(0, len(cells), per)) + '</table>')
        ans = as_list(i.get('answer'))
        nblank = sum(s.count('＿＿') for s in stems if isinstance(s, str))
        styles = []
        if len(ans) == nblank:     # the answer is read for its length only, never printed
            # one kind of blank an item: a box beside lines would tell the child which answer is one character
            one_ = all(isinstance(a, str) and len(a) == 1 for a in ans)
            styles = ['box1' if one_ else 'line' for a in ans]
        bw = 2.2 if styles and styles[0] == 'box1' else 3
        k0, rows = 0, []
        for k, s in enumerate(stems):
            c = s.count('＿＿')
            sty = styles[k0:k0 + c] if styles else []
            k0 += c
            two_ = ' si-2b' if c >= 2 else ''
            rows.append(f'<li class="si{two_}">' + zh(s, spy[k] if k < len(spy) else None, st, blanks=sty, cls='sub', lead=subn(k + 1)) + '</li>')
        out.append(stem_list(rows, stems, width, bw))
    elif kind == 'choose':
        mode = resolve_response_ui(i, default='letter')
        rows = []
        if mode == 'circle':
            ipy = i.get('options_pinyin') or []
            pick = '（' + ' / '.join(opts) + '）'
            shown_ = []
            for k, x in enumerate(stems):
                line = x.replace('＿＿', pick) if opts else x
                py = spy[k] if k < len(spy) else None
                if py and opts and '＿＿' in x:
                    py = py.replace('＿＿', '（' + ' / '.join(ipy) + '）') if len(ipy) == len(opts) else None
                shown_.append(line)
                rows.append('<li class="si si-pick">' + zh(line, py, st, cls='sub', lead=subn(k + 1)) + '</li>')
            out.append(stem_list(rows, shown_, width))
        else:
            if opts:
                out.append(opt_tiles(opts, opy, avail=width - hang() - 1, letters=mode == 'letter') + PRE)
            rows = ['<li class="si">' + zh(s, spy[k] if k < len(spy) else None, st, blank='paren' if mode == 'letter' else 'box1',
                                           cls='sub', lead=subn(k + 1)) + '</li>' for k, s in enumerate(stems)]
            out.append(stem_list(rows, stems, width))
    elif kind == 'reorder':
        ans = as_list(i.get('answer'))
        ui = resolve_response_ui(i, default='grid')
        rows = []
        for k, s in enumerate(stems):
            toks = s if isinstance(s, list) else [s]
            if is_sentences(toks):
                # whole sentences: one a line, with a box for its number; lines that carry letters (A 看了烟花……)
                # keep the letter, and the letters are written in order in the row of boxes below
                lett = all(re.match(r'[A-Z]\s', t) for t in toks)
                num = subn(k + 1) if len(stems) > 1 else ''
                rows.append(f'<li class="si">{num}<table class="slines">' + ''.join(
                    '<tr>' + (f'<td class="sl-l">{esc(t[0])}</td><td>{zh(t[1:].strip(), None, st)}</td>' if lett
                              else f'<td class="sl-n"><span class="nbox"></span></td><td>{zh(t, None, st)}</td>') + '</tr>' for t in toks)
                    + '</table>' + ('<div class="nrow">' + icon('arrow', 'ic-s flip').join(['<span class="nbox"></span>'] * len(toks)) + '</div>' if lett else '')
                    + '</li>')
                continue
            if len(toks) >= 8 or ui == 'number':
                # many cards (the twelve animals): the child numbers them, so each has a box for its number
                half = math.ceil(len(toks) / 2) if 8 <= len(toks) <= 12 else len(toks)
                num = subn(k + 1) if len(stems) > 1 else ''
                cpy = spy[k] if k < len(spy) and isinstance(spy[k], list) else []
                face = lambda j, t: (zh(t, cpy[j], st + 3, tag='span', cls='hz') if j < len(cpy)
                                     else hz(t, "", st + 3, force=any(any(need(x)) for x in toks)))
                sw = strip_width(i, n, len(toks))
                if sw:
                    rows.append(f'<li class="si"><table class="stripcols" style="width:{sw}mm"><tr>'
                                + ''.join(f'<td><span class="rtile">{face(j, t)}</span></td>' for j, t in enumerate(toks))
                                + '</tr><tr>' + '<td><span class="nbox"></span></td>' * len(toks) + '</tr></table></li>')
                    continue
                rows.append(f'<li class="si"><div class="tiles ntiles">{num}' + ''.join(
                    ('<br>' if j == half else '') + f'<span class="ntile"><span class="rtile">{face(j, t)}</span>'
                    '<span class="nbox"></span></span>' for j, t in enumerate(toks)) + '</div></li>')
                continue
            ft = any(any(need(t)) for t in toks)
            a = ans[k] if k < len(ans) and isinstance(ans[k], str) else ''.join(toks)
            nbox = sum(hanlen(t) for t in toks) + 1
            if k < len(ans) and isinstance(ans[k], str):
                nbox = max(nbox, hanlen(ans[k]))
            if ui == 'none':
                sp = ''
            elif ui == 'blank':
                sp = enl(k, len(stems), 2)
            elif ui == 'trace':
                sp = trace_boxes(a, width)
            else:
                sp = answer_boxes(nbox - 1, width, mk(k, len(stems)))
            rows.append(f'<li class="si"><div class="rtiles sub">{subn(k + 1)}'
                        + ''.join(f'<span class="rtile">{hz(t, "", st, force=ft)}</span>' for t in toks) + '</div>'
                        + sp + '</li>')
        solo = len(stems) == 1 and any(x in rows[0] for x in ('<table class="slines">', '<div class="tiles ntiles">',
                                                              '<table class="stripcols"'))
        out.append(f'<ol class="stems{" nosub" if solo else ""}">' + ''.join(rows) + '</ol>')
    elif kind == 'write_sentence':
        ans = as_list(i.get('answer'))
        ui = resolve_response_ui(i, default='grid')
        rows = []
        for k, s in enumerate(stems):
            a = ans[k] if k < len(ans) and isinstance(ans[k], str) else s
            if G['BOOK'] == 1:          # a bracketed note in an answer is not written
                a = re.sub(r'（[^）]*）', '', a)
            same = [x for j, x in enumerate(ans) if j < len(stems) and stems[j] == s and isinstance(x, str)]
            nbox = max([hanlen(a)] + [hanlen(re.sub(r'（[^）]*）', '', x)) for x in same]) + 1      # answers read for length only
            if k == 0 and i.get('model_first'):          # the model is read, never copied: no grid under it
                rows.append('<li class="si si-model">' + zh(s, spy[k] if k < len(spy) else None, st, cls='sub', lead=subn(k + 1)
                                                            + f'<span class="mdl">{tag2("例子")}</span>') + '</li>')
                continue
            word = False            # 看拼音，写汉字: exactly the word's squares, beside its pinyin
            sh, ph = framed(s, spy[k] if k < len(spy) else None) if ui == 'grid' else (s, spy[k] if k < len(spy) else None)
            if colour_row(s, st):
                line = f'<div class="crow-w">{subn(k + 1)}{colour_row(s, st)}</div>'
            elif re.search(r'[\u4e00-\u9fff]', s or ''):
                line = zh(sh, ph, st, cls='sub', lead=subn(k + 1))
            else:
                word = G['BOOK'] == 1 and ui == 'grid'
                line = f'<p class="pyl stem-py sub" lang="zh-Latn-pinyin">{subn(k + 1)}{esc(s.replace("＿", "").strip() if word else s)}</p>'
            if ui == 'trace' and i.get('stroke_ref'):
                line = stroke_line(s, k, i, st)
            if ui == 'none':
                sp = ''
            elif ui == 'blank' or i.get('answer_lang') == 'en':
                sp = enl(k, len(stems), 2)
            elif ui == 'trace':
                # a bracketed note in the answer (一（1笔）) is for the teacher, never traced
                sp = trace_boxes(re.sub(r'（[^）]*）', '', a or s), width)
            elif word:
                sp = boxes(hanlen(a), width)
            elif G['BOOK'] == 1 and colour_row(s, st):
                sp = boxes(len(a) + 2, width)      # a short fixed sentence: its characters and two spare, not a full row
            else:
                sp = answer_boxes(nbox, width, 0 if G['BOOK'] == 1 else mk(k, len(stems)))
            model = line_model(i, k, st) if models_per_line(i) else ''
            rows.append(f'<li class="si">{model}{line}{sp}</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'write_paragraph':
        ui = resolve_response_ui(i, default='grid')
        out.append('<div class="scaffold">' + ''.join(zh(framed(s)[0] if ui == 'grid' else s, None, st - 1, tag='span', cls='scf') for s in stems) + '</div>')
        if ui == 'none':
            pass
        elif ui == 'blank':
            out.append(enl(0, 1, 4))
        elif ui == 'trace':
            ans = as_list(i.get('answer'))
            txt = ''.join(a for a in ans if isinstance(a, str)) or ''.join(s for s in stems if isinstance(s, str))
            out.append(trace_boxes(txt, width))
        else:
            if S('ruby'):
                ans = as_list(i.get('answer'))
                per = per_row(width)
                alen = max((hanlen(a) for a in ans if isinstance(a, str)), default=0)
                nrows = max(3, math.ceil((alen + 6) / per))
            else:
                per = per_row(width)
                nrows = 6
            nrows += plan(f'grow-x{n}-{i["n"]}')          # rows the fill planner adds (L1)
            out.append(boxes(nrows * per, width))
        out.append(space_html(i, n))
    elif kind == 'draw_label':
        # round 10: the directions stand above an EMPTY box, numbered, with their pinyin; a row of words to use (头　手)
        # above it too; sentences to finish (这是我的＿＿) under it. An item with its own picture has no box; lines
        # numbered ① in the content are one drawing each, so the box has a part for each, a 田字格 under it.
        sp_ = spy + [None] * (len(stems) - len(spy))
        pic = bool(ex_pics(i, n))
        circ = len(stems) > 1 and all(re.match('[①-⑳]', x) for x in stems)
        bank = [(x, p) for x, p in zip(stems, sp_) if is_bank(x)]
        rest = [(x, p) for x, p in zip(stems, sp_) if not is_bank(x)]
        fill = [] if pic or circ or len(stems) == 1 else [t for t in rest if '＿' in t[0]]
        dirs = [t for t in rest if t not in fill]
        if dirs:
            out.append(numbered([x for x, _ in dirs], [p for _, p in dirs], st))
        for x, p in bank:
            segs = re.split(r5.FULL_SPACE + '+', x.strip())
            ps = re.split(r5.FULL_SPACE + r'+|\s{2,}', p.strip()) if p else []
            out.append('<div class="wbank">' + ''.join(zh(z, ps[k] if len(ps) == len(segs) else None, st - 1, tag='span', cls='wb')
                                                       for k, z in enumerate(segs)) + '</div>')
        if not pic:
            # the planner may shrink (to 60 mm) or grow the box; 60 mm is the least a child can draw a hand in
            dh = max(60, 70 + plan(f'grow-x{n}-{i["n"]}'))
            if circ:
                out.append(f'<table class="draw4"><tr>' + ''.join(
                    f'<td><div class="d4n">{subn(k)}</div></td>' for k in range(1, len(stems) + 1)).replace('<td>', f'<td style="height:{dh - 16}mm">')
                    + '</tr><tr>' + f'<td class="d4w"><span class="tz"></span></td>' * len(stems) + '</tr></table>')
            else:
                out.append(f'<div class="drawbox" style="height:{dh}mm"></div>')
        if fill:
            out.append(numbered([x for x, _ in fill], [p for _, p in fill], st, first=len(dirs) + 1 if dirs else 1))
    elif kind == 'translate':
        rows = []
        stems_en = as_list(i.get('stem_en'))
        for k, s in enumerate(stems):
            rows.append('<li class="si">' + zh(s, spy[k] if k < len(spy) else None, st, cls='sub',
                                               lead=subn(k + 1)) + '</li>')
        for k, s in enumerate(stems_en, len(rows)):
            rows.append(f'<li class="si"><p class="stem-en sub" lang="en-AU">{subn(k + 1)}{esc(s)}</p></li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    elif kind == 'ask_answer' and item_space(i, n)[0] == 'box' and width > 100 and not stems:
        # the questions at the left, the box to draw in at the right
        qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin')) if S('ruby') else []
        out.append('<table class="exside rdraw"><tr><td class="exs-b">' + ''.join(
            '<div class="bubble">' + zh(q, qpy[k] if k < len(qpy) else None, st) + '</div>' for k, q in enumerate(qs))
            + f'</td><td class="exs-p" style="width:92mm">{space_html(i, n)}</td></tr></table>')
    elif kind == 'ask_answer':
        if i.get('questions_zh') and stems:
            out.append(numbered([x if isinstance(x, str) else ' · '.join(x) for x in stems], spy + [None] * (len(stems) - len(spy)), st))
        qs = as_list(i.get('questions_zh')) or stems
        qpy = (as_list(i.get('questions_pinyin')) or spy) if S('ruby') else []
        out.append(f'<div class="ask{" ask0" if v3_now() else ""}">' + ('' if v3_now() else icon('people', 'ic-b')) + '<div class="ask-qs">' + ''.join(
            '<div class="bubble">' + zh(q, qpy[k] if k < len(qpy) else None, st) + '</div>'
            for k, q in enumerate(qs)) + '</div></div>' + space_html(i, n))
    elif kind == 'speak':
        out.append(f'<div class="script{" ask0" if v3_now() else ""}">' + ('' if v3_now() else icon('mic', 'ic-b')) + '<div class="script-l">' + ''.join(
            zh(s, spy[k] if k < len(spy) else None, st) for k, s in enumerate(stems)) + '</div></div>')
    elif kind == 'find_radical':
        out.append('<div class="tiles chars">' + ''.join(
            f'<span class="tile ctile">'
            + (zh(o, opy[k], S("stem") + 5, cls='hz', tag='span') if k < len(opy) and opy[k]
               else hz(o, "", S("stem") + 5, force=any(any(need(x)) for x in opts))) + '</span>' for k, o in enumerate(opts)) + '</div>')
        ui = resolve_response_ui(i, default='grid')
        if ui == 'grid':
            out.append(boxes(len(opts) if opts else 6, width))
        elif ui == 'blank':
            out.append(enl(0, 1, 1))
        elif ui == 'trace':
            out.append(trace_boxes(''.join(opts), width))
    elif kind == 'true_false':
        # answer boxes at a fixed tab: the column's right edge, reached by a dotted leader (L13)
        labels = opts if len(opts) == 2 else None
        gapc = 'tf-gap' if v3_now() else 'tf-lead'
        rows = []
        # with Pinyin the box column states its width, or its labels are measured without their ruby
        wide = (f' style="width:{round(sum(max(hanlen(x) * S("body") * 0.3528, py_mm(o or "", S("body") * .6)) + 7 for x, o in zip(labels, list(opy) + ["", ""])), 1)}mm"'
                if labels and S('ruby') else '')
        for k, s in enumerate(stems):
            if labels:
                box = ''.join(tick() + (zh(x, opy[j], S('body'), cls='hz', tag='span') if j < len(opy) and opy[j] else hz(x, size=S('body')))
                              for j, x in enumerate(labels))
            else:
                box = '<span class="ansbox"></span>'
            rows.append(f'<tr class="tf"><td class="tf-s">' + zh(s, spy[k] if k < len(spy) else None, st, cls='sub', lead=subn(k + 1))
                        # V3 units: no leader; two fresh readers took it for a line to write on
                        + f'</td><td class="{gapc}"></td><td class="tfbox"{wide}>{box}</td></tr>')
        # round 10: where every statement fits one line its cell is only as wide as the text, so the leader runs from it.
        # Not with Pinyin: WeasyPrint sizes a one-line ruby cell too narrow, and the boxes ran off the page.
        fit = labels and not S('ruby') and max((label_mm(x, st) for x in stems), default=0) + SUBIND + 48 < width
        out.append(f'<table class="tft{" tft1" if fit else ""}">' + ''.join(rows) + '</table>')
    elif kind == 'read_answer':
        if stems:
            ptxt = ('<div class="passage">' + ''.join(zh_lines(x, P(spy[k]) if k < len(spy) else None, st, cls='para')
                                                      for k, x in enumerate(stems)) + '</div>')
            if item_space(i, n)[0] == 'box' and width > 100:
                # read and draw: the box stands beside its text, never on another page
                ptxt = f'<table class="exside rdraw"><tr><td class="exs-b">{ptxt}</td><td class="exs-p" style="width:82mm">{space_html(i, n)}</td></tr></table>'
            out.append(ptxt)
        else:
            out.append(space_html(i, n))
        # run 4: two or more labelled texts on one subtopic (通知, 电子邮件, 新闻 …), each in its own panel
        # run 4: a card-size picture goes in the panel whose text holds a pinyin word of its anchor (the menu
        # line it illustrates), else in the first panel, floated at the panel's right
        pss = i.get('passages') or []
        home = {}
        for pid in inpanel:
            toks = [t for t in re.findall(r"[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü']{3,}", G['IMAGES'][pid]['anchor'])
                    if not t.isascii()]
            txt = [json.dumps(p.get('zh'), ensure_ascii=False) for p in pss]
            word = G['IMAGES'][pid].get('panel_word')
            hit = next((k for k, t in enumerate(txt) if (word in t if word else any(x in t for x in toks))), None)
            if hit is None and len(pss) > 1:
                sys.exit(f'U{n}Q{i["n"]}: picture {pid} matches no panel; give its manifest entry a panel_word')
            home.setdefault(hit or 0, []).append(pid)
        out.append(passage_panels(i, n, home))
        qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin')) if S('ruby') else []
        ans = as_list(i.get('answer'))
        rows = []
        qen = as_list(i.get('questions_en'))
        # the same questions in both languages (as many answers as questions): the English under its Chinese
        both = qs and len(qen) == len(qs) and len(ans) == len(qs)
        tot = len(qs) + (0 if both else len(qen))
        ui = resolve_response_ui(i, default='grid')
        for k, q in enumerate(qs):
            a = ans[k] if k < len(ans) and isinstance(ans[k], str) else ''
            alen = hanlen(a) if a else 10
            if i.get('reply'):
                sp = reply_html(i['reply'][k], width, st)
            elif ui == 'none':
                sp = ''
            elif ui == 'blank' or i.get('answer_lang') == 'en':
                sp = enl(k, tot, plan(f'al-x{n}-{i["n"]}') or 2)      # al: the lines an answer gets, by eye
            elif ui == 'trace':
                sp = trace_boxes(a or q, width)
            else:
                sp = answer_boxes(alen + 1, width, mk(k, tot))
            li_ = '<li class="si si-r">' if i.get('reply') else '<li class="si">'       # its ticks stay with it
            rows.append(li_ + zh(q, qpy[k] if k < len(qpy) else None, st, cls='sub', lead=subn(k + 1))
                        + (f'<p class="enq enq-u" lang="en-AU">{esc(qen[k])}</p>' if both else '') + sp + '</li>')
        # run 4: questions answered in English print in English with ruled lines, numbered on after the Chinese ones
        for k, q in enumerate([] if both else qen):
            rows.append(f'<li class="si"><p class="sub enq" lang="en-AU">{subn(len(qs) + k + 1)}{esc(q)}</p>'
                        + enl(len(qs) + k, tot, 2) + '</li>')
        out.append('<ol class="stems">' + ''.join(rows) + '</ol>')
    else:
        for k, s in enumerate(stems):
            out.append(zh(s if isinstance(s, str) else ' '.join(s), spy[k] if k < len(spy) else None, st))
    return ''.join(out) + post_x


def is_pairing(i):
    """A listening item that says 连一连 with as many options as questions: who takes which (B1 U6 四份饭)."""
    return ('连一连' in (i.get('prompt_zh') or '') and len(i.get('options') or []) == len(as_list(i.get('questions_zh'))) > 1)


def pairing_table(i, n, width):
    """The questions at the left, the options at the right, a dot at each to draw a line between."""
    st = S('stem')
    qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin')) if S('ruby') else []
    op, opy = i['options'], i.get('options_pinyin') or [] if S('ruby') else []
    dot = '<td class="md"><span class="dot"></span></td>'
    ql = oc = ''
    if S('ruby'):       # WeasyPrint measures a one-line ruby cell too narrow: both columns state a width and may wrap
        qw = round(min(width * .34, max(label_mm(q, st) for q in qs) + 8), 1)
        ow = round(min(width - qw - 26, max(label_mm(o, st) * 1.25 for o in op) + 6), 1)
        ql, oc = (f' style="width:{w}mm; white-space:normal"' for w in (qw, ow))
    return ('<table class="match pairt">' + ''.join(
        f'<tr><td class="pq"{ql}>{zh(q, qpy[k] if k < len(qpy) else None, st)}</td>{dot}<td></td>{dot}'
        f'<td class="po"{oc}>{zh(op[k], opy[k] if k < len(opy) else None, st)}</td></tr>' for k, q in enumerate(qs)) + '</table>')


def picture_match(i, n, width):
    """A 连一连 of words and picture cards (B1 U6 item 2): the question, a row of words, a row of pictures in
    another order, a dot at each to draw a line between. The words are pinyin where the content has pinyin only."""
    st, op = S('stem'), i.get('options') or []
    qs, qpy = as_list(i.get('questions_zh')), as_list(i.get('questions_pinyin')) if S('ruby') else []
    out = numbered(qs, qpy + [None] * (len(qs) - len(qpy)), st) if qs else ''
    words_ = op[2:] + op[:2]               # the pictures keep the content's order
    if len(op) > 2 and any(a == b for a, b in zip(words_, op)):
        words_ = op[1:] + op[:1]
    lat = lambda w: not re.search('[\u4e00-\u9fff]', w)
    dot = '<span class="dot"></span>'
    return (out + '<table class="pmatch"><tr>'
            + ''.join('<td>' + (f'<span class="pc-lat pm-w" lang="zh-Latn-pinyin">{esc(w)}</span>' if lat(w) else zh(w, None, st, tag='span')) + f'<br>{dot}</td>' for w in words_)
            + '</tr><tr class="pm-gap">' + '<td></td>' * len(op) + '</tr><tr>'
            + ''.join(f'<td>{dot}<br>' + (fig(c) if c else '') + '</td>' for c in (G['OPT_IMG'].get((n, i['n'], o)) for o in op))
            + '</tr></table>')


def stem_mm(s, blank=4.2):
    """The printed width of a stem, each blank `blank` em wide (a pair of brackets 4.2, a line 3, one box 2.2)."""
    return label_mm(re.sub('＿+', '', s), S('stem')) + len(re.findall('＿+', s)) * blank * S('stem') * .3528 + 2


def stem_list(rows, stems, width, blank=4.2):
    """Short stems in a full-width item run in two columns."""
    short = all(isinstance(s, str) and hanlen(s) <= S('two_max') for s in stems)
    if S('ruby') and short:
        w_ = [stem_mm(s, blank) + SUBIND for s in stems]
        short = max(w_) <= (width - 5) / 2
        lw, rw = max(w_[0::2]), max(w_[1::2] or [0])
        if not short and width > 100 and len(rows) >= 3 and lw + rw + 5 <= width:
            # two columns of unequal width, (1) (2) on the first row, so that no stem wraps
            cells = [f'<ol class="stems">{r}</ol>' for r in rows] + [''] * (len(rows) % 2)
            return ('<table class="stems2">' + ''.join(f'<tr><td style="width:{lw + (width - lw - rw) / 2:.1f}mm">{cells[k]}</td><td>{cells[k + 1]}</td></tr>'
                                                       for k in range(0, len(cells), 2)) + '</table>')
    two = width > 100 and short and len(rows) >= 3
    return f'<ol class="stems{" two" if two else ""}">' + ''.join(rows) + '</ol>'


# Room to work in (round 10). A prompt that tells the child to draw, to tally or to number needs the room for it on
# the page; the content has no field for that, so it is given here, by a phrase of the Chinese prompt (item numbers
# move). Every row must match exactly one item: main() prints CHECK FAILS for one that no longer does.
#   box mm        an empty drawing box       faces n      n circles for faces, a line for the name under each
#   tally c r     a ruled table: head row, r tally rows, count row, c columns (the child writes the heads)
#   lines n       n ruled lines under each question (the prompt says 写 but the item has no response_ui)
#   bag           the outline of a schoolbag to draw in      nbox      a box for a number under each option
SPACES = {1: [
    (1, 'ask_answer', '画一个笑脸', 'faces', 4),
    (2, 'ask_answer', '把同学的家人画出来', 'box', 52),
    (3, 'ask_answer', '在颜色表里记一记', 'tally', (6, 1, (('红色', 'hóngsè'), ('黄色', 'huángsè'), ('蓝色', 'lánsè'), ('绿色', 'lǜsè'),
                                                ('黑色', 'hēisè'), ('白色', 'báisè')))),
    (4, 'ask_answer', '左手还是右手', 'tally', (2, 1, ('左手', '右手'))),
    (4, 'read_answer', '把爷爷画出来', 'box', 62),
    (6, 'listen_answer', '早饭的写 1', 'nbox', None),
    (7, 'listen_answer', '大家在哪里找课本', 'nbox', None),
]}
BAG = ('<svg class="bag" viewBox="0 0 170 130" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true"><path d="M66 14c0-15 38-15 38 0"/><path d="M71 14c0-8 28-8 28 0"/>'
       '<path d="M30 126c-9 0-13-4-13-13V48c0-23 13-34 34-34h68c21 0 34 11 34 34v65c0 9-4 13-13 13z"/>'
       '<path d="M17 62c-8 0-12 4-12 11v32c0 6 4 9 12 9M153 62c8 0 12 4 12 11v32c0 6-4 9-12 9"/></svg>')


def item_space(i, n):
    """(what, how much) of the room an item's prompt asks for, or (None, None)."""
    for u, kind, phrase, what, arg in SPACES.get(G['BOOK'], []):
        if u == n and kind == i.get('kind') and phrase in (i.get('prompt_zh') or ''):
            return what, arg
    return None, None


def spaces_unmatched():
    its = [(u['unit_number'], i) for u in G['BD']['units'] for b in u['blocks'] if b['type'] == 'exercises' for i in b['items']]
    return [f'U{u} {phrase}' for u, kind, phrase, _, _ in SPACES.get(G['BOOK'], [])
            if sum(1 for m, i in its if m == u and i.get('kind') == kind and phrase in (i.get('prompt_zh') or '')) != 1]


def space_html(i, n):
    what, arg = item_space(i, n)
    if what == 'box':
        return f'<div class="drawbox" style="height:{arg + max(0, plan(f"sbox-x{n}-{i["n"]}"))}mm"></div>'
    if what == 'faces':
        return '<table class="faces"><tr>' + '<td><span class="face"></span><span class="face-l"></span></td>' * arg + '</tr></table>'
    if what == 'tally':
        c, r, heads = (tuple(arg) + (None,))[:3]          # heads: the column heads, where the page gives them
        row = lambda k: f'<tr class="{k}">' + '<td></td>' * c + '</tr>'
        head = lambda x: zh(x[0], x[1], S('stem'), tag='span') if isinstance(x, tuple) else hz(x, '', S('stem'))   # (word, reading)
        top = ('<tr class="ty-h">' + ''.join(f'<td class="ty-t">{head(x)}</td>' for x in heads) + '</tr>') if heads else row('ty-h')
        return '<table class="tally">' + top + row('ty-b') * r + row('ty-h') + '</table>'
    if what == 'bag':
        return f'<div class="bagbox">{BAG}</div>'
    return ''


def is_bank(x):
    """A row of words set apart by full-width spaces (头 tóu　手 shǒu): words to use, not a direction."""
    return isinstance(x, str) and r5.FULL_SPACE in x.strip() and not re.search('[。！？]', x)


def uncircled(x):
    """L6: a line numbered ① in the content takes the series' sub-item form (1)."""
    return re.sub(r'^[①-⑳][\s\u3000]*', '', x)


def is_sentences(toks):
    """A 排一排 whose cards are whole sentences: one a line, not chips."""
    return len(toks) > 1 and all(re.search('[。！？]', t) or hanlen(t) > 12 for t in toks)


def numbered(rows, spy, st, first=1, cls='stems'):
    """A plain numbered list of Chinese lines with their pinyin (one line: no number)."""
    one = len(rows) == 1 and first == 1
    return (f'<ol class="{cls}{" nosub" if one else ""}">'
            + ''.join('<li class="si">' + zh_lines(uncircled(x), re.sub(r'^[①-⑳]\s*', '', p) if p else None, st,
                                                   cls='' if one else 'sub', lead='' if one else subn(k))
                      + '</li>' for k, (x, p) in enumerate(zip(rows, spy), first)) + '</ol>')


def passage_panels(i, n, pics=None):
    """The labelled texts of a reading item, each in its own panel; pics: panel index -> picture ids."""
    out = []
    pss = i.get('passages') or []
    ls = [ps['zh'] if isinstance(ps.get('zh'), list) else [ps.get('zh') or ''] for ps in pss]
    lists = len(pss) == 2 and all(len(x) >= 3 and max(map(hanlen, x)) <= 12 for x in ls)      # a menu: its two lists side by side
    # round 10: three or more short notices (the zoo's signs) stand two to a row
    short_ = len(pss) >= 3 and all(sum(hanlen(t) for t in x) <= 42 for x in ls) and not pics
    title = i.get('passages_title_zh')
    for k, ps in enumerate(pss):
        lab = ps.get('label_zh') or ''
        paras = ps.get('zh') if isinstance(ps.get('zh'), list) else [ps.get('zh') or '']
        pic = ''.join(fig(p, 'ex-pic') for p in (pics or {}).get(k, []))
        out.append('<div class="passage">' + pic + (f'<p class="pslab">{hz(lab, size=S("stem"))}</p>' if lab else '')
                   + ''.join(zh_lines(x, None, S('stem'), cls='para') for x in paras) + '<div class="clear"></div></div>')
    head = f'<p class="pslab pstitle">{hz(title, size=S("stem"))}</p>' if title else ''
    if short_:
        return head + '<table class="menu2">' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in out[k:k + 2]) + '</tr>' for k in range(0, len(out), 2)) + '</table>'
    if lists:
        return head + '<table class="menu2"><tr>' + ''.join(f'<td>{x}</td>' for x in out) + '</tr></table>'
    return head + ''.join(out)


# The content fields each kind prints itself; ex_body_core() prints any other the item has as a plain list, so no
# field is ever dropped (item_fields_check.py reads the page back)
OWN = {'listen_point': {'stem_zh', 'options'}, 'listen_answer': {'questions_zh', 'questions_en', 'options'},
       'match': {'questions_zh', 'options', 'pairs'}, 'fill_blank': {'stem_zh'}, 'choose': {'stem_zh', 'options'},
       'reorder': {'stem_zh'}, 'write_sentence': {'stem_zh'}, 'write_paragraph': {'stem_zh'}, 'draw_label': {'stem_zh'},
       'translate': {'stem_zh', 'stem_en'}, 'ask_answer': {'stem_zh', 'questions_zh'}, 'speak': {'stem_zh'},
       'find_radical': {'options'}, 'true_false': {'stem_zh', 'options'},
       'read_answer': {'stem_zh', 'passages', 'questions_zh', 'questions_en'}}


def other_fields(i, n, width, spy):
    """(before, after): the item's fields its kind does not lay out itself."""
    own, st = OWN.get(i.get('kind'), {'stem_zh'}), S('stem')
    has = lambda k: k not in own and i.get(k)
    pre, post = '', ''
    if has('passages'):
        pre += passage_panels(i, n)
    if has('stem_zh'):
        rows = [x if isinstance(x, str) else ' · '.join(x) for x in as_list(i['stem_zh'])]
        pre += numbered(rows, spy + [None] * (len(rows) - len(spy)), st)
    if has('options'):
        pre += opt_tiles(i['options'], i.get('options_pinyin') or [] if S('ruby') else [], avail=width - 1)
    qs = as_list(i.get('questions_zh')) if has('questions_zh') else []
    if qs:
        qpy = as_list(i.get('questions_pinyin')) if S('ruby') else []
        post += numbered(qs, qpy + [None] * (len(qs) - len(qpy)), st)
    for k in ('stem_en', 'questions_en'):
        if has(k):
            post += '<ol class="stems">' + ''.join(f'<li class="si"><p class="sub enq" lang="en-AU">{subn(j)}{esc(q)}</p>'
                                                   '<div class="enlines"><span></span></div></li>' for j, q in enumerate(as_list(i[k]), 1)) + '</ol>'
    return pre, post


PRE = '<!--pre-->'     # ex_body(): the end of the options an item's sub-items share
SUBIND = 6.5          # mm: the hanging indent of a sub-item, (1) in the margin of its own text


def hang():
    """The item's hanging indent: the number circle and a 2 mm gap."""
    return S('ncirc') + 2


def reorder_tiles_only(i):
    """run 6 (B1 U8 item 11): a 排一排 with one row of tiles (at most six, 24 characters in all) under a wide
    picture: the planner may set the picture beside the tiles (100 mm wide, same aspect), the answer grid below
    at full width."""
    st = as_list(i.get('stem_zh'))
    return (i.get('kind') == 'reorder' and len(st) == 1 and isinstance(st[0], list) and len(st[0]) <= 6
            and sum(hanlen(t) for t in st[0]) <= 24)


def strip_width(i, n, cards):
    """The printed width of the item's wide picture when it is a strip of exactly `cards` equal panels (manifest
    "panels"), else None: the cards to number are then set one under each panel."""
    if i.get('kind') != 'reorder' or len(as_list(i.get('stem_zh'))) != 1:
        return None
    for p in ex_pics(i, n):
        e = G['IMAGES'][p]
        if e['placement'] == 'wide' and e.get('panels') == cards:
            return round(min(e['print_size_mm'][0], W('full') - hang()), 1)
    return None


def n_parts(i):
    """The parts an item may break between: its sub-items, and (run 4) its English questions and the labelled
    text panels of a read_answer, each of which is a part of its own."""
    q = len(as_list(i.get('questions_zh'))) + len(as_list(i.get('questions_en')))
    if i.get('kind') in ('read_answer', 'listen_answer'):
        q += len(i.get('passages') or [])
        return max(q, len(as_list(i.get('stem_zh'))) if i.get('kind') == 'listen_answer' else q)
    return max(len(as_list(i.get('stem_zh'))), q)


# a 连一连 (match) is never among them: both lists and every dot stay on one page (L3, layout review 2)
SPLIT_KINDS = ('write_paragraph', 'write_sentence', 'reorder', 'read_answer', 'fill_blank', 'choose',
               'translate', 'true_false', 'listen_answer', 'listen_point')


def kept_whole(i):
    """An exercise that never breaks over pages, whatever its length: a 拓展 box (one frame, one task), a sentence
    to write (its frame, its example and its squares stand together) and a drawing (its instruction and its box)."""
    return i.get('stream') == 'L' or i.get('response_ui') == 'grid' or i.get('kind') == 'draw_label'


SHORT_EX = TEXT_H / 2    # mm: an exercise shorter than half a page is never split over two pages


def ex_item(i, n, width, wide=False, top=''):
    """One item head for the whole series (L6/L7): the filled number circle and the instruction share
    the first line; the skill tag (and the 拓展 mark on optional items, once) follow the number; the
    instruction, its English and the whole body hang under the instruction, never under the number.
    No item titles: content gives label_zh for only a third of the items and every one of them is
    repeated by the instruction (听一听，选一选 / 造句 / 抄写), so a unit carries no title lines at all
    (L7: all or none). No cross-reference chips: the instruction names the item it builds on (L8)."""
    opt = i.get('stream') == 'L'
    if v3_now():
        lead = ex_number(i.get('n')) + (going_further_badge() if opt else '')
    else:
        lead = ex_number(i.get('n')) + pill(r5.skill_of(i)) + (ext_badge() if opt else '')
    kind = i.get('kind')
    nsub = n_parts(i)
    split = wide and ((kind in SPLIT_KINDS and nsub >= 3) or kind == 'write_paragraph' or plan(f'split-x{n}-{i.get("n")}'))
    split = split and plan(f'nosplit-x{n}-{i.get("n")}') != 1      # run 4: the fill planner keeps it whole
    split = split and not kept_whole(i)
    # measured alone (a two-column item at column width, where it is taller): under half a page it stays in one piece
    h = mh(f'sx{n}-{i.get("n")}') or mh(f'x{n}-{i.get("n")}')
    split = split and (h or SHORT_EX) >= SHORT_EX
    tcls = ''
    if i.get('steps_zh'):
        head = steps_head(i, lead)
    else:
        head = (zh(i.get('prompt_zh') or '', P(i.get('prompt_pinyin')), S('prompt'), cls='prompt hang', lead=lead)
                + (f'<p class="prompt-en" lang="en-AU">{esc(i.get("prompt_en"))}</p>' if i.get('prompt_en') else ''))
    body = ex_body(i, n, width - hang())
    if split:
        # L3 (layout review 2): the head of an item that may break keeps its shared options and its first
        # sub-item (a spacer as tall as one sub-item must fit under them on the page)
        pre, _, body = body.rpartition(PRE)
        if pre:
            head += f'<div class="ex-b ex-pre">{pre}</div>'
        if '<figure' in pre and '<table class="exside">' in body[:40]:
            # run 6: the head holds the item's wide picture, a part of its own; the picture-beside-body row
            # may start the next page
            tcls = ' ex-top-free'
        else:
            sp = 14 if S('ruby') else 10
            head += f'<div class="kwn" style="height:{sp}mm;margin-bottom:-{sp}mm"></div>'
    body = body.replace(PRE, '')
    return (f'<div class="ex kind-{esc(kind)}{" ex-split" if split else ""}{" chbox" if opt and v3_now() else ""}{" ex-sec" if "subh" in top else ""}" data-ex="{esc(i.get("n"))}" id="x{n}-{esc(i.get("n"))}">'
            f'<div class="ex-top{tcls}">{top}{head}</div><div class="ex-b">' + body + '</div></div>')


def steps_head(i, lead):
    """An instruction of two or more actions, one numbered line each: the verb (说一说：) on the first line, then the
    steps with their own Pinyin and English. The data carries the list (steps_zh); nothing is parsed here."""
    zs, ens = i['steps_zh'], i.get('steps_en') or []
    spy = (i.get('steps_pinyin') or []) if S('ruby') else []
    head_zh = (i.get('prompt_zh') or '').split('：', 1)[0] + '：'
    head_py = (i.get('prompt_pinyin') or '').split(':', 1)[0] + ':'
    return (zh(head_zh, P(head_py), S('prompt'), cls='prompt hang', lead=lead)
            + f'<ol class="psteps" style="margin-left:{hang()}mm">' + ''.join(
                '<li>' + zh(x, P(spy[k]) if k < len(spy) else None, S('prompt'), cls='prompt pstep',
                            lead=f'<span class="stepno">{k + 1}</span>')
                + (f'<p class="prompt-en pstep-en" lang="en-AU">{esc(ens[k])}</p>' if k < len(ens) else '') + '</li>'
                for k, x in enumerate(zs)) + '</ol>')


def b_exercises(b, u):
    """Items in reading order, in rows (L5): two narrow items side by side (left, then right), or one
    item across the full width. Two narrow items share a row only when their measured heights are
    within 30 mm of each other (L2); a narrow item that would stand alone, or beside a much taller or
    shorter partner, takes the full width. Full-width items with three or more sub-items may break
    between sub-items."""
    n = u['unit_number']
    items = b.get('items') or []
    heads = {x['before'] for x in b.get('sections') or []}

    def head_at(j):            # a section starts on a row of its own
        return j['n'] in heads
    rows, k = [], 0
    while k < len(items):
        i = items[k]
        if item_is_wide(i, n):
            rows.append([i])
            k += 1
            continue
        j = items[k + 1] if k + 1 < len(items) else None
        # the fill planner (layout review 3, B4 p77): a 连一连 that does not fit across the full width sits at
        # half width beside the item before it (taken back by solo- if the row does not fit either)
        if (j is not None and plan(f'pair-x{n}-{i["n"]}') == 1 and not plan(f'solo-x{n}-{i["n"]}')
                and j.get('kind') == 'match' and match_geom(j)) and not head_at(j):
            rows.append([i, j])
            k += 2
            continue
        if j is not None and not item_is_wide(j, n) and not head_at(j):
            hi, hj = mh(f'x{n}-{i["n"]}'), mh(f'x{n}-{j["n"]}')
            if hi and hj and abs(hi - hj) <= 30 and (not plan(f'solo-x{n}-{i["n"]}') or plan(f'repair-x{n}-{i["n"]}') == 1):
                rows.append([i, j])
                k += 2
                continue
        rows.append([i])
        k += 1
    out = []
    for r, its in enumerate(rows):
        snap = (dict(RUBY_GAP), collections.Counter(RUBY_STATS))      # a first item rendered twice counts once
        top = (header('exercises', kept=False) if r == 0 else '') + section_head(b, its[0]['n'], n)
        if len(its) == 2:
            html = (f'<table class="exrow" id="r{n}-{its[0]["n"]}"><tr>' + ''.join(f'<td class="exc">{ex_item(x, n, W("col"))}</td>' for x in its)
                    + '</tr></table>')
        else:
            html = ex_item(its[0], n, W('full'), wide=True)
        if top:
            if len(its) == 1 and (r or 'ex-split' in html[:200]):
                # a first item that may break: the block header sits in the item's own head, which never
                # breaks and never ends a page (L3); a section heading sits there too, so it moves with its item
                RUBY_GAP.update(snap[0])
                RUBY_STATS.clear()
                RUBY_STATS.update(snap[1])
                out.append(ex_item(its[0], n, W('full'), wide=True, top=top))
            else:
                out.append('<div class="keepgrp">' + top + html + '</div>')
        else:
            out.append(html)
    return ''.join(out)


def b_activity(b, u):
    n = u['unit_number']
    steps = ['<li>' + zh(s.get('zh'), P(s.get('pinyin')), S('body'), cls='sub', lead=stepn(k)) + en(s.get('en'), 'en-s') + '</li>'
             for k, s in enumerate(b.get('steps') or [], 1)]
    sm = b.get('say_model')
    say = ('<div class="bubble say-model">' + icon('speech', 'ic-s') + zh(sm.get('zh'), P(sm.get('pinyin')), S('body'))
           + en(sm.get('en'), 'en-s') + '</div>') if sm else ''
    apw = plan(f'apw-{n}') or 0          # by eye (plan_seeds.json): the picture's scale, so that the steps beside it wrap less
    size_ = lambda p: ([round(x * apw, 1) for x in G['IMAGES'][p]['print_size_mm']] if apw else big_size(p))
    pics = ''.join(fig(p, 'fr', size=size_(p)) for p in imgs(n, 'activity'))
    mn = b.get('minimum') or {}
    minimum = (f'<div class="minimum">{icon("check", "ic-h")}<div class="min-t">' + zh(mn.get('zh'), P(mn.get('pinyin')), S('body'))
               + en(mn.get('en'), 'en-s') + '</div></div>') if mn else ''
    ol_cls = 'steps' + ('' if S('ruby') else ' steps2')
    # the header keeps the band and the picture beside the first steps (L3): header, band and padding 24 mm
    # (at least 60 mm in Book 1, 45 in Book 4: the band and two steps, so a box that breaks never shows its band
    # with one step and a stretch of empty tint)
    low = 60 if S('ruby') else 45
    ph = max([(size_(p) or G['IMAGES'][p]['print_size_mm'])[1] + 24 for p in imgs(n, 'activity')] + [low])
    key = f'act{n}'
    late = plan(f'apic-{n}') and bxc(key) == 'bx-break'     # the fill planner: picture beside the model, not the first step
    body = f'{pics}<ol class="{ol_cls}">{"".join(steps)}</ol>{say}'
    if late:
        ph = low
        w_ = max([(size_(p) or G['IMAGES'][p]['print_size_mm'])[0] for p in imgs(n, 'activity')] + [0])
        body = (f'<ol class="{ol_cls}">{"".join(steps[:-2])}</ol>{pics}<ol class="{ol_cls}">{"".join(steps[-2:])}</ol>'
                + (say.replace('say-model"', f'say-model" style="margin-right:{w_ + 4}mm"') if w_ else say))
    end = '<div class="clear"></div>' + minimum
    if minimum and len(steps) > 1 and S('ruby'):
        # the check line moves only together with the last step (never a lone box after a page turn)
        last = f'<ol class="{ol_cls}">{steps[-1]}</ol>'
        tail = '<div class="keepgrp">' + last + (say.replace('say-model"', f'say-model" style="margin-right:{w_ + 4}mm"') if late and w_ else say) + end + '</div>'
        if late:
            body = f'<ol class="{ol_cls}">{"".join(steps[:-2])}</ol>{pics}<ol class="{ol_cls}">{steps[-2]}</ol>'
        else:
            body = f'{pics}<ol class="{ol_cls}">{"".join(steps[:-1])}</ol>'
        body, end = body + tail, ''
    box = (f'<div class="activity box-tint {bxc(key)}" id="m-{key}">'
           + f'<div class="act-band">{hz(b.get("title_zh"), "act-zh", S("body") + 1)}'
           f'<span class="act-en" lang="en-AU">{esc(b.get("title_en"))}</span></div>'
           + body + end + '</div>')
    return boxed(key, header('activity', kept=False), box, ph)


def speak_card(b, u, key):
    m = b.get('model') or {}
    av = fig(G['SPEAK_AVATAR'], 'fl av-l') if G['SPEAK_AVATAR'] else ''
    return (f'<div class="speakcard bx-keep" id="m-{key}">{av}'
            + ('' if is_v3(u) else f'<div class="sc-head">{icon("mic", "ic-h")}{pill("听说")}</div>')
            + ((zh(b['prompt']['zh'], P(b['prompt'].get('pinyin')), S('body')) + en(b['prompt'].get('en'), 'en-s')) if b.get('prompt') else '')
            + zh(m.get('zh'), P(m.get('pinyin')), S('body'), cls='sc-m') + en(m.get('en'), 'en-s') + '<div class="clear"></div></div>')


def b_speaking(b, u, key=None):
    key = key or f'spk{u["unit_number"]}'
    if is_v3(u):              # the same subheading as every other group; the running head still says 说一说
        return (keep(subhead('说一说', 'Shuō yi shuō', 'Talk about it', f'sp{u["unit_number"]}') + cmark('speaking'), 38 if S('ruby') else 30)
                + speak_card(b, u, key).replace('speakcard bx-keep', 'speakcard speak-free'))
    if key.endswith('c'):         # in a side-by-side pair: a short card that never breaks
        return '<div class="keepgrp">' + header('speaking', kept=False) + speak_card(b, u, key) + '</div>'
    # full width: unframed, so the model may run on to the next page between lines (L4)
    return keep(header('speaking', kept=False), 38 if S('ruby') else 30) + speak_card(b, u, key).replace('speakcard bx-keep', 'speakcard speak-free')


def ican_box(b, key, cls=''):
    lis = [f'<li>{tick()}<div class="ic-t">' + zh(s.get('zh'), P(s.get('pinyin')), S('body')) + en(s.get('en'), 'en-s') + '</div></li>'
           for s in b.get('statements') or []]
    close = ''
    if b.get('closing_line_zh'):
        close = ('<div class="closing">' + zh(b['closing_line_zh'], P(b.get('closing_line_pinyin')), S('body'), blank='box1')
                 + '</div>')
    body = f'<ul class="ican">{"".join(lis)}</ul>{close}'
    w_from = next((k for k, x in enumerate(b.get('statements') or []) if x.get('write')), None)
    if w_from is not None and cls == 'ican-free':
        cells = [f'<div class="icl">{x[4:-5]}</div>' for x in lis]
        head = '<div class="ic-sub">' + zh('写一写', 'Xiě yi xiě', S('body'), tag='span') + ' <span class="sub-en" lang="en-AU">Write</span></div>'
        return (f'<div class="ican-box ican-free" id="m-{key}">{pair_rows(cells[:w_from], "prow ican-t")}'
                f'<div class="keepgrp">{head}{pair_rows(cells[w_from:], "prow ican-t")}{close}</div></div>')
    if cls == 'ican-free':      # full width: statements two to a row (left, right), the closing line under them
        cells = [f'<div class="icl">{x[4:-5]}</div>' for x in lis]
        # L3 (layout review 2): the closing line keeps the last row, and a last row of one statement keeps
        # the row before it, so a page never opens with one statement alone in the left column
        k = max(0, len(cells) - (3 if len(cells) % 2 else 2))
        return (f'<div class="ican-box ican-free" id="m-{key}">{pair_rows(cells[:k], "prow ican-t")}'
                f'<div class="keepgrp">{pair_rows(cells[k:], "prow ican-t")}{close}</div></div>')
    if close and lis:      # the closing line never stands alone at a page top: it keeps the last statement
        body = (f'<ul class="ican">{"".join(lis[:-1])}</ul>' if len(lis) > 1 else '') + \
               f'<div class="keepgrp"><ul class="ican">{lis[-1]}</ul>{close}</div>'
    return f'<div class="ican-box {cls or bxc(key)}" id="m-{key}">{body}</div>'


def b_ican(b, u=None, key=None):
    key = key or (f'ican{u["unit_number"]}' if u else 'icanback')
    return keep(header('i_can', kept=False), 43 if S('ruby') else 26) + ican_box(b, key, 'ican-free')


def choice_line(d):
    """The 拓展 swap of a take-home day: fewer times for the core characters, the optional ones instead."""
    c = d.get('choice')
    if not isinstance(c, dict):
        return ''
    return (f'<div class="hchoice">{zh(c.get("zh"), P(c.get("pinyin")), S("home") - 1, lead=going_further_badge())}'
            f'{en(c.get("en"), "en-xs")}</div>')


def home_head(skill):
    """The name of a column of 带回家: the skill tag, or in a V3 unit plain words."""
    return pill(skill) or f'<span class="hh-z">{furn(skill, "hh-p")}</span>'


def b_home(b, u):
    tracks = {t.get('stream'): t for t in b.get('tracks') or []}
    ls, rw = tracks.get('listen_speak', {}), tracks.get('read_write', {})
    days = sorted({d['day'] for t in (ls, rw) for d in t.get('days', [])})

    def cell(t, day):
        d = next((x for x in t.get('days', []) if x['day'] == day), None)
        if not d:
            return '<td class="hc"></td>'
        # no cross-reference chip (L8): the task text says what it builds on
        line = en(d.get('task_en'), 'en-xs')
        if poem and f'《{poem}》' in (d.get('task_zh') or ''):
            line = line.replace('</p>', f' <a class="pref" href="#rc-{u["unit_number"]}"></a></p>')
        return (f'<td class="hc"><span class="h-tick">{tick()}</span>'
                + zh(d.get('task_zh'), P(d.get('task_pinyin')), S('home')) + line + choice_line(d) + '</td>')
    poem = next((x.get('title_zh') for x in u['blocks'] if x['type'] == 'recite'), None)
    rows = ''.join(f'<tr id="h{u["unit_number"]}-{d}"><td class="hday"><span class="dayc">{icon("sun", "ic-sun")}<span class="day-n">{d}</span></span></td>'
                   f'{cell(ls, d)}{cell(rw, d)}</tr>' for d in days)
    # the header keeps the table head and the first day row (about 30 mm in Book 1, 22 mm in Book 4)
    return (keep(header('take_home', kept=False), 34 if S('ruby') else 24) + '<table class="home"><thead><tr><th class="th-d"></th>'
            f'<th class="th-l">{home_head("听说")}<span class="th-en" lang="en-AU">Listen &amp; Speak{"" if is_v3(u) else " · for everyone"}</span></th>'
            f'<th class="th-w">{home_head("读写")}<span class="th-en" lang="en-AU">Read &amp; Write{"" if is_v3(u) else " · if asked, or for more"}</span></th>'
            f'</tr></thead><tbody>{rows}</tbody></table>')


def radical_corners(rc, n):
    """The unit's corner, and a second one where it has one (radical_corner.also)."""
    return radical_corner(rc, n) + (radical_corner(rc['also'], n, '-also') if rc.get('also') else '')


def radical_corner(rc, n, suffix=''):
    """Radical corner (L18): one full-width panel on a fixed sub-grid: picture and radical at the left,
    the explanation and the family chips (four to a row, fixed width) at the right."""
    spot = ''.join(fig(p) for p in ([] if suffix else imgs(n, 'extension', lambda e: e['anchor'].startswith('radical corner'))))
    fam = ''.join(f'<span class="fchip">{hz(x.get("character"), "fc-g", beside=x.get("pinyin"))}<span class="fc-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>'
                  f'<span class="fc-en" lang="en-AU">{esc(x.get("meaning_en"))}</span></span>' for x in rc.get('family') or [])
    radc = (f'<span class="radc{" top" if rc.get("radical") in TOP_RADICALS else ""}">'
            f'{part_html(rc.get("radical"))}</span>'
            f'<div class="rc-name">{radical_name_html(rc.get("radical"), family=[x.get("character") for x in rc.get("family") or []])}</div>')
    explain = '' if S('ruby') else zh(rc.get('explain_zh'), None, S('body') - 2)      # Books 1-2: English only
    lab = f'<div class="rc-lab">{furn("部首")} <span lang="en-AU">Radical corner</span></div>'
    bar = subhead('部首', FURN_PY['部首'], 'Radical corner', f'sb{n}') if v3_now() else ''
    return (bar + f'<div class="radcell{" chbox" if v3_now() else ""}" id="rc{n}{suffix}">{"" if bar else lab}'
            f'<table class="rc-t"><tr><td class="rc-spot">{spot}</td><td class="rc-rad">{radc}</td>'
            '<td class="rc-txt">' + explain + en(rc.get('explain_en'), 'en-s')
            + f'<div class="fam">{fam}</div></td></tr></table></div>')


def b_extension(b, u):
    """拓展 (L4): never one frame. The ink section bar opens it; the running head marks every later page
    (拓展 · 续); cards, the radical corner, the reading and the writing task sit inside unframed."""
    n = u['unit_number']
    inner = W('full')
    out = []
    v3 = is_v3(u)
    cards = [] if v3 else b.get('cards') or []        # V3: they stand in 会认字
    head = header('extension', kept=False)
    facing = (b.get('reading') or {}).get('facing')
    if cards:
        out.append(card_grid(cards, None, cls='ext-cards', head=head, bkey=(n, 'extension')))
    elif v3 and b.get('reading') and not facing:
        pass                    # the bar goes with the reading's page below, or it is left alone at a page foot
    else:
        # a reading too long for one page with its questions opens on a left page: the questions then face it
        out.append('<div class="xr-left">' + keep(head) + '</div>' if (b.get('reading') or {}).get('facing') else keep(head))
    rd = b.get('reading')
    if rd and v3:
        page = reading_page(b, n)
        out.append('<div class="keepgrp">' + head + page + '</div>' if not (cards or facing) else page)
    elif rd:
        pics = imgs(n, 'extension', lambda e: e['anchor'].startswith('拓展阅读'))
        wide = [p for p in pics if G['IMAGES'][p]['placement'] == 'wide']
        out.append(f'<div class="ext-reading" id="er{n}">')
        sub = (f'<div class="sub-h">{icon("book", "ic-h")}{furn("拓展阅读")}<span class="sub-en" lang="en-AU">Reading</span></div>')
        fr = [p for p in pics if p not in wide]
        late = plan(f'rpic-{n}') and fr and not wide
        # run 6 (B1 p140): a wide 拓展阅读 picture that holds the reading back goes after the reading and its
        # 读后 questions, so the reading opens with its text on the page before
        wlate = bool(plan(f'rpic-{n}') and wide)
        if wide and not wlate:
            out.append('<div class="keepgrp">' + sub + ''.join(fig(p, 'wide-pic') for p in wide) + KWN + '</div>')
        elif wlate:
            out.append(keep(sub, 30))
        elif late:
            out.append(keep(sub, 30))         # the fill planner: the reading opens with its text (L1)
        else:
            out.append(keep(sub, max([(big_size(p) or G['IMAGES'][p]['print_size_mm'])[1] + 14 for p in fr] + [22])))
        if not late:
            out += [fig(p, 'fr', size=big_size(p)) for p in fr]
        out.append(zh(rd.get('title_zh'), P(rd.get('title_pinyin')), S('text_title'), cls='t-title'))
        pys = rd.get('paragraphs_pinyin') or []
        paras = [zh(z, P(pys[k] if k < len(pys) else None), S('text'), cls='para') for k, z in enumerate(rd.get('paragraphs_zh') or [])]
        if late:
            paras[1:1] = [fig(p, 'fr', size=big_size(p)) for p in fr]
        out += paras
        if rd.get('notes'):
            out.append(en(r5.fmt_answer(rd['notes']), 'en-s'))
        out.append('<div class="clear"></div>' + after_tasks(rd.get('after_tasks'))
                   + (''.join(fig(p, 'wide-pic wide-late') for p in wide) if wlate else '') + '</div>')
    wt = b.get('writing_task')
    if wt and v3:
        # 拓展写作 on the ground of 拓展: the task, the frame a line at a time, room for the longest answer
        sc = wt.get('scaffold_zh') or []
        sc = sc.split('\n') if isinstance(sc, str) else sc
        cell = min(S('box'), wt.get('cell_mm') or 99)             # a long task may set a smaller square (a composition sheet)
        ov = 0.75 * 0.3528
        per = int((inner - 2 * S('pad') - 1.5 - ov) // (cell - ov))
        # enough squares for what a child would write: the frame's own characters and marks, plus four a blank
        need = sum(len(re.sub(r'[（(][^）)]*[）)]|＿+|……', '', s)) + 4 * len(re.findall(r'＿+|……', s)) for s in sc)
        rows = math.ceil(wt.get('cells', max(2 * per, need)) / per)
        sq = f'<span class="{"tz" if G["BOOK"] <= 2 else "tz gz"}" style="width:{cell}mm;height:{cell}mm"></span>'
        # two columns fill top to bottom, so an odd count would read 1, 3, 2: it stands in one column
        # Book 1: short starters run on one after another, so the poem and its steps keep to one page
        run = G['BOOK'] == 1 and len(sc) > 1 and sum(hanlen(x) for x in sc) <= 30
        out.append(f'<div class="wtask xr-wk" id="w{n}">' + subhead('拓展写作', FURN_PY['拓展写作'], 'Writing', f'st{n}') + '<div class="chbox xr-wt">'
                   + zh(wt.get('zh'), P(wt.get('pinyin')), S('body')) + en(wt.get('en'), 'en-s')
                   + f'<div class="xr-sc{" xr-run" if run else " xr-sc2" if G["BOOK"] <= 2 and len(sc) % 2 == 0 else ""}">' + ''.join(zh(s, None, S('home'), cls='xr-scl') for s in sc) + '</div>'
                   + '<div class="tzrows">' + f'<div class="tzrow" style="height:{cell}mm">{sq * per}</div>' * rows + '</div></div></div>')
    elif wt:
        sc = wt.get('scaffold_zh') or []
        per = per_row(inner)
        # layout review 3 (A1): the grid's total rows are the fill planner's u{n}-wrows, at least WGRID_MIN
        # and at most WGRID_CAP, wherever the rows lie. The task, its frame and the first WGRID_MIN rows are
        # one keep unit, so the grid always starts under its task; the planner adds rows only on the page
        # where that unit ends (the unit's last page), and only as many as fit there, so growth never
        # starts a page. The line under the grid says where to finish a longer answer (both books).
        lo, cap = wgrid()
        nrows = min(cap, max(lo, plan(f'u{n}-wrows') or lo))
        more = (boxes((nrows - lo) * per, inner, wrap='tz-more') if nrows > lo else '')
        out.append(f'<div class="wtask" id="w{n}"><div class="wkeep"><div class="sub-h">{icon("pencil", "ic-h")}{furn("拓展写作")}'
                   f'<span class="sub-en" lang="en-AU">Writing</span>{pill("读写")}</div>'
                   + zh(wt.get('zh'), P(wt.get('pinyin')), S('body')) + en(wt.get('en'), 'en-s')
                   + ('<div class="scaffold">' + ''.join(zh(s, None, S('home'), tag='span', cls='scf') for s in sc) + '</div>' if sc else '')
                   + boxes(lo * per, inner, wrap='tz-first') + '</div>' + more
                   + (zh('写不完的，写在练习本上。', None, S('body') - 2, cls='wclose') if S('ruby') else '')
                   + en(('' if S('ruby') else '写不完的，写在练习本上。 ') + 'Finish in your exercise book if you need more room.', 'en-s wclose')
                   + '</div>')
    return ''.join(out)


def b_test(b, u):
    """闯关小挑战 (writing table V3): one page, the whole class sits the same test, the last question is 选做 and has no
    boxes. The listening script and the answers are never printed here."""
    n = u['unit_number']
    out = [header('unit_test', extra=f'<span class="tst-name">{furn("名字")} <span class="tst-l"></span></span>')]
    W_ = W('full') - hang()
    for p in b.get('parts') or []:
        k = p['kind']
        if k == 'read_match':
            pairs = [dict(left=x['left'], right=p['pairs'][j]['right']) for x, j in zip(p['pairs'], p['order'])]
            body = '<table class="match match-w tst-m">' + ''.join(
                f'<tr><td class="ml">{hz(x["left"], "", S("stem"), force=True)}</td><td class="md"><span class="dot"></span></td>'
                f'<td class="mgap"></td><td class="md"><span class="dot"></span></td>'
                + (f'<td class="mr">{hz(x["right"], "", S("stem"), force=True)}</td></tr>' if re.match('[“《]?[\u4e00-\u9fff]', x['right'])
                   else f'<td class="mr" lang="en-AU">{esc(x["right"])}</td></tr>')
                for x in pairs) + '</table>'
        elif k == 'listen_circle':
            body = '<table class="tst-c"><tr>' + ''.join(
                f'<td>{subn(j + 1)}' + ''.join(f'<div class="tst-o">{hz(o, "", S("stem"), force=True)}</div>' for o in r) + '</td>'
                for j, r in enumerate(p['rows'])) + '</tr></table>'
        elif k == 'speak':
            pys = p.get('stem_pinyin') or []
            body = '<ol class="stems">' + ''.join(
                f'<li class="si">' + zh(z, pys[j] if S('ruby') and j < len(pys) else None, S('stem'), cls='sub', lead=subn(j + 1)) + '</li>'
                for j, z in enumerate(p['stem_zh'])) + '</ol>'
        elif k == 'pinyin_write':
            body = '<table class="tst-p"><tr>' + ''.join(
                f'<td>{subn(j + 1)}<div class="tst-py" lang="zh-Latn-pinyin">{esc(w["answer_pinyin"])}</div>'
                f'<div class="tst-en" lang="en-AU">{esc(w["en"])}</div>{boxes(len(w["answer"]), 40)}</td>'
                for j, w in enumerate(p['words'])) + '</tr></table>'
        elif k == 'write_sentences':
            body = '<ol class="stems">' + ''.join(
                # the cue in Pinyin and English only: its characters would give the answer away
                f'<li class="si"><p class="pyl stem-py sub" lang="zh-Latn-pinyin">{subn(j + 1)}{esc(c["pinyin"])}</p>'
                f'<p class="enq enq-u" lang="en-AU">{esc(c["en"])}</p>{boxes(per_row(W_), W_, wrap="tz-out")}</li>'
                for j, c in enumerate(p['cues'])) + '</ol>'
        else:
            body = ''
        ch = p.get('choice') is True
        out.append(f'<div class="ex tst{" chbox" if ch else ""}{" tst-next" if p.get("new_page") else ""}" id="ut{n}-{p["n"]}"><div class="ex-top">'
                   + zh(p['prompt_zh'], P(p.get('prompt_pinyin')), S('prompt'), cls='prompt hang',
                        lead=ex_number(p['n']) + (going_further_badge() if ch else ''))
                   + f'<p class="prompt-en" lang="en-AU">{esc(p["prompt_en"])}</p></div><div class="ex-b">{body}</div></div>')
    return ''.join(out)


def wgrid():
    """The unit-end 拓展写作 grid (layout review 3): (rows kept with the task, most rows in all)."""
    return (2, 10) if S('ruby') else (3, 14)


BLOCKS = {
    'review': b_review, 'recite': b_recite, 'characters_core': b_chars, 'vocabulary': b_vocab,
    'text': b_text, 'culture': b_culture, 'exercises': b_exercises, 'activity': b_activity,
    'speaking': b_speaking, 'i_can': b_ican, 'take_home': b_home, 'extension': b_extension,
    'unit_test': b_test,
}


def core_sentences_box(u, after_text=False):
    """Compact core sentences summary box on unit opener (B1R-004)."""
    cs = u.get('core_sentences') or []
    if not cs:
        return ''
    cells = []
    big = not after_text and not any(b['type'] == 'review' for b in u['blocks'])
    cs_pt = 20 if S('ruby') and big else max(10.5, S('body') - 1.5)
    for item in cs:
        z_txt = (item.get('zh') or '').replace('__', '＿＿')
        py_txt = P(item.get('pinyin'))
        ext_tag = (f' <span class="cs-ext">（{furn("拓展")}）</span>'
                   if item.get('is_extension') else '')
        note = item.get('pattern_note_en') or ''
        note_html = f'<div class="cs-note" lang="en-AU">{esc(note)}</div>' if note else ''
        cells.append(
            f'<div class="cs-item">'
            f'<div class="cs-zh">{zh(z_txt, py_txt, cs_pt, blank="line", tag="span")}{ext_tag}</div>'
            + (f'<div class="cs-en" lang="en-AU">{esc(item.get("en") or "")} <span class="cs-note">{esc(note)}</span></div>' if S('ruby')
               else f'<div class="cs-en" lang="en-AU">{esc(item.get("en") or "")}</div>{note_html}') +
            f'</div>'
        )
    rows = []
    if big:
        # Unit 1 has no review: its key sentences stand one under the other, larger, and fill the opening page
        big = ''.join(f'<tr><td class="cs-c">{c}</td></tr>' for c in cells)
        return ('<div class="cs-box cs-big"><div class="cs-head"><span class="cs-hz">' + furn('核心句型') + '</span>'
                f'<span class="cs-hd-en" lang="en-AU"> · Key Sentences</span></div><table class="cs-grid">{big}</table></div>')
    for k in range(0, len(cells), 2):
        left = cells[k]
        right = cells[k + 1] if k + 1 < len(cells) else ''
        rows.append(f'<tr><td class="cs-c">{left}</td><td class="cs-c">{right}</td></tr>')
    return (
        '<div class="cs-box">'
        '<div class="cs-head"><span class="cs-hz">' + furn('核心句型') + '</span>'
        '<span class="cs-hd-en" lang="en-AU"> · Key Sentences</span></div>'
        f'<table class="cs-grid">{"".join(rows)}</table>'
        '</div>'
    )


def title_pinyin(z, cls):
    """The pinyin line of a unit title, while the title holds a character not yet taught."""
    return f'<div class="{cls}" lang="zh-Latn-pinyin">{esc(pinyin_line(z))}</div>' if any(need(z)) else ''


def op_num(n):
    z = f'第{cn_num(n)}课'
    if not any(need(z)):
        return f'<span class="op-num" lang="zh-Hans">{esc(z)}</span>'
    return (f'<span class="op-num op-num2"><span class="on-p" lang="zh-Latn-pinyin">{esc(pinyin_line(z))}</span>'
            f'<span class="on-z" lang="zh-Hans"{PYDONE}>{esc(z)}</span></span>')


def opener(u):
    n = u['unit_number']
    B = {b['type']: b for b in u['blocks']}
    # the fill planner may cut the opener picture by up to 25 mm (Book 1) / 20 mm (Book 4) so that the
    # review fits the opener page (layout review 2); the picture is cropped equally top and bottom
    cut = max(0, plan(f'opart-{n}'))
    art = ''.join(fig(p, size=(G['IMAGES'][p]['print_size_mm'][0], G['IMAGES'][p]['print_size_mm'][1] - cut) if cut else None)
                  for p in imgs(n, 'opener'))
    if cut:
        art = f'<div class="op-art" style="height:{S("op_h") - cut}mm">{art}{brush_edge()}</div>'
    else:
        art = f'<div class="op-art">{art}{brush_edge()}</div>'
    # DB-08: the title never wraps. The band is a fixed table (number · title); the title steps
    # down from unit_zh only if its characters (1 em each) would not fit its cell.
    title_w = 180 - (S('op_circ') + 4) - 3
    nz = max(1, hanlen(u.get('title_zh')))
    tsize = min(S('unit_zh'), math.floor(title_w / (nz * 0.3528) * 2) / 2)
    return (f'<div class="opener" id="u{n}"><div id="op{n}">'
            f'{art}'
            f'<table class="op-band"><tr><td class="op-nc">{op_num(n)}</td>'
            f'<td class="op-titles">{title_pinyin(u.get("title_zh"), "op-py")}<div class="op-zh" lang="zh-Hans"{PYDONE if S("ruby") else ""} style="font-size:{tsize}pt">{esc(u.get("title_zh"))}</div>'
            f'<div class="op-en" lang="en-AU">{esc(u.get("title_en"))}</div></td></tr></table>'
            f'{core_sentences_box(u) if G["BOOK"] != 1 else ""}'
            f'</div></div>')


def speak_ican(sb, ib, u):
    """说一说 and 这一课我会 (L2, L5): side by side only when both fit a column and their measured heights
    are within 30 mm (one unbreakable row, nothing beside an empty column); otherwise stacked full
    width in content order."""
    n = u['unit_number']
    hs, hi = mh(f'spk{n}c'), mh(f'ican{n}c')
    if hs and hi and abs(hs - hi) <= 30 and max(hs, hi) < HALF_PAGE:
        return (f'<div class="cstart"></div><table class="pair2 block b-speak-ican" id="b{n}-speaking"><tr>'
                f'<td class="p2l">{b_speaking(sb, u, f"spk{n}c")}</td>'
                f'<td class="p2r"><div class="keepgrp">{header("i_can", kept=False)}{ican_box(ib, f"ican{n}c", "bx-keep")}</div></td>'
                f'</tr></table><div class="cend"></div>')
    return (f'<div class="block b-speaking" id="b{n}-speaking"><div class="cstart"></div>{b_speaking(sb, u)}<div class="cend"></div></div>'
            f'<div class="block b-i_can" id="b{n}-i_can"><div class="cstart"></div>{b_ican(ib, u)}<div class="cend"></div></div>')


def grammar_box(u):
    """One strip a pattern: the unit's own, and a second where it has one (grammar_note.also)."""
    g = u['grammar_note']
    return strip(u, g, '') + (strip(u, g['also'], '-also') if g.get('also') else '')


def strip(u, g, suffix):
    """句型: a compact strip straight under the 课文 (John, 31 Dec 2026, choice 2B): the pattern and its note on one
    line, the two examples on the next."""
    ex = ''.join(zh(x.get('zh'), P(x.get('pinyin')), S('body'), tag='span') for x in g.get('examples') or [])
    return (f'<div class="block b-grammar" id="b{u["unit_number"]}-grammar{suffix}"><div class="cstart"></div><div class="keepgrp gram">'
            f'<div class="gr"><span class="gr-label">{furn("句型")}</span>' + zh(g.get('pattern'), None, S('body') + 1, tag='span')
            + zh(g.get('note_zh'), P(g.get('note_pinyin')), S('body'), tag='span')
            + f'<span class="gr-en" lang="en-AU">{esc(g.get("note_en"))}</span></div>'
            + f'<div class="gr">{ex}</div></div><div class="cend"></div></div>')


def grammar_index(units):
    """One index page a book: every pattern and the unit that shows it."""
    rows = ''.join(f'<tr><td><span class="ucirc">{esc(u["unit_number"])}</span></td><td>{hz(g["pattern"])}</td>'
                   f'<td>{hz(g["examples"][0]["zh"])}</td></tr>'
                   for u in units if u.get('grammar_note') for g in (u['grammar_note'], u['grammar_note'].get('also')) if g)
    if not rows:
        return ''
    return ('<section class="back appendix">' + fm_head('句型索引', 'Sentence Patterns')
            + f'<table class="apx">{rows}</table></section>')


def print_order(u):
    """The order Book 1 prints a unit in (John, 1 Jan 2027: listen and speak before writing; the text first).
    The content file keeps its canonical block order, which the checks read."""
    blocks = u['blocks']
    if G['BOOK'] != 1:
        return blocks
    by = {b['type']: b for b in blocks}
    chant = by.get('recite', {}).get('author') == '本书原创'      # an original chant opens; a classical poem closes
    order = ['review', 'recite' if chant else None, 'text', 'vocabulary', 'characters_core', 'culture', 'exercises',
             'activity', 'speaking', 'i_can', 'take_home', 'extension', None if chant else 'recite', 'unit_test']
    out = [by[t] for t in order if t and t in by]
    assert len(out) == len(blocks), f'print order drops a block in unit {u["unit_number"]}'
    return out


def render_unit(u):
    n = u['unit_number']
    CUR['unit'] = n
    CUR['blocks'] = u['blocks']
    CUR['v3_sample'] = bool(u.get('v3_sample'))
    r5.CURRENT_UNIT[0] = n
    out = [f'<section class="unit u{n}" data-unit="{n}">', opener(u)]
    blocks = print_order(u)
    k = 0
    while k < len(blocks):
        b = blocks[k]
        t = b.get('type')
        if t == 'speaking' and k + 1 < len(blocks) and blocks[k + 1].get('type') == 'i_can':
            out.append(speak_ican(b, blocks[k + 1], u))
            k += 2
            continue
        fn = BLOCKS.get(t)
        if fn:
            # .block resets the running 'continued' label; .cend clears it again where the block ends
            flow = ' flow' if t == 'recite' and plan(f'recflow-{n}') == 1 else ''
            out.append(f'<div class="block b-{esc(t)}{flow}" id="b{n}-{esc(t)}"><div class="cstart"></div>' + fn(b, u) + '<div class="cend"></div></div>')
            if t == 'text' and G['BOOK'] == 1 and u.get('core_sentences'):      # sentence patterns stand after the text
                out.append(f'<div class="block b-cs" id="b{n}-cs"><div class="cstart"></div><div class="keepgrp">'
                           f'{core_sentences_box(u, after_text=True)}</div><div class="cend"></div></div>')
            if t == 'text' and u.get('grammar_note'):
                out.append(grammar_box(u))
        k += 1
    out.append('</section>')
    return '\n'.join(out)


# --------------------------------------------------------------------------
# Cover, imprint, front matter (§6, §11)
# --------------------------------------------------------------------------
def series_line():
    if not S('ruby'):
        return esc(SERIES_LINE)
    z, e = SERIES_LINE.split('　')
    return f'<span{PYDONE}>{esc(z)}</span> <span class="cv-series-py" lang="zh-Latn-pinyin">{esc(FURN_PY[z])}</span>　{esc(e)}'


def ruby_word(pairs, cls=''):
    return ''.join(f'<ruby class="{cls}"><rb{PYDONE if S("ruby") else ""}>{esc(z)}</rb><rt>{esc(p)}</rt></ruby>' for z, p in pairs)


def cover():
    r5.CURRENT_UNIT[0] = 0
    c = G['CFG']
    child = ''.join(fig(p, 'cover-child') for p in imgs(0, 'cover'))
    tpy = ''.join(f'<td class="cv-tpy" lang="zh-Latn-pinyin">{esc(p)}</td>' for _, p in c['title'])
    tzh = ''.join(f'<td class="cv-tzh"{PYDONE if S("ruby") else ""}>{esc(z)}</td>' for z, _ in c['title'])
    school_zh = (ruby_word(SCHOOL_ZH, 'cv-r') if G['BOOK'] <= 2 else esc(''.join(z for z, _ in SCHOOL_ZH)))
    return (f'<section class="cover" id="cover"><div class="cv-ground"></div><div class="cv-lines"></div><div class="cv-glow"></div>'
            f'<div class="cv-school"><div class="cv-school-en" lang="en-AU">{esc(SCHOOL_EN)}</div>'
            f'<div class="cv-school-zh" lang="zh-Hans">{school_zh}</div></div>'
            f'<div class="cv-pig"><div class="cv-glyph" lang="zh-Hans"{PYDONE if S("ruby") else ""}>{esc(c["pigment"])}</div>'
            f'<div class="cv-pig-py" lang="zh-Latn-pinyin">{esc(c["pig_py"])}</div><div class="cv-pig-en" lang="en-AU">{esc(c["pig_en"])}</div></div>'
            f'<div class="cv-window">{child}</div>'
            f'<div class="cv-titleblock"><div class="cv-series" lang="zh-Hans">{series_line()}</div>'
            f'<table class="cv-title" lang="zh-Hans"><tr>{tpy}</tr><tr>{tzh}</tr></table>'
            f'<div class="cv-sub" lang="en-AU">{esc(c["subtitle"])}</div>'
            f'<div class="cv-en" lang="en-AU">{esc(COVER_EN)}</div></div>'
            f'<div class="cv-bottom"><div class="cv-years" lang="en-AU">{esc(c["years"])}</div>'
            + (f'<div class="cv-level" lang="en-AU">{"<br>".join(esc(x) for x in c["align"])}</div>' if c["align"] else '')
            + '</div>'
            '</section>')


def imprint():
    c = G['CFG']
    bd = G['BD']
    return (f'<section class="fm imprint">'
            f'<div class="imp-mark"><span lang="zh-Hans"{PYDONE if S("ruby") else ""}>{esc(c["pigment"])}</span></div>'
            f'<div class="imp-title">{furn(G["D"].get("series_title_zh", "中文课本"))} {furn(c["book_zh"])} · '
            f'{furn(bd.get("band_name_zh"))}</div>'
            f'<div class="imp-en" lang="en-AU">{esc(c["book_en"])} · {esc(bd.get("band_name_en"))} · {esc(c["subtitle"])}</div>'
            f'<dl class="imp-dl" lang="en-AU">'
            f'<dt>School</dt><dd>{esc(SCHOOL_EN)}, Melbourne, Victoria</dd>'
            f'<dt>Series</dt><dd>中文课本 Chinese Language Series, Books 1–4</dd>'
            f'<dt>Edition</dt><dd>Student edition (December 2026)</dd>'
            f'<dt>ISBN</dt><dd>to be assigned</dd>'
            f'<dt>Years</dt><dd>{esc(c["years"])}</dd>'
            f'<dt>Stroke order</dt><dd>Stroke outlines from Make Me a Hanzi (hanzi-writer-data), Arphic Public License.</dd>'
            f'</dl></section>')


def fm_head(z, e, sid=None):
    i = f' id="{sid}"' if sid else ''
    return keep(f'<div class="fm-h"{i}><span class="fm-zh" lang="zh-Hans"{PYDONE if furn_py(z) else ""}>{esc(z)}</span>{furn_py(z)} '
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
        names = ''.join(f'<span class="mname">{hz(x, beside=G["NAME_PY"].get(x, ""))}'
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
                       f'<td class="cv-zh">{zh(x.get("zh"), None, S("body"), beside=x.get("pinyin"))}</td><td class="cv-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</td>'
                       f'<td class="cv-en" lang="en-AU">{esc(x.get("en"))}</td></tr>' for x in cv)
        # L9 (layout review 2): the marks the layout adds are keyed here with the same graphics
        # John, 31 Dec 2026: a book on writing table V3 prints no 听说 / 读写 label on an exercise (each task line
        # opens with its verb); the two names stand only over the columns of the take-home table
        if all(is_v3(u) for u in G['BD']['units']):
            where = (('Listen and speak. The left-hand column of the take-home table.'),
                     ('Read and write. The right-hand column of the take-home table.'))
        else:
            where = (("Listen and speak. The tag after an item's number: you do this item by listening and talking. "
                      'It is on the take-home table too.'),
                     ("Read and write. The tag after an item's number: you do this item by reading and writing."))
        rows += ''.join(f'<tr><td class="cv-ic"></td><td class="cv-zh">{pill(z)}</td><td class="cv-py" lang="zh-Latn-pinyin">{y}</td>'
                        f'<td class="cv-en" lang="en-AU">{esc(w)}</td></tr>'
                        for z, y, w in (('听说', 'tīng shuō', where[0]), ('读写', 'dú xiě', where[1])))
        rows += (                 f'<tr><td class="cv-ic">{icon("anchor", "ic-h")}</td><td class="cv-zh"></td><td class="cv-py"></td>'
                 '<td class="cv-en" lang="en-AU">Key character. The anchor at the corner of one card a unit marks the character '
                 'the unit is built around.</td></tr>'
                 f'<tr><td class="cv-ic">{icon("star", "ic-h vstar")}</td><td class="cv-zh"></td><td class="cv-py"></td>'
                 '<td class="cv-en" lang="en-AU">Must know. A star beside a word in the word list marks a word you must know.</td></tr>')
        sec.append(fm_head('怎么用这本书', 'How to use this book') + f'<table class="conv-t">{rows}</table>')
    if ip:
        grid = ''.join(f'<span class="icell">{hz(x.get("zh"), "ic-g", beside=x.get("pinyin"))}'
                       f'<span class="ic-py" lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span></span>' for x in ip.get('rows') or [])
        # after the pinyin page (Book 1), so the front matter packs into whole pages (L16)
        instr = ('<section class="fm fm-flow"><div class="instr keepgrp">' + fm_head(ip.get('title_zh'), ip.get('title_en'))
                 + zh(ip.get('note_zh'), P(ip.get('note_pinyin')), S('body')) + en(ip.get('note_en'), 'en-body')
                 + f'<div class="igrid">{grid}</div></div></section>')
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
                   + '<div class="tones">' + ''.join(cells) + ''.join(neutral) + '</div></div>'
                   + ''.join(f'<div class="keepgrp cs-box"><div class="cs-head"><span class="cs-hz">{furn(c.get("title_zh"))}</span>'
                             f'<span class="cs-hd-en" lang="en-AU"> · {esc(c.get("title_en"))}</span></div>'
                             + ''.join(f'<div class="cs-item" lang="zh-Latn-pinyin">{esc("　".join(r.split()))}</div>' for r in c.get('rows') or [])
                             + '</div>' for c in pp.get('charts') or [])
                   + en(pp.get('note_en'), 'en-body') + '</section>')
    sp = fm.get('stroke_page')
    if sp:
        def stroke_table(rows):
            return '<table class="apx">' + ''.join(
                f'<tr><td>{hz(x.get("zh") or x.get("name"), beside=x.get("pinyin"))}</td><td lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</td>'
                f'<td lang="en-AU">{esc(x.get("en"))}</td><td>{hz(x.get("example"))}</td></tr>' for x in rows) + '</table>'
        out.append('<section class="fm fm-flow"><div class="keepgrp">' + fm_head(sp.get('title_zh'), sp.get('title_en'))
                   + en(sp.get('body_en'), 'en-body') + stroke_table(sp.get('strokes') or []) + '</div>'
                   + '<div class="keepgrp">' + stroke_table(sp.get('rules') or []) + '</div></section>')
    if ip:
        out.append(instr)
    ct = (fm.get('contents') or {}).get('rows') or []
    rows = []
    for r in ct:
        n = r.get('unit_number')
        chips = ''.join(f'<span class="ct-chip"><span class="op-chip sm"{PYDONE if S("ruby") else ""}><span class="hz" lang="zh-Hans">{esc(c)}</span></span>'
                        + (f'<span class="ct-cp" lang="zh-Latn-pinyin">{esc(G["CARD_PY"].get(c))}</span>' if any(need(c)) else '') + '</span>'
                        for c in r.get('core_characters') or [])
        rows.append(f'<tr><td class="ct-n"><span class="ucirc">{n}</span></td>'
                    f'<td class="ct-t"><div class="ct-tz" lang="zh-Hans"{PYDONE if S("ruby") else ""}>{esc(r.get("title_zh"))}</div>{title_pinyin(r.get("title_zh"), "ct-tp")}<div class="ct-te" lang="en-AU">{esc(r.get("title_en"))}</div></td>'
                    f'<td class="ct-x"><div>{icon("book", "ic-s")}{hz(r.get("text_title_zh"), size=11)}</div>'
                    f'<div>{icon("seal", "ic-s")}{hz(r.get("recite_zh"), size=11)} <span class="en-xs" lang="en-AU">{esc(r.get("recite_en"))}</span></div></td>'
                    f'<td class="ct-c">{chips}</td></tr>')
    # the contents is a page of its own straight after the imprint, never split (L16)
    out.insert(2, '<section class="fm contents">' + fm_head('目录', 'Contents') + '<table class="toc">' + ''.join(rows) + '</table></section>')
    return '\n'.join(out)


# --------------------------------------------------------------------------
# Back matter (§11)
# --------------------------------------------------------------------------
def back_review(rv):
    r5.CURRENT_UNIT[0] = 9
    out = ['<section class="back backreview" id="back" data-backmatter="1">', fm_head(rv.get('title_zh'), rv.get('title_en'))]
    # the review picture sits inside the review box (L18, layout review 2), not across its header
    pics = ''.join(fig(p, 'fr') for p in imgs(0, 'back_matter'))
    for b in rv.get('blocks') or []:
        t = b.get('type')
        note = zh(b.get('note_zh'), P(b.get('note_pinyin')), S('body')) + en(b.get('note_en'), 'en-s') if b.get('note_zh') else ''
        if t == 'review':
            out.append('<div class="block"><div class="cstart"></div>' + header('review') + '<div class="box-tint review">' + pics
                       + char_circles(b.get('read_chars') or [], cls='rcirc rv') + sight_row(b.get('recognise_chars'))
                       + '<div class="say">' + say_table(b.get('say_prompts') or []) + '</div>')
            ft = b.get('find_task')
            if ft:
                out.append('<div class="find">' + pill('读写') + zh(ft.get('zh'), P(ft.get('pinyin')), S('body'), cls='inl') + en(ft.get('en'), 'en-s') + '</div>')
            out.append('<div class="clear"></div></div><div class="cend"></div></div>')
        elif t == 'recite_index':
            rows = ''.join(f'<tr><td><span class="ucirc">{esc(x.get("unit"))}</span></td>'
                           f'<td>{icon("seal", "ic-s")}{hz(x.get("title_zh"), "ri-zh")}</td>'
                           f'<td lang="en-AU">{esc(x.get("title_en"))}</td>'
                           f'<td>{hz(str(x.get("dynasty") or "") + " · " + str(x.get("author") or ""))}</td><td>{tick()}</td></tr>'
                           for x in b.get('items') or [])
            out.append('<div class="block"><div class="cstart"></div>' + header('recite') + note + f'<table class="ridx">{rows}</table><div class="cend"></div></div>')
        elif t == 'character_recall':
            rows = ''.join(f'<tr><td><span class="ucirc">{esc(x.get("unit"))}</span></td>'
                           f'<td class="cr-t">{hz(x.get("title_zh"))}</td>'
                           f'<td>' + ''.join(f'<span class="rchip">{tick()}{hz(c)}</span>' for c in x.get('core') or [])
                           + '</td><td>' + ''.join(f'<span class="rchip ext">{tick()}{hz(c)}</span>' for c in x.get('extension') or [])
                           + '</td></tr>' for x in b.get('rows') or [])
            out.append('<div class="block"><div class="cstart"></div>' + header('characters_core') + note
                       + f'<table class="recall"><thead><tr><th></th><th></th><th>{icon("tian", "ic-s")}</th><th>{ext_badge()}</th></tr></thead>{rows}</table><div class="cend"></div></div>')
        elif t == 'vocabulary_review':
            st = b.get('say_task') or {}
            def vr_chips(ws_):
                # run 6b (L18): the word chips of a unit in balanced rows, none alone on a row (B1 p142)
                parts = [f'<span class="chip">{hz(w.get("word"), beside=w.get("pinyin"))}<span class="chip-py" lang="zh-Latn-pinyin">{esc(w.get("pinyin"))}</span></span>'
                         for w in ws_]
                wd = [max(label_mm(w.get('word'), 11), py_mm(w.get('pinyin') or '', S('voc_py'))) + 3.4 + 1 for w in ws_]
                return join_rows(parts, balanced_rows(wd, (W('full') - 5) / 2 - 1))
            units = ''.join(f'<div class="vr-unit"><div class="vr-h"><span class="ucirc">{esc(x.get("unit"))}</span>'
                            f'{hz(x.get("title_zh"))}</div><div class="chips">'
                            + vr_chips(x.get('words') or []) + '</div></div>' for x in b.get('units') or [])
            out.append('<div class="block"><div class="cstart"></div>' + header('vocabulary') + note
                       + ('<div class="find">' + pill('听说') + zh(st.get('zh'), P(st.get('pinyin')), S('body'), cls='inl') + en(st.get('en'), 'en-s') + '</div>' if st else '')
                       + f'<div class="vr-units">{units}</div><div class="cend"></div></div>')
        elif t == 'i_can':
            out.append('<div class="block ican2"><div class="cstart"></div>' + b_ican(b) + '<div class="cend"></div></div>')      # two columns: no near-empty last page (DB-07)
        elif t == 'self_check':
            out.append('<div class="block ican2"><div class="cstart"></div>' + header('self_check', kept=False)
                       + ican_box(b, 'selfcheck', 'ican-free') + note + '<div class="cend"></div></div>')
    out.append('</section>')
    return '\n'.join(out)


def appendix(ap):
    def tbl(heads, rows, cls='apx'):
        return (f'<table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in heads) + '</tr></thead><tbody>'
                + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')

    def h2(z, e):
        return keep(f'<h2 class="apx-h">{furn(z)} <span class="en-h" lang="en-AU">{esc(e)}</span></h2>')

    def th(z):
        return furn(z)
    out = ['<section class="back appendix">', fm_head('附录', 'Appendix')]
    for key, z, e in (('core_characters', '会写的字（核心）', 'Core characters'),
                      ('extension_characters', '会写的字（拓展）', 'Extension characters')):
        items = ap.get(key) or []
        if items:
            out.append(h2(z, e) + '<div class="apx-cols">' + tbl(['#', th('字'), 'pinyin', 'English', th('画'), th('部首'), th('课')], [
                [esc(x.get('n')), hz(x.get('character'), 'apx-zh', beside=x.get('pinyin')), f'<span lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>',
                 f'<span lang="en-AU">{esc(x.get("meaning_en"))}</span>', esc(x.get('strokes')), part_html(x.get('radical')), esc(x.get('unit'))]
                for x in items]) + '</div>')
    rc = ap.get('recognise_characters') or []
    if rc:
        py = lambda t: f'<span lang="zh-Latn-pinyin">{esc(t)}</span>'
        out.append(h2('会认的字', 'Characters to recognise') + '<div class="apx-cols">' + tbl([th('字'), 'pinyin', th('词'), 'pinyin', th('课')], [
            [hz(x.get('character'), 'apx-zh', beside=x.get('pinyin') or G['CARD_PY'].get(x.get('character'))),
             py(x.get('pinyin') or G['CARD_PY'].get(x.get('character'), '')),
             hz(x.get('word'), 'apx-zh', beside=x.get('word_pinyin')), py(x.get('word_pinyin') or ''), esc(x.get('unit'))]
            for x in rc], 'apx apx-rec') + '</div>')
    vi = ap.get('vocabulary_index') or []
    if vi:
        out.append(h2('词语索引', 'Word index') + '<div class="apx-cols">' + tbl([th('词'), 'pinyin', 'English', '', th('课')], [
            [hz(x.get('word'), 'apx-zh', beside=x.get('pinyin')), f'<span lang="zh-Latn-pinyin">{esc(x.get("pinyin"))}</span>',
             f'<span lang="en-AU">{esc(x.get("meaning_en"))}</span>', ext_mark() if x.get('tier') == 'L' else '',
             esc(', '.join(str(k) for k in x.get('units') or []))] for x in vi], 'apx apx-voc') + '</div>')
    po = ap.get('poems') or []
    if po:
        out.append(h2('诵读', 'Poems and chants') + tbl([th('课'), th('篇名'), 'English', th('作者'), th('朝代')], [
            [esc(x.get('unit')), hz(x.get('title_zh'), 'apx-zh'), f'<span lang="en-AU">{esc(x.get("title_en"))}</span>',
             hz(x.get('author')), hz(x.get('dynasty'))] for x in po]))
    rcs = ap.get('radical_corners') or []
    if rcs:
        out.append('<div class="keepgrp">' + h2('部首', 'Radical corners') + tbl([th('课'), th('部首'), th('同族字')], [
            [esc(x.get('unit')), part_html(x.get('radical'), 'apx-zh') + ' ' + radical_name_html(x.get('radical'), en_too=False, family=x.get('family')), ' '.join(hz(c, 'apx-zh') for c in x.get('family') or [])] for x in rcs]) + '</div>')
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
# The CFCS kai font is LXGW WenKai (John, 28 Dec 2026), bundled in textbooks/design/fonts/ with its licence. Its
# file name is one constant shared with the reading edition: KAI_FONT_FILE in ../render_r5.py.
KAI = '"CFCSKai", "KaiTi", "STKaiti", serif'
SONG = '"Source Han Serif SC", "Noto Serif CJK SC", "Songti SC", "WenQuanYi Zen Hei", serif'
HEI = '"Source Han Sans SC", "Noto Sans CJK SC", "WenQuanYi Zen Hei", sans-serif'
PY = '"Andika", "Andika New Basic", "Inter", "DejaVu Sans", "Noto Sans CJK SC", sans-serif'
ENH = '"Nunito", "Inter", "DejaVu Sans", "Noto Sans CJK SC", sans-serif'
NUM = '"Schibsted Grotesk", "Inter", "Noto Sans CJK SC", sans-serif'


def kai_font_face_css():
    """The @font-face of the CFCS kai font; every learnable character is set in it, so a missing file stops the render."""
    path = os.path.join(HERE, 'fonts', r5.KAI_FONT_FILE)
    if not os.path.isfile(path):
        sys.exit(f'kai font not found: {os.path.relpath(path, TB)} (KAI_FONT_FILE in render_r5.py)')
    return (f'@font-face {{ font-family: "CFCSKai"; src: url("../fonts/{r5.KAI_FONT_FILE}") format("truetype"); '
            'font-weight: normal; font-style: normal; }\n')


def enb():
    return ('"Andika", "DejaVu Sans", "Noto Sans CJK SC", sans-serif' if G['BOOK'] <= 2
            else '"Source Serif 4", "DejaVu Serif", "Liberation Serif", "Noto Serif CJK SC", serif')


NUM_PY = ['', 'yī', 'èr', 'sān', 'sì', 'wǔ', 'liù', 'qī', 'bā']


def page_css(spare=0):
    c, bd = G['CFG'], G['BD']
    # Books 1-2: the running heads carry their pinyin after the Chinese (a margin box takes no ruby)
    def hp(z, unit):
        r5.CURRENT_UNIT[0] = unit
        return f'{z} {FURN_PY.get(z) or pinyin_line(z)}' if any(need(z)) else z
    HF = f'"Andika", {HEI}' if S('ruby') else HEI

    def verso_at(n):
        return f'{hp(c["book_zh"], n)} · {hp(bd.get("band_name_zh", ""), n)} {bd.get("band_name_en", "")}'
    folio = (f'content: counter(page); width: 7mm; height: 7mm; border-radius: 3.5mm; text-align: center; '
             f'font: 800 9pt/7mm {ENH}; color: {NEUTRAL["ink"]}; background: {c["at"]}; margin-top: 1mm;')
    head = f'vertical-align: top; padding-top: 6.2mm; font: 8.5pt {HF};'
    # L15: on every page a block runs onto, the inside corner of the head line names the block and 续.
    # string(cont, start) is the label of the block open at the top of the page; a block starting at
    # the page top resets it (see .block, .cmark, .cend below).
    cont = f'content: string(cont, start); color: {c["ac"]}; vertical-align: top; padding-top: 6.2mm; font: bold 8.5pt {HF};'
    out = []
    for u in bd['units']:
        n = u['unit_number']
        kz = hp(f'第 {n} 课', n).replace(f' {n} kè', f'-{NUM_PY[n]} kè')
        recto = f'{kz} · {hp(u.get("title_zh", ""), n)}  {u.get("title_en", "")}'
        verso = verso_at(n)
        out.append(f'@page u{n}:left {{ @top-left {{ content: "{verso}"; color: {NEUTRAL["soft"]}; {head} }}'
                   f' @top-right {{ {cont} text-align: right; }} @bottom-left {{ {folio} }} }}')
        out.append(f'@page u{n}:right {{ @top-right {{ content: "{recto}"; color: {c["ad"]}; {head} }}'
                   f' @top-left {{ {cont} text-align: left; }} @bottom-right {{ {folio} }} }}')
        out.append(f'@page :nth(1 of u{n}) {{ margin: 0 15mm {15 + spare}mm 15mm; @top-left {{ content: none; }} @top-right {{ content: none; }} }}')
        if spare:
            out.append(f'@page u{n} {{ margin-bottom: {15 + spare}mm; }}')
        for k in plan(f'short-{n}', None) or []:
            out.append(f'@page :nth({k} of u{n}) {{ margin-bottom: {15 + SPARE_MM}mm; }}')
        out.append(f'.unit.u{n} {{ page: u{n}; }}')
    verso = verso_at(9)
    # back matter (layout review 3, L15): the same ▍block（续） label on every page a review block continues onto
    out.append(f'@page back:left {{ @top-left {{ content: "{verso}"; color: {NEUTRAL["soft"]}; {head} }}'
               f' @top-right {{ {cont} text-align: right; }} @bottom-left {{ {folio} }} }}')
    # run 6b (L14, B4 p159): the recto head names the section the page opens with (start), not one that
    # begins lower on the page
    out.append(f'@page back:right {{ @top-right {{ content: string(backhead, start); color: {c["ad"]}; {head} }}'
               f' @top-left {{ {cont} text-align: left; }} @bottom-right {{ {folio} }} }}')
    # the first page of the book review and of the appendix carries its own title: no running head above it
    # (layout review 4, L14), as on unit openers
    out.append('@page :nth(1 of back) { @top-left { content: none; } @top-right { content: none; } }')
    out.append(f'@page front:left {{ @bottom-left {{ {folio} }} }}')
    if G['BOOK'] == 1:
        out.append('.enfoot { font: 7.4pt/1.4 ' + PY + '; color: #6A6460; border-top: .5pt solid #D8D2CC; padding-top: 1mm; margin: 1mm 0 3mm; break-before: avoid; page-break-before: avoid; }')
        out.append('.ef-n { font-weight: 800; color: ' + c['ad'] + '; }')
        out.append('.ln-n { float: left; margin: 0 1.4mm 0 0; font: 800 7pt/1.9 ' + NUM + '; color: ' + c['ad'] + '; }')
        out.append('.unit > .b-recite { break-before: auto; page-break-before: auto; }')
        out.append('.prose > div { break-inside: avoid; page-break-inside: avoid; }')     # a line number stays with its line
        out.append('.ic-sub { font-size: 11pt; font-weight: bold; color: ' + c['ad'] + '; margin: 2mm 0 1mm; }')
    out.append(f'@page front:right {{ @bottom-right {{ {folio} }} }}')
    # the reset sits on zero-height markers, never on the block itself: string(cont, start) looks at the
    # first element of each page, and a block running on from the page before is that element
    out.append('.opener, .cstart, .cend { string-set: cont ""; }')
    # vertical justification chosen by the fill planner: a little more space after these elements
    base = {'b': S('gap'), 'c': ROW_GAP}
    for k, v in sorted(G.get('PLAN', {}).items()):
        if k.startswith('pb-') and v == 1:
            out.append(f'#{css_id(k[3:])} {{ break-before: page; page-break-before: always; }}')
        elif k.startswith('lead-'):           # by eye: more space between an item's sentences or bubbles
            i = css_id(k[5:])
            out.append(f'#{i} ol.stems > li, #{i} .bubble {{ margin-bottom: {1.5 + v}mm !important; }}')
        elif k.startswith('tight-'):          # by eye (plan_seeds.json): an item set a little closer to the next one
            out.append(f'#{css_id(k[6:])} {{ margin-bottom: {-v}mm !important; }}')
        elif k.startswith('vj-'):
            i = k[3:]
            if i.startswith('h'):          # a take-home day row: more space inside its cells
                out.append(f'#{css_id(i)} > td {{ padding-bottom: {1.2 + v}mm !important; }}')
            else:
                out.append(f'#{css_id(i)} {{ margin-bottom: {base.get(i[0], 0) + v}mm !important; }}')
    for t, (z, e, _) in HEAD.items():
        r5.CURRENT_UNIT[0] = 0
        # the longest one leaves out its English: beside the unit's own title it ran into it (B1 pp. 11, 13)
        e_ = '' if t == 'characters_core' else f' · {e}'
        lab = f'▍{z} {FURN_PY.get(z) or pinyin_line(z)}{e_}, continued' if S('ruby') else f'▍{z}（续） {e}, continued'
        out.append(f'.cm-{t} {{ string-set: cont "{lab}"; }}')
    return '\n'.join(out)


def css_id(i):
    """An id as a CSS selector (ids may hold a Chinese character)."""
    return re.sub(r'([^A-Za-z0-9_\-\u3400-\u9fff])', r'\\\1', i)


def kai_css():
    out = []
    for s in sorted(KAI_SIZES):
        rt = rt_pt(s)
        out.append(f'.{kcls(s)} {{ font-size: {s}pt; }} .{kcls(s)} .rt {{ font-size: {rt}pt; }}')
    return '\n'.join(out)


def css():
    c = G['CFG']
    s = G['S']
    d = dict(KAI=KAI, SONG=SONG, HEI=HEI, PY=PY, ENH=ENH, ENB=enb(), NUM=NUM, **NEUTRAL,
             ac=c['ac'], ad=c['ad'], at=c['at'], at2=c['at2'], ar=c['ar'], **{k: v for k, v in s.items() if not isinstance(v, (tuple, bool))})
    d['cellmm'] = s['cell']
    d['cellw'] = s['cell'] + 3
    d['hzi'] = '1.25em' if G['BOOK'] <= 2 else '1.2em'       # Chinese inside English: one step larger (L11)
    d['hzi_min'] = 10 if G['BOOK'] <= 2 else 9
    d['tab_en_s'] = round(s['tab_en'] - 1.5, 1)
    d['stn_pt'] = 10 if G['BOOK'] <= 2 else 9
    d['subind'] = SUBIND
    d['row_gap'] = ROW_GAP
    d['card_h'] = ''
    d['hang'] = hang()
    # the circle's centre on the centre of the first line's characters (its numeral's baseline sits
    # about .35 em of the numeral below the circle's centre)
    d['ncirc_in'] = round(s['ncirc'] - 1.4, 2)
    d['ncirc_va'] = f'{round(0.38 * s["prompt"] * 0.3528 - 0.35 * s["ncirc_pt"] * 0.3528, 2)}mm'
    d['imp_top'] = 168
    d['sg_w'] = round(180 - 2 * s['pad'] - .7 + 2.4, 1)      # the panel's inner width and the outer spacing it takes back
    d['toc_pad'] = 4.5 if G['BOOK'] <= 2 else 7       # round 10: the pinyin lines take the rest of the row
    d['cc_cols'] = 2 if G['BOOK'] <= 2 else 3      # Book 3–4 cards: the text in three balanced columns
    d['cw'] = (180 - 4 * (s['cards'] - 1)) / s['cards']
    d['side'] = 52 if s['cards'] == 2 else 28
    d['box_in'] = round(s['box'] * 0.62, 1)
    d['plain_lh'] = s['lh']
    d['op_band'] = 26 if s['cards'] == 2 else 22
    d['op_nc_w'] = s['op_circ'] + 4
    d['rv_w'], d['rv_py'] = (13, 7.5) if G['BOOK'] <= 2 else (11, 7)
    d['card_trace'] = round(s['card_pad'] + 1.5 + s['box'], 2)       # room for the trace row at a card's foot
    d['op_top'] = 2 if s['ruby'] else 3
    d['widow'] = 2 if s['ruby'] else 1       # Books 1-2: the last line of a paragraph never opens a page (round 10)
    d['ccrow'] = '.5mm 0 0; line-height: 1.27' if s['ruby'] else '1mm 0 0; line-height: 1.35'
    d['trace_sp'] = round(1.5 + s['box'], 2)
    d['match_lh'] = 1.0 if s['ruby'] else 1.15       # Book 1 连一连 rows 7.0 → 6.2 mm (layout review 3, B1 p59)
    return kai_font_face_css() + CSS_TEMPLATE % d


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
.rw { display: inline-block; text-align: center; vertical-align: baseline; text-indent: 0; padding-bottom: .12em; line-height: 1.1; }
.rgap { display: inline-block; height: 1px; }
.rw .rt { display: block; font-family: %(PY)s; font-size: 7.5pt; font-weight: normal; color: %(soft)s; line-height: 1.2; white-space: nowrap; text-indent: 0; padding: 0 .15em; }
.rw .rb { display: block; white-space: nowrap; line-height: 1.2; text-indent: 0; }
.rp .rb { font-family: %(KAI)s; }
/* round 10: pinyin in the furniture. After a heading or label (.fpy, .tab-py); over the characters of a small tag
   (.rw-tag); after Chinese quoted in an English sentence (.epy), where a ruby would open the line */
.fpy { font: 7.5pt %(PY)s; color: %(soft)s; letter-spacing: 0; text-transform: none; }
.tab-py { font: 9pt/7mm %(PY)s; color: #fff; margin-left: .8mm; letter-spacing: 0; }
.rw-tag { padding-bottom: 0; vertical-align: middle; }
.zh > .pill, .zh > .badge-ext { vertical-align: 1mm; }
.rw-tag .rt { font-size: 7.5pt; line-height: 1.05; padding: 0; color: inherit; }
.rw-tag .rb { line-height: 1.1; }
.epy { font-family: %(PY)s; font-size: 7.5pt; font-style: normal; font-weight: normal; color: %(ad)s; }
.rw-tz { display: block; position: absolute; left: 0; right: 0; top: 0; bottom: 0; padding: 0; z-index: 3; }
.rw-tz .rt { position: absolute; left: 0; right: 0; top: .1mm; padding: 0; line-height: 1; }
.nw { white-space: nowrap; }
.hzi { font-size: %(hzi)s; line-height: 1; }      /* run 6b: a larger Kai run inside English does not open its line (even leading; card text as measured) */
/* run 6b (L10/L11): Latin inside learner Chinese never prints in Kai's own Latin: pinyin in the pinyin face,
   English in the English face, each at about the Kai characters' x-height */
.kpy { font-family: %(PY)s; font-size: .8em; }
.ken { font-family: %(ENB)s; font-size: .85em; }
.vnote .hzi, .fc-en .hzi, .ph .hzi, .cmp-en .hzi, .en-xs .hzi { font-size: %(hzi_min)spt; }
.zh, .hz { overflow-wrap: break-word; }
.inl { display: inline; }

/* blanks */
.bl-line { display: inline-block; width: 3em; border-bottom: .8pt solid %(ink)s; height: 1em; vertical-align: baseline; }
.bl-long { width: 5.5em; }
.bl-paren { white-space: nowrap; }
.bl-gap { display: inline-block; width: 2.2em; }
.bl-box { display: inline-block; white-space: nowrap; vertical-align: middle; position: relative; top: -.8mm; line-height: 0; text-indent: 0; margin: 0 .6mm; }
/* L21 (layout review 2): an inline-block inherits the paragraph's text-indent for its own first line, so in a
   hanging .sub/.hang paragraph the box was drawn one indent to the left, over the character before it */

/* writing boxes: 田字格 (Books 1–2), 方格 (Books 3–4) */
.tz { position: relative; display: inline-block; width: %(box)smm; height: %(box)smm; border: .75pt solid %(ad)s; text-indent: 0;
      margin: 0 -.75pt -.75pt 0; vertical-align: top; text-align: center; background: #fff; }
.tz::before { content: ""; position: absolute; left: 0; right: 0; top: 50%%; border-top: .5pt dashed %(ar)s; }
.tz::after { content: ""; position: absolute; top: 0; bottom: 0; left: 50%%; border-left: .5pt dashed %(ar)s; }
.tz.gz::before, .tz.gz::after { display: none; }
.tz .g { position: relative; z-index: 2; }
.tz-in { width: %(box_in)smm; height: %(box_in)smm; }
.tzrows { margin: 1mm 0 .5mm; }
ol.stems > li > .tzrows.tz-out { margin-left: -%(subind)smm; }
.tzrow { white-space: nowrap; height: %(box)smm; }
.gz { border-color: %(ar)s; }
.tzrow + .tzrow { margin-top: .75pt; }

/* --- figures and placeholders (§11) --- */
.fig { position: relative; display: block; overflow: hidden; break-inside: avoid; }
.fig img { display: block; width: 100%%; height: 100%%; object-fit: cover; object-position: 50%% 50%%; }
.fig-card img, .fig-icon img, .fig-avatar img, .fig-spot img { object-fit: contain; }
.fig-avatar { border-radius: 50%%; }
.fig-lab { position: absolute; z-index: 1; font: bold 7pt/1.25 %(PY)s; color: #8A2A20; background: #FFFFFF; border: .4pt solid #C9A9A0; border-radius: 1mm; padding: 0 .6mm; white-space: nowrap; }
.recite-p ol.follow.follow-1 { grid-template-columns: minmax(0, 1fr); row-gap: 1mm; }
.xr-sc.xr-run .xr-scl { display: inline-block; margin: 0 7mm 0 0; vertical-align: bottom; }
.aq-pic { float: right; margin: 0 0 1mm 2mm; }
.aq-pic .fig { width: 11mm !important; height: 11mm !important; }
a.pref { color: inherit; text-decoration: none; font-weight: bold; }
a.pref::after { content: "(page " target-counter(attr(href), page) ")"; }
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
.ph-id { font-size: 8pt; font-weight: bold; overflow-wrap: normal; word-break: normal; }
.ph-px { font-size: 7pt; }
.ph-brief { font-size: 7.5pt; font-style: italic; margin: 1mm auto 0; max-width: 150mm; color: %(soft)s; overflow-wrap: anywhere; }
.ph-sm { padding: 1mm; } .ph-sm .ph-id { font-size: 6pt; margin-top: 1mm; } .ph-sm .ph-px { font-size: 5.5pt; }
.fig-avatar .ph-sm .ph-id { font-size: 4.6pt; margin-top: 0; } .fig-avatar .ph-px { display: none; }
.fig-opener .ph { padding-top: 40mm; }
.fr { float: right; margin: 0 0 2.5mm 4mm; }
.fl { float: left; margin: 0 3mm 1.5mm 0; }
.wide-pic { margin: 0 0 3mm; }
.wide-pic.wide-late { margin: 3mm 0 0; }
.scene-r { border-left: 4mm solid #fff; border-bottom: 2mm solid #fff; margin: 0; box-sizing: content-box; }

/* --- block headers (§5.2) --- */
.block { margin: 0 0 %(gap)smm; }
.bh { margin: 1mm 0 2mm; break-after: avoid; page-break-after: avoid; border-bottom: 1pt solid %(ac)s; height: 7mm; }
.tab { display: inline-block; background: %(ac)s; color: #fff; border-radius: 2.5mm 2.5mm 0 0; padding: 0 3mm 0 2.5mm;
       height: 7mm; line-height: 7mm; vertical-align: bottom; }
.tab-zh { font: bold %(tab_zh)spt/7mm %(SONG)s; }
.tab .ic-h { color: #fff; width: 5mm; height: 5mm; vertical-align: -1.1mm; margin-right: 1.5mm; }
.bh-en { display: inline-block; margin-left: 2.5mm; font: bold %(tab_en_s)spt/7mm %(ENH)s; text-transform: uppercase; letter-spacing: .08em; color: %(soft)s; vertical-align: bottom; }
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
/* L4: a short box never breaks; a long one closes at the page foot and reopens with its own edge */
.bx-keep { break-inside: avoid; page-break-inside: avoid; }
.bx-break { box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.edge { border-left: 2mm solid %(ac)s; }
.cream { background: %(paper2)s; border-radius: 2mm; padding: 2mm 3mm; margin: 2mm 0; }

/* pills and badges (§5.3) */
/* L9: 听说 and 读写 one outlined shape (icon tells them apart); 拓展 an unfilled dashed square mark in ink */
.pill { display: inline-block; border-radius: 2.5mm; padding: 0 1.6mm; font: %(label)spt/1.45 %(HEI)s; vertical-align: .25mm; white-space: nowrap;
        border: .6pt solid %(ad)s; color: %(ad)s; background: #fff; text-indent: 0; }
.pill .ic-s { color: %(ad)s; width: 3.2mm; height: 3.2mm; margin-right: .6mm; }
.badge-ext { display: inline-block; border-radius: .6mm; padding: 0 1.4mm; border: .6pt dashed %(ink)s; color: %(ink)s; background: #fff;
             font: %(label)spt/1.45 %(HEI)s; white-space: nowrap; vertical-align: .25mm; margin-left: 1mm; text-indent: 0; }
.badge-i { padding: 0 .3mm; margin-left: 0; } .badge-i .ic-s { margin-right: 0 !important; }
.badge-ext .ic-s { color: %(ink)s; width: 3.2mm; height: 3.2mm; margin-right: .6mm; }
.stn { display: inline-block; width: %(subind)smm; text-indent: 0; font: 800 %(stn_pt)spt/1 %(ENH)s; color: %(ad)s; }
.sn { display: inline-block; width: %(subind)smm; text-indent: 0; font: bold 9pt %(ENH)s; color: %(ad)s; white-space: nowrap; }
.tpill { display: inline-block; background: %(at2)s; color: %(ad)s; border-radius: 2.5mm; padding: 0 1.6mm; margin: 0 1mm .6mm 0; font: %(label)spt/1.5 %(HEI)s; white-space: nowrap; }
.ncirc { display: inline-block; width: %(ncirc)smm; height: %(ncirc)smm; border-radius: 50%%; background: %(ac)s; color: #fff;
         text-align: center; font: 800 %(ncirc_pt)spt/%(ncirc)smm %(ENH)s; margin-right: 1.5mm; vertical-align: middle; }
.ucirc { display: inline-block; min-width: 6mm; color: %(ac)s; font: 800 13pt/1 %(ENH)s; }
.tick { display: inline-block; width: 4.5mm; height: 4.5mm; border: .75pt solid %(soft)s; border-radius: 1mm; vertical-align: middle; margin: 0 1mm; background: #fff; }
.tickc { display: inline-block; width: 4.5mm; height: 4.5mm; border: .75pt solid %(soft)s; border-radius: 2.25mm; vertical-align: middle; margin-right: 1mm; background: #fff; }
.lbl { font: bold %(label)spt %(HEI)s; color: %(ad)s; margin-right: 1.5mm; }
.lbl-en { font: %(label)spt %(ENH)s; color: %(soft)s; }

/* opener (§8) */
.opener { margin: 0 0 %(gap)smm; }
.op-art { position: relative; margin: -3mm -18mm 0; height: %(op_h)smm; }
.op-art .brush { position: absolute; left: 0; bottom: -0.4mm; width: 216mm; height: 9mm; }
.op-art .fig { width: 216mm !important; }
table.op-band { width: 100%%; table-layout: fixed; margin-top: %(op_top)smm; border-bottom: 1pt solid %(ac)s; }
table.op-band td { vertical-align: middle; padding-bottom: %(op_top)smm; }
.cs-box { margin: 2.2mm 0 1mm; padding: 2mm 3mm; background: %(paper2)s; border: .75pt solid %(ar)s; border-radius: 2.5mm; break-inside: avoid; }
.cs-big { padding: 3mm 5mm; }
.cs-big table.cs-grid td.cs-c { width: 100%%; padding: 3mm 0; }
.cs-big .cs-en, .cs-big .cs-note { font-size: 10pt; }
.gram { margin: 1.5mm 0 1mm; padding: 1mm 3mm 1.2mm; background: %(paper2)s; border-left: 2pt solid %(ar)s; break-inside: avoid; }
.gram .gr > * { display: inline-block; vertical-align: bottom; margin: 0 4mm 0 0; }
.gram .gr-label { font: bold %(label)spt %(HEI)s; color: %(ad)s; }
.gram .gr-en { font-size: 8pt; color: %(soft)s; }
.cs-head { font: bold %(label)spt %(HEI)s; color: %(ad)s; margin-bottom: 1.2mm; border-bottom: .4pt solid %(rule)s; padding-bottom: 0.7mm; }
.cs-hd-en { font: %(label)spt %(ENH)s; color: %(soft)s; }
table.cs-grid { width: 100%%; table-layout: fixed; border-collapse: collapse; }
table.cs-grid td.cs-c { width: 50%%; vertical-align: top; padding: 0.9mm 2mm 0.9mm 0; }
table.cs-grid td.cs-c + td.cs-c { padding-left: 2mm; padding-right: 0; border-left: .4pt solid %(rule)s; }
.cs-zh { line-height: 1.5; color: %(ink)s; }
.cs-ext { font-size: 7.5pt; color: %(ad)s; font-family: %(HEI)s; white-space: nowrap; }
.cs-en { font: 7.5pt/1.2 %(ENB)s; color: %(ink)s; margin-top: 0.4mm; }
.cs-note { font: italic 6.8pt/1.15 %(ENB)s; color: %(soft)s; margin-top: 0.25mm; }
.qgap { display: inline-block; width: 1.8mm; }
td.op-nc { width: %(op_nc_w)smm; padding-right: 4mm; }
.op-num { display: block; width: %(op_circ)smm; height: %(op_circ)smm; border-radius: 50%%; background: %(ac)s; color: #fff; text-align: center;
          font: 900 %(ncirc_pt)spt/%(op_circ)smm %(SONG)s; font-size: 13pt; }
.op-zh { font: 900 %(unit_zh)spt/1.15 %(SONG)s; color: %(ad)s; white-space: nowrap; }
.op-py { font: 11pt/1.1 %(PY)s; color: %(soft)s; white-space: nowrap; }
.op-num.op-num2 { line-height: 1.1; padding-top: 4.6mm; }
.on-p { display: block; font: 8pt/1.1 %(PY)s; } .on-z { display: block; font-size: 13pt; line-height: 1.15; }
.op-en { font: 800 %(unit_en)spt %(ENH)s; color: %(ink)s; }
td.op-titles { padding-right: 3mm; }
.op-chip.sm { display: inline-block; text-align: center; border-radius: 1.5mm; background: %(at)s; border: .6pt solid %(ar)s; vertical-align: middle;
              width: 6.5mm; height: 6.5mm; font-size: 12pt; line-height: 6.5mm; margin: 0 .6mm .6mm 0; }

/* review */
.review .fr { margin-left: 4mm; }
.rrow { margin: 0 0 1.5mm; }
.rcirc { display: inline-block; text-align: center; margin: 0 1.2mm .7mm 0; vertical-align: top; }
.rc-o { display: block; width: %(rec_cell)smm; height: %(rec_cell)smm; border-radius: 50%%; background: #fff; border: .75pt solid %(ac)s; }
.rc-g { display: block; font-size: %(rec_g)spt; line-height: %(rec_cell)smm; }
.rc-py { display: block; font: %(rec_py)spt %(PY)s; color: %(soft)s; margin-top: .3mm; }
.rcirc.rv .rc-o { width: %(review_circ)smm; height: %(review_circ)smm; }
.rcirc.rv .rc-g { font-size: %(review_g)spt; line-height: %(review_circ)smm; }
.chips { margin: 1mm 0 1.5mm; }
.chip { display: inline-block; background: #fff; border: .5pt solid %(ar)s; border-radius: 1.5mm; padding: .3mm 1.5mm; margin: 0 1mm 1mm 0; text-align: center; font-size: %(voc_w)spt; vertical-align: top; }
.chip-py { display: block; font: %(voc_py)spt %(PY)s; color: %(soft)s; }
.say, .find { margin: 1.5mm 0 0; }
/* the opener review band (layout review 2): compact word tiles in the panel; the prompts follow unframed */
.rv-panel .chips { margin: .5mm 0 0; }
.rv-panel .chip { font-size: %(rv_w)spt; line-height: 1.15; padding: .2mm 1.1mm .3mm; margin: 0 .8mm .8mm 0; border-width: .4pt; }
.rv-panel .chip-py { font-size: %(rv_py)spt; line-height: 1.15; }
.rv-panel .rrow { margin-bottom: .5mm; }
.rv-say { margin: 1.2mm 0 0; }
.rv-say .saychip { background: %(at)s; }
.rv-say .pill { margin-bottom: .5mm; }
.rv-find { margin: .5mm 0 0; }
table.say-t { width: 100%%; table-layout: fixed; border-collapse: separate; border-spacing: 0; margin-top: 1mm; }
table.say-t td { width: 50%%; padding-right: 2mm; } table.say-t td + td { padding: 0 0 0 2mm; }
table.say-t tr { break-inside: avoid; page-break-inside: avoid; }
table.say-t td.sp2 { width: 100%%; padding: 0; }
table.say-3 td { width: 33.3%%; padding: 0 0 0 2mm; } table.say-3 td:first-child { padding-left: 0; }
.saychip { background: #fff; border-radius: 2mm; padding: 1.2mm 2.5mm; margin: 0 0 1.5mm; break-inside: avoid; border: .5pt solid %(ar)s; break-inside: avoid; }
.find .pill { margin-right: 2mm; }
.bubble { background: #fff; border-radius: 3mm; padding: 1.2mm 3mm; margin: 0 0 1.5mm; border: .5pt solid %(ar)s;
          break-inside: avoid; page-break-inside: avoid; }

/* recite */
/* the break sits on the block, not on the section inside it: a review that ends within the block gap of the page
   foot pushed the block's empty start marker to the next page, which stayed blank (round 10) */
.unit > .b-recite { break-before: page; page-break-before: always; }
.unit > .b-recite.flow { break-before: auto; page-break-before: auto; }
.recite-p { background: %(at)s; border: .75pt solid %(ar)s; border-radius: 2.5mm; break-inside: auto; }
.rp-mid { padding: 0 %(pad)smm %(pad)smm; break-inside: avoid; page-break-inside: avoid; }
.rp-mid .apprec { margin: 0; }
.rp-foot { break-inside: avoid; page-break-inside: avoid; }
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
.rline { white-space: normal; overflow-wrap: break-word; margin: 0 0 .8mm; }
.gloss { font-size: %(body_en)spt; font-style: italic; line-height: 1.3; margin: 0 0 1.5mm; }
.apprec { background: #fff; border-radius: 2mm; padding: 1.5mm 2mm; margin: 1.5mm 0 0; text-align: left; }
ol.steps li { margin: 0 0 1.5mm; padding-left: %(subind)smm; break-inside: avoid; }
ol.steps li > .en-s { margin-left: 0; }

ol.follow li { padding-left: 6.5mm; }
ol.steps2 { column-count: 2; column-gap: 5mm; }

/* character cards (§7) */
/* one card a row, one height for the book (L12) */
.cgrow { margin: 0 0 %(row_gap)smm; break-inside: avoid; page-break-inside: avoid; }
.ccard { position: relative; border: .75pt solid %(rule)s; border-radius: 2.5mm; padding: %(card_pad)smm; background: %(paper2)s; %(card_h)s overflow: hidden; }
.anchor-star { position: absolute; left: .8mm; top: .5mm; z-index: 3; }
.ic-star { width: 4.2mm; height: 4.2mm; color: %(ac)s; background: #fff; border-radius: 1mm; }
table.cc-top { width: 100%%; table-layout: fixed; }
td.cc-cellw { width: %(cellw)smm; padding-right: 3mm; }
.scell { position: relative; width: %(cellmm)smm; height: %(cellmm)smm; background: %(paper)s; border: 1pt solid %(ac)s; border-radius: 1.5mm; overflow: hidden; }
.scell::before { content: ""; position: absolute; left: 0; right: 0; top: 50%%; border-top: .5pt dashed %(ar)s; }
.scell::after { content: ""; position: absolute; top: 0; bottom: 0; left: 50%%; border-left: .5pt dashed %(ar)s; }
.scell svg { position: absolute; left: 0; top: 0; width: 100%%; height: 100%%; z-index: 1; }
.scell-g { position: absolute; left: 0; right: 0; top: 0; text-align: center; font-size: 60pt; line-height: %(cellmm)smm; z-index: 1; }
.cc-cols { column-count: %(cc_cols)s; column-gap: 4mm; }
.cc-cols > div, .cc-cols > p { break-inside: avoid; }
.cc-flow .cc-cols > .ety, .cc-flow .cc-cols > .ety-en { break-inside: auto; orphans: 2; widows: 2; }
.cc-flow .cc-cols > .ety { break-before: avoid; }
.cc-py { font: bold %(card_py)spt %(PY)s; color: %(ad)s; }
.cc-mean { font: bold %(card_en)spt %(ENB)s; color: %(ink)s; margin-right: 1.5mm; }
.cc-id { margin-bottom: .8mm; line-height: 1.35; }
.ety { line-height: 1.4; margin-top: .3mm; }
.ety-lab, .ex-lab { display: inline-block; font: %(label)spt/1.45 %(HEI)s; color: %(ad)s; background: %(at)s; border-radius: 1.5mm; padding: 0 1.2mm; margin-right: 1.2mm; white-space: nowrap; text-indent: 0; vertical-align: .3mm; }
.ety-lab .ic-s { width: 3mm; height: 3mm; }
.ety-en { font-size: %(ety_en)spt; line-height: 1.3; margin: .3mm 0 0; }
.ety .ety-en { margin: 0; line-height: 1.35; }
.cc-row { margin: %(ccrow)s; }
.cmp { margin: 0 1.5mm 0 0; }
.cmp-w, .cmp-py { white-space: nowrap; }
.cmp-py { font: %(cmp_py)spt %(PY)s; color: %(ad)s; margin-left: .8mm; }
.cmp-en { font: %(ety_en)spt %(ENB)s; color: %(soft)s; margin-left: .8mm; white-space: normal; }
.cc-ex .ex-en { display: block; margin: .3mm 0 0; }
.ex-en { font-size: %(ety_en)spt; line-height: 1.25; }
.trace { margin-top: 1.5mm; white-space: nowrap; height: %(box)smm; }
.ccard > .trace { position: absolute; left: %(card_pad)smm; bottom: %(card_pad)smm; margin: 0; }
.ccard.cc-tb { padding-bottom: %(card_trace)smm; }
.trace-sp { height: %(trace_sp)smm; }
.trace-u { margin-top: 1.5mm; height: auto; }
.trace .tz { width: %(box)smm; height: %(box)smm; }
.tz-tr { background: #fff; }
.tz-trace .g { color: %(ink)s; opacity: .3; }
.trace .tz-trace .g, .trace-ex .tz-trace .g { display: block; font-size: %(box)smm; line-height: %(box)smm; transform: scale(.82); }
.trace-ex { margin: 1mm 0 .5mm; }
.recog { border: 1pt dashed %(ar)s; border-radius: 2.5mm; padding: %(pad)smm; background: %(paper2)s; break-inside: avoid; margin: 0 0 1mm; }
.recog-h { font: bold 10pt %(HEI)s; color: %(ad)s; margin-bottom: 1.5mm; }
.recog-h .ic-h { margin-right: 1.2mm; }
.recog-en { font: %(label)spt %(ENH)s; color: %(soft)s; margin-left: 2mm; font-weight: normal; }
/* 认一认 cards (round 10): the reading over the character, then a word it is met in */
table.sgrid { width: %(sg_w)smm; table-layout: fixed; border-collapse: separate; border-spacing: 1.2mm; margin: -1.2mm; }
table.sgrid td.sg { background: #fff; border: .5pt solid %(ar)s; border-radius: 2mm; text-align: center; padding: .8mm .4mm 1mm; }
.sg-p { display: block; font: %(rec_py)spt/1.15 %(PY)s; color: %(soft)s; }
.sg-c { display: block; font-size: %(rec_g)spt; line-height: 1.15; }
.sg-w { border-top: .4pt solid %(ar)s; margin: .7mm 1mm 0; padding-top: .7mm; }
.sg-wp { display: block; font: 7.5pt/1.15 %(PY)s; color: %(soft)s; }
.sg-wz { display: block; line-height: 1.15; }
.sg-we { display: block; font: 7.5pt/1.15 %(ENB)s; color: %(soft)s; margin-top: .3mm; overflow-wrap: break-word; }
/* the review's sight row: characters met by sight before, without readings */
.sight { margin: .5mm 0 0; }
.sight-h { margin-bottom: .8mm; line-height: 1.25; }
.sight-l { font: %(home_en)spt %(ENB)s; color: %(soft)s; margin-left: 2.5mm; }
.sgt { display: inline-block; width: 8.4mm; height: 8.4mm; line-height: 8.2mm; text-align: center; font-size: 16pt; background: #fff;
       border: .5pt dashed %(ac)s; border-radius: 1.2mm; margin: 0 1mm 1mm 0; vertical-align: top; }
/* a radical and its name */
.cc-rad { margin: 0 0 .8mm; line-height: 1.35; }
.cc-rad .rn-g { font-size: 11pt; line-height: 1; }
.rn-zh { font-size: 11pt; } .rn-py { font: 8.5pt %(PY)s; color: %(ad)s; } .rn-en { font: %(ety_en)spt %(ENB)s; color: %(soft)s; }
.rc-name { margin-top: 1.2mm; line-height: 1.25; }
.rc-name .rn-zh, .rc-name .rn-py, .rc-name .rn-en { display: block; }
.recog .rcirc { margin: 0 1.5mm 1.5mm 0; width: %(rec_cell)smm; }
.ext-cards .ccard { background: #fff; }

/* writing table V3: 会认字 / 拓展字 */
.recog3 { margin-top: 0; }
table.rkgrid { width: 100%%; border-collapse: collapse; table-layout: fixed; }
tr.rkr { break-inside: avoid; page-break-inside: avoid; border-bottom: .5pt solid %(rule)s; } table.rkgrid tr.rkr:last-child { border-bottom: none; }
td.rk { padding: .8mm 1.5mm .9mm 0; vertical-align: top; }
table.rk-t { border-collapse: collapse; width: 100%%; }
.rk-t td { padding: 0; vertical-align: middle; } td.rk-g { width: 15.2mm; }
svg.rkp { display: block; }
.pstitle { text-align: center; margin: 0 0 .8mm; }
.rk-p { font: bold 11pt/1.1 %(PY)s; color: %(ad)s; }
.rk-m .nw, .rk-m .hz { white-space: nowrap; } .rk-m { font: 8.5pt/1.15 %(ENB)s; color: %(ink)s; }
.rk-w { line-height: 1.08; margin-top: .3mm; }
.rk-wp { font: 8.5pt/1.1 %(PY)s; color: %(ad)s; }
.rk-wz { line-height: 1.1; }
.rk-we { font: 8pt %(ENB)s; color: %(soft)s; }
.rk-hint { font: 8pt/1.2 %(ENB)s; color: %(ink)s; margin-top: .6mm; }
.rk-hint .ic-s { width: 2.8mm; height: 2.8mm; color: %(ac)s; vertical-align: -.4mm; margin-right: .6mm; }
.rbow { float: right; font: 8.5pt/1.9 %(ENB)s; color: %(soft)s; } .rbow-b { white-space: nowrap; } .rbow-b i { display: inline-block; width: 1mm; height: 2mm; }
.wmore { margin-top: 1.5mm; break-inside: avoid; page-break-inside: avoid; }
table.wm-in td.wm-c { width: 14mm; } table.wm-in td.wm-b { width: 30mm; } table.wm-in td.wm-d { width: 39mm; } table.wm-in td { border-top: .3mm solid #D5E3E0; padding: .5mm 0; }
.wm-t { margin-top: .4mm; }
table.wm { width: 100%%; border-collapse: collapse; } .wm td { padding: .1mm 0; vertical-align: middle; line-height: 1.1; }
td.wm-c { width: 9mm; } td.wm-b { width: 32mm; padding-right: 1mm; } td.wm-d { width: 25mm; padding-right: 2mm; } .wm-p { font: bold 10pt %(PY)s; color: %(ink)s; } .wm-m { font: 8pt %(ENB)s; } .wm-wp { font: 8.5pt %(PY)s; color: %(soft)s; } .wm-e { font: 8pt %(ENB)s; color: %(soft)s; } .xr-strip td.wm-b { width: 20mm; } .xr-strip td.wm-d { width: 45mm; }
td.wm-s { line-height: 0; } svg.stp { background: #fff; border: .4pt solid #A9CFCA; margin-right: -.4pt; }
.badge-ch, .mdl { display: inline-block; border-radius: 1.5mm; padding: 0 1.8mm; font: bold %(label)spt/1.5 %(HEI)s; text-indent: 0; margin-right: 1.5mm; vertical-align: 1mm; white-space: nowrap; }
.badge-ch { color: #fff; background: #1F6B63; }
.ncirc.nplain { white-space: nowrap; background: none; color: %(ad)s; border-radius: 0; box-shadow: none; font-size: 15pt; text-align: left; }
.subh { margin: 0 0 1.4mm; padding: .7mm 2.5mm; background: %(paper3)s; border-left: 1.2mm solid %(ac)s; border-radius: 1mm; break-after: avoid; page-break-after: avoid; }
.subh-z { line-height: 1.25; }
.subh-p { font: 10pt %(PY)s; color: %(ad)s; margin-left: 2.5mm; }
.subh-en { font: bold 10pt %(ENH)s; color: %(soft)s; margin-left: 3mm; }
.hh-z { font: bold 11pt %(HEI)s; color: #fff; } .hh-p { font: 10pt %(PY)s; color: #fff; }
.ex.ex-sec { border-top: none; }
td.mpic { width: 13mm; padding: .6mm 0; vertical-align: middle; }
td.mpic-p { width: 19mm; }
.ic-pic { width: 9.5mm; height: 9.5mm; color: %(ink)s; stroke-width: 1.3; }
.mpy { font: %(prompt_en)spt %(ENB)s; color: %(ad)s; }
.badge-ch .rt { color: #fff; }
.mdl { color: %(ink)s; background: %(paper3)s; }
table.eg { border-collapse: collapse; margin: .6mm 0 2.4mm; }
table.eg td { border: .35mm dashed %(ink)s; padding: 1mm 3mm; vertical-align: middle; }
table.eg td.eg-t { border-right: 0; font-weight: bold; white-space: nowrap; }
table.eg td + td { border-left: 0; }
.eg-en { display: block; font-size: %(label)spt; }
.treply { margin: 1mm 0 1.8mm; }
.tk { display: inline-block; margin: 0 7mm 1mm 0; white-space: nowrap; }
.tk .tick { margin-right: 1.5mm; }
.wr-r { margin: 1mm 0 1.8mm; }
.wr-r .tzrows, .wr-r .tzrow { display: inline-block; vertical-align: middle; }
.wr-a { margin-left: 2mm; vertical-align: middle; }
.opt-l { display: inline-block; font: bold %(label)spt %(HEI)s; margin-right: 1.8mm; vertical-align: 1mm; }
table.crow { display: inline-table; border-collapse: separate; border-spacing: 2mm 0; }
table.crow td.cr-l { vertical-align: middle; }
table.crow td.cbox { width: 11mm; height: 11mm; border: .4mm solid %(ink)s; border-radius: 2mm; text-align: center; vertical-align: middle; }
table.chgrid { width: 100%%; border-collapse: collapse; table-layout: fixed; }
td.cs { padding: 0; vertical-align: top; }
table.cs-t { border-collapse: collapse; }
.cs-t td { padding: 0; vertical-align: middle; }
.cs-p { font: bold 10pt/1.1 %(PY)s; color: %(ink)s; }
.cs-wp { font: 7.5pt/1.1 %(PY)s; color: %(soft)s; margin-top: .4mm; }
.cs-w { line-height: 1.1; }
.cs-e { font: 7.5pt/1.1 %(ENB)s; color: %(soft)s; }
.sc-m { margin-top: 1.5mm; }
/* 拓展阅读 on one page */
.xr-left { break-before: left; page-break-before: left; }
.xr { padding-bottom: 1mm; break-inside: avoid; page-break-inside: avoid; }
.radcell.chbox { background: #F0F8F7; border: .9pt dashed #4F9C93; }
.xr-sc2 { columns: 2; column-gap: 6mm; }
.wtask.xr-wk { break-inside: avoid; page-break-inside: avoid; }
.xr-sc { margin: .8mm 0 1.6mm; } .xr-scl { color: %(soft)s; line-height: 1.35; }
.xr-strip table.chgrid { margin-top: 1mm; }
.xr-bf { margin: .5mm 0 1.5mm; }
.xr-hd { border: solid #A9CFCA; border-width: .5pt 0; padding: .6mm 0 1mm; margin-bottom: 1mm; } .xr-hd p { margin: 0; }
table.xr-t { width: 100%%; border-collapse: collapse; table-layout: fixed; }
tr.xr-r { break-inside: avoid; page-break-inside: avoid; }
td.xr-l { padding: 0 3mm 0 0; vertical-align: top; } td.xr-s { width: 42mm; padding: 4mm 0 0 3mm; vertical-align: top; border-left: .5pt solid #A9CFCA; }
.xr-by { margin: .5mm 0 0; } .xr-byz { color: %(ad)s; }
.xr-w { margin-bottom: 1.5mm; line-height: 1.2; } .xr-wp { font: 9pt %(PY)s; color: %(ad)s; } .xr-we { font: 8.5pt/1.25 %(ENB)s; color: %(ink)s; }
.xr-strip { margin: 1.8mm 0 0; padding-top: 1.4mm; border-top: .5pt solid #A9CFCA; break-inside: avoid; page-break-inside: avoid; }
.cs-m { font: 8.5pt %(ENB)s; }
.tick3 td.tfbox { white-space: nowrap; }
td.ty-t { text-align: center; }
.hchoice .epy { color: #1F6B63; }
.chbox { background: #F0F8F7; border: .9pt dashed #4F9C93; border-radius: 2.5mm; padding: 2mm %(pad)smm; }
.ex.chbox { margin: 1.5mm -%(pad)smm 2.5mm; padding: 2mm %(pad)smm; border-top: .9pt dashed #4F9C93; }
.hchoice { background: #E4F3F1; border-left: 1.2mm solid #6FB3AB; border-radius: 1mm; padding: 1mm 1.5mm; margin-top: 1.2mm; }
.must-w { margin: 0 .8mm; }
.must-en { font: %(ety_en)spt %(ENB)s; color: %(soft)s; margin-left: 1.5mm; }
/* 闯关小挑战 */
.tst-name { float: right; font: 9.5pt %(HEI)s; color: %(ink)s; }
.tst-l { display: inline-block; width: 45mm; border-bottom: .75pt solid %(soft)s; }
.ex.tst { margin-bottom: 4mm; }
.ex.tst.chbox { padding: 1.6mm 2.5mm 2mm; }
.b-unit_test { break-before: page; page-break-before: always; }
.tst-next { break-before: page; page-break-before: always; }
table.tst-c, table.tst-p { width: 100%%; table-layout: fixed; }
table.tst-c td, table.tst-p td { vertical-align: top; }
.tst-o { text-align: center; line-height: 1.25; margin: 0 2mm 1mm 5mm; border: .5pt solid %(ar)s; border-radius: 2mm; }
.tst-py { display: inline-block; font: bold 12pt %(PY)s; color: %(ad)s; }
.tst-en { font: 8.5pt %(ENB)s; color: %(soft)s; margin: .3mm 0 1mm; }
.tst-m td.ml { width: 60mm; }

/* vocabulary */
table.vocab { width: 100%%; table-layout: fixed; border-collapse: separate; border-spacing: 0; }
table.vocab > tr > td, table.vocab > tbody > tr > td { padding: 0; vertical-align: middle; }
table.vocab > tr.vz > td, table.vocab > tbody > tr.vz > td { background: %(at)s; background-clip: content-box; }
table.vocab > tbody > tr > td + td, table.vocab > tr > td + td { padding-left: 4mm; }
table.vocab > tbody > tr { break-inside: avoid; page-break-inside: avoid; }
table.vocab > tbody > tr:last-child { break-before: avoid; page-break-before: avoid; }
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
.vrev { font-size: 7.5pt; color: %(soft)s; white-space: nowrap; }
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
.para { text-indent: 2em; margin: 0 0 1.5mm; orphans: %(widow)s; widows: %(widow)s; }
.prose p, .prose .para { orphans: 1; widows: 1; }
.after { border-top: .75pt solid %(ar)s; padding: 1.5mm 0 0; margin: 2.5mm 0 0; }
table.prow { width: 100%%; table-layout: fixed; border-collapse: separate; border-spacing: 0; }
table.prow td { width: 50%%; padding: 0 3mm 1.2mm 0; vertical-align: top; } table.prow td + td { padding: 0 0 1.2mm 3mm; }
table.prow tr { break-inside: avoid; page-break-inside: avoid; }
.aq .pill { margin-right: 1.2mm; }
.after-h { margin-bottom: 1mm; }
.aq > p.sub { padding-left: %(subind)smm; }
.aq .en-s { margin-left: %(subind)smm; }

/* culture */
.culture .cside { float: right; margin: 0 0 2mm 4mm; }
.cside-third { width: 57mm; }
.cside-col { width: 86mm; }
.cside .fig { margin: 0 0 2mm; }
.cbody { margin-bottom: 1mm; }
.cen { font-size: %(cult_en)spt; color: %(soft)s; }
.cen2 { column-count: 2; column-gap: 5mm; }
.terms { margin: 1.5mm 0 0; column-gap: 4mm; clear: both; }      /* run 4: a multi-column glossary never runs beside a float (B1 p101) */
.tc2 { column-count: 2; } .tc3 { column-count: 3; }
.term { break-inside: avoid; padding: .5mm 0; border-bottom: .4pt solid %(ar)s; line-height: 1.25; }
.g-zh { font-size: %(voc_w)spt; } .g-py { font: %(voc_py)spt %(PY)s; color: %(ad)s; } .g-en { font: %(voc_en)spt %(ENB)s; color: %(soft)s; }

/* exercises */
/* rows of items (L5): a two-item row is one unbreakable table row, items top-aligned */
table.exrow { width: 100%%; table-layout: fixed; border-collapse: separate; border-spacing: 0; break-inside: avoid; page-break-inside: avoid; }
table.exrow tr { break-inside: avoid; page-break-inside: avoid; }
td.exc { width: 50%%; padding-right: 3mm; vertical-align: top; }
td.exc + td.exc { padding-right: 0; padding-left: 3mm; }
.ex { border-top: .6pt solid %(rule)s; padding: 1.6mm 0 2mm; break-inside: avoid; page-break-inside: avoid; }
.ex-split { break-inside: auto; page-break-inside: auto; }
.ex-top { break-inside: avoid; break-after: avoid; page-break-after: avoid; }
.ex-top.ex-top-free { break-after: auto; page-break-after: auto; }
/* one item head (L7): number circle and instruction on one line, the text hanging under the instruction */
.hang { padding-left: %(hang)smm; text-indent: -%(hang)smm; }
.hang .ncirc { text-indent: 0; margin-right: 2mm; vertical-align: %(ncirc_va)s; }
.ncirc + .pill { margin-right: 1.5mm; }
.pill + .badge-ext { margin-left: 0; margin-right: 1.5mm; }      /* the 拓展 mark never touches the instruction */
.prompt { margin: 0 0 .3mm; }
.prompt-en { font-size: %(prompt_en)spt; line-height: 1.25; margin: 0 0 1.2mm %(hang)smm; }
.ex-b { margin-left: %(hang)smm; }
.tiles { margin: .5mm 0 1mm; }
.tile { display: inline-block; min-width: 14mm; text-align: center; border: .6pt solid %(ar)s; border-radius: 2mm; padding: .6mm 1.5mm;
        margin: 0 1.5mm 1.5mm 0; background: #fff; vertical-align: top; }
.tile-en { display: block; font: 8.5pt/1.25 %(ENB)s; color: %(soft)s; }
.tile-py { display: block; font: 8.5pt %(PY)s; color: %(soft)s; }
.ctile { min-width: 11mm; padding: .3mm 1.5mm; }
.cardstrip { margin: 1mm 0; orphans: 1; widows: 1; }
/* a full-width writing item may break between the rows of a sub-item's boxes: the sentence keeps its
   first row, and a row never stands alone on either page */
.ex-split.kind-write_sentence ol.stems > li, .ex-split.kind-read_answer ol.stems > li { break-inside: auto; page-break-inside: auto; }
.ex-split ol.stems > li.si-r { break-inside: avoid; page-break-inside: avoid; }
.sline { margin: 0 0 .3mm; line-height: 1.2; break-after: avoid; page-break-after: avoid; }
.sline + .tzrows { break-before: avoid; page-break-before: avoid; }
.sgrp { display: inline-block; white-space: nowrap; margin-right: 5mm; }
.sgrp .stps { vertical-align: -1.2mm; }
.scount { display: inline-block; white-space: nowrap; }
.sbox { display: inline-block; width: 6mm; height: 6mm; border: .75pt solid %(ad)s; margin-right: 1mm; vertical-align: -1.8mm; }
table.chiprows { width: 100%%; border-collapse: collapse; margin: 1.5mm 0 1mm; }
table.chiprows tr { break-inside: avoid; page-break-inside: avoid; }
table.chiprows td { padding: 1mm 1mm .8mm; vertical-align: middle; }
table.chiprows tr:nth-child(odd) td { background: %(paper2)s; }
td.chl { width: 22mm; white-space: nowrap; }
.cchip { display: inline-block; white-space: nowrap; background: #fff; border: .6pt solid %(ar)s; border-radius: 5mm; padding: .4mm 2.4mm; margin: 0 2mm 0 0; }
.kind-fill_blank ol.stems > li.si-2b { margin-bottom: 4mm; }
.si-2b .bl-line { width: 4em; }
.si > p + .tzrows, .si > .rtiles + .tzrows { break-before: avoid; page-break-before: avoid; }
/* round 10: a split item never sends its last sub-item over alone */
.ex-split ol.stems > li:last-child:nth-child(n+3) { break-before: avoid; page-break-before: avoid; }
.pcard { display: inline-block; margin: 0 2.4mm 2.4mm 0; vertical-align: top; }
.wsc .fig { margin: 0 auto 1mm; }
table.letters { table-layout: fixed; margin: 0 auto 1mm; } table.letters td { text-align: center; }
.nowr { white-space: nowrap; }
.pcrow { line-height: 0; white-space: nowrap; break-inside: avoid; page-break-inside: avoid; }
.pcrow .ph { line-height: 1.15; white-space: normal; }
.cs-fit .pcard { margin-bottom: 0; }
.ochips { margin: 1mm 0; }
.ochip { display: inline-block; text-align: center; margin: 0 3.5mm 1.5mm 0; vertical-align: top; }
.ochip .fig { margin: 0 auto 1mm; }
.oc-row { white-space: nowrap; }
table.match { margin: .5mm 0 1mm; break-inside: avoid; page-break-inside: avoid; }
table.match tr { break-inside: avoid; page-break-inside: avoid; }
table.match td { padding: .45mm 0; vertical-align: middle; line-height: %(match_lh)s; }
td.ml { width: 26mm; } td.md { width: 5mm; } td.mgap { width: 18mm; }
table.match-w { width: 100%%; table-layout: fixed; }
.dot { display: inline-block; width: 2.4mm; height: 2.4mm; border-radius: 1.2mm; background: %(ad)s; }
td.mr { font: %(prompt_en)spt %(ENB)s; padding-left: 1.5mm; }
ol.stems > li { margin: 0 0 1.2mm; padding-left: %(subind)smm; break-inside: avoid; page-break-inside: avoid; }
table.stems2 { width: 100%%; table-layout: fixed; border-collapse: collapse; }
table.stems2 td { vertical-align: top; padding: 0; } table.stems2 tr { break-inside: avoid; page-break-inside: avoid; }
ol.stems.nosub > li { padding-left: 0; }
ol.stems.two { column-count: 2; column-gap: 5mm; }
.sub { text-indent: -%(subind)smm; }
/* L3: a split item never leaves one sub-item or one row alone on either page */
table.match tr:last-child, table.match tr:nth-child(2):nth-last-child(n+3), table.tft tr:last-child,
.tzrows .tzrow:last-child:nth-child(n+3), .tzrows .tzrow:nth-child(2):nth-last-child(n+3), .tzrows .tzrow:nth-child(2):last-child
  { break-before: avoid; page-break-before: avoid; }
.rtiles.sub { text-indent: 0; margin-left: -%(subind)smm; }
.rtiles { margin: .5mm 0; }
.rtile { display: inline-block; border: .75pt dashed %(ac)s; border-radius: 1.5mm; padding: .2mm 2mm; margin: 0 1.5mm 1mm 0; background: #fff; }
.stem-py { font-size: 11pt; margin: .5mm 0 0; color: %(ink)s; }
.tone-row { font-size: 12pt; }
.stem-en { font-size: 10pt; color: %(ink)s; }
.say-ic { width: 4.2mm; height: 4.2mm; margin: 0 1.2mm 0 0; color: %(ad)s; vertical-align: -.5mm; }
.scaffold { color: %(soft)s; margin: .5mm 0 1mm; }
.scf { display: inline-block; margin-right: 4mm; color: %(soft)s; }
/* run 4: a solid frame (the dashed ring read as no frame at all on a grown box: a blank band to the eye and the
   fill measure); the box is a drawing space, so it stays white */
.drawbox { border: .9pt solid %(ar)s; border-radius: 3mm; height: 45mm; padding: 2mm 3mm; margin: .5mm 0 1.5mm; background: #fff; }
.drawbox-c { display: flex; flex-direction: column; justify-content: flex-end; align-items: center; text-align: center; }
.drawbox .zh { color: %(soft)s; text-align: center; width: 100%%; }
.ask { overflow: hidden; }
.ask-qs { margin-left: 9mm; }
.script { background: #fff; border: .6pt solid %(ar)s; border-radius: 2.5mm; padding: 1.5mm 2.5mm; overflow: hidden;
           break-inside: avoid; page-break-inside: avoid; }      /* run 4 (B4 p99): a framed model never breaks (L4) */
.script-l { margin-left: 9mm; min-height: 7mm; }
.ask0 .ask-qs, .ask0 .script-l { margin-left: 0; }
table.tft { width: 100%%; margin: .5mm 0 1mm; }
table.tft td { vertical-align: bottom; padding: 0 0 1.2mm; }
table.tft1 td.tf-s { width: 1%%; white-space: nowrap; padding-right: 2mm; }
td.tf-s { padding-left: %(subind)smm !important; }
td.tf-lead { border-bottom: .8pt dotted %(faint)s; min-width: 4mm; }
td.tfbox { width: 1%%; white-space: nowrap; padding-left: 1.5mm !important; }
.tfbox .hz { font-size: %(body)spt; }
.ansbox { display: inline-block; width: 9mm; height: 6mm; border: .75pt solid %(soft)s; border-radius: 1mm; background: #fff; vertical-align: middle; }
/* run 4: a labelled text panel of a read_answer never breaks (each is well under half a page, L4); a split
   item breaks between panels or between questions. The label is Kai in deep, never a synthesised bold. */
.passage { background: %(paper2)s; border-radius: 2mm; padding: 1.5mm 2.5mm; margin: 0 0 1.5mm;
           break-inside: avoid; page-break-inside: avoid; box-decoration-break: clone; }
.passage .para { margin: 0; }
/* run 4: a scene or inset picture beside the body of a full-width item */
table.exside { width: 100%%; border-collapse: collapse; table-layout: fixed; break-inside: avoid; page-break-inside: avoid; margin: .5mm 0 1mm; }
td.exs-b { vertical-align: top; padding: 0 4mm 0 0; }
td.exs-p { vertical-align: top; padding: 0; }
td.exs-p .fig { margin: 0 0 2mm; }
.passage .pslab { margin: 0 0 0.8mm; font-weight: normal; color: %(ad)s; }
.passage .ex-pic { float: right; margin: 0 0 1mm 3mm; }
.fig.ex-wide + table.exside, .fig.ex-wide + .fig { margin-top: 4mm; }   /* run 4 layout review (B1 p120): stacked pictures keep the item gap */
.enq { margin: 0.6mm 0 0; }
.enq-u { font-size: 9pt; margin: 0 0 .3mm; break-before: avoid; page-break-before: avoid; }
/* round 10: room to work in */
.nbox { display: inline-block; width: 9mm; height: 9mm; border: .75pt solid %(soft)s; border-radius: 1.2mm; background: #fff; vertical-align: middle; text-indent: 0; }
.ochip > .nbox { display: block; margin: 1mm auto 0; }
table.slines { width: 100%%; border-collapse: collapse; margin: .5mm 0 1mm; }
table.slines tr { break-inside: avoid; page-break-inside: avoid; }
table.slines td { vertical-align: middle; padding: .9mm 0; }
td.sl-n { width: 13mm; }
td.sl-l { width: 9mm; font: 800 12pt %(ENH)s; color: %(ad)s; vertical-align: top !important; padding-top: 3mm !important; }
.nrow { margin: 1mm 0 1mm 9mm; }
.flip { transform: scaleX(-1); margin: 0 1.5mm; color: %(ad)s; }
.ntile { display: inline-block; text-align: center; margin: 0 7mm 2mm 0; }
.ntile .rtile { display: block; margin: 0 auto 1mm; min-width: 11mm; }
.ntile .nbox { display: block; margin: 0 auto; }
.stripcols { table-layout: fixed; border-collapse: collapse; margin: 0 0 2mm; }
.stripcols td { text-align: center; vertical-align: top; padding: 0; }
.stripcols .rtile { display: inline-block; margin: 0 0 1mm; }
.stripcols .nbox { display: block; margin: 0 auto; }
table.menu2 { width: 100%%; table-layout: fixed; border-collapse: collapse; }
table.menu2 td { vertical-align: top; padding: 0 2mm 0 0; } table.menu2 td + td { padding: 0 0 0 2mm; }
.wb { display: inline-block; margin: 0 4mm; }
ol.psteps { list-style: none; margin: .6mm 0 1.6mm; padding: 0; }
ol.psteps li { margin: 0 0 1mm; break-inside: avoid; }
.stepno { display: inline-block; min-width: 4.6mm; margin-right: 1.4mm; border: .3mm solid %(ink)s; border-radius: 1.2mm;
          text-align: center; font-weight: bold; font-size: %(label)spt; }
.pstep-en { margin: 0 0 0 6.6mm; }
.eg-line { border: .45mm dashed %(ink)s; border-radius: 1.5mm; padding: .6mm 2mm; margin: .6mm 0 1.2mm; }
table.sref { border-collapse: collapse; margin: .6mm 0 2mm; }
table.sref td { vertical-align: middle; padding: .5mm 1mm; }
table.sref td.sref-s { padding-right: 5mm; }
.wbank { background: %(paper2)s; border-radius: 2mm; padding: 1mm 3mm; margin: .5mm 0 1.5mm; text-align: center; }
table.draw4 { width: 100%%; table-layout: fixed; border-collapse: separate; border-spacing: 0; margin: 1mm 0 1.5mm; }
table.draw4 tr:first-child td { border: .9pt solid %(ar)s; border-left-width: 0; vertical-align: top; padding: 1.5mm; background: #fff; }
table.draw4 tr:first-child td:first-child { border-left-width: .9pt; }
.d4n { text-indent: 0; }
td.d4w { text-align: center; padding-top: 1.5mm; }
table.faces { width: 100%%; table-layout: fixed; margin: 1.5mm 0 1mm; }
table.faces td { text-align: center; }
.face { display: inline-block; width: 15mm; height: 15mm; border: .75pt solid %(soft)s; border-radius: 7.5mm; background: #fff; }
.face-l { display: block; border-bottom: .3mm solid #ADA69F; height: 7mm; margin: 0 1.5mm; }
table.tally { width: 100%%; table-layout: fixed; border-collapse: collapse; margin: 1.5mm 0 1mm; }
table.tally td { border: .9pt solid %(ar)s; background: #fff; }
tr.ty-h td { height: 10mm; } tr.ty-b td { height: 18mm; }
.bagbox { text-align: center; margin: 1mm 0; color: %(ad)s; }
.bag { width: 78mm; height: 60mm; }
table.abrow { width: 100%%; table-layout: fixed; border-collapse: collapse; margin-left: -%(subind)smm; }
table.abrow td { vertical-align: bottom; padding: 0; }
td.ab-l { width: 6mm; font: 800 11pt %(ENH)s; color: %(ad)s; padding-bottom: 1mm !important; }
td.ab-n { width: %(subind)smm; }
.zh-sig { text-align: right; }
.para.zh-greet { text-indent: 0; }
.pclab { display: block; text-align: center; margin-top: .8mm; line-height: 1.25; white-space: nowrap; }
.pc-lat { font: 11pt %(PY)s; color: %(ink)s; }
table.pmatch { width: 100%%; table-layout: fixed; border-collapse: collapse; margin: 1mm 0; break-inside: avoid; page-break-inside: avoid; }
table.pmatch td { text-align: center; padding: 0; }
table.pmatch .fig { margin: 1mm auto 0; }
tr.pm-gap td { height: 12mm; }
.pm-w { font-size: 12.5pt; }
table.pairt { width: 100%%; }
table.pairt td.pq { width: 1%%; white-space: nowrap; } table.pairt td.po { width: 1%%; white-space: nowrap; padding-left: 1.5mm; }
/* ruled answer lines for English answers (run 4): one weight, dark enough to write on and to print */
.enlines span { display: block; border-bottom: 0.3mm solid #ADA69F; height: 9mm; }
.si > p + .enlines { break-before: avoid; page-break-before: avoid; }
.enlines { break-inside: avoid; page-break-inside: avoid; }

/* activity */
.act-band { background: %(ac)s; color: #fff; border-radius: 2.5mm 2.5mm 0 0; margin: -%(pad)smm -%(pad)smm 2mm; padding: 2mm %(pad)smm 1.4mm; }
.act-band .rt { color: #fff; }
.act-zh { margin-right: 2.5mm; } .act-en { font: bold %(tab_en)spt %(ENH)s; }
.activity .fr { margin-top: 0; }
.say-model { margin-top: 1mm; break-inside: avoid; page-break-inside: avoid; }
.say-model .ic-s { float: left; margin: 1mm 1.5mm 0 0; }
.minimum { break-inside: avoid; border: .75pt solid %(ac)s; border-radius: 2mm; background: #fff; padding: 1.2mm 2.5mm; margin-top: 1.5mm; position: relative; padding-left: 9mm; }
.minimum .ic-h { position: absolute; left: 2mm; top: 1.5mm; color: %(ad)s; }

/* speaking + I can, side by side */
table.pair2 { width: 100%%; table-layout: fixed; margin-bottom: %(gap)smm; }
td.p2l { width: 50%%; padding-right: 2mm; } td.p2r { padding-left: 2mm; }
.speakcard { break-inside: avoid; background: %(paper2)s; border-radius: 2.5mm; padding: %(pad)smm; border: .5pt solid %(rule)s; }
.speakcard.speak-free { break-inside: auto; background: none; border: none; border-radius: 0; padding: 0; }
.speakcard .av-l { margin: 0 2.5mm 1mm 0; }
.sc-head { margin-bottom: 1mm; } .sc-head .pill { margin-left: 1.5mm; }
/* I can: an unframed checklist (it may run over a page, so it carries no frame to cut, L4) */
.ican-box { padding: 0; }
ul.ican li { border-bottom: .5pt solid %(ar)s; padding-top: .8mm; padding-bottom: .8mm; }
.ican2 ul.ican { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 5mm; }
ul.ican li { margin: 0 0 1.2mm; position: relative; padding-left: 7mm; break-inside: avoid; }
.ican-t .icl { position: relative; padding: .8mm 0 .8mm 7mm; border-bottom: .5pt solid %(ar)s; }
.ican-t .icl > .tick { position: absolute; left: 0; top: 1.5mm; margin: 0; }
ul.ican li > .tick { position: absolute; left: 0; top: 1mm; margin: 0; }
.closing { border-top: .5pt solid %(ar)s; padding-top: 1.5mm; margin-top: 1mm; break-before: avoid; page-break-before: avoid; }

/* take home (§8: one compact table) */
table.home { width: 100%%; table-layout: fixed; }
table.home th { text-align: left; padding: 1.2mm 2mm; font: bold %(label)spt %(ENH)s; color: #fff; }
table.home th.th-d { width: 10mm; padding-left: 0; padding-right: 0; background: %(ac)s; }
th.th-l { background: %(ac)s; } th.th-w { background: %(ad)s; }
.th-en { margin-left: 1.5mm; }
th.th-l .pill { background: #fff; }
th.th-w .pill { border: .5pt solid #fff; }
table.home td { padding: 1.2mm 2mm; border-bottom: .5pt solid %(ar)s; }
table.home td.hc + td.hc { border-left: .5pt solid %(rule)s; }
table.home tr { break-inside: avoid; page-break-inside: avoid; }
table.home td.hday { text-align: center; vertical-align: top; padding: 1.2mm 0; }
.dayc { display: inline-flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.7mm; }
.ic-sun { width: 5.5mm; height: 5.5mm; color: #C9A227; display: block; flex-shrink: 0; }
.day-n { display: block; text-align: center; font: 800 8.5pt/1 %(ENH)s; color: %(ink)s; }
.h-tick { float: right; margin: 0 0 1mm 1.5mm; }
.h-tick .tick { margin: 0; }
td.hc .follows { float: right; margin: 0 0 0 1mm; }

/* extension (§8) */
.bh-ink { margin-bottom: 3mm; }
.radcell { background: %(paper2)s; border-radius: 2.5mm; padding: %(pad)smm; border: .75pt solid %(rule)s; margin: 0 0 %(gap)smm; break-inside: avoid; }
table.rc-t { width: 100%%; table-layout: fixed; } table.rc-t td { vertical-align: top; }
td.rc-spot { width: 34mm; } td.rc-rad { width: 24mm; text-align: center; padding-top: 4mm; }
.radcell .fam { margin-top: 1.5mm; }
.rc-lab { font: bold %(label)spt %(HEI)s; color: %(ad)s; margin-bottom: 1mm; }
.rc-lab span[lang="en-AU"] { font: %(label)spt %(ENH)s; color: %(soft)s; }
.radc { display: inline-block; width: 18mm; height: 18mm; border-radius: 9mm; border: 1.2pt solid %(ar)s; background: #fff; color: %(ad)s;
        font-size: 36pt; line-height: 18mm; text-align: center; }
.radc.top > span { position: relative; top: -3.6mm; }
.fchip { display: inline-block; text-align: center; border: .5pt solid %(ar)s; border-radius: 1.5mm; padding: .5mm 1mm; margin: 0 1.5mm 1.5mm 0; background: #fff; vertical-align: top; width: 27mm; }
.fc-g { display: block; font-size: 16pt; line-height: 1.2; } .fc-py { display: block; font: 7.5pt %(PY)s; color: %(ad)s; } .fc-en { display: block; font: 7pt/1.15 %(ENB)s; color: %(soft)s; overflow-wrap: break-word; hyphens: auto; }
.ext-reading { margin: 0 0 3mm; }
.sub-h { font: bold 10pt %(HEI)s; color: %(ink)s; margin: 0 0 1.5mm; border-bottom: .75pt solid %(ink)s; padding-bottom: .5mm; break-after: avoid; }
.sub-h .ic-h { color: %(ink)s; width: 4.5mm; height: 4.5mm; margin-right: 1mm; }
.sub-en { font: %(label)spt %(ENH)s; color: %(soft)s; margin-left: 2mm; font-weight: normal; }
.sub-h .pill { float: right; }
.wtask { break-inside: auto; }
.wtask .tzrow { break-inside: avoid; }
.wkeep { break-inside: avoid; page-break-inside: avoid; }      /* task + frame + first rows (layout review 3) */
.wtask .tzrows.tz-first { margin-bottom: 0; }
.wtask .tzrows.tz-more { margin-top: .75pt; }
.wtask .wclose { break-before: avoid; page-break-before: avoid; }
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
.cv-series-py { font: 9pt %(PY)s; letter-spacing: .04em; }
.cv-series { font: 500 10.5pt %(HEI)s; letter-spacing: .42em; opacity: .85; margin-bottom: 4mm; white-space: nowrap; }
table.cv-title { border-collapse: collapse; margin-left: -1.5mm; }
td.cv-tzh { font: 900 88pt/1.0 %(SONG)s; padding: 0 1.5mm; text-align: center; }
td.cv-tpy { padding: 0 0 1mm; font: 600 15pt/1.2 %(ENH)s; letter-spacing: .1em; text-align: center; color: rgba(255,255,255,.82); }
.cv-sub { font: 800 22pt/1.1 %(ENH)s; margin-top: 4mm; }
.cv-en { font: italic 11.5pt %(ENB)s; opacity: .86; margin-top: 1mm; }
.cv-bottom { position: absolute; left: 20mm; right: 20mm; top: 258mm; border-top: .75pt solid rgba(255,255,255,.32); padding-top: 4mm; }
.cv-years { float: left; font: 700 12.5pt %(ENH)s; }
.cv-level { float: right; width: 62%%; text-align: right; font: 600 8.5pt/1.45 %(ENH)s; opacity: .9; }

/* front matter */
.fm { page: front; }
.fm-new { break-before: page; }
.contents { break-before: page; break-after: page; }
.contents table.toc { break-inside: avoid; page-break-inside: avoid; }
.contents table.toc td { padding: %(toc_pad)smm 1.5mm; }
.fm-flow { margin-top: 5mm; }
.dear-cols { column-count: 2; column-gap: 6mm; }
table.dear-foot { width: 100%%; margin-top: 1mm; }
td.df-pic { width: 61mm; padding-right: 4mm; vertical-align: middle; }
td.df-en { vertical-align: middle; }
table.dear-foot tr { break-inside: avoid; }
.imprint { padding-top: %(imp_top)smm; font-size: 9pt; }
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
.ct-tp { font: 8.5pt/1.2 %(PY)s; color: %(soft)s; }
.ct-chip { display: inline-block; text-align: center; min-width: 8.2mm; vertical-align: top; margin: 0 0 .6mm; }
.ct-chip .op-chip.sm { margin: 0; } .ct-cp { display: block; font: 7.5pt/1.1 %(PY)s; color: %(soft)s; }
td.ct-x { width: 62mm; font-size: 11pt; line-height: 1.5; } td.ct-x .en-xs { font-size: 7.5pt; }

/* back matter */
.back { page: back; break-before: page; }
.back.appendix { break-before: auto; margin-top: 6mm; }      /* the appendix follows the review on the same page */
.back .block { margin-bottom: 4mm; }
table.ridx, table.recall { width: 100%%; margin-top: 1mm; }
table.ridx td, table.recall td { padding: 1mm 1.2mm; border-bottom: .5pt solid %(rule)s; vertical-align: middle; }
table.ridx tr, table.recall tr { break-inside: avoid; page-break-inside: avoid; }
table.ridx tr:last-child, table.recall tr:last-child { break-before: avoid; page-break-before: avoid; }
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
/* a table never leaves one row alone at a page head or foot (L3/L16, layout review 4) */
table.apx tbody tr:first-child, table.apx tbody tr:nth-last-child(2) { break-after: avoid; page-break-after: avoid; }
.apx-zh { font-size: 11pt; }
table.apx-voc td:first-child { white-space: nowrap; width: 18mm; }
table.apx-voc td:nth-child(2) { width: 19mm; }
table.apx-voc td:nth-child(5) { width: 8mm; text-align: right; }
table.apx-voc .badge-ext { padding: 0 1mm; margin: 0; }

@media print {
  * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
}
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
    'pill': 'skill pill (Hei)', 'badge-ch': '拓展 badge (Hei)', 'mdl': '例子 tag (Hei)', 'hh-z': '听说 / 读写 column heads of 带回家 (Hei)',
    'tst-name': 'name line of the test (Hei)', 'badge-ext': '拓展 badge (Hei)', 'tpill': 'stroke-count / radical chip (Hei)',
    'imp-title': 'imprint title (Song)', 'on-z': 'unit number 第N课 (Song)', 'cs-hz': '核心句型 label (Hei)',
    'rw-tag': 'small tag (tag2), which carries its own reading: a second one must not follow (例子 lìzi lìzi)',
    'cs-ext': '（拓展） (Hei)', 'ex-lab': '组词 / 例句 label (Hei)', 'ety-lab': '字源 / 记一记 label (Hei)', 'ex-lab': '组词 / 例句 label (Hei)', 'follows': 'follow chip 第N题 (Hei)',
    'recog-h': '认一认 label (Hei)', 'sub-h': '拓展阅读 / 写一写 label (Hei)', 'lbl': '读后 label (Hei)',
    'rc-lab': '部首 label (Hei)', 'cv-school-zh': 'cover school name (Hei)', 'cv-glyph': 'cover pigment mark (Song)',
    'cv-series': 'cover series line (Hei)', 'cv-title': 'cover title (Song)', 'cv-level': 'cover alignment line',
    'imp-mark': 'imprint pigment mark (Song)', 'imp-dl': 'imprint',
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


def bracket_scan(html):
    """Doubled brackets in the printed text (layout review 4, A2): every （（ or ）） in the body text, with
    the words around it. The render check fails on any."""
    body = html.split('<body', 1)[-1]
    body = re.sub(r'<style.*?</style>', '', body, flags=re.S)
    text = _html.unescape(re.sub(r'<[^>]+>', '', body)).replace('\u200b', '')
    return [text[max(0, m.start() - 12):m.end() + 4].replace('\n', ' ') for m in re.finditer(r'（（|））', text)]


_CJK_RUN = re.compile(r'[\u2e80-\u2fdf\u3005\u3007\u3008-\u3011\u3021-\u3029\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]'
                      r'(?:[\u2e80-\u2fdf\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff01-\uff60…—·]*'
                      r'[\u2e80-\u2fdf\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff01-\uff60])?')
_TAG = re.compile(r'(<[^>]*>)')


_LAT = r"[A-Za-z\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u024f]"
_LAT_RUN = re.compile(r"(&#?[A-Za-z0-9]+;)|(" + _LAT + r"(?:(?:" + _LAT + r"|[0-9'\u2019@._\- ]|&#x27;|&#39;|&apos;|&amp;)*"
                      + _LAT + r")?)")
_TONED = re.compile(r'[\u0101\u00e1\u01ce\u00e0\u0113\u00e9\u011b\u00e8\u012b\u00ed\u01d0\u00ec\u014d\u00f3\u01d2\u00f2'
                    r'\u016b\u00fa\u01d4\u00f9\u01d6\u01d8\u01da\u01dc\u00fc\u0100\u00c1\u01cd\u00c0\u0112\u00c9\u011a\u00c8'
                    r'\u012a\u00cd\u01cf\u00cc\u014c\u00d3\u01d1\u00d2\u016a\u00da\u01d3\u00d9]')


# a lower-case run of toneless pinyin syllables (de, le, ma): pinyin, not English
_TONELESS_PY = re.compile(r"^(?:(?:[bpmfdtnlgkhjqxrzcsyw]|zh|ch|sh)?(?:iang|iong|uang|ueng|ang|eng|ing|ong|ian|iao|uai|uan|"
                          r"ai|ei|ao|ou|an|en|er|in|un|ia|ie|iu|ua|uo|ui|a|o|e|i|u|v)[ \-]?)+$")


def _latin_in_kai(tok):
    """run 6b (L10/L11): a Latin run inside learner Chinese (a word bank, a menu line, a pinyin or English
    option tile) takes the pinyin face (PY) when it carries a tone mark, else the English face (ENB);
    the Kai face's own Latin is never printed. Entities pass through untouched."""
    k = [0]

    def rep(m):
        if m.group(1):
            return m.group(1)
        k[0] += 1
        run = m.group(2)
        if _TONED.search(_html.unescape(run)) or (len(run) <= 4 and _TONELESS_PY.match(run)):
            return f'<span class="kpy" lang="zh-Latn-pinyin">{run}</span>'
        return f'<span class="ken" lang="en-AU">{run}</span>'
    return _LAT_RUN.sub(rep, tok), k[0]


def kai_wrap(html):
    """Chinese quoted inside English (glosses, notes, placeholders) is wrapped in Kai, so that no
    learnable character falls back to a non-Kai face; and (run 6b) a Latin run inside learner Chinese is
    set in the pinyin or English face (_latin_in_kai). Returns the HTML and the number of Chinese runs
    wrapped; G['LATIN_IN_KAI'] counts the Latin runs."""
    stack, out, n = [], [], 0
    unit = 0
    G['LATIN_IN_KAI'] = 0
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
                um = re.search(r'\bdata-unit="(\d+)"', attrs)
                unit = 9 if 'data-backmatter' in attrs else int(um.group(1)) if um else unit
                lm = re.search(r'lang="([^"]*)"', attrs)
                skip = tag in ('style', 'title', 'svg', 'script', 'head') or 'screen-note' in cls
                stack.append((tag, cls, skip, lm.group(1) if lm else ''))
            continue
        if any(x[2] for x in stack):
            out.append(tok)
            continue
        # a Latin run whose nearest language is learner Chinese (Kai), not ruby, pinyin or English
        if re.search(_LAT, _html.unescape(tok)):
            lat = False
            for tag, cls, _, lang in reversed(stack):
                if tag in ('rt', 'rp') or lang.startswith(('zh-Latn', 'en')) or 'rt' in cls:
                    break
                if cls & KAI_CLASSES:
                    lat = True
                    break
                if any(c in FURNITURE_CLASSES for c in cls) or tag == 'th':
                    break
            if lat:
                tok, k = _latin_in_kai(tok)
                G['LATIN_IN_KAI'] += k
        if not _CJK_RUN.search(tok):
            out.append(tok)
            continue
        ctx = None
        for tag, cls, _, _l in reversed(stack):
            if cls & KAI_CLASSES:
                ctx = 'kai'
                break
            if any(c in FURNITURE_CLASSES for c in cls) or tag == 'th':
                ctx = 'furn'
                break
        if ctx:
            out.append(tok)
            continue
        new, k = _english_chinese(tok, unit)
        n += k
        out.append(new)
    html = ''.join(out)
    if S('ruby'):
        # what no builder has set: each character left without a reading is found here, in page order
        G['LEFTOVER'] = []

        def wrap(text, readings, stack_):
            G['LEFTOVER'].append((''.join(c for c, r in zip(text, readings) if r), text.strip()[:40]))
            return ''.join(f'<span class="rw"><span class="rt" lang="zh-Latn-pinyin">{esc(r)}</span><span class="rb">{esc(c)}</span></span>'
                           if r else esc(c) for c, r in zip(text, readings))
        html = G['PR'].annotate(html, wrap)
    return html, n


_LETTER = str.maketrans('āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü', 'aaaaeeeeiiiioooouuuuvvvvv')


def _letters(t):
    return re.sub(r'[^a-z]', '', t.lower().translate(_LETTER))


def _english_chinese(tok, unit):
    """Chinese quoted in an English sentence: set in Kai and, in Books 1-2, followed by its pinyin while it holds a
    character not yet taught (女 nǚ), on the line, since a ruby would open that one line. Pinyin the sentence already
    gives beside the word (哥哥 (gēge), or gēge (哥哥)) is marked as such and not repeated."""
    out, last, n = [], 0, 0
    for m in _CJK_RUN.finditer(tok):
        if m.start() < last:
            continue
        n += 1
        run, pre = m.group(0), tok[last:m.start()]
        text = _html.unescape(run)
        span = f'<span class="hz hzi" lang="zh-Hans"%s>{run}</span>'
        nd = G['PR'].need(text, unit) if S('ruby') else []
        end = m.end()
        if not any(nd):
            out.append(pre + span % '')
            last = end
            continue
        py = pinyin_line(text).strip('《》')
        want = _letters(py)
        # 哥哥 (gēge) | 一 is yī on its own | 谁 is written shéi
        after = re.match(r"((?:\s+is(?:\s+written)?\s+)?[\s（(“\"]*)([A-Za-z\u00c0-\u024f’' \-]+)", tok[end:])
        given = None
        if after:
            w = after.group(2)
            for j in range(len(w), 0, -1):
                if _letters(w[:j]) == want and not (j < len(w) and w[j].isalpha()) and any(ord(c) > 127 for c in w[:j]):
                    given = j
            if given:
                out.append(pre + span % ' data-py="1"' + after.group(1) + f'<span lang="zh-Latn-pinyin">{w[:given]}</span>')
                last = end + len(after.group(1)) + given
                continue
        before = re.search(r"([A-Za-z\u00c0-\u024f’' \-]+)([（(“\"\s]*)$", pre)
        if before:
            w = before.group(1)
            j = next((j for j in range(len(w)) if (j == 0 or not w[j - 1].isalpha()) and _letters(w[j:]) == want), None)
            if j is not None and any(ord(c) > 127 for c in w[j:]):
                out.append(pre[:before.start() + j] + f'<span lang="zh-Latn-pinyin">{w[j:]}</span>' + before.group(2) + span % ' data-py="1"')
                last = end
                continue
        out.append(pre + (span % ' data-py="1"' if covered(text, py) else span % '')
                   + (f' <span class="epy" lang="zh-Latn-pinyin">{esc(py)}</span>' if covered(text, py) else ''))
        last = end
    out.append(tok[last:])
    return ''.join(out), n


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------
def build_html(plan=None):
    PLACED.clear()
    RESIZED.clear()
    KAI_SIZES.clear()
    RUBY_STATS.clear()
    G['PLAN'] = load_plan() if plan is None else plan
    if not G.get('MEASURED'):
        measure()
        G['MEASURED'] = True
    KAI_SIZES.clear()
    RUBY_STATS.clear()
    RUBY_GAP.update(max=0.0, over=0)
    bd = G['BD']
    if G.get('UNIT_ONLY'):        # the fill planner lays units out one at a time
        body = [render_unit(u) for u in bd['units'] if u['unit_number'] in G['ONLY']]
        style = css() + '\n' + page_css(spare=SPARE_MM) + '\n' + kai_css()
        return f'<!DOCTYPE html>\n<html lang="zh-Hans"><head><meta charset="utf-8"><style>{style}</style></head><body>{kai_wrap("".join(body))[0]}</body></html>'
    body = [front_matter()]
    for u in bd['units']:
        if not G.get('ONLY') or u['unit_number'] in G['ONLY']:
            body.append(render_unit(u))
    bm = bd.get('back_matter') or {}
    body.append(back_review(bm.get('review') or {}))
    body.append(appendix(bm.get('appendix') or {}))
    body.append(grammar_index(bd['units']))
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


def plan_path():
    return os.path.join(G['DIR'], 'layout_plan.json')


def load_plan():
    """The fill planner's decisions for this book (bookN/layout_plan.json), written by a full render;
    --html-only reads it, so the HTML is the same with or without a PDF run."""
    if G.get('NOPLAN'):
        return {}
    try:
        return json.load(open(plan_path(), encoding='utf-8'))
    except (OSError, ValueError):
        return {}


SLOT_NOTE = {'cropped': 'Printed slot cut by the layout: {0} x {1} mm, {2} x {3} px, cropped top and bottom from the picture. '
                        'Compose for the full size; keep every figure inside the central band.',
             'one size up': 'Printed one size up by the layout: {0} x {1} mm, same 4:3. Generate at least {2} x {3} px.',
             'printed smaller': 'Printed inside the exercise item or panel at {0} x {1} mm. The full picture is more than enough; '
                                'blank paper above and below the drawing is not printed.'}


def write_slots():
    """--slots: record in the manifest the printed slot of every picture this render resized, and drop the entries of
    pictures now printed at their class size. Nothing else in the manifest changes."""
    path = os.path.join(G['DIR'], 'illustrations', 'manifest.json')
    man = json.load(open(path, encoding='utf-8'))
    n = 0
    for e in man['images']:
        was = {k: e.pop(k) for k in ('slot_mm', 'slot_px', 'slot_note') if k in e}
        if e['id'] in RESIZED:
            mm_, px_, how = RESIZED[e['id']]
            e['slot_mm'], e['slot_px'] = list(mm_), list(px_)
            same = was.get('slot_px') == e['slot_px'] and was.get('slot_mm') == e['slot_mm']
            e['slot_note'] = was['slot_note'] if same and was.get('slot_note') else SLOT_NOTE[how].format(*mm_, *px_)
        n += was != {k: e[k] for k in ('slot_mm', 'slot_px', 'slot_note') if k in e}
    with open(path, 'w', encoding='utf-8') as f:
        f.write(json.dumps(man, ensure_ascii=False, indent=1))
    print(f'manifest: printed slots of {len(RESIZED)} pictures written ({n} entries changed)')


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


# --------------------------------------------------------------------------
# Fill planner (L1): lay each unit out, find every page that ends more than 30 mm short, and make one
# change that lets the page fill without moving any block out of order; repeat until nothing changes.
# The decisions go to bookN/layout_plan.json, which --html-only reads, so the HTML is reproducible.
# --------------------------------------------------------------------------
FILL_MM = 30          # a body page may end at most this far above the text-block foot (L1)
PLAN_MM = 26          # the planner's own target: 4 mm inside FILL_MM, since a pixel measure of the ink finds
                      # the page 1-3 mm shorter than the box tree (line boxes reach below the glyphs)
PX = 96 / 25.4


def page_facts(doc):
    """For every page: the blank depth at its foot (mm, to the last visible line, picture, rule or
    tinted box), the ids of the elements it holds, and the chain of ids at its very top."""
    out = []
    for page in doc.pages:
        pb = page._page_box
        bottom = pb.margin_height() - pb.margin_bottom
        root = next((c for c in pb.children if type(c).__name__ != 'MarginBox'), None)
        ids, last, bot, tops = set(), [0.0], {}, {}

        def walk(b, anc):
            # an element counts as on the page only where something of it is visible there (a block
            # whose fragment on the page holds only its zero-height start marker has not started,
            # though WeasyPrint stretches that fragment to the page foot)
            el = getattr(b, 'element', None)
            if el is not None and el.get('id') and (not anc or anc[-1] != el.get('id')):
                anc = anc + [el.get('id')]
            n = type(b).__name__
            vis = n in ('LineBox', 'BlockReplacedBox', 'InlineReplacedBox')
            if not vis and n in ('BlockBox', 'TableBox', 'TableCellBox'):
                st = b.style
                vis = (st['background_color'].alpha > 0 or st['border_bottom_width'] > 0 or st['border_top_width'] > 0)
            # a picture (or its placeholder, whose tinted panel is positioned absolutely inside it) is visible
            # to its full height
            fig_ = n == 'BlockBox' and el is not None and el.tag == 'figure'
            vis = vis or fig_
            # run 6 (B1 p130): a box drawn only by its top rule (an exercise item's separator) shows only that
            # rule; the fragment of a split item WeasyPrint stretches to the page foot hid a short page
            rule_only = (n != 'LineBox' and vis and not fig_ and b.style['background_color'].alpha == 0
                         and b.style['border_bottom_width'] == 0 and b.style['border_left_width'] == 0
                         and b.style['border_right_width'] == 0)
            if vis and b.height:
                y2 = (b.position_y + b.height if n == 'LineBox'
                      else b.position_y + b.margin_top + b.border_top_width if rule_only
                      else b.position_y + b.margin_height() - b.margin_bottom - b.margin_top)
                last[0] = max(last[0], y2)
                y1 = b.position_y if n == 'LineBox' else b.position_y + b.margin_top
                for i in anc:
                    ids.add(i)
                    bot[i] = max(bot.get(i, 0), y2)
                    tops[i] = min(tops.get(i, y1), y1)
            for c in getattr(b, 'children', []) or []:
                walk(c, anc)
        if root is not None:
            walk(root, [])
        chain, b = [], root
        while b is not None:
            el = getattr(b, 'element', None)
            if el is not None and el.get('id'):
                chain.append(el.get('id'))
            kids = [c for c in (getattr(b, 'children', None) or []) if type(c).__name__ != 'AbsolutePlaceholder']
            b = kids[0] if kids else None
        lowest = max(bot.values(), default=0)
        out.append(dict(gap=round((bottom - last[0]) / PX, 1), ids=ids, chain=chain,
                        lastids=sorted(i for i, y in bot.items() if y >= lowest - 2 * PX),
                        span={i: round((bot[i] - tops[i]) / PX, 1) for i in bot}))
    return out


def _unit_pages(n, plan):
    """Lay out one unit alone (worker of the fill planner)."""
    import logging
    from weasyprint import HTML
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    G['ONLY'], G['UNIT_ONLY'] = {n}, True
    html = build_html(plan)
    doc = HTML(string=html, base_url=G['DIR'] + os.sep).render()
    return [dict(gap=f['gap'], ids=sorted(f['ids']), chain=f['chain'], lastids=f['lastids'], span=f['span'])
            for f in page_facts(doc)]


def _items(n):
    u = next(x for x in G['BD']['units'] if x['unit_number'] == n)
    return {f'x{n}-{i["n"]}': i for b in u['blocks'] if b['type'] == 'exercises' for i in b['items']}


def _nat(z):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', z)]


def card_base(n, cid, pl):
    """The height a card of unit n has before the planner grows it (its block's one height)."""
    ch = cid.split('-', 1)[1]
    u = next(x for x in G['BD']['units'] if x['unit_number'] == n)
    bt = next((b['type'] for b in u['blocks'] if b['type'] in ('characters_core', 'extension')
               and any(c['character'] == ch for c in b.get('cards') or [])), 'characters_core')
    own = max(G.get('CARD_OWN', {}).get((n, ch), 0), pl.get('ch-' + cid, 0) or 0)
    if pl.get(f'cardfit-{n}-{bt}'):
        return max(own, G['CARD_NEEDB'].get((n, bt), 0))
    return max(own, G['CARD_HB'].get((n, bt), 0))


def _structural(plan, here, later=(), n=None):
    """A structural change moves everything after it, so space once added on this page and on every
    later page of the unit (vertical justification, grown cards, grids and drawing boxes, the unit's
    last-page grid) is taken back and decided again on the next pass."""
    for x in set(here) | set(later):
        plan.pop('vj-' + x, None)
        plan.pop('cg-' + x, None)
        plan.pop('sbox-' + x, None)
        if plan.get('grow-' + x, 0) > 0:
            plan.pop('grow-' + x)
    if n is not None:
        plan.pop(f'u{n}-wrows', None)
    return True


BIG_MIN = 34.0       # mm: the least space on a page for which an inset is tried one size up (about 23 mm + text)
VJ_CAP = {1: 8.0, 2: 8.0, 3: 6.0, 4: 6.0}      # mm: the most vertical justification one gap takes (layout review 3)
GRID_KINDS = ('write_sentence', 'reorder', 'read_answer')      # items whose answers are rows of boxes


def full_width(x, items, pl):
    """An item set across the full width (not one of a two-item row)."""
    n = int(x[1:].split('-')[0])
    order = list(items)
    prev = order[order.index(x) - 1] if order.index(x) else None
    if pl.get(f'repair-{x}') == 1 or (prev and pl.get(f'repair-{prev}') == 1):
        return False              # paired again by the planner (layout review 4, B1)
    return item_is_wide(items[x], n) or bool(pl.get(f'solo-{x}'))


def paired_items(n, items, here):
    """Items laid out inside a two-item row on this page (row ids r{n}-{first item})."""
    order = list(items)          # content order
    out = set()
    for r in here:
        if r.startswith(f'r{n}-'):
            a = 'x' + r[1:]
            if a in order:
                out.add(a)
                k = order.index(a)
                if k + 1 < len(order):
                    out.add(order[k + 1])
    return out


def plan_unit(n, pages, plan, notes):
    """Changes for the pages of unit n that end more than FILL_MM short; returns True if the plan
    changed. Nothing ever moves a block out of its content order. For each short page, in order:
      1. a two-item row pushed to the next page: its items go full width, one under the other;
      2. a full-width item pushed whole: it may break between its sub-items (match rows, rows of
         picture cards);
      3. the 课文 picture pushed (or holding the whole text back): it moves down the text, to after
         the last turn that fits, so the text fills the page and the picture heads the next; the
         culture or activity picture likewise moves below the box's first text;
      4. a card row pushed: the block's cards take their own tallest height; then the 认一认 panel
         (or the radical corner) moves up into the space before that card;
      5. a writing grid (up to 4 rows) or drawing box (up to 60 mm) that ends on the short page grows
         into the space: more room to write, planned matter, never bare paper;
      6. vertical justification: up to 20 mm more space after each block and 10 mm after each row or
         card that ends on the page;
      7. the unit's last page: the 拓展写作 grid grows until the page is full.
    A structural change (1-4) ends the pass for the unit, since every later page moves; 5-7 only
    fill their own page, so the pass goes on to the next short page."""
    items = _items(n)
    row_mm = S('box') + 0.27
    changed = False
    tries = G.setdefault('OPTRY', {})
    # 0. the opener page (layout review 2): when the review runs over to the next page, or the block after it
    #    is pushed and leaves the opener page short, the opener picture is cut by up to 32 mm (Book 1) / 20 mm
    #    (Book 4), its top and bottom cropped equally. Kept only if the review (or the pushed block) then
    #    starts and ends on the opener page; otherwise taken back (-1: tried).
    if len(pages) > 1:
        here, there = set(pages[0]['ids']), set(pages[1]['ids'])
        if n in tries:
            blk, whole = tries.pop(n)
            # round 10: a review that is still a line or two too long tries once more with a lower picture
            if whole and S('ruby') and plan.get(f'opart-{n}') == 38 and blk in here and blk in there:
                plan[f'opart-{n}'] = 49
                tries[n] = (blk, whole)
                return _structural(plan, here, [i for f in pages for i in f['ids']], n)
            if whole and S('ruby') and plan.get(f'opart-{n}') == 49 and blk in here and blk in there:
                plan[f'opart-{n}'] = 56
                tries[n] = (blk, whole)
                return _structural(plan, here, [i for f in pages for i in f['ids']], n)
            # run 6 (B1 U5): a review that still runs over keeps the cut when the opener page now ends within
            # the 30 mm rule (more of the review's prompt rows came up)
            if not (blk in here and (blk not in there or not whole or pages[0]['gap'] <= FILL_MM - 4)):
                plan[f'opart-{n}'] = -1
                return _structural(plan, here, [i for f in pages for i in f['ids']], n)
        elif not plan.get(f'opart-{n}'):
            split = f'b{n}-review' in here and f'b{n}-review' in there
            pushed = next((x for x in pages[1]['chain'] if x.startswith(f'b{n}-') and x not in here), None)
            if split or (pages[0]['gap'] > PLAN_MM and pushed):
                plan[f'opart-{n}'] = 38 if S('ruby') else 20
                tries[n] = (f'b{n}-review', True) if split else (pushed, False)
                return _structural(plan, here, [i for f in pages for i in f['ids']], n)
        # round 10: a review that runs over whatever the picture does (the sight row takes a row or two): 诵读 follows
        # its last lines on that page instead of opening a page of its own, which left them alone on a page
        if (f'b{n}-review' in here and f'b{n}-review' in there and plan.get(f'opart-{n}')
                and not plan.get(f'recflow-{n}')):
            plan[f'recflow-{n}'] = 1
            return _structural(plan, here, [i for f in pages for i in f['ids']], n)
    # an inset set one size up on the last pass (step 5): kept only if everything that ended on its page
    # still ends there; otherwise taken back (-1: tried)
    bt = G.setdefault('BIGTRY', {})
    if n in bt:
        pid, before = bt.pop(n)
        k = next((k for k, f in enumerate(pages) if 'f-' + pid in f['ids']), None)
        ok = k is not None and all(x in pages[k]['ids'] and (k + 1 == len(pages) or x not in pages[k + 1]['ids'])
                                   for x in before)
        if not ok:
            plan['big-' + pid] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    # a picture-card strip set smaller on the last pass (layout review 4, B2): kept only if the item it made
    # room for now ends on the strip's page; otherwise taken back (-1: tried), and the page is left for John
    # two items paired again on the last pass (layout review 4, B1): kept only if the item that was pushed now
    # ends on their page; otherwise they go back one under the other (-1: tried)
    rp = G.setdefault('RPTRY', {})
    if n in rp:
        a, want = rp.pop(n)
        k = max((k for k, f in enumerate(pages) if a in f['ids']), default=None)
        if k is None or want not in pages[k]['ids'] or (k + 1 < len(pages) and want in pages[k + 1]['ids']):
            plan['repair-' + a] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    # run 4: an item set with its picture above its body again (noside), or kept whole (nosplit), on the last
    # pass: kept only if what it was for happened, otherwise taken back (-1: tried)
    ns = G.setdefault('NSTRY', {})
    if n in ns:
        x, before = ns.pop(n)
        k = max((k for k, f in enumerate(pages) if x in f['ids']), default=None)
        # run 6: and only if the page then ends less than 60 mm short; a picture above its body leaves blank
        # beside it (L2), not worth it on a page that stays a third empty
        if (k is None or not all(y in pages[k]['ids'] and (k + 1 == len(pages) or y not in pages[k + 1]['ids']) for y in before)
                or (k + 1 < len(pages) and pages[k]['gap'] > 60)):
            plan['noside-' + x] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    so = G.setdefault('SOTRY', {})
    if n in so:
        x, before = so.pop(n)
        k = max((k for k, f in enumerate(pages) if x in f['ids']), default=None)
        if k is None or not all(y in pages[k]['ids'] and (k + 1 == len(pages) or y not in pages[k + 1]['ids']) for y in before):
            plan['solo-' + x] = 0
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    ws = G.setdefault('WSTRY', {})
    if n in ws:
        x, k0 = ws.pop(n)
        on = [k for k, f in enumerate(pages) if x in f['ids']]
        if on != [k0]:
            plan['wside-' + x] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    sc_ = G.setdefault('SCTRY', {})
    if n in sc_:
        x, k0 = sc_.pop(n)
        if [k for k, f in enumerate(pages) if x in f['ids']] != [k0]:
            plan['wsc-' + x] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    nw = G.setdefault('NWTRY', {})
    if n in nw:
        x = nw.pop(n)
        if sum(1 for f in pages if x in f['ids']) != 1:
            plan['nosplit-' + x] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    bt2 = G.setdefault('BIGTRY2', {})
    if n in bt2:
        pid, before, nxt0 = bt2.pop(n)
        q = min((q for q, f in enumerate(pages) if any(x in f['ids'] for x in nxt0)), default=None)
        if not q or not all(x in pages[q - 1]['ids'] and x not in pages[q]['ids'] for x in before):
            plan['big-' + pid] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    wt = G.setdefault('WTRY', {})
    if n in wt:
        pid = wt.pop(n)
        k = next((k for k, f in enumerate(pages) if 'f-' + pid in f['ids']), None)
        if k is None or f'w{n}' not in pages[k]['ids']:
            plan['big-' + pid] = 1          # the task did not come up: the inset is set one size up again
            plan[f'wfit-{n}'] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    pt = G.setdefault('PCTRY', {})
    if n in pt:
        sid, want = pt.pop(n)
        k = max((k for k, f in enumerate(pages) if sid in f['ids']), default=None)
        if k is None or want not in pages[k]['ids'] or (k + 1 < len(pages) and want in pages[k + 1]['ids']):
            plan['pcs-' + sid] = -1
            return _structural(plan, [i for f in pages for i in f['ids']], (), n)
    # run 6 (B4 p101, L12): a card at its own height (CARD_OWN: its text flows through the columns and is
    # still taller than its block's one height) makes the other cards of its block on its page as tall,
    # so the rows of a card page stay equal; taken back if the card then moves to another page
    own = {f'cr{n}-{c}': v for (m, c), v in G.get('CARD_OWN', {}).items() if m == n}
    for cid, v in own.items():
        k = next((k for k, f in enumerate(pages) if cid in f['ids']), None)
        mates = plan.get(f'cardeq-{cid}')
        if mates == -1 or k is None:
            continue
        if isinstance(mates, list) and mates:
            if all(x in pages[k]['ids'] for x in mates):
                continue
            # the page changed under it: the old mates go back to the block's height, and the cards now on
            # the card's page are tried (three tries in all), else nothing is kept
            for x in mates:
                plan.pop('ch-' + x, None)
            tries_ = plan.get(f'cardeqn-{cid}', 1)
            if tries_ >= 3:
                plan[f'cardeq-{cid}'] = -1
                return _structural(plan, [i for f in pages for i in f['ids']], (), n)
            plan[f'cardeqn-{cid}'] = tries_ + 1
        blk = cid.split('-', 1)[1]
        bt = next((b['type'] for u in G['BD']['units'] if u['unit_number'] == n for b in u['blocks']
                   if b['type'] in ('characters_core', 'extension') and any(c['character'] == blk for c in b.get('cards') or [])), None)
        same = {f'cr{n}-' + c['character'] for u in G['BD']['units'] if u['unit_number'] == n for b in u['blocks']
                if b['type'] == bt for c in b.get('cards') or []}
        mates = sorted(x for x in pages[k]['ids'] if x in same and x != cid)
        if (len(mates) + 1) * (v + ROW_GAP) > TEXT_H - 12:
            mates = []          # the page cannot hold that many cards at this height: not now
        was = plan.get(f'cardeq-{cid}')
        plan[f'cardeq-{cid}'] = mates
        for x in mates:
            plan['ch-' + x] = v
        if mates or was:
            return _structural(plan, [i for f in pages[k:] for i in f['ids']], (), n)
    # round 10 (B1 U7 item 6): an item with a wide picture that runs over by a few lines prints the picture smaller
    # and stays on its page; kept only if it then does
    for k, f in enumerate(pages[:-1]):
        for x in sorted(set(f['ids']) & set(pages[k + 1]['ids']) & set(items), key=_nat):
            wp = [p for p in ex_pics(items[x], n) if G['IMAGES'][p]['placement'] == 'wide']
            if len(wp) != 1 or plan.get('wsc-' + x) is not None or plan.get('wside-' + x) == 1 or not has_png(wp[0]):
                continue
            ph_ = trimmed(wp[0], W('full') - hang())[0]
            sc = math.floor((1 - (pages[k + 1]['span'][x] + 6 - f['gap']) / ph_) * 100) / 100
            if .55 <= sc < 1:
                plan['wsc-' + x] = sc
                G.setdefault('SCTRY', {})[n] = (x, k)
                return _structural(plan, f['ids'], [i for g in pages[k:] for i in g['ids']], n)
    for k, f in enumerate(pages):
        last = k == len(pages) - 1
        if f['gap'] <= PLAN_MM:
            continue
        here = set(f['ids'])
        if last:
            # 7. the unit-end grid (layout review 3, A1): its total rows are capped (Book 1 10, Book 4 14)
            #    wherever they lie, and rows are added only on this page, the one where the task with its
            #    first rows (one keep unit) ends, and only as many as fit: growth never starts a page
            if f'w{n}' in here:
                lo, cap = wgrid()
                cur = plan.get(f'u{n}-wrows') or lo
                if k and f'w{n}' in pages[k - 1]['ids'] and cur > lo:
                    # rows added earlier now run over onto a page of their own: take them back
                    plan[f'u{n}-wrows'] = lo
                    changed = True
                    continue
                add = min(int((f['gap'] - 8) // row_mm), cap - cur)
                if add > 0:
                    plan[f'u{n}-wrows'] = cur + add
                    changed = True
                    continue
            notes[(n, k)] = 'last page'
            continue
        nxt = pages[k + 1]
        there = set(nxt['ids'])
        later = [i for g in pages[k:] for i in g['ids']]
        top = list(nxt['chain'])
        # a block pushed whole: what holds it back is its first row, item or card
        for blk in [x for x in top if x.startswith(f'b{n}-') and x not in here]:
            firsts = sorted((x for x in there if re.match(rf'^(r{n}-|x{n}-|cr{n}-|tp{n}$)', x)), key=_nat)
            if firsts and not any(re.match(rf'^(r{n}-|x{n}-|cr{n}-)', x) for x in top):
                rows = [x for x in firsts if x.startswith(f'r{n}-')]
                top += rows[:1] or firsts[:1]
        row = next((x for x in top if x.startswith(f'r{n}-')), None)
        if row and plan.get('repair-x' + row[1:]) == 1:
            # a row paired again (layout review 4, B1) that is now pushed itself: back to one under the other
            plan['repair-x' + row[1:]] = -1
            return _structural(plan, here, later, n)
        if row and not plan.get('solo-x' + row[1:]):
            plan['solo-x' + row[1:]] = 1
            return _structural(plan, here, later, n)
        item = next((x for x in top if x.startswith(f'x{n}-')), None)
        if not item and row:
            item = 'x' + row[1:]
        if item and item in items and item not in here:
            i = items[item]
            nsub = max(n_parts(i),
                       math.ceil(len(i.get('options') or []) / 6) if i.get('kind') == 'listen_point' else 0)
            # run 6: a wide picture above a picture-beside-body row: two parts (the item breaks between them)
            if (plan.get('noside-' + item) != 1 and any(G['IMAGES'][p]['placement'] == 'wide' for p in ex_pics(i, n))
                    and any(G['IMAGES'][p]['placement'] in ('scene', 'inset') for p in ex_pics(i, n))):
                nsub = max(nsub, 2)
            if i.get('kind') == 'match':
                nsub = 0            # a 连一连 never splits (L3)
                # layout review 3 (B4 p77): a full-width 连一连 that does not fit tries half width beside the
                # item before it, in reading order, before it is pushed
                order = list(items)
                prev = order[order.index(item) - 1] if order.index(item) else None
                if (prev and prev in here and prev not in there and full_width(item, items, plan) and match_geom(i)
                        and not item_is_wide(items[prev], n) and not plan.get('pair-' + prev)
                        and not any(x.startswith(f'r{n}-') and x == 'r' + prev[1:] for x in here)):
                    plan['pair-' + prev] = 1
                    return _structural(plan, here, later, n)
            if i.get('kind') == 'ask_answer' and (item_space(i, n)[0] or nsub <= 3):
                nsub = 0            # round 10: the box, table or outline stays with the questions it belongs to
            if i.get('kind') == 'speak':
                nsub = 0            # run 4: a speaking model is one framed box, which never breaks (L4)
            if nsub >= 2 and not plan.get('split-' + item):
                plan['split-' + item] = 1
                return _structural(plan, here, later, n)
            # a drawing item cannot break: its drawing box may shrink from 45 to 35 mm when that keeps
            # the item on the page (layout review 2)
            if i.get('kind') == 'draw_label' and not ex_pics(i, n) and not plan.get('grow-' + item) and mh(item) and mh(item) - 10 <= f['gap'] - 3:
                plan['grow-' + item] = -10
                return _structural(plan, here, later, n)
            # layout review 4 (B1 p28): before an item that cannot break is pushed, two narrow items above it
            # on this page that stand one under the other (set apart by an earlier pass) share a row again
            order = list(items)
            kk = order.index(item)
            for a, b2 in reversed(list(zip(order[:kk], order[1:kk]))):
                if (a in here and b2 in here and a not in there and b2 not in there
                        and plan.get('solo-' + a) == 1 and plan.get('repair-' + a) is None
                        and not item_is_wide(items[a], n) and not item_is_wide(items[b2], n)
                        and not any(x == 'r' + a[1:] or x == 'r' + b2[1:] for x in here)
                        and (order.index(a) == 0 or 'r' + order[order.index(a) - 1][1:] not in here)
                        and mh(a) and mh(b2) and abs(mh(a) - mh(b2)) <= 30):
                    plan['repair-' + a] = 1
                    G.setdefault('RPTRY', {})[n] = (a, item)
                    return _structural(plan, here, later, n)
            # run 6 (B1 p80): an item whose one wide picture stands above short sub-items sets the picture at
            # two-thirds of the measure beside them; kept only if the item then comes up onto this page
            wp = [p for p in ex_pics(i, n) if G['IMAGES'][p]['placement'] == 'wide']
            stems_ = [x for x in as_list(i.get('stem_zh')) if isinstance(x, str)]
            qs_ = [x for x in as_list(i.get('questions_zh')) if isinstance(x, str)]
            wsf = G.setdefault('WSFAIL', {})
            if (len(wp) == 1 and len(ex_pics(i, n)) == 1
                    and (plan.get('wside-' + item) is None
                         or (plan.get('wside-' + item) == -1 and f['gap'] > wsf.get(item, 1e9) + 3))
                    and full_width(item, items, plan) and len(stems_) <= 6 and len(qs_) <= 2
                    and not i.get('questions_en') and not card_strip_ids(n, i)
                    and ((i.get('kind') in ('choose', 'fill_blank', 'true_false', 'listen_point', 'listen_answer')
                          and (stems_ or i.get('kind') in ('listen_point', 'listen_answer'))
                          and max([hanlen(x) for x in stems_ + qs_] + [0]) <= 12
                          and sum(hanlen(o) for o in i.get('options') or []) <= 10)
                         or reorder_tiles_only(i))):
                plan['wside-' + item] = 1
                G.setdefault('WSTRY', {})[n] = (item, k)
                wsf[item] = f['gap']        # tried with this much space: tried again only with more (run 6)
                return _structural(plan, here, later, n)
            # round 10 (B1 U4 item 9): ... or prints it at down to 65 % of its size above them, when that is enough
            ih_ = nxt.get('span', {}).get(item)
            if (len(wp) == 1 and plan.get('wsc-' + item) is None and full_width(item, items, plan) and ih_
                    and not any(item in g['ids'] for g in pages[k + 2:]) and plan.get('wside-' + item) != 1):
                ph_ = trimmed(wp[0], W('full') - hang())[0] if has_png(wp[0]) else 76
                free = f['gap'] + sum(plan.get('vj-' + x, 0) for x in here if x not in there)
                sc = math.floor((1 - (ih_ + 8 - free) / ph_) * 100) / 100
                if .65 <= sc < 1:
                    plan['wsc-' + item] = sc
                    G.setdefault('SCTRY', {})[n] = (item, k)
                    return _structural(plan, here, later, n)
            # layout review 4 (B2, B1 pp. 74, 90, 123): ... and a picture-card strip on this page is set
            # smaller (26 mm down to an 18 mm floor, rows rebalanced), by just enough to bring the item up
            ih = nxt.get('span', {}).get(item)
            if ih and not any(item in g['ids'] for g in pages[k + 2:]):
                free = f['gap'] + sum(plan.get('vj-' + x, 0) for x in here if x not in there)
                need = ih + 6 - free
                for x in [x for x in sorted(here, key=_nat, reverse=True) if x in items and x not in there]:
                    ids_ = card_strip_ids(n, items[x]) if items[x].get('kind') == 'listen_point' else None
                    if not ids_ or plan.get('pcs-' + x) is not None or need <= 0:
                        continue
                    h0, opts_ = strip_options(len(ids_))
                    best = None
                    for r, per, g, smax in opts_:
                        sz = min(smax, math.floor(((h0 - need) / r - g) * 2) / 2)
                        if sz >= CARD_FLOOR and (best is None or sz > best[0]):
                            best = (sz, r, g)
                    if best and best[0] < CARD_MM:
                        plan['pcs-' + x] = [best[0], best[1], best[2]]
                        G.setdefault('PCTRY', {})[n] = (x, item)
                        return _structural(plan, here, later, n)
                    break
        turns = sorted((x for x in here if x.startswith(f't{n}-')), key=_nat)
        cur = plan.get(f'tpic-{n}', 0)
        nturns = len([x for x in here | there if x.startswith(f't{n}-')])
        kk = 0
        if f'tp{n}' in top and turns:
            kk = max(int(turns[-1].split('-')[1]) + 1, cur + 1)
        elif f'b{n}-text' in top and f'b{n}-text' not in here and not cur:
            kk = 2
        if kk and kk <= max(nturns, 2) and kk > cur:
            plan[f'tpic-{n}'] = kk
            return _structural(plan, here, later, n)
        # the 拓展阅读 picture pushed with its sub-head: the reading opens with its first paragraph and the
        # picture floats beside the second (layout review 2)
        if f'er{n}' in top and f'er{n}' not in here and not plan.get(f'rpic-{n}'):
            plan[f'rpic-{n}'] = 1
            return _structural(plan, here, later, n)
        # the 拓展写作 task (its keep unit) pushed to the unit's last page (layout review 4): an inset on this
        # page that an earlier pass set one size up goes back to its own size, when that brings the task up
        # (tried once, and set one size up again if the task still does not come up); then the extension
        # cards take their own tallest height
        if f'w{n}' in top and f'w{n}' not in here:
            big = [x[2:] for x in sorted(here) if x.startswith('f-') and plan.get('big-' + x[2:]) == 1]
            if big and plan.get(f'wfit-{n}') is None:
                plan[f'wfit-{n}'] = big[-1]
                plan['big-' + big[-1]] = -2
                G.setdefault('WTRY', {})[n] = big[-1]
                return _structural(plan, here, later, n)
            if (not plan.get(f'cardfit-{n}-extension') and (n, 'extension') in G['CARD_NEEDB']
                    and G['CARD_NEEDB'][(n, 'extension')] < G['CARD_HB'].get((n, 'extension'), 0) - 1):
                plan[f'cardfit-{n}-extension'] = 1
                return _structural(plan, here, later, n)
        for bt, lev in (('culture', 'cpic'), ('activity', 'apic')):
            if f'b{n}-{bt}' in top and f'b{n}-{bt}' not in here and not plan.get(f'{lev}-{n}'):
                key = ('cul' if bt == 'culture' else 'act') + str(n)
                if bxc(key) == 'bx-break':
                    plan[f'{lev}-{n}'] = 1
                    return _structural(plan, here, later, n)
        card = next((x for x in top if x.startswith(f'cr{n}-')), None)
        if card:
            ch = card.split('-', 1)[1]
            bt = next((t for t in ('characters_core', 'extension') if f'b{n}-{t}' in there), None)
            if bt:
                if not plan.get(f'cardfit-{n}-{bt}') and G['CARD_NEEDB'].get((n, bt), 0) < G['CARD_HB'].get((n, bt), 0) - 1:
                    plan[f'cardfit-{n}-{bt}'] = 1
                    return _structural(plan, here, later, n)
                xid = f'rg{n}' if bt == 'characters_core' else f'rc{n}'
                # a panel moved up before this very card, which now no longer fits after it: the panel goes
                # back after the last card ('-': tried), since the card alone would fit (layout review 2)
                if (plan.get(f'move-{n}-{bt}') == ch and xid in here and mh(f'panel-{xid}')
                        and f['gap'] + mh(f'panel-{xid}') >= card_base(n, card, plan) + ROW_GAP + 2):
                    plan[f'move-{n}-{bt}'] = '-'
                    return _structural(plan, here, later, n)
                if not plan.get(f'move-{n}-{bt}') and mh(f'panel-{xid}') and mh(f'panel-{xid}') < f['gap'] - 4:
                    plan[f'move-{n}-{bt}'] = ch
                    return _structural(plan, here, later, n)
        gap = f['gap']
        # a page that would end more than 40 mm short with a two-item row on it: the two items go one under the other,
        # full width; kept only if everything that ended on the page still does
        if gap > 40:
            for a in [x for x in sorted(paired_items(n, items, here), key=_nat) if f'r{n}-' + x.split('-')[1] in here]:
                b2 = list(items)[list(items).index(a) + 1]
                if a not in there and b2 not in there and plan.get('solo-' + a) is None and min(mh(a) or 99, mh(b2) or 99) <= gap + 10:
                    plan['solo-' + a] = 1
                    G.setdefault('SOTRY', {})[n] = (a, sorted(y for y in here if y not in there and not y.startswith('r')))
                    return _structural(plan, here, later, n)
        # 5. levers before any justification (layout review 3, B2): planned matter grows into the space, on
        #    this page only, from the last item up: writing grids by whole rows (a paragraph grid up to 4 rows
        #    more; an answer grid one row more for every sentence), drawing boxes up to 60 mm more
        for x in [x for x in sorted(here, key=_nat, reverse=True) if x in items and x not in there]:
            if gap - 8 < row_mm:
                break
            if plan.get('nogrow-' + x):          # by eye (plan_seeds.json)
                continue
            if gap >= 46 and items[x].get('kind') == 'listen_point' and plan.get('pc2-' + x) is None and 7 <= len(card_strip_ids(n, items[x]) or []) <= 8:
                plan['pc2-' + x] = 1          # round 10: its picture cards in two rows at full size
                gap -= 43
                changed = True
                continue
            kind = items[x].get('kind')
            if item_space(items[x], n)[0] == 'box' and plan.get('sbox-' + x, 0) < 12 and gap - 8 >= 3:
                add = min(12 - plan.get('sbox-' + x, 0), int(gap - 8))       # round 10: a drawing box of SPACES
                plan['sbox-' + x] = plan.get('sbox-' + x, 0) + add
                gap -= add
                changed = True
                continue
            have = plan.get('grow-' + x, 0)
            if kind == 'draw_label' and have < 40 and not ex_pics(items[x], n):
                add = min(40 - have, int(gap - 8))
                if add >= 3:
                    plan['grow-' + x] = have + add
                    gap -= add
                    changed = True
            elif kind == 'write_paragraph' and have < 4:
                add = min(4 - have, int((gap - 8) // row_mm))
                if add > 0:
                    plan['grow-' + x] = have + add
                    gap -= add * row_mm
                    changed = True
            elif kind in GRID_KINDS and not (G['BOOK'] == 1) and have < (2 if gap >= 45 else 1) and full_width(x, items, plan) and (
                    len(as_list(items[x].get('questions_zh') if kind == 'read_answer' else items[x].get('stem_zh')))
                    * row_mm <= gap - 8) and len(as_list(items[x].get('questions_zh') if kind == 'read_answer' else items[x].get('stem_zh'))):
                nsub = len(as_list(items[x].get('questions_zh') if kind == 'read_answer' else items[x].get('stem_zh')))
                plan['grow-' + x] = have + 1
                gap -= nsub * row_mm
                changed = True
            elif (plan.get('growl-' + x) is None and full_width(x, items, plan) and not (kind in GRID_KINDS and have >= 1)
                  and not (G['BOOK'] == 1 and kind in ('write_sentence', 'reorder', 'read_answer'))):
                # run 6 (B4 pp. 15, 16, 143, 146): a row (or ruled line) more for every sub-item does not fit, so
                # only the last sub-items of the item get one, as many as fit, from the last up
                it = items[x]
                qz, qe = as_list(it.get('questions_zh')), as_list(it.get('questions_en'))
                if kind in ('read_answer', 'listen_answer'):
                    open_ = kind == 'read_answer' or not it.get('options')
                    nsub = (len(qz) + len(qe)) if open_ else 0
                    unit = row_mm if (qz and it.get('answer_lang') != 'en') else 7.0
                elif kind in ('write_sentence', 'reorder'):
                    nsub = len(as_list(it.get('stem_zh')))
                    unit = 7.0 if it.get('answer_lang') == 'en' else row_mm
                else:
                    nsub = 0
                m = min(nsub, int((gap - 8) // (unit if nsub else 1)))
                if nsub >= 2 and m >= 1:
                    plan['growl-' + x] = m
                    gap -= m * unit
                    changed = True
        if gap <= PLAN_MM:
            continue
        #    then an inset picture wholly on this page (culture, activity, 拓展阅读) one size up, to the book's
        #    scene size (same 4:3): about 23 mm taller and the text beside it a little longer. Tried, and taken
        #    back on the next pass if anything that ended on this page no longer does.
        if gap >= BIG_MIN:
            ins = [x for x in sorted(here) if x.startswith('f-') and x not in there and plan.get('big-' + x[2:]) is None
                   and G['IMAGES'].get(x[2:], {}).get('placement') == 'inset'
                   and G['IMAGES'][x[2:]]['block'] in ('culture', 'activity', 'extension')
                   and G['IMAGES'][x[2:]]['unit'] == n]
            if ins:
                pid = ins[-1][2:]
                plan['big-' + pid] = 1
                G.setdefault('BIGTRY', {})[n] = (pid, sorted(x for x in here if x not in there))
                return _structural(plan, here, later, n)
            # run 4: an item on this page whose scene or inset picture stands beside its body goes back to the
            # picture above the body (taller), when a block is pushed from this page; kept only if everything that
            # ended on this page still ends here
            sides = [x for x in sorted(here, key=_nat) if x in items and x not in there and plan.get('noside-' + x) is None
                     and full_width(x, items, plan)
                     and any(G['IMAGES'][p]['placement'] in ('scene', 'inset') for p in ex_pics(items[x], n))]
            if sides and not last:
                x = sides[-1]
                plan['noside-' + x] = 1
                G.setdefault('NSTRY', {})[n] = (x, sorted(y for y in here if y not in there))
                return _structural(plan, here, later, n)
            # run 4 (B1 p59): the page opens with the rest of an item split at the foot of the page before, and a
            # block after it is pushed: the item is kept whole on this page when its first part fits the space here
            # and the page before has a drawing box or paragraph grid that can grow into the space it leaves
            if k and not last:
                prevp = pages[k - 1]
                cont = [x for x in pages[k]['chain'] if x in items and x in prevp['ids'] and plan.get('nosplit-' + x) is None]
                grow = [y for y in prevp['ids'] if y in items and y not in here and
                        ((items[y].get('kind') == 'draw_label' and not ex_pics(items[y], n) and plan.get('grow-' + y, 0) < 40) or
                         (items[y].get('kind') == 'write_paragraph' and plan.get('grow-' + y, 0) < 4))]
                if cont and grow and prevp['span'].get(cont[0], 999) <= f['gap'] - 6:
                    plan['nosplit-' + cont[0]] = 1
                    G.setdefault('NWTRY', {})[n] = cont[0]
                    return _structural(plan, [i for g in pages[k - 1:] for i in g['ids']], (), n)
            # run 4 (B1 p117): a tinted box that runs over from the page before onto this short page may set its
            # inset there one size up, so more of the box comes over; kept only if everything that ended on this
            # page still ends on the page before the one the pushed matter starts on
            if k and not last:
                prev = pages[k - 1]
                ins = [x for x in sorted(prev['ids']) if x.startswith('f-') and x not in here
                       and plan.get('big-' + x[2:]) is None
                       and G['IMAGES'].get(x[2:], {}).get('placement') == 'inset'
                       and G['IMAGES'][x[2:]]['block'] in ('culture', 'activity', 'extension')
                       and G['IMAGES'][x[2:]]['unit'] == n
                       and f"b{n}-{G['IMAGES'][x[2:]]['block']}" in here]
                if ins:
                    pid = ins[-1][2:]
                    plan['big-' + pid] = 1
                    G.setdefault('BIGTRY2', {})[n] = (pid, sorted(x for x in here if x not in there),
                                                       sorted(x for x in there if x not in here))
                    return _structural(plan, [i for g in pages[k - 1:] for i in g['ids']], (), n)
        # card pages (L12, layout review 2): the cards on the page grow, equally, instead of gaps between them
        cards = [x for x in sorted(here, key=_nat) if x.startswith(f'cr{n}-') and x not in there]
        if cards:
            lim = {1: 82, 2: 82, 3: 75, 4: 75}[G['BOOK']]
            room = [min(11 - plan.get('cg-' + x, 0), lim - card_base(n, x, plan) - plan.get('cg-' + x, 0)) for x in cards]
            each = min([(gap - 10) / len(cards)] + room)
            if each >= 1:
                for x in cards:
                    plan['cg-' + x] = round(plan.get('cg-' + x, 0) + each, 1)
                gap -= each * len(cards)
                changed = True
                if gap <= PLAN_MM:
                    continue

        # 6. vertical justification (layout review 3, B2): what the levers leave is spread over every block,
        #    row and item gap that ends on this page, at most VJ_CAP mm a gap (Book 1 8, Book 4 6), so no
        #    single gap reads as a hole; anything left stays at the foot and fill_report() names the page.
        #    Never after the element that ends the page (space there fills nothing), and never after an item
        #    inside a two-item row (its row carries the space).
        cap = VJ_CAP[G['BOOK']]
        inrow = paired_items(n, items, here)
        cand = [x for x in sorted(here, key=_nat) if x not in there and x not in f.get('lastids', [])
                and x not in inrow and re.match(rf'^(b{n}-|r{n}-|x{n}-|h{n}-|op{n}$)', x)]
        cand = [x for x in cand if plan.get('vj-' + x, 0) < cap - .5]
        if cand:
            each = (gap - 12) / len(cand)
            if each >= 1:
                for x in cand:
                    plan['vj-' + x] = round(min(cap, plan.get('vj-' + x, 0) + each), 1)
                changed = True
                continue
        notes[(n, k)] = 'pushed: ' + ' > '.join(top[-2:])
    return changed


def _turns(n, pages):
    """[(item, page of the unit)] for each item that runs over to the next page: harmless on facing pages, a turn of
    the leaf when the page is a right-hand one (fill_plan). Round 11: every item, not only one with a text or picture."""
    items, out = _items(n), []
    for k in range(len(pages) - 1):
        for x in set(pages[k]['ids']) & set(pages[k + 1]['ids']) & set(items):
            out.append((x, k))
    return out


def _plan_one(n, max_rounds, seed=None):
    """The planner for one unit, to the end (worker of fill_plan): (n, plan, rounds, settled, its _turns(), its emptiest page foot)."""
    plan, notes = dict(seed or {}), {}
    settled = False
    for rnd in range(1, max_rounds + 1):
        notes.clear()
        pages = _unit_pages(n, dict(plan))
        if not plan_unit(n, pages, plan, notes):
            settled = True
            break
    if not settled:
        pages = _unit_pages(n, dict(plan))
    # round 10: the element that opens a page keeps opening it: the final render breaks the page before it, and the
    # page above prints SPARE_MM deeper than it was planned, so a word more or less does not move the pages. A page
    # that ends inside an item or a box keeps its planned depth (short-N), so it breaks at the same line.
    short = []
    for k in range(1, len(pages)):
        before = {i for f in pages[:k] for i in f['ids']}
        i = next((i for i in pages[k]['chain'] if i not in before and re.match(rf'^(b{n}-|r{n}-|x{n}-|cr{n}-|w{n}$|rg{n}$|rc{n}$|er{n}$)', i)), None)
        if i and plan.get('pb-' + i) == 0:       # by eye: it goes under what stands before it when there is room
            continue
        if i:
            plan['pb-' + i] = 1
        else:
            short.append(k)
    plan[f'short-{n}'], plan[f'np-{n}'] = short, len(pages)
    return n, plan, rnd, settled, _turns(n, pages), max([f['gap'] for f in pages[:-1]] + [0])


def _front_pages():
    import logging
    from weasyprint import HTML
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    r5.CURRENT_UNIT[0] = 0
    style = css() + '\n' + page_css() + '\n' + kai_css()
    return len(HTML(string=f'<html lang="zh-Hans"><head><style>{style}</style></head><body>{kai_wrap(front_matter())[0]}</body></html>',
                    base_url=G['DIR'] + os.sep).render().pages)


def plan_seeds():
    """bookN/plan_seeds.json: choices made by eye for a unit ({"2": {"wsc-x2-14": 0.7}}), which the planner starts from."""
    p = os.path.join(G['DIR'], 'plan_seeds.json')
    if not os.path.exists(p):
        return {}
    with open(p, encoding='utf-8') as f:
        return {k: v for k, v in json.load(f).items() if k.isdigit()}


def plan_unit_of(key):
    """The unit a line of the plan belongs to: pb-x4-2, big-b1_u04_culture, cg-cr4-大, u4-wrows, brk-act4."""
    m = re.search(r'b\d_u(\d+)_', key) or re.match(r'u(\d+)-', key) or re.search(r'-\D*(\d+)', key)
    return int(m.group(1)) if m else None


def fill_plan(max_rounds=60, only=None):
    """Run the planner for every unit, each to its end in its own process (four at a time), and save the plan.
    only (--units with --plan): just those units, nothing saved."""
    import multiprocessing as mp
    units = [u['unit_number'] for u in G['BD']['units'] if not only or u['unit_number'] in only]
    plan = {}
    G['NOPLAN'] = True
    build_html({})                      # measure once in this process; the workers inherit it
    ctx = mp.get_context('fork')
    front, done, given = _front_pages(), {}, set()
    seeds = plan_seeds()
    todo = {n: dict(seeds.get(str(n), {})) for n in units}
    for turn in range(31):     # each round plans one unit again; six rounds left splits in a longer book
        with ctx.Pool(min(4, len(todo), os.cpu_count() or 4)) as pool:
            jobs = [pool.apply_async(_plan_one, (n, max_rounds, sd)) for n, sd in sorted(todo.items(), reverse=True)]
            for j in jobs:
                n, p, rnd, ok, tn, hole = j.get()
                print(f'fill planner: unit {n} {"settled" if ok else "NOT SETTLED (stopped)"} after {rnd} layouts, {p[f"np-{n}"]} pages', flush=True)
                done[n] = (p, tn, hole)
        # an item whose text would stand on a right-hand page and its questions overleaf is kept whole, and its unit
        # planned again (a unit that changes its length turns the pages after it over, so look again)
        todo, pg = {}, front
        for n in sorted(done):
            p, tn, _ = done[n]
            keep_ = [x for x, k in tn if (pg + 1 + k) % 2 == 1 and x not in given]
            # --save-units of the first units: they start the book, so their pages are known and the same pass applies
            lead = G.get('SAVE_UNITS') and sorted(done) == list(range(1, len(done) + 1))
            if keep_ and (not only or lead) and turn < 30:
                given.update(keep_)
                pins = {k: 1 for k in p if k.startswith('pin-')} | {'pin-' + x: 1 for x in keep_}
                todo[n] = dict(seeds.get(str(n), {})) | pins | {'nosplit-' + k[4:]: 1 for k in pins}
                print(f'fill planner: unit {n} again: ' + ', '.join(keep_) + ' kept whole (its questions would be overleaf)', flush=True)
                break
            pg += p[f'np-{n}']
        if not todo:
            break
    for p, _, _ in done.values():
        plan.update(p)
    G['NOPLAN'] = False
    G['UNIT_ONLY'] = False
    G['ONLY'] = only
    plan = dict(sorted(plan.items()))
    if only and not G.get('SAVE_UNITS'):
        return plan
    if only:                            # --save-units: the other units keep their lines of the saved plan
        plan = dict(sorted(({k: v for k, v in load_plan().items() if plan_unit_of(k) not in only}
                            | {k: v for k, v in plan.items() if plan_unit_of(k) in only}).items()))
    with open(plan_path(), 'w', encoding='utf-8') as f:
        json.dump(plan, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    return plan


HEADING_CLASSES = {'bh', 'act-band', 'sub-h', 'subh', 'after-h', 'fm-h', 'apx-h'}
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
    - character cards taller than the book's limit;
    - inline answer boxes (L21, layout review 2): every box of a fill-in blank lies inside its own wrapper
      and starts at or after the right edge of the text before it on its line."""
    mm = 96 / 25.4                     # CSS px per mm
    first, page_els = {}, []
    stranded, overflow, side, tall, clash = [], [], [], [], []
    blanks, blanks_bad = [0], []
    step_pg, min_pg = {}, {}           # activity id -> pages holding its steps / its check line

    def leaves(b, out):
        # the boxes of a line in reading order; an answer box wrapper is one leaf
        if 'bl-box' in _cls(b):
            out.append(('blank', b))
            return out
        if type(b).__name__ == 'TextBox' and b.text.strip('\u200b \u00a0'):
            out.append(('text', b))
        for c in getattr(b, 'children', []) or []:
            leaves(c, out)
        return out
    card_h = []
    limit = CARD_LIMIT[G['BOOK']]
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
            act = next((a[0].get('id') for a in anc if a[0] is not None and 'activity' in a[1]), None)
            if act and el is not None:
                if 'minimum' in cls:
                    min_pg.setdefault(act, set()).add(pg)
                elif el.tag == 'li' and any('steps' in a[1] for a in anc):
                    step_pg.setdefault(act, set()).add(pg)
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
            if name == 'LineBox' and not any('bl-box' in a[1] for a in anc):
                prev_r = None
                for kind, b in leaves(box, []):
                    if kind == 'text':
                        # a ruby word's pinyin row overhangs; only the base text counts
                        if 'rt' not in _cls(b):
                            prev_r = b.position_x + b.width
                        continue
                    blanks[0] += 1
                    x0 = b.position_x
                    inner = [c for c in getattr(b, 'descendants', lambda: [])() if 'tz-in' in _cls(c) and type(c).__name__ == 'InlineBlockBox']
                    bad = any(c.position_x < x0 - 0.2 * mm for c in inner) or (prev_r is not None and x0 < prev_r - 0.2 * mm)
                    if bad:
                        blanks_bad.append((pg, _text(box, 16)))
                    prev_r = b.position_x + b.margin_width()
            # run 4: pictures, and the text lines outside them, for the overlap check
            if el is not None and el.tag == 'figure' and name in ('BlockBox', 'InlineBlockBox') and box.height:
                figs.append((box.position_x + box.margin_left, box.position_y + box.margin_top,
                             box.position_x + box.margin_left + box.border_width(),
                             box.position_y + box.margin_top + box.border_height()))
            if name == 'LineBox' and not any(a[0] is not None and a[0].tag == 'figure' for a in anc):
                def _txt(b, out):
                    # the line's own text, not what an inline-block in it holds (a strip of picture cards)
                    for c in getattr(b, 'children', []) or []:
                        if type(c).__name__ == 'TextBox' and c.text.strip('\u200b \u00a0') and c.width:
                            out.append(c)
                        elif type(c).__name__ not in ('InlineBlockBox', 'InlineReplacedBox', 'BlockReplacedBox'):
                            _txt(c, out)
                    return out
                kids = _txt(box, [])
                if kids:
                    lines.append((min(c.position_x for c in kids), box.position_y,
                                  max(c.position_x + c.margin_width() for c in kids), box.position_y + box.height, box))
            if name in ('LineBox', 'BlockReplacedBox', 'InlineReplacedBox') and pg > 1:
                y2 = box.position_y + box.height
                if y2 > bottom + 1.5 * mm:
                    overflow.append((pg, name, round((y2 - bottom) / mm, 1)))
            for ch in getattr(box, 'children', []) or []:
                walk(ch, anc + [(el, cls, box)])
        figs, lines = [], []
        walk(pb, [])
        page_els.append(els)
        for fx0, fy0, fx1, fy1 in figs:
            for lx0, ly0, lx1, ly1, lb in lines:
                if min(fx1, lx1) - max(fx0, lx0) > 0.8 * mm and min(fy1, ly1) - max(fy0, ly0) > 0.8 * mm:
                    clash.append((pg, _text(lb, 16)))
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
    return dict(u1=starts[0] if units else None, counts=counts, starts={n: first.get(f'u{n}') for n in units},
                back=first.get('back'), stranded=out, overflow=sorted(set(overflow))[:20], side=side[:40],
                tall=tall, card_max=max((c[1] for c in card_h), default=0), limit=limit,
                blanks=blanks[0], blanks_bad=blanks_bad, clash=clash,
                lone_check=sorted(min(v) for k, v in min_pg.items() if not v & step_pg.get(k, set())),
                short_split=short_split(page_facts(doc)))


def short_split(facts):
    """Exercises under half a page that still stand on two pages."""
    on = {}
    for q, f in enumerate(facts, 1):
        for i, mm_ in f['span'].items():
            if re.match(r'^x\d+-\d+$', i):
                on.setdefault(i, []).append((q, mm_))
    return [(v[0][0], i) for i, v in sorted(on.items(), key=lambda kv: _nat(kv[0]))
            if len(v) > 1 and sum(m for _, m in v) < SHORT_EX]


def leaf_turns(facts):
    """Round 11: what runs from the front of a leaf (an odd page) to its back (the even page behind it): exercises,
    拓展阅读 and 拓展写作, which must not, and the running blocks (text, culture, lists), which may.
    An even page and the odd one after it are an open spread, so nothing is lost there."""
    bad, runs = [], []
    for q in range(1, len(facts), 2):
        for i in sorted(facts[q - 1]['ids'] & facts[q]['ids'], key=_nat):
            if re.match(r'^(x|er|w)\d', i):
                bad.append((q, i))
            elif re.match(r'^b\d+-(?!exercises|extension|characters_core)', i):
                runs.append((q, i))
    return bad, runs


def fill_report(doc, r):
    """Page fill (L1), measured on every page: the blank depth at the foot of each page, and for every
    body page that ends more than 30 mm short, what the next page starts with."""
    facts = page_facts(doc)
    starts = sorted((v, k) for k, v in r.get('starts', {}).items())
    unit_of, last_of = {}, {}
    for j, (pg, n) in enumerate(starts):
        end = starts[j + 1][0] - 1 if j + 1 < len(starts) else r.get('back', len(facts) + 1) - 1
        for q in range(pg, end + 1):
            unit_of[q] = n
        last_of[n] = end
    gaps = [f['gap'] for q, f in enumerate(facts, 1) if q in unit_of]
    short = []
    for q, f in enumerate(facts, 1):
        if q in unit_of and f['gap'] > FILL_MM:
            n = unit_of[q]
            why = ('last page of the unit, ' + str(round(100 - f['gap'] / TEXT_H * 100)) + ' % full'
                   if q == last_of[n] else 'next page starts: ' + ' > '.join(facts[q]['chain'][-2:]) if q < len(facts) else '')
            short.append(f'p{q} {f["gap"]} mm ({why})')
    print(f'page fill: {len(gaps)} unit pages, mean blank at the foot {sum(gaps) / max(1, len(gaps)):.1f} mm; '
          f'{sum(1 for g in gaps if g > FILL_MM)} end more than {FILL_MM} mm short, {sum(1 for g in gaps if g > 60)} more than 60 mm')
    for x in short:
        print('   ', x)
    # layout review 3 (B2): the white of a page in total, the foot plus the vertical justification of the
    # elements that end on it; a page over FILL_MM in total is named, unit last pages apart
    pl = G.get('PLAN', {})
    tot = []
    for q, f in enumerate(facts, 1):
        if q not in unit_of or q == last_of[unit_of[q]]:
            continue
        nxt = facts[q]['ids'] if q < len(facts) else set()
        vj = sum(pl.get('vj-' + i, 0) for i in f['ids'] if i not in nxt)
        if f['gap'] + vj > FILL_MM:
            tot.append(f'p{q} {round(f["gap"] + vj, 1)} mm (foot {f["gap"]}, justification {round(vj, 1)}; next page starts: '
                       + ' > '.join(facts[q]['chain'][-2:]) + ')' if q < len(facts) else '')
    print(f'white in total (foot + justification), unit pages but the last: {len(tot)} over {FILL_MM} mm')
    for x in tot:
        print('   ', x)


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
    if '--units' in argv:            # proofing aid: only some units, written beside the book as bookN_proof.*
        G['ONLY'] = {int(x) for x in argv[argv.index('--units') + 1].split(',')}
        G['OUT_HTML'], G['OUT_PDF'] = (G[k].replace('_design.', '_proof.') for k in ('OUT_HTML', 'OUT_PDF'))
    if '--save-units' in argv:          # --save-units 4,5: plan these units only and keep the rest of layout_plan.json
        G['SAVE_UNITS'] = True
        fill_plan(only={int(x) for x in argv[argv.index('--save-units') + 1].split(',')})
        G['SAVE_UNITS'], G['ONLY'], G['UNIT_ONLY'] = False, None, False
        argv = argv + ['--from-plan']
    if '--from-plan' in argv:
        G['NOPLAN'] = False
    if '--status' in argv:
        status()
        return 0
    if '--html-only' not in argv and '--from-plan' not in argv and not G.get('ONLY'):
        fill_plan()             # --from-plan: HTML and PDF from the saved layout_plan.json (no planner run)
    trial = fill_plan(only=G['ONLY']) if G.get('ONLY') and '--plan' in argv else None
    html = build_html(trial)
    with open(G['OUT_HTML'], 'w', encoding='utf-8') as f:
        f.write(html)
    # run 4: manifest entries marked dropped_run4 stay in the manifest for the record but never print
    dropped = [i for i, e in G['IMAGES'].items() if e.get('dropped_run4')]
    live = [i for i in G['IMAGES'] if i not in dropped]
    unplaced = [i for i in live if not PLACED[i]]
    printed_dropped = [i for i in dropped if PLACED[i]]
    print(f'wrote {os.path.relpath(G["OUT_HTML"], TB)}  ({len(html):,} bytes)')
    print(f'images placed: {sum(1 for i in live if PLACED[i])} of {len(live)} ids '
          f'({sum(PLACED.values())} placements, {sum(1 for i in live if has_png(i))} with a PNG); '
          f'unplaced: {", ".join(unplaced) if unplaced else "none"}; '
          f'dropped in run 4 (not printed): {len(dropped)}'
          + ('' if not printed_dropped else ' (CHECK FAILS, printed: ' + ', '.join(printed_dropped) + ')'))
    # resized slots (layout review 3, L18): the manifest records each as slot_mm / slot_px, so the picture
    # pack and the image-replacement HTML give the printed slot
    bad = []
    for i, e in G['IMAGES'].items():
        want = RESIZED.get(i)
        have = e.get('slot_px')
        if (want and list(have or []) != list(want[1])) or (have and not want):
            bad.append(i)
    lost = spaces_unmatched()
    print('room to work in (SPACES): ' + ('every prompt found' if not lost else 'CHECK FAILS, no prompt (or two) for ' + ', '.join(lost)))
    print('slots the fill planner resized: ' + (', '.join(f'{i} {v[1][0]}x{v[1][1]} px ({v[0][0]} x {v[0][1]} mm, {v[2]})'
                                                       for i, v in sorted(RESIZED.items())) or 'none')
          + ('' if not bad else '; manifest slot_px out of date: ' + ', '.join(bad)))
    if '--slots' in argv and not G.get('ONLY'):
        write_slots()
    if G['MISSING_STROKES']:
        print('warning: no stroke data for', ''.join(sorted(G['MISSING_STROKES'])), '- Kai glyph drawn in the cell', file=sys.stderr)
    sc = kaiti_scan(html)
    print(f'Kaiti scan: {sc.kai} Chinese runs in Kai ({G["WRAPPED"]} of them quoted inside English, wrapped in Kai); '
          f'{sum(sc.furn.values())} in headings/labels ({len(set(k for k, _ in sc.furn))} kinds); {len(sc.bad)} outside both')
    for t, ctx in sc.bad[:20]:
        print('   NOT KAI:', t, ctx)
    dbl = bracket_scan(html)
    left = collections.Counter(G.get('LEFTOVER') or [])
    if left:
        print(f'readings set by the last pass (no builder set them): {sum(left.values())}: '
              + ' | '.join(f'{c} in {t!r} x{k}' for (c, t), k in left.most_common(12)))
    print(f'doubled brackets （（ or ）） in the text: {len(dbl)}' + ('' if not dbl else ' (CHECK FAILS): ' + ' | '.join(dbl[:8])))
    own = ', '.join(f'U{n} {c} {v} mm' for (n, c), v in sorted(G.get('CARD_OWN', {}).items()))
    print(f'character cards: one anatomy, {G.get("CARD_H")} mm a card (tallest content {G.get("CARD_NEED")} mm); '
          f'text flowing through the columns: {", ".join(f"U{n} {c}" for n, c in sorted(G.get("CARD_FLOW", ()))) or "none"}'
          f'{"; at their own height: " + own if own else ""}; '
          f'ruby words: {RUBY_STATS["words"]}, pinyin condensed in {RUBY_STATS["condensed"]}, '
          f'space added at {RUBY_STATS["spaced"]} boundaries (spread over both words\' character gaps in {RUBY_STATS["tracked"]} words); '
          f'widest word space {RUBY_GAP["max"]} mm, {RUBY_GAP["over"]} over {RUBY_GAP_CAP} mm'
          + ('' if not RUBY_GAP['over'] else ' (CHECK FAILS): ' + ' | '.join(RUBY_GAP['cases'][:8])))
    if '--scan' in argv:
        for (k, t), v in sorted(sc.furn.items()):
            print(f'   furniture [{k}] {t} ×{v}')
    if '--html-only' in argv:
        return 0 if not sc.bad and not dbl else 1
    import logging
    from weasyprint import HTML
    logging.getLogger('weasyprint').setLevel(logging.ERROR)
    logging.getLogger('fontTools').setLevel(logging.ERROR)
    doc = HTML(string=html, base_url=G['DIR'] + os.sep).render()
    # the content has changed since the plan was made and a unit no longer keeps its pages: its fixed page
    # breaks would leave a page nearly empty, so that unit goes back to breaking freely
    pl = G['PLAN']
    try:
        now = layout_report(doc)['counts']
    except Exception:
        now = {}
    off = [n for n, c in now.items() if pl.get(f'np-{n}') and pl[f'np-{n}'] != c]
    if off:
        print('PLAN OUT OF DATE for unit(s) ' + ', '.join(map(str, off)) + ': page breaks freed; run the planner (no --from-plan)')
        pl = {k: v for k, v in pl.items() if not (k.startswith('pb-') and int(re.match(r'\D*?(\d+)', k[3:]).group(1)) in off)}
        html = build_html(pl)
        with open(G['OUT_HTML'], 'w', encoding='utf-8') as f:
            f.write(html)
        doc = HTML(string=html, base_url=G['DIR'] + os.sep).render()
    doc.write_pdf(G['OUT_PDF'])
    print(f'wrote {os.path.relpath(G["OUT_PDF"], TB)}  ({len(doc.pages)} pages)')
    turned = []
    try:
        r = layout_report(doc)
        print(f'front matter: {(r["u1"] or 1) - 1} pages; pages per unit: ' + ', '.join(f'U{k} {v}' for k, v in r['counts'].items()))
        print(f'headings with under {KEEP_MM} mm of their content below them at a page foot: '
              + (', '.join(f'p{p} {t!r} {m} mm' for p, t, m in r['stranded']) or 'none'))
        print(f'lines/images past the bottom margin: {r["overflow"] or "none"}')
        print(f'lines wider than their box (> 1 mm): '
              + (', '.join(f'p{p} +{d} mm {t!r}' for p, d, t in r['side']) or 'none'))
        print(f'text lines over a picture: {len(r["clash"])}'
              + ('' if not r['clash'] else ' (CHECK FAILS): ' + ', '.join(f'p{p} {t!r}' for p, t in r['clash'][:12])))
        print(f'inline answer boxes: {r["blanks"]} checked, {len(r["blanks_bad"])} drawn over the text before them'
              + ('' if not r['blanks_bad'] else ' (CHECK FAILS): ' + ', '.join(f'p{p} {t!r}' for p, t in r['blanks_bad'][:12])))
        print(f'character cards: tallest {r["card_max"]} mm (limit {r["limit"]} mm); over the limit: '
              + (', '.join(f'p{p} {t} {h} mm' for p, h, t in r['tall']) or 'none'))
        print('activity check line alone after a page turn: '
              + (', '.join(f'p{p}' for p in r['lone_check']) or 'none'))
        print('exercises under half a page split over two pages: '
              + (', '.join(f'p{p} {i}' for p, i in r['short_split']) or 'none'))
        fill_report(doc, r)
        turned, runs = leaf_turns(page_facts(doc))
        print(f'exercises, readings and writing tasks over a page turn (odd page to even page): {len(turned)}'
              + ('' if not turned else ' (CHECK FAILS): ' + ', '.join(f'p{q}-{q + 1} {i}' for q, i in turned)))
        print('running blocks over a page turn (allowed): ' + (', '.join(f'p{q}-{q + 1} {i}' for q, i in runs) or 'none'))
    except Exception as ex:          # the report is a check, never a reason to fail the render
        print('layout report skipped:', repr(ex))
    return 0 if not sc.bad and not dbl and not turned else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
