#!/usr/bin/env python3
"""The one place that decides where a printed page carries a reading (round 10, 28 Dec 2026).

Both renderers use it: render_r5.py (reading edition) and design/render_design.py (print design). What is
taught, and the readings themselves, come from page_readings.py; page_reading_check.py reads the finished
HTML back and must find nothing.

  Books 1-2   every character the book has not taught by that unit, at every place it is printed
              (front matter: taught before Unit 1; back matter: taught by the end of Unit 8)
  Books 3-4   the first occurrence in each unit in page order, and, in an exercise, every untaught
              character of that item's answer wherever the item prints it (and in the teacher key)
  never       a glyph printed as a character part (inside data-part, or a component such as 亻)
  enough      Chinese whose own full pinyin is printed with it: the renderer marks the element data-py="1"
              (see covered()); annotate() drops the mark again, so the page check stays independent

    PR = PageRuby(1)
    PR.need('数一数', 3)            -> ['shǔ', None, 'shǔ']     one unit's page, one string
    PR.annotate(html, wrap)         a whole page: wrap(text, readings) -> html for each text that needs any

Radical names (radical_names.json): radical_name(glyph, character).
"""
import functools
import html as _html
import json
import os
import re

from page_readings import COMPONENTS, HAN, Reader, Taught
from pinyin_align import align

HERE = os.path.dirname(os.path.abspath(__file__))
VOID = {'br', 'img', 'meta', 'link', 'input', 'hr', 'wbr', 'col', 'source'}
SKIP_TAGS = {'style', 'script', 'svg', 'title', 'head', 'rt', 'rp'}
_TAG = re.compile(r'(<[^>]*>)')
_PY_PUNCT = str.maketrans({'，': ',', '。': '.', '、': ',', '；': ';', '：': ':', '？': '?', '！': '!', '（': '(', '）': ')'})


@functools.lru_cache(maxsize=None)
def _reader():
    return Reader()


@functools.lru_cache(maxsize=None)
def _taught():
    return Taught()


# words of the page furniture and the notes that no word list prints with pinyin
MORE_WORDS = {'本书', '原创', '当代', '听说', '读写', '核心', '句型', '写作', '部首', '组词', '例句', '题目', '附录', '目录', '索引', '词典', '汉字'}


# names of children the word lists give without a capital
NAMES = {'文文', '小文', '小华', '方方'}


@functools.lru_cache(maxsize=None)
def words(text):
    """Word spans of a Chinese string: the longest words the books print with pinyin, else single characters."""
    lex, out, i = _reader().lex, [], 0
    while i < len(text):
        if not HAN.match(text[i]):
            i += 1
            continue
        for ln in range(min(5, len(text) - i), 1, -1):
            if text[i:i + ln] in lex or text[i:i + ln] in MORE_WORDS:
                break
        else:
            ln = 1
        out.append((i, i + ln))
        i += ln
    return tuple(out)


def join(syllables):
    """Syllables of one word, with the apostrophe before a, o, e."""
    s = syllables[0]
    for x in syllables[1:]:
        s += ("'" if x[:1].lower() in 'aāáǎàoōóǒòeēéěè' else '') + x
    return s.replace('ánglǎoshī', 'áng lǎoshī')          # 王老师: a surname and a title, two words, as the books write it


@functools.lru_cache(maxsize=None)
def readings(text):
    """The reading of every character, a name's first syllable with its capital."""
    out = list(_reader().readings(text))
    raw = _reader().H.lex
    for a, b in words(text):
        w = raw.get(text[a:b])
        if b - a > 1 and (w and w[:1].isupper() or text[a:b] in NAMES):
            out[a] = out[a][:1].upper() + out[a][1:]
    return tuple(None if c in COMPONENTS else r for c, r in zip(text, out))


@functools.lru_cache(maxsize=None)
def pinyin_line(text):
    """A string's pinyin written out in words, with its punctuation: 你好！ -> nǐ hǎo!"""
    r, out, i = readings(text), '', 0
    ends = {a: b for a, b in words(text)}
    while i < len(text):
        c = text[i]
        if i in ends:
            j = ends[i]
            syl = [x for x in r[i:j] if x]
            if syl:
                out += ('' if not out or out[-1] in ' “‘(《' else ' ') + join(syl)
            i = j
            continue
        if c.isascii() and c.isalnum() and out[-1:].isalpha() and not text[i - 1].isascii():
            out += ' '
        out += ' · ' if c == '·' else c.translate(_PY_PUNCT)
        i += 1
    out = re.sub(r'\bdì (?=(?:yī|èr|sān|sì|wǔ|liù|qī|bā|jiǔ|shí)\b)', 'dì-', out)      # 第一册: dì-yī cè
    return re.sub(r'\s+', ' ', out).strip()


def covered(zh, py):
    """True when the pinyin printed with this Chinese spells it, so no second reading is needed. A line that
    holds a character part (亻) is never covered: a part is named, not read, so the line takes ruby instead."""
    zh = zh or ''
    return bool(py) and bool(HAN.search(zh)) and not any(c in COMPONENTS for c in zh) and align(zh, py) is not None


class PageRuby:
    def __init__(self, book):
        self.book, self.all = book, book <= 2
        d = json.load(open(os.path.join(HERE, f'content_b{book}.json'), encoding='utf-8'))
        self.answers = {}
        for u in d['bands'][0]['units']:
            n = u['unit_number']
            for b in u['blocks']:
                if b['type'] == 'exercises':
                    for i in b['items']:
                        a = json.dumps(i.get('answer'), ensure_ascii=False)
                        self.answers[n, str(i['n'])] = frozenset(self.untaught(a, n))

    def taught(self, c, unit):
        return _taught().is_taught(c, self.book, max(0, min(unit, 8)))

    def untaught(self, text, unit):
        return [c for c in HAN.findall(text or '') if c not in COMPONENTS and not self.taught(c, unit)]

    def need(self, text, unit):
        """Books 1-2: the reading of each character that needs one at this unit, None for the rest."""
        text = text or ''
        if not self.all or not HAN.search(text):
            return [None] * len(text)
        r = readings(text)
        return [r[i] if HAN.match(c) and not self.taught(c, unit) else None for i, c in enumerate(text)]

    def annotate(self, html, wrap, start_unit=0):
        """Walk a page in order and put a reading on every character the ruling asks for. wrap(text, readings,
        stack) gives the HTML of one text (stack: the open elements as (tag, attrs))."""
        unit, stack, out, seen = start_unit, [], [], set()
        for tok in _TAG.split(html):
            if tok.startswith('<'):
                m = re.match(r'<(/?)([a-zA-Z0-9]+)([^>]*?)(/?)>$', tok, re.S)
                if not m:
                    out.append(tok)
                    continue
                close, tag, attrs, selfc = m.groups()
                tag = tag.lower()
                if tag in VOID or selfc:
                    out.append(tok)
                    continue
                if close:
                    while stack:
                        if stack.pop()[0] == tag:
                            break
                else:
                    u = re.search(r'\bdata-unit="(\d+)"', attrs)
                    if u:
                        unit = int(u.group(1))
                    if 'data-backmatter' in attrs:
                        unit = 9
                    stack.append((tag, attrs))
                    if ' data-py="1"' in tok:
                        tok = tok.replace(' data-py="1"', '')
                out.append(tok)
                continue
            if not HAN.search(tok) or any(t in SKIP_TAGS or 'data-part' in a or _is_ruby(a) for t, a in stack):
                out.append(tok)
                continue
            text = _html.unescape(tok)
            done = any('data-py="1"' in a for _, a in stack)
            r = self._page_need(text, unit, stack, seen, done)
            out.append(wrap(text, r, stack) if any(r) and not done else tok)
        return ''.join(out)

    def _page_need(self, text, unit, stack, seen, done):
        if self.all:
            return self.need(text, unit)
        if not 1 <= unit <= 8:                       # Books 3-4: the ruling is about the units
            return [None] * len(text)
        ex = next((re.search(r'data-ex="([^"]+)"', a) for _, a in reversed(stack) if 'data-ex="' in a), None)
        ans = self.answers.get((unit, ex.group(1)), ()) if ex else ()
        r, out = readings(text), []
        for i, c in enumerate(text):
            if not HAN.match(c) or c in COMPONENTS or self.taught(c, unit):
                out.append(None)
                continue
            out.append(r[i] if (unit, c) not in seen or c in ans else None)
            seen.add((unit, c))
        return out


def _is_ruby(attrs):
    m = re.search(r'class="([^"]*)"', attrs)
    return bool(m) and bool({'rw', 'rt'} & set(m.group(1).split()))


@functools.lru_cache(maxsize=None)
def _names():
    with open(os.path.join(HERE, 'radical_names.json'), encoding='utf-8') as f:
        return json.load(f)['names']


def radical_name(glyph, character=None):
    """{zh, pinyin, en} of a radical, as it stands in this character (垃 has 土字旁, 坐 has 土字部)."""
    e = _names().get(glyph)
    if not e:
        import sys
        print(f'warning: radical_names.json has no name for {glyph!r} ({character})', file=sys.stderr)
        return None
    return {'zh': e['zh'], 'pinyin': e['pinyin'], 'en': e['en'], **(e.get('by_character') or {}).get(character or '', {})}


def corner_name(glyph, family):
    """The name over a radical corner or an index row, which stands for its whole family: a X字旁 whose family also
    holds characters with the part elsewhere (口: 叫, but 名 and 右) is called X字部."""
    nm = radical_name(glyph)
    if nm and nm['zh'].endswith('字旁') and any(
            c != glyph and radical_name(glyph, c)['zh'] != nm['zh'] for c in family):
        nm = dict(nm, zh=nm['zh'][:-1] + '部', pinyin=nm['pinyin'].replace('páng', 'bù'))
    return nm


if __name__ == '__main__':
    import sys
    for s in sys.argv[1:]:
        print(s, '|', pinyin_line(s))
