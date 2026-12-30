#!/usr/bin/env python3
"""Writing-table check (table V3, signed by John on 29 December 2026).

    python3 writing_plan_check.py            # the units already rebuilt to the table
    python3 writing_plan_check.py --selftest

The units it reads are the ones character_progression_v2.json names in writing_table_v3.units. In each:

  W1  the write cards are the table's: core = 基础写, extension = 选做写, in the same order in the book,
      the progression and writing_plan_v3.json
  W2  every writing task (an exercise the student writes characters in, a take-home writing day, a test
      question) lists its key words (必考关键词) in must_write, or an empty list when everything is copied
  W3  every character of a key word is 基础写 in this unit or an earlier one (table V3); never 选做, never read only
  W4  every other character of the model answer is 基础写 by now, or printed in the task to copy, or the task
      may be written in Pinyin (pinyin_ok; the teacher page says so)
  W5  选做 stays a choice: the test has exactly one 选做 question and it is the last; a take-home 选做 swap asks
      for no more strokes than the task it replaces (5% over at most); no 选做 task lists key words
  N   not a failure: a character that table V3 teaches earlier but the book, in a unit not yet rebuilt, does not
      teach to write yet, although a model answer uses it
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HAN = re.compile(r'[\u4e00-\u9fff]')
WRITES = {'write_sentence', 'write_paragraph', 'fill_blank'}
N_CN = {'两': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9, '十': 10}
KEYWORDS = 'must_write'


def load(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return json.load(f)


def han(x):
    """Every Chinese character in a string, a list or a dict's strings."""
    if isinstance(x, str):
        return HAN.findall(x)
    if isinstance(x, dict):
        x = x.values()
    return [c for y in x or [] for c in han(y)]


def writes(i):
    """Does the student write characters in this exercise?"""
    if i['kind'] in WRITES:
        return True
    if i['kind'] == 'draw_label':
        return True
    return i.get('response_ui') in ('blank', 'grid', 'trace') and i['kind'] in ('read_answer', 'listen_answer', 'reorder')


def printed(i):
    """What the student can copy from: everything printed in the task itself."""
    return set(han([i.get(k) for k in ('prompt_zh', 'stem_zh', 'questions_zh', 'options', 'passages', 'task_zh')]))


def task(where, i, core, book, fails, notes, bare=False):
    """W2 to W4 and N for one writing task. core: 基础写 by this unit in table V3; book: what the book teaches to write by now."""
    if KEYWORDS not in i:
        fails.append(('W2', where, 'no key words listed (must_write)'))
        return
    key = han(i[KEYWORDS])
    bad = sorted({c for c in key if c not in core})
    if bad:
        fails.append(('W3', where, f'key word character {"".join(bad)} is not 基础写 by this unit'))
    if i.get('choice') is True and key:
        fails.append(('W5', where, 'a 选做 task lists key words'))
    # a sentence printed as the model is not the student's answer
    a = i.get('answer') or []
    a = a[1:] if i.get('model_first') else a
    out = set(printed(i)) if not bare else set()
    free = [c for c in han([re.sub(r'（[^）]*）', '', x) if isinstance(x, str) else x for x in (a if isinstance(a, list) else [a])])
            if c not in core and c not in out]
    if free and not i.get('pinyin_ok'):
        fails.append(('W4', where, f'the answer needs {"".join(sorted(set(free)))}: not 基础写, not printed to copy, no Pinyin allowed'))
    late = sorted({c for c in key + han(a) if c in core and c not in book})
    if late:
        copy_ = all(c in out and c not in key for c in late)
        notes.append((where, f'{"".join(late)}: 基础写 in an earlier unit of table V3, not taught to write by the book yet'
                      + ('; printed here to copy' if copy_ else '; NOT printed here')))


def check(doc, plan, prog, names):
    fails, notes, load_ = [], [], []
    order = [f'B{b}U{u}' for b in (1, 2, 3, 4) for u in range(1, 9)]
    strokes = {}
    for u in doc['bands'][0]['units']:
        for b in u['blocks']:
            for c in b.get('cards') or [] if b['type'] in ('characters_core', 'extension') else []:
                strokes[c['character']] = c['stroke_count']
    for name in names:
        b_, n = int(name[1]), int(name[3])
        if doc['bands'][0]['band_number'] != b_:
            continue
        u = doc['bands'][0]['units'][n - 1]
        B = {b['type']: b for b in u['blocks']}
        want = plan['units'][name]
        rows = [c for c in prog['characters'] if (c['band'], c['unit']) == (b_, n)]
        got = {'core': ''.join(c['character'] for c in B['characters_core']['cards']),
               'choice': ''.join(c['character'] for c in B['extension']['cards'])}
        mst = {'core': ''.join(c['character'] for c in rows if c['tier'] == 'core'),
               'choice': ''.join(c['character'] for c in rows if c['tier'] == 'ext')}
        for k in ('core', 'choice'):
            if not want[k] == got[k] == mst[k]:
                fails.append(('W1', name, f'{k}: table {want[k]}, book {got[k]}, progression {mst[k]}'))
        core = {c for x in order[:order.index(name) + 1] for c in plan['units'][x]['core']}
        book = {c['character'] for c in prog['characters'] if (c['band'], c['unit']) <= (b_, n)}
        for i in B['exercises']['items']:
            if writes(i):
                task(f'{name} exercise {i["n"]}', i, core, book, fails, notes)
        for tr in B['take_home']['tracks']:
            for d in tr['days']:
                if d.get('purpose') not in ('HC', 'HW', 'HT'):
                    continue
                where = f'{name} take home, day {d["day"]}'
                task(where, d, core, book, fails, notes)
                ch = d.get('choice')
                if ch:
                    s0, s1 = home_strokes(d['task_zh'], '', strokes), home_strokes(ch['zh'], d['task_zh'], strokes)
                    load_.append((where, s0, s1))
                    if s1 > 1.05 * s0:
                        fails.append(('W5', where, f'选做 asks for {s1} strokes, the task it replaces for {s0}'))
        t = B.get('unit_test')
        if not t:
            fails.append(('W5', name, 'no unit test'))
        else:
            ch = [p['n'] for p in t['parts'] if p.get('choice')]
            if ch != [t['parts'][-1]['n']]:
                fails.append(('W5', name, f'选做 questions of the test: {ch}; it must be the last one, and only that'))
            for p in t['parts']:
                if p['kind'] == 'pinyin_write':
                    task(f'{name} test {p["n"]}', dict(p, answer=[w['answer'] for w in p['words']]), core, book, fails, notes, bare=True)
                elif p['kind'] == 'write_sentences':
                    task(f'{name} test {p["n"]}', p, core, book, fails, notes, bare=True)
    return fails, notes, load_


def home_strokes(zh, main, strokes):
    """The strokes a take-home copying line asks for: 写 X、Y，每个字写六遍 / 上面五个字改成写三遍，再把 X、Y 各写三遍."""
    tot, last = 0, []
    for part in re.split('[，。？！]', zh):
        t = re.search('([两三四五六七八九十])遍', part)
        cs = [c for c in re.findall('(?<=[写把、])[\u4e00-\u9fff](?=、|$|各?写)', part)]
        if cs:
            last = cs
        if t:
            who = han_list(main) if re.search('上面.个字', part) else last
            tot += N_CN[t[1]] * sum(strokes[c] for c in who)
    return tot


def han_list(zh):
    return re.findall('(?<=[写、])[\u4e00-\u9fff](?=、|，)', zh)


def selftest():
    core, book = set('我的头手很大小是什么你叫不'), set('我的头手很大小是什么你叫')
    def go(**i):
        f, n = [], []
        task('x', i, core, book, f, n)
        return [c for c, _, _ in f], n
    assert go(answer=['我的头很大。'], must_write=['头', '大']) == ([], [])
    assert go(answer=['我的头很大。'])[0] == ['W2']
    assert go(answer=['我的脚很大。'], must_write=['脚'])[0] == ['W3', 'W4']
    assert go(answer=['我的脚很大。'], must_write=['大'], stem_zh=['脚 jiǎo'])[0] == []
    assert go(answer=['我的脚很大。'], must_write=['大'], pinyin_ok=True)[0] == []
    assert go(answer=['我不大。'], must_write=['不'])[1]
    st = dict(大=3, 小=3, 毛=4)
    assert home_strokes('在练习本上写大、小，每个字写六遍。', '', st) == 36
    assert home_strokes('上面两个字改成写三遍，再把毛、小各写三遍。', '在练习本上写大、小，每个字写六遍。', st) == 39
    print('selftest ok')


def main(argv):
    if '--selftest' in argv:
        selftest()
        return 0
    plan, prog = load('writing_plan_v3.json'), load('character_progression_v2.json')
    names = sorted(prog.get('writing_table_v3', {}).get('units', {}))
    fails, notes, loads = [], [], []
    for b in sorted({int(x[1]) for x in names}):
        f, n, l = check(load(f'content_b{b}.json'), plan, prog, names)
        fails += f
        notes += n
        loads += l
    for w, m in notes:
        print(f'NOTE {w}: {m}')
    for w, a, b in loads:
        print(f'LOAD {w}: 基础 {a} strokes; with 选做 {b}')
    for c, w, m in fails:
        print(f'FAIL {c} {w}: {m}')
    print(f'writing_plan_check: units {", ".join(names) or "none"}: {len(fails)} failure(s), {len(notes)} note(s)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
