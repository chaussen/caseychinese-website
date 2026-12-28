#!/usr/bin/env python3
"""
Regenerates front_matter.contents and the whole of back_matter from content
+ progression. Standard v2 §4.8: appendices are generated, never authored.
Re-run after ANY content edit. Hand edits to these blocks will be overwritten.

Multi-band since 2026-08-23 (Band 1 close). Usage:

    python3 build_backmatter.py content_b1.json
    python3 build_backmatter.py content_b3.json

Idempotent: run it twice and diff to confirm.
"""
import json, sys

path = sys.argv[1] if len(sys.argv) > 1 else 'content_b1.json'

d = json.load(open(path))
prog = json.load(open('character_progression_v2.json'))
band = d['bands'][0]
bn = band['band_number']
units = band['units']
chars = prog['characters']


def blk(u, t):
    return next(b for b in u['blocks'] if b['type'] == t)


# ---------- s_support (recomputed, never hand-edited) ----------
# NOTE: existing s_support must be stripped BEFORE recomputing. s_set() reads
# s_support back into the legal set, so recomputing in place always yields zero.
HAN = __import__('re').compile(r'[\u4e00-\u9fff]')
FROM_UNIT = ['characters_core', 'extension', 'vocabulary', 's_support', 'recite', 'text', 'culture']


def hlist(s):
    return HAN.findall(s or '')


def cum_WR(prog, prior, units, n, bn):
    W = {c['character'] for c in prog['characters'] if (c['band'], c['unit']) <= (bn, n)}
    R = set()
    for u in units:
        if u['unit_number'] <= n:
            for b in u['blocks']:
                if b['type'] == 'characters_core':
                    R |= set(b['recognise_row'])
    # Round 5: a word taught in an EARLIER unit is not part of W or R — the
    # governance engine admits only W, R and declared support in a strict
    # context. Declaring it in s_support is what makes it legal, so the
    # generator must not quietly treat earlier vocabulary as known, or the
    # declaration never happens and the engine reports a breach.
    return W, R | set(prior)


def s_set(u, instr):
    s = set(u.get('s_support') or [])
    for b in u['blocks']:
        if b['type'] in FROM_UNIT:
            pass
    return s | set(instr)


def strict_strings(u):
    """Iterate every zh string of a unit that the closed scan reads.
    Exempt (S by construction): recite, card etymology, radical corner explain, English."""
    out = []
    def walk(o, key=''):
        if isinstance(o, str):
            if key.endswith('_en') or key == 'en' or 'pinyin' in key.lower():
                return
            if key in ('skill', 'purpose'):
                return  # exercise design labels (run 3), not printed content
            out.append(o)
        elif isinstance(o, dict):
            for k, v in o.items():
                walk(v, k)
        elif isinstance(o, list):
            for v in o:
                walk(v, key)
    for b in u['blocks']:
        if b['type'] == 'recite':
            continue
        if b['type'] in ('characters_core', 'extension'):
            for c in b['cards']:
                for k, v in c.items():
                    if k == 'etymology':
                        continue
                    walk(v, k)
            if b['type'] == 'extension':
                rc = b.get('radical_corner')
                if rc:
                    for k, v in rc.items():
                        if k in ('explain_zh', 'explain_en'):
                            continue
                        walk(v, k)
                walk(b.get('reading') or {}, 'reading')
                walk(b.get('writing_task') or {}, 'writing_task')
            continue
        if b['type'] == 'culture':
            walk(b.get('terms') or [], 'terms')
            walk(b.get('glossed') or [], 'glossed')
            continue
        walk(b, b['type'])
    return out


def culture_glossed(u):
    cg = set()
    for b in u['blocks']:
        if b['type'] == 'culture':
            for x in b.get('glossed') or []:
                cg |= set(hlist(x['zh']))
    return cg


# Round 6: the recognise characters a book may assume are DERIVED from the
# recognise rows the earlier books actually delivered, never typed. (B3's list
# used to be a provisional projection that missed ten delivered characters;
# B4's was measured once and went stale when B3's rows changed.)
import os as _os0
_here = _os0.path.dirname(_os0.path.abspath(path))
if bn > 1:
    _seq = []
    for _b in range(1, bn):
        _pf = _os0.path.join(_here, 'content_b%d.json' % _b)
        if not _os0.path.exists(_pf):
            _seq = None
            break
        for _uu in json.load(open(_pf))['bands'][0]['units']:
            for _bb in _uu['blocks']:
                if _bb['type'] == 'characters_core':
                    _seq += [c for c in _bb['recognise_row'] if c not in _seq]
    if _seq is not None:
        _w_later = [c for c in _seq if any(x['character'] == c and x['band'] >= bn for x in chars)]
        if bn == 2:
            _b1 = json.load(open(_os0.path.join(_here, 'content_b1.json'), encoding='utf-8'))
            _b1u = _b1['bands'][0]['units']
            _core_n = sum(len(next(x for x in uu['blocks'] if x['type'] == 'characters_core')['cards']) for uu in _b1u)
            _ext_n = sum(len(next(x for x in uu['blocks'] if x['type'] == 'extension')['cards']) for uu in _b1u)
            _note = (f"Book 1 teaches {_core_n} core characters to write and recognise plus {_ext_n} extension "
                     f"characters ({_core_n + _ext_n} total character cards; updated with U3 promoting 七、八、九 to core "
                     f"and adding 红、黄、蓝 as extension). The character list below is generated from Book 1's "
                     f"recognise_row sets; never hand-edit.")
        else:
            _note = ('GENERATED by build_backmatter.py from the recognise_row sets of %s '
                     '(%d distinct characters). Never hand-edit; re-run the generator after any change '
                     'to an earlier book\'s recognise rows. R-first, W-later (permitted by Standard '
                     '4.2): %s.') % ('Book 1' if bn == 2 else 'Books 1-%d' % (bn - 1), len(_seq), ' '.join(_w_later) or 'none')
        d['assumed_prior_recognise'] = {
            'note': _note,
            'characters': ''.join(_seq)}
_prior = list((d.get('assumed_prior_recognise') or {}).get('characters', []))
_instr = list(d['s_tier_policy']['instruction_lexicon'])
for _u in units:
    _u.pop('s_support', None)
_acc = set()          # S characters already supported in an earlier unit of this band
for _u in units:
    _W, _R = cum_WR(prog, _prior, units, _u['unit_number'], bn)
    _S = s_set(_u, _instr)
    _need = set()
    for s in strict_strings(_u):
        _need |= {c for c in hlist(s) if c not in _W | _R | _S}
    _cb = next(x for x in _u['blocks'] if x['type'] == 'culture')['body_zh']
    _CG = culture_glossed(_u)
    _need |= {c for c in hlist(_cb) if c not in _W | _R | _S | _CG}
    _need -= _acc      # cumulative: do not re-declare what an earlier unit declared
    if _need:
        _u['s_support'] = sorted(_need)
        _acc |= _need

# ---------- front matter: the supported-characters page (generated) ----------
# Round 5 P11: the four books carry identical front-matter structure and this
# page is generated, never typed. The list is the set of characters the book
# itself uses to speak to the student (the letter to the student and the
# conventions table) that are not yet W or R at the start of the band.
_fm = band['front_matter']
_W0, _R0 = cum_WR(prog, _prior, units, 0, bn)
_fmtxt = ''.join((_fm.get('dear_student') or {}).get('paragraphs') or [])
_fmtxt += ''.join(c.get('zh', '') for c in (_fm.get('conventions') or []))
_fm['s_support'] = sorted({c for c in hlist(_fmtxt)
                           if c not in _W0 | _R0 | set(_instr)})

# ---------- the one-page instruction lexicon (generated) ----------
# Round 5 P11/P14: every book prints the same page, built from its own
# s_tier_policy.instruction_lexicon, with the reading each character carries
# in the book's own instruction words (instruction_pinyin.json).
import os as _os
_ipy = json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(path)),
                                    'instruction_pinyin.json')))
_lex = d['s_tier_policy']['instruction_lexicon']
if isinstance(_lex, list):
    _lex = ''.join(_lex)
_fm['instruction_page'] = {
    "generated": True,
    "title_zh": "题目里的字",
    "title_en": "The characters in the instructions",
    "note_zh": "这些字只用来说清楚要你做什么。它们每次都带拼音；有的字后面会学写。",
    "note_en": "These characters tell you what to do. They carry pinyin everywhere they appear. Some of these you will learn to write later.",
    "rows": [{"zh": c, "pinyin": _ipy.get(c, "")} for c in _lex],
}

# Round 6: authored prose that quotes the size of the instruction lexicon is
# kept in step with the lexicon itself (it had drifted: 38 printed, 41 listed).
import re as _re
_n_lex = len(_lex)
for _c in _fm.get('conventions') or []:
    if _c.get('zh') == '题目里的字':
        _c['en'] = _re.sub(r'\b\d+(?= (?:characters|in all))', str(_n_lex), _c['en'], count=1)
for _k, _v in list(d['s_tier_policy'].items()):
    if _k.endswith('_note') and isinstance(_v, str):
        d['s_tier_policy'][_k] = _re.sub(r'(printed set is )\d+( characters)', r'\g<1>%d\2' % _n_lex, _v)

# ---------- unit review rows (generated, R5 P5 + P2) ----------
# read_chars: every character the previous unit taught (core + extension).
# Book boundaries carry over (B2U1 reviews B1U8). B1U1 has no review block at all
# (Oracle D14, 2026-12-19: the first unit of the series has nothing to review).
# recycle_words: every word an earlier unit of this book taught and this unit
# prints again, in the order it was first taught. These are the words a unit
# recycles; they no longer get a second row in vocabulary.rows.


def _cx(u):
    return ([c['character'] for c in blk(u, 'characters_core')['cards']]
            + [c['character'] for c in blk(u, 'extension')['cards']])


_prev = None
if bn > 1:
    import os
    _pp = os.path.join(os.path.dirname(os.path.abspath(path)),
                       'content_b%d.json' % (bn - 1))
    if os.path.exists(_pp):
        _prev = _cx(json.load(open(_pp))['bands'][0]['units'][-1])

_taught = {}
_pyof = {}
for _u in units:
    _rv = next((b for b in _u['blocks'] if b['type'] == 'review'), None)
    if _rv is not None:  # None only for B1U1 (D14)
        if _prev is not None:
            _rv['read_chars'] = list(_prev)
        # Run 3: search the unit's own content only (not the review list this script
        # writes), with a separator so no word is found across two strings.
        _gen = ('read_chars', 'recycle_words', 'recycle_pinyin')
        _str = '\n'.join(strict_strings({**_u, 'blocks': [
            {k: v for k, v in x.items() if k not in _gen} if x['type'] == 'review' else x
            for x in _u['blocks']]}))
        _rv['recycle_words'] = sorted((w for w in _taught if w in _str),
                                      key=lambda w: _taught[w])
        # Round 6: a recycled word prints with its reading wherever the book still
        # supports it - always in Books 1-2, and in Books 3-4 whenever the word has a
        # character that is not yet W or R. (The list used to print bare characters.)
        _Wn, _Rn = cum_WR(prog, _prior, units, _u['unit_number'], bn)
        _rv['recycle_pinyin'] = [
            _pyof.get(w, '') if (bn <= 2 or any(c not in _Wn | _Rn for c in hlist(w))) else ''
            for w in _rv['recycle_words']]
    _prev = _cx(_u)
    for _r in blk(_u, 'vocabulary')['rows']:
        _taught.setdefault(_r['word'], _u['unit_number'])
        _pyof.setdefault(_r['word'], _r['pinyin'])

# ---------- contents (generated) ----------
band['front_matter']['contents'] = {
    "generated": True,
    "rows": [{"unit_number": u['unit_number'], "title_zh": u['title_zh'], "title_en": u['title_en'],
              "anchor": blk(u, 'characters_core')['anchor'],
              "recite_zh": blk(u, 'recite')['title_zh'],
              "recite_en": blk(u, 'recite')['title_en'],
              "text_title_zh": blk(u, 'text').get('title_zh'),
              "extension_reading_zh": blk(u, 'extension')['reading'].get('title_zh'),
              "core_characters": [c['character'] for c in blk(u, 'characters_core')['cards']],
              "extension_characters": [c['character'] for c in blk(u, 'extension')['cards']]}
             for u in units]
}

# ---------- appendix (generated) ----------
core_rows, ext_rows, recog_rows = [], [], []
for u in units:
    n = u['unit_number']
    for c in blk(u, 'characters_core')['cards']:
        core_rows.append({"n": len(core_rows) + 1, "character": c['character'], "pinyin": c['pinyin'],
                          "meaning_en": c['meaning_en'], "strokes": c['stroke_count'],
                          "radical": c['radical'], "unit": n})
    for c in blk(u, 'extension')['cards']:
        ext_rows.append({"n": len(ext_rows) + 1, "character": c['character'], "pinyin": c['pinyin'],
                         "meaning_en": c['meaning_en'], "strokes": c['stroke_count'],
                         "radical": c['radical'], "unit": n})
    for ch in blk(u, 'characters_core')['recognise_row']:
        recog_rows.append({"n": len(recog_rows) + 1, "character": ch, "unit": n})

vocab_rows = []
for u in units:
    for r in blk(u, 'vocabulary')['rows']:
        vocab_rows.append({"word": r['word'], "pinyin": r['pinyin'], "meaning_en": r['meaning_en'],
                           "tier": r['tier'], "unit": u['unit_number']})

# ---------- vocabulary index: ordinary dictionary order, merged rows ----------
TONE = {'ā':('a','1'),'á':('a','2'),'ǎ':('a','3'),'à':('a','4'),
        'ē':('e','1'),'é':('e','2'),'ě':('e','3'),'è':('e','4'),
        'ī':('i','1'),'í':('i','2'),'ǐ':('i','3'),'ì':('i','4'),
        'ō':('o','1'),'ó':('o','2'),'ǒ':('o','3'),'ò':('o','4'),
        'ū':('u','1'),'ú':('u','2'),'ǔ':('u','3'),'ù':('u','4'),
        'ǖ':('v','1'),'ǘ':('v','2'),'ǚ':('v','3'),'ǜ':('v','4'),'ü':('v','0')}


def key_of(p):
    """(toneless lower-case pinyin, spaces removed; tone sequence)"""
    base, tones = [], []
    for ch in p.lower():
        if ch in TONE:
            b, t = TONE[ch]; base.append(b); tones.append(t)
        elif ch.isalpha():
            base.append(ch)
    return (''.join(base), ''.join(tones))


def vocab_index(rows):
    merged = {}
    order = []
    for r in rows:
        k = (r['word'], r['meaning_en'])
        if k not in merged:
            merged[k] = {"word": r['word'], "pinyin": r['pinyin'], "meaning_en": r['meaning_en'],
                         "tier": r['tier'], "units": [r['unit']]}
            order.append(k)
        elif r['unit'] not in merged[k]['units']:
            merged[k]['units'].append(r['unit'])
    out = list(merged.values())
    for e in out:
        e['units'].sort(); e['unit'] = e['units'][0]
    out.sort(key=lambda e: (key_of(e['pinyin']), e['unit']))
    return out


poems = [{"unit": u['unit_number'], "title_zh": blk(u, 'recite')['title_zh'],
          "title_en": blk(u, 'recite')['title_en'], "author": blk(u, 'recite')['author'],
          "dynasty": blk(u, 'recite')['dynasty'], "kind": blk(u, 'recite')['kind'],
          "lines": len(blk(u, 'recite')['lines']),
          "gloss_signed_off": blk(u, 'recite')['gloss_signed_off']} for u in units]

radicals = [{"unit": u['unit_number'], "radical": blk(u, 'extension')['radical_corner']['radical'],
             "family": [f['character'] for f in blk(u, 'extension')['radical_corner']['family']]}
            for u in units if 'radical_corner' in blk(u, 'extension')]
# Band 4 carries no radical_corner (R2-XB policy, Round 2: radical-family framing is
# below the cohort's level at Band 4 — see qa-protocol / Oracle v1.3 D3 register note).
# radicals is therefore [] for band 4; appendix['radical_corners'] is an honest empty list.

# Round 5 P12/P7: every support character is printed with its reading, so a
# word the book has to use but does not teach is readable on the page. The
# readings live in support_pinyin.json (written by pinyin_gen.py); a character
# with no entry prints bare rather than with a guessed reading.
try:
    _spy = json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(path)),
                                        'support_pinyin.json')))
except Exception:
    _spy = {}
s_support = [{"unit": u['unit_number'], "characters": u.get('s_support', []),
              "pinyin": [_spy.get(c, '') for c in u.get('s_support', [])]}
             for u in units]

band['back_matter'] = band.get('back_matter', {})
band['back_matter']['appendix'] = {
    "generated": True,
    "generator": "build_backmatter.py — regenerate after any content edit; never hand-edit",
    "core_characters": core_rows,
    "extension_characters": ext_rows,
    "recognise_characters": recog_rows,
    "vocabulary_index": vocab_index(vocab_rows),
    "poems": poems,
    "radical_corners": radicals,
    "s_support_index": s_support,
    "totals": {
        "core_W": len(core_rows), "extension_W": len(ext_rows),
        "band_W_total": len(core_rows) + len(ext_rows),
        "recognise_R": len(recog_rows),
        "vocabulary_rows": len(vocab_rows),
        "distinct_W_cumulative_end_of_band":
            len({c['character'] for c in chars if (c['band'], c['unit']) <= (bn, len(units))}),
        "s_support_declared": sum(len(x['characters']) for x in s_support)
    }
}


# ---------- band review (mini-unit, generated skeleton + authored prompts) ----
def unit_core(n):
    return [c['character'] for c in blk(units[n - 1], 'characters_core')['cards']]


def unit_ext(n):
    return [c['character'] for c in blk(units[n - 1], 'extension')['cards']]


# Authored per band. Everything else in the review block is generated.
REVIEW = {
 1: {
  "title_zh": "第一册 复习", "title_en": "Book 1 Review",
  "say_prompts": [
    {"zh": "这八课的标题，你能说出几个？说出来，再说说那一课讲了什么。",
     "en": "How many of the eight unit titles can you name? Name them, and say what each one was about."},
    {"zh": "这一本书里，哪一课你最喜欢？为什么？说三句话。",
     "en": "Which unit did you like best? Say three sentences on why."},
    {"zh": "你会写的字，比一年以前多了多少？找一找，写出十个你最喜欢的。",
     "en": "How many more characters can you write than a year ago? Pick ten favourites and write them out."}],
  "find_task": {"zh": "在这一本书里找一找：哪一课的字，你写得最好？",
                "en": "Look back through the book: which unit's characters do you write best?"},
  "recite_note_zh": "这一本书的八首，你会读几首？",
  "recite_note_en": "How many of the eight can you read aloud?",
  "recall_note_zh": "一课一课地看：核心的字（多数课七个，第三课十个），你写得出来吗？写不出来的，圈出来，再写五次。拓展的三个字，愿意写的可以一起写。",
  "recall_note_en": "Unit by unit: can you write the core characters (seven in most units, ten in Unit 3)? Circle any you cannot and write each five more times. The three extension characters are optional.",
  "i_can": [
    {"zh": "我会说“你好”，也会说我叫什么。", "en": "I can say hello and give my name."},
    {"zh": "我会说我家有几口人，都有谁。", "en": "I can say how many people are in my family and who they are."},
    {"zh": "我会从一数到十。", "en": "I can count from one to ten."},
    {"zh": "我会说头、手、脚、眼睛、耳朵，也会写头、手、目、耳、足。", "en": "I can say 头, 手, 脚, 眼睛 and 耳朵, and write 头, 手, 目, 耳 and 足."},
    {"zh": "我会说九个动物。", "en": "I can name nine animals."},
    {"zh": "我会说我最爱吃什么，最爱喝什么。", "en": "I can say what I most like to eat and drink."},
    {"zh": "我会说教室里有什么，也会说东西在哪里。",
     "en": "I can say what is in a classroom, and where things are."},
    {"zh": "我会说我家过年做什么。", "en": "I can say what my family does at New Year."},
    {"zh": "我会写这一本书的五十九个字；做了拓展的，还会多二十四个。", "en": "I can write this book's fifty-nine characters; with the extension work, twenty-four more."}],
  "closing_line_zh": "这一本书，我最喜欢的是："},
 2: {
  "title_zh": "第二册 复习", "title_en": "Book 2 Review",
  "say_prompts": [
    {"zh": "这八课的标题，你能说出几个？说出来，再说说那一课讲了什么。",
     "en": "How many of the eight unit titles can you name? Name them, and say what each one was about."},
    {"zh": "这一本书里，哪一课你最喜欢？为什么？说三句话。",
     "en": "Which unit did you like best? Say three sentences on why."},
    {"zh": "你会写的字，比一年以前多了多少？找一找，写出十个你最喜欢的。",
     "en": "How many more characters can you write than a year ago? Pick ten favourites and write them out."}],
  "find_task": {"zh": "在这一本书里找一找：哪一课的字，你写得最好？",
                "en": "Look back through the book: which unit's characters do you write best?"},
  "recite_note_zh": "这一本书的八首诗都是古人写的。你会读几首？",
  "recite_note_en": "All eight in this book are old poems. How many can you read aloud?",
  "recall_note_zh": "一课一课地看：核心的九个字，你写得出来吗？写不出来的，圈出来，再写五次。拓展的四个字，愿意写的可以一起写。",
  "recall_note_en": "Unit by unit: can you write the nine core characters? Circle any you cannot and write each five more times. The four extension characters are optional.",
  "i_can": [
    {"zh": "我会说我的一天：几点起床，几点上学，几点睡觉。",
     "en": "I can describe my day: when I get up, when I go to school and when I go to bed."},
    {"zh": "我会说我的学校里有什么，我们上什么课。",
     "en": "I can say what is in my school and what lessons we have."},
    {"zh": "我会说今天的天气，也会说四个季节。",
     "en": "I can describe today's weather and name the four seasons."},
    {"zh": "我会说我最喜欢的运动，也会说我会做什么。",
     "en": "I can say which sport I like best and what I can do."},
    {"zh": "我会说我住在哪里，那个地方有什么。",
     "en": "I can say where I live and what is there."},
    {"zh": "我会问“多少钱”，也会说“太贵了”。",
     "en": "I can ask a price and say that something is too dear."},
    {"zh": "我会说中秋节和端午节：哪一天，吃什么，做什么。",
     "en": "I can talk about Mid-Autumn and the Dragon Boat Festival: the day, the food and what people do."},
    {"zh": "我会说我的朋友：他多高，他会什么，我们一起做什么。",
     "en": "I can describe a friend: how tall they are, what they can do and what we do together."},
    {"zh": "我会写这一本书的七十二个字；做了拓展的，还会多三十二个。",
     "en": "I can write this book's seventy-two characters; with the extension work, thirty-two more."}],
  "closing_line_zh": "这一本书，我最喜欢的是："},
 3: {
  "title_zh": "第三册 复习", "title_en": "Book 3 Review",
  "say_prompts": [
    {"zh": "这八课的标题，你能说出几个？说出来，再说说那一课讲了什么。",
     "en": "How many of the eight unit titles can you name? Name them, and say what each one was about."},
    {"zh": "这一本书里，哪一课你最喜欢？为什么？说三句话。",
     "en": "Which unit did you like best? Say three sentences on why."},
    {"zh": "你会写的字，比一年以前多了多少？找一找，写出十个你最喜欢的。",
     "en": "How many more characters can you write than a year ago? Pick ten favourites and write them out."}],
  "find_task": {"zh": "在这一本书里找一找：哪一课的字，你写得最好？",
                "en": "Look back through the book: which unit's characters do you write best?"},
  "recite_note_zh": "这一本书的八首诗，你会背几首？",
  "recite_note_en": "How many of the eight can you recite?",
  "recall_note_zh": "一课一课地看：核心的十一个字，你写得出来吗？写不出来的，圈出来，再写五次。拓展的五个字，愿意写的可以一起写。",
  "recall_note_en": "Unit by unit: can you write the eleven core characters? Circle any you cannot and write each five more times. The five extension characters are optional.",
  "i_can": [
    {"zh": "我会说我住的社区里有什么。", "en": "I can say what is in my community."},
    {"zh": "我会说什么东西对身体好，什么不好。", "en": "I can say what is good and bad for the body."},
    {"zh": "我会说一次旅行：坐什么车，去哪里，用多长时间。",
     "en": "I can describe a journey: what I travel by, where to, and how long it takes."},
    {"zh": "我会说中国和澳洲有哪些一样，哪些不一样。",
     "en": "I can say how China and Australia are alike and unalike."},
    {"zh": "我会说一个中国的老故事。", "en": "I can tell one old Chinese story."},
    {"zh": "我会说科技有什么好，有什么不好。",
     "en": "I can say what is good and not good about technology."},
    {"zh": "我会说四样保护环境的小事。",
     "en": "I can name four small things that protect the environment."},
    {"zh": "我会说我家过哪几个节日，各做什么。",
     "en": "I can say which festivals my family keeps and what we do at each."},
    {"zh": "我会写这一本书的八十八个字；做了拓展的，还会多四十个。",
     "en": "I can write this book's eighty-eight characters; with the extension work, forty more."}],
  "closing_line_zh": "这一本书，我最喜欢的是："},
 4: {
  "title_zh": "第四册 复习", "title_en": "Book 4 Review",
  "say_prompts": [
    {"zh": "这八课的标题，你说得出几个？说出来，再说说每一课讲的是什么。",
     "en": "How many of the eight unit titles can you name? Name them, and say what each one was about."},
    {"zh": "这一册里，哪一课最难？难在哪儿？说三句话。",
     "en": "Which unit in this book was the hardest, and what made it hard? Say three sentences."},
    {"zh": "四年下来，你的中文变了多少？举两个例子。",
     "en": "How much has your Chinese changed over four years? Give two examples."}],
  "find_task": {"zh": "在这一册里找一找：哪一课的课文你现在读得最顺？",
                "en": "Look back through the book: which unit's text do you now read most fluently?"},
  "recite_note_zh": "这一册的八首都是古诗。你会背几首？还说得出它好在哪儿吗？",
  "recite_note_en": "All eight in this book are classical poems. How many can you recite — and can you say what makes each one good?",
  "recall_note_zh": "一课一课地看：核心的十三个字，你写得出来吗？写不出来的，圈出来，再写五次。拓展的六个字，愿意写的可以一起写。",
  "recall_note_en": "Unit by unit: can you write the thirteen core characters? Circle any you cannot and write each five more times. The six extension characters are optional.",
  "i_can": [
    {"zh": "我会说我的将来：想做什么工作，为什么，怎么一步一步做到。",
     "en": "I can talk about my future: what work I want, why, and how I will get there step by step."},
    {"zh": "我会说媒体对我们有什么影响，也会看一条新闻是真的还是假的。",
     "en": "I can say how the media affect us, and judge whether a news item is true or false."},
    {"zh": "我会说一个社会上的问题，说出两边的看法，再说说我自己的想法。",
     "en": "I can describe a social issue, give both sides, and then give my own view."},
    {"zh": "我会说中国历史上的一个朝代，也会说一样中国的文化遗产。",
     "en": "I can talk about one Chinese dynasty and one piece of Chinese cultural heritage."},
    {"zh": "我会写简历，也会在面试里回答问题。",
     "en": "I can write a CV and answer questions in an interview."},
    {"zh": "我会说我是谁：我的根在哪儿，我在哪儿长大，以及怎么把这两种文化融在一起。",
     "en": "I can say who I am: where my roots are, where I grew up, and how the two fit together."},
    {"zh": "我会读一首诗、一段散文，说出它好在哪儿。",
     "en": "I can read a poem or a piece of prose and say what makes it good."},
    {"zh": "我会做一个三分钟的演讲：有开头，有例子，有总结。",
     "en": "I can give a three-minute presentation with an opening, examples and a conclusion."},
    {"zh": "我会写这一册的一百零四个核心字；如果做了拓展，还能多写四十八个。",
     "en": "I can write this book's hundred and four core characters; with the extension work, forty-eight more."}],
  "closing_line_zh": "这一册，我最喜欢的是："},
}

rv = REVIEW[bn]
band['back_matter']['review'] = {
 "title_zh": rv['title_zh'],
 "title_en": rv['title_en'],
 "blocks": [
  {"type": "review",
   "read_chars": [ch for n in range(1, len(units) + 1) for ch in unit_core(n)],
   "say_prompts": rv['say_prompts'],
   "find_task": rv['find_task']},
  {"type": "recite_index",
   "note_zh": rv['recite_note_zh'], "note_en": rv['recite_note_en'],
   "items": [{"unit": p['unit'], "title_zh": p['title_zh'], "title_en": p['title_en'],
              "author": p['author'], "dynasty": p['dynasty']} for p in poems]},
  {"type": "character_recall",
   "note_zh": rv['recall_note_zh'], "note_en": rv['recall_note_en'],
   "rows": [{"unit": n, "title_zh": units[n - 1]['title_zh'],
             "core": unit_core(n), "extension": unit_ext(n)}
            for n in range(1, len(units) + 1)]},
  {"type": "vocabulary_review",
   "note_zh": ("这一册" if bn == 4 else "这一本书") + "要记住的词，一课一课地列在下面。读一遍，把还不会的圈出来。",
   "note_en": "This book's must-know words, unit by unit. Read them through and circle the ones you cannot yet use.",
   "say_task": {"zh": "选五个词，说一段话，把五个都用上。",
                "en": "Pick five of these words and say a short piece that uses all five."},
   "units": [{"unit": n,
              "title_zh": units[n - 1]['title_zh'],
              "words": [{"word": w,
                         # a must-know word may have been taught by an earlier unit
                         "pinyin": next((r['pinyin'] for u in units[n - 1::-1]
                                         for r in blk(u, 'vocabulary')['rows']
                                         if r['word'] == w), "")}
                        for w in blk(units[n - 1], 'vocabulary')['must_know']]}
             for n in range(1, len(units) + 1)]},
  {"type": "i_can",
   "statements": rv['i_can'],
   "closing_line_zh": rv['closing_line_zh']}
 ]
}

json.dump(d, open(path, 'w'), ensure_ascii=False, indent=1)
t = band['back_matter']['appendix']['totals']
print(f"back matter regenerated for band {bn}:", json.dumps(t, ensure_ascii=False))
