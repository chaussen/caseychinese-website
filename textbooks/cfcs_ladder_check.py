#!/usr/bin/env python3
"""CFCS ladder check: COUNTS AND LOCATES against CFCS_Can_Do_Ladder_v1.md targets. Never judges.

A check that prints FAIL means a counted target is not met. It does not say the content is bad,
and a PASS does not say it is good: wording, naturalness and fit stay with human readers.
Read-only. Does not import or alter validate_governance.py (the governing validator).

Usage: python3 cfcs_ladder_check.py            # report to stdout, exit 0 always
       python3 cfcs_ladder_check.py --strict   # exit 1 if any FAIL
"""
import json, re, sys, pathlib
from cfcs_band_profile import RESPONSE, han, sentences, block, units, load

HERE = pathlib.Path(__file__).parent
T = {  # targets from CFCS_Can_Do_Ladder_v1.md (proposals; edit there first, then here)
    'items':      {1:18, 2:15, 3:15, 4:16},
    'open_share': {1:1/3, 2:1/3, 3:1/3, 4:7/16},
    'interaction':{1:.25, 2:.25, 3:.50, 4:.25},
    'max_type':   .50,
    'ramp_min':   1.0,
}
CMP = r'澳大利亚|澳洲|英文|英语|英国|西方|这里|这儿|我们这|在学校|美术课|你们|你自己'  # locator only: a hit means a learner-side context is named; a reader decides if it is a comparison
REG = json.load(open(HERE/'grammar_sequence.json')) if (HERE/'grammar_sequence.json').exists() else None
out=[]; fails=[0]
def row(name, ok, detail):
    if not ok: fails[0]+=1
    out.append(f"| {name} | {'PASS' if ok else 'FAIL'} | {detail} |")

def text_of(u):
    t=block(u,'text'); return t
def text_str(t, both=False):
    # where a unit has a passage, the passage is the text measured; `both` adds the dialogue before it
    turns=' '.join(x['line_zh'] for x in t.get('turns') or [])
    if not t.get('paragraphs_zh'): return turns
    return (turns+' ' if both and turns else '')+' '.join(t['paragraphs_zh'])
def ex_strs(u):  # instruction wording (prompt_zh) is excluded: it is classroom language, not item content
    for it in block(u,'exercises')['items']:
        if it['kind']=='draw_label': continue  # stems are classroom instructions
        parts=[' '.join(it.get('questions_zh',[])),' '.join(map(str,it.get('answer',[]) if isinstance(it.get('answer'),list) else [it.get('answer','')]))]
        for s in it.get('stem_zh',[]):
            parts.append(s if isinstance(s,str) else ' '.join(s))
        s=' '.join(parts)
        if it.get('purpose')=='MZ' or {'把','件'} <= set(map(str, it.get('options') or [])): s=s.replace('把','')  # measure-word item: 把 is a measure word
        yield it['n'], s

def main():
    data={b:list(units(b)) for b in (1,2,3,4)}
    m={}  # band -> per-unit metrics
    for b,us in data.items():
        rows=[]
        for u in us:
            its=block(u,'exercises')['items']
            op=sum(1 for i in its if RESPONSE.get(i['kind'])=='open')
            t=text_of(u)
            ss=sentences(text_str(t)); ms=sum(han(x) for x in ss)/len(ss)
            rows.append(dict(n=len(its),open=op,form=t['form'],ms=ms,setting=bool(t.get('setting')),ttype=t.get('text_type'),
                             cul=bool(re.search(CMP,block(u,'culture')['body_zh']))))
        m[b]=rows
    out.append("| check | result | detail |\n|---|---|---|")
    for b in (1,2,3,4):
        r=m[b]
        # John, 21 Dec 2026 (O20): "whenever there are options for lower or higher amount of questions, always go
        # higher". The J3 count is a floor: a unit may have more, never fewer.
        row(f"B{b} items per unit ≥ {T['items'][b]} (J3, floor)", all(x['n']>=T['items'][b] for x in r),
            'per unit: '+','.join(str(x['n']) for x in r))
        sh=sum(x['open'] for x in r)/sum(x['n'] for x in r)
        row(f"B{b} open share ≥ {T['open_share'][b]:.0%}", sh+1e-9>=T['open_share'][b], f"{sh:.0%} ({sum(x['open'] for x in r)} of {sum(x['n'] for x in r)})")
        ia=sum(1 for x in r if x['form']=='dialogue')/8
        row(f"B{b} interaction share ≥ {T['interaction'][b]:.0%}", ia+1e-9>=T['interaction'][b], f"{ia:.0%} dialogue texts")
        if any(x['ttype'] for x in r):
            from collections import Counter
            c=Counter(x['ttype'] for x in r); top=max(c.values())/8
            row(f"B{b} largest text_type ≤ {T['max_type']:.0%}", top<=T['max_type']+1e-9, dict(c).__repr__())
        else:
            c=sum(1 for x in r if x['form']=='prose')/8
            row(f"B{b} largest text_type ≤ {T['max_type']:.0%} (no text_type field; `form` used)", max(c,1-c)<=T['max_type']+1e-9, f"prose {c:.0%}")
        ramp=sum(x['ms'] for x in r[5:])/3-sum(x['ms'] for x in r[:3])/3
        row(f"B{b} sentence ramp (U6–8 minus U1–3) ≥ {T['ramp_min']}", ramp>=T['ramp_min'], f"{ramp:+.1f}")
        row(f"B{b} culture block marks a comparison (count) 8 of 8", all(x['cul'] for x in r), f"{sum(x['cul'] for x in r)} of 8")
        pr=[i for i,x in enumerate(r,1) if x['form']=='prose' and not x['setting']]
        row(f"B{b} prose texts carry `setting` (proposed R3)", not pr, f"missing in units {pr}" if pr else 'all present')
    for b in (2,3,4):
        row(f"B{b-1}U8 to B{b}U1 mean sentence drop ≤ 1.0", m[b][0]['ms']>=m[b-1][7]['ms']-1.0, f"{m[b-1][7]['ms']:.1f} → {m[b][0]['ms']:.1f}")
    AUTH={'article','letter','essay','speech','interview','report'}
    na=len({x['ttype'] for x in m[4] if x['ttype'] in AUTH})
    row('B4 at least 3 authentic text types (declared text_type)', na>=3, f"{na}: "+', '.join(sorted({x['ttype'] for x in m[4] if x['ttype'] in AUTH})))
    ob=[sum(x['open'] for x in m[b])/sum(x['n'] for x in m[b]) for b in (1,2,3,4)]
    row("open share non-decreasing B1→B4", all(ob[i]<=ob[i+1]+1e-9 for i in range(3)), ' → '.join(f"{x:.0%}" for x in ob))
    # 把 after a number, 这, 那, 几 or 哪 is a measure word (一把伞), not the 把 sentence
    MW=re.compile(r'(?<=[一二两三四五六七八九十几这那哪])把')
    # grammar: exercise relies on a registry pattern that no 课文 at or before this unit contains
    gl=[]
    if REG:
        seq=[(b,i+1) for b in (1,2,3,4) for i in range(8)]
        seen={p['pattern']:None for p in REG['patterns']}
        for (b,un) in seq:
            u=data[b][un-1]; ts=MW.sub('',text_str(text_of(u), both=True))
            for p in REG['patterns']:
                if seen[p['pattern']] is None and all(k in ts for k in p['match']): seen[p['pattern']]=(b,un)
            for n,s in ex_strs(u):
                s=MW.sub('',s)
                for p in REG['patterns']:
                    if all(s.count(k)>=p.get('min_count',1) for k in p['match']):
                        f=seen[p['pattern']]
                        if f is None or f>(b,un): gl.append(f"B{b}U{un} item {n}: {p['pattern']}")
        row("exercises rely only on patterns an earlier or same-unit 课文 contains", not gl, f"{len(gl)} item(s)"+(': '+'; '.join(gl[:25])+(' …' if len(gl)>25 else '') if gl else ''))
    else:
        out.append("| grammar first-use | SKIP | grammar_sequence.json not present |")
    print('\n'.join(out)); print(f"\nFAIL count: {fails[0]}")
    if '--strict' in sys.argv and fails[0]: sys.exit(1)
main()
