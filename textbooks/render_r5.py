#!/usr/bin/env python3
# Render a minimal readable edition from content_b1..b4.json.
import json, os, html, re, random, sys

from page_ruby import PageRuby, corner_name, covered, radical_name

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, '_r5_reader')
os.makedirs(OUT, exist_ok=True)
# LEDGER-0318: from Band 3 the 课文 is read from characters whatever its form.
# line_pinyin stays in the content as authored data but is not rendered there.
# BAND / RENDER_TEXT_PINYIN (optional env overrides) let the design agent change
# its own renderer without depending on this one.
BANDS = [int(x) for x in os.environ.get('R5_BANDS', '1 2 3 4').split()]
MIN_RENDER_BAND = int(os.environ.get('R5_MIN_TEXT_PINYIN_BAND', '3'))


def render_text_pinyin(band, text_block):
    """True when the 课文 pinyin is printed for this band and text form."""
    if band >= MIN_RENDER_BAND:
        return False
    if text_block.get('paragraphs_zh'):           # prose, diary, letter ... (Book 1 Unit 8 is a diary)
        return bool(text_block.get('paragraphs_pinyin'))
    return any(t.get('line_pinyin') for t in text_block.get('turns') or [])

# The CFCS kai font (John, 28 Dec 2026: LXGW WenKai for all four books). This is the one place to change the
# edition: put the file in design/fonts/ and give its name here; render_design.py reads the same constant.
KAI_FONT_FILE = 'LXGWWenKaiGB-Regular.ttf'

CURRENT_BAND = [1]
CURRENT_UNIT = [0]
# Round 6: the student edition never prints answers. A teacher edition is
# generated only on request (--teacher) and carries a separate answer key.
TEACHER = [False]


def student_pairs(item):
    """Match right column, rotated by a fixed seed so row alignment is no key.

    The rotation is the one the retired r6_exercise_blind.py used (see git history): the offline audit sheet
    and the printed student page show the same order.
    """
    pairs = item.get('pairs') or []
    if len(pairs) < 2:
        return pairs
    rights = [x.get('right', '') for x in pairs]
    more = [{k: x[k] for k in ('icon', 'pic', 'left_pinyin') if k in x} for x in pairs]
    if item.get('order'):          # set by hand (the meanings of a picture match follow its pictures)
        return [{'left': x.get('left', ''), 'right': rights[o], **m} for x, o, m in zip(pairs, item['order'], more)]
    rng = random.Random(f'cfcs-r6-{CURRENT_BAND[0]}-{CURRENT_UNIT[0]}-{item.get("n")}')
    offset = rng.randrange(1, len(rights))
    rotated = rights[offset:] + rights[:offset]
    return [{'left': x.get('left', ''), 'right': r, **m} for x, r, m in zip(pairs, rotated, more)]

def esc(s):
    return html.escape(str(s if s is not None else ''))

def h(tag, text, cls=None):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c}>{text}</{tag}>'

def p(text, cls=None):
    return h('p', esc(text), cls)

FULL_SPACE = '\u3000'


def text_lines(text):
    """A stem or a short message is one string in the content, with full-width spaces where its lines break
    (爷爷、奶奶：　新年快乐！……　小红). The lines, when the string holds whole sentences; a row of words or
    numbers set apart by such spaces (左手　右手　手心) stays one line."""
    text = text or ''
    # a short message with its greeting and its writer's name run in: 明明：……很好找。小红
    m = re.match(r'^([^：。！？“]{1,8}：)(?!“)(.*[。！？])([\u4e00-\u9fff]{2,3})$', text.strip())
    if m:
        return list(m.groups())
    if FULL_SPACE not in text.strip() or not re.search('[。！？]', text):
        return [text]
    return [x for x in re.split(FULL_SPACE + '+', text.strip()) if x]


def is_signature(lines):
    """True when the last line of a message is the writer's name alone (小红)."""
    return len(lines) > 1 and not re.search('[。！？：，A-Z]', lines[-1])


def esc_lines(text):
    return '<br>'.join(esc(x) for x in text_lines(text))


def pyline(text):
    if not text:
        return ''
    return f'<p class="py">{esc(text)}</p>'

def han(text, py=None):
    """A piece of Chinese inside a line. With its own pinyin printed beside it (py) it is marked, so that
    readings_on() adds no second reading."""
    return f'<span data-py="1">{esc(text)}</span>' if covered(text, py) else esc(text)


def P(py):
    """Authored pinyin of a line that Books 3-4 print without (their readings are per character)."""
    return py if CURRENT_BAND[0] <= 2 else None


def pyspan(py):
    return f'<span lang="zh-Latn-pinyin">{esc(py)}</span>' if py else ''


def pair(zh, py):
    """A word and its pinyin as two table cells."""
    return [han(zh, py), pyspan(py)]


def zh_block(zh, py=None, cls='zh'):
    """A line of Chinese, its pinyin line below when the pinyin spells it. A pinyin line that does not (the
    Chinese was edited since, or it reads a character part such as 亻 aloud as a character) is not
    printed: the characters then carry their own readings."""
    if covered(zh, py):
        return f'<p class="{cls}" data-py="1">{esc(zh)}</p>' + pyline(py)
    return p(zh, cls)


def readings_on(html_, band):
    """The readings John's ruling of 28 Dec 2026 asks for (page_ruby.py), one ruby a character."""
    def wrap(text, readings, stack):
        return ''.join(f'<ruby>{esc(c)}<rt>{esc(r)}</rt></ruby>' if r else esc(c) for c, r in zip(text, readings))
    return PageRuby(band).annotate(html_, wrap)


def both(zh, py, sep=' '):
    """Chinese with its pinyin after it on the same line."""
    return han(zh, py) + (sep + pyspan(py) if py else '')


def notes_zh():
    """字源, 记一记 and 偏旁 notes print their Chinese from Book 3 on; Books 1-2 have the English only."""
    return CURRENT_BAND[0] >= 3


def radical_html(glyph, character=None, en=False, family=None):
    """A radical and what it is called: 亻 单人旁."""
    nm = corner_name(glyph, family) if family else radical_name(glyph, character)
    out = f'<span class="part" data-part="1">{esc(glyph)}</span>'
    if nm:
        out += ' ' + (both(nm['zh'], nm['pinyin']) if CURRENT_BAND[0] <= 2 else esc(nm['zh']))
        if en:
            out += f' <span class="en">{esc(nm["en"])}</span>'
    return out


def table(headers, rows, cls=''):
    out = [f'<table class="{cls}">', '<thead><tr>']
    out += [f'<th>{esc(x)}</th>' for x in headers]
    out += ['</tr></thead><tbody>']
    for r in rows:
        out.append('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>')
    out += ['</tbody></table>']
    return '\n'.join(out)

SIGHT_LINE = 'Read each one. Not sure? Look it up at the back.'


def charboxes(chars, cls='boxes'):
    return f'<div class="{cls}">' + ''.join(f'<span class="box">{esc(c)}</span>' for c in chars) + '</div>'

def fmt_answer(a):
    if a is None:
        return ''
    if isinstance(a, list):
        return ' / '.join(esc(x) for x in a)
    if isinstance(a, dict):
        return esc(a.get('zh') or a.get('en') or json.dumps(a, ensure_ascii=False))
    return esc(a)

def render_front(fm):
    out = ['<section class="front">']
    ds = fm.get('dear_student', {})
    if ds:
        out.append(h('h1', esc(ds.get('title_zh', '致同学们'))))
        zhs = ds.get('paragraphs', [])
        pys = ds.get('paragraphs_pinyin') or []
        for i, z in enumerate(zhs):
            out.append(zh_block(z, pys[i] if i < len(pys) else None))
        if ds.get('en'):
            out.append(p(ds['en'], 'en'))
    cv = fm.get('conventions', [])
    if cv:
        out.append(h('h2', '怎样用这本书 / How to use this book'))
        out.append(table(['', '拼音', 'English'], [pair(x.get('zh',''), x.get('pinyin','')) + [esc(x.get('en',''))] for x in cv]))
    ct = fm.get('contents', {}).get('rows', [])
    if ct:
        out.append(h('h2', '目录 / Contents'))
        rows = []
        for r in ct:
            rows.append([esc(r.get('unit_number')), esc(r.get('title_zh')), esc(r.get('title_en')),
                         esc(''.join(r.get('core_characters', []))), esc(''.join(r.get('extension_characters', [])))])
        out.append(table(['课', '题目', 'English', '会写', '拓展'], rows))
    ss = fm.get('s_support')
    if ss:
        out.append(h('h2', '带拼音的字 / Characters with pinyin'))
        out.append(p('这些字本书要用，不要求会写；看着拼音，读出来就行。', 'small'))
        out.append(p('These characters appear in this book, but you are not expected to write them. Read them off the pinyin and keep going.', 'en'))
        if isinstance(ss, list):
            out.append(charboxes(ss))
        elif isinstance(ss, dict):
            out.append(p(ss.get('zh') or ss.get('en') or '', 'en'))
    ip = fm.get('instruction_page')
    if ip:
        out.append(h('h2', esc(ip.get('title_zh','')) + ' / ' + esc(ip.get('title_en',''))))
        if ip.get('note_zh'):
            out.append(p(ip['note_zh'], 'small'))
        if ip.get('note_en'):
            out.append(p(ip['note_en'], 'en'))
        rows = [pair(x.get('zh',''), x.get('pinyin','')) for x in ip.get('rows', [])]
        half = (len(rows) + 1) // 2
        grid = [a + b for a, b in zip(rows, rows[half:] + [['', '']] * (len(rows) - half))]
        out.append(table(['字', '拼音', '字', '拼音'], grid, 'lexicon'))
    pp = fm.get('pinyin_page')
    if pp:
        out.append(h('h2', esc(pp.get('title_zh', '拼音')) + ' / ' + esc(pp.get('title_en', ''))))
        if pp.get('body_en'):
            for para in str(pp['body_en']).split('\n\n'):
                out.append(p(para, 'en'))
        tones = pp.get('tones', [])
        if tones:
            out.append(table(['调', '例', '意思', '形状'], [[esc(t.get('mark','')), esc(t.get('example','')), esc(t.get('meaning_en','')), esc(t.get('shape_en',''))] for t in tones]))
        for c in pp.get('charts', []):
            out.append(h('h3', esc(c.get('title_zh', '')) + ' · ' + esc(c.get('title_en', ''))))
            out.extend(f'<p lang="zh-Latn-pinyin">{esc("　".join(r.split()))}</p>' for r in c.get('rows', []))
        if pp.get('note_en'):
            out.append(p(pp['note_en'], 'en'))
    sp = fm.get('stroke_page')
    if sp:
        out.append(h('h2', esc(sp.get('title_zh', '')) + ' / ' + esc(sp.get('title_en', ''))))
        out.append(p(sp.get('body_en', ''), 'en'))
        out.append(table(['笔画', '拼音', 'English', '例'], [[han(x['zh'], x['pinyin']), pyspan(x['pinyin']), esc(x['en']), han(x['example'])] for x in sp.get('strokes', [])]))
        out.append(table(['笔顺', '拼音', 'English', '例'], [[han(x['zh'], x['pinyin']), pyspan(x['pinyin']), esc(x['en']), han(x['example'])] for x in sp.get('rules', [])]))
    out.append('</section>')
    return '\n'.join(out)

def render_review(b):
    out = [h('h2', '复习 / Review')]
    if b.get('read_chars'):
        out.append(h('h3', '读一读'))
        out.append(charboxes(b['read_chars']))
    if b.get('recognise_chars'):
        # characters the student already knows by sight, back again without readings: the point is to recall
        out.append(h('h3', '认一认 · Know these by sight'))
        out.append(charboxes(b['recognise_chars'], 'boxes sight'))
        out.append(p(SIGHT_LINE, 'en small'))
    if b.get('recap_chars'):
        out.append(h('h3', esc(b.get('recap_label_zh', '以前学过的')) + ' · ' + esc(b.get('recap_label_en', 'From earlier'))))
        out.append(charboxes(b['recap_chars']))
    rw = b.get('recycle_words') or []
    if rw:
        out.append(h('h3', '再认一认 / Words seen again'))
        rp = b.get('recycle_pinyin') or []
        chips = []
        for k, w in enumerate(rw):
            py = rp[k] if k < len(rp) else ''
            chips.append(f'<span class="chip">{han(w, py)}' + (f'<span class="cpy">{esc(py)}</span>' if py else '') + '</span>')
        out.append('<div class="chips">' + ''.join(chips) + '</div>')
    for s in b.get('say_prompts', []):
        out.append(zh_block(s.get('zh',''), s.get('pinyin')) + p(s.get('en',''), 'en'))
    ft = b.get('find_task')
    if ft:
        out.append(zh_block(ft.get('zh',''), ft.get('pinyin')) + p(ft.get('en',''), 'en'))
    return '\n'.join(out)

def render_recite(b):
    out = [h('h2', '诵读 / Recite')]
    title = b.get('title_zh','')
    out.append(h('h3', esc(title) + ' · ' + esc(b.get('title_en',''))))
    meta = ' · '.join(x for x in [b.get('author',''), b.get('dynasty',''), b.get('kind','').replace('_', ' ')] if x)
    if meta:
        out.append(p(meta, 'meta'))
    for line in b.get('lines', []):
        out.append(zh_block(line.get('zh',''), line.get('pinyin')))
    if b.get('gloss_en'):
        out.append(p(b['gloss_en'], 'en'))
    if b.get('follow_along'):
        out.append(h('h3', '跟着读 / Read along'))
        out.extend(zh_en_list(b['follow_along']))
    ap = b.get('appreciation_prompt')
    if ap:
        out.append(h('h3', '想一想 / Think about it'))
        out.extend(zh_en_list([ap] if isinstance(ap, dict) else ap))
    return '\n'.join(out)

def card_detail(c):
    """Etymology, compounds and example sentence of a character card (both languages)."""
    out = []
    et = c.get('etymology') or {}
    if et.get('zh') and notes_zh():
        out.append(p(et['zh'], 'zhnote'))
    if et.get('en'):
        out.append(p(et['en'], 'en small'))
    comps = c.get('compounds', [])
    if comps:
        out.append('<div class="small">' + '<br>'.join(f'<span>{both(x.get("word",""), x.get("pinyin",""))}</span> {esc(x.get("meaning_en",""))}' for x in comps) + '</div>')
    ex = c.get('example_sentence') or {}
    if ex.get('zh'):
        out.append(zh_block(ex['zh'], ex.get('pinyin'), 'zh example'))
    if ex.get('en'):
        out.append(p(ex['en'], 'en'))
    return out

def zh_en_list(items):
    out = []
    for x in items or []:
        if isinstance(x, dict):
            out.append(zh_block(x.get('zh',''), x.get('pinyin')) + (p(x['en'], 'en') if x.get('en') else ''))
        else:
            out.append(p(x))
    return out

def word_tiles(rec):
    """Books 2-4: the characters to know by sight stand in their words, one tile a word, so that 23 of them
    do not read as 23 loose characters (Gemini, 31 Dec 2026). A word inside a longer one (垃圾 in 垃圾桶) joins the longer one's tile."""
    groups = {}
    for c in rec:
        groups.setdefault(c['word'], []).append(c)
    for w in sorted(groups, key=len):
        longer = next((v for v in groups if v != w and w in v), None)
        if longer:
            groups[longer] += groups.pop(w)
    out, order = [], [c['character'] for c in rec]
    for w, cs in sorted(groups.items(), key=lambda g: min(order.index(c['character']) for c in g[1])):
        first = next(c for c in cs if c['word'] == w)
        out.append(f'<div class="sightcard wordtile"><div class="char">{han(w, first.get("word_pinyin"))}</div>'
                   f'<div class="pinyin" lang="zh-Latn-pinyin">{esc(first.get("word_pinyin", ""))}</div>'
                   f'<div class="en">{esc(first.get("word_en", ""))}</div>'
                   # a character whose own reading the word does not show (two readings, or a light tone) gets it under the word
                   + ''.join(f'<div class="en">{han(c["character"])} {esc(c["pinyin"])}</div>' for c in cs
                             if c.get('pinyin') and c['pinyin'].lower() not in first.get('word_pinyin', '').lower())
                   + '</div>')
    return out


def render_chars(b):
    out = [h('h2', '写字 / Characters')]
    cards = b.get('cards', [])
    out.append('<div class="cards">')
    for c in cards:
        out.append('<div class="card">')
        out.append(f'<div class="char">{han(c.get("character",""), c.get("pinyin"))}</div>')
        out.append(f'<div class="pinyin" lang="zh-Latn-pinyin">{esc(c.get("pinyin",""))}</div>')
        out.append(f'<div>{esc(c.get("meaning_en",""))}</div>')
        out.append(f'<div class="meta">{esc(c.get("stroke_count",""))}画 · 部首 {radical_html(c.get("radical",""), c.get("character"))}</div>')
        out.extend(card_detail(c))
        out.append('</div>')
    out.append('</div>')
    rec = b.get('recognise_cards') or [{'character': c} for c in b.get('recognise_row') or []]
    if rec:
        out.append(h('h3', '认一认 / Know it by sight'))
        out.append('<div class="sightcards">')
        if CURRENT_BAND[0] >= 2 and all(c.get('word') for c in rec):
            out.extend(word_tiles(rec))
            rec = []
        for c in rec:
            ws = [(w['word'], w['pinyin'], w['meaning_en']) for w in c.get('words') or []]      # recognise_notes (V3 units)
            out.append(f'<div class="sightcard"><div class="char">{han(c["character"], c.get("pinyin"))}</div>'
                       f'<div class="pinyin" lang="zh-Latn-pinyin">{esc(c.get("pinyin",""))}</div>'
                       + (f'<div class="en">{esc(c["meaning_en"])}</div>' if c.get('meaning_en') else '')
                       + ''.join(f'<div class="sw">{both(a, b_, "<br>")}<div class="en">{esc(e_)}</div></div>' for a, b_, e_ in ws)
                       + (f'<div class="en">{esc(c["hint_en"])}</div>' if c.get('hint_en') else '')
                       + ('' if ws else f'<div class="sw">{both(c["word"], c.get("word_pinyin"), "<br>")}<div class="en">{esc(c.get("word_en",""))}</div></div>'
                          if c.get('word') else '') + '</div>')
        out.append('</div>')
    return '\n'.join(out)

def core_sentences(u):
    """核心句型, at the head of the unit (as on the opener of the print design)."""
    cs = u.get('core_sentences') or []
    if not cs:
        return ''
    out = ['<div class="block core_sentences">', h('h2', '核心句型 / Key sentences')]
    for x in cs:
        zh = (x.get('zh') or '').replace('__', '＿＿')
        out.append(zh_block(zh, P(x.get('pinyin'))) + p(x.get('en', ''), 'en'))
        if x.get('pattern_note_en'):
            out.append(p(x['pattern_note_en'], 'en small'))
    out.append('</div>')
    return '\n'.join(out)


def register_contrast(rc):
    """The two ways of saying one thing (casual / polite in Book 2, spoken / formal in Books 3-4)."""
    if not rc:
        return ''
    out = ['<div class="register">', h('h3', esc(rc.get('title_zh', '')))]
    rows = []
    for k, zh, e in (('casual', '日常说法', 'Casual'), ('polite', '礼貌说法', 'Polite'),
                     ('spoken', '口语', 'Spoken'), ('formal', '书面语', 'Written, formal')):
        if rc.get(k + '_zh'):
            rows.append([f'{zh}<br><span class="en">{e}</span>',
                         esc(rc[k + '_zh']) + f'<br><span class="en">{esc(rc.get(k + "_en", ""))}</span>'])
    out.append('<table class="reg"><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
               + '</tbody></table>')
    out.append(p(rc.get('intercultural_note_zh', '')) + p(rc.get('intercultural_note_en', ''), 'en'))
    out.append('</div>')
    return '\n'.join(out)


def stretch_reading(sr):
    """The optional longer reading of Book 4, after the unit's own 拓展阅读."""
    if not sr:
        return ''
    out = ['<div class="stretch">', h('h3', esc(sr.get('label_zh', '')) + ' / ' + esc(sr.get('label_en', '')))]
    if sr.get('form_label_zh'):
        out.append(p(sr['form_label_zh'] + ' · ' + sr.get('form_label_en', ''), 'meta'))
    out.append(h('h3', esc(sr.get('title_zh', '')) + ' <span class="en">' + esc(sr.get('title_en', '')) + '</span>'))
    out += [p(z, 'zh') for z in sr.get('paragraphs_zh') or []]
    gl = sr.get('glossary') or []
    if gl:
        out.append(h('h3', '词语注释 / Glossary'))
        out.append(table(['词', '拼音', 'English', '说明'], [pair(g.get('term_zh', ''), g.get('pinyin', '')) + [esc(g.get('en', '')), esc(g.get('note_zh', ''))]
                                                       for g in gl]))
    if sr.get('after_tasks'):
        out.append('<p class="endtext">阅读完 · End of reading</p>')
        out.append(h('h3', '阅读问题 / Questions about the reading'))
    for k, t in enumerate(sr.get('after_tasks') or [], 1):
        out.append(zh_block(f'{k}. {t.get("prompt_zh", "")}') + p(t.get('prompt_en', ''), 'en')
                   + '<div class="wline"></div>' * (2 if t.get('response_ui') != 'none' else 0))
    out.append('</div>')
    return '\n'.join(out)


def render_vocab(b):
    out = [h('h2', '词语 / Vocabulary')]
    rows = [pair(r.get('word',''), r.get('pinyin','')) + [esc(r.get('meaning_en','')) + (f'<br><span class="small">{esc(r["note_en"])}</span>' if r.get('note_en') else ''),
                                                                 f'<span class="tier">{esc(TIER_ZH.get(r.get("tier",""), r.get("tier","")))}</span>' + (' <span class="tier">复习</span>' if r.get('review') else '')] for r in b.get('rows', [])]
    out.append(table(['词', '拼音', 'English', '层级'], rows))
    if b.get('must_know'):
        out.append(p('必会：' + '、'.join(b['must_know']), 'must'))
    return '\n'.join(out)

def render_text(b):
    out = [h('h2', '课文 / Text')]
    out.append(h('h3', esc(b.get('title_zh',''))))
    st = b.get('setting')
    if st:
        out.append(zh_block(st.get('zh',''), P(st.get('pinyin'))) + p(st.get('en',''), 'en'))
    show_py = render_text_pinyin(CURRENT_BAND[0], b)
    def passage():
        pys, ens = b.get('paragraphs_pinyin') or [], b.get('paragraphs_en') or []
        for i, z in enumerate(b.get('paragraphs_zh') or []):
            out.append(zh_block(z, pys[i] if i < len(pys) and show_py else None))
            if i < len(ens):
                out.append(p(ens[i], 'en'))
    # a Book 1 unit with both reads the dialogue first, then the passage, as the design edition prints it
    dual = bool(b.get('dialogue_title_zh'))
    if dual:
        out.append(h('h3', esc(b['dialogue_title_zh'])) + p(b.get('dialogue_title_en', ''), 'en'))
    else:
        passage()
    for t in b.get('turns', []) or []:
        lp = t.get('line_pinyin') if show_py and covered(t.get('line_zh', ''), t.get('line_pinyin')) else None
        sp = both(t.get('speaker_zh', ''), t.get('speaker_pinyin')) if show_py else esc(t.get('speaker_zh', ''))
        out.append(f'<p class="turn"><span class="speaker">{sp}</span>：{han(t.get("line_zh", ""), lp)}</p>')
        if lp:
            out.append(pyline(lp))
        if t.get('line_en'):
            out.append(p(t['line_en'], 'en'))
    if dual:
        passage()
    out.append('<p class="endtext">课文完 · End of text</p>')
    if b.get('after_tasks'):
        out.append(h('h3', '课文问题 / Questions about the text'))
    for i, q in enumerate(b.get('after_tasks', []), 1):
        out.append(zh_block(f'{i}. {q.get("zh","")}', P(q.get('pinyin'))) + p(q.get('en',''), 'en'))
    return '\n'.join(out)

def render_culture(b):
    out = [h('h2', '文化 / Culture')]
    out.append(zh_block(b.get('body_zh',''), b.get('body_pinyin')))
    if b.get('body_en'):
        out.append(p(b['body_en'], 'en'))
    terms = b.get('terms', [])
    if terms:
        out.append(h('h3', '词语'))
        out.append(table(['词', '拼音', 'English'], [pair(x.get('zh',''), x.get('pinyin','')) + [esc(x.get('en',''))] for x in terms]))
    gl = b.get('glossed', []) or []
    if gl:
        out.append(table(['词', '拼音', 'English'], [pair(x.get('zh',''), x.get('pinyin','')) + [esc(x.get('en',''))] for x in gl]))
    out.append(register_contrast(b.get('register_contrast')))
    return '\n'.join(out)

KIND_ZH = {
    'listen_point': '听一听，指一指', 'listening': '听一听，答一答', 'match': '连一连',
    'find_radical': '找部首', 'fill_blank': '填一填', 'choose': '选一选', 'reorder': '排一排',
    'true_false': '对 / 不对', 'read_answer': '读一读，答一答', 'ask_answer': '问一问，答一答',
    'write_sentence': '写一写', 'translate': '翻译', 'draw_label': '画一画，写一写',
    'listen_answer': '听一听，答一答', 'write_paragraph': '写一段话', 'speak': '说一说',
    'choose_word': '选词填空', 'choose_sentence': '选句子', 'fill_word': '填词',
}
STREAM_ZH = {'core': '核心', 'L': '拓展'}
# Item 7 (John, 2026-12-18): every exercise says whether it is a listening-and-
# speaking task (read the pinyin, say it) or a reading-and-writing task.
SKILL_BY_KIND = {'listen_point': '听说', 'listen_answer': '听说', 'ask_answer': '听说', 'translate': '听说'}


# The take-home tracks carry the same two labels as the exercise skill tags, so a
# child (or parent) sees one vocabulary: 听说 days are oral, 读写 days are on paper.
TRACK_LABEL = {'listen_speak': '听说 · Listening and speaking',
               'read_write': '读写 · Reading and writing'}


def skill_of(item):
    return item.get('skill') or SKILL_BY_KIND.get(item.get('kind'), '读写')


# Exercise purpose (CFCS_Exercise_Design_Reviewer.md §4). Printed in the teacher
# edition only, so a teacher sees what each item is for and how the set builds.
PURPOSE_EN = {
    'RL': 'recognise words by ear', 'UL': 'listening comprehension', 'RM': 'recognise meaning',
    'RC': 'character parts', 'FC': 'characters in context', 'FW': 'words in context',
    'FG': 'grammar pattern, controlled', 'WC': 'copying, handwriting', 'WP': 'pinyin to characters',
    'UT': 'understanding the text', 'UR': 'reading a new passage', 'MZ': 'mediation, Chinese to English',
    'SI': 'spoken interaction', 'ME': 'mediation, English to Chinese', 'WS': 'guided sentence writing',
    'SP': 'speaking to the class', 'WT': 'writing a text', 'DL': 'draw and label',
}


def level_zh(i, items, sectioned=False):
    """核心 / 拓展; in a unit with section headings: 必学 / 拓展."""
    if sectioned:
        return '拓展' if i.get('stream') == 'L' else '必学'
    return STREAM_ZH.get(i.get('stream', ''), i.get('stream', ''))


def purpose_line(item):
    code = item.get('purpose')
    if not code:
        return ''
    s = f'Purpose: {PURPOSE_EN.get(code, code)}'
    if item.get('follows'):
        s += f'; builds on item {item["follows"]}'
    return p(s, 'small')
TIER_ZH = {'core': '核心', 'L': '拓展'}

def line_with_py(mark, zh, py):
    """A stem or question with its pinyin line, or with readings on its characters."""
    if covered(zh, py):
        return f'<p class="stem" data-py="1">{mark}{esc_lines(zh)}</p><p class="py stem">{esc(py)}</p>'
    return f'<p class="stem">{mark}{esc_lines(zh)}</p>'


def render_exercises(b):
    out = [h('h2', '练习 / Exercises')]
    items = b.get('items', [])
    heads = {x['before']: x for x in b.get('sections') or []}
    for i in items:
        if i.get('n') in heads:
            x = heads[i['n']]
            out.append(h('h3', f'{x["zh"]} / {x["en"]}'))
        out.append(f'<div class="ex" data-ex="{esc(i.get("n",""))}">')
        label = i.get('label_zh') or KIND_ZH.get(i.get('kind', ''), i.get('kind', ''))
        # John, 31 Dec 2026: no 听说 / 读写 label on a student's page; the teacher copy keeps it
        skill = f' · <span class="skill">{esc(skill_of(i))}</span>' if TEACHER[0] else ''
        # a student sees one level word, 拓展; 必学 is the default and prints nothing (John, 29 Dec 2026)
        lv = level_zh(i, items, bool(heads))
        level = f' · {esc(lv)}' if lv == '拓展' or TEACHER[0] else ''
        out.append(f'<div class="exhead">{esc(i.get("n",""))}. {esc(label)}{level}{skill}</div>')
        out.append(zh_block(i.get('prompt_zh',''), i.get('prompt_pinyin')) + p(i.get('prompt_en',''), 'en'))
        if i.get('must_write') and TEACHER[0]:
            # writing table V3: what the child writes from memory; the rest may be copied or written in Pinyin
            out.append(zh_block('不看书写：' + ' '.join(i['must_write'])))
        for k, x in enumerate(i.get('example_zh') or []):      # the model stands apart, unnumbered (31 Dec 2026)
            out.append(line_with_py('Example · ', x, (i.get('example_pinyin') or [None] * 9)[k]))
        for k, x in enumerate(i.get('bank_zh') or []):
            out.append(line_with_py('· ', x, (i.get('bank_pinyin') or [None] * 9)[k]))
        if i.get('stem_zh'):
            stems = i['stem_zh'] if isinstance(i['stem_zh'], list) else [i['stem_zh']]
            spy = i.get('stem_pinyin') or []
            spy = spy if isinstance(spy, list) else [spy]
            for k, s in enumerate(stems):
                if isinstance(s, list):
                    # reorder: a list of word tokens, shown as separate tiles
                    out.append('<div class="opts">' + ''.join(f'<span class="opt">{esc(w)}</span>' for w in s) + '</div>')
                    if k < len(spy) and spy[k]:
                        out.append(f'<p class="py stem">{esc(spy[k] if isinstance(spy[k], str) else " / ".join(spy[k]))}</p>')
                else:
                    out.append(line_with_py('· ', s, spy[k] if k < len(spy) else None))
                if k == 0 and i.get('model_first'):          # the model is read, not copied: no line under it
                    out.append(p('Example', 'en'))
                    continue
                if i.get('kind') in ('write_sentence', 'write_paragraph'):
                    out.append('<div class="wline"></div>')
        if i.get('stem_en'):
            # English sentences to put into Chinese (translate, B3-B4). Before run 3
            # this field was never printed, so the student had nothing to translate.
            for s in (i['stem_en'] if isinstance(i['stem_en'], list) else [i['stem_en']]):
                out.append(f'<p class="stem en">· {esc(s)}</p>')
                out.append('<div class="wline"></div>')
        for ps in i.get('passages') or []:
            # run 4: labelled texts for a two-text reading task
            paras = ps.get('zh') if isinstance(ps.get('zh'), list) else [ps.get('zh') or '']
            out.append(p(f'【{ps.get("label_zh") or ""}】', 'stem'))
            for x in paras:
                out.append(p(x, 'stem'))
        if i.get('questions_zh'):
            qs = i['questions_zh'] if isinstance(i['questions_zh'], list) else [i['questions_zh']]
            qpy = i.get('questions_pinyin') or []
            for k, q in enumerate(qs):
                out.append(line_with_py('? ', q, qpy[k] if k < len(qpy) else None))
                for r in (i.get('reply') or [])[k:k + 1]:
                    out.append('<div class="opts">' + ''.join(f'<span class="opt">☐ {han(o, None)}</span>' for o in r['options']) + '</div>'
                               if r['by'] == 'tick' else '<div class="wline"></div>')
        for q in i.get('questions_en') or []:
            out.append(f'<p class="stem en">? {esc(q)}</p>')
            out.append('<div class="wline"></div>')
        if i.get('options'):
            opy = i.get('options_pinyin') or []
            tiles = []
            for k, x in enumerate(i['options']):
                sub = f'<span class="cpy">{esc(opy[k])}</span>' if k < len(opy) and opy[k] else ''
                if k < len(i.get('options_en') or []):
                    sub += f' <span class="en">{esc(i["options_en"][k])}</span>'
                tiles.append(f'<span class="opt">{han(x, opy[k] if k < len(opy) else None)}{sub}</span>')
            out.append('<div class="opts">' + ''.join(tiles) + '</div>')
        if i.get('kind') == 'draw_label':
            out.append('<div class="drawbox"></div><div class="wline"></div>')
        if i.get('pairs'):
            rows = i['pairs'] if TEACHER[0] else student_pairs(i)
            out.append(table(['', ''], [[esc(' '.join(y for y in (x.get('left', ''), x.get('left_pinyin')) if y)), esc(x.get('right',''))] for x in rows]))
        # The listening script and every marking field live only in the teacher
        # edition's answer key. Printing them under an item leaks the item.
        out.append('</div>')
    return '\n'.join(out)


def render_answer_key(band_no, units):
    """Teacher-only key: one block per unit, stored match order, full scripts."""
    out = ['<section class="answerkey">', h('h1', '答案 / Teacher answer key'),
           p(f'CFCS Chinese · Book {band_no} — keep this edition out of student hands.', 'en')]
    for u in units:
        out.append(f'<div data-unit="{u["unit_number"]}">')
        out.append(h('h2', f'第 {u["unit_number"]} 课 · {esc(u.get("title_zh",""))}'))
        for blk in u.get('blocks', []):
            if blk.get('type') == 'activity' and blk.get('teacher_claims'):
                out.append(f'<div class="ex"><div class="exhead">活动：{esc(blk.get("title_zh",""))}</div>')
                out.append(table(['老师读', '谁说的', '答案'], [[esc(c['claim_zh']), esc(c['source_zh']), esc(c['answer_zh'])]
                                                        for c in blk['teacher_claims']]))
                out.append('</div>')
            if blk.get('type') == 'unit_test':
                out.append(f'<div class="ex"><div class="exhead">{esc(blk["title_zh"])}</div>')
                for q in blk['parts']:
                    if q.get('script_zh'):
                        out.append(h('p', f'{q["n"]}. 老师读：' + ' / '.join(q['script_zh']), 'ans'))
                    elif q['kind'] == 'read_match':
                        out.append(h('p', f'{q["n"]}. ', 'ans') + table(['', ''], [[esc(x['left']), esc(x['right'])] for x in q['pairs']]))
                    else:
                        a = [w['answer'] for w in q['words']] if q.get('words') else q.get('answer')
                        out.append(h('p', f'{q["n"]}. 答案：' + fmt_answer(a), 'ans'))
                out.append('</div>')
            if blk.get('type') == 'take_home':
                for d in [d for t in blk.get('tracks', []) for d in t.get('days', []) if d.get('answer')]:
                    out.append(h('p', f'带回家 第 {d["day"]} 天：' + fmt_answer(d['answer']), 'small'))
            if blk.get('type') != 'exercises':
                continue
            for i in blk.get('items', []):
                out.append(f'<div class="ex" data-ex="{esc(i.get("n",""))}"><div class="exhead">{esc(i.get("n",""))}. {esc(KIND_ZH.get(i.get("kind",""), i.get("kind","")))}</div>')
                out.append(purpose_line(i))
                if i.get('answer') is not None:
                    out.append(h('p', '答案：' + fmt_answer(i.get('answer')), 'ans'))
                if i.get('answer_note'):
                    out.append(h('p', '说明：' + fmt_answer(i.get('answer_note')), 'small'))
                if i.get('note_en'):
                    out.append(p(i['note_en'], 'small'))
                if i.get('script_zh'):
                    sc = i['script_zh'] if isinstance(i['script_zh'], list) else [i['script_zh']]
                    out.append(h('p', '听力材料：' + ' / '.join(esc(x) for x in sc), 'small'))
                if i.get('script_en'):
                    out.append(p(i['script_en'], 'small'))
                if i.get('pairs'):
                    out.append(table(['', ''], [[esc(x.get('left','')), esc(x.get('right',''))] for x in i['pairs']]))
                out.append('</div>')
        out.append('</div>')
    out.append('</section>')
    return '\n'.join(out)

def render_activity(b):
    out = [h('h2', '活动 / Activity')]
    out.append(h('h3', esc(b.get('title_zh','')) + ' · ' + esc(b.get('title_en',''))))
    for s in b.get('steps', []):
        if isinstance(s, dict):
            out.append(zh_block(s.get('zh',''), P(s.get('pinyin'))) + p(s.get('en',''), 'en'))
        else:
            out.append(p('· ' + s))
    sm = b.get('say_model')
    if sm:
        out.append(h('h3', '说一说'))
        out.append(zh_block(sm.get('zh',''), sm.get('pinyin')) + p(sm.get('en',''), 'en'))
    mn = b.get('minimum')
    if mn:
        if isinstance(mn, dict):
            out.append(p('最低要求：' + mn.get('zh',''), 'zhnote') + (p('Minimum: ' + mn['en'], 'en small') if mn.get('en') else ''))
        else:
            out.append(h('p', '最低要求：' + fmt_answer(mn), 'small'))
    return '\n'.join(out)

def render_speaking(b):
    m = b.get('model', {})
    out = [h('h2', '口语 / Speaking')]
    if b.get('prompt'):
        out.append(zh_block(b['prompt']['zh'], b['prompt'].get('pinyin')) + p(b['prompt'].get('en', ''), 'en'))
    out.append(zh_block(m.get('zh',''), m.get('pinyin')) + p(m.get('en',''), 'en'))
    return '\n'.join(out)

def render_ican(b):
    out = [h('h2', '这一课我会 / I can')]
    out.append('<ul class="ican">' + ''.join(
        f'<li>{han(s.get("zh",""), s.get("pinyin"))}'
        + (f'<div class="py">{esc(s["pinyin"])}</div>' if s.get('pinyin') else '')
        + f'<br><span class="en">{esc(s.get("en",""))}</span></li>'
        for s in b.get('statements', [])) + '</ul>')
    if b.get('closing_line_zh'):
        out.append(zh_block(b['closing_line_zh'], P(b.get('closing_line_pinyin'))))
    return '\n'.join(out)

def render_self_check(b):
    out = [h('h2', '升阶自查 / Ready to move up?')]
    out.append('<ul class="ican">' + ''.join(
        f'<li>{han(s.get("zh",""), s.get("pinyin"))}'
        + (f'<div class="py">{esc(s["pinyin"])}</div>' if s.get('pinyin') else '')
        + f'<br><span class="en">{esc(s.get("en",""))}</span></li>'
        for s in b.get('statements', [])) + '</ul>')
    if b.get('note_zh'):
        out.append(zh_block(b['note_zh'], P(b.get('note_pinyin'))) + p(b.get('note_en', ''), 'en'))
    return '\n'.join(out)

def render_home(b):
    out = [h('h2', '带回家 / Take home')]
    for tr in b.get('tracks', []):
        st = tr.get('stream', '')
        out.append(h('h3', esc(TRACK_LABEL.get(st, st))))
        rows = []
        for d in tr.get('days', []):
            zh = han(d.get('task_zh',''), d.get('task_pinyin'))
            if d.get('task_pinyin'):
                zh += f'<div class="py">{esc(d["task_pinyin"])}</div>'
            en_ = esc(d.get('task_en',''))
            if isinstance(d.get('choice'), dict):
                # the label stands on its own line: inside the paragraph, the Pinyin line no longer spelt it
                zh += p('【拓展】', 'zh') + zh_block(d['choice']['zh'], P(d['choice'].get('pinyin')))
                en_ += '<br>' + esc(d['choice'].get('en', ''))
            rows.append([esc(d.get('day','')), zh, en_])
        out.append(table(['Day', '任务', 'English'], rows))
    pc = b.get('parent_card_convention') or {}
    if pc.get('note_zh'):
        out.append(p(pc['note_zh']) + p(pc.get('note_en', ''), 'en'))
    return '\n'.join(out)

def render_radical(rc):
    """部首: printed with the unit's characters, not under 拓展; a second corner where the unit has one."""
    out = [h('h3', '部首 / Radical')]
    out.append(f'<div class="radical">{radical_html(rc.get("radical",""), en=True, family=[x.get("character") for x in rc.get("family") or []])}</div>')
    out.append((zh_block(rc.get('explain_zh','')) if notes_zh() else '') + p(rc.get('explain_en',''), 'en'))
    fam = rc.get('family', [])
    if fam:
        out.append('<div class="small">' + ' · '.join(f'<span>{both(x.get("character",""), x.get("pinyin",""))}</span> {esc(x.get("meaning_en",""))}' for x in fam) + '</div>')
    if rc.get('also'):
        out.append(render_radical(rc['also']))
    return '\n'.join(out)


def render_extension(b):
    out = [h('h2', '拓展 / Extension')]
    cards = b.get('cards', [])
    if cards:
        out.append('<div class="cards">')
        for c in cards:
            out.append(f'<div class="card small"><div class="char">{han(c.get("character",""), c.get("pinyin"))}</div><div class="pinyin" lang="zh-Latn-pinyin">{esc(c.get("pinyin",""))}</div>'
                       f'<div>{esc(" · ".join(x for x in (c.get("meaning_en"), c.get("short_en")) if x))}</div><div class="meta">部首 {radical_html(c.get("radical",""), c.get("character"))}</div>')
            out.extend(card_detail(c))
            out.append('</div>')
        out.append('</div>')
    rd = b.get('reading')
    if rd:
        out.append(h('h3', '拓展阅读 · ' + esc(rd.get('title_zh','')) + (f' <span class="en">{esc(rd["title_en"])}</span>' if rd.get('title_en') else '')))
        pys = rd.get('paragraphs_pinyin') or []
        for i, z in enumerate(rd.get('paragraphs_zh', [])):
            out.append(zh_block(z, pys[i] if i < len(pys) else None))
        if rd.get('strip'):          # V3: the characters of the reading that the class has not met
            out.append(h('h4', '拓展字 / Characters from this reading'))
            out.append(table(['字', '拼音', 'English', '词', '拼音', 'English'], [[both(c['character'], c['pinyin']), esc(c['pinyin']), esc(c['meaning_en']),
                              both(c['word'], c['word_pinyin']), esc(c['word_pinyin']), esc(c['word_en'])] for c in rd['strip']]))
        if rd.get('after_tasks'):
            out.append('<p class="endtext">阅读完 · End of reading</p>')
            out.append(h('h3', '阅读问题 / Questions about the reading'))
        for i, q in enumerate(rd.get('after_tasks', []), 1):
            # Book 4 Unit 6 names these fields prompt_zh / prompt_en
            out.append(zh_block(f'{i}. {q.get("zh") or q.get("prompt_zh") or ""}', P(q.get('pinyin')))
                       + p(q.get('en') or q.get('prompt_en') or '', 'en'))
        nt = rd.get('notes')
        if nt:
            out.extend(zh_en_list(nt if isinstance(nt, list) else [nt]))
    wt = b.get('writing_task')
    if wt:
        out.append(h('h3', '写一写 / Writing' + (' · 拓展' if wt.get('choice') else '')))
        out.append(zh_block(wt.get('zh',''), P(wt.get('pinyin'))) + p(wt.get('en',''), 'en'))
        if wt.get('scaffold_zh'):
            out.append('<ul class="scaffold">' + ''.join(f'<li>{esc(x)}</li>' for x in ([y for y in wt['scaffold_zh'].split('\n') if y.strip()] if isinstance(wt['scaffold_zh'], str) else wt['scaffold_zh'])) + '</ul>')
    out.append(stretch_reading(b.get('stretch_reading')))
    return '\n'.join(out)

def render_test(b):
    """闯关小挑战 (writing table V3). The script and the answers print only in the teacher key."""
    out = [h('h2', esc(b.get('title_zh', '')) + ' / ' + esc(b.get('title_en', '')))]
    for q in b.get('parts', []):
        out.append(f'<div class="ex" data-ex="t{esc(q["n"])}"><div class="exhead">{esc(q["n"])}. {esc(q.get("skill", ""))}{" · 拓展" if q.get("choice") else ""}</div>')
        out.append(zh_block(q['prompt_zh'], P(q.get('prompt_pinyin'))) + p(q.get('prompt_en', ''), 'en'))
        k = q['kind']
        if k == 'listen_circle':
            out.append('<ol>' + ''.join('<li><div class="opts">' + ''.join(f'<span class="opt">{han(o)}</span>' for o in r) + '</div></li>' for r in q['rows']) + '</ol>')
        elif k == 'read_match':
            # the right side is English (Book 1) or a Chinese answer about the 课文 (Books 2-4)
            out.append(table(['', ''], [[han(x['left']), (han if re.match('[“《]?[\u4e00-\u9fff]', q['pairs'][j]['right']) else esc)(q['pairs'][j]['right'])] for x, j in zip(q['pairs'], q['order'])]))
        elif k == 'speak':
            pys = q.get('stem_pinyin') or []
            out.append(''.join(zh_block(z, pys[j] if j < len(pys) else None) for j, z in enumerate(q.get('stem_zh') or [])))
        elif k == 'pinyin_write':
            out.append(table(['拼音', 'English', '汉字'], [[esc(w['answer_pinyin']), esc(w['en']), '＿' * 2 * len(w['answer'])] for w in q['words']]))
        elif k == 'write_sentences':
            for j, c in enumerate(q['cues'], 1):
                # the cue never prints in characters, which would give the answer away; Books 3 and 4 have no
                # Pinyin lines, so their cue is the English alone
                cue = (h('p', f'({j}) ' + esc(c['pinyin']), 'py') + p(c['en'], 'en') if c.get('pinyin')
                       else p(f'({j}) ' + c['en'], 'en'))
                out.append(cue + '<div class="wline"></div>')
        out.append('</div>')
    return '\n'.join(out)


RENDERERS = {
    'review': render_review, 'recite': render_recite, 'characters_core': render_chars,
    'vocabulary': render_vocab, 'text': render_text, 'culture': render_culture,
    'exercises': render_exercises, 'activity': render_activity, 'speaking': render_speaking,
    'i_can': render_ican, 'take_home': render_home, 'extension': render_extension,
    'unit_test': render_test,
}

def render_grammar(g):
    out = [h('h2', '句型 / Sentence pattern'), zh_block(g.get('pattern', '')),
           zh_block(g.get('note_zh', ''), P(g.get('note_pinyin'))), p(g.get('note_en', ''), 'en')]
    out.extend(zh_block(x.get('zh', ''), P(x.get('pinyin'))) for x in g.get('examples', []))
    return '<div class="block grammar">' + '\n'.join(out) + '</div>' + (render_grammar(g['also']) if g.get('also') else '')


def render_grammar_index(units):
    rows = [[esc(u['unit_number']), han(g['pattern']), han(g['examples'][0]['zh'])]
            for u in units if u.get('grammar_note') for g in (u['grammar_note'], u['grammar_note'].get('also')) if g]
    if not rows:
        return ''
    return ('<section class="appendix" data-backmatter="1">' + h('h2', '句型索引 / Sentence patterns')
            + table(['课', '句型', '例子'], rows) + '</section>')


def render_unit(u, band_no):
    CURRENT_UNIT[0] = u['unit_number']
    out = [f'<section class="unit" id="u{u["unit_number"]}" data-unit="{u["unit_number"]}">']
    out.append(f'<div class="unitno">第 {u["unit_number"]} 课 · Unit {u["unit_number"]}</div>')
    out.append(h('h1', esc(u.get('title_zh','')) + ' <span class="en">' + esc(u.get('title_en','')) + '</span>'))
    out.append(core_sentences(u))
    for b in u.get('blocks', []):
        fn = RENDERERS.get(b.get('type'))
        if fn:
            out.append(f'<div class="block {esc(b.get("type"))}">' + fn(b) + '</div>')
            rc = next((x.get('radical_corner') for x in u['blocks'] if x['type'] == 'extension'), None)
            if b.get('type') == 'characters_core' and rc:
                out.append('<div class="block radical-core">' + render_radical(rc) + '</div>')
            if b.get('type') == 'text' and u.get('grammar_note'):
                out.append(render_grammar(u['grammar_note']))
    out.append('</section>')
    return '\n'.join(out)

def render_appendix(ap):
    out = ['<section class="appendix" data-backmatter="1">', h('h1', '附录 / Appendix')]
    def chars_table(items, title, extra=True):
        out.append(h('h2', title))
        if extra:
            out.append(table(['#', '字', '拼音', 'English', '画', '部首', '课'], [[esc(x.get('n',''))] + pair(x.get('character',''), x.get('pinyin','')) + [esc(x.get('meaning_en','')), esc(x.get('strokes','')), radical_html(x.get('radical',''), x.get('character')), esc(x.get('unit',''))] for x in items]))
        else:
            out.append(table(['#', '字', '拼音', '词', '拼音', '课'], [[esc(x.get('n',''))] + pair(x.get('character',''), x.get('pinyin',''))
                                                               + pair(x.get('word',''), x.get('word_pinyin','')) + [esc(x.get('unit',''))] for x in items]))
    chars_table(ap.get('core_characters', []), '会写字')
    chars_table(ap.get('extension_characters', []), '拓展字')
    chars_table(ap.get('recognise_characters', []), '会认字', extra=False)
    vi = ap.get('vocabulary_index', [])
    if vi:
        out.append(h('h2', '词语索引'))
        out.append(table(['词', '拼音', 'English', '层级', '课'], [pair(x.get('word',''), x.get('pinyin','')) + [esc(x.get('meaning_en','')), f'<span class="tier">{esc(TIER_ZH.get(x.get("tier",""), x.get("tier","")))}</span>', esc(','.join(str(u) for u in x.get('units', [])))] for x in vi]))
    poems = ap.get('poems', [])
    if poems:
        out.append(h('h2', '诵读篇目'))
        out.append(table(['课', '篇名', 'English', '作者', '朝代'], [[esc(x.get('unit','')), esc(x.get('title_zh','')), esc(x.get('title_en','')), esc(x.get('author','')), esc(x.get('dynasty',''))] for x in poems]))
    rc = ap.get('radical_corners', [])
    if rc:
        out.append(h('h2', '部首'))
        out.append(table(['课', '部首', '同族字'], [[esc(x.get('unit','')), radical_html(x.get('radical',''), family=x.get('family')), esc(' '.join(x.get('family', [])))] for x in rc]))
    ss = ap.get('s_support_index', [])
    if ss:
        out.append(h('h2', '带拼音的字'))
        out.append(table(['课', '字'], [[esc(x.get('unit','')),
            ' · '.join('<span>' + both(c, x["pinyin"][i]) + '</span>' if x.get('pinyin') and i < len(x['pinyin']) else esc(c)
                       for i, c in enumerate(x.get('characters', [])))] for x in ss]))
    tot = ap.get('totals')
    if tot:
        out.append(h('h2', '总计'))
        out.append(table(['项', '数'], [[esc(k), esc(v)] for k, v in tot.items()]))
    out.append('</section>')
    return '\n'.join(out)

def render_back_review(rv):
    out = ['<section class="backreview">', h('h1', '复习 / Review')]
    out.append(h('h2', esc(rv.get('title_zh','')) + ' · ' + esc(rv.get('title_en',''))))
    for b in rv.get('blocks', []):
        t = b.get('type')
        if t == 'review':
            out.append(render_review(b))
        elif t == 'recite_index':
            out.append(h('h2', '诵读'))
            out.append(table(['课', '篇名', 'English', '作者'], [[esc(x.get('unit','')), esc(x.get('title_zh','')), esc(x.get('title_en','')), esc(x.get('author',''))] for x in b.get('items', [])]))
        elif t == 'character_recall':
            out.append(h('h2', '字词回想'))
            out.append(table(['课', '题目', '会写', '拓展'], [[esc(x.get('unit','')), esc(x.get('title_zh','')), esc(''.join(x.get('core', []))), esc(''.join(x.get('extension', [])))] for x in b.get('rows', [])]))
        elif t == 'vocabulary_review':
            out.append(h('h2', '词语复习'))
            if b.get('say_task'):
                out.append(zh_block(b['say_task'].get('zh',''), P(b['say_task'].get('pinyin'))) + p(b['say_task'].get('en',''), 'en'))
            for u in b.get('units', []):
                out.append(h('h3', esc(u.get('title_zh',''))))
                out.append(table(['词', '拼音'], [pair(w.get('word',''), w.get('pinyin','')) for w in u.get('words', [])]))
        elif t == 'i_can':
            out.append(render_ican(b))
        elif t == 'self_check':
            out.append(render_self_check(b))
    out.append('</section>')
    return '\n'.join(out)

CSS = """
@font-face { font-family: "CFCSKai"; src: url("../design/fonts/KAI_FONT_FILE") format("truetype"); }
@page { size: A4; margin: 18mm 16mm; }
* { box-sizing: border-box; }
body { max-width: 46rem; margin: 0 auto; padding: 2rem 1.4rem 4rem; color: #111; background: #fff;
       font-family: "CFCSKai", "KaiTi", "STKaiti", serif; line-height: 1.75; font-size: 16px; }
h1 { font-size: 1.9rem; line-height: 1.3; margin: 2.2rem 0 1rem; }
h2 { font-size: 1.35rem; margin: 2rem 0 .7rem; border-bottom: 1px solid #ddd; padding-bottom: .2rem; }
h3 { font-size: 1.08rem; margin: 1.2rem 0 .4rem; }
p { margin: .35rem 0; }
.zh { font-size: 1.06rem; }
.zhnote { color: #444; font-size: .95rem; }
.py, .pinyin, .cpy, rt, [lang="zh-Latn-pinyin"] { font-family: "Andika", "Noto Sans", "DejaVu Sans", "CFCSKai", sans-serif; }
.py { color: #555; font-size: .9rem; margin: -.1rem 0 .7rem; }
.en { color: #333; font-size: .94rem; font-family: "Andika", "Noto Sans", "DejaVu Sans", "CFCSKai", sans-serif; }
.small { color: #444; font-size: .88rem; }
.meta { color: #666; font-size: .85rem; }
.example { margin-top: .4rem; }
.turn { margin: .5rem 0 .1rem; }
.speaker { font-weight: 600; }
table { border-collapse: collapse; width: 100%; margin: .6rem 0 1rem; font-size: .9rem; }
th, td { border-bottom: 1px solid #ddd; padding: .28rem .35rem; text-align: left; vertical-align: top; }
th { background: #f5f5f5; font-weight: 600; }
.cards { display: flex; flex-wrap: wrap; gap: .5rem; }
.card { border: 1px solid #ddd; padding: .6rem .7rem; flex: 1 1 14rem; max-width: 16rem; vertical-align: top; }
.card.small { flex: 0 1 9rem; max-width: 10rem; }
.char { font-size: 2.1rem; line-height: 1.1; }
.pinyin { color: #555; font-size: .9rem; }
.boxes { display: flex; flex-wrap: wrap; gap: .3rem; margin: .4rem 0 .8rem; }
.box { border: 1px solid #bbb; padding: .15rem .45rem; font-size: 1.15rem; }
.ex { margin: .9rem 0 1.2rem; padding-bottom: .6rem; border-bottom: 1px dotted #ddd; }
.exhead { font-weight: 600; color: #333; font-size: .9rem; }
.stem { margin-left: .6rem; }
.opts { margin: .3rem 0 .3rem .6rem; }
.opt { display: inline-block; border: 1px solid #ddd; padding: .1rem .4rem; margin: .15rem .25rem .15rem 0; }
.ans { color: #555; font-size: .9rem; }
.must { font-weight: 600; }
.tier { white-space: nowrap; }
.ican { padding-left: 1.2rem; }
.endtext { text-align: center; color: #666; font-size: .85rem; letter-spacing: .08em; margin: 1rem 0 .6rem; border-top: 1px solid #bbb; padding-top: .4rem; }
.skill { font-weight: 400; color: #555; border: 1px solid #ccc; border-radius: 3px; padding: 0 .3rem; font-size: .8rem; }
.wline { border-bottom: 1px solid #999; height: 2.1rem; margin: .1rem 0 .3rem .6rem; }
.drawbox { border: 1px solid #999; height: 6rem; margin: .4rem 0 .3rem .6rem; }
.opt .cpy { display: block; font-size: .7rem; color: #555; text-align: center; }
.draftbanner { border: 2px solid #b00; color: #b00; padding: .5rem .8rem; margin: 0 0 1rem; font-size: .9rem; }
.scaffold { color: #333; }
.register, .stretch { border: 1px solid #ccc; padding: .2rem .8rem .5rem; margin: .8rem 0; }
.stretch { border-style: dashed; }
table.reg td:first-child { width: 7.5rem; }
.radical { font-size: 2rem; }
.unit, .appendix, .backreview, .answerkey { page-break-before: always; }
.unit:first-of-type { page-break-before: auto; }
.front { page-break-after: always; }
.unitno { color: #666; font-size: .9rem; letter-spacing: .05em; }
.chips { display: flex; flex-wrap: wrap; gap: .3rem; margin: .3rem 0 .8rem; }
.chip { border: 1px solid #ddd; padding: .05rem .4rem; font-size: 1.02rem; }
.cpy { display: block; font-size: .7rem; color: #555; text-align: center; }
/* one reading a character, always .7rem (the size of the small pinyin under a tile); the open leading keeps a
   line that carries readings as deep as one that does not */
ruby rt { font-size: .7rem; color: #555; line-height: 1; font-weight: 400; }
.readings p, .readings li, .readings td, .readings th, .readings .exhead, .readings .meta, .readings .small, .readings .opt { line-height: 2.15; }
.readings p.py, .readings p.en, .readings div.py { line-height: 1.6; }
.readings p.en { line-height: 2; }
.readings h1, .readings h2, .readings h3 { line-height: 1.9; }
.sightcards { display: flex; flex-wrap: wrap; gap: .4rem; margin: .4rem 0 .8rem; }
.readings table.lexicon td { line-height: 1.5; }
table td:first-child { white-space: nowrap; }
.sightcard { flex: 0 0 7rem; border: 1px solid #ddd; padding: .4rem .3rem; text-align: center; line-height: 1.35; break-inside: avoid; }
.sightcard .sw { font-size: 1.02rem; margin-top: .25rem; border-top: 1px dotted #ddd; padding-top: .2rem; }
.sightcard .sw .en { font-size: .75rem; line-height: 1.25; }
.wordtile .char { white-space: nowrap; }
.wordtile .en { font-size: .75rem; line-height: 1.25; }
.boxes.sight .box { border-style: dashed; }
table.lexicon td { font-size: 1.05rem; }
.toc a { color: #111; text-decoration: none; }
.toc li { margin: .2rem 0; }
@media print { body { max-width: none; padding: 0; font-size: 11.5pt; } .card, .ex, tr { break-inside: avoid; page-break-inside: avoid; } h1, h2, h3 { break-after: avoid; page-break-after: avoid; } a { color: #000; text-decoration: none; } .unit, .appendix, .backreview { page-break-before: always; } }
"""

def page(title, body, band=None):
    """A finished page. With a band, the readings go on here, over the whole page in print order."""
    if band:
        body = readings_on(body, band)
    cls = ' class="readings"' if band else ''
    css = CSS.replace('KAI_FONT_FILE', KAI_FONT_FILE)
    return f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><style>{css}</style></head><body{cls}>{body}</body></html>'

def main():
    teacher_only = '--teacher' in sys.argv[1:]
    books = []
    for b in BANDS:
        CURRENT_BAND[0] = b
        d = json.load(open(os.path.join(BASE, f'content_b{b}.json')))
        bd = d['bands'][0]
        body = ([f'<div class="draftbanner">{esc(os.environ["R5_DRAFT_BANNER"])}</div>'] if os.environ.get('R5_DRAFT_BANNER') else [])
        body += [f'<div class="front"><div class="unitno">CFCS Chinese · Book {b}</div>',
                f'<h1>{esc(bd.get("band_name_zh",""))} <span class="en">{esc(bd.get("band_name_en",""))}</span></h1>',
                p(d.get('series_title_zh','CFCS Chinese'), 'en')]
        units = bd.get('units', [])
        body.append('<div class="toc"><h2>目录</h2><ol>')
        for u in units:
            body.append(f'<li><a href="#u{u["unit_number"]}">{esc(u.get("title_zh",""))} · {esc(u.get("title_en",""))}</a></li>')
        body.append('</ol></div></div>')
        body.append(render_front(bd.get('front_matter', {})))
        for u in units:
            body.append(render_unit(u, b))
        body.append(render_appendix(bd.get('back_matter', {}).get('appendix', {})))
        body.append(render_grammar_index(units))
        body.append(render_back_review(bd.get('back_matter', {}).get('review', {})))
        fn = f'book{b}.html'
        open(os.path.join(OUT, fn), 'w').write(page(f'CFCS Book {b}', '\n'.join(body), b))
        books.append((b, fn, len(units), sum(len(u.get('blocks', [])) for u in units)))
        print('wrote', fn, 'units', len(units), 'blocks', sum(len(u.get('blocks', [])) for u in units))
        if teacher_only:
            tfn = f'book{b}_teacher.html'
            tbody = list(body) + [render_answer_key(b, units)]
            open(os.path.join(OUT, tfn), 'w').write(page(f'CFCS Book {b} - teacher', '\n'.join(tbody), b))
            print('wrote', tfn, '(teacher key)')
    idx = ['<div class="front"><div class="unitno">CFCS Chinese</div><h1>读本 / Reader</h1>',
           p('A minimal reading edition generated from content_b1..b4.json. Four books, 32 units, 384 blocks. Student edition: no answers. Teacher key: python3 render_r5.py --teacher.', 'en'),
           '<ul class="toc">']
    if len(BANDS) < 4:
        print('partial render: regenerated book(s)', BANDS, '- index.html left untouched')
        return
    for b, fn, nu, nb in books:
        idx.append(f'<li><a href="{fn}">Book {b}</a> — {nu} units, {nb} blocks</li>')
    idx.append('</ul></div>')
    open(os.path.join(OUT, 'index.html'), 'w').write(page('CFCS Reader', '\n'.join(idx)))
    print('wrote index.html')

if __name__ == '__main__':
    main()
