#!/usr/bin/env python3
"""
Pinyin sync (Round 6). Keeps every printed or authored pinyin string in step
with the Chinese it belongs to.

    python3 pinyin_sync.py content_b1.json            # report only
    python3 pinyin_sync.py content_b1.json --fix      # apply sandhi + repair drift

What it does, per (Chinese, pinyin) pair found by `pairs()`:

  * ALIGNED pair   -> `pinyin_align.fix_sandhi` (一 / 不), nothing else is touched.
  * DRIFTED pair   -> the pinyin was written for an earlier wording of the
    Chinese (the Chinese was edited, the pinyin was not). It is rebuilt in the
    book's own authored style: word groupings, capitalised names and the
    book's quote style are harvested from the pairs that still align.
  * Alternative readings ("cháng / zhǎng") on character cards are left alone.

It never invents Chinese. Pinyin is authored data, so every rebuilt string is
printed as before/after for sign-off; the language agent can edit the Chinese
freely and re-run this to bring the pinyin back in step.

Needs pypinyin (readings for characters the harvest has not seen).
"""
import json, re, sys, collections
from pypinyin import lazy_pinyin, Style
from pinyin_align import align, fix_sandhi, strip, HANRE

PUNCT_ASCII = {'，': ',', '。': '.', '？': '?', '！': '!', '：': ':', '；': ';', '、': ','}
SENT_END = '.!?'
HET_FIX = {('教', '我'): 'jiāo', ('教', '你'): 'jiāo', ('教', '他'): 'jiāo', ('教', '她'): 'jiāo',
           ('教', '大'): 'jiāo', ('教', '同'): 'jiāo', ('教', '孩'): 'jiāo'}
MANUAL_WORDS = {'了不起': 'liǎobuqǐ', '王老师': 'Wáng lǎoshī', '明明': 'Míngming', '小红': 'Xiǎohóng'}
OVERRIDE = {'的': 'de', '了': 'le', '得': 'de', '地': 'de', '着': 'zhe', '们': 'men',
            '么': 'me', '吗': 'ma', '呢': 'ne', '吧': 'ba', '啊': 'a', '个': 'gè'}


def pairs(o, path=()):
    """Yield (container, key, zh, py, path) so the caller can write container[key]."""
    if isinstance(o, dict):
        for k in list(o.keys()):
            if k.endswith('pinyin') and isinstance(o[k], (str, list)):
                base = k[:-6].rstrip('_')
                cands = [(base + '_zh') if base else 'zh', base, base + 'zh']
                if k == 'pinyin':
                    # a recognise card and an appendix row give the character's own reading beside a word (round 10)
                    cands += ['character', 'word'] if 'character' in o else ['word']
                for cand in cands:
                    if cand and cand in o and cand != k:
                        zh, py = o[cand], o[k]
                        if isinstance(zh, str) and isinstance(py, str):
                            yield (o, k, zh, py, path + (k,))
                        elif isinstance(zh, list) and isinstance(py, list) and len(zh) == len(py):
                            for j, (a, b) in enumerate(zip(zh, py)):
                                if isinstance(a, str) and isinstance(b, str):
                                    yield (py, j, a, b, path + (k, j))
                        break
        for k, v in o.items():
            yield from pairs(v, path + (k,))
    elif isinstance(o, list):
        for j, v in enumerate(o):
            yield from pairs(v, path + (j,))


def is_alt(py):
    return ' / ' in py


def tokens_with_chars(zh, py):
    """For an aligned pair: [(token_text, chars)] where a token is one space/
    punctuation-delimited group of pinyin."""
    al = align(zh, py)
    if al is None:
        return []
    out = []
    for m in re.finditer(r"[^\s,.;:!?，。；：！？、“”\"()（）《》…—-]+", py):
        s, e = m.span()
        chars = ''.join(zh[i] for i, a, b in al if a >= s and b <= e)
        if chars:
            out.append((m.group(0), chars))
    return out


class Harvest:
    """Word groupings, proper nouns and quote style, learned from the pairs
    that still align."""

    def __init__(self, books, target):
        read = collections.defaultdict(collections.Counter)
        cap = collections.defaultdict(lambda: [0, 0])
        for d in books:
            for c, k, zh, py, path in pairs(d):
                if not HANRE.search(zh) or is_alt(py):
                    continue
                py2, _ = fix_sandhi(zh, py)
                for tok, chars in tokens_with_chars(zh, py2):
                    if len(chars) < 2:
                        continue                      # one-character readings depend on context
                    lo = tok[:1].lower() + tok[1:]
                    read[chars][lo] += 1
                    i = py2.find(tok)
                    initial = (re.fullmatch(r'[\s"“(]*', py2[:i]) is not None
                               or re.search(r'[.!?:]\s*["“]?$', py2[:i]) is not None)
                    if not initial and k not in ('pinyin',):
                        cap[chars][0 if tok[:1].islower() else 1] += 1
        self.lex = {ch: r.most_common(1)[0][0] for ch, r in read.items()}
        self.lex.update(MANUAL_WORDS)
        # context readings for characters that have more than one: (char, next char) -> reading
        het = collections.defaultdict(collections.Counter)
        for d in books:
            for c, k, zh, py, path in pairs(d):
                if not HANRE.search(zh) or is_alt(py):
                    continue
                py2, _ = fix_sandhi(zh, py)
                al = align(zh, py2)
                if not al:
                    continue
                for idx, (zi, a, b) in enumerate(al):
                    ch = zh[zi]
                    if len(_cands(ch)) > 1:
                        r = py2[a:b].lower()
                        nxt = zh[zi + 1] if zi + 1 < len(zh) else ''
                        het[(ch, nxt)][r] += 1
                        het[(ch, '')][r] += 1
        self.het = {k: v.most_common(1)[0][0] for k, v in het.items()}
        self.proper = {ch for ch, (lo, up) in cap.items() if up > lo and up >= 1}
        self.proper |= {'明明', '小红', '王老师'}
        self.maxlen = max((len(k) for k in self.lex), default=1)
        q = collections.Counter()
        for c, k, zh, py, path in pairs(target):
            q['curly'] += py.count('“')
            q['straight'] += py.count('"')
        self.curly = q['curly'] >= q['straight']


def _cands(ch):
    from pinyin_align import cands
    return cands(ch)


def _readings(run, H=None, after=''):
    out = lazy_pinyin(run, style=Style.TONE)
    res = []
    for k, (ch, r) in enumerate(zip(run, out)):
        nxt = run[k + 1] if k + 1 < len(run) else after
        if ch == '只' and k > 0 and run[k - 1] in '一两二三四五六七八九十几那这' and nxt not in tuple('是有要能好想会'):
            res.append('zhī')
            continue
        if (ch, nxt) in HET_FIX:
            r = HET_FIX[(ch, nxt)]
        elif H is not None and len(_cands(ch)) > 1 and (ch, nxt) in H.het:
            r = H.het[(ch, nxt)]
        elif H is not None and len(_cands(ch)) > 1 and (ch, '') in H.het and ch not in OVERRIDE:
            r = H.het[(ch, '')]
        res.append(OVERRIDE.get(ch) or r)
    return res


def build(zh, H, old=''):
    """Rebuild pinyin for `zh` in the harvested authored style."""
    keep_caps = {}
    for m in re.finditer(r"[^\s,.;:!?\"“”]+", old):
        w = m.group(0)
        before = old[:m.start()]
        if (w[:1].isupper() and before.strip()
                and not re.search(r'[.!?:]\s*["“]?$', before) and not re.fullmatch(r'[\s"“]*', before)):
            if sum(ch in 'āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ' for ch in w.lower()) >= 2:   # not a lone syllable (屈原 Qū Yuán)
                keep_caps[w.lower()] = w
    toks = []           # (kind, text) kind: w word, c close-punct, o open-quote, x latin
    i, n = 0, len(zh)
    qopen = True
    while i < n:
        c = zh[i]
        if HANRE.match(c):
            hit = None
            for ln in range(min(H.maxlen, n - i), 1, -1):
                chunk = zh[i:i + ln]
                if len(HANRE.findall(chunk)) == ln and chunk in H.lex:
                    hit = chunk
                    break
            if hit:
                t = H.lex[hit]
                if hit in H.proper:
                    t = t[:1].upper() + t[1:]
                toks.append(('w', t))
                i += len(hit)
            else:
                j = i
                while j < n and HANRE.match(zh[j]):
                    # stop before the next harvested word so it keeps its grouping
                    if j > i and any(zh[j:j + l] in H.lex for l in range(min(H.maxlen, n - j), 1, -1)
                                     if len(HANRE.findall(zh[j:j + l])) == l):
                        break
                    j += 1
                run = zh[i:j]
                for k2, (ch, r) in enumerate(zip(run, _readings(run, H, zh[j:j + 1]))):
                    if ch == '一' and r == 'yī' and HANRE.match(zh[i + k2 + 1:i + k2 + 2]) and zh[max(0, i + k2 - 1)] not in '第初星期十二三四五六七八九百千万统唯同':
                        r = 'yi'
                    toks.append(('w', r))
                i = j
        elif c in PUNCT_ASCII:
            toks.append(('c', PUNCT_ASCII[c]))
            i += 1
        elif c in '“”':
            if c == '“':
                toks.append(('o', '“' if H.curly else '"'))
            else:
                toks.append(('c', '”' if H.curly else '"'))
            i += 1
        elif c in '‘’':
            toks.append(('o' if c == '‘' else 'c', c))
            i += 1
        elif c.isspace():
            i += 1
        else:
            j = i
            while j < n and not HANRE.match(zh[j]) and zh[j] not in PUNCT_ASCII \
                    and zh[j] not in '“”‘’' and not zh[j].isspace():
                j += 1
            toks.append(('x', zh[i:j]))
            i = j
    # straight quotes: first of a pair opens
    if not H.curly:
        state = True
        fixed = []
        for k, t in toks:
            if t == '"':
                fixed.append(('o' if state else 'c', '"'))
                state = not state
            else:
                fixed.append((k, t))
        toks = fixed
    # capitals: start, after . ! ? and after ':' , through quotes
    out, cap_next, prev_kind = [], True, None
    for k, t in toks:
        if k in ('w', 'x'):
            if t.lower() in keep_caps:
                t = keep_caps[t.lower()]
            if cap_next and k == 'w':
                t = t[:1].upper() + t[1:]
            cap_next = False
        elif k == 'c' and t in '.!?:':
            cap_next = True
        out.append((k, t))
    s = ''
    for k, t in out:
        if k == 'c':
            s += t
        elif k == 'o':
            s += (' ' if s else '') + t
        else:
            s += ('' if s.endswith(('“', '"', '‘')) and out and False else (' ' if s and not s.endswith(('“', '‘')) and not (s.endswith('"') and s.count('"') % 2 == 1) else '')) + t
    s = re.sub(r'（\s*', '(', re.sub(r'\s*）', ')', s))
    return re.sub(r'\s+', ' ', s).strip()


def run(path, fix):
    d = json.load(open(path))
    import glob, os
    here = os.path.dirname(os.path.abspath(path))
    books = [d]
    for other in sorted(glob.glob(os.path.join(here, 'content_b*.json'))):
        if os.path.abspath(other) != os.path.abspath(path):
            try:
                books.append(json.load(open(other)))
            except Exception:
                pass
    H = Harvest(books, d)
    n_pairs = n_sandhi = n_drift = 0
    log = []
    for cont, key, zh, py, p in pairs(d):
        if not HANRE.search(zh) or is_alt(py):
            continue
        n_pairs += 1
        if align(zh, py) is None:
            new = build(zh, H, py)
            new, _ = fix_sandhi(zh, new)
            ok = align(zh, new) is not None
            n_drift += 1
            log.append(('DRIFT' if ok else 'DRIFT-UNFIXED', '/'.join(map(str, p[2:8])), zh, py, new if ok else ''))
            if fix and ok:
                cont[key] = new
        else:
            new, ch = fix_sandhi(zh, py)
            if ch:
                n_sandhi += len(ch)
                log.append(('SANDHI', '/'.join(map(str, p[2:8])), zh, py, new))
                if fix:
                    cont[key] = new
    if fix:
        json.dump(d, open(path, 'w'), ensure_ascii=False, indent=1)
    return n_pairs, n_sandhi, n_drift, log


if __name__ == '__main__':
    fix = '--fix' in sys.argv
    verbose = '-v' in sys.argv
    rc = 0
    for path in [a for a in sys.argv[1:] if a.endswith('.json')]:
        n, s, dr, log = run(path, fix)
        print(f'{path}: {n} pairs, {s} sandhi change(s), {dr} drifted string(s)'
              + (' — written' if fix else ''))
        for kind, loc, zh, old, new in log:
            if kind != 'SANDHI' or verbose:
                print(f'  [{kind}] {loc}\n     zh : {zh[:110]}\n     old: {old[:150]}\n     new: {new[:150]}')
        if not fix and (s or dr):
            rc = 1
    sys.exit(rc)
