#!/usr/bin/env python3
"""Which characters a page must print a reading for, and the reading itself.

One module for every renderer and for the page check (round 10, 28 Dec 2026), so the books and the
check cannot disagree about what "taught" means.

  taught      a character is taught at (book, unit) when its write card (character_progression_v2.json)
              or its recognise place (recognise_schedule.json) is at or before that unit. In a unit rebuilt to writing
              table V3 the extension cards (拓展字) stand at the end, in 拓展, after 这一课我会: such a character still
              needs its reading everywhere in that unit and is taught from the next one (30 Dec 2026)
  the ruling  John, 28 Dec 2026: Books 1-2 print a reading on EVERY occurrence of an untaught character;
              Books 3-4 at the first occurrence in each unit and wherever one appears in an exercise answer
  components  a glyph that is only a character part (亻 氵 宀 ...) is named (radical_names.json), never
              given a reading

    from page_readings import Taught, Reader
    T = Taught();  T.is_taught('学', 1, 1)
    R = Reader();  R.readings('数一数')  ->  ['shǔ', 'yi', 'shǔ']      (None for anything not Han)

Readings come from the books' own authored pinyin first (longest word that the books print with
pinyin), then from pypinyin on the whole phrase, then from reading_overrides.json, which wins over both.
"""
import functools
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
HAN = re.compile(r'[\u4e00-\u9fff]')
# glyphs printed only as character parts
COMPONENTS = set('亻氵扌艹讠饣钅纟忄礻衤犭辶阝刂冫丷灬罒宀冖匚冂凵勹彳夂廾彐癶疒虍豸隹聿殳旡舛匕亠丨丿乛乚亅丶㐅囗⺮⺈⺌⻊⻖爫厶朩彡')


def _load(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return json.load(f)


class Taught:
    def __init__(self):
        prog = _load('character_progression_v2.json')
        self.W = {c['character']: (c['band'], c['unit']) for c in prog['characters']}
        # a card a book prints before the progression's place teaches its character there: a unit that still waits for
        # writing table V3 keeps its cards (他 and 她 have one in B1U1; the table writes them in B1U5)
        for p in sorted(glob.glob(os.path.join(HERE, 'content_b?.json'))):
            with open(p, encoding='utf-8') as f:
                band = json.load(f)['bands'][0]
            for u in band['units']:
                at = (band['band_number'], u['unit_number'])
                for b in u['blocks']:
                    for c in b.get('cards') or [] if b['type'] in ('characters_core', 'extension') else []:
                        self.W[c['character']] = min(self.W.get(c['character'], at), at)
        self.R = {}
        for k, v in _load('recognise_schedule.json')['units'].items():
            b, u = int(k[1]), int(k[3])
            for x in v:
                self.R[x['character']] = (b, u)

    def first(self, c):
        xs = [x for x in (self.W.get(c), self.R.get(c)) if x]
        return min(xs) if xs else None

    def is_taught(self, c, book, unit):
        f = self.first(c)
        return f is not None and f <= (book, unit)

    def untaught(self, text, book, unit):
        """Characters of `text`, in order, that need a reading at this unit (components excluded)."""
        return [c for c in HAN.findall(text or '') if c not in COMPONENTS and not self.is_taught(c, book, unit)]


FULL = {'明': 'míng', '服': 'fú', '思': 'sī', '戚': 'qī', '识': 'shí', '呼': 'hū'}


class Reader:
    def __init__(self):
        from pinyin_sync import Harvest, _readings
        from pinyin_align import align, fix_sandhi
        self._align, self._sandhi, self._read = align, fix_sandhi, _readings
        books = [json.load(open(p, encoding='utf-8')) for p in sorted(glob.glob(os.path.join(HERE, 'content_b?.json')))]
        self.H = Harvest(books, books[0])
        self.lex = {}
        for w, py in self.H.lex.items():
            al = align(w, py)
            if al and len(al) == len(w):
                self.lex[w] = [py[a:b].strip("'’") for _, a, b in al]
        self.maxlen = max(map(len, self.lex), default=1)
        p = os.path.join(HERE, 'reading_overrides.json')
        self.over = {k: v.split() for k, v in _load('reading_overrides.json')['phrases'].items()} if os.path.exists(p) else {}
        self.readings = functools.lru_cache(maxsize=None)(self._readings_of)

    def _run(self, run, after):
        n = len(run)
        out = self._read(run, self.H, after)
        for i, c in enumerate(run):                     # light only inside a word the books print (明明, 衣服)
            if c in FULL and not _tone(out[i]):
                out[i] = FULL[c]
        if run == '子':
            out[0] = 'zǐ'
        i = 0
        while i < n:                                    # words the books print with pinyin
            for ln in range(min(self.maxlen, n - i), 1, -1):
                w = run[i:i + ln]
                if w in self.lex:
                    out[i:i + ln] = self.lex[w]
                    i += ln
                    break
            else:
                i += 1
        for i, c in enumerate(run):                     # 一 and 不 in context
            nxt = out[i + 1] if i + 1 < n else ''
            t = _tone(nxt)
            if c == '不' and out[i] in ('bù', 'bú'):
                out[i] = 'bú' if t == 4 else 'bù'
            if c == '一' and out[i] in ('yī', 'yì', 'yí', 'yi'):
                p, q = run[i - 1:i] if i else '', run[i + 1:i + 2]
                if p and p == q:
                    out[i] = 'yi'                       # 说一说
                elif not q or (p and p in '第初星期十二三四五六七八九百万统唯同') or q in '月日号二三四五六七八九十〇':
                    out[i] = 'yī'
                else:
                    out[i] = 'yí' if t == 4 or q == '个' else 'yì'
        for w, py in self.over.items():
            s = run.find(w)
            while s >= 0:
                out[s:s + len(w)] = py
                s = run.find(w, s + 1)
        return [x.lower() if x[:1].isupper() else x for x in out]

    def _readings_of(self, text):
        out = [None] * len(text)
        for m in re.finditer(r'[\u4e00-\u9fff]+', text):
            r = self._run(m.group(0), '')
            for k, x in enumerate(r):
                out[m.start() + k] = x
        return tuple(out)


_T = {}
for _i, _s in enumerate(('āēīōūǖ', 'áéíóúǘ', 'ǎěǐǒǔǚ', 'àèìòùǜ'), 1):
    for _c in _s:
        _T[_c] = _i


def _tone(syl):
    return next((_T[c] for c in syl.lower() if c in _T), 0)


if __name__ == '__main__':
    import sys
    R = Reader()
    for s in sys.argv[1:]:
        print(s, ' '.join(x or '·' for x in R.readings(s)))
