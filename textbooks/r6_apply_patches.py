#!/usr/bin/env python3
"""
Apply CFCS_R6_Patch_List.json: exact field patches, scoped to one unit and block.

    python3 r6_apply_patches.py                  # dry run: all non-held patches, on a copy
    python3 r6_apply_patches.py --each           # dry run, one patch at a time
    python3 r6_apply_patches.py --ids L04,L08    # dry run, a chosen set
    python3 r6_apply_patches.py --ids L04 --apply    # write content (only what John signed)

A dry run copies this folder to a temporary one, applies, repairs pinyin and
generated blocks there, and runs every gate. The real books are not touched.
"""
import argparse, importlib.util, json, os, re, shutil, subprocess, sys, tempfile

BASE = os.path.dirname(os.path.abspath(__file__))
HAN = re.compile(r'[一-鿿]')
BOOKS = (1, 2, 3, 4)


def path_of(root, b):
    return os.path.join(root, f'content_b{b}.json')


def dump(d, path):
    with open(path, encoding='utf-8') as f:
        newline = f.read().endswith('\n')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n' if newline else '')


def replace_in(o, cur, new):
    """Replace in every non-pinyin string under o -> (new_o, hits)."""
    if isinstance(o, str):
        return o.replace(cur, new), o.count(cur)
    hits = 0
    if isinstance(o, list):
        out = []
        for v in o:
            v, n = replace_in(v, cur, new)
            out.append(v)
            hits += n
        return out, hits
    if isinstance(o, dict):
        out = {}
        for k, v in o.items():
            if not k.endswith('pinyin'):
                v, n = replace_in(v, cur, new)
                hits += n
            out[k] = v
        return out, hits
    return o, 0


def add_word(book, unit, e):
    """A new word comes with its row or gloss (AGENTS.md rule 9). Skips one already listed."""
    e = dict(e)
    to = e.pop('to')
    block = next(x for x in unit['blocks'] if x['type'] == ('culture' if to == 'glossed' else 'vocabulary'))
    if to == 'glossed':
        if not any(x['zh'] == e['zh'] for x in block.setdefault('glossed', [])):
            block['glossed'].append(e)
        return
    listed = {r['word'] for u in book['bands'][0]['units']
              for x in u['blocks'] if x['type'] == 'vocabulary' for r in x['rows']}
    if e['word'] not in listed:
        block['rows'].append(e)


def apply(root, patches):
    """-> list of problems; writes only the books that changed."""
    problems, books = [], {}
    for p in patches:
        b = p['book']
        if b not in books:
            books[b] = json.load(open(path_of(root, b), encoding='utf-8'))
        unit = books[b]['bands'][0]['units'][p['unit'] - 1]
        i = next(j for j, x in enumerate(unit['blocks']) if x['type'] == p['block'])
        new, hits = replace_in(unit['blocks'][i], p['current'], p['wanted'])
        if hits != p['expect']:
            problems.append(f"{p['id']}: expected {p['expect']} hit(s) in B{b}U{p['unit']} {p['block']}, found {hits}")
            continue
        unit['blocks'][i] = new
        for e in p.get('adds', []):
            add_word(books[b], unit, e)
    for b, d in books.items():
        dump(d, path_of(root, b))
    return problems


def run(root, *cmd):
    return subprocess.run([sys.executable, *cmd], cwd=root, capture_output=True, text=True)


def repair(root, books):
    for b in books:
        f = f'content_b{b}.json'
        for cmd in (('pinyin_sync.py', f, '--fix'), ('build_backmatter.py', f)):
            r = run(root, *cmd)
            if r.returncode:
                sys.exit(f'{" ".join(cmd)} failed:\n{r.stdout[-2000:]}{r.stderr[-2000:]}')


def gates(root):
    """-> set of failure lines from every gate."""
    out = set()
    for b in BOOKS:
        r = run(root, 'validate_governance.py', f'content_b{b}.json')
        m = re.search(r'(\d+) error\(s\), (\d+) warning\(s\)', r.stdout)
        if not m or m.groups() != ('0', '0'):
            lines = [x.strip() for x in r.stdout.splitlines() if re.search(r'ERR|WARN|✗|error:|B\dU\d[: ].*[a-z]{4}', x)]
            out |= {f'validate b{b}: {x}' for x in lines} or {f'validate b{b}: {r.stdout[-600:]}{r.stderr[-600:]}'}
    for script, mark in (('r5_check.py', r'FAIL'), ('r6_structure_check.py', r'^(FAIL|NOTE)')):
        r = run(root, script)
        out |= {f'{script}: {x.strip()}' for x in r.stdout.splitlines()
                if re.search(mark, x) and not re.match(r'\s*\d+ failure', x)}
        if r.returncode and not any(x.startswith(script) for x in out):
            out.add(f'{script}: exit {r.returncode} {r.stderr[-600:]}')
    return out


def dry_run(patches, baseline):
    with tempfile.TemporaryDirectory() as tmp:
        root = os.path.join(tmp, 'textbooks')
        shutil.copytree(BASE, root, ignore=shutil.ignore_patterns('_r5_reader', '__pycache__', '*.pdf', '*.db', '*.docx'))
        problems = apply(root, patches)
        repair(root, sorted({p['book'] for p in patches}))
        return problems + sorted(gates(root) - baseline)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--ids', help='comma-separated patch ids; follow-on entries come with their parent')
    ap.add_argument('--each', action='store_true')
    ap.add_argument('--apply', action='store_true', help='write the real content files; needs --ids')
    a = ap.parse_args()
    if not importlib.util.find_spec("pypinyin"):
        sys.exit('pypinyin is required (pip install pypinyin in a venv)')
    allp = json.load(open(os.path.join(BASE, 'CFCS_R6_Patch_List.json'), encoding='utf-8'))['patches']
    if a.ids:
        want = set(a.ids.split(','))
        unknown = want - {p['id'] for p in allp}
        if unknown:
            sys.exit(f'unknown id(s): {sorted(unknown)}')
        chosen = [p for p in allp if p['id'] in want or p.get('follows') in want]
    elif a.apply:
        sys.exit('--apply needs --ids: name the patches John signed')
    else:
        chosen = [p for p in allp if p['status'] == 'awaiting signature']

    if a.apply:
        baseline = gates(BASE)
        problems = apply(BASE, chosen)
        repair(BASE, sorted({p['book'] for p in chosen}))
        run(BASE, 'render_r5.py')
        problems += sorted(gates(BASE) - baseline)
        print('\n'.join(problems) or 'applied; no new gate failure')
        return 1 if problems else 0

    baseline = gates(BASE)
    bad = 0
    if a.each:
        for p in [x for x in allp if not x.get('follows') and not x['status'].startswith('applied') and (not a.ids or x in chosen)]:
            group = [x for x in allp if (x['id'] == p['id'] or x.get('follows') == p['id']) and not x['status'].startswith('applied')]
            res = dry_run(group, baseline)
            bad += bool(res)
            if res:
                print(f"{p['id']} [{p['severity']}] B{p['book']}U{p['unit']} {p['block']}"
                      f"{' (held)' if p['status'] == 'hold' else ''}")
                for x in res:
                    print('     ', x)
        print(f'{bad} patch(es) need work')
    else:
        res = dry_run(chosen, baseline)
        print('\n'.join(res) or f'{len(chosen)} entries apply cleanly; no new gate failure')
        bad = len(res)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
