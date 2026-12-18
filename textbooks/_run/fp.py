"""Field-patch helper (AGENTS.md rule 3). Each edit is: band, unit, block type, path inside block, old substring, new substring.
The old substring must occur exactly once in that field. Every edit is logged to _run/changed_strings.jsonl (unsigned, language-unreviewed)."""
import json, pathlib
HERE=pathlib.Path(__file__).resolve().parent.parent
LOG=HERE/'_run'/'changed_strings.jsonl'
_cache={}
def _load(b):
    if b not in _cache: _cache[b]=json.load(open(HERE/f'content_b{b}.json'))
    return _cache[b]
def block(b,u,t):
    us=_load(b)['bands'][0]['units']; unit=[x for x in us if x['unit_number']==u][0]
    r=[x for x in unit['blocks'] if x['type']==t]; assert len(r)==1; return r[0]
def patch(b,u,t,path,old,new,reason):
    blk=block(b,u,t); o=blk
    for p in path[:-1]: o=o[p]
    cur=o[path[-1]]; assert isinstance(cur,str), (b,u,t,path)
    assert cur.count(old)==1, f'B{b}U{u} {t}{path}: {old!r} occurs {cur.count(old)}x'
    o[path[-1]]=cur.replace(old,new)
    with LOG.open('a') as f: f.write(json.dumps({'locator':f'B{b}U{u} {t}.'+'.'.join(map(str,path)),'before':old,'after':new,'reason':reason,'agent':'claude-inline','status':'unsigned','language':'language-unreviewed'},ensure_ascii=False)+'\n')
def setval(b,u,t,path,new,reason):
    blk=block(b,u,t); o=blk
    for p in path[:-1]: o=o[p]
    old=o[path[-1]] if (isinstance(o,dict) and path[-1] in o) or (isinstance(o,list) and isinstance(path[-1],int)) else None
    o[path[-1]]=new
    with LOG.open('a') as f: f.write(json.dumps({'locator':f'B{b}U{u} {t}.'+'.'.join(map(str,path)),'before':old,'after':new,'reason':reason,'agent':'claude-inline','status':'unsigned','language':'language-unreviewed'},ensure_ascii=False)+'\n')
def save():
    for b,d in _cache.items(): open(HERE/f'content_b{b}.json','w').write(json.dumps(d,ensure_ascii=False,indent=1))

def settext(b,u,new,reason,drop=()):
    """Replace the 课文 block's fields with `new` (dict). Keeps type, title_zh and after_tasks unless given. Logs before/after as text."""
    blk=block(b,u,'text')
    def flat(t): return '\n'.join(t['paragraphs_zh']) if 'paragraphs_zh' in t else '\n'.join(x['speaker_zh']+'：'+x['line_zh'] for x in t['turns'])
    before=flat(blk)
    keep={k:blk[k] for k in ('type','title_zh','after_tasks') if k in blk}
    for k in list(blk): del blk[k]
    blk.update(keep); blk.update(new)
    # canonical key order
    order=['type','form','title_zh','text_type','setting','turns','paragraphs_zh','paragraphs_pinyin','after_tasks']
    items=sorted(blk.items(), key=lambda kv: order.index(kv[0]) if kv[0] in order else 99)
    blk.clear(); blk.update(items)
    with LOG.open('a') as f: f.write(json.dumps({'locator':f'B{b}U{u} text','before':before,'after':flat(blk),'reason':reason,'agent':'claude-inline','status':'unsigned','language':'language-unreviewed'},ensure_ascii=False)+'\n')
def turns(spec):
    """spec: list of (speaker, line). Pinyin left empty for pinyin_gen.py to fill."""
    sp={'王老师':'Wáng lǎoshī','明明':'Míngming','小红':'Xiǎohóng'}
    return [{'speaker_zh':s,'speaker_pinyin':sp.get(s,''),'line_zh':l,'line_pinyin':''} for s,l in spec]
