#!/usr/bin/env python3
import json,sys,re
bn,un=sys.argv[1],sys.argv[2]
d=json.load(open(f'content_b{bn}.json'))
u=d['bands'][0]['units'][int(un)-1]
types=sys.argv[3].split(',') if len(sys.argv)>3 else None
HZ=re.compile(r'[\u4e00-\u9fff]')
def walk(o,path=''):
    if isinstance(o,str): yield path,o
    elif isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,f'{path}.{k}' if path else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,f'{path}[{i}]')
print(f"### B{bn}U{un} {u['title_zh']}")
for b in u['blocks']:
    if types and b['type'] not in types: continue
    print(f"\n--{b['type']}--")
    for p,s in walk(b):
        if not HZ.search(s): continue
        if p.endswith('_en') or p.endswith('.en') or 'pinyin' in p.lower(): continue
        print(f'{p}: {s}')
