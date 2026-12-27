#!/usr/bin/env python3
"""Curriculum checks for the VCAA upgrade (run 4, 20 Dec 2026). Locate-only: it finds, the reviewer judges.

usage: python3 vcaa_check.py [--book N ...]      (default: the books that have unit records in vcaa/units/)

Teacher-side data lives in vcaa/ and never prints in the student book (John, 20 Dec 2026: "textbooks
shouldn't show those vcaa codes anywhere. in fact no curriculum explanation at all").

  V1 fail  a student-book string carries a VCAA code or curriculum wording (content file, and the rendered
           design HTML when it exists, so cover and imprint furniture are caught too)
  V2 fail  a unit of a checked book has no Unit of Work record (vcaa/units/bNuMM.json)
  V3 fail  a record cites a code that does not exist at its level, or its VCAA/VCE wording is not verbatim
  V4 fail  the record's exercise_map does not match the unit's exercise items one to one, or an entry has no codes
  V5 fail  book coverage: a content description of the level taught in fewer than 2 units or assessed in none;
           an achievement-standard sentence with no culminating-task evidence
  V6 fail  Book 4: a VCE Units 1-2 outcome type (Unit 1 or 2, AoS 1-3) is no unit's culminating task
  V7 advisory  a builds_on reference that names no unit or step the checker can find
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, 'vcaa')
LEVEL = {1: 'F–2', 2: '3–4', 3: '7–8', 4: '9–10'}      # the level whose standards the book must evidence in full
# Codes a book may cite (CFCS_Can_Do_Ladder_v1.md band map: B2 = Years 3–5, B3 = 6–8; VCAA levels come in pairs)
LEVELS = {1: ['F–2'], 2: ['3–4', '5–6'], 3: ['5–6', '7–8'], 4: ['9–10']}
# Content descriptions the book must teach in two units and assess in one (B3 completes Level 6 and covers Level 8)
REQUIRED = {1: ['F–2'], 2: ['3–4'], 3: ['5–6', '7–8'], 4: ['9–10']}
CURRIC = re.compile(r'(?<![A-Za-z])VC2L[A-Z]{1,3}\d|(?<![A-Za-z])VCAA(?![A-Za-z])|(?<![A-Za-z])VCE(?![A-Za-z])|[Aa]chievement standard|[Cc]ontent description|[Ee]laboration|'
                    r'[Kk]ey skills?\b|[Kk]ey knowledge|[Ll]earning intention|[Ss]uccess criteri|Victorian Curriculum|'
                    r'课程标准|成就标准|内容描述|学习目标|评分标准', re.I)


def strings(o, path=''):
    if isinstance(o, str):
        yield path, o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from strings(v, f'{path}.{k}')
    elif isinstance(o, list):
        for k, v in enumerate(o):
            yield from strings(v, f'{path}[{k}]')


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace('’', "'").replace('‘', "'")).strip()


# === Layer 4 VCAA F-10 v2.0 & Core-Sentence Checks (added 2026-12-26) ===

def check_core_sentences_and_vcaa_codes(book_data, book_label="BOOK", book_num=None):
    """Verify every unit defines >=2 `core_sentences` (VC2LC2C05 / VC2LC4C05).

    The unit objects also carry a `vcaa_codes` metadata field (05 Part B);
    it is metadata only and must never print as student-book text. V1 exempts
    that one metadata key while still scanning every other string. Teacher-side
    records remain the detailed map.
    """
    errors = []
    warnings = []
    _bands = book_data.get("bands") or [{}]
    band = _bands[0]
    units = band.get("units", [])
    # Patched: map all 4 bands to actual VC2.0 Chinese SL prefixes verified in vcaa/units/b1u01-b4u08.json
    _bnum = band.get("band_number") if book_num is None else book_num
    _prefix_map = {1: ("VC2LC2",), 2: ("VC2LC4", "VC2LC6"), 3: ("VC2LC6", "VC2LC8"), 4: ("VC2LC10",)}
    expected_prefixes = _prefix_map.get(_bnum, ("VC2LC2",))
    expected_prefix = expected_prefixes[0]
    has_any_code = False
    for u in units:
        unum = u.get("unit_number", "?")
        cs = u.get("core_sentences")
        if not cs or not isinstance(cs, list) or len(cs) < 2:
            errors.append(
                f"[VCAA-CORE-SENTENCES-MISSING] {book_label} U{unum} ({u.get('title_zh', '')}): "
                f"expected >=2 entries in unit['core_sentences'], found {0 if not cs else len(cs)}"
            )
        if isinstance(cs, list):
            for idx_cs, entry in enumerate(cs):
                if isinstance(entry, dict):
                    for req_k in ('zh', 'pinyin', 'en'):
                        if not str(entry.get(req_k, '')).strip():
                            errors.append(
                                f"[VCAA-CORE-SENTENCE-FIELD] {book_label} U{unum} core_sentences[{idx_cs}]: missing '{req_k}'"
                            )
        if _bnum in (1, 2, 3, 4):
            codes = u.get('vcaa_codes')
            if not isinstance(codes, list) or not any(isinstance(c, str) and any(c.startswith(p) for p in expected_prefixes) for c in codes):
                _pfx_str = "/".join(p + "*" for p in expected_prefixes)
                errors.append(
                    f"[VCAA-CODES-MISSING] {book_label} U{unum}: unit['vcaa_codes'] needs at least one {_pfx_str} code"
                )
        if book_num is not None and isinstance(unum, int):
            fp = os.path.join(V, 'units', f'b{book_num}u{unum:02d}.json')
            if os.path.exists(fp):
                with open(fp, encoding='utf-8') as _f:
                    rec = json.load(_f)
                codes = [c.get('code', '') for c in rec.get('content_descriptions', [])]
                if any(c.startswith(p) for p in expected_prefixes for c in codes):
                    has_any_code = True
    if not has_any_code:
        warnings.append(
            f"[VCAA-CODES-MISSING] {book_label}: no '{expected_prefix}*' VCAA F-10 v2.0 codes found in vcaa/units records"
        )
    return errors, warnings


def main():
    args = sys.argv[1:]
    books = [int(a) for a in args if a.isdigit()]
    with open(os.path.join(V, 'vc2_chinese_f10.json'), encoding='utf-8') as _f:
        f10 = json.load(_f)
    with open(os.path.join(V, 'vc2_elaborations.json'), encoding='utf-8') as _f:
        el = json.load(_f)
    with open(os.path.join(V, 'vce_chinese_sl.json'), encoding='utf-8') as _f:
        sl = json.load(_f)
    if not books:
        books = sorted({int(f[1]) for f in os.listdir(os.path.join(V, 'units')) if re.match(r'b\du\d\d\.json$', f)})
    fails, adv = [], []
    for b in books:
        lv = LEVEL[b]
        cds = {c['code']: c for L_ in LEVELS[b] for c in f10['levels'][L_]['content_descriptions']}
        need = [c['code'] for L_ in REQUIRED[b] for c in f10['levels'][L_]['content_descriptions']]
        ast = {a['n']: a['text'] for a in f10['levels'][lv]['achievement_standard']}
        els = {c['code']: [norm(x) for x in c['elaborations']] for L_ in LEVELS[b] for c in el['levels'][L_]['content_descriptions']}
        with open(os.path.join(HERE, f'content_b{b}.json'), encoding='utf-8') as _f:
            d = json.load(_f)
        cs_errs, cs_warns = check_core_sentences_and_vcaa_codes(d, f'B{b}', b)
        for e in cs_errs:
            fails.append((f'B{b}', 'CORE', e))
        for w in cs_warns:
            adv.append((f'B{b}', 'CORE', w))
        # V1: the whole book, front and back matter included
        for path, s in strings(d):
            if path.endswith('.vcaa_codes') or '.vcaa_codes[' in path:
                continue  # metadata field, never printed (05 Part B); V1 still scans printed strings
            if CURRIC.search(s):
                fails.append((f'B{b}', 'V1', f'{path}: "{s[:80]}"'))
        hp = os.path.join(HERE, 'design', f'book{b}', f'book{b}_design.html')
        if os.path.exists(hp):
            with open(hp, encoding='utf-8') as _hf:
                h = _hf.read()
            h = re.sub(r'<!--.*?-->|<style.*?</style>|<script.*?</script>', ' ', h, flags=re.S | re.I)
            h = re.sub(r'<[^>]+>', ' ', h)
            for m in CURRIC.finditer(h):
                fails.append((f'B{b}', 'V1', f'rendered page text: "…{h[max(0, m.start() - 40):m.end() + 40].strip()}…"'))
        taught, assessed, evidenced, vce_areas, units = {}, {}, set(), set(), {}
        for u in d['bands'][0]['units']:
            un = u['unit_number']; loc = f'B{b}U{un}'
            fp = os.path.join(V, 'units', f'b{b}u{un:02d}.json')
            if not os.path.exists(fp):
                fails.append((loc, 'V2', f'no record {os.path.relpath(fp, HERE)}'))
                continue
            with open(fp, encoding='utf-8') as _f:
                r = json.load(_f)
            units[un] = r
            for a in r.get('achievement_standards', []):
                if a['n'] not in ast or norm(a['text']) != norm(ast[a['n']]):
                    fails.append((loc, 'V3', f'achievement standard {a["n"]} not verbatim'))
            for c in r.get('content_descriptions', []):
                code = c['code']
                if code not in cds:
                    fails.append((loc, 'V3', f'{code} is not a content description of {"/".join(LEVELS[b])}')); continue
                if norm(c['text']) != norm(cds[code]['text']):
                    fails.append((loc, 'V3', f'{code} wording not verbatim'))
                for e in c.get('elaborations', []):
                    if norm(e) not in els.get(code, []):
                        fails.append((loc, 'V3', f'{code} elaboration not verbatim: "{e[:60]}"'))
                (assessed if c.get('role') == 'assessed' else taught).setdefault(code, set()).add(un)
                taught.setdefault(code, set()).add(un)
            for x in (r.get('culminating_task') or {}).get('evidence_for', []):
                evidenced.add(x)
            if b == 4 and r.get('vce'):
                ua_str = r['vce'].get('unit_area', '')
                m = re.match(r'Unit ([1-4]) AoS\s*([1-3])\b', ua_str)
                if not m:
                    fails.append((loc, 'V3', f'invalid VCE unit_area format: "{ua_str}"'))
                else:
                    u_idx, a_idx = int(m.group(1)), int(m.group(2))
                    aos_list = sl['units'].get(f'Unit {u_idx}', {}).get('areas_of_study', [])
                    if 1 <= a_idx <= len(aos_list):
                        vce_areas.add((u_idx, a_idx))
                        a = aos_list[a_idx - 1]
                        if r['vce'].get('outcome') and norm(r['vce']['outcome']) != norm(a['outcome']):
                            fails.append((loc, 'V3', 'VCE outcome not verbatim'))
                        for k in ('key_knowledge', 'key_skills'):
                            for x in r['vce'].get(k, []):
                                if norm(x) not in [norm(y) for y in a[k]]:
                                    fails.append((loc, 'V3', f'VCE {k} not verbatim: "{x[:60]}"'))
                    else:
                        fails.append((loc, 'V3', f'VCE AoS index out of range: "{ua_str}"'))
            # V4
            ex = next((x for x in u['blocks'] if x['type'] == 'exercises'), {'items': []})
            ns = sorted((i.get('n') for i in ex['items'] if i.get('n') is not None), key=lambda x: (str(type(x)), str(x)))
            mp = r.get('exercise_map') or []
            if sorted((e.get('n') for e in mp if e.get('n') is not None), key=lambda x: (str(type(x)), str(x))) != ns:
                fails.append((loc, 'V4', f'exercise_map n {sorted((e.get("n") for e in mp if e.get("n") is not None), key=lambda x: (str(type(x)), str(x)))} vs items {ns}'))
            for e in mp:
                if not e.get('codes'):
                    fails.append((loc, 'V4', f'item {e.get("n")} has no codes'))
                for code in e.get('codes', []):
                    if code.startswith('VC2') and code not in cds:
                        fails.append((loc, 'V3', f'item {e.get("n")}: {code} is not a content description of {"/".join(LEVELS[b])}'))
        # V5
        for code in need:
            if len(taught.get(code, ())) < 2:
                fails.append((f'B{b}', 'V5', f'{code} taught in {len(taught.get(code, ()))} unit(s), needs 2'))
            if not assessed.get(code):
                fails.append((f'B{b}', 'V5', f'{code} assessed in no unit'))
        for n in ast:
            if n not in evidenced:
                fails.append((f'B{b}', 'V5', f'{n} has no culminating-task evidence'))
        # V6
        if b == 4:
            for u_ in (1, 2):
                for a_ in (1, 2, 3):
                    if (u_, a_) not in vce_areas:
                        fails.append(('B4', 'V6', f'VCE Unit {u_} AoS{a_} is no unit\'s culminating task'))
        # V7
        for un, r in units.items():
            for e in (r.get('exercise_map') or []):
                bo = e.get('builds_on') or ''
                for m in re.finditer(r'B(\d+)U(\d+)', bo):
                    tb, tu = int(m.group(1)), int(m.group(2))
                    if tb > b or (tb == b and tu > un):
                        adv.append((f'B{b}U{un}', 'V7', f'item {e.get("n")} builds on a later unit: {bo[:60]}'))
                    elif tb == b and tu not in units:
                        adv.append((f'B{b}U{un}', 'V7', f'item {e.get("n")} references missing unit B{tb}U{tu}: {bo[:60]}'))
    for loc, code, msg in fails:
        print(f'  FAIL {code} {loc}: {msg}')
    for loc, code, msg in adv:
        print(f'  ADVISORY {code} {loc}: {msg}')
    print(f'vcaa_check: books {books}: {len(fails)} fail, {len(adv)} advisory')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
