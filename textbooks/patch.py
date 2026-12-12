#!/usr/bin/env python3
"""Apply exact-string replacements to a content file with assertions.
Usage: python3 patch.py content_b1.json patches.json
patches.json: [{"old": "...", "new": "...", "count": 1}]  (count optional, default 1; 0 = must not exist)
Refuses to write if any assertion fails. Validates JSON round-trip.
"""
import json, sys
fn, pf = sys.argv[1], sys.argv[2]
data = open(fn, encoding='utf-8').read()
patches = json.load(open(pf, encoding='utf-8'))
bad = []
for i,p in enumerate(patches):
    old, new = p['old'], p['new']
    want = p.get('count', 1)
    n = data.count(old)
    if want == 0:
        if n: bad.append(f'[{i}] expected absent, found {n}: {old[:50]}')
    elif n != want:
        bad.append(f'[{i}] expected {want}, found {n}: {old[:80]}')
if bad:
    print('ABORT'); [print(' -',b) for b in bad]; sys.exit(1)
for p in patches:
    if p.get('count',1): data = data.replace(p['old'], p['new'])
json.loads(data)
open(fn,'w',encoding='utf-8').write(data)
print(f'OK {fn}: {len(patches)} patches applied')
