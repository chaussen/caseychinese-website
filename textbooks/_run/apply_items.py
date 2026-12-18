#!/usr/bin/env python3
"""Append new exercise items to a band's units from a JSON file {unit: [item,...]} (field patch, no other edits).
Usage: apply_items.py BAND items.json [--dry]
Items get n continued from the unit's last n. Each unit's block must match exactly once. Idempotent guard: refuses if an item with the same label_zh+kind already exists."""
import json, sys, pathlib
band=int(sys.argv[1]); src=json.load(open(sys.argv[2])); dry='--dry' in sys.argv
p=pathlib.Path(f'content_b{band}.json'); d=json.load(open(p))
units={u['unit_number']:u for u in d['bands'][0]['units']}
log=pathlib.Path('_run/changed_strings.jsonl')
for k,items in src.items():
    ex=[b for b in units[int(k)]['blocks'] if b['type']=='exercises']; assert len(ex)==1
    cur=ex[0]['items']
    for it in items:
        key=(it['kind'],it.get('label_zh'))
        assert not any((c['kind'],c.get('label_zh'))==key for c in cur), f'dup {k} {key}'
        it=dict(it); it['n']=cur[-1]['n']+1
        ordered={'n':it.pop('n'),**it}
        cur.append(ordered)
        if not dry:
            with log.open('a') as f: f.write(json.dumps({'locator':f'B{band}U{k} exercises.items[{ordered["n"]-1}]','before':None,'after':ordered,'reason':'ladder v1: add open production item (J3)','agent':'claude-inline','status':'unsigned','language':'language-unreviewed'},ensure_ascii=False)+'\n')
if not dry: open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1))
print('ok', 'dry' if dry else 'written')
