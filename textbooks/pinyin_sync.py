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
  * MISSING line   -> a Chinese list has more lines than its pinyin list. The lines that still
    align stay as authored; the others are built the same way as a drifted one.
  * Alternative readings ("cháng / zhǎng") are left alone: the pinyin has a slash and the Chinese
    has none. A line whose Chinese has the slash too ("有 / 没有") is a line like any other.
  * UNHANDLED      -> anything the tool can't repair by itself (more pinyin lines than Chinese, a
    pinyin field with no Chinese beside it, two different shapes). It is never changed and never
    skipped in silence: it is printed, counted, and makes the exit status 1.

    python3 pinyin_sync.py --selftest                 # prove the cases above on small samples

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


# lists that build_backmatter.py writes; their Chinese has a name of its own
GENERATED = {'recycle_pinyin': 'recycle_words', 'recognise_pinyin': 'recognise_chars'}


def partner(o, k):
    """The key of the Chinese that the pinyin field `k` of the dict `o` belongs to, or None."""
    base = k[:-6].rstrip('_')
    if k == 'pinyin':
        # a recognise card and an appendix row give the character's own reading beside a word (round 10)
        cands = ['zh', 'character', 'word', 'characters', 'term_zh']
    else:
        cands = [base + '_zh', base, base + 'zh', GENERATED.get(k)]
    return next((c for c in cands if c in o and c != k), None)


def is_same(zh, py):
    """Does this pinyin line belong to this Chinese line?"""
    if not HANRE.search(zh):
        return zh.strip() == py.strip() or not re.search(r'[^\W\d_]', zh + py)
    return is_alt(zh, py) or align(zh, py) is not None


def fit(zh, py):
    """Put a pinyin list of another length beside its Chinese list. Returns (slots, extra): one slot for
    every Chinese line, its authored pinyin or '' where a line has to be built, and the pinyin lines that
    belong to no Chinese line. Order is kept: the longest run of lines that still align is the anchor."""
    n, m = len(zh), len(py)
    best = [[0] * (m + 1) for _ in range(n + 1)]
    same = [[is_same(a, b) for b in py] for a in zh]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            best[i][j] = max(best[i + 1][j], best[i][j + 1], best[i + 1][j + 1] + 1 if same[i][j] else 0)
    slots, extra, i, j, open_z, open_p = [''] * n, [], 0, 0, 0, []
    def close():
        extra.extend(open_p[open_z:])       # an edited line replaces an old one; what is left over is extra
    while i < n or j < m:
        if i < n and j < m and same[i][j] and best[i][j] == best[i + 1][j + 1] + 1:
            slots[i] = py[j]
            close()
            i, j, open_z, open_p = i + 1, j + 1, 0, []
        elif i < n and (j == m or best[i + 1][j] >= best[i][j + 1]):
            i, open_z = i + 1, open_z + 1
        else:
            open_p.append(py[j])
            j += 1
    close()
    return slots, extra


def pairs(o, path=(), odd=None):
    """Yield (container, key, zh, py, path) so the caller can write container[key].
    What cannot be paired goes to the list `odd` as (path, reason, zh, py)."""
    if isinstance(o, dict):
        for k in list(o.keys()):
            if k.endswith('pinyin') and o[k] is not None:       # None: this book prints no pinyin there
                c = partner(o, k)
                if c is None:
                    if odd is not None and o[k]:
                        odd.append((path + (k,), 'no Chinese beside it', '', str(o[k])))
                else:
                    yield from _pair(o, k, o[c], o[k], path + (k,), odd)
        for k, v in o.items():
            yield from pairs(v, path + (k,), odd)
    elif isinstance(o, list):
        for j, v in enumerate(o):
            yield from pairs(v, path + (j,), odd)


def _pair(box, key, zh, py, path, odd):
    if isinstance(zh, str) and isinstance(py, str):
        yield (box, key, zh, py, path)
    elif isinstance(zh, (list, str)) and isinstance(py, list) and len(zh) == len(py):
        for j, (a, b) in enumerate(zip(zh, py)):
            yield from _pair(py, j, a, b, path + (j,), odd)
    elif odd is not None:
        if isinstance(zh, list) and isinstance(py, list):
            why = f'{len(zh)} Chinese lines, {len(py)} pinyin lines'
        else:
            why = f'the Chinese is a {type(zh).__name__}, the pinyin a {type(py).__name__}'
        odd.append((path, why, str(zh), str(py)))


def grow(o, path=()):
    """Give every list whose Chinese has more lines than its pinyin an empty slot for each missing line,
    so that run() builds it. Returns the paths of the slots. Lists it can't fit stay as they are."""
    made = []
    if isinstance(o, dict):
        for k in list(o.keys()):
            c = partner(o, k) if k.endswith('pinyin') and isinstance(o[k], list) else None
            if c and isinstance(o[c], list) and len(o[c]) > len(o[k]) and all(isinstance(x, str) for x in o[c] + o[k]):
                slots, extra = fit(o[c], o[k])
                if not extra:
                    o[k][:] = slots
                    made += [path + (k, j) for j, s in enumerate(slots) if not s]
        for k, v in o.items():
            made += grow(v, path + (k,))
    elif isinstance(o, list):
        for j, v in enumerate(o):
            made += grow(v, path + (j,))
    return made


def is_alt(zh, py):
    """Two readings of the same Chinese ("cháng / zhǎng"): only the pinyin has the slash."""
    return (' / ' in py and not re.search(r'[/／]', zh)
            and all(align(zh, part) is not None for part in py.split(' / ')))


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


def authored(d):
    """The pairs to learn from. The generated lists are checked but teach nothing: the index of support
    characters gives a reading on its own (切 qiè, 姥 lǎo), which would outvote the one in 切入 or 姥姥."""
    return (x for x in pairs(d) if not {'s_support_index', *GENERATED} & set(x[4]))


class Harvest:
    """Word groupings, proper nouns and quote style, learned from the pairs
    that still align."""

    def __init__(self, books, target):
        read = collections.defaultdict(collections.Counter)
        cap = collections.defaultdict(lambda: [0, 0])
        for d in books:
            for c, k, zh, py, path in authored(d):
                if not HANRE.search(zh) or is_alt(zh, py):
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
            for c, k, zh, py, path in authored(d):
                if not HANRE.search(zh) or is_alt(zh, py):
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
    log = repair(d, H, fix)
    if fix:
        json.dump(d, open(path, 'w'), ensure_ascii=False, indent=1)
    return log


def repair(d, H, fix=False):
    """-> (pairs, sandhi changes, drifted strings, lines it can't handle, log). With fix, `d` is changed."""
    if not fix:
        d = json.loads(json.dumps(d))           # grow() adds slots; a report leaves the book alone
    missing = set(grow(d))
    n_pairs = n_sandhi = n_drift = 0
    odd, log = [], []
    loc = lambda p: '/'.join(map(str, p[2:]))
    for cont, key, zh, py, p in pairs(d, odd=odd):
        if not HANRE.search(zh) or is_alt(zh, py):
            continue
        if not py and p[-2] in GENERATED:
            continue                        # Books 3 and 4 print no reading there; r6 checks Books 1 and 2
        n_pairs += 1
        if ' / ' in py and not re.search(r'[/／]', zh):
            odd.append((p, 'one of the two readings is not a reading of the Chinese', zh, py))
        elif align(zh, py) is None:
            new = build(zh, H, py)
            new, _ = fix_sandhi(zh, new)
            ok = align(zh, new) is not None
            n_drift += 1
            log.append((('MISSING' if p in missing else 'DRIFT') + ('' if ok else '-UNFIXED'), loc(p), zh, py, new if ok else ''))
            if fix and ok:
                cont[key] = new
        else:
            new, ch = fix_sandhi(zh, py)
            if ch:
                n_sandhi += len(ch)
                log.append(('SANDHI', loc(p), zh, py, new))
                if fix:
                    cont[key] = new
    log += [('UNHANDLED: ' + why, loc(p), zh, py, '') for p, why, zh, py in odd]
    return n_pairs, n_sandhi, n_drift, len(odd), log


def selftest():
    """The two gaps of round 11 (B1U2 items 11 and 17 at 83c3e5f) and the cases around them."""
    def go(**o):
        book = {'bands': [o]}
        H = Harvest([book], book)
        rep = repair(book, H)
        assert book == {'bands': [o]} and rep[:4], 'a report changed the book'
        fixed = json.loads(json.dumps(book))
        repair(fixed, H, True)
        assert repair(fixed, H)[2] == 0, 'a second run still finds drift'
        return rep, fixed['bands'][0]
    # a line with a slash is compared like any other
    rep, o = go(prompt_zh='看小红的全家福（小宝宝是男孩），选一选：有 / 没有。', prompt_pinyin='Kàn Xiǎohóng de quánjiāfú, xuǎn yi xuǎn: yǒu / méiyǒu.')
    assert rep[2] == 1 and align(o['prompt_zh'], o['prompt_pinyin']) and ' / ' in o['prompt_pinyin'], o
    rep, o = go(prompt_zh='选一选：有 / 没有。', prompt_pinyin='Xuǎn yi xuǎn: yǒu / méiyǒu.')
    assert rep[2:4] == (0, 0) and o['prompt_pinyin'] == 'Xuǎn yi xuǎn: yǒu / méiyǒu.'
    # missing lines at the end, and in the middle; the authored lines stay as they are
    zh = ['你家有几口人？', '你有没有哥哥？', '你有没有姐姐？', '你有没有弟弟？', '你有没有妹妹？']
    py = ['Nǐ jiā yǒu jǐ kǒu rén?', 'Nǐ yǒu méiyǒu gēge?', 'Nǐ yǒu méiyǒu jiějie?', 'Nǐ yǒu méiyǒu dìdi?', 'Nǐ yǒu méiyǒu mèimei?']
    for keep in ([0, 1, 2], [0, 2, 4], [3], []):
        rep, o = go(questions_zh=zh, questions_pinyin=[py[i] for i in keep])
        got = o['questions_pinyin']
        assert rep[2] == 5 - len(keep) and len(got) == 5 and all(got[i] == py[i] for i in keep), got
        assert all(align(a, b) for a, b in zip(zh, got)), got
    # one line edited and one added
    rep, o = go(questions_zh=zh[:3], questions_pinyin=['Nǐ hǎo ma?', py[2]])
    assert rep[2] == 2 and o['questions_pinyin'][2] == py[2] and all(align(a, b) for a, b in zip(zh, o['questions_pinyin'])), o
    # what it can't repair is reported and left alone
    for o in (dict(questions_zh=zh[:2], questions_pinyin=py[:3]), dict(note_pinyin='nǐ hǎo'), dict(stem_zh='你好', stem_pinyin=['nǐ hǎo']),
              dict(character='长', pinyin='cháng / hǎo')):
        rep, after = go(**json.loads(json.dumps(o)))
        assert rep[3] == 1 and after == o and rep[4][-1][0].startswith('UNHANDLED'), (o, rep)
    # two readings of one character, and places where a book prints no pinyin
    for o in (dict(character='长', pinyin='cháng / zhǎng'), dict(paragraphs_zh=['你好'], paragraphs_pinyin=None),
              dict(recycle_words=['你好', '再见'], recycle_pinyin=['nǐ hǎo', ''])):
        rep, after = go(**json.loads(json.dumps(o)))
        assert rep[1:4] == (0, 0, 0) and after == o, rep
    # the index is checked, but its readings are not learned
    book = {'bands': [{'zh': '切入', 'pinyin': 'qiērù'}], 'back_matter': {'s_support_index': [{'characters': '切', 'pinyin': 'qiè'}] * 3}}
    H = Harvest([book], book)
    assert H.het[('切', '')] == 'qiē' and repair(book, H)[0] == 4, H.het
    print('selftest ok')


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest()
        sys.exit(0)
    fix = '--fix' in sys.argv
    verbose = '-v' in sys.argv
    rc = 0
    for path in [a for a in sys.argv[1:] if a.endswith('.json')]:
        n, s, dr, bad, log = run(path, fix)
        print(f'{path}: {n} pairs, {s} sandhi change(s), {dr} drifted string(s), {bad} not handled'
              + (' — written' if fix else ''))
        for kind, loc, zh, old, new in log:
            if kind != 'SANDHI' or verbose:
                print(f'  [{kind}] {loc}\n     zh : {zh[:110]}\n     old: {old[:150]}\n     new: {new[:150]}')
        if bad or (not fix and (s or dr)) or any('UNFIXED' in x[0] for x in log):
            rc = 1
    sys.exit(rc)
