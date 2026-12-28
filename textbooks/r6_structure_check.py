#!/usr/bin/env python3
# Round 6 structure check - the invariants that language edits tend to break,
# plus a per-book balance table.
#
#     python3 r6_structure_check.py            # all four books, exit 1 on a failure
#     python3 r6_structure_check.py --table    # also print the balance table
#
# Nothing here rewrites content. It complements validate_governance.py and
# r5_check.py (which stay the gates); it adds what they do not look at:
# cross-book currency of the assumed-prior list, pinyin sync with the Chinese,
# payload shapes that must match across books, dear_student claims, and the
# balance figures that make the four books one series.
#
# Repair path after a language edit (all idempotent):
#     python3 pinyin_sync.py content_bN.json --fix     # sandhi + drifted pinyin
#     python3 pinyin_gen.py --support content_b?.json  # readings for supported characters
#     python3 build_backmatter.py content_bN.json      # generated blocks
#     python3 validate_governance.py content_bN.json && python3 r5_check.py
#     python3 r6_structure_check.py --table
import json, os, re, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
HAN = re.compile(r'[一-鿿]')
FAILS, NOTES = [], []


def fail(where, what):
    FAILS.append(f'{where}: {what}')


def note(where, what):
    NOTES.append(f'{where}: {what}')


def load(b):
    return json.load(open(os.path.join(BASE, f'content_b{b}.json')))


def blk(u, t):
    return next(b for b in u['blocks'] if b['type'] == t)


def han(s):
    return HAN.findall(s)


def text_zh(u):
    t = blk(u, 'text')
    if t.get('paragraphs_zh'):
        return ''.join(t['paragraphs_zh'])
    return ''.join(x['line_zh'] for x in t.get('turns') or [])


def reading_zh(u):
    return ''.join((blk(u, 'extension').get('reading') or {}).get('paragraphs_zh') or [])


def main():
    table = '--table' in sys.argv
    prog = json.load(open(os.path.join(BASE, 'character_progression_v2.json')))['characters']
    books = {b: load(b) for b in (1, 2, 3, 4)}
    rows = []
    r_seen = []                                   # recognise chars delivered so far, in order
    for b, d in books.items():
        bd = d['bands'][0]
        units = bd['units']
        tag = f'B{b}'
        # 1 -- assumed_prior_recognise is exactly the union of earlier books' recognise rows
        want = ''.join(dict.fromkeys(r_seen))
        have = (d.get('assumed_prior_recognise') or {}).get('characters', '')
        if b > 1 and have != want:
            fail(tag, f'assumed_prior_recognise stale ({len(have)} listed, {len(want)} delivered) - run build_backmatter.py')
        for u in units:
            for c in blk(u, 'characters_core')['recognise_row']:
                if c not in r_seen:
                    r_seen.append(c)
        # 2 -- dear_student must not claim self-sufficiency, and its numbers are the book's
        ds = ' '.join(bd['front_matter']['dear_student']['paragraphs']) + bd['front_matter']['dear_student']['en']
        if '第一本，也没有关系' in ds or 'first book of the series' in ds:
            fail(tag, 'dear_student claims the book is self-sufficient for a first-time reader')
        # 3 -- conventions quote the real lexicon size
        n_lex = len(d['s_tier_policy']['instruction_lexicon'])
        for c in bd['front_matter']['conventions']:
            if c.get('zh') == '题目里的字':
                m = re.search(r'\b(\d+)\s+(?:characters|in all)', c['en'])
                if m and int(m.group(1)) != n_lex:
                    fail(tag, f'conventions print {m.group(1)} instruction characters, lexicon has {n_lex}')
        # 4 -- unit titles use "&" not "and"
        for u in units:
            if ' and ' in u['title_en']:
                fail(f'{tag}U{u["unit_number"]}', f'title_en uses "and": {u["title_en"]}')
        for u in units:
            n = u['unit_number']
            w = f'{tag}U{n}'
            # 5 -- reorder payload: one list of word lists, one answer sentence each
            for it in blk(u, 'exercises')['items']:
                if it['kind'] == 'reorder':
                    st = it.get('stem_zh')
                    if not (isinstance(st, list) and st and all(isinstance(x, list) for x in st)):
                        fail(w, f'reorder #{it["n"]} stem_zh is not a list of word lists')
                    elif len(it['answer']) != len(st):
                        fail(w, f'reorder #{it["n"]} has {len(st)} stems and {len(it["answer"])} answers')
                    else:
                        for ws, a in zip(st, it['answer']):
                            if any(t in '。？！，' for t in ws):
                                fail(w, f'reorder #{it["n"]} stem holds a punctuation token')
                            if sorted(han(''.join(ws))) != sorted(han(a)):
                                fail(w, f'reorder #{it["n"]} words do not rebuild the answer: {a}')
                    if b >= 3 and False:
                        pass
                if it['kind'] == 'true_false':
                    if b <= 2 and it.get('options') != ['对', '不对']:
                        fail(w, f'true_false #{it["n"]}: Books 1-2 use options 对/不对')
                    if b >= 3 and not set(it['answer']) <= {'✓', '✗'}:
                        fail(w, f'true_false #{it["n"]}: Books 3-4 use ✓/✗ keys')
            # 6 -- recycle readings parallel to words
            rv = next((x for x in u['blocks'] if x['type'] == 'review'), {})  # B1U1 has none (D14)
            if len(rv.get('recycle_pinyin', [])) != len(rv.get('recycle_words', [])):
                fail(w, 'review.recycle_pinyin not parallel to recycle_words - run build_backmatter.py')
            elif b <= 2 and any(not x for x in rv.get('recycle_pinyin', [])):
                fail(w, 'a recycled word prints without a reading in Book 1/2')
        # balance table ------------------------------------------------------------------
        w_core = {c['character'] for c in prog if c['band'] == b}
        for u in units:
            n = u['unit_number']
            core = [c['character'] for c in prog if c['band'] == b and c['unit'] == n and c.get('tier', 'core') == 'core'] \
                if 'tier' in prog[0] else []
            cards = [c['character'] for c in blk(u, 'characters_core')['cards']]
            tz, rz = text_zh(u), reading_zh(u)
            inbook = set(cards)
            used = inbook & set(han(tz + rz))
            earlier = {c['character'] for c in prog if (c['band'], c['unit']) < (b, n)}
            tc = han(tz)
            prior = sum(1 for c in tc if c in earlier) / max(1, len(tc))
            v = blk(u, 'vocabulary')
            rows.append(dict(
                unit=f'B{b}U{n}', text_chars=len(tc), core=len(cards), core_in_reading=len(used),
                rows=len(v['rows']), must=len(v['must_know']),
                culture=len(blk(u, 'culture').get('terms') or []),
                ican=len(blk(u, 'i_can')['statements']),
                prior_share=round(100 * prior)))
            if b == 4 and len(used) < len(cards) * 0.9:
                note(f'B{b}U{n}', f'{len(cards) - len(used)} of {len(cards)} core characters are absent from the unit reading '
                                  f'(课文 + 拓展阅读): {"".join(c for c in cards if c not in used)}')
            if b < 4 and len(used) < len(cards):
                note(f'B{b}U{n}', f'core characters missing from the unit reading: {"".join(c for c in cards if c not in used)}')
    # 9 -- every supported character has a reading to print (the reader's ruby and the
    #      appendix index both come from support_pinyin.json)
    support = json.load(open(os.path.join(BASE, 'support_pinyin.json')))
    for b, d in books.items():
        missing = sorted({c for u in d['bands'][0]['units'] for c in u.get('s_support', []) if not support.get(c)})
        if missing:
            fail(f'B{b}', f'{len(missing)} supported characters have no reading ({"".join(missing)}) - run pinyin_gen.py --support content_b*.json')
    # 7 -- pinyin in step with the Chinese (needs pypinyin; skipped if absent)
    try:
        import pypinyin  # noqa: F401
        r = subprocess.run([sys.executable, os.path.join(BASE, 'pinyin_sync.py')] +
                           [f'content_b{b}.json' for b in books], capture_output=True, text=True, cwd=BASE)
        for line in r.stdout.splitlines():
            m = re.match(r'(content_b\d)\.json: \d+ pairs, (\d+) sandhi change\(s\), (\d+) drifted string\(s\), (\d+) not handled', line)
            if m and any(m.group(g) != '0' for g in (2, 3, 4)):
                fail(m.group(1), f'pinyin out of step with the Chinese ({m.group(2)} sandhi, {m.group(3)} drifted, {m.group(4)} not handled) - run pinyin_sync.py --fix')
        if len(re.findall(r'(?m)^content_b\d\.json: .* not handled', r.stdout)) != len(books):
            fail('pinyin', f'pinyin_sync.py gave no result for every book: {(r.stderr or r.stdout)[-200:]}')
        # 8 -- what the sync tool cannot see: it accepts any reading a character can have
        from pinyin_sync import pairs
        from pinyin_align import align
        for b, d in books.items():
            for _, _, zh, py, path in pairs(d):
                where = f'B{b} ' + '.'.join(map(str, path[2:]))
                if re.search(r'[，。：；？！、（）]', py):
                    fail(where, 'full-width Chinese punctuation inside pinyin')
                for i, s, e in align(zh, py) or []:
                    ch, got = zh[i], py[s:e].lower()
                    before, after = zh[max(0, i - 1):i], zh[i + 1:i + 2]
                    if ((ch == '只' and got == 'zhǐ' and before and before in '一两二三四五六七八九十几那这'
                            and after not in tuple('是有要能好想会'))
                            or (ch == '为' and before == '认' and got == 'wèi')
                            or (ch == '正' and after == '月' and got == 'zhèng')):
                        fail(where, f'wrong reading {got} for {ch} in {zh[max(0, i - 3):i + 4]}')
    except ImportError:
        note('pinyin', 'pypinyin not installed - pinyin sync not checked (pip install pypinyin in a venv)')

    if table:
        keys = ['unit', 'text_chars', 'core', 'core_in_reading', 'rows', 'must', 'culture', 'ican', 'prior_share']
        print('  '.join(f'{k:>15}' if i else f'{k:<8}' for i, k in enumerate(keys)))
        for r in rows:
            print('  '.join(f'{r[k]:>15}' if i else f'{r[k]:<8}' for i, k in enumerate(keys)))
        print()
    for n in NOTES:
        print('NOTE', n)
    for f in FAILS:
        print('FAIL', f)
    print(f'{len(FAILS)} failure(s), {len(NOTES)} note(s)')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
