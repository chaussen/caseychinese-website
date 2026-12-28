#!/usr/bin/env python3
"""Round 10: apply unit patches to the content files (the lead's tool), or try one on a temporary copy.

    python patch_tool.py try   patches/b1u3.json [...]     # apply to a copy, run every check, print what is left for these units
    python patch_tool.py apply patches/b1u1.json ...       # write content_bN.json, vcaa records, manifest, waivers

Order inside a patch: set (by original index) -> add_rows -> must_know -> add_items -> renumber every reference.
"""
import copy,json,os,re,shutil,subprocess,sys,tempfile
TB='/home/user/caseychinese-website/textbooks'; PY='/home/user/venv-py/bin/python'
CN='零一二三四五六七八九'
def cn(n): return CN[n] if n<10 else ('十'+(CN[n%10] if n%10 else '')) if n<20 else CN[n//10]+'十'+(CN[n%10] if n%10 else '')
def un(s):
    if s.isdigit(): return int(s)
    if '十' in s:
        a,b=s.split('十'); return (CN.index(a) if a else 1)*10+(CN.index(b) if b else 0)
    return CN.index(s)
PYN=['líng','yī','èr','sān','sì','wǔ','liù','qī','bā','jiǔ']
def _dg(k): return ("'" if k==2 else '')+PYN[k] if k else ''
def pyn(n): return PYN[n] if n<10 else ('shí'+_dg(n%10)) if n<20 else PYN[n//10]+'shí'+_dg(n%10)
PYMAP={pyn(n):n for n in range(1,40)}; PYMAP.update({k.replace("'",''):v for k,v in list(PYMAP.items())})
def ref(s,m):
    """renumber 第N题 / dì-N tí / item N in one string"""
    mp=lambda n:m.get(n,n)
    s=re.sub(r'第([一二三四五六七八九十\d]+(?:[、和到至与][一二三四五六七八九十\d]+)*)题',lambda x:'第'+re.sub(r'[一二三四五六七八九十]+|\d+',lambda y:(str(mp(un(y.group())))if y.group().isdigit() else cn(mp(un(y.group())))),x.group(1))+'题',s)
    s=re.sub(r"([Dd]ì)([- ]?)([a-zāáǎàēéěèīíǐìōóǒòūúǔù'’]+|\d+)( ?)tí\b",lambda x:x.group(1)+x.group(2)+(str(mp(int(x.group(3)))) if x.group(3).isdigit() else pyn(mp(PYMAP[x.group(3)])) if x.group(3) in PYMAP else x.group(3))+x.group(4)+'tí',s)
    s=re.sub(r"\b([Ii]tems?|[Ee]xercises?) (\d+(?:(?:, | and |–|-| to | or |, and )\d+)*)",lambda x:x.group(1)+' '+re.sub(r'\d+',lambda y:str(mp(int(y.group()))),x.group(2)),s)
    return s
def walk(o,f):
    if isinstance(o,str): return f(o)
    if isinstance(o,list): return [walk(x,f) for x in o]
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    return o
def loc(u,path):
    toks=re.findall(r'[^.\[\]]+|\[\d+\]',path); cur=u; parent=None
    blk={b['type']:b for b in u['blocks']}
    for i,t in enumerate(toks):
        parent=cur
        if t[0]=='[': key=int(t[1:-1])
        elif i==0 and t in blk: cur=blk[t]; continue
        else: key=t
        if i==len(toks)-1: return parent,key
        cur=parent[key]
    raise KeyError(path)
def apply_unit(doc,p,errs):
    b,n=int(p['unit'][1]),int(p['unit'][3]); u=doc['bands'][0]['units'][n-1]; tag=p['unit']
    B={x['type']:x for x in u['blocks']}
    for s in p.get('set',[]):
        try:
            par,k=loc(u,s['path'])
            cur=par[k] if (isinstance(par,list) and k<len(par)) or (isinstance(par,dict) and k in par) else None
        except (KeyError,IndexError,TypeError) as e: errs.append(f'{tag} set {s["path"]}: path not found ({e})'); continue
        if 'old' in s and cur!=s['old']: errs.append(f'{tag} set {s["path"]}: old text does not match; it is now: {json.dumps(cur,ensure_ascii=False)[:160]}'); continue
        if s.get('new') is None:
            if isinstance(par,dict): par.pop(k,None)
            else: par[k]=None
        else: par[k]=s['new']
    rows=B['vocabulary']['rows']
    for w in p.get('remove_rows',[]): rows[:]=[r for r in rows if r['word']!=w]
    for r in p.get('add_rows',[]): rows.append({'word':r['word'],'pinyin':r['pinyin'],'meaning_en':r['meaning_en'],'tier':r.get('tier','core'),**({'note_en':r['note_en']} if r.get('note_en') else {})})
    if p.get('must_know'): B['vocabulary']['must_know']=p['must_know']
    items=B['exercises']['items']; adds=p.get('add_items',[])
    seq=[]; by={}
    for a in adds: by.setdefault(a['after'],[]).append(a)
    for a in by.get(0,[]): seq.append((None,a))
    for it in items:
        seq.append((it['n'],it))
        for a in by.get(it['n'],[]): seq.append((None,a))
    if len(seq)!=len(items)+len(adds): errs.append(f'{tag}: an add_items "after" is not an item number')
    m={old:i for i,(old,_) in enumerate(seq,1) if old}
    ids={a.get('id'):i for i,(old,a) in enumerate(seq,1) if old is None and a.get('id')}
    out=[]; new_map=[]
    for i,(old,x) in enumerate(seq,1):
        if old is None:
            it=copy.deepcopy(x['item']); it.pop('n',None); it={'n':i,**it}; new_map.append((i,x.get('map') or {}))
        else: it=x
        out.append(it)
    B['exercises']['items']=out
    for i,it in enumerate(out,1):
        it['n']=i
        if it.get('follows') is not None:
            f=it['follows']; it['follows']=ids[f] if f in ids else m.get(f,f)
    u2=walk(u['blocks'],lambda s:ref(s,m))
    arab=len(re.findall(r'第\d+题',json.dumps(u['blocks'],ensure_ascii=False)))>len(re.findall(r'第[一二三四五六七八九十]+题',json.dumps(u['blocks'],ensure_ascii=False)))
    def idref(s):
        s=re.sub(r'第\{(\w+)\}题',lambda x:'第'+(str if arab else cn)(ids[x.group(1)])+'题',s)
        s=re.sub(r'dì-?\{(\w+)\} tí',lambda x:'dì-'+pyn(ids[x.group(1)])+' tí',s)
        return re.sub(r'item \{(\w+)\}',lambda x:f'item {ids[x.group(1)]}',s)
    u['blocks']=walk(u2,idref)
    for i,(k,mp) in enumerate(new_map):
        if isinstance(mp.get('builds_on'),str): mp['builds_on']=idref(ref(mp['builds_on'],m))
    return (b,n),m,new_map
def load(p): return json.load(open(p,encoding='utf-8'))
def dump(o,p): json.dump(o,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def run(tb,files):
    errs=[]; ps=[load(f) for f in files]; maps={}; appr=load(f'{tb}/support_approved.json'); docs={}
    for p in ps:
        b=int(p['unit'][1]); fn=f'{tb}/content_b{b}.json'; doc=docs.setdefault(b,load(fn))
        r=apply_unit(doc,p,errs)
        if r: maps[r[0]]=(r[1],r[2])
        for a in p.get('approve_support',[]): appr['books'][str(b)][a['character']]='round 10: '+a['reason']
    for b,doc in docs.items(): dump(doc,f'{tb}/content_b{b}.json')
    dump(appr,f'{tb}/support_approved.json')
    # vcaa records
    def rec(s,here):
        def cross(x):
            k=(int(x.group(1)),int(x.group(2)))
            return x.group(0) if k not in maps else f'B{k[0]}U{k[1]} '+ref(x.group(3),maps[k][0])
        s=re.sub(r'B(\d)U(\d) ([Ii]tems? \d+(?:(?:, | and |–|-)\d+)*)',lambda x:'\x00'+cross(x)+'\x01',s)
        parts=re.split(r'(\x00.*?\x01)',s)
        return ''.join(x[1:-1] if x[:1]=='\x00' else (ref(x,maps[here][0]) if here in maps else x) for x in parts)
    vd=f'{tb}/vcaa/units'
    for f in sorted(os.listdir(vd)):
        k=(int(f[1]),int(f[3:5])); r=load(f'{vd}/{f}')
        if not any(a==k or True for a in maps): continue
        hist={x:v for x,v in r.items() if 'changes' in x}
        r2={x:(v if x in hist else walk(v,lambda s:rec(s,k))) for x,v in r.items()}
        if k in maps:
            m,new=maps[k]
            for e in r2['exercise_map']: e['n']=m.get(e['n'],e['n'])
            for n,mp in new: r2['exercise_map'].append({'n':n,'step':mp.get('step','recognition practice (round 10)'),'codes':mp.get('codes',[]),'elaborations':mp.get('elaborations',[]),'builds_on':mp.get('builds_on','')})
            r2['exercise_map'].sort(key=lambda e:e['n'])
            ct=r2.get('culminating_task') or {}
            if ct.get('exercise_items'): ct['exercise_items']=[m.get(x,x) for x in ct['exercise_items']]
        if r2!=r: dump(r2,f'{vd}/{f}')
    # waivers
    w=load(f'{tb}/exercise_design_waivers.json')
    for v in w['verdicts']:
        q=v['key'].split('|'); mm=re.match(r'B(\d)U(\d)$',q[0]); k=(int(mm.group(1)),int(mm.group(2))) if mm else None
        if k in maps: v['key']='|'.join([q[0]]+[str(maps[k][0].get(int(x),int(x))) if x.isdigit() else x for x in q[1:]])
    dump(w,f'{tb}/exercise_design_waivers.json')
    # manifests
    for b in (1,2,4):
        mf=f'{tb}/design/book{b}/illustrations/manifest.json'
        if not os.path.exists(mf): continue
        d=load(mf)
        for e in d['images']:
            k=(b,e.get('unit'))
            for key,v in list(e.items()):
                if key in('id','file','prompt') or 'before' in key or key.startswith('changed'): continue
                def f(s):
                    if re.search(r'unit \d+ exercises item',s):
                        return re.sub(r'unit (\d+) exercises (item \d+)',lambda x:f'unit {x.group(1)} exercises '+(ref(x.group(2),maps[b,int(x.group(1))][0]) if (b,int(x.group(1))) in maps else x.group(2)),s)
                    return ref(s,maps[k][0]) if k in maps else s
                e[key]=walk(v,f)
        dump(d,mf)
    return errs,maps
def sh(tb,*a):
    r=subprocess.run([PY,*a],cwd=tb,capture_output=True,text=True); return r.stdout+r.stderr
def finish(tb,books):
    out=[]
    for b in books: out.append(sh(tb,'pinyin_sync.py',f'content_b{b}.json','--fix'))
    sh(tb,'pinyin_gen.py','--support',*[f'content_b{b}.json' for b in(1,2,3,4)])
    for _ in range(2):
        for b in (1,2,3,4):
            r=sh(tb,'build_backmatter.py',f'content_b{b}.json')
            if 'Traceback' in r: out.append(r)
    sh(tb,'pinyin_gen.py','--support',*[f'content_b{b}.json' for b in(1,2,3,4)])
    for b in (1,2,3,4): sh(tb,'build_backmatter.py',f'content_b{b}.json')
    return out
def main():
    mode,files=sys.argv[1],sys.argv[2:]
    if mode=='apply':
        errs,maps=run(TB,files)
        for e in errs: print('PATCH ERROR',e)
        books=sorted({k[0] for k in maps}); print('\n'.join(finish(TB,books))); return
    td=tempfile.mkdtemp(prefix='try_'); tb=td+'/textbooks'
    shutil.copytree(TB,tb,ignore=shutil.ignore_patterns('*.pdf','images*','_archive','reference','_r5_reader','fonts','gemini*','strokes','*.html','*.docx','__pycache__'))
    errs,maps=run(tb,files); units=[f'B{b}U{n}' for b,n in maps]; books=sorted({k[0] for k in maps})
    for e in errs: print('PATCH ERROR',e)
    for x in finish(tb,books): print('PINYIN',x[:6000])
    hit=lambda l:any(re.search(rf'\b{u}\b',l) for u in units)
    from concurrent.futures import ThreadPoolExecutor as TE
    jobs=[('promotion_check.py',*map(str,books)),('r5_check.py',*map(str,books)),('pedagogy_check.py',),('vcaa_check.py',*map(str,books)),('cfcs_ladder_check.py',)]+[('validate_governance.py',f'content_b{b}.json') for b in books]+[('exercise_check.py','--book',str(b)) for b in books]
    with TE(4) as ex: res=list(ex.map(lambda j:(j,sh(tb,*j)),jobs))
    for j,o in res:
        L=[l for l in o.splitlines() if (hit(l) or 'Traceback' in l) and (re.search(r'FAIL|ERROR|ADV|WARN',l) or 'B' in l[:14]) and not re.match(r'B\dU\d +\d',l)]
        if j[0]=='promotion_check.py': L+=[l for l in o.splitlines() if ' P2 ' in l]
        if j[0]=='cfcs_ladder_check.py': L=[l for l in o.splitlines() if 'FAIL' in l and any(f'B{b}' in l for b in books)]
        print(f'== {" ".join(j)}: {len(L)} line(s) for {",".join(units)}'); print('\n'.join(L))
        if j[0]=='validate_governance.py': print('\n'.join(l for l in o.splitlines() if re.match(r'B\dU\d +\d',l) and hit(l)))
    for b,n in maps:
        d=load(f'{tb}/content_b{b}.json'); u=d['bands'][0]['units'][n-1]
        cc=next(x for x in u['blocks'] if x['type']=='characters_core')
        print(f'B{b}U{n} cards:',' '.join(f"{c['character']}={c['word'] or '???'}" for c in cc['recognise_cards']))
        dump(u,f'/home/user/work/tried_b{b}u{n}.json')
    shutil.rmtree(td)
if __name__=='__main__': main()
