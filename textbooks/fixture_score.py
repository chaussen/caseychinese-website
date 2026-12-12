#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Score the D10 gate against the Round 1 adjudicated fixture.

This is the eval. Any change to the gate gets scored here before it is trusted."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colloc, idiom_gate as G

def worst(C, pg, text):
    b = None
    for p in colloc.pairs(text, pg.cut):
        s = C.score(p['a'], p['b'])
        if s and (b is None or s['surprise'] > b['surprise']): b = s
    return b

def main(path='cfcs_r1_fixture.json'):
    import jieba.posseg as pg
    fx = json.load(open(path)); C = colloc.Colloc()
    model = json.load(open(G.MODEL))
    print('LAYER A · collocation attestation')
    print(f"{'id':4s} {'bad':>7s} {'good':>7s}  sep     pair flagged in the bad line")
    hit = tie = 0; sep = 0.0
    for c in fx['collocation']:
        b, g = worst(C, pg, c['bad']), worst(C, pg, c['good'])
        bs = b['surprise'] if b else 0.0; gs = g['surprise'] if g else 0.0
        sep += bs - gs
        mark = 'OK' if bs > gs else ('tie' if bs == gs else 'MISS')
        hit += bs > gs; tie += bs == gs
        print(f"{c['id']:4s} {bs:+7.2f} {gs:+7.2f} {bs-gs:+6.2f}  {mark:4s} "
              f"{(b['a']+'…'+b['b']) if b else '—'}")
    n = len(fx['collocation'])
    print(f"  => {hit}/{n} ranked correctly, {tie} ties, mean separation {sep/n:+.3f}\n")
    print('LAYER B · register profile (translationese score)')
    ok = scored = 0
    for s in fx['structure']:
        rb = G.register_report(model, s['band'], s['bad'])
        rg = G.register_report(model, s['band'], s['good'])
        if not rb or not rg:
            print(f"  {s['id']}  too short to profile (needs 60 汉字)"); continue
        scored += 1; good = rb['translationese'] > rg['translationese']; ok += good
        print(f"  {s['id']}  bad {rb['translationese']:.3f}  good {rg['translationese']:.3f}  "
              f"{'OK' if good else 'MISS'}")
    print(f"  => {ok}/{scored} scored pairs ranked correctly "
          f"({len(fx['structure'])-scored} too short)")

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'cfcs_r1_fixture.json')
