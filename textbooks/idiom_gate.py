#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CFCS idiomaticity gate — dimension D10.

Three layers. A and B rank candidates; C adjudicates; John rules. Nothing here
decides anything on its own.

  A · collocation attestation  Every content-word pair inside a clause is looked up
                               in a 60M-character frequency database built from
                               ORIGINAL Chinese (PRC primary/lower-secondary 语文
                               课文, news, Wikipedia) and, separately, from Chinese
                               TRANSLATED FROM ENGLISH (subtitles, commentary).
                               A pair of two common words that original Chinese never
                               forms — especially one that only the translated pole
                               forms — is the signal.

  B · register profile         Fifteen distributional features per block, z-scored
                               against graded 语文 课文, plus a translationese score
                               from a discriminator trained to tell original Chinese
                               from English-sourced Chinese (89.8% CV accuracy).
                               This is the layer that sees skeleton calques.

  C · blind forced choice      Writes a pack of flagged lines with all provenance
                               stripped, for an independent model pass. No personas,
                               no "you are a native speaker" — just four renderings
                               in random order and "which would a Chinese writer
                               produce, and why".

Usage
  python3 idiom_gate.py content_b3.json
  python3 idiom_gate.py content_b3.json --pack d10_b3_pack.json --json d10_b3.json
  python3 fixture_score.py cfcs_r1_fixture.json
"""
import json, re, sys, os, math, argparse, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import colloc, metrics
HAN = re.compile(r'[\u4e00-\u9fff]')
MODEL = os.path.join(HERE, 'cfcs_idiom_model.json')

# -------------------------------------------------------------------- harvest
def strict_texts(path):
    d = json.load(open(path)); band = d['bands'][0]
    for u in band['units']:
        uid = f"B{band['band_number']}U{u['unit_number']}"
        B = {b['type']: b for b in u['blocks']}
        t = B['text']
        yield uid, 'text', ('\n'.join(t['paragraphs_zh']) if t['form'] == 'prose'
                            else '\n'.join(x['line_zh'] for x in t['turns']))
        yield uid, 'extension_reading', '\n'.join(B['extension']['reading']['paragraphs_zh'])
        yield uid, 'culture', B['culture']['body_zh']
        for it in B['exercises']['items']:
            for k in ('prompt_zh', 'stem_zh', 'questions_zh', 'answer', 'script_zh'):
                v = it.get(k)
                vs = [v] if isinstance(v, str) else (v if isinstance(v, list) else [])
                for x in vs:
                    if isinstance(x, str) and HAN.search(x): yield uid, f"ex{it['n']}.{k}", x
        for key, mk in (('speaking', 'model'), ('activity', 'say_model')):
            if mk in B.get(key, {}): yield uid, f'{key}.{mk}', B[key][mk]['zh']
        for st in B['i_can']['statements']: yield uid, 'i_can', st['zh']
        for c in B['characters_core']['cards'] + B['extension']['cards']:
            yield uid, f"card.{c['character']}", c['example_sentence']['zh']

# -------------------------------------------------------------------- run
def run(path, min_surprise=0.55):
    band = json.load(open(path))['bands'][0]['band_number']
    model = json.load(open(MODEL))
    C = colloc.Colloc()
    import jieba.posseg as pg
    flags, reg, seen = [], [], {}
    for uid, where, text in strict_texts(path):
        if len(HAN.findall(text)) >= 60:
            r = register_report(model, band, text)
            if r: reg.append({'at': f'{uid} · {where}', **r})
        for p in colloc.pairs(text, pg.cut):
            k = (p['a'], p['b'])
            if k in seen: continue
            s = C.score(p['a'], p['b'])
            if not s: continue
            if s['surprise'] >= min_surprise or s['translated_only']:
                pos_a = next((t for w, t in pg.cut(p['a'])), 'n')
                pos_b = next((t for w, t in pg.cut(p['b'])), 'n')
                s.update(at=f'{uid} · {where}', kind=p['kind'], context=p['context'],
                         alt_a=[w for w, _ in C.alternatives(p['a'], p['b'], 'a', 6, pos_a)],
                         alt_b=[w for w, _ in C.alternatives(p['b'], p['a'], 'b', 6, pos_b)])
                seen[k] = True; flags.append(s)
    flags.sort(key=lambda x: (-x['translated_only'], -x['surprise']))
    reg.sort(key=lambda x: -x['translationese'])
    return band, flags, reg

def register_report(model, band, text):
    p = metrics.profile(text)
    if not p: return None
    F, d = model['features'], model['discriminator']
    z = [(p[f] - d['mean'][i]) / d['sd'][i] for i, f in enumerate(F)]
    logit = d['intercept'] + sum(z[i] * d['coef'][i] for i in range(len(F)))
    ref = model['register_reference'][model['band_reference'][str(band)]]
    devs = {f: round((p[f] - ref[f]['mean']) / ref[f]['sd'], 2)
            for f in F if ref[f]['sd'] > 1e-6}
    return {'translationese': round(1 / (1 + math.exp(-logit)), 3),
            'register_z': devs,
            'worst': sorted(devs.items(), key=lambda x: -abs(x[1]))[:4],
            'profile': {k: round(v, 3) for k, v in p.items()}}

# -------------------------------------------------------------------- layer C
FORCED_CHOICE_BRIEF = (
 "Below are lines of Chinese from a children's textbook. For each, you are given the "
 "line and the slot in question. Say which word a Chinese writer would put in that slot "
 "and why — in one sentence. Do not say whether the existing line is 'acceptable'; say "
 "what you would write. You are not told who wrote any of this and you should not guess.")

def pack(band, flags, reg, out, n=30):
    rnd = random.Random(11)
    items = []
    for s in flags[:n]:
        alts = [a for a in (s['alt_a'] + s['alt_b']) if a][:5]
        opts = list({*alts, s['a'], s['b']})
        rnd.shuffle(opts)
        items.append({'id': f"C{len(items)+1:03d}", 'line': s['context'],
                      'slot': f"{s['a']} … {s['b']}",
                      'candidates': opts,
                      'evidence': {'observed_in_original': s['obs'],
                                   'expected_if_independent': s['expected'],
                                   'observed_in_translated_chinese': s['obs_translated']}})
    json.dump({'brief': FORCED_CHOICE_BRIEF, 'band': band, 'items': items,
               'register_blocks': [{'id': f"R{i+1:02d}", 'text': None, 'at': r['at'],
                                    'translationese': r['translationese'], 'worst': r['worst']}
                                   for i, r in enumerate(reg[:10])]},
              open(out, 'w'), ensure_ascii=False, indent=1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('content'); ap.add_argument('--pack'); ap.add_argument('--json')
    ap.add_argument('--top', type=int, default=25)
    ap.add_argument('--min-surprise', type=float, default=0.55)
    a = ap.parse_args()
    band, flags, reg = run(a.content, a.min_surprise)
    n = len(HAN.findall(' '.join(t for _, _, t in strict_texts(a.content))))
    print(f'=== Band {band} · D10 · {len(flags)} collocation flags over {n} 汉字 '
          f'({1000*len(flags)/n:.1f} per 1000)')
    for s in flags[:a.top]:
        m = ' ← TRANSLATED-CHINESE ONLY' if s['translated_only'] else ''
        print(f"  {s['surprise']:+5.2f}  {s['a']}…{s['b']}  (seen {s['obs']}×, expected {s['expected']}×){m}")
        print(f"         {s['context'][:56]}   [{s['at']}]")
        if s['alt_a'] or s['alt_b']:
            print(f"         original Chinese here: {'/'.join(s['alt_a'][:4])} … {'/'.join(s['alt_b'][:4])}")
    print(f'\n=== register · most English-shaped blocks')
    for r in reg[:10]:
        print(f"  {r['translationese']:.3f}  {r['at']:34s} " +
              ', '.join(f'{k} {v:+.1f}σ' for k, v in r['worst']))
    if a.json:
        json.dump({'band': band, 'hanzi': n, 'collocations': flags, 'register': reg},
                  open(a.json, 'w'), ensure_ascii=False, indent=1)
    if a.pack: pack(band, flags, reg, a.pack)

if __name__ == '__main__': main()
