import json,re,sys,subprocess
sys.path.insert(0,'/home/user/caseychinese-website/textbooks')
TB='/home/user/caseychinese-website/textbooks/'
import promotion_check as P
from page_readings import Taught,HAN,COMPONENTS
import collections
T=Taught(); sched=json.load(open(TB+'recognise_schedule.json'))
def digest(b,n):
    d=json.load(open(TB+f'content_b{b}.json')); u=d['bands'][0]['units'][n-1]; o=[]
    U=P.Unit(b,u); w=f'B{b}U{n}'
    fails=collections.defaultdict(list)
    for c,wh,m in P.check((b,)):
        if wh==w and c in('P3','P5','P6','P7','P8','P9'): fails[m.split(':')[0]].append(m)
    o.append(f'# {w} {u["title_zh"]} / {u["title_en"]}\n')
    known=''.join(c for c,v in sorted(T.W.items(),key=lambda x:x[1]) if v<(b,n))
    o.append('## Characters taught before this unit (write)\n'+known)
    o.append('## Recognise characters taught before this unit\n'+''.join(c for c,v in sorted(T.R.items(),key=lambda x:x[1]) if v<(b,n)))
    o.append('## This unit writes\n'+' '.join(c for c,v in T.W.items() if v==(b,n)))
    o.append('## THIS UNIT\'S RECOGNISE CHARACTERS (frozen)\n| char | reading | place | uses now: 课文 / word rows / sentences / exercise items | missing |\n|---|---|---|---|---|')
    for x in sched['units'][w]:
        c=x['character']; ms='; '.join(m.split(': ',1)[-1] for m in sum([v for k,v in fails.items() if k==c],[]))
        o.append(f"| {c} | {x['pinyin']} | {x['place']} | {U.lesson.count(c)} / {U.words.count(c)} / {U.sentences.count(c)} / {[k for k,v in U.items.items() if c in v]} | {ms or '-'} |")
    un=collections.Counter(c for c in HAN.findall(U.lesson+U.words+U.exercises) if not T.is_taught(c,b,n) and c not in COMPONENTS)
    o.append('## Untaught characters used here (supported, printed with a reading)\n'+' '.join(f'{c}{k}' for c,k in un.most_common()))
    sk={'vcaa_codes','s_support'}
    def js(x): return json.dumps(x,ensure_ascii=False)
    o.append('## key sentences  (path core_sentences[i])'); o+= [f'[{i}] {js(x)}' for i,x in enumerate(u.get('core_sentences') or [])]
    for k,v in u.items():
        if k not in sk|{'blocks','core_sentences','unit_number','title_zh','title_en'}: o.append(f'{k}: {js(v)[:600]}')
    for B in u['blocks']:
        t=B['type']; o.append(f'\n## {t}')
        if t=='review': o.append(js({k:v for k,v in B.items() if k in('say_prompts','find_task','recap_chars')}))
        elif t=='vocabulary':
            o+= [f"rows[{i}] {r['word']} | {r['pinyin']} | {r['meaning_en']} | {r['tier']}" + (f" | note: {r['note_en']}" if r.get('note_en') else '') for i,r in enumerate(B['rows'])]; o.append('must_know: '+'、'.join(B['must_know']))
        elif t in('characters_core','extension'):
            for i,c in enumerate(B['cards']):
                o.append(f"cards[{i}] {c['character']} {c['pinyin']} | {c['meaning_en']} | compounds {'、'.join(x['word'] for x in c['compounds'])} | example {c['example_sentence']['zh']}" )
            if t=='extension':
                for k in B:
                    if k not in('type','cards'): o.append(f'{k}: '+js(nopy(B[k])))
        elif t=='exercises':
            for i,x in enumerate(B['items']): o.append(f'items[{i}] '+js(nopy(x)))
            extra={k:v for k,v in B.items() if k not in('type','items')}
            if extra: o.append(js(extra)[:1500])
        else: o.append(js(nopy({k:v for k,v in B.items() if k!='type'})))
    r=json.load(open(TB+f'vcaa/units/b{b}u{n:02d}.json'))
    o.append('\n## Unit of Work (teacher side, never printed): content description codes you may cite for new items\n'+'\n'.join(f"{c['code']}: {c['text']}" for c in r['content_descriptions']))
    o.append('exercise_map now: '+js([(e['n'],e['codes']) for e in r['exercise_map']]))
    return '\n'.join(o)
def nopy(x):
    if isinstance(x,dict): return {k:nopy(v) for k,v in x.items() if 'pinyin' not in k}
    if isinstance(x,list): return [nopy(v) for v in x]
    return x
if __name__=='__main__':
    for a in sys.argv[1:]:
        s=digest(int(a[1]),int(a[3])); open(f'/home/user/work/digest/{a.lower()}.md','w').write(s); print(a,len(s))
