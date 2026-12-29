#!/usr/bin/env python3
"""Pinyin pass (Round 5 F2 + P14).

Fills pinyin for strings that carry none, following the series convention
(GB/T 16159): a word is written as one unit, syllables inside a word are not
separated, words are separated by single spaces. Existing authored pinyin is
never overwritten unless --force names that block.

    /tmp/opencode/pinyin-venv/bin/python pinyin_gen.py content_b1.json --dry-run
"""
import json, re, sys
from pypinyin import lazy_pinyin, Style

HAN = re.compile(r'[\u4e00-\u9fff]')

# Readings the book uses where a single character has more than one. The
# vocabulary rows carry the authoritative reading for every taught word, so
# this table only covers function words and characters used outside a row.
OVERRIDE = {
    '挑': 'tiǎo',          # the support character stands in 挑战
    '的': 'de', '了': 'le', '得': 'de', '地': 'de', '着': 'zhe', '们': 'men',
    '么': 'me', '子': 'zi', '头': 'tou', '巴': 'ba', '吗': 'ma', '呢': 'ne',
    '吧': 'ba', '啊': 'a', '个': 'gè', '还': 'hái', '只': 'zhǐ', '都': 'dōu',
    '长': 'cháng', '行': 'xíng', '觉': 'jué', '乐': 'lè', '教': 'jiāo',
    '种': 'zhǒng', '相': 'xiāng', '数': 'shǔ', '发': 'fā', '好': 'hǎo',
    '为': 'wèi', '中': 'zhōng', '处': 'chù', '空': 'kōng', '会': 'huì',
    '和': 'hé', '给': 'gěi', '背': 'bèi', '圈': 'quān', '拓': 'tuò',
    '少': 'shǎo', '重': 'zhòng', '便': 'biàn', '差': 'chà', '调': 'diào',
}

SANDHI_YI = '一二三'
TONE = {'ā': 1, 'á': 2, 'ǎ': 3, 'à': 4, 'ē': 1, 'é': 2, 'ě': 3, 'è': 4,
        'ī': 1, 'í': 2, 'ǐ': 3, 'ì': 4, 'ō': 1, 'ó': 2, 'ǒ': 3, 'ò': 4,
        'ū': 1, 'ú': 2, 'ǔ': 3, 'ù': 4, 'ǖ': 1, 'ǘ': 2, 'ǚ': 3, 'ǜ': 4,
        'ń': 2, 'ň': 3, 'ǹ': 4, 'ḿ': 2}


def tone_of(syl):
    for ch in syl:
        if ch in TONE:
            return TONE[ch]
    return 0


def with_tone(base, tone):
    """One syllable, mark moved to the right vowel (a > o > e > iu/ui > i/u)."""
    table = {'a': 'āáǎà', 'o': 'ōóǒò', 'e': 'ēéěè',
             'i': 'īíǐì', 'u': 'ūúǔù', 'v': 'ǖǘǚǜ'}
    if tone == 0 or not base:
        return base.replace('v', 'ü')
    plain = base.replace('ü', 'v')
    idx = -1
    if 'a' in plain:
        idx = plain.index('a')
    elif 'o' in plain:
        idx = plain.index('o')
    elif 'e' in plain:
        idx = plain.index('e')
    elif 'iu' in plain:
        idx = plain.index('iu') + 1
    elif 'ui' in plain:
        idx = plain.index('ui') + 1
    elif 'i' in plain:
        idx = plain.index('i')
    elif 'u' in plain:
        idx = plain.index('u')
    elif 'v' in plain:
        idx = plain.index('v')
    if idx < 0:
        return base.replace('v', 'ü')
    ch = plain[idx]
    return (plain[:idx] + table[ch][tone - 1] + plain[idx + 1:]).replace('v', 'ü')


_BACK = {}
for _base, _tris in {'a': 'āáǎà', 'o': 'ōóǒò', 'e': 'ēéěè', 'i': 'īíǐì',
                     'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}.items():
    for _t in _tris:
        _BACK[_t] = _base

def strip_tone(py):
    return ''.join(_BACK.get(c, c) for c in py)


def build_lexicon(book):
    """word -> pinyin, from the words the book actually teaches."""
    lex = {}

    def add(zh, py):
        if not zh or not py or not HAN.search(zh):
            return
        w = ''.join(HAN.findall(zh))
        if 1 < len(w) <= 4 and w not in lex:
            lex[w] = ' '.join(py.split())

    def walk(o, keys):
        if isinstance(o, dict):
            for k in keys:
                if o.get(k) and isinstance(o.get(k), str):
                    add(o.get(k), o.get('pinyin') or o.get('line_pinyin') or '')
            for v in o.values():
                walk(v, keys)
        elif isinstance(o, list):
            for v in o:
                walk(v, keys)

    # Only the book's own taught units define words: vocabulary rows, the
    # character cards (and their compounds), culture terms. Prompt prose is
    # not a lexicon, or phrases get glued into one word.
    band = book['bands'][0]
    for u in band['units']:
        for b in u['blocks']:
            t = b.get('type')
            if t == 'vocabulary':
                for r in b.get('rows', []):
                    add(r.get('word'), r.get('pinyin') or '')
            elif t in ('characters_core', 'extension'):
                for c in b.get('cards', []):
                    add(c.get('character'), c.get('pinyin') or '')
                    for cp in c.get('compounds') or []:
                        add(cp.get('word'), cp.get('pinyin') or '')
            elif t == 'culture':
                for x in (b.get('terms') or []) + (b.get('glossed') or []):
                    add(x.get('zh'), x.get('pinyin') or '')
    return lex

def segment(text, lex):
    """Greedy longest-match over the book's own words; singles otherwise."""
    out, i = [], 0
    chars = list(text)
    while i < len(chars):
        hit = None
        for ln in (4, 3, 2):
            chunk = ''.join(chars[i:i + ln])
            if len(HAN.findall(chunk)) == ln and chunk in lex:
                hit = (chunk, ln)
                break
        if hit:
            out.append(('word', hit[0]))
            i += hit[1]
        else:
            c = chars[i]
            out.append((('word' if False else 'char'), c))
            i += 1
    return out


def pinyin(text, lex):
    """Word-level pinyin: a taught word keeps the spacing its row prints;
    a character the book has no word for is its own token."""
    segs = segment(text, lex)
    syllables = []
    for kind, chunk in segs:
        if not HAN.search(chunk):
            continue
        if chunk in lex:
            syllables.append(lex[chunk].split())
        else:
            syllables.append([OVERRIDE.get(c) or lazy_pinyin(c, style=Style.TONE)[0]
                              for c in chunk])
    flat = []
    for syl in syllables:
        flat.extend(syl)
    # Tone sandhi for 一 and 不 is applied once, after the string is built, by
    # pinyin_align.fix_sandhi (Round 6: the rule used to live here and was
    # inverted - yi before a 4th tone came out yi4, before 1-3 came out yi2).
    changed = list(flat)
    # 一 that is not part of an ordinal/number/date keeps no fixed tone here;
    # fix_sandhi below decides it from the next syllable (yi4 -> yí / yì).
    hans = [c for c in text if HAN.match(c)]
    if len(hans) == len(changed):
        for idx, c in enumerate(hans):
            if c == '一' and changed[idx] == 'yī':
                prev = hans[idx - 1] if idx else ''
                if prev not in '第初星期十二三四五六七八九百千万统唯同':
                    changed[idx] = 'yi'
    k = 0
    out = []
    latin = ''          # Round 6: Latin words/numbers stay whole ("Mr Smith"), never b-r-o-t-h-e-r
    for kind, chunk in segs:
        if not HAN.search(chunk):
            if all(ord(c) < 128 and (c.isalnum() or c == ' ') for c in chunk):
                latin += chunk
                continue
            if latin.strip():
                out.append(latin.strip())
            latin = ''
            out.append(chunk)
            continue
        if latin.strip():
            out.append(latin.strip())
        latin = ''
        n = len(lex[chunk].split()) if chunk in lex else len(chunk)
        # a row that prints its pinyin with a space (你好 nǐ hǎo) keeps it
        sep = ' ' if (chunk in lex and ' ' in lex[chunk]) else ''
        out.append(sep.join(changed[k:k + n]))
        k += n
    if latin.strip():
        out.append(latin.strip())
    from pinyin_align import fix_sandhi
    return fix_sandhi(text, tidy(out))[0]


OPEN_Q = '“「（《【〈'


def tidy(pieces):
    """Chinese punctuation takes no space on either side."""
    out = []
    for p in pieces:
        if not p:
            continue
        if all(not HAN.search(c) and not c.isalnum() for c in p):
            if p[0] in OPEN_Q and out:
                out.append(p)
            elif out:
                out[-1] += p
            else:
                out.append(p)
        else:
            out.append(p)
    return ' '.join(out)


def main(argv):
    path = [a for a in argv if a.endswith('.json')][0]
    dry = '--dry-run' in argv
    book = json.load(open(path))
    lex = {}
    import glob as _glob
    for other in sorted(_glob.glob(re.sub(r'content_b\d+\.json$', 'content_b*.json', path))):
        try:
            lex.update(build_lexicon(json.load(open(other))))
        except Exception:
            pass
    lex.update(build_lexicon(book))
    band = book['bands'][0]
    added, samples = 0, []
    force = '--force' in argv

    def fill(o, zhkey, pykey):
        nonlocal added
        if isinstance(o, dict) and o.get(zhkey) and (force or not o.get(pykey)):
            o[pykey] = pinyin(o[zhkey], lex)
            added += 1
            if len(samples) < 6:
                samples.append((o[zhkey][:24], o[pykey][:48]))
    for u in band['units']:
        for b in u['blocks']:
            t = b['type']
            if t == 'culture':
                fill(b, 'body_zh', 'body_pinyin')
            elif t == 'exercises':
                for it in b['items']:
                    fill(it, 'prompt_zh', 'prompt_pinyin')
            elif t == 'take_home':
                for tr in b['tracks']:
                    for day in tr['days']:
                        fill(day, 'task_zh', 'task_pinyin')
            elif t == 'i_can':
                for s in b['statements']:
                    fill(s, 'zh', 'pinyin')
                fill(b, 'closing_line_zh', 'closing_line_pinyin')
            elif t == 'review':
                for s in b.get('say_prompts') or []:
                    fill(s, 'zh', 'pinyin')
                fill(b.get('find_task') or {}, 'zh', 'pinyin')
    if not dry:
        json.dump(book, open(path, 'w'), ensure_ascii=False, indent=1)
    print('%s: %d pinyin strings %s' % (path, added, 'would be added' if dry else 'added'))
    for zh, py in samples:
        print('   ', zh)
        print('    ', py)


def write_support_pinyin(paths, out_path='support_pinyin.json'):
    """One reading per character the books support but do not teach (R5 P12)."""
    readings = {}
    books = []
    for p in paths:
        try:
            books.append(json.load(open(p)))
        except Exception:
            pass
    for book in books:
        band = book['bands'][0]
        for u in band['units']:
            for b in u['blocks']:
                t = b.get('type')
                if t in ('characters_core', 'extension'):
                    for c in b.get('cards', []):
                        readings.setdefault(c['character'], c.get('pinyin', ''))
                elif t == 'vocabulary':
                    for r in b.get('rows', []):
                        chars = HAN.findall(r['word'])
                        syl = (r.get('pinyin') or '').split()
                        if len(chars) == len(syl):
                            for ch, s in zip(chars, syl):
                                readings.setdefault(ch, s)
    try:
        readings.update({k: v for k, v in json.load(open('instruction_pinyin.json')).items()})
    except Exception:
        pass
    need = set()
    for book in books:
        for u in book['bands'][0]['units']:
            need |= set(u.get('s_support') or [])
    for p in paths:
        try:
            book = json.load(open(p))
            lex = book['s_tier_policy']['instruction_lexicon']
            need |= set(lex if isinstance(lex, str) else ''.join(lex))
        except Exception:
            pass
    out = {}
    for c in sorted(need):
        out[c] = readings.get(c) or OVERRIDE.get(c) or lazy_pinyin(c, style=Style.TONE)[0]
    import os as _os
    _os.chdir(_os.path.dirname(_os.path.abspath(out_path)))
    json.dump(out, open(out_path, 'w'), ensure_ascii=False, indent=1)
    print('support_pinyin.json: %d characters' % len(out))


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--support' in args:
        write_support_pinyin([a for a in args if a.endswith('.json') and 'content_b' in a])
    else:
        main(args)