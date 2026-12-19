#!/usr/bin/env python3
"""Exercise-design check (CFCS_Exercise_Design_Reviewer.md §5). Locate-only.

Reads each unit's exercise set and reports ED1-ED7 and ED11 (fail) and ED8-ED10 and ED12 (advisory).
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


def check_book(b, waivers):
    d = json.load(open(os.path.join(HERE, f'content_b{b}.json')))
    fails, adv = [], []
    prev_lines = set()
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
        # ED3
        firsts, counts = {}, {}
        for i in items:
            p = i.get('purpose')
            if p not in PURPOSE:
                continue
            counts[p] = counts.get(p, 0) + 1
            if p in firsts:
                if i.get('follows') not in [x['n'] for x in items if x.get('purpose') == p and x['n'] < i['n']]:
                    fails.append((loc, i['n'], 'ED3', f'purpose {p} already used by item {firsts[p]} and no follows link'))
            else:
                firsts[p] = i['n']
        for p, c in counts.items():
            if c > 2:
                fails.append((loc, '-', 'ED3', f'purpose {p} used {c} times (max 2)'))
        # ED4
        last = 0
        for i in items:
            p = i.get('purpose')
            if p not in PURPOSE:
                continue
            st = PURPOSE[p][1]
            if st < last:
                fails.append((loc, i['n'], 'ED4', f'stage {st} ({p}) after stage {last}'))
            last = max(last, st)
        # ED5
        ps = [i.get('purpose') for i in items if i.get('purpose') in PURPOSE]
        stages = {PURPOSE[p][1] for p in ps}
        need = [('stage 1 notice', 1 in stages), ('stage 2 practice', 2 in stages),
                ('stage 3 understanding', 3 in stages), ('SI interaction', 'SI' in ps),
                ('WS/WT writing', bool({'WS', 'WT'} & set(ps))), ('SP/ME spoken production', bool({'SP', 'ME'} & set(ps)))]
        for name, ok in need:
            if not ok:
                fails.append((loc, '-', 'ED5', f'no {name} item'))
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
                        if sev == 'fail':
                            fails.append((loc, n0, 'ED11', f'question "{q0}" is also asked in {where}'))
                        else:
                            key = f'{loc}|{n0}|{where}|{k}'
                            adv.append((loc, n0, 'ED12', f'question "{q0}" is also asked in {where}', waivers.get(key), key))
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
    a = ap.parse_args()
    wpath = os.path.join(HERE, 'exercise_design_waivers.json')
    waivers = {}
    if os.path.exists(wpath):
        waivers = {w['key']: w['verdict'] for w in json.load(open(wpath)).get('verdicts', [])}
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
