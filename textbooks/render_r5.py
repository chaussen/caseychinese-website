#!/usr/bin/env python3
# Render a minimal readable edition from content_b1..b4.json.
import json, os, html, re, random, sys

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
    if text_block.get('form') == 'prose':
        return bool(text_block.get('paragraphs_pinyin'))
    return any(t.get('line_pinyin') for t in text_block.get('turns') or [])

CURRENT_BAND = [1]
CURRENT_BOOK = [None]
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
    rng = random.Random(f'cfcs-r6-{CURRENT_BAND[0]}-{CURRENT_UNIT[0]}-{item.get("n")}')
    offset = rng.randrange(1, len(rights))
    rotated = rights[offset:] + rights[:offset]
    return [{'left': x.get('left', ''), 'right': r} for x, r in zip(pairs, rotated)]

def esc(s):
    return html.escape(str(s if s is not None else ''))

def h(tag, text, cls=None):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c}>{text}</{tag}>'

def p(text, cls=None):
    return h('p', esc(text), cls)

def pyline(text):
    if not text:
        return ''
    return f'<p class="py">{esc(text)}</p>'

# Round 6 (M2): from Band 3 the 课文 prints no pinyin line, so a supported (S)
# character - one the book uses but has not taught as W or R - carries its own
# reading as ruby at the point of use. The sets are rebuilt per unit in render_unit.
SUP = {'chars': set(), 'py': {}}
HANCH = re.compile(r'[\u4e00-\u9fff]')


def ruby_html(text):
    out = []
    for ch in text:
        if ch in SUP['chars'] and SUP['py'].get(ch):
            out.append(f'<ruby>{esc(ch)}<rt>{esc(SUP["py"][ch])}</rt></ruby>')
        else:
            out.append(esc(ch))
    return ''.join(out)


def zh_block(zh, py=None, ruby=False):
    out = f'<p class="zh">{ruby_html(zh)}</p>' if (ruby and SUP['chars']) else p(zh, 'zh')
    if py:
        out += pyline(py)
    return out

def table(headers, rows, cls=''):
    out = [f'<table class="{cls}">', '<thead><tr>']
    out += [f'<th>{esc(x)}</th>' for x in headers]
    out += ['</tr></thead><tbody>']
    for r in rows:
        out.append('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>')
    out += ['</tbody></table>']
    return '\n'.join(out)

def charboxes(chars):
    return '<div class="boxes">' + ''.join(f'<span class="box">{esc(c)}</span>' for c in chars) + '</div>'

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
        out.append(table(['', '拼音', 'English'], [[esc(x.get('zh','')), esc(x.get('pinyin','')), esc(x.get('en',''))] for x in cv]))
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
        rows = [[esc(x.get('zh','')), esc(x.get('pinyin',''))] for x in ip.get('rows', [])]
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
    out.append('</section>')
    return '\n'.join(out)

def render_review(b):
    out = [h('h2', '复习 / Review')]
    if b.get('read_chars'):
        out.append(h('h3', '读一读'))
        out.append(charboxes(b['read_chars']))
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
            chips.append(f'<span class="chip">{esc(w)}' + (f'<span class="cpy">{esc(py)}</span>' if py else '') + '</span>')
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
    meta = ' · '.join(x for x in [b.get('author',''), b.get('dynasty',''), b.get('kind','')] if x)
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
    if et.get('zh'):
        out.append(p(et['zh'], 'small'))
    if et.get('en'):
        out.append(p(et['en'], 'en small'))
    comps = c.get('compounds', [])
    if comps:
        out.append('<div class="small">' + '<br>'.join(f'{esc(x.get("word",""))} {esc(x.get("pinyin",""))} {esc(x.get("meaning_en",""))}' for x in comps) + '</div>')
    ex = c.get('example_sentence') or {}
    if ex.get('zh'):
        out.append(p(ex['zh'], 'example') + pyline(ex.get('pinyin')))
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

def render_chars(b):
    out = [h('h2', '写字 / Characters')]
    cards = b.get('cards', [])
    out.append('<div class="cards">')
    for c in cards:
        out.append('<div class="card">')
        out.append(f'<div class="char">{esc(c.get("character",""))}</div>')
        out.append(f'<div class="pinyin">{esc(c.get("pinyin",""))}</div>')
        out.append(f'<div>{esc(c.get("meaning_en",""))}</div>')
        out.append(f'<div class="meta">{esc(c.get("stroke_count",""))}画 · 部首 {esc(c.get("radical",""))}</div>')
        out.extend(card_detail(c))
        out.append('</div>')
    out.append('</div>')
    if b.get('recognise_row'):
        out.append(h('h3', '认一认 / Recognise'))
        out.append(charboxes(b['recognise_row']))
    return '\n'.join(out)

def render_vocab(b):
    out = [h('h2', '词语 / Vocabulary')]
    rows = [[esc(r.get('word','')), esc(r.get('pinyin','')), esc(r.get('meaning_en','')), f'<span class="tier">{esc(TIER_ZH.get(r.get("tier",""), r.get("tier","")))}</span>'] for r in b.get('rows', [])]
    out.append(table(['词', '拼音', 'English', '层级'], rows))
    if b.get('must_know'):
        out.append(p('必会：' + '、'.join(b['must_know']), 'must'))
    return '\n'.join(out)

def render_text(b):
    out = [h('h2', '课文 / Text')]
    out.append(h('h3', esc(b.get('title_zh',''))))
    st = b.get('setting')
    if st:
        out.append(zh_block(st.get('zh',''), None) + p(st.get('en',''), 'en'))
    show_py = render_text_pinyin(CURRENT_BAND[0], b)
    if b.get('paragraphs_zh'):
        pys = b.get('paragraphs_pinyin') or []
        for i, z in enumerate(b['paragraphs_zh']):
            out.append(zh_block(z, pys[i] if i < len(pys) and show_py else None, ruby=not show_py))
    for t in b.get('turns', []) or []:
        line = ruby_html(t.get("line_zh","")) if (not show_py and SUP['chars']) else esc(t.get("line_zh",""))
        out.append(f'<p class="turn"><span class="speaker">{esc(t.get("speaker_zh",""))}</span>：{line}</p>')
        if t.get('line_pinyin') and show_py:
            out.append(pyline(t['line_pinyin']))
    out.append('<p class="endtext">课文完 · End of text</p>')
    if b.get('after_tasks'):
        out.append(h('h3', '课文问题 / Questions about the text'))
    for i, q in enumerate(b.get('after_tasks', []), 1):
        out.append(zh_block(f'{i}. {q.get("zh","")}', None) + p(q.get('en',''), 'en'))
    return '\n'.join(out)

def render_culture(b):
    out = [h('h2', '文化 / Culture')]
    out.append(zh_block(b.get('body_zh',''), b.get('body_pinyin')))
    if b.get('body_en'):
        out.append(p(b['body_en'], 'en'))
    terms = b.get('terms', [])
    if terms:
        out.append(h('h3', '词语'))
        out.append(table(['词', '拼音', 'English'], [[esc(x.get('zh','')), esc(x.get('pinyin','')), esc(x.get('en',''))] for x in terms]))
    gl = b.get('glossed', []) or []
    if gl:
        out.append(table(['词', '拼音', 'English'], [[esc(x.get('zh','')), esc(x.get('pinyin','')), esc(x.get('en',''))] for x in gl]))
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


def purpose_line(item):
    code = item.get('purpose')
    if not code:
        return ''
    s = f'Purpose: {PURPOSE_EN.get(code, code)}'
    if item.get('follows'):
        s += f'; builds on item {item["follows"]}'
    return p(s, 'small')
TIER_ZH = {'core': '核心', 'L': '拓展'}

def render_exercises(b):
    out = [h('h2', '练习 / Exercises')]
    for i in b.get('items', []):
        out.append('<div class="ex">')
        label = i.get('label_zh') or KIND_ZH.get(i.get('kind', ''), i.get('kind', ''))
        out.append(f'<div class="exhead">{esc(i.get("n",""))}. {esc(label)} · {esc(STREAM_ZH.get(i.get("stream",""), i.get("stream","")))} · <span class="skill">{esc(skill_of(i))}</span></div>')
        out.append(zh_block(i.get('prompt_zh',''), i.get('prompt_pinyin')) + p(i.get('prompt_en',''), 'en'))
        if i.get('stem_zh'):
            stems = i['stem_zh'] if isinstance(i['stem_zh'], list) else [i['stem_zh']]
            spy = i.get('stem_pinyin') or []
            for k, s in enumerate(stems):
                if isinstance(s, list):
                    # reorder: a list of word tokens, shown as separate tiles
                    out.append('<div class="opts">' + ''.join(f'<span class="opt">{esc(w)}</span>' for w in s) + '</div>')
                else:
                    out.append(f'<p class="stem">· {esc(s)}</p>')
                if k < len(spy) and spy[k]:
                    out.append(f'<p class="py stem">{esc(spy[k])}</p>')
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
            out.append(p(f'【{esc(ps.get("label_zh") or "")}】', 'stem'))
            for x in paras:
                out.append(p(x, 'stem'))
        if i.get('questions_zh'):
            qs = i['questions_zh'] if isinstance(i['questions_zh'], list) else [i['questions_zh']]
            qpy = i.get('questions_pinyin') or []
            for k, q in enumerate(qs):
                out.append(p('? ' + esc(q), 'stem'))
                if k < len(qpy) and qpy[k]:
                    out.append(f'<p class="py stem">{esc(qpy[k])}</p>')
        for q in i.get('questions_en') or []:
            out.append(f'<p class="stem en">? {esc(q)}</p>')
            out.append('<div class="wline"></div>')
        if i.get('options'):
            opy = i.get('options_pinyin') or []
            tiles = []
            for k, x in enumerate(i['options']):
                sub = f'<span class="cpy">{esc(opy[k])}</span>' if k < len(opy) and opy[k] else ''
                tiles.append(f'<span class="opt">{esc(x)}{sub}</span>')
            out.append('<div class="opts">' + ''.join(tiles) + '</div>')
        if i.get('kind') == 'draw_label':
            out.append('<div class="drawbox"></div><div class="wline"></div>')
        if i.get('pairs'):
            rows = i['pairs'] if TEACHER[0] else student_pairs(i)
            out.append(table(['', ''], [[esc(x.get('left','')), esc(x.get('right',''))] for x in rows]))
        # The listening script and every marking field live only in the teacher
        # edition's answer key. Printing them under an item leaks the item.
        out.append('</div>')
    return '\n'.join(out)


def render_answer_key(band_no, units):
    """Teacher-only key: one block per unit, stored match order, full scripts."""
    out = ['<section class="answerkey">', h('h1', '答案 / Teacher answer key'),
           p(f'CFCS Chinese · Book {band_no} — keep this edition out of student hands.', 'en')]
    for u in units:
        out.append(h('h2', f'第 {u["unit_number"]} 课 · {esc(u.get("title_zh",""))}'))
        for blk in u.get('blocks', []):
            if blk.get('type') == 'activity' and blk.get('teacher_claims'):
                out.append(f'<div class="ex"><div class="exhead">活动：{esc(blk.get("title_zh",""))}</div>')
                out.append(table(['老师读', '谁说的', '答案'], [[esc(c['claim_zh']), esc(c['source_zh']), esc(c['answer_zh'])]
                                                        for c in blk['teacher_claims']]))
                out.append('</div>')
            if blk.get('type') != 'exercises':
                continue
            for i in blk.get('items', []):
                out.append(f'<div class="ex"><div class="exhead">{esc(i.get("n",""))}. {esc(KIND_ZH.get(i.get("kind",""), i.get("kind","")))}</div>')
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
    out.append('</section>')
    return '\n'.join(out)

def render_activity(b):
    out = [h('h2', '活动 / Activity')]
    out.append(h('h3', esc(b.get('title_zh','')) + ' · ' + esc(b.get('title_en',''))))
    for s in b.get('steps', []):
        if isinstance(s, dict):
            out.append(zh_block(s.get('zh',''), None) + p(s.get('en',''), 'en'))
        else:
            out.append(p('· ' + esc(s)))
    sm = b.get('say_model')
    if sm:
        out.append(h('h3', '说一说'))
        out.append(zh_block(sm.get('zh',''), sm.get('pinyin')) + p(sm.get('en',''), 'en'))
    mn = b.get('minimum')
    if mn:
        if isinstance(mn, dict):
            out.append(p('最低要求：' + mn.get('zh',''), 'small') + (p('Minimum: ' + mn['en'], 'en small') if mn.get('en') else ''))
        else:
            out.append(h('p', '最低要求：' + fmt_answer(mn), 'small'))
    return '\n'.join(out)

def render_speaking(b):
    m = b.get('model', {})
    out = [h('h2', '口语 / Speaking')]
    out.append(zh_block(m.get('zh',''), m.get('pinyin')) + p(m.get('en',''), 'en'))
    return '\n'.join(out)

def render_ican(b):
    out = [h('h2', '这一课我会 / I can')]
    out.append('<ul class="ican">' + ''.join(
        f'<li>{esc(s.get("zh",""))}'
        + (f'<div class="py">{esc(s["pinyin"])}</div>' if s.get('pinyin') else '')
        + f'<br><span class="en">{esc(s.get("en",""))}</span></li>'
        for s in b.get('statements', [])) + '</ul>')
    if b.get('closing_line_zh'):
        out.append(p(b['closing_line_zh'], 'small'))
    return '\n'.join(out)

def render_home(b):
    out = [h('h2', '带回家 / Take home')]
    for tr in b.get('tracks', []):
        st = tr.get('stream', '')
        out.append(h('h3', esc(TRACK_LABEL.get(st, st))))
        rows = []
        for d in tr.get('days', []):
            zh = esc(d.get('task_zh',''))
            if d.get('task_pinyin'):
                zh += f'<div class="py">{esc(d["task_pinyin"])}</div>'
            rows.append([esc(d.get('day','')), zh, esc(d.get('task_en',''))])
        out.append(table(['Day', '任务', 'English'], rows))
    return '\n'.join(out)

def render_extension(b):
    out = [h('h2', '拓展 / Extension')]
    cards = b.get('cards', [])
    if cards:
        out.append('<div class="cards">')
        for c in cards:
            out.append(f'<div class="card small"><div class="char">{esc(c.get("character",""))}</div><div class="pinyin">{esc(c.get("pinyin",""))}</div><div>{esc(c.get("meaning_en",""))}</div>')
            out.extend(card_detail(c))
            out.append('</div>')
        out.append('</div>')
    rc = b.get('radical_corner')
    if rc:
        out.append(h('h3', '部首 / Radical'))
        out.append(f'<div class="radical">{esc(rc.get("radical",""))}</div>')
        out.append(zh_block(rc.get('explain_zh',''), None) + p(rc.get('explain_en',''), 'en'))
        fam = rc.get('family', [])
        if fam:
            out.append('<div class="small">' + ' · '.join(f'{esc(x.get("character",""))} {esc(x.get("pinyin",""))} {esc(x.get("meaning_en",""))}' for x in fam) + '</div>')
    rd = b.get('reading')
    if rd:
        out.append(h('h3', '拓展阅读 · ' + esc(rd.get('title_zh',''))))
        pys = rd.get('paragraphs_pinyin') or []
        for i, z in enumerate(rd.get('paragraphs_zh', [])):
            out.append(zh_block(z, pys[i] if i < len(pys) else None, ruby=not pys))
        if rd.get('after_tasks'):
            out.append('<p class="endtext">阅读完 · End of reading</p>')
            out.append(h('h3', '阅读问题 / Questions about the reading'))
        for i, q in enumerate(rd.get('after_tasks', []), 1):
            out.append(zh_block(f'{i}. {q.get("zh","")}', None) + p(q.get('en',''), 'en'))
        nt = rd.get('notes')
        if nt:
            out.extend(zh_en_list(nt if isinstance(nt, list) else [nt]))
    wt = b.get('writing_task')
    if wt:
        out.append(h('h3', '写一写 / Writing'))
        out.append(zh_block(wt.get('zh',''), None) + p(wt.get('en',''), 'en'))
        if wt.get('scaffold_zh'):
            out.append('<ul class="scaffold">' + ''.join(f'<li>{esc(x)}</li>' for x in wt['scaffold_zh']) + '</ul>')
    return '\n'.join(out)

RENDERERS = {
    'review': render_review, 'recite': render_recite, 'characters_core': render_chars,
    'vocabulary': render_vocab, 'text': render_text, 'culture': render_culture,
    'exercises': render_exercises, 'activity': render_activity, 'speaking': render_speaking,
    'i_can': render_ican, 'take_home': render_home, 'extension': render_extension,
}

_PROG = None


def set_support(u, band_no, d):
    """Characters of this unit that are neither W nor R (nor outside the strict reading)."""
    global _PROG
    if _PROG is None:
        _PROG = json.load(open(os.path.join(BASE, 'character_progression_v2.json')))['characters']
    n = u['unit_number']
    W = {c['character'] for c in _PROG if (c['band'], c['unit']) <= (band_no, n)}
    R = set((d.get('assumed_prior_recognise') or {}).get('characters', ''))
    for uu in d['bands'][0]['units']:
        if uu['unit_number'] <= n:
            for b in uu['blocks']:
                if b['type'] == 'characters_core':
                    R |= set(b['recognise_row'])
    py = {}
    try:
        py.update(json.load(open(os.path.join(BASE, 'support_pinyin.json'))))
        py.update(json.load(open(os.path.join(BASE, 'instruction_pinyin.json'))))
    except Exception:
        pass
    # a word the unit itself teaches carries its own row reading
    for b in u['blocks']:
        if b['type'] == 'vocabulary':
            for r in b['rows']:
                chs = HANCH.findall(r['word']); syl = (r.get('pinyin') or '').split()
                if len(chs) == len(syl):
                    for c, sy in zip(chs, syl):
                        py.setdefault(c, sy)
    SUP['py'] = py
    SUP['chars'] = set() if band_no < 3 else {c for c in py if c not in W | R}


def render_unit(u, band_no):
    set_support(u, band_no, CURRENT_BOOK[0])
    CURRENT_UNIT[0] = u['unit_number']
    out = [f'<section class="unit" id="u{u["unit_number"]}">']
    out.append(f'<div class="unitno">第 {u["unit_number"]} 课 · Unit {u["unit_number"]}</div>')
    out.append(h('h1', esc(u.get('title_zh','')) + ' <span class="en">' + esc(u.get('title_en','')) + '</span>'))
    for b in u.get('blocks', []):
        fn = RENDERERS.get(b.get('type'))
        if fn:
            out.append(f'<div class="block {esc(b.get("type"))}">' + fn(b) + '</div>')
    out.append('</section>')
    return '\n'.join(out)

def render_appendix(ap):
    out = ['<section class="appendix">', h('h1', '附录 / Appendix')]
    def chars_table(items, title, extra=True):
        out.append(h('h2', title))
        if extra:
            out.append(table(['#', '字', '拼音', 'English', '画', '部首', '课'], [[esc(x.get('n','')), esc(x.get('character','')), esc(x.get('pinyin','')), esc(x.get('meaning_en','')), esc(x.get('strokes','')), esc(x.get('radical','')), esc(x.get('unit',''))] for x in items]))
        else:
            out.append(table(['#', '字', '课'], [[esc(x.get('n','')), esc(x.get('character','')), esc(x.get('unit',''))] for x in items]))
    chars_table(ap.get('core_characters', []), '会写字')
    chars_table(ap.get('extension_characters', []), '拓展字')
    chars_table(ap.get('recognise_characters', []), '会认字', extra=False)
    vi = ap.get('vocabulary_index', [])
    if vi:
        out.append(h('h2', '词语索引'))
        out.append(table(['词', '拼音', 'English', '层级', '课'], [[esc(x.get('word','')), esc(x.get('pinyin','')), esc(x.get('meaning_en','')), f'<span class="tier">{esc(TIER_ZH.get(x.get("tier",""), x.get("tier","")))}</span>', esc(','.join(str(u) for u in x.get('units', [])))] for x in vi]))
    poems = ap.get('poems', [])
    if poems:
        out.append(h('h2', '诵读篇目'))
        out.append(table(['课', '篇名', 'English', '作者', '朝代'], [[esc(x.get('unit','')), esc(x.get('title_zh','')), esc(x.get('title_en','')), esc(x.get('author','')), esc(x.get('dynasty',''))] for x in poems]))
    rc = ap.get('radical_corners', [])
    if rc:
        out.append(h('h2', '部首'))
        out.append(table(['课', '部首', '同族字'], [[esc(x.get('unit','')), esc(x.get('radical','')), esc(' '.join(x.get('family', [])))] for x in rc]))
    ss = ap.get('s_support_index', [])
    if ss:
        out.append(h('h2', '带拼音的字'))
        out.append(table(['课', '字'], [[esc(x.get('unit','')),
            ' · '.join(f'{esc(c)} {esc(x["pinyin"][i])}' if x.get('pinyin') and i < len(x['pinyin']) else esc(c)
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
                out.append(zh_block(b['say_task'].get('zh',''), None) + p(b['say_task'].get('en',''), 'en'))
            for u in b.get('units', []):
                out.append(h('h3', esc(u.get('title_zh',''))))
                out.append(table(['词', '拼音'], [[esc(w.get('word','')), esc(w.get('pinyin',''))] for w in u.get('words', [])]))
        elif t == 'i_can':
            out.append(render_ican(b))
    out.append('</section>')
    return '\n'.join(out)

CSS = """
@page { size: A4; margin: 18mm 16mm; }
* { box-sizing: border-box; }
body { max-width: 46rem; margin: 0 auto; padding: 2rem 1.4rem 4rem; color: #111; background: #fff;
       font-family: "Noto Serif CJK SC", "Songti SC", "SimSun", serif; line-height: 1.75; font-size: 16px; }
h1 { font-size: 1.9rem; line-height: 1.3; margin: 2.2rem 0 1rem; }
h2 { font-size: 1.35rem; margin: 2rem 0 .7rem; border-bottom: 1px solid #ddd; padding-bottom: .2rem; }
h3 { font-size: 1.08rem; margin: 1.2rem 0 .4rem; }
p { margin: .35rem 0; }
.zh { font-size: 1.06rem; }
.py { color: #555; font-size: .9rem; margin: -.1rem 0 .7rem; }
.en { color: #333; font-size: .94rem; }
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
.radical { font-size: 2rem; }
.unit, .appendix, .backreview, .answerkey { page-break-before: always; }
.unit:first-of-type { page-break-before: auto; }
.front { page-break-after: always; }
.unitno { color: #666; font-size: .9rem; letter-spacing: .05em; }
.chips { display: flex; flex-wrap: wrap; gap: .3rem; margin: .3rem 0 .8rem; }
.chip { border: 1px solid #ddd; padding: .05rem .4rem; font-size: 1.02rem; }
.cpy { display: block; font-size: .7rem; color: #555; text-align: center; }
ruby rt { font-size: .55em; color: #555; }
table.lexicon td { font-size: 1.05rem; }
.toc a { color: #111; text-decoration: none; }
.toc li { margin: .2rem 0; }
@media print { body { max-width: none; padding: 0; font-size: 11.5pt; } .card, .ex, tr { break-inside: avoid; page-break-inside: avoid; } h1, h2, h3 { break-after: avoid; page-break-after: avoid; } a { color: #000; text-decoration: none; } .unit, .appendix, .backreview { page-break-before: always; } }
"""

def page(title, body):
    return f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'

def main():
    teacher_only = '--teacher' in sys.argv[1:]
    books = []
    for b in BANDS:
        CURRENT_BAND[0] = b
        d = json.load(open(os.path.join(BASE, f'content_b{b}.json')))
        bd = d['bands'][0]
        CURRENT_BOOK[0] = d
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
        body.append(render_back_review(bd.get('back_matter', {}).get('review', {})))
        fn = f'book{b}.html'
        open(os.path.join(OUT, fn), 'w').write(page(f'CFCS Book {b}', '\n'.join(body)))
        books.append((b, fn, len(units), sum(len(u.get('blocks', [])) for u in units)))
        print('wrote', fn, 'units', len(units), 'blocks', sum(len(u.get('blocks', [])) for u in units))
        if teacher_only:
            tfn = f'book{b}_teacher.html'
            tbody = list(body) + [render_answer_key(b, units)]
            open(os.path.join(OUT, tfn), 'w').write(page(f'CFCS Book {b} - teacher', '\n'.join(tbody)))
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
