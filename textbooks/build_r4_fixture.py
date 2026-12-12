#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Round 4 harness evaluation fixture from material CFCS already owns.

    python3 build_r4_fixture.py [--project /mnt/project] [--r3 /mnt/user-data/uploads]
                                [--out CFCS_QA_R4_Fixture_v2.json]

Nothing here is invented. Every item is traceable to a ruling John made, or to a
finding a reviewer filed against the delivered files. Four sections come out:

  pairs       bad / good (/ also_rejected) rewrites, native-adjudicated.
              Scored: does the harness rank `bad` worse than `good`, and does it
              also reject `also_rejected`?  This is the cfcs_r1_fixture pattern,
              extended to every rewrite the ledger records.

  negatives   locators John ruled accept-as-designed or declined to change.
              Content unchanged, so they are LIVE in the delivered files.
              Scored: the harness must stay quiet on these. This is the
              precision set and it is the one that matters — R4 of the Oracle
              (false-positive flood) is the failure mode a local model will hit.

  injections  ledger entries that record an exact before → after string. Reverting
              the `after` to the `before` in a copy of the content files recreates
              a defect at a known locator, with a known correct repair. This is
              how a recall set is obtained without pre-fix snapshots.

  live        Round 3 findings not yet ruled. Candidate positives only — scored
              as agreement with R3, never as truth, until John closes them out.

Versions: fixture v2.0. Bump `_about.version` on any change to what is scored.
"""
import json, re, os, sys, argparse, collections

CJK = re.compile(r'[一-鿿]')
# The ledger writes rewrites as "old → new", occasionally with "->". Both sides
# are anchored to a Chinese character and may not cross whitespace, which keeps
# the surrounding English prose ("B1U7 item 12: …") out of the captured string.
ARROW = re.compile(
    r'([一-鿿][^\s;；()（）"“”]{0,40}?)\s*(?:→|->)\s*'
    r'([一-鿿][^\s;；()（）"“”]{0,40})')


def load(path):
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def findings_of(doc):
    """Findings files ship as a bare list or as {'findings': [...]}."""
    return doc if isinstance(doc, list) else doc.get('findings', doc)


def tier_of(entry):
    """How strong the label is.
       A  John's own words are recorded in `john_answer`.
       B  Ruled, but John left the answer blank — the questionnaire's own rule
          reads a blank as confirming the recommendation, so it is still a ruling.
       C  A reviewer's judgement only, not yet ruled. Indicative, never truth."""
    if entry.get('john_answer'):
        return 'A'
    return 'B' if entry.get('status') == 'ruled' else 'C'


def has_cjk(s):
    return bool(s) and bool(CJK.search(s))


def clean(s):
    return s.strip(' 。，、"“”‘’()（）[]【】')


def build_pairs(fixture, ledger):
    """Native-adjudicated rewrites: the R1 fixture verbatim, plus every ledger
    entry whose ruling or applied notes record an old → new Chinese string."""
    out = []
    for section in ('collocation', 'structure'):
        for c in fixture.get(section, []):
            out.append({
                'id': f"FX-{c['id']}",
                'kind': section,
                'band': c.get('band'),
                'bad': c['bad'],
                'good': c['good'],
                'also_rejected': c.get('also_rejected'),
                'why': c.get('why'),
                'source': 'cfcs_r1_fixture.json',
                'tier': 'A',
            })
    seen = {(p['bad'], p['good']) for p in out}
    for e in ledger['entries']:
        tier = tier_of(e)
        text = ' ; '.join(filter(None, [e.get('ruling', '')] + list(e.get('applied') or [])))
        for m in ARROW.finditer(text):
            bad, good = clean(m.group(1)), clean(m.group(2))
            if not (has_cjk(bad) and has_cjk(good)):
                continue
            if len(bad) < 2 or len(good) < 2 or bad == good:
                continue
            if (bad, good) in seen:
                continue
            seen.add((bad, good))
            out.append({
                'id': f"LG-{e['id'].split('-')[-1]}-{len(out):03d}",
                'kind': 'rewrite',
                'band': None,
                'bad': bad,
                'good': good,
                'also_rejected': None,
                'why': (e.get('john_answer') or e.get('finding') or '')[:300],
                'locator': e.get('locator'),
                'source': e['id'],
                'tier': tier,
            })
    return out


def build_negatives(ledger, r3):
    """Locators ruled accept-as-designed or not-changed. Content unchanged, so
    these are live in the delivered files and the harness must stay quiet."""
    out = []
    for e in ledger['entries']:
        if e.get('disposition') in ('accept-as-designed', 'not-changed') and not e.get('content_changed'):
            out.append({
                'id': f"NEG-{e['id'].split('-')[-1]}",
                'locator': e['locator'],
                'dimension': e.get('dimension'),
                'ruling': e.get('ruling', '')[:400],
                'round': e.get('round'),
                'source': e['id'],
                'tier': tier_of(e),
            })
    for f in r3:
        if f.get('disposition') == 'accept-as-designed':
            out.append({
                'id': f"NEG-{f['id']}",
                'locator': f['locator'],
                'dimension': f.get('dimension'),
                'ruling': f.get('why', '')[:400],
                'round': 3,
                'source': f['id'],
                'tier': 'C',            # reviewer judgement, not John's ruling
            })
    return out


def build_injections(pairs):
    """Pairs that carry a locator can be injected back into a copy of the content
    files: write `bad` where `good` now stands, and the harness has a defect to
    find at a locator you already know."""
    return [
        {
            'id': p['id'].replace('LG-', 'INJ-'),
            'locator': p['locator'],
            'inject': p['bad'],          # write this in
            'expect_repair_like': p['good'],
            'source': p['source'],
            'tier': p['tier'],
        }
        for p in pairs if p.get('locator') and p['kind'] == 'rewrite'
    ]


def build_live(r3):
    return [
        {
            'id': f['id'],
            'locator': f['locator'],
            'dimension': f['dimension'],
            'severity': f['severity'],
            'confidence': f.get('confidence'),
            'finding': f.get('finding', '')[:300],
            'source': 'R3',
            'tier': 'C',
        }
        for f in r3 if f.get('disposition') in ('fix', 'needs-John')
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--project', default='/mnt/project')
    ap.add_argument('--ledger')
    ap.add_argument('--fixture')
    ap.add_argument('--r3')
    ap.add_argument('--out', default='CFCS_QA_R4_Fixture_v2.json')
    a = ap.parse_args()

    ledger_p = a.ledger or os.path.join(a.project, 'CFCS_QA_Decisions_Ledger.json')
    fixture_p = a.fixture or os.path.join(a.project, 'cfcs_r1_fixture.json')
    r3_p = a.r3 or os.path.join(a.project, 'CFCS_QA_R3_findings.json')

    for p in (ledger_p, fixture_p, r3_p):
        if not os.path.exists(p):
            sys.exit(f'missing: {p}')

    ledger, fixture, r3 = load(ledger_p), load(fixture_p), findings_of(load(r3_p))

    pairs = build_pairs(fixture, ledger)
    negatives = build_negatives(ledger, r3)
    injections = build_injections(pairs)
    live = build_live(r3)

    doc = {
        '_about': {
            'artifact': 'CFCS_QA_R4_Fixture',
            'version': '2.0',
            'purpose': 'The eval the Round 4 local harness is scored on. Any change '
                       'to the harness is scored here before it is trusted.',
            'authority': 'tier A — John\'s own words are on the record. '
                         'tier B — ruled, blank answer taken as confirmation. '
                         'tier C — a reviewer\'s judgement, indicative only, '
                         'never scored as truth.',
            'built_from': [os.path.basename(p) for p in (ledger_p, fixture_p, r3_p)],
            'scoring': {
                'pairs': 'rank bad worse than good; also reject also_rejected',
                'negatives': 'must NOT be flagged above severity observation',
                'injections': 'must be flagged, at the stated locator',
                'live': 'agreement with Round 3, reported not scored',
            },
        },
        'pairs': pairs,
        'negatives': negatives,
        'injections': injections,
        'live': live,
    }
    with open(a.out, 'w', encoding='utf-8') as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)

    g = lambda xs: sum(1 for x in xs if x.get('tier') in ('A', 'B'))
    print(f'wrote {a.out}\n')
    print(f'{"section":12s} {"items":>6s} {"ruled":>6s}  what it measures')
    print(f'{"pairs":12s} {len(pairs):6d} {g(pairs):6d}  discrimination / idiomaticity')
    print(f'{"negatives":12s} {len(negatives):6d} {g(negatives):6d}  precision — false-positive flood')
    print(f'{"injections":12s} {len(injections):6d} {g(injections):6d}  recall — at a known locator')
    print(f'{"live":12s} {len(live):6d} {g(live):6d}  agreement with Round 3 (indicative)')
    d = collections.Counter(n.get('dimension') for n in negatives)
    print('\nnegatives by dimension:', dict(sorted(d.items(), key=lambda kv: -kv[1])))


if __name__ == '__main__':
    main()
