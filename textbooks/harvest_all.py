# -*- coding: utf-8 -*-
"""Exhaustive harvester: EVERY Chinese string in a unit, with its path."""
import re, json
HAN = re.compile(r'[\u4e00-\u9fff]')
# fields that are teacher-facing or deliberately out of register — still harvested, tagged
TEACHER = ('answer_note','etymology','teacher_note','notes','glossed','gloss_en')
def walk(o, path=''):
    if isinstance(o, dict):
        for k,v in o.items(): yield from walk(v, f'{path}.{k}')
    elif isinstance(o, list):
        for i,v in enumerate(o): yield from walk(v, f'{path}[{i}]')
    elif isinstance(o, str) and HAN.search(o) and len(HAN.findall(o)) >= 4:
        yield path, o
def unit_strings(content_path, unit_no):
    d = json.load(open(content_path)); b = d['bands'][0]
    u = [x for x in b['units'] if x['unit_number']==unit_no][0]
    out=[]
    for p,s in walk(u):
        if p.endswith('_pinyin') or p.endswith('_en'): continue
        tag = 'teacher' if any(t in p for t in TEACHER) else 'student'
        out.append((p, s, tag))
    return u, out
