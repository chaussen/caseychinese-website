#!/usr/bin/env python3
"""Field check (round 10): is every student-facing field of the content really on the page?

    python3 design/item_fields_check.py            # print design of Book 1 and the reading edition of all four books
    python3 design/item_fields_check.py --design   # only design/book1/book1_design.html
    python3 design/item_fields_check.py --reader   # only _r5_reader/book{1,2,3,4}.html
    ... --book 1 path/to.html                      # one file

It reads the finished HTML, never the renderer. For each exercise item it looks inside that item's own element
(data-unit / data-ex) for prompt, stem_zh, stem_en, questions_zh, questions_en, options, passages, pairs and, in
Books 1-2, the pinyin of each (Books 3-4 print readings per character, page_reading_check.py). It then does the
same for the other blocks of a unit, inside the unit. A listening script in the page is a failure too.
"""
import collections
import json
import os
import re
import sys

from bs4 import BeautifulSoup, Comment, Doctype

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.dirname(HERE)
sys.path.insert(0, TB)
from page_readings import COMPONENTS          # noqa: E402
PY_CLS = {'rt', 'py', 'cpy', 'pyl', 'pinyin'}
ITEM = ('prompt_zh', 'prompt_pinyin', 'prompt_en', 'stem_zh', 'stem_pinyin', 'stem_en', 'questions_zh', 'questions_pinyin',
        'questions_en', 'options', 'options_pinyin', 'options_en', 'passages', 'pairs', 'example_zh', 'example_pinyin',
        'bank_zh', 'bank_pinyin')
# fields of the other blocks that are data or for the teacher, never printed in a student book
NOT_PRINTED = {'type', 'form', 'text_type', 'kind', 'status', 'tier', 'stream', 'anchor', 'recognise_row', 'gloss_signed_off',
               'teacher_claims', 'teacher_note', 'purpose', 'must_know', 'mode', 'ref_id', 'focus', 'response_ui', 'dynasty', 'day', 'n',
               'stroke_count', 'recognise_pinyin', 'radical', 'items', 'vcaa_codes', 's_support', 'spiral_links', 'title_pinyin',
               'speaker_pinyin', 'picture', 'ref_apart'}


TONED = re.compile(r"[A-Za-zÀ-ɏ'’]*[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ][A-Za-zÀ-ɏ'’]*")


def strings(x):
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in ('icon', 'pic'):            # pairs[].icon and pairs[].pic name a drawing, not a word
                yield from strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)
    elif x is not None:
        yield str(x)


def plain(s, marks=True):
    """Text without spaces, blanks and the brackets round a blank; marks: ① too (a sub-item number)."""
    s = re.sub(r'[\s\u200b\u2060\u00ad＿_（）()]', '', s)
    return re.sub('[①-⑳]', '', s) if marks else s


def letters(s):
    return ''.join(c for c in s.lower() if c.isalpha() and c < '\u2e80')


class Text:
    """The printed text of an element: its characters (without the pinyin over them) and its pinyin."""
    def __init__(self, els):
        zh, py, bare = [], [], []          # bare: without the pinyin a renderer puts after Chinese quoted in English
        for el in els:
            for n in el.find_all(string=True):
                if isinstance(n, (Comment, Doctype)):
                    continue
                anc = list(n.parents)
                if any(a.name in ('style', 'script', 'svg', 'title') or 'ph' in (a.get('class') or []) for a in anc):
                    continue
                if any(a.name == 'rt' or PY_CLS & set(a.get('class') or []) or a.get('lang') == 'zh-Latn-pinyin' for a in anc):
                    py.append(str(n))
                    if any(a.name == 'rt' or 'rt' in (a.get('class') or []) for a in anc):
                        continue
                else:
                    bare.append(str(n))
                zh.append(str(n))
        self.zh, self.raw = plain(''.join(zh)), plain(''.join(zh), False)
        self.bare = plain(''.join(bare))
        self.untoned = plain(TONED.sub('', ''.join(zh)))
        self.lat = ''.join(zh).lower()
        self.py = letters(''.join(py) + '|')
        self.words = {letters(w) for x in py for w in re.split(r'[\s·/,.?!:;“”"]+', x)}

    def has(self, s):
        k = plain(s)
        return k in self.zh or k in self.bare or plain(TONED.sub('', s)) in self.untoned if k else plain(s, False) in self.raw

    def has_py(self, s):
        k = letters(s)
        # word by word: a Latin word of the line itself (他说 “hello”) is printed as text, without pinyin
        return k in self.py or all(letters(w) in self.py or w.strip('.,:;?!“”"()') .lower() in self.lat
                                   for w in re.split(r'[\s…]+|(?<=[.?!:,;])', s))


def walk(b, path=''):
    """(path, key, string) of every printed field of a block."""
    if isinstance(b, dict):
        for k, v in b.items():
            if k not in NOT_PRINTED:
                yield from walk(v, f'{path}.{k}' if path else k)
    elif isinstance(b, list):
        for i, v in enumerate(b):
            yield from walk(v, f'{path}[{i}]')
    elif isinstance(b, str) and b.strip():
        yield path, re.sub(r'\[\d+\]$', '', path).rsplit('.', 1)[-1], b


def check(book, path):
    doc = json.load(open(os.path.join(TB, f'content_b{book}.json'), encoding='utf-8'))
    soup = BeautifulSoup(open(path, encoding='utf-8'), 'lxml')
    fails, n = [], 0
    for u in doc['bands'][0]['units']:
        un = u['unit_number']
        # the student pages only: the teacher key repeats data-unit and data-ex
        root = [x for x in soup.select(f'[data-unit="{un}"]') if x.name == 'section']
        if not root:
            continue
        for b in u['blocks']:
            for i in b.get('items') or [] if b['type'] == 'exercises' else []:
                T = Text([x for r in root for x in r.select(f'[data-ex="{i["n"]}"]')])
                seen = plain(' '.join(s for k in ITEM for s in strings(i.get(k))))
                for k in ITEM:
                    py = k.endswith('_pinyin')
                    if py and book >= 3:
                        continue
                    if py and any(c in COMPONENTS for z in strings(i.get(k.replace('pinyin', 'zh'))) for c in z):
                        continue                   # a line that shows a character part (⺮) has a reading on each character
                    # an instruction with typed steps prints as its verb, then the steps one by one (render_design.steps_head)
                    parts = (i.get(k) if not i.get('steps_zh') or k not in ('prompt_zh', 'prompt_en') else
                             [i[k].split('：', 1)[0] + '：', *i['steps_zh']] if k == 'prompt_zh' else i.get('steps_en'))
                    for s in strings(parts):
                        # a line to circle in prints its choices where the blank stands (printed book)
                        if (i.get('response_ui') == 'circle' and k in ('stem_zh', 'stem_pinyin') and '＿' in s
                                and 'design' in os.path.basename(path)):
                            pick = i.get('options' if k == 'stem_zh' else 'options_pinyin') or []
                            s = s.replace('＿＿', '（' + ' / '.join(pick) + '）') if pick else s
                        # a frame with squares under it prints its gaps as …… (printed book; render_design.framed)
                        if (i.get('response_ui') == 'grid' and k in ('stem_zh', 'stem_pinyin') and '看拼音' not in i.get('prompt_zh', '')
                                and 'design' in os.path.basename(path)):
                            s = re.sub('[＿_]+', '……', s)
                        if s.strip():
                            n += 1
                            if not (T.has_py(s) if py else T.has(s)):
                                fails.append((un, f'item {i["n"]} {i["kind"]}', k, s))
                for s in [o for r in i.get('reply') or [] for o in r.get('options') or []]:     # R3: the printed choices
                    n += 1
                    if not T.has(s):
                        fails.append((un, f'item {i["n"]} {i["kind"]}', 'reply.options', s))
                for s in strings(i.get('script_zh')):
                    if len(plain(s)) >= 6 and plain(s) not in seen and T.has(s):
                        fails.append((un, f'item {i["n"]} {i["kind"]}', 'script_zh is printed', s))
        T = Text(root)
        for b in [{'type': 'unit', 'title_zh': u['title_zh'], 'title_en': u['title_en'], 'core_sentences': u.get('core_sentences')}] + u['blocks']:
            if b['type'] == 'exercises':
                continue
            for p, k, s in walk(b):
                if book <= 2 and (p.endswith('etymology.zh') or k == 'explain_zh'):
                    continue                       # English only in Books 1-2 (John, 28 Dec 2026)
                py = k.endswith('pinyin')
                if py and book >= 3 and not re.search(r'cards|rows|terms|glossed|glossary|family|compounds', p):
                    continue
                # writing table V3 (Content_Schema_v2_1.md §9): the answers, the script and the must_write list of a home task or
                # of the unit test are for the teacher; a write_sentences cue prints in Pinyin and English only, so its Chinese on the
                # page is the failure (it would give the answer away)
                if b['type'] in ('take_home', 'unit_test') and re.search(r'\b(answer|script_zh|must_write)\b(?!_pinyin)', p):
                    continue
                if b['type'] == 'unit_test' and re.search(r'cues\[\d+\]\.zh$', p):
                    n += 1
                    if T.has(s):
                        fails.append((un, b['type'], f'{p} is printed', s))
                    continue
                # a V3 unit: the 拓展字 strip prints a character, its (first) reading and one word; the rest of the card stays
                # in the data. A recognise card with words of its own prints those, not the generated one.
                if any(x['type'] == 'unit_test' for x in u['blocks']) and 'design' in os.path.basename(path):
                    m = re.fullmatch(r'cards\[(\d+)\]\.(.+)', p) if b['type'] == 'extension' else None
                    if m and m[2] == 'pinyin':
                        s = s.split(' / ')[0]
                    elif m and m[2] != 'character' and not m[2].startswith('compounds[0]'):
                        continue
                    m = re.fullmatch(r'recognise_cards\[(\d+)\]\.word(_pinyin|_en)?', p)
                    if m and b['recognise_cards'][int(m[1])].get('words'):
                        continue
                if k.startswith('recycle_') and book <= 2 and 'design' in os.path.basename(path):
                    continue                       # Books 1-2 in print: the carried-over words are not listed (round 9)
                n += 1
                if not (T.has_py(s) if py else T.has(s)):
                    fails.append((un, b['type'], p, s))
    return n, fails


def main(argv):
    jobs = []
    if '--book' in argv:
        bk = int(argv[argv.index('--book') + 1])
        jobs = [(bk, p) for p in argv if p.endswith('.html')]
    else:
        if '--reader' not in argv:
            jobs.append((1, os.path.join(HERE, 'book1', 'book1_design.html')))
        if '--design' not in argv:
            jobs += [(k, os.path.join(TB, '_r5_reader', f'book{k}.html')) for k in (1, 2, 3, 4)]
    bad = 0
    for bk, p in jobs:
        if not os.path.exists(p):
            print(f'-- {os.path.relpath(p, TB)}: not built')
            bad += 1
            continue
        n, fails = check(bk, p)
        bad += len(fails)
        print(f'{os.path.relpath(p, TB)}: {n} fields, {len(fails)} missing')
        for (un, where, k), v in collections.OrderedDict(((f[0], f[1], f[2]), f[3]) for f in fails).items():
            print(f'   B{bk}U{un} {where} {k}: {v[:70]}')
    print(f'item_fields_check: {bad} failure(s)')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
