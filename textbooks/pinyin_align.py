#!/usr/bin/env python3
"""
Pinyin alignment and tone-sandhi (Round 6).

Two jobs that every pinyin string in the books needs and nobody had:

1. ALIGN a Chinese string with its printed pinyin, character by character, so
   that a reading can be checked against the character it belongs to.
   `align(zh, py)` returns [(char_index, start, end)] into `py`, or None when
   the pinyin does not belong to that Chinese (it was authored for an earlier
   wording of the sentence). The pinyin is word-grouped (GB/T 16159), so the
   alignment is done on toneless letters, not on spaces.

2. APPLY one sandhi rule for 一 and 不, written once.
   * 一 before a 4th-tone syllable -> yí; before 1st/2nd/3rd -> yì.
   * 一 inside V一V (说一说) -> neutral `yi`, the convention B2-B4 already used.
   * 一 printed as `yī` (ordinals, numbers, dates, 统一 ...) is left alone.
   * 不 before a 4th-tone syllable -> bú; otherwise bù; a printed neutral `bu`
     (V不V: 是不是) is left alone.

Needs pypinyin (candidate readings per character, nothing else).
"""
import re
from pypinyin import pinyin as _pinyin, Style

# a glyph that is only a character part (亻 犭 艹 ...) is named in the text, it has no reading of its own (round 10)
HANRE = re.compile(r'(?![亻氵扌艹讠饣钅纟忄礻衤犭辶阝刂冫丷灬罒宀冖匚冂凵勹彳夂廾彐癶疒虍豸隹聿殳旡舛匕亠丨丿乛乚亅丶㐅囗爫厶朩])[一-鿿]')
_TONE = {}
for _b, _m in {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò',
               'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}.items():
    for _t, _c in enumerate(_m, 1):
        _TONE[_c] = (_b, _t)
_MARK = {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù'}


def strip(s):
    """-> (toneless lower-case letters, tone 0-4 of the first marked vowel)"""
    out, tone = [], 0
    for ch in s.lower():
        if ch in _TONE:
            b, t = _TONE[ch]
            out.append(b)
            tone = t
        elif ch == 'v':
            out.append('ü')
        elif ch in 'ńňǹ':
            out.append('n')
            tone = {'ń': 2, 'ň': 3, 'ǹ': 4}[ch]
        else:
            out.append(ch)
    return ''.join(out), tone


_cache = {}


def cands(c):
    if c not in _cache:
        out = []
        for x in _pinyin(c, heteronym=True, style=Style.TONE)[0]:
            b, _ = strip(x)
            if b not in [o[0] for o in out]:
                out.append((b, 0))
        _cache[c] = out
    return _cache[c]


def align(zh, py):
    pos, n, res = 0, len(py), []
    for i, ch in enumerate(zh):
        if not HANRE.match(ch):
            if ch.isascii() and ch.isalnum():        # Latin word/number kept as is
                save = pos
                while pos < n and not py[pos].isalnum():
                    pos += 1
                if pos < n and py[pos].lower() == ch.lower():
                    pos += 1
                else:
                    pos = save                       # label such as "(W)" printed without a reading
            continue
        while pos < n and not py[pos].isalpha():
            pos += 1
        if pos >= n:
            return None
        cs = sorted(cands(ch), key=lambda x: -len(x[0]))
        if ch == '儿':
            cs = [('r', 0), ('er', 0)] + cs
        for b, _ in cs:
            j, k, ok = pos, 0, True
            while k < len(b):
                if j >= n:
                    ok = False
                    break
                sb, _t = strip(py[j])
                if sb != b[k]:
                    ok = False
                    break
                j += 1
                k += len(sb)
            if ok:
                res.append((i, pos, j))
                pos = j
                break
        else:
            return None
    # every remaining letter in py must be absent: the pinyin is exactly this text
    while pos < n and not py[pos].isalpha():
        pos += 1
    if pos < n:
        return None
    return res


# Verbs that take the V一V (try-it) reduplication. 一X一X with a measure word
# (一步一步, 一本一本) is NOT this pattern and takes ordinary sandhi.
REDUP_VERBS = set('说找选写答问听填想读连画看数排指走动比圈跑跳打聊搜拜唱换尝试查记刷游踢笑改聚歇念认背练猜讲演'
                  '描算放涂摸拍闻摆拼洗剪贴量抄擦搭摇等叫玩学演送接谈议评核改整理帮戴穿爬')  # run 5: 描一描, 算一算, 放一放, 涂一涂 …


def _with_tone(base, tone, cap):
    """yi + tone; tone 0 = unmarked."""
    s = 'yi' if tone == 0 else 'y' + _MARK['i'][tone - 1]
    return s.capitalize() if cap else s


def fix_sandhi(zh, py):
    """Return (new_py, [changes]). Unchanged when the pair does not align."""
    al = align(zh, py)
    if al is None:
        return py, []
    chars = [zh[i] for i, _, _ in al]
    spans = [(s, e) for _, s, e in al]
    py = list(py)
    changes = []

    def printed(k):
        return ''.join(py[spans[k][0]:spans[k][1]])

    def tone_of(k):
        return strip(printed(k))[1]

    def put(k, new):
        s, e = spans[k]
        old = ''.join(py[s:e])
        if old == new:
            return
        py[s:e] = list(new)
        shift = len(new) - (e - s)
        spans[k] = (s, s + len(new))
        for m in range(k + 1, len(spans)):
            spans[m] = (spans[m][0] + shift, spans[m][1] + shift)
        changes.append((old, new, zh[max(0, al[k][0] - 4):al[k][0] + 5]))

    for k, ch in enumerate(chars):
        if ch != '一' or k + 1 >= len(chars):
            continue
        cur = printed(k)
        base, t = strip(cur)
        if base != 'yi' or t == 1:          # yī stays
            continue
        cap = cur[:1].isupper()
        # next character must follow directly in the text
        if al[k + 1][0] != al[k][0] + 1:
            continue
        zi = al[k][0]
        prev_same = (k > 0 and al[k - 1][0] == zi - 1 and chars[k - 1] == chars[k + 1]
                     and chars[k - 1] in REDUP_VERBS
                     and not (zi >= 2 and zh[zi - 2] == '一'))
        if prev_same:
            put(k, _with_tone('yi', 0, cap))
            continue
        nt = tone_of(k + 1)
        if nt == 0:
            continue
        put(k, _with_tone('yi', 2 if nt == 4 else 4, cap))
    for k, ch in enumerate(chars):
        if ch != '不' or k + 1 >= len(chars) or al[k + 1][0] != al[k][0] + 1:
            continue
        cur = printed(k)
        base, t = strip(cur)
        if base != 'bu' or t == 0:          # neutral bu (V不V) stays
            continue
        nt = tone_of(k + 1)
        if nt == 0:
            continue
        cap = cur[:1].isupper()
        new = 'bú' if nt == 4 else 'bù'
        put(k, new.capitalize() if cap else new)
    return ''.join(py), changes
