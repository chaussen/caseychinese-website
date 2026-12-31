#!/usr/bin/env python3
"""How each task of the Book 1 student page is answered (John, 31 Dec 2026).

    python3 answer_check.py              # Book 1
    python3 answer_check.py --selftest

  A1  every exercise declares response_ui (never "none"), and the mode is one its kind allows
  A2  the Chinese instruction names the act of that mode (圈, 勾, 连, 写字母, 描, 画 …); 选一选 names none and is not used
  A3  a reading question is answered by ticking one printed choice or by writing a word of at most four
      characters that the book has taught to write: never by writing a sentence
  A4  an instruction that says 照例子 / 照样子 has its example in example_zh, apart from the numbered sub-items
  A5  拓展 (stream "L") states why it asks more than the core: new_text, own_words or open_role
  A6  no heading names an action that no exercise under it asks for
  A7  no 怪物 on a student page
  A8  one place to write: a sentence frame with squares is written whole in them (整句写在格子里), and no
      instruction asks to complete a line and then copy it out
  A9  a reading (passages) carries no Pinyin of its own: the page prints readings, so one typed in prints twice
  A10 response_ui is "mixed" exactly when reply[] holds more than one way of answering
  A11 a line with two question marks has choices marked as answering both (reply.answers_both)
  A12 the English prompt names the same other items as the Chinese one (item N / 第N题)
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODES = {'listen_point': ('oral', 'circle', 'colour'), 'listen_answer': ('oral', 'tick', 'line', 'number', 'blank', 'mixed'),
         'match': ('line',), 'find_radical': ('circle',), 'true_false': ('tick',), 'fill_blank': ('blank',),
         'choose': ('circle', 'letter', 'blank'), 'reorder': ('number', 'letter'), 'write_sentence': ('grid', 'trace'),
         'write_paragraph': ('grid',), 'draw_label': ('draw',), 'translate': ('oral',), 'ask_answer': ('oral', 'draw'),
         'speak': ('oral', 'draw'), 'read_answer': ('tick', 'blank', 'mixed')}
VERB = {'circle': '圈', 'tick': '勾', 'line': '连', 'letter': '字母|写 A', 'blank': '写|填|抄', 'number': '写',
        'grid': '写', 'trace': '描', 'draw': '画|填|记|涂|标', 'colour': '涂', 'oral': '.', 'mixed': '勾'}
REASONS = ('new_text', 'own_words', 'open_role')
HEAD = {'听': '听', '说': '说|问|演|猜', '读': '读', '写': '写|描|填', '问': '问', '画': '画', '演': '演', '比': '比'}
HAN = re.compile(r'[\u4e00-\u9fff]')
CN = '零一二三四五六七八九十'


def cn(s):
    a, t, c = s.partition('十')
    return (CN.index(a) if a else 1) * 10 + (CN.index(c) if c else 0) if t else CN.index(s)


def check(doc):
    out, written = [], set()
    for u in doc['bands'][0]['units']:
        n = u['unit_number']
        blocks = {b['type']: b for b in u['blocks']}
        for t in ('characters_core', 'extension'):
            written |= {c['character'] for c in blocks[t].get('cards') or []}
        ex = blocks['exercises']
        for i in ex['items']:
            at, kind, ui, z = f'U{n}Q{i["n"]}', i['kind'], i.get('response_ui'), i.get('prompt_zh') or ''

            def bad(c, m):
                out.append((c, at, m))
            if ui not in MODES.get(kind, ()):
                bad('A1', f'{kind} answered by {ui!r}')
            elif not re.search(VERB[ui], z):
                bad('A2', f'{ui} but the instruction does not say so: {z}')
            ways = {r.get('by') for r in i.get('reply') or []}
            if (ui == 'mixed') != (len(ways) > 1):
                bad('A10', f'answered by {sorted(ways)}, declared {ui!r}')
            if ui == 'mixed' and 'write' in ways and '写' not in z:
                bad('A2', f'some answers are written and the instruction does not say so: {z}')
            for q, r in zip(i.get('questions_zh') or [], i.get('reply') or []):
                if q.count('？') > 1 and not r.get('answers_both'):
                    bad('A11', f'two questions, one set of choices: {q}')
            named = {cn(m) for m in re.findall(r'第([一二三四五六七八九十]+)题', z)}
            english = {int(m) for m in re.findall(r'items? (\d+)', i.get('prompt_en') or '')}
            if named != english:
                bad('A12', f'Chinese names items {sorted(named)}, English {sorted(english)}')
            if '选一选' in z:
                bad('A2', f'选一选 names no action: {z}')
            if kind == 'read_answer' or i.get('reply'):
                reply = i.get('reply') or []
                if len(reply) != len(i.get('questions_zh') or []):
                    bad('A3', f'{len(reply)} reply modes for {len(i.get("questions_zh") or [])} questions')
                for r, a in zip(reply, i.get('answer') or []):
                    if r.get('by') == 'tick':
                        opts = r.get('options') or []
                        if len(set(opts)) < 2 or (r.get('key') not in opts and not str(a).startswith('（')):
                            bad('A3', f'choices {opts} with answer {r.get("key")!r}')
                    elif r.get('by') == 'write':
                        k = r.get('key') or ''
                        if not 0 < len(k) <= 4 or set(HAN.findall(k)) - written:
                            bad('A3', f'{k!r} is longer than four or not yet taught to write')
                    else:
                        bad('A3', f'reply mode {r.get("by")!r}')
            if re.search('照例子|照样子|第一[个句]是例子', z) and not i.get('example_zh'):
                bad('A4', f'no example_zh: {z}')
            framed = isinstance(i.get('stem_zh'), list) and any('＿' in s or '……' in s for s in i['stem_zh'] if isinstance(s, str))
            if kind == 'write_sentence' and ui == 'grid' and framed and '整句写在格子里' not in z and '看拼音' not in z:
                bad('A8', f'a frame with squares, and no word that the sentence goes in them: {z}')
            if re.search('抄写一遍|再抄', z):
                bad('A8', f'asks for the sentence twice: {z}')
            for psg in i.get('passages') or []:
                for line in psg.get('zh') or []:
                    if re.search('[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]', line):
                        bad('A9', f'Pinyin typed into a reading: {line}')
            if i.get('model_first'):
                bad('A4', 'model_first: the model is still a numbered sub-item')
            if i.get('stream') == 'L' and i.get('extend') not in REASONS:
                bad('A5', f'拓展 without a reason ({i.get("extend")!r})')
            if i.get('stream') != 'L' and i.get('extend'):
                bad('A5', 'a core exercise carries a reason for 拓展')
        sec = ex.get('sections') or []
        for s, end in zip(sec, [x['before'] for x in sec[1:]] + [10 ** 6]):
            under = ''.join(i.get('prompt_zh') or '' for i in ex['items'] if s['before'] <= i['n'] < end)
            for v in re.findall(r'(.)一\1', s['zh'].replace('回头看一看', '')):
                if not re.search(HEAD.get(v, v), under):
                    out.append(('A6', f'U{n}', f'heading {s["zh"]}: no exercise under it says {v}'))
        for b in u['blocks']:
            for k, t in _strings(b):
                if '怪物' in t:
                    out.append(('A7', f'U{n}', f'{b["type"]}.{k}: {t[:40]}'))
    return out


def _strings(x, key=''):
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in ('answer_note', 'teacher_note'):
                yield from _strings(v, k)
    elif isinstance(x, list):
        for v in x:
            yield from _strings(v, key)
    elif isinstance(x, str):
        yield key, x


def load():
    with open(os.path.join(HERE, 'content_b1.json'), encoding='utf-8') as f:
        return json.load(f)


def selftest():
    import copy
    doc = load()

    def codes(change):
        d = copy.deepcopy(doc)
        u = d['bands'][0]['units']
        ex = lambda n: next(b for b in u[n - 1]['blocks'] if b['type'] == 'exercises')
        change(lambda n, q: ex(n)['items'][q - 1], ex)
        return {c for c, _, _ in check(d)}
    assert 'A1' in codes(lambda i, ex: i(1, 7).update(response_ui='oral'))
    assert 'A2' in codes(lambda i, ex: i(1, 7).update(prompt_zh='读一读。'))
    assert 'A2' in codes(lambda i, ex: i(1, 7).update(prompt_zh='选一选，圈一圈。'))
    assert 'A3' in codes(lambda i, ex: i(1, 18)['reply'].__setitem__(0, {'by': 'write', 'key': '她是澳大利亚人'}))
    assert 'A3' in codes(lambda i, ex: i(1, 18).pop('reply'))
    assert 'A8' in codes(lambda i, ex: i(1, 14).update(prompt_zh='照例子写两句话。'))
    assert 'A8' in codes(lambda i, ex: i(1, 14).update(prompt_zh='先补全句子，再完整抄写一遍，整句写在格子里。'))
    assert 'A9' in codes(lambda i, ex: i(6, 16)['passages'][1]['zh'].append('可乐　kělè'))
    assert 'A4' in codes(lambda i, ex: i(1, 14).pop('example_zh'))
    assert 'A5' in codes(lambda i, ex: i(1, 7).update(stream='L'))
    assert 'A6' in codes(lambda i, ex: ex(1)['sections'][0].update(zh='写一写'))
    assert 'A7' in codes(lambda i, ex: i(4, 23).update(prompt_zh='画一个小怪物。'))
    assert 'A10' in codes(lambda i, ex: i(6, 16).update(response_ui='tick'))
    assert 'A11' in codes(lambda i, ex: i(5, 16)['questions_zh'].__setitem__(5, '虫子是不是动物？小红说什么？'))
    assert 'A12' in codes(lambda i, ex: i(3, 18).update(prompt_en='Say it.'))
    print('selftest ok')


def main(argv):
    if '--selftest' in argv:
        selftest()
        return 0
    fails = check(load())
    for c, w, m in fails:
        print(f'FAIL {c} {w}: {m}')
    print(f'answer_check: Book 1: {len(fails)} failure(s)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
