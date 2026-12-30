# Repo governance check for the CFCS series.
#
# One command, one exit code:
#
#     python3 r5_check.py            # all four books
#     python3 r5_check.py 3 4 5      # named units only
#
# It enforces the decisions approved for Round 5 that no existing tool checks:
# a canonical exercise-kind list (P15), no optional field (P13), no required
# take-home task that needs a Chinese-speaking adult (P8), vocabulary rows as
# new words with the floor on rows + review_rows and must_know at the top of
# its range (P2), review = the previous unit's core + extension and never a
# current-unit character (P5), the culture and speaking floors (P4), and the
# back-matter currency of contents / appendix / review / s_support.
#
# Nothing here rewrites content: the currency check regenerates the back
# matter in a temporary copy. Exit status 1 when any check fails.
import json, os, re, shutil, subprocess, sys, tempfile

BASE = os.path.dirname(os.path.abspath(__file__))
HAN = re.compile(r'[\u4e00-\u9fff]')
FAILS = []

CANON_KINDS = {'listen_point', 'listen_answer', 'match', 'fill_blank', 'choose',
               'reorder', 'true_false', 'read_answer', 'ask_answer',
               'write_sentence', 'write_paragraph', 'translate', 'draw_label',
               'find_radical', 'speak'}
FAMILY = ('问家里人', '问家里的大人', '问家里最年长的人', '问一问家里人')
FLOOR_ROWS = {1: 41, 2: 51, 3: 27, 4: 24}
MUST_KNOW_TOP = {1: 12, 2: 14, 3: 16, 4: 18}


def fail(where, what):
    FAILS.append(f'{where}: {what}')


def blocks(unit):
    return {b['type']: b for b in unit['blocks']}


def load(name):
    with open(os.path.join(BASE, name)) as f:
        return json.load(f)


def check_book(b, only=None):
    d = load(f'content_b{b}.json')
    units = d['bands'][0]['units']
    seen_words = {}
    for u in units:
        n = u['unit_number']
        if only and n not in only:
            continue
        w = f'B{b}U{n}'
        bb = blocks(u)

        kinds = [i['kind'] for i in bb['exercises']['items']]
        for i in bb['exercises']['items']:
            ex = f'{w} ex{i["n"]}'
            if i['kind'] not in CANON_KINDS:
                fail(ex, f'kind {i["kind"]!r} not in the canonical list (P15)')
            if i['kind'] == 'listen_answer' and not i.get('script_zh'):
                fail(ex, 'listen_answer without script_zh (P15)')
            if b >= 3 and i['kind'] == 'listen_point':
                fail(ex, 'listen_point in a Band 3-4 unit (P15: listen_answer)')
            if 'optional' in i:
                fail(ex, 'optional field still present (P13 removed it)')

        for tr in bb['take_home']['tracks']:
            for day in tr['days']:
                if any(x in day['task_zh'] for x in FAMILY) and not day.get('bonus'):
                    fail(f'{w} home {tr["stream"]} d{day["day"]}',
                         'needs an answer in Chinese from a family member (P8)')

        for r in bb['vocabulary']['rows']:
            if r['word'] in seen_words:
                fail(f'{w} vocab', f'row {r["word"]} repeats {seen_words[r["word"]]} (P2: review_rows)')
            else:
                seen_words[r['word']] = w
        rows_n = len(bb['vocabulary']['rows']) + len((bb.get('review') or {}).get('recycle_words') or [])
        if rows_n < FLOOR_ROWS[b]:
            fail(f'{w} vocab', f'rows + review_rows {rows_n} below the floor {FLOOR_ROWS[b]} (P2)')
        mk = len(bb['vocabulary']['must_know'])
        if mk < MUST_KNOW_TOP[b]:
            fail(f'{w} vocab', f'must_know {mk} below {MUST_KNOW_TOP[b]} (P2)')

        # D14 (2026-12-19): the first unit of the series has nothing to review.
        # Every other unit reviews the unit before it, across book boundaries
        # (B2U1 reviews B1U8). The old check skipped unit 1 of every book, which
        # is how B1U1's review of its own characters survived R5-S14.
        if b == 1 and n == 1:
            if 'review' in bb:
                fail(f'{w} review', 'the first unit of the series has a review block (D14)')
        else:
            if n > 1:
                pb = blocks(units[n - 2])
            else:
                pb = blocks(load(f'content_b{b - 1}.json')['bands'][0]['units'][-1])
            want = [c['character'] for c in pb['characters_core']['cards']]
            want += [c['character'] for c in pb['extension']['cards']]
            have = list((bb.get('review') or {}).get('read_chars', []))
            if 'unit_test' in pb:          # a V3 unit: its 拓展 frame is read by everyone, so it comes back among the characters to read
                have += (bb.get('review') or {}).get('recognise_chars', [])
            if 'review' not in bb:
                fail(f'{w} review', 'no review block (only B1U1 may have none, D14)')
            for ch in want:
                if ch not in have:
                    fail(f'{w} review', f'previous-unit character {ch} not reviewed (P5)')
            here = [c['character'] for c in bb['characters_core']['cards']]
            here += [c['character'] for c in bb['extension']['cards']]
            here += bb['characters_core'].get('recognise_row', [])
            for ch in have:
                if ch in here:
                    fail(f'{w} review', f'current-unit character {ch} in review (P5, D14)')

        cul = bb['culture']
        cul_n = len(HAN.findall(cul['body_zh']))
        if b >= 3 and cul_n < 230:
            fail(f'{w} culture', f'body {cul_n} below the P4 floor 230')
        if b in (3, 4) and len(cul['terms']) < 6:
            fail(f'{w} culture', f'{len(cul["terms"])} terms below the P4 floor 6')
        spk = len(HAN.findall(bb['speaking']['model']['zh']))
        if b >= 3 and spk < 140:
            fail(f'{w} speaking', f'model {spk} below the P4 floor 140')


def check_currency(b):
    """Regenerate the back matter in a temp copy and diff it (R1-B11-D9-001)."""
    # The generator now reads instruction_pinyin.json (the printed instruction
    # lexicon, R5 P14) and the previous band's content file (review.read_chars
    # carries across a book boundary, R5 P5), so the temp copy must carry both.
    names = (f'content_b{b}.json', 'character_progression_v2.json',
             'build_backmatter.py', 'instruction_pinyin.json',
             'support_pinyin.json', 'recognise_schedule.json')
    aux = [f'content_b{n}.json' for n in range(1, b)]
    with tempfile.TemporaryDirectory() as td:
        for f in names:
            src = os.path.join(BASE, f)
            if os.path.exists(src):
                shutil.copy(src, os.path.join(td, f))
        for f in aux:
            src = os.path.join(BASE, f)
            if os.path.exists(src):
                shutil.copy(src, os.path.join(td, f))
        r = subprocess.run([sys.executable, 'build_backmatter.py', names[0]],
                           cwd=td, capture_output=True, text=True)
        if r.returncode != 0:
            tail = (r.stderr.strip().splitlines() or [''])[-1]
            fail(f'B{b}', f'back-matter regeneration failed: {tail}')
            return
        a = load(names[0])
        with open(os.path.join(td, names[0])) as f:
            c = json.load(f)
    for ba, bc in zip(a['bands'], c['bands']):
        if ba['front_matter'].get('contents') != bc['front_matter'].get('contents'):
            fail(f'B{b}', 'front_matter.contents is stale (run build_backmatter.py)')
        for k in ('appendix', 'review'):
            if ba['back_matter'].get(k) != bc['back_matter'].get(k):
                fail(f'B{b}', f'back_matter.{k} is stale')
        for ua, uc in zip(ba['units'], bc['units']):
            if ua.get('s_support') != uc.get('s_support'):
                fail(f'B{b}U{ua["unit_number"]}', 's_support is stale')


def main(argv):
    books = [int(x) for x in argv] or [1, 2, 3, 4]
    for b in books:
        check_book(b)
        check_currency(b)
    for f in FAILS:
        print('FAIL', f)
    print(f'{len(FAILS)} failure(s)')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
