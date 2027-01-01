#!/usr/bin/env python3
"""Exercise-design check (CFCS_Exercise_Design_Reviewer.md §5). Locate-only.

Reads each unit's exercise set and reports ED1, ED2, ED5-ED7, ED11, ED13 and TH1-TH6 (fail; ED3-ED4 retired in run 4) and ED8-ED10, ED12 and TH7 (advisory).
Advisory items with a verdict in exercise_design_waivers.json are listed as answered.

Usage: python3 exercise_check.py [--book N] [--json out.json] [--quiet]
Exit code 1 when any fail is found.
"""
import json, re, sys, os, argparse

HERE = os.path.dirname(os.path.abspath(__file__))

PURPOSE = {
    # code: (skill, stage)
    'RL': ('听说', 1), 'UL': ('听说', 1), 'RM': ('读写', 1), 'RC': ('读写', 1),
    'FC': ('读写', 2), 'FW': ('读写', 2), 'FG': ('读写', 2), 'WC': ('读写', 2), 'WP': ('读写', 2),
    'UT': ('读写', 3), 'UR': ('读写', 3), 'MZ': ('读写', 3),
    'SI': ('听说', 4), 'ME': ('听说', 4), 'WS': ('读写', 4),
    'SP': ('听说', 5), 'WT': ('读写', 5), 'DL': ('读写', 5),
}
SKILL_FREE = {'ME'}          # ME may be 听说 (said) or 读写 (written)
CLOSED = {'fill_blank', 'choose', 'reorder', 'read_answer', 'listen_answer', 'translate'}
CN_NUM = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9, '十': 10}


def cn_to_int(s):
    if s.isdigit():
        return int(s)
    if s == '十':
        return 10
    if s.startswith('十'):
        return 10 + CN_NUM[s[1]]
    if s.endswith('十'):
        return CN_NUM[s[0]] * 10
    if '十' in s:
        a, b = s.split('十')
        return CN_NUM[a] * 10 + CN_NUM[b]
    return CN_NUM[s]


def norm(s):
    s = re.sub(r'[＿_…]+', '', s)
    s = re.sub(r'[\s，。？！、：；“”‘’（）()《》,.?!:;\'"/／·\-—]', '', s)
    return s


def lines_of(item):
    """Question and task lines that a student reads or hears as a prompt."""
    out = []
    for key in ('questions_zh', 'stem_zh'):
        v = item.get(key)
        if not v:
            continue
        if item.get('kind') == 'reorder' and key == 'stem_zh':
            continue                       # token lists, not lines
        if item.get('kind') in ('read_answer', 'listen_answer') and key == 'stem_zh':
            continue                       # the passage itself, not a question
        vals = v if isinstance(v, list) else [v]
        for x in vals:
            if isinstance(x, str):
                out.append(x)
    if item.get('kind') == 'translate' and item.get('stem_en'):
        ans = item.get('answer') or []
        out += [a for a in (ans if isinstance(ans, list) else [ans]) if isinstance(a, str)]
    return [x for x in out if len(norm(x)) >= 4]


def is_q(s):
    return s.rstrip().endswith(('？', '?'))


def clauses(s):
    """Question clauses in a string (a task line may hold several, or a lead-in like 说一说：)."""
    return [c for c in re.findall(r'[^：:。！!？?\n]+[？?]', s) if len(norm(c)) >= 4]


def other_tasks(u):
    """Task strings in the unit's other blocks: (where, strings, severity)."""
    out = []
    for b in u['blocks']:
        t = b.get('type')
        if t == 'text':
            out.append(('the 课文 questions', [x.get('zh', '') for x in b.get('after_tasks', [])], 'fail'))
        elif t == 'extension':
            r = b.get('reading') or {}
            out.append(('the 拓展阅读 questions', [x.get('zh', '') for x in r.get('after_tasks', [])], 'fail'))
            w = b.get('writing_task') or {}
            out.append(('the extension writing task', [w.get('zh', '')] + list(w.get('scaffold_zh') or []), 'fail'))
        elif t == 'take_home':
            out.append(('the take-home tasks', [d.get('task_zh', '') for tr in b.get('tracks', []) for d in tr.get('days', [])], 'fail'))
        elif t == 'review':
            out.append(('the review prompts', [x.get('zh', '') for x in b.get('say_prompts', [])], 'advisory'))
        elif t == 'activity':
            out.append(('the activity', [x.get('zh', '') if isinstance(x, dict) else x for x in b.get('steps', [])], 'advisory'))
    return out


def bigrams(s):
    s = norm(s)
    return {s[i:i + 2] for i in range(len(s) - 1)}


def text_refs(obj):
    s = json.dumps(obj, ensure_ascii=False)
    return [cn_to_int(m) for m in re.findall(r'第([一二三四五六七八九十]+|[0-9]+)题', s)]


# Take-home day purposes (CFCS_Exercise_Design_Reviewer.md §9, run 3b): code -> (track, stage)
HOME = {
    'HA': ('listen_speak', 1),  # read the 课文 aloud, shadow it
    'HR': ('listen_speak', 1),  # recite the unit's poem or chant
    'HL': ('listen_speak', 1),  # listen (someone reads to you, a video, a song)
    'HS': ('listen_speak', 2),  # say set sentences of your own (mirror, record yourself)
    'HD': ('listen_speak', 3),  # use the Chinese for real at home (greet, ask, tell the time)
    'HQ': ('listen_speak', 3),  # ask someone at home and say what they told you (English answers allowed)
    'HP': ('listen_speak', 4),  # a short talk, guide or performance for someone at home or the class
    'HC': ('read_write', 1),    # write the unit's characters
    'HF': ('read_write', 1),    # find and mark in the 课文 (characters, words, sentences)
    'HE': ('read_write', 2),    # read the 拓展阅读 or another text and answer
    'HM': ('read_write', 2),    # make something with words on it (card, label, picture with labels)
    'HW': ('read_write', 3),    # write sentences of your own
    'HT': ('read_write', 4),    # write a text (paragraph, note, card, letter)
}


def home_lines(day):
    return [x for x in re.split(r'[。！？!?；]', day.get('task_zh', '')) if len(norm(x)) >= 6]


def check_home(loc, u, items, fails, adv, waivers):
    th = next((x for x in u['blocks'] if x.get('type') == 'take_home'), None)
    if not th:
        return
    days = [(tr['stream'], dd) for tr in th.get('tracks', []) for dd in tr.get('days', [])]
    tag = lambda st, dd: f"{'听说' if st == 'listen_speak' else '读写'} day {dd['day']}"
    # TH1 purpose fits the track
    for st, dd in days:
        p = dd.get('purpose')
        if p not in HOME:
            fails.append((loc, tag(st, dd), 'TH1', f'take-home purpose {p!r} missing or not a §9 code'))
        elif HOME[p][0] != st:
            fails.append((loc, tag(st, dd), 'TH1', f'purpose {p} belongs to the {HOME[p][0]} track, not {st}'))
    # TH2 the same task line or question twice in the week
    seen = {}
    for st, dd in days:
        for ln in home_lines(dd) + clauses(dd.get('task_zh', '')):
            k = norm(ln)
            if k in seen and seen[k] != tag(st, dd):
                fails.append((loc, tag(st, dd), 'TH2', f'"{ln}" already set on {seen[k]}'))
            seen.setdefault(k, tag(st, dd))
    # TH3 one purpose per track unless the later day follows the earlier one
    for track in ('listen_speak', 'read_write'):
        tdays = [dd for st, dd in days if st == track]
        first = {}
        for dd in tdays:
            p = dd.get('purpose')
            if p not in HOME:
                continue
            if p in first and dd.get('follows') != first[p]:
                fails.append((loc, tag(track, dd), 'TH3', f'purpose {p} already set on day {first[p]} of this track, and no follows link'))
            first.setdefault(p, dd['day'])
        # TH4 order within the week
        last = 0
        for dd in tdays:
            p = dd.get('purpose')
            if p not in HOME:
                continue
            stg = HOME[p][1]
            if stg < last:
                fails.append((loc, tag(track, dd), 'TH4', f'stage {stg} ({p}) after stage {last}'))
            last = max(last, stg)
        # TH5 the week ends in the learner's own Chinese
        ps = [dd.get('purpose') for dd in tdays]
        if track == 'listen_speak' and not ({'HS', 'HD', 'HQ', 'HP'} & set(ps)):
            fails.append((loc, '-', 'TH5', 'the 听说 week never has the student say Chinese of their own'))
        if track == 'read_write' and not ({'HW', 'HT'} & set(ps)):
            fails.append((loc, '-', 'TH5', 'the 读写 week never has the student write sentences of their own'))
        if tdays and tdays[-1].get('purpose') in HOME and HOME[tdays[-1]['purpose']][1] < 3:
            fails.append((loc, tag(track, tdays[-1]), 'TH5', 'the week ends on a stage 1-2 task; day 5 should use the week'))
    # TH6 (fail) / TH7 (advisory): a day sets again what an exercise or another block already sets
    others = []
    for i in items:
        for k in ('prompt_zh',):
            if i.get(k):
                others.append((f'exercise {i["n"]}', i[k]))
        for ln in lines_of(i):
            others.append((f'exercise {i["n"]}', ln))
    for blk in u['blocks']:
        t = blk.get('type')
        if t == 'activity':
            others += [('the activity', x.get('zh', '') if isinstance(x, dict) else x) for x in blk.get('steps', [])]
        elif t == 'extension':
            w = blk.get('writing_task') or {}
            others.append(('the extension writing task', w.get('zh', '')))
        elif t == 'text':
            others += [('the 课文 questions', x.get('zh', '')) for x in blk.get('after_tasks', [])]
    for st, dd in days:
        A = bigrams(dd.get('task_zh', ''))
        for where, s2 in others:
            if not s2:
                continue
            B = bigrams(s2)
            if not A or not B:
                continue
            j = len(A & B) / len(A | B)
            if j >= 0.75:
                fails.append((loc, tag(st, dd), 'TH6', f'sets again what {where} sets ({j:.2f}): "{s2}"'))
            elif j >= 0.5:
                key = f'{loc}|{tag(st, dd)}|{where}|{norm(s2)}'
                adv.append((loc, tag(st, dd), 'TH7', f'close to {where} ({j:.2f}): "{s2}"', waivers.get(key), key))


# ED14 (John, 1 Jan 2027: Book 1 listens and speaks before it writes; hand-offs 67-71). The test: can a child who has
# written no Chinese characters, here or earlier, and whose classmates have not either, still do it with what is
# printed, said or drawn? Drawing, ticks and digits are not writing.
WRITE_WORDS = re.compile(r'记下来|写下来|写上|抄|你写|(?<!怎么)写的')     # 怎么写的 asks how a character is written
LISTEN_KINDS = ('listen_point', 'listen_answer')


def writing_gate(i, by_n):
    """'fail' (needs writing), 'judge' (a person decides, once) or None, for one listening or speaking item."""
    own = bool(i.get('must_write')) or any(r.get('by') == 'write' for r in i.get('reply') or [])
    p = i.get('prompt_zh', '')
    if own or WRITE_WORDS.search(p):
        return 'fail'
    refs = set(text_refs({'p': p})) | ({i['follows']} if i.get('follows') else set())
    if any(by_n.get(r, {}).get('must_write') for r in refs) or '填' in p or '写一写' in p:
        return 'judge'
    return None


def gate_key(loc, i, by_n):
    """Item text and target text with exercise numbers removed: an edit reopens the verdict, a renumbering does not."""
    bare = lambda t: norm(re.sub(r'第([一二三四五六七八九十]+|[0-9]+)题', '第题', t))
    f = i.get('follows')
    return f'ED14|{loc}|{bare(i.get("prompt_zh", ""))}|{bare(by_n.get(f, {}).get("prompt_zh", "")) if f else ""}'


def check_gate(loc, u, items, by_n, fails, adv, waivers):
    for i in items:
        if i.get('kind') in LISTEN_KINDS and not i.get('script_zh'):
            fails.append((loc, i['n'], 'ED14', 'a listening item with no script_zh'))
        if i.get('skill') != '听说' or not loc.startswith('B1'):
            continue
        g = writing_gate(i, by_n)
        if g == 'fail':
            fails.append((loc, i['n'], 'ED14', 'listening or speaking item that needs writing'))
        elif g == 'judge':
            key = gate_key(loc, i, by_n)
            adv.append((loc, i['n'], 'ED14', f'leans on writing, needs a verdict: {i.get("prompt_zh", "")[:30]}', waivers.get(key), key))
    if loc.startswith('B1'):
        for b in u['blocks']:
            for t in (b.get('tracks') or []) if b.get('type') == 'take_home' else []:
                for d in t.get('days', []) if t.get('stream') == 'listen_speak' else []:
                    if WRITE_WORDS.search(d.get('task_zh', '')):
                        fails.append((loc, f'day {d["day"]}', 'ED14', 'listening and speaking home task that needs writing'))


def selftest():
    """Golden cases of the gate (hand-offs 70 and 71)."""
    draw = {'n': 1, 'must_write': ['书'], 'prompt_zh': '画一画：把你的教室画出来。'}
    by = {1: draw}
    it = lambda **kw: dict(dict(n=2, skill='听说', prompt_zh=''), **kw)
    assert writing_gate(it(prompt_zh='听老师读，写一写，勾一勾。', must_write=['八']), by) == 'fail'
    assert writing_gate(it(prompt_zh='演一演：用上第一题写的话。', follows=1), by) == 'fail'
    assert writing_gate(it(prompt_zh='看着第一题的画说。最后指一个你写的字。', follows=1), by) == 'fail'
    assert writing_gate(it(prompt_zh='看着第一题的画说。最后指课本上一个字，说一说是怎么写的。', follows=1), by) == 'judge'
    assert writing_gate(it(prompt_zh='听老师讲故事，写一写 1 到 12。'), by) == 'judge'
    assert writing_gate(it(prompt_zh='问四个同学，把这张表填好。'), by) == 'judge'
    assert writing_gate(it(prompt_zh='说一说你的家。'), by) is None
    print('selftest ok')


def check_book(b, waivers):
    d = json.load(open(os.path.join(HERE, f'content_b{b}.json')))
    fails, adv = [], []
    prev_lines = set()
    prev_seqs = {}
    for ui, u in enumerate(d['bands'][0]['units'], 1):
        loc = f'B{b}U{ui}'
        ex = next((x for x in u['blocks'] if x.get('type') == 'exercises'), None)
        if not ex:
            continue
        items = ex['items']
        by_n = {i['n']: i for i in items}
        # ED1
        for i in items:
            p, s = i.get('purpose'), i.get('skill')
            if p not in PURPOSE:
                fails.append((loc, i['n'], 'ED1', f'purpose {p!r} missing or not a §4 code'))
                continue
            if s not in ('听说', '读写'):
                fails.append((loc, i['n'], 'ED1', f'skill {s!r} missing or not 听说/读写'))
            elif p not in SKILL_FREE and s != PURPOSE[p][0]:
                fails.append((loc, i['n'], 'ED1', f'skill {s} does not fit purpose {p} ({PURPOSE[p][0]})'))
        # ED2
        seen = {}
        for i in items:
            for ln in lines_of(i):
                k = norm(ln)
                if k in seen and seen[k] != i['n']:
                    fails.append((loc, i['n'], 'ED2', f'line "{ln}" already in item {seen[k]}'))
                else:
                    seen.setdefault(k, i['n'])
        # ED3 and ED4 retired in run 4 (20 Dec 2026): one item per purpose and a fixed purpose-to-stage order were
        # template rules; the run-4 plan (CFCS_Upgrade_Plan_VCAA.md) and the progression spine replace them.
        # ED5
        ps = [i.get('purpose') for i in items if i.get('purpose') in PURPOSE]
        stages = {PURPOSE[p][1] for p in ps}
        need = [('stage 1 notice', 1 in stages), ('stage 2 practice', 2 in stages),
                ('stage 3 understanding', 3 in stages), ('SI interaction', 'SI' in ps),
                ('WS/WT writing', bool({'WS', 'WT'} & set(ps))), ('SP/ME spoken production', bool({'SP', 'ME'} & set(ps)))]
        for name, ok in need:
            if not ok:
                # run 4: only understanding, interaction and writing are required in every unit
                if name in ('stage 3 understanding', 'SI interaction', 'WS/WT writing'):
                    fails.append((loc, '-', 'ED5', f'no {name} item'))
        # ED13 (fail, run 4): the same sequence of exercise kinds as another unit of the book (a template)
        seq = tuple(i.get('kind') for i in items)
        if seq in prev_seqs:
            fails.append((loc, '-', 'ED13', f'same sequence of exercise kinds as {prev_seqs[seq]}'))
        prev_seqs.setdefault(seq, loc)
        # ED6
        n = len(items)
        ts = sum(1 for i in items if i.get('skill') == '听说')
        dx = sum(1 for i in items if i.get('skill') == '读写')
        if ts < n // 3:
            fails.append((loc, '-', 'ED6', f'听说 {ts}/{n}, needs at least {n // 3}'))
        if dx * 5 < n * 2:
            fails.append((loc, '-', 'ED6', f'读写 {dx}/{n}, needs at least two fifths'))
        # ED7
        for i in items:
            f = i.get('follows')
            if f is None:
                continue
            if f not in by_n or f >= i['n']:
                fails.append((loc, i['n'], 'ED7', f'follows {f} is missing or not earlier'))
                continue
            refs = text_refs({k: i.get(k) for k in ('prompt_zh', 'label_zh')})
            if f not in refs:
                fails.append((loc, i['n'], 'ED7', f'follows {f} but prompt_zh does not name 第{f}题'))
        for blk in u['blocks']:
            for r in text_refs(blk):
                if r not in by_n:
                    fails.append((loc, '-', 'ED7', f'{blk.get("type")} names 第{r}题, which does not exist'))
        # ED8
        cand = [(i['n'], ln) for i in items for ln in lines_of(i) if is_q(ln)]
        for x in range(len(cand)):
            for y in range(x + 1, len(cand)):
                (na, la), (nb, lb) = cand[x], cand[y]
                if na == nb or norm(la) == norm(lb):
                    continue
                A, B = bigrams(la), bigrams(lb)
                if not A or not B:
                    continue
                j = len(A & B) / len(A | B)
                if j >= 0.6:
                    key = f'{loc}|{na}|{nb}|{norm(la)}|{norm(lb)}'
                    adv.append((loc, f'{na}/{nb}', 'ED8', f'near-duplicate ({j:.2f}): "{la}" ~ "{lb}"', waivers.get(key), key))
        # ED10: the key of a closed item printed in another item (look-ahead give-away)
        printed = {}
        for i in items:
            for key in ('questions_zh', 'stem_zh', 'options'):
                v = i.get(key) or []
                for x in (v if isinstance(v, list) else [v]):
                    if isinstance(x, str) and len(norm(x)) >= 4:
                        printed.setdefault(norm(x), i['n'])
        for i in items:
            if i.get('kind') not in CLOSED:
                continue
            ans = i.get('answer') or []
            for x in (ans if isinstance(ans, list) else [ans]):
                if isinstance(x, str) and len(norm(x)) >= 4 and printed.get(norm(x)) not in (None, i['n']):
                    key = f'{loc}|{i["n"]}|key|{norm(x)}'
                    adv.append((loc, i['n'], 'ED10', f'answer "{x}" is printed in item {printed[norm(x)]}', waivers.get(key), key))
        # ED11 / ED12: the unit's other task blocks ask a question an exercise asks
        qs_ex = {}
        for i in items:
            for ln in lines_of(i):
                for q in clauses(ln):
                    qs_ex.setdefault(norm(q), (i['n'], q))
        for where, strings, sev in other_tasks(u):
            for st in strings:
                for q in clauses(st):
                    k = norm(q)
                    if k in qs_ex:
                        n0, q0 = qs_ex[k]
                        if n0 in text_refs(st):
                            continue  # the task names the item it builds on (第N题): a stated sequence
                        if sev == 'fail':
                            fails.append((loc, n0, 'ED11', f'question "{q0}" is also asked in {where}'))
                        else:
                            key = f'{loc}|{n0}|{where}|{k}'
                            adv.append((loc, n0, 'ED12', f'question "{q0}" is also asked in {where}', waivers.get(key), key))
        check_home(loc, u, items, fails, adv, waivers)
        check_gate(loc, u, items, by_n, fails, adv, waivers)
        # ED9
        here = {norm(ln): (i['n'], ln) for i in items for ln in lines_of(i) if is_q(ln)}
        for k, (nn, ln) in here.items():
            if k in prev_lines:
                key = f'{loc}|{nn}|prev|{k}'
                adv.append((loc, nn, 'ED9', f'"{ln}" also in the previous unit', waivers.get(key), key))
        prev_lines = set(here)
    return fails, adv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--book', type=int)
    ap.add_argument('--json')
    ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    wpath = os.path.join(HERE, 'exercise_design_waivers.json')
    waivers = {}
    if os.path.exists(wpath):
        waivers = {w['key']: w['verdict'] for w in json.load(open(wpath)).get('verdicts', [])
                   if w.get('verdict') and (w.get('by') or not w['key'].startswith('ED14|'))}   # a blank verdict or 'by' is unjudged
    books = [a.book] if a.book else [1, 2, 3, 4]
    report, total_f, total_open = {}, 0, 0
    for b in books:
        f, adv = check_book(b, waivers)
        open_adv = [x for x in adv if not x[4]]
        total_f += len(f)
        total_open += len(open_adv)
        report[b] = {'fail': [dict(zip(('unit', 'item', 'code', 'msg'), x)) for x in f],
                     'advisory': [dict(zip(('unit', 'item', 'code', 'msg', 'verdict', 'key'), x)) for x in adv]}
        print(f'Book {b}: {len(f)} fail, {len(adv)} advisory ({len(open_adv)} without a verdict)')
        if not a.quiet:
            for x in f:
                print(f'  FAIL {x[2]} {x[0]} item {x[1]}: {x[3]}')
            for x in open_adv:
                print(f'  ADV  {x[2]} {x[0]} item {x[1]}: {x[3]}')
    if a.json:
        json.dump(report, open(a.json, 'w'), ensure_ascii=False, indent=1)
    print(f'TOTAL: {total_f} fail, {total_open} advisory without a verdict')
    sys.exit(1 if total_f else 0)


if __name__ == '__main__':
    main()
