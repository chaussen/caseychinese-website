#!/usr/bin/env python3
"""
CFCS governance validator (library version, consolidated 14 Dec 2026).

Taken from the packaged library validator (folder deleted after consolidation) — the version that
implements Rebuild_Workflow_v4, S_Tier_Policy and the Schema v2.1 amendments —
with one change: the progression master, the back-matter generator and
build_backmatter's imports resolve next to the CONTENT FILE, not the working
directory.

Usage:  python3 validate_governance.py content_b3.json [unit ...]
"""

import json, re, sys, os, subprocess, tempfile, shutil

HAN = re.compile(r'[一-鿿]')
DIGIT = re.compile(r'^\s*\d')
# a written date (10月18日, 2026年5月18日) is correct Chinese in a letter
DATE = re.compile(r'^(\d{4}年)?\d{1,2}月\d{1,2}日$')


def h(s):
    return {c for c in HAN.findall(s or '') if c not in COMPONENTS}


def hlist(s):
    return [c for c in HAN.findall(s or '') if c not in COMPONENTS]


# ---------------------------------------------------------------- budgets ----
# recog (round 10, 28 Dec 2026): the number of recognise characters is no longer a
# budget typed here. It is whatever recognise_schedule.json gives the unit.
COMPONENTS = set('亻氵扌艹讠饣钅纟忄礻衤犭辶阝刂冫丷灬罒宀冖匚冂凵勹彳夂廾彐癶疒虍豸隹聿殳旡舛匕亠丨丿乛乚亅丶㐅囗⺮⺈⺌⻊⻖爫厶朩彡')
DOC = {
    1: dict(core=7, ext=3, recog=None, vocab=16, ex=10, text=(120, 160), read=(60, 80), recycle=10),
    2: dict(core=9, ext=4, recog=None, vocab=18, ex=10, text=(180, 240), read=(120, 160), recycle=15),
    3: dict(core=11, ext=5, recog=None, vocab=20, ex=12, text=(280, 350), read=(200, 260), recycle=20),
    4: dict(core=13, ext=6, recog=None, vocab=24, ex=12, text=(400, 500), read=(300, 380), recycle=25),
}
ACTUAL = {
    1: dict(vocab=41, ex=22),          # ex: round 10 floor (18 + 4 recognition items)
    2: dict(vocab=51, ex=20),          # ex: round 10 floor (18 + 2)
    3: dict(vocab=27, ex=21),          # ex: round 10 floor (18 + 3)
    4: dict(ex=18),                    # ex: round 10 floor (16 + 2)
}
S_CAP = {1: 0.60, 2: 0.35, 3: 0.20, 4: 0.20}
# Minimum Stream L exercise items per unit. Band 4 Stream L carries the
# VCE-style tasks (Standard v2 §3.4), so the floor bites there only.
L_MIN = {4: 3}


# Round 1 ruling (VERDICT §"knowledge depth progression"): the density windows are
# a floor plus a working ceiling, not a straitjacket. Where correct, register-
# appropriate Chinese needs a few more characters than the printed ceiling allows,
# the Chinese wins — "content always rules" (John, R1-B06-D6-006). The ceiling is
# therefore carried at DOC + 10%; the floor is unchanged, because the content-
# density principle still says design to the heavier end.
CEILING_TOLERANCE = 1.10


def eff(band):
    e = dict(DOC[band])
    for k, v in ACTUAL.get(band, {}).items():
        e[k] = max(e[k], v) if isinstance(v, int) else v
    for k in ('text', 'read'):
        lo, hi = e[k]
        e[k] = (lo, int(hi * CEILING_TOLERANCE + 0.5))
    return e


# ------------------------------------------------------------ block access ---
CANON = ['review', 'recite', 'characters_core', 'vocabulary', 'text', 'culture',
         'exercises', 'activity', 'speaking', 'i_can', 'take_home', 'extension']


def v3_units(prog):
    """Units rebuilt to the signed writing table V3 (29 Dec 2026): {'B1U4': {'core': 9, 'ext': 5}}. Their card
    counts come from the table, and they end with a unit test; the cards themselves are checked against the
    table by writing_plan_check.py. Every other unit keeps the budgets below."""
    return (prog.get('writing_table_v3') or {}).get('units') or {}


def blk(u, t):
    return next(b for b in u['blocks'] if b['type'] == t)


# --------------------------------------------------------- strict contexts ---
def strict_strings(u):
    """Every string that must be W/R/S. Mirrors S_Tier_Policy.md exactly.

    S-by-construction contexts are excluded: recite.*, character_card.etymology,
    extension.radical_corner.explain_zh (Bands 1-3 only; Band 4 carries no
    radical_corner — R2-XB policy, Round 2), exercises[].prompt_zh, review.find_task.
    """
    out = [u['title_zh']]
    b = {x['type']: x for x in u['blocks']}

    r = b.get('review') or {}  # Book 1 Unit 1 has no review (D14: nothing comes before it)
    out += r.get('read_chars', [])
    out += [p['zh'] for p in r.get('say_prompts', [])]
    out += r.get('recycle_words', [])

    def cards(cs):
        s = []
        for c in cs:
            s += [w['word'] for w in c['compounds']]
            s.append(c['example_sentence']['zh'])
        return s

    out += cards(b['characters_core']['cards'])
    out += b['characters_core']['recognise_row']
    out += [r['word'] for r in b['vocabulary']['rows']]
    out += b['vocabulary']['must_know']

    t = b['text']
    out.append(t.get('title_zh') or '')
    if t['form'] == 'prose':
        out += t['paragraphs_zh']
    else:
        out.append((t.get('setting') or {}).get('zh', ''))
        out += t.get('paragraphs_zh') or []
        for turn in t.get('turns') or []:
            out += [turn['speaker_zh'], turn['line_zh']]
    out += [a['zh'] for a in t['after_tasks']]

    # culture body_zh is NOT here — Round 1 ruling (R1-B02-D3-011, John): culture
    # and facts blocks may reach outside the palette for the correct word, provided
    # the word is glossed with pinyin and English. See culture_strings() below.
    c = b['culture']
    out += [x['zh'] for x in c['terms']]

    for it in b['exercises']['items']:
        for k in ('stem_zh', 'options', 'questions_zh'):
            v = it.get(k)
            if isinstance(v, list):
                out += [x for x in v if isinstance(x, str)]
            elif isinstance(v, str):
                out.append(v)
        for p in it.get('pairs', []):
            out.append(p['left'])
        a = it.get('answer')
        if isinstance(a, list):
            out += [x for x in a if isinstance(x, str)]
        elif isinstance(a, str):
            out.append(a)

    a = b['activity']
    out += [a['title_zh']] + [s['zh'] for s in a['steps']] + [a['minimum']['zh']]
    if a.get('say_model'):
        out.append(a['say_model']['zh'])

    out.append(b['speaking']['model']['zh'])
    out += [s['zh'] for s in b['i_can']['statements']] + [b['i_can']['closing_line_zh']]
    for tr in b['take_home']['tracks']:
        out += [d['task_zh'] for d in tr['days']]

    for p in (b.get('unit_test') or {}).get('parts', []):
        out += [x for r in p.get('rows', []) for x in r] + [x['left'] for x in p.get('pairs', [])]
        out += [x['answer'] for x in p.get('words', [])] + [x['zh'] for x in p.get('cues', [])]
        out += [x for x in p.get('answer', []) if isinstance(p.get('answer'), list)]

    e = b['extension']
    out += cards(e['cards'])
    if 'radical_corner' in e:
        out += [f['character'] for f in e['radical_corner']['family']]
    rd = e['reading']
    out.append(rd.get('title_zh') or '')
    out += rd['paragraphs_zh']
    out += [x.get('zh') or x.get('prompt_zh', '') for x in rd['after_tasks']]
    out.append(e['writing_task']['zh'])
    out += e['writing_task'].get('scaffold_zh', [])
    return [s for s in out if s]


def culture_glossed(u):
    """Characters licensed inside culture.body_zh only, by an annotated entry."""
    c = next(x for x in u['blocks'] if x['type'] == 'culture')
    g = set()
    for e in c.get('glossed', []):
        g |= h(e['zh'])
    return g


def culture_gloss_errors(u, tag):
    c = next(x for x in u['blocks'] if x['type'] == 'culture')
    errs = []
    for e in c.get('glossed', []):
        if not e.get('pinyin') or not e.get('en'):
            errs.append(f"{tag}: culture gloss '{e.get('zh')}' needs both pinyin and en")
    return errs


def s_set(u, instr):
    """S set for a unit: instruction lexicon + own vocabulary + own culture terms
    + own poem title/author + declared s_support."""
    b = {x['type']: x for x in u['blocks']}
    s = set(instr)
    for r in b['vocabulary']['rows']:
        s |= h(r['word'])
    for x in b['culture']['terms']:
        s |= h(x['zh'])
    rc = b['recite']
    s |= h(rc['title_zh']) | h(rc.get('author') or '')
    s |= set(u.get('s_support', []))
    return s


def cum_WR(prog, prior, units, upto, band_number):
    W = {c['character'] for c in prog['characters']
         if c['band'] < band_number or (c['band'] == band_number and c['unit'] <= upto)}
    R = set(prior)
    for u in units:
        if u['unit_number'] <= upto:
            R |= set(blk(u, 'characters_core')['recognise_row'])
            # a card the book prints teaches its character (as in build_backmatter.cum_WR); a card that is not where the
            # progression says is still reported below, unit by unit
            W |= {c['character'] for t in ('characters_core', 'extension') for c in blk(u, t)['cards']}
    return W, R


# ---------------------------------------------------------------- the run ----
def backmatter_currency(path):
    """R1-B11-D9-001: the generator is documented as idempotent, so any diff
    between the file and a fresh regeneration is staleness, not a difference of
    opinion. Regenerate into a temp copy and compare the generated blocks."""
    gen = os.path.join(os.path.dirname(os.path.abspath(path)) or '.', 'build_backmatter.py')
    if not os.path.exists(gen):
        return ["build_backmatter.py not found — back-matter currency not checked"]
    with tempfile.TemporaryDirectory() as td:
        tmp = os.path.join(td, os.path.basename(path))
        shutil.copy(path, tmp)
        for aux in ('character_progression_v2.json', 'validate.py', 'build_backmatter.py',
                    'instruction_pinyin.json', 'support_pinyin.json', 'recognise_schedule.json',
                    'content_b1.json', 'content_b2.json', 'content_b3.json', 'content_b4.json'):     # the generator reads earlier books
            src = os.path.join(os.path.dirname(os.path.abspath(path)) or '.', aux)
            if os.path.exists(src):
                shutil.copy(src, os.path.join(td, aux))
        r = subprocess.run([sys.executable, 'build_backmatter.py', os.path.basename(path)],
                           cwd=td, capture_output=True, text=True)
        if r.returncode != 0:
            return [f"back-matter regeneration failed: {r.stderr.strip().splitlines()[-1:] }"]
        a = json.load(open(path)); b = json.load(open(tmp))
        out = []
        for bi, (ba, bb) in enumerate(zip(a['bands'], b['bands'])):
            if ba['front_matter'].get('contents') != bb['front_matter'].get('contents'):
                out.append("front_matter.contents is stale — re-run build_backmatter.py")
            for k in ('appendix', 'review'):
                if ba['back_matter'].get(k) != bb['back_matter'].get(k):
                    out.append(f"back_matter.{k} is stale — re-run build_backmatter.py")
            for ua, ub in zip(ba['units'], bb['units']):
                if ua.get('blocks') != ub.get('blocks'):
                    out.append(f"B{ba['band_number']}U{ua['unit_number']}: a generated field (recognise_cards, review) is stale "
                               f"— re-run build_backmatter.py")
                if ua.get('s_support', []) != ub.get('s_support', []):
                    out.append(f"B{ba['band_number']}U{ua['unit_number']}: s_support is stale "
                               f"— re-run build_backmatter.py")
        return out


def main():
    argv = [a for a in sys.argv if a != '--ladder']
    path = argv[1] if len(argv) > 1 else 'content_b1.json'
    only = {int(x) for x in argv[2:]} if len(argv) > 2 else None
    d = json.load(open(path))
    prog = json.load(open(os.path.join(os.path.dirname(os.path.abspath(path)) or '.', 'character_progression_v2.json')))
    prior = list(d.get('assumed_prior_recognise', {}).get('characters', []))
    instr = list(d['s_tier_policy']['instruction_lexicon'])
    rsrc = d.get('recognise_source')
    V3 = v3_units(prog)
    sched = json.load(open(os.path.join(os.path.dirname(os.path.abspath(path)) or '.', 'recognise_schedule.json')))['units']
    ALLW = {c['character'] for c in prog['characters']}
    if len(set(instr)) != len(instr):
        errs_seed = ["instruction_lexicon has a duplicate character"]
    else:
        errs_seed = []

    errs, warns, rows = list(errs_seed), [], []
    for band in d['bands']:
        bn = band['band_number']
        E, cap = eff(bn), S_CAP[bn]
        units = band['units']
        progW = {}
        for c in prog['characters']:
            if c['band'] == bn:
                progW.setdefault((c['unit'], c['tier']), []).append(c['character'])

        # Round 5 P7: S is cumulative within a band. A character an earlier
        # unit declared supported stays supported for the rest of the band; it
        # is not redeclared in every later unit's s_support.
        _sacc = set()
        for u in units:
            n = u['unit_number']
            _sacc |= set(u.get('s_support') or [])
            if only and n not in only:
                continue
            tag = f"B{bn}U{n}"
            b = {x['type']: x for x in u['blocks']}

            # 1 block order. Oracle D14: the first unit of the series (B1U1) has
            # nothing before it, so it carries no review block; every other unit must.
            want = CANON[1:] if (bn == 1 and n == 1) else CANON
            if tag in V3:
                want = want + ['unit_test']
            if [x['type'] for x in u['blocks']] != want:
                errs.append(f"{tag}: block order/presence != canonical"
                            + (" (B1U1 must have no review block, D14)" if bn == 1 and n == 1 else ""))

            # 2 progression match
            core = [c['character'] for c in b['characters_core']['cards']]
            ext = [c['character'] for c in b['extension']['cards']]
            if core != progW.get((n, 'core'), []):
                errs.append(f"{tag}: core cards {core} != progression {progW.get((n,'core'))}")
            if ext != progW.get((n, 'ext'), []):
                errs.append(f"{tag}: ext cards {ext} != progression {progW.get((n,'ext'))}")
            if b['characters_core']['anchor'] not in core:
                errs.append(f"{tag}: anchor not in core cards")
            want_core = 10 if (bn == 1 and n == 3) else E['core']
            want_ext = E['ext']
            if tag in V3:
                want_core, want_ext = V3[tag]['core'], V3[tag]['ext']
            if len(core) != want_core:
                errs.append(f"{tag}: core count {len(core)} != {want_core}")
            if len(ext) != want_ext:
                errs.append(f"{tag}: ext count {len(ext)} != {want_ext}")

            # 3 recognise
            rr = b['characters_core']['recognise_row']
            plan = [x['character'] for x in sched[tag]]
            if rr != plan:
                errs.append(f"{tag}: recognise_row {''.join(rr)} != frozen schedule {''.join(plan)}")
            early = [c for c in rr if c in ALLW and
                     next((x['band'], x['unit']) for x in prog['characters'] if x['character'] == c) <= (bn, n)]
            if early:
                errs.append(f"{tag}: recognise character already taught to write {''.join(early)}")
            if len(set(rr)) != len(rr):
                errs.append(f"{tag}: duplicate in recognise_row")
            if rsrc:
                want = list(rsrc.get('by_unit', {}).get(str(n), ''))
                if want and rr != want:
                    errs.append(f"{tag}: recognise_row {''.join(rr)} != recognise_source "
                                f"{''.join(want)}")
                clashR = [c for c in rr if c in set(prior)]
                if clashR:
                    errs.append(f"{tag}: recognise character already R in a prior band "
                                f"{''.join(clashR)}")
            elif prior:
                pass  # B3: prior list is the assumption itself
            elif bn in (1, 2):
                pass  # backbone membership checked band-wide below

            # 4 budgets
            # Round 5 P2: a word is taught once. A unit whose rows no longer
            # repeat an earlier unit's word still carries that word in
            # review.recycle_words, and the vocab density floor counts both.
            rv = b.get('review') or {}
            recy = rv.get('recycle_words') or []
            nv = len(b['vocabulary']['rows']) + len(recy)
            if nv < E['vocab']:
                errs.append(f"{tag}: vocabulary {nv} < {E['vocab']}")
            words = [r['word'] for r in b['vocabulary']['rows']]
            if len(set(words)) != len(words):
                errs.append(f"{tag}: duplicate vocabulary word")
            known = set(words) | set(recy)
            for w in b['vocabulary']['must_know']:
                if w not in known:
                    errs.append(f"{tag}: must_know '{w}' not a vocabulary or review word")
            ne = len(b['exercises']['items'])
            if ne < E['ex']:
                errs.append(f"{tag}: exercises {ne} < {E['ex']}")
            if [i['n'] for i in b['exercises']['items']] != list(range(1, ne + 1)):
                errs.append(f"{tag}: exercise n not 1..{ne}")
            nL = sum(1 for i in b['exercises']['items'] if i.get('stream') == 'L')
            if nL < L_MIN.get(bn, 0):
                errs.append(f"{tag}: Stream L items {nL} < {L_MIN[bn]}")

            # 5 density windows
            t = b['text']
            if t['form'] == 'prose':
                tz = ''.join(t['paragraphs_zh'])
                if bn in (1, 2):
                    pp = t.get('paragraphs_pinyin')
                    if not pp or len(pp) != len(t['paragraphs_zh']):
                        errs.append(f"{tag}: paragraphs_pinyin missing/misaligned (required B1–B2)")
                else:
                    if t.get('paragraphs_pinyin') is not None:
                        errs.append(f"{tag}: paragraphs_pinyin must be null in B3–B4")
            elif t.get('turns') and not t.get('paragraphs_zh'):   # a passage with a dialogue before it: the passage is measured
                tz = ''.join(x['line_zh'] for x in t['turns'])
            else:
                tz = ''.join(t.get('paragraphs_zh') or [])
            nt = len(hlist(tz))
            if not (E['text'][0] <= nt <= E['text'][1]):
                errs.append(f"{tag}: 课文 {nt} 汉字 outside {E['text']}")
            rd = b['extension']['reading']
            rz = ''.join(rd['paragraphs_zh'])
            nr = len(hlist(rz))
            if not (E['read'][0] <= nr <= E['read'][1]):
                errs.append(f"{tag}: 拓展阅读 {nr} 汉字 outside {E['read']}")
            if bn in (1, 2):
                pp = rd.get('paragraphs_pinyin')
                if not pp or len(pp) != len(rd['paragraphs_zh']):
                    errs.append(f"{tag}: extension reading paragraphs_pinyin missing/misaligned")

            # 6 recycling quota
            priorW, _ = cum_WR(prog, prior, units, n - 1, bn)
            recyc = len(priorW & h(tz))
            need = min(E['recycle'], len(priorW))
            if recyc < need:
                errs.append(f"{tag}: recycled prior W in 课文 {recyc} < {need}")

            # 7 closed vocabulary + S density
            W, R = cum_WR(prog, prior, units, n, bn)
            S = s_set(u, instr) | _sacc
            strict = strict_strings(u)
            allch = [c for s in strict for c in hlist(s)]
            breach = sorted({c for c in allch if c not in W | R | S})
            if breach:
                errs.append(f"{tag}: closed-vocabulary breach {''.join(breach)}")

            # culture body: relaxed palette, but every reach outside it must be glossed
            cbody = next(x for x in u['blocks'] if x['type'] == 'culture')['body_zh']
            CG = culture_glossed(u)
            cbreach = sorted({c for c in hlist(cbody) if c not in W | R | S | CG})
            if cbreach:
                errs.append(f"{tag}: culture body character not glossed {''.join(cbreach)}")
            errs += culture_gloss_errors(u, tag)
            allch += [c for c in hlist(cbody)]
            # density is measured over occurrences, not distinct glyphs — this is
            # what reproduces the recorded B1U1 55.5% / B1U2 28.8% readings
            dens = (sum(1 for c in allch if c not in W | R) / len(allch)) if allch else 0
            if dens > cap:
                errs.append(f"{tag}: S density {dens:.1%} > cap {cap:.0%}")

            # 8 exercises answers / blanks
            for it in b['exercises']['items']:
                a = it.get('answer')
                if a is None or a == [] or a == '':
                    errs.append(f"{tag}: exercise {it['n']} has no answer")
                if it['kind'] == 'fill_blank':
                    stems = it.get('stem_zh') or []
                    if not all('＿＿' in s for s in stems):
                        errs.append(f"{tag}: exercise {it['n']} fill_blank stem without ＿＿")
                    nb = sum(s.count('＿＿') for s in stems)
                    if isinstance(a, list) and nb != len(a):
                        errs.append(f"{tag}: exercise {it['n']} blanks {nb} != answers {len(a)}")
                if it['kind'] == 'match':
                    if len(it.get('pairs', [])) < 4:
                        warns.append(f"{tag}: exercise {it['n']} match has few pairs")
                if 'stream' not in it or it['stream'] not in ('core', 'L'):
                    errs.append(f"{tag}: exercise {it['n']} bad stream")

            # 9 recite
            rc = b['recite']
            if bn <= 3 or rc['kind'] == 'classical':
                for ln in rc['lines']:
                    if not ln.get('pinyin'):
                        errs.append(f"{tag}: recite line without pinyin")
            if bn <= 3 and 'appreciation_prompt' in rc:
                errs.append(f"{tag}: Bands 1–3 carry no appreciation_prompt")
            if bn == 4:
                ap = rc.get('appreciation_prompt')
                if not isinstance(ap, dict) or not ap.get('zh') or not ap.get('en'):
                    errs.append(f"{tag}: Band 4 recite needs an appreciation_prompt with zh and en")

            # 10 take_home
            for tr in b['take_home']['tracks']:
                if len(tr['days']) != 5:
                    errs.append(f"{tag}: take_home {tr['stream']} != 5 days")

            # 11 hygiene
            for s in strict:
                if DIGIT.match(s) and not DATE.match(s):
                    errs.append(f"{tag}: zh field starts with a digit: {s[:20]}")

            rows.append((tag, len(core), len(ext), len(rr), nv, ne, nt, nr,
                         recyc, len(u.get('s_support', [])), dens))

        # band-wide checks
        if only:
            continue
        allrr = [c for u in units for c in blk(u, 'characters_core')['recognise_row']]
        if len(set(allrr)) != len(allrr):
            errs.append(f"B{bn}: recognise character taught twice in band")
        allW = [c for u in units for c in
                [x['character'] for x in blk(u, 'characters_core')['cards']] +
                [x['character'] for x in blk(u, 'extension')['cards']]]
        if len(set(allW)) != len(allW):
            errs.append(f"B{bn}: W character taught twice in band")
        expect = (E['core'] + E['ext']) * len(units) + (3 if bn == 1 and 'B1U1' not in V3 else 0)
        for t_, x in V3.items():
            if t_.startswith(f'B{bn}U'):
                expect += x['core'] + x['ext'] - E['core'] - E['ext']
        if len(allW) != expect:
            errs.append(f"B{bn}: band W total {len(allW)} != Standard §2 {expect}")

    print(f"{'unit':7} {'core':>4} {'ext':>3} {'R':>3} {'词语':>4} {'练习':>4} "
          f"{'课文':>4} {'拓展':>4} {'recyc':>5} {'sSup':>4} {'S%':>6}")
    for r in rows:
        print(f"{r[0]:7} {r[1]:4} {r[2]:3} {r[3]:3} {r[4]:4} {r[5]:4} "
              f"{r[6]:4} {r[7]:4} {r[8]:5} {r[9]:4} {r[10]*100:5.1f}%")
    for w in warns:
        print("WARN ", w)
    if not only and os.environ.get('CFCS_SKIP_CURRENCY') != '1':
        for e in backmatter_currency(path):
            errs.append(e)
    for e in errs:
        print("ERROR", e)
    print(f"\n{len(errs)} error(s), {len(warns)} warning(s)")
    return 1 if errs else 0


if __name__ == '__main__':
    rc = main()
    if '--ladder' in sys.argv:
        # Opt-in count-only ladder checks (CFCS_Can_Do_Ladder_v1.md); off by default.
        import subprocess
        here = os.path.dirname(os.path.abspath(__file__))
        rc = (subprocess.call([sys.executable, os.path.join(here, 'cfcs_ladder_check.py')]) != 0) or rc
    sys.exit(1 if rc else 0)
