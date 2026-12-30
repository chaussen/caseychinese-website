#!/usr/bin/env python3
"""Promotion check (round 10, 28 Dec 2026): a character that is used enough is taught, not supported for ever.

    python3 promotion_check.py              # all four books
    python3 promotion_check.py 1 4          # named books
    python3 promotion_check.py --selftest   # prove that names, labels and instructions do not count

  P1  recognise_row of a unit is not the frozen schedule (recognise_schedule.json)
  P2  a character meets the rule in a book and has no scheduled place: it is not taught by the end of
      that book and recognise_schedule.json late_outcomes names no later unit for it
  P3  a character in a must_know list is taught nowhere in the series
  P4  a support character that support_approved.json does not list (the generator reports support, it
      can never approve it)
  P5  a unit title has a character that is not taught by that unit
  P6  a recognise character has no word row in its unit (a new place: the unit's own rows; a kept or
      moved place: its rows or the recycled words)
  P7  a recognise character is in no sentence of its unit (课文, culture, 拓展阅读, key sentences,
      example sentences, speaking and say models)
  P8  a recognise character is used in no exercise of its unit
  P9  a recognise character is met only once in its unit outside the character list and word list
  P10 a recognise character does not come back in two later units (their review, or their 必写 cards:
       writing it later counts, John, 31 Dec 2026)
  P13 a must_know word has a character that is taught only in a later book with no named
      outcome (late_outcomes), or a must_know
      word of round 9 was dropped although its characters could have been taught (must_know_kept)
  P14 a character is taught nowhere, although the four books together use it in 4 units (3 if it is on
      the VCE Second Language character list; places named in pending_wave2 are open, not failures): the book by book rule cannot see such a character
  P12 a recognise character's printed reading is not the one its word shows, or the word is missing
  P11 a number of characters typed in the front matter is not the number the book teaches

The rule (plan version 5, section 6): in one book, 3 units or 15 uses in lesson text, word list, titles
and exercise items; or in a unit title; or a theme word (listed in the unit and then read in one of its
exercises); or part of a closed set (colours). Names, speaker and role labels, task instructions, notes,
culture boxes, poems and extension pages do not count.
"""
import collections
import json
import os
import re
import sys
import unicodedata

from page_readings import COMPONENTS, HAN, Taught
from pinyin_align import align

HERE = os.path.dirname(os.path.abspath(__file__))
COLOURS = '红黄蓝绿白黑'
NAME_CHARS = set('尔墨娜陈迪嫦娥羿汪伦屈杭')
SOUND_CHARS = {'林': 'a name (林小雨, 桂林)', '克': 'only in sound words (巧克力, 罗布 and the like)', '坡': '新加坡', '隆': '布努隆, 唐人街 names',
               '士': 'only in sound words (的士, 巴士, 贴士, 博士山)', '湾': '台湾 and place names', '江': 'river and street names', '港': '香港',
               '排': 'an instruction word; taken out by the version 5 audit', '组': 'an instruction word; taken out by the version 5 audit'}
# must_know words that must stay: the plan once swapped them out because a character had no place
MUST_KEEP = {(4, 5): ['练习'], (4, 6): ['民族'], (4, 8): ['结束']}
NAMES = ['林小雨', '李小萌', '周望远', '白文文', '刘禹锡', '王之涣', '贺知章', '王安石', '花木兰', '秦始皇', '孟浩然',
         '小红', '明明', '小东', '大卫', '文文', '小美', '小冰', '小阳', '李文', '李天', '小文', '小明', '李明', '林安', '小萌',
         '安娜', '安迪', '小宇', '小海', '方方', '东东', '浩浩', '乐乐', '浩然', '佳佳', '豆豆', '小周', '小华', '陈明',
         '屈原', '李白', '嫦娥', '后羿', '牛郎', '织女', '叶公', '汪伦', '赵翼', '杜甫', '王维', '苏轼', '李绅']
HONOUR = [('王老师', '老师'), ('李老师', '老师'), ('王先生', '先生'), ('陈店长', '店长'), ('陈小姐', '小姐')]
ROLES = ['主席', '组员']
LABELS = ['小记者', '记者', '主持人', '主持', '书店店长', '店长', '买的人', '卖的人', '客人', '服务员', '医生', '病人',
          '店员', '摊主', '导游', '饲养员', '发帖人', '受访者', '报告人', '妈妈', '爸爸', '奶奶', '爷爷', '老师', '同学',
          '小红妈妈', '问', '答', '甲', '乙', '丙', '丁', '天天', '组长', '读者', '听众']
_LAB = '|'.join(sorted(LABELS, key=len, reverse=True))
INSTR = re.compile(r'(一写|一排|一连|一选|一填|一说|一读|一看|一想|一找|一画|一圈|写一条|各写|写出|写下|按.{0,14}(排|写|分|连|次序)|'
                   r'看.{0,4}图|回答问题|选词|填空|连线|画线|圈出|打钩)')
FIELDS = ('stem_zh', 'answer', 'options', 'questions_zh', 'pairs', 'passages', 'script_zh')
ORAL = {'listen_point', 'listen_answer', 'ask_answer', 'speak'}


def blocks(u):
    return {b['type']: b for b in u['blocks']}


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if not (k.endswith('_en') or k == 'en' or 'pinyin' in k or k in ('en_label', 'purpose', 'skill')):
                yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


def clean(s, book, unit, task=False):
    """Take out names, speaker and role labels and (task=True) instruction sentences."""
    s = re.sub(r'(小?记者)（[^）]*）[：:]', '', s)
    for a, b in HONOUR:
        s = s.replace(a, b)
    for a in sorted(NAMES, key=len, reverse=True):
        s = s.replace(a + '：', '').replace(a + ':', '').replace(a, '')
    if (book, unit) in ((3, 6), (4, 6)):
        s = s.replace('小雨', '')
    if (book, unit) == (4, 6):
        s = s.replace('安安', '')
    if book == 2:
        s = re.sub(r'天天(?=[：:、])', '', s)
    s = re.sub(r'(^|[。？！…”）)—\s｜])(?:%s)[：:]' % _LAB, r'\1', s)
    s = re.sub(r'[（(][甲乙丙丁][）)]', '', s)
    for a in ROLES:
        s = s.replace(a, '')
    if task:
        s = ''.join(x for x in re.split(r'(?<=[。？！?!\n])', s) if not INSTR.search(x))
    return s


class Unit:
    def __init__(self, book, u):
        self.book, self.n, self.u, B = book, u['unit_number'], u, blocks(u)
        self.B = B
        c = lambda s, t=False: clean(s, book, self.n, t)
        t = B['text']
        self.title = u['title_zh']
        self.lesson = '\n'.join(c(x) for x in (t.get('paragraphs_zh') or []) + [y['line_zh'] for y in t.get('turns') or []])
        self.words = '\n'.join(c(r['word']) for r in B['vocabulary']['rows'])
        self.items = {}
        for i in B['exercises']['items']:
            self.items[i['n']] = '\n'.join(c(x, f in ('stem_zh', 'questions_zh')) for f in FIELDS if i.get(f) for x in strings(i[f]))
        self.exercises = '\n'.join(self.items.values())
        sent = [self.lesson, c(B['culture'].get('body_zh') or '')]
        sent += [c(x) for x in B['extension']['reading'].get('paragraphs_zh') or []]
        sent += [c(x.get('zh', '')) for x in u.get('core_sentences') or []]
        for k in ('characters_core', 'extension'):
            sent += [c(x['example_sentence']['zh']) for x in B[k]['cards']]
        for k, f in (('speaking', 'model'), ('activity', 'say_model')):
            m = B[k].get(f)
            if m:
                sent.append(c(m.get('zh', '')))
        self.sentences = '\n'.join(sent)
        self.recycled = ''.join((B.get('review') or {}).get('recycle_words') or [])
        self.row = B['characters_core']['recognise_row']

    def count(self, ch):
        return sum(x.count(ch) for x in (self.title, self.lesson, self.words, self.exercises))

    def theme(self, ch):
        """Listed in the unit's words and then read in a non-oral exercise."""
        if ch not in self.words:
            return False
        for i in self.B['exercises']['items']:
            if i['kind'] in ORAL:
                continue
            for f in ('answer', 'options', 'pairs', 'stem_zh'):
                if i.get(f) and any(ch in clean(s, self.book, self.n, f == 'stem_zh') for s in strings(i[f])):
                    return True
        return False


def meets(units, book, ch):
    if ch in COMPONENTS or ch in NAME_CHARS:
        return None
    us = [u for u in units if u.count(ch)]
    if not us:
        return None
    if any(ch in u.title for u in units):
        return 'in a unit title'
    if book == 1 and ch in COLOURS:
        return 'colour set'
    if any(u.theme(ch) for u in us):
        return 'theme word listed and read (Unit %s)' % ', '.join(str(u.n) for u in us if u.theme(ch))
    if len(us) >= 3:
        return 'used in %d units' % len(us)
    n = sum(u.count(ch) for u in us)
    return 'used %d times' % n if n >= 15 else None


def load(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return json.load(f)


def check(books=(1, 2, 3, 4), T=None):
    T = T or Taught()
    sched = load('recognise_schedule.json')
    late = {x['character']: x for x in sched['late_outcomes']}
    appr = load('support_approved.json')['books'] if os.path.exists(os.path.join(HERE, 'support_approved.json')) else {}
    fails = []
    F = lambda code, where, msg: fails.append((code, where, msg))
    docs = {b: load(f'content_b{b}.json') for b in (1, 2, 3, 4)}
    allu = {b: [Unit(b, u) for u in docs[b]['bands'][0]['units']] for b in docs}
    seq = [(b, u.n) for b in (1, 2, 3, 4) for u in allu[b]]
    review = {(b, u.n): set((u.B.get('review') or {}).get('recognise_chars') or []) | set((u.B.get('review') or {}).get('read_chars') or [])
              for b in allu for u in allu[b]}
    written = {(b, u.n): {x['character'] for x in u.B['characters_core']['cards']} for b in allu for u in allu[b]}
    for b in books:
        units = allu[b]
        for u in units:
            w = f'B{b}U{u.n}'
            plan = sched['units'][w]
            want = [x['character'] for x in plan]
            if u.row != want:
                F('P1', w, f'recognise row is not the schedule: missing {"".join(c for c in want if c not in u.row) or "-"}, '
                           f'extra {"".join(c for c in u.row if c not in want) or "-"}')
            for c in HAN.findall(u.title):
                if not T.is_taught(c, b, u.n):
                    F('P5', w, f'title character {c} is not taught by this unit')
            for x in plan:
                c = x['character']
                if c not in u.words and not (x['place'] != 'new' and c in u.recycled):
                    F('P6', w, f'{c}: no word row')
                if c not in u.sentences:
                    F('P7', w, f'{c}: in no sentence')
                n_ex = sum(1 for v in u.items.values() if c in v)
                if not n_ex:
                    F('P8', w, f'{c}: used in no exercise')
                if u.sentences.count(c) + n_ex < 2:
                    F('P9', w, f'{c}: met only {u.sentences.count(c) + n_ex} time(s) outside the lists')
                k = seq.index((b, u.n))
                later = seq[k + 1:]
                back = comes_back(c, later, review, written)
                if len(later) < 3:                     # the last units also come back in the book's own review
                    back += c in (docs[b]['bands'][0]['back_matter']['review']['blocks'][0].get('recognise_chars') or [])
                if back < min(2, len(later) + 1):
                    F('P10', w, f'{c}: comes back in {back} later unit(s), in review or to write')
            for x in u.B['characters_core'].get('recognise_cards') or []:
                if not x['word']:
                    continue
                al = align(x['word'], x['word_pinyin'])
                got = {re.sub(r"['\u2019]", '', x['word_pinyin'][a:z]).lower() for i, a, z in al or [] if x['word'][i] == x['character']}
                own = {r.strip().lower() for r in x['pinyin'].split('/')}
                plain = {unicodedata.normalize('NFD', r).encode('ascii', 'ignore').decode() for r in own}   # 朋友 péngyou: a light tone is fine
                if got and not got & own and not got & plain and not (x['character'] in '一不' and got <= {'yí', 'yì', 'bú', 'yi', 'bu'}):
                    F('P12', w, f"{x['character']}: card reading {x['pinyin']}, but its word {x['word']} reads {x['word_pinyin']}")
            for c in sorted(set(u.u.get('s_support') or [])):
                if c not in (appr.get(str(b)) or {}):
                    F('P4', w, f'support character {c} is not in support_approved.json')
            for m in u.B['vocabulary']['must_know']:
                for c in HAN.findall(m if isinstance(m, str) else m.get('word', '')):
                    f = T.first(c)
                    if f is None and c not in NAME_CHARS:
                        F('P3', w, f'must_know {m}: {c} is taught nowhere in the series')
                    elif f and f[0] > b and c not in late:
                        F('P13', w, f'must_know {m}: {c} is taught only at B{f[0]}U{f[1]}')
            for m in MUST_KEEP.get((b, u.n), []):
                if m not in u.B['vocabulary']['must_know']:
                    F('P13', w, f'must_know word {m} was dropped')
        chars = {c for u in units for c in HAN.findall(u.title + u.lesson + u.words + u.exercises)}
        for c in sorted(chars):
            f = T.first(c)
            if f and f[0] <= b:
                continue
            why = meets(units, b, c)
            if not why:
                continue
            if c in late and f and late[c]['taught'] == f'B{f[0]}U{f[1]}':   # a named later unit
                continue
            F('P2', f'B{b}', f'{c} meets the rule ({why}) and has no scheduled place' + (f' (taught only at B{f[0]}U{f[1]})' if f else ''))
        for msg in typed_numbers(docs[b], b, units):
            F('P11', f'B{b}', msg)
    if set(books) == {1, 2, 3, 4}:                     # the series as a whole
        vce = set(json.load(open(os.path.join(HERE, 'vcaa', 'vce_chinese_sl.json'), encoding='utf-8'))['character_list'])
        every = [u for b in (1, 2, 3, 4) for u in allu[b]]
        for c in sorted({c for u in every for c in HAN.findall(u.title + u.lesson + u.words + u.exercises)}):
            if T.first(c) or c in COMPONENTS or c in NAME_CHARS or c in SOUND_CHARS or c in {x['character'] for x in sched.get('pending_wave2', [])}:
                continue
            us = [f'B{u.book}U{u.n}' for u in every if u.count(c)]
            if len(us) >= (3 if c in vce else 4):
                F('P14', 'series', f'{c} is used in {len(us)} units ({" ".join(us)}) and taught in none')
    return fails


CN = '零一二三四五六七八九'


def cn(n):
    if n < 10:
        return CN[n]
    if n < 20:
        return '十' + (CN[n % 10] if n % 10 else '')
    if n < 100:
        return CN[n // 10] + '十' + (CN[n % 10] if n % 10 else '')
    r = n % 100
    return CN[n // 100] + '百' + ('' if not r else ('零' + CN[r] if r < 10 else (('一' if r < 20 else '') + cn(r))))


def comes_back(c, later, review, written):
    """How many later units bring the character back: in their review, or by teaching everyone to write it."""
    return sum(1 for y in later if c in review[y] or c in written[y])


def typed_numbers(doc, b, units):
    """The front matter states how many characters a book has to recognise; the number is the schedule's."""
    fm = doc['bands'][0]['front_matter']
    total = sum(len(u.row) for u in units)
    sizes = sorted({len(u.row) for u in units})
    zh = ''.join(fm['dear_student']['paragraphs'])
    en = fm['dear_student']['en'] + ' ' + ' '.join(c['en'] for c in fm['conventions'] if c['zh'] in ('认一认', '会认 (R)'))
    out = []
    if cn(total) not in zh and str(total) not in zh:
        out.append(f'the letter to the student does not say {cn(total)} (the number of characters to recognise)')
    if str(total) not in en:
        out.append(f'the English front matter does not say {total} characters to recognise')
    if re.search(r'八个(?:要)?认|认八个', zh) or re.search(r'\b[Ee]ight (?:characters a unit|to recognise)', en):
        out.append(f'the front matter still says eight a unit (it is {sizes[0]}' + (f' to {sizes[-1]}' if len(sizes) > 1 else '') + ')')
    return out


def selftest():
    s = clean('明明：小红，你好！妈妈：林小雨来了。', 1, 1)
    assert '明' not in s and '红' not in s and '妈' not in s and '林' not in s, s
    assert '按' not in clean('按次序排一排。', 2, 1, True)
    assert cn(16) == '十六' and cn(120) == '一百二十' and cn(112) == '一百一十二' and cn(96) == '九十六'
    rv, wr = {1: {'向'}, 2: set(), 3: set()}, {1: set(), 2: set(), 3: {'向'}}
    assert comes_back('向', [1, 2, 3], rv, wr) == 2 and comes_back('向', [2], rv, wr) == 0
    print('selftest ok')


def main(argv):
    if '--selftest' in argv:
        selftest()
        return 0
    books = [int(a) for a in argv if a.isdigit()] or [1, 2, 3, 4]
    fails = check(books)
    if '--brief' not in argv:
        for c, w, m in fails:
            print(f'FAIL {c} {w}: {m}')
    n = collections.Counter((c, w[:2]) for c, w, _ in fails)
    for c in sorted({k[0] for k in n}, key=lambda x: int(x[1:])):
        print(f'  {c}: ' + ', '.join(f'{b} {n[c, b]}' for b in ('B1', 'B2', 'B3', 'B4') if n[c, b]))
    print(f'promotion_check: {len(fails)} failure(s)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
