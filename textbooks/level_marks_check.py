#!/usr/bin/env python3
"""Levels and sections of the exercises: 必学, 拓展 (stream "L"; called 选做 below), what a child can do alone (solo, teacher page only)
and the section headings (John, 29 and 30 Dec 2026, on versions 2 and 3 of the B1U4 trial).

    python3 level_marks_check.py            # all four books (M3, M5, M7, M9: Book 1 only)
    python3 level_marks_check.py --selftest

  M1  at least four listening exercises, and every one of them, and every task with a teacher script, is 必学
  M2  every 基础写 character is written, and every core sentence pattern used, in a 必学 exercise
      (the patterns: vcaa/units/bNuNN.json, level_marks.core_sentence_frames)
  M3  Book 1: at least six exercises marked solo, and only kinds a child can do without the teacher or a partner
  M4  five to seven 选做 exercises; no 必学 exercise is built on a 选做 one (follows)
  M5  Book 1: the first two exercises need no earlier characters: one heard and done, one matched to pictures (no
      match needed when the first already shows a picture for every choice)
  M6  (a note, not a failure, in Books 2-4: these words were never in an exercise) every character the class reads in this unit stands in the text or in a 必学 exercise, and every must-know
      word in a 必学 exercise
  M7  Book 1: no week, term or year level in the student text of the unit
  M8  the headings among the exercises (exercises.sections): each stands over two exercises or more, no two are alike,
      at most one exercise stands before the first; a heading that says 听 has a listening exercise and one that says 写
      a writing one, and none starts with a 选做 exercise
  M9  Book 1: no "you need not / it is fine not to" on the student pages of the unit: they say what a child can do
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LISTEN = ('listen_point', 'listen_answer')
SOLO_KINDS = {'match', 'fill_blank', 'choose', 'true_false', 'draw_label'}
SEEN = ('prompt_zh', 'stem_zh', 'questions_zh', 'options', 'pairs', 'script_zh', 'passages')
WRITES = ('write_sentence', 'write_paragraph', 'fill_blank', 'reorder', 'copy')
NOT_TO = re.compile(r'不用写|不用抄|不写也|不做也|也没关系|不必|(?:need not|not need to|fine not to|fine to leave)')
TIME = re.compile(r'年级|学期|第.{1,2}周|\b(?:Year|Term|Week)s? \d')


def flat(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        x = list(x.values())
    return '\n'.join(flat(y) for y in x or []) if isinstance(x, (list, tuple)) else ''


def pictured(name, item):
    """True when the book has a picture for every choice of this listen-and-point exercise."""
    if not name.startswith('B1') or item['kind'] != 'listen_point':
        return False
    m = load('design/book1/illustrations/manifest.json')
    have = {e.get('anchor') for v in m.values() if isinstance(v, list) for e in v
            if isinstance(e, dict) and e.get('unit') == int(name[3:])}
    return all(f'exercises item {item["n"]} option {o}' in have for o in item['options'])


def check(name, u, frames, notes=None):
    B = {b['type']: b for b in u['blocks']}
    its = B['exercises']['items']
    must = [i for i in its if i.get('stream') != 'L']
    opt = {i['n'] for i in its if i.get('stream') == 'L'}
    out = []

    def bad(c, m):
        out.append((c, name, m))
    ls = [i for i in its if i['kind'] in LISTEN]
    if len(ls) < 4:
        bad('M1', f'{len(ls)} listening exercises')
    for i in ls + [i for i in its if i.get('script_zh') and i['kind'] not in LISTEN]:     # a teacher script is listening too
        if i['n'] in opt:
            bad('M1', f'listening exercise {i["n"]} is 选做')
    written = set(flat([i.get('must_write') for i in must]))
    for c in B['characters_core']['cards']:
        if c['character'] not in written:
            bad('M2', f'{c["character"]} is not written in a 必学 exercise')
    said = [flat([i.get(k) for k in SEEN + ('answer',)]) for i in must]
    for f in frames or ['(?!)']:
        if not any(re.search(f, s) for s in said):
            bad('M2', f'no 必学 exercise uses the pattern {f}')
    solo = [i for i in its if i.get('solo')]
    if name[1] == '1' and len(solo) < 6:
        bad('M3', f'{len(solo)} exercises to do alone')
    for i in solo:
        # a writing item only as a 选做 one with its example printed (what a quick child does alone)
        kind = i['kind'] in SOLO_KINDS or i['kind'] == 'write_sentence' and i['n'] in opt and i.get('model_first')
        if not kind or re.search('老师|同学|问一问|说一说', flat(i.get('prompt_zh'))) and '别给同学看' not in i['prompt_zh']:
            bad('M3', f'exercise {i["n"]} ({i["kind"]}) is marked solo')
    if not 5 <= len(opt) <= 7:
        bad('M4', f'{len(opt)} 选做 exercises')
    for i in must:
        if i.get('follows') in opt:
            bad('M4', f'exercise {i["n"]} is built on {i["follows"]}, which is 选做')
    if name[1] == '1':      # Books 2-4 have no pictures yet, and no unit is reordered for this (John, 30 Dec)
        a, b = its[0], its[1]
        heard = a['kind'] == 'listen_point' and a['n'] not in opt
        seen = b['kind'] == 'match' and b.get('pairs') and all(p.get('icon') or p.get('pic') for p in b['pairs']) and b['n'] not in opt
        if not (heard and (seen or pictured(name, a))):
            bad('M5', 'the first two exercises are not one heard and done and one matched to pictures')
    met = '\n'.join(said) + flat(B['text'].get('paragraphs_zh')) + flat([x.get('line_zh') for x in B['text'].get('turns') or []])
    read = [c['character'] for t in ('characters_core', 'extension') for c in B[t].get('cards') or []]
    read += [c if isinstance(c, str) else c['character'] for c in B['characters_core'].get('recognise_row') or []]
    gap = bad if name[1] == '1' or notes is None else lambda c, m: notes.append((c, name, m))
    for c in read:
        if c not in met:
            gap('M6', f'{c} is read in no 必学 exercise and not in the text')
    for w in B['vocabulary']['must_know']:
        if not any(w in s for s in said):
            gap('M6', f'must-know word {w} stands in no 必学 exercise')
    for b in u['blocks'] if name[1] == '1' else []:      # M7, M9: in Books 2-4 the hits are story text; open for John
        for k, v in _student(b):
            if TIME.search(v):
                bad('M7', f'{b["type"]}.{k}: {v[:40]}')
            if b['type'] != 'review' and k != 'zh_quote' and NOT_TO.search(v):
                bad('M9', f'{b["type"]}.{k}: {v[:60]}')
    sec = B['exercises'].get('sections') or []
    at = [x['before'] for x in sec]
    if not sec or at[0] > 2 or at != sorted(set(at)) or not set(at) <= {i['n'] for i in its}:
        bad('M8', f'the section headings stand before exercises {at}')
    if len({x['zh'] for x in sec}) < len(sec):
        bad('M8', 'two headings are alike')
    for x, end in zip(sec, at[1:] + [10 ** 6]):
        part = [i for i in its if x['before'] <= i['n'] < end]
        if not all(x.get(k) for k in ('zh', 'pinyin', 'en')):
            bad('M8', f'the heading {x.get("zh")} lacks its pinyin or English')
        if len(part) < 2:
            bad('M8', f'{x["zh"]} stands over a single exercise ({x["before"]})')
        if '听' in x['zh'] and not any(i['kind'] in LISTEN for i in part):
            bad('M8', f'{x["zh"]} (exercise {x["before"]}) has no listening exercise')
        if '写' in x['zh'] and not any(i['kind'] in WRITES for i in part):
            bad('M8', f'{x["zh"]} (exercise {x["before"]}) has no writing exercise')
        if part and part[0]['n'] in opt:
            bad('M8', f'{x["zh"]} starts with a 选做 exercise')
    return out


def _student(x, key=''):
    """Every text a student book prints (teacher notes and answers left out)."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in ('answer_note', 'answer', 'teacher_note', 'script_zh'):
                yield from _student(v, k)
    elif isinstance(x, list):
        for v in x:
            yield from _student(v, key)
    elif isinstance(x, str):
        yield key, x


def load(p):
    with open(os.path.join(HERE, p), encoding='utf-8') as f:
        return json.load(f)


def selftest():
    import copy
    u = load('content_b1.json')['bands'][0]['units'][3]
    fr = load('vcaa/units/b1u04.json')['level_marks']['core_sentence_frames']
    ex = lambda x: {i['n']: i for b in x['blocks'] if b['type'] == 'exercises' for i in b['items']}
    assert check('B1U4', u, fr) == []
    def codes(change):
        x = copy.deepcopy(u)
        change(ex(x), x)
        return {c for c, _, _ in check('B1U4', x, fr)}
    assert 'M1' in codes(lambda e, x: e[9].update(stream='L'))
    assert 'M1' in codes(lambda e, x: e[18].update(stream='L', script_zh=['你好']))
    assert 'M2' in codes(lambda e, x: [i.update(must_write=[c for c in i.get('must_write') or [] if '么' not in c]) for i in e.values()])
    assert 'M3' in codes(lambda e, x: e[18].update(solo=True))
    assert 'M4' in codes(lambda e, x: e[18].update(stream='L'))
    assert 'M5' in codes(lambda e, x: [p.pop('icon') for p in e[2]['pairs']])
    assert 'M6' in codes(lambda e, x: e[21].update(stem_zh='他的头很大。'))
    sec = lambda x: next(b for b in x['blocks'] if b['type'] == 'exercises')['sections']
    assert 'M8' in codes(lambda e, x: sec(x)[0].update(before=3))
    assert 'M8' in codes(lambda e, x: sec(x)[1].update(before=9))
    assert 'M8' in codes(lambda e, x: sec(x)[3].update(zh=sec(x)[0]['zh']))
    assert 'M9' in codes(lambda e, x: e[14].update(prompt_zh='第一个是例子，不用抄。'))
    assert 'M7' in codes(lambda e, x: e[3].update(prompt_en='Week 2: match.'))
    print('selftest ok')


def main(argv):
    if '--selftest' in argv:
        selftest()
        return 0
    names = sorted(load('character_progression_v2.json').get('writing_table_v3', {}).get('units', {}))
    fails, notes = [], []
    for name in names:
        b, n = int(name[1]), int(name[3])
        u = load(f'content_b{b}.json')['bands'][0]['units'][n - 1]
        fails += check(name, u, (load(f'vcaa/units/b{b}u{n:02d}.json').get('level_marks') or {}).get('core_sentence_frames'), notes)
    for c, w, m in fails:
        print(f'FAIL {c} {w}: {m}')
    for c, w, m in notes:
        print(f'NOTE {c} {w}: {m}')
    print(f'level_marks_check: units {", ".join(names) or "none"}: {len(fails)} failure(s), {len(notes)} note(s)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
