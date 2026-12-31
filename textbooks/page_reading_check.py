#!/usr/bin/env python3
"""Page check (round 10): is every reading John's ruling asks for really on the page?

It reads the RENDERED HTML, never the content file or any field that claims support.

    python3 page_reading_check.py                         # reader HTML of all books + design HTML of Book 1 (and 4)
    python3 page_reading_check.py --book 1 path/to.html   # one file
    ... --list                                            # list every place, not the first 40

  G1  Books 1-2: an untaught character is printed without a reading (every occurrence, student pages)
  G2  Books 3-4: the first occurrence of an untaught character in a unit has no reading
  G3  Books 3-4: an untaught character of an exercise answer is printed without a reading in that exercise,
      or in the teacher's answer key
  G4  Books 1-2: the Chinese text of a 字源 / 记一记 / 偏旁 note is printed (these notes are English only)
  G5  a character part (radical glyph) is printed with a reading, or a card's radical has no name
  G6  a write card that comes later than the unit that uses it has a bare occurrence before its card

A character has a reading when it is inside a ruby (or the design's .rw with .rt), or when the pinyin
printed with its line (an element of class py, cpy, rc-py, vpy ... or lang zh-Latn-pinyin, up to four levels
up) spells the text the character stands in.
"""
import collections
import json
import os
import re
import sys

from bs4 import BeautifulSoup, Comment, Doctype, NavigableString

from page_readings import COMPONENTS, HAN, Taught
from pinyin_align import align

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {'style', 'script', 'svg', 'rt', 'title', 'rp'}
_PLAIN = str.maketrans('āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü', 'aaaaeeeeiiiioooouuuuvvvvv')


def cls(a):
    return a.get('class') or []


def letters(s):
    return re.sub(r'[^a-z]', '', s.lower().translate(_PLAIN))


def py_text(el):
    """Pinyin printed as its own element inside `el` (not ruby)."""
    out = []
    for x in el.find_all(True):
        if x.get('lang') == 'zh-Latn-pinyin' or any(c in ('py', 'cpy', 'rc-py', 'vpe', 'vpy', 'pyl', 'pinyin') for c in cls(x)):
            if not any(p.name == 'ruby' or 'rt' in cls(p) for p in x.parents):
                out.append(x.get_text(' ', strip=True))
    return out


_cache = {}


def spelled(node, ch, unit_root):
    """The pinyin printed beside this text spells it."""
    text = str(node)
    a = node.parent
    for _ in range(4):
        if a is None or a is unit_root:
            return False
        key = id(a)
        if key not in _cache:
            _cache[key] = py_text(a)
        for p in _cache[key]:
            lp = letters(p)
            han = ''.join(HAN.findall(text))
            k = (text, lp)
            if k not in _cache:
                # any length: a long line is aligned too, with its Latin words (布努隆（Bunurong）) as printed
                al = align(han, p) or align(text, p)
                if al is None:                      # the line may hold more than this text node
                    from pypinyin import lazy_pinyin
                    al = letters(''.join(lazy_pinyin(han))) in lp
                _cache[k] = bool(al)
            if _cache[k]:
                return True
        a = a.parent
    return False


def has_ruby(node):
    for a in node.parents:
        if a.name == 'ruby':
            rt = a.find('rt')
            return bool(rt and rt.get_text(strip=True))
        if 'rw' in cls(a):          # the one ruby word; .rp is the whole paragraph, whose first reading is not this one's
            rt = a.find(class_='rt')
            return rt is not None and bool(rt.get_text(strip=True))
    return False


def records(path):
    """(unit, exercise item or None, block element, char, has reading, context) in page order."""
    soup = BeautifulSoup(open(path, encoding='utf-8'), 'lxml')
    _cache.clear()
    unit, out = 0, []
    for node in soup.body.descendants:
        if getattr(node, 'name', None):
            m = re.fullmatch(r'(?:unit-|u)(\d+)', node.get('id') or '')
            if m:
                unit = int(m.group(1))
            if node.get('data-unit'):
                unit = int(node['data-unit'])
            if 'data-backmatter' in node.attrs or node.get('id') in ('back', 'backmatter', 'appendix'):
                unit = 9
            continue
        if isinstance(node, (Comment, Doctype)) or not HAN.search(node):
            continue
        anc = list(node.parents)
        if any(a.name in SKIP or 'rt' in cls(a) or 'ph' in cls(a) for a in anc):
            continue
        item = next((a.get('data-ex') for a in anc if a.get('data-ex')), None)
        part = any('data-part' in a.attrs for a in anc)       # a radical glyph, printed as a glyph
        ruby = has_ruby(node)
        blk = next((a for a in anc if a.name in ('p', 'li', 'td', 'h1', 'h2', 'h3', 'div')), None)
        for i, ch in enumerate(node):
            if HAN.match(ch):
                out.append((unit, item, node, ch, ruby, part, blk, i))
    return soup, out


def check(book, path, show=None):
    T = Taught()
    doc = json.load(open(os.path.join(HERE, f'content_b{book}.json'), encoding='utf-8'))
    units = {u['unit_number']: u for u in doc['bands'][0]['units']}
    soup, recs = records(path)
    fails = collections.defaultdict(list)
    first = set()
    ans = {}
    for n, u in units.items():
        for i in next(b for b in u['blocks'] if b['type'] == 'exercises')['items']:
            a = json.dumps(i.get('answer'), ensure_ascii=False)
            ans[n, str(i['n'])] = {c for c in HAN.findall(a) if c not in COMPONENTS and not T.is_taught(c, book, n)}
    n_need = 0
    for unit, item, node, ch, ruby, part, blk, i in recs:
        if ch in COMPONENTS or part:
            if ruby:
                fails['G5'].append((unit, ch, str(node)[:40]))
            continue
        if not 1 <= unit <= 8 or T.is_taught(ch, book, unit):
            continue
        ctx = (blk.get_text('', strip=True) if blk is not None else str(node))[:60]
        if book <= 2:
            n_need += 1
            if not ruby and not spelled(node, ch, soup.body):
                fails['G1'].append((unit, ch, ctx))
                if T.W.get(ch, (9, 9))[0] == book:
                    fails['G6'].append((unit, ch, ctx))
        else:
            ok = None
            if (unit, ch) not in first:
                first.add((unit, ch))
                n_need += 1
                ok = ruby or spelled(node, ch, soup.body)
                if not ok:
                    fails['G2'].append((unit, ch, ctx))
            if item and ch in ans.get((unit, item), ()):
                n_need += 1
                if not (ruby if ok is None else ok) and not spelled(node, ch, soup.body):
                    fails['G3'].append((unit, ch, f'item {item}: {ctx}'))
    text = re.sub(r'\s+', '', ''.join(str(n) for n in soup.body.find_all(string=True)
                                      if not isinstance(n, (Comment, Doctype)) and not any(p.name in ('rt', 'style', 'script') or 'rt' in cls(p) for p in n.parents)))
    if book <= 2:
        for n, u in units.items():
            for b in u['blocks']:
                notes = [c['etymology']['zh'] for c in b.get('cards') or [] if (c.get('etymology') or {}).get('zh')]
                if b.get('radical_corner'):
                    notes.append(b['radical_corner'].get('explain_zh') or '')
                    notes.append((b['radical_corner'].get('also') or {}).get('explain_zh') or '')
                for z in notes:
                    k = re.sub(r'\s+', '', z)[:14]
                    if k and k in text:
                        fails['G4'].append((n, '-', z[:40]))
    return fails, n_need


def main(argv):
    show = 10 ** 9 if '--list' in argv else 40
    argv = [a for a in argv if a != '--list']
    jobs = []
    if '--book' in argv:
        b = int(argv[argv.index('--book') + 1])
        jobs = [(b, p) for p in argv if p.endswith('.html')]
    else:
        for b in (1, 2, 3, 4):
            jobs += [(b, os.path.join(HERE, '_r5_reader', f'book{b}.html')), (b, os.path.join(HERE, '_r5_reader', f'book{b}_teacher.html'))]
        for b in (1, 4):
            jobs.append((b, os.path.join(HERE, 'design', f'book{b}', f'book{b}_design.html')))
    total = 0
    for b, p in jobs:
        if not os.path.exists(p):
            print(f'-- {os.path.relpath(p, HERE)}: not built')
            continue
        f, need = check(b, p)
        n = sum(map(len, f.values()))
        total += n
        print(f'{os.path.relpath(p, HERE)}: {need} readings needed, {n} failure(s) ' + ' '.join(f'{k} {len(v)}' for k, v in sorted(f.items())))
        for k, v in sorted(f.items()):
            for u, c, ctx in v[:show if show > 40 else 6]:
                print(f'   {k} B{b}U{u} {c}: {ctx}')
    print(f'page_reading_check: {total} failure(s)')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
