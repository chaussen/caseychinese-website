#!/usr/bin/env python3
"""CFCS audit: closed-vocabulary consistency + translationese flags."""
import json, re, sys, collections, jieba
HZ = re.compile(r'[\u4e00-\u9fff]')
NAMES = {'明明','小红','小明','小文','王老师','小李','小张','大卫','安娜','杰克','玛丽'}

def hz(s): return ''.join(HZ.findall(s or ''))

def load(n): return json.load(open(f'content_b{n}.json'))

def build(ref, docs):
    words = {}   # word -> (band,unit)
    chars = {}   # char -> (band,unit)
    for u in ref['units']:
        k = (u['band'], u['unit'])
        for ch, info in ref['first_taught']['W'].items():
            if (info['band'],info['unit']) <= k: chars.setdefault(ch,k)
        for ch, info in ref['first_taught']['R'].items():
            if (info['band'],info['unit']) <= k: chars.setdefault(ch,k)
        for ch in (u.get('s_support') or []): chars.setdefault(ch,k)
    for bn, doc in docs.items():
        band = doc['bands'][0]['band_number']
        for u in doc['bands'][0]['units']:
            k = (band, u['unit_number'])
            def add(w):
                w = hz(w)
                if not w: return
                if w not in words: words[w] = k
                for ch in w: chars.setdefault(ch, k)
            for blk in u['blocks']:
                t = blk['type']
                if t == 'vocabulary':
                    for r in blk['rows']: add(r['word'])
                elif t in ('characters_core','extension'):
                    for c in blk['cards']:
                        add(c['character'])
                        for x in c['compounds']: add(x['word'])
                elif t == 'culture':
                    for x in (blk.get('terms') or [])+(blk.get('glossed') or []): add(x['zh'])
    # instruction lexicon words
    for b, v in ref['bands'].items():
        lex = v.get('instruction_lexicon') or ''
        for w in jieba.lcut(lex):
            if len(w)>=2: words.setdefault(w, (int(b),0))
        for ch in lex: chars.setdefault(ch,(int(b),0))
    for n in NAMES:
        words.setdefault(n,(1,0))
        for ch in n: chars.setdefault(ch,(1,0))
    return words, chars

def walk(o, path=''):
    if isinstance(o,str): yield path,o
    elif isinstance(o,dict):
        for k,v in o.items(): yield from walk(v, f'{path}.{k}' if path else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v, f'{path}[{i}]')

CLOSED = ('prompt_zh','stem_zh','options','questions_zh','task_zh','statements','steps','say_model','after_tasks','follow_along','find_task','say_prompts')
def closed_field(path):
    tail = path.split('.')[-1].split('[')[0]
    return tail in CLOSED and not path.endswith('.en')

def audit(docs, ref):
    words, chars = build(ref, docs)
    rep = collections.defaultdict(lambda: collections.Counter())
    detail = collections.defaultdict(list)
    for bn, doc in docs.items():
        band = doc['bands'][0]['band_number']
        for u in doc['bands'][0]['units']:
            un = u['unit_number']; uid = f'B{band}U{un}'
            for blk in u['blocks']:
                t = blk['type']
                for path,s in walk(blk):
                    if not isinstance(s,str) or not HZ.search(s): continue
                    if path.endswith('_en') or path.endswith('.en') or 'pinyin' in path.lower() or path.endswith('meaning_en'): continue
                    if closed_field(path):
                        for tok in jieba.lcut(s):
                            tok = hz(tok)
                            if len(tok) < 2: continue
                            if tok in words and words[tok] <= (band,un): continue
                            if tok in NAMES: continue
                            rep[uid]['premature:'+tok] += 1
                            detail[uid].append((path,tok,s))
                    else:
                        bad = [c for c in hz(s) if c not in chars or chars[c] > (band,un)]
                        if bad:
                            rep[uid]['newchar:'+''.join(sorted(set(bad)))] += 1
                            detail[uid].append((path,''.join(sorted(set(bad))),s))
    return rep, detail

IDIOM = [
 (r'一个(?:帮助|影响|建议|问题|想法|决定|印象|变化|机会|希望|故事)', 'article+abstract'),
 (r'(?:做出|进行|加以|给予|取得|产生)(?:一个|了|的)?', 'nominalizer'),
 (r'对于|关于|通过|随着|使得|以便|从而|与此同时|除此之外', 'connective'),
 (r'当.{0,12}的时候', 'when-clause'),
 (r'是[^，。]{1,10}的[，。]', 'shi-de'),
 (r'被[^，。]{0,8}(?:所)?[，。]', 'bei'),
 (r'的的|了了', 'dup'),
 (r'(?:很|非常)(?:开心|高兴|重要|困难|容易|有趣|喜欢)', 'very+adj'),
 (r'和|与', 'and'),
 (r'以及|并且|而且', 'formal-conj'),
 (r'之一|性|化|度|者', 'nominal-suffix'),
 (r'不(?:太|很)?(?:能|会|是)', 'neg'),
 (r'有(?:一个|一些|很多)', 'you+quant'),
]
def idiom_scan(docs):
    out = collections.defaultdict(list)
    for bn, doc in docs.items():
        band = doc['bands'][0]['band_number']
        for u in doc['bands'][0]['units']:
            un = u['unit_number']; uid=f'B{band}U{un}'
            for blk in u['blocks']:
                for path,s in walk(blk):
                    if not isinstance(s,str) or not HZ.search(s): continue
                    if path.endswith('_en') or path.endswith('.en') or 'pinyin' in path.lower(): continue
                    for pat,label in IDIOM:
                        if re.search(pat,s):
                            out[uid].append((blk['type'],path,label,s))
                            break
    return out

if __name__ == '__main__':
    ref = json.load(open('CFCS_QA_Reference_Pack.json'))
    docs = {n: load(n) for n in (1,2,3,4)}
    rep, detail = audit(docs, ref)
    print('== PREMATURE WORD / NEW CHAR COUNTS ==')
    for uid in sorted(rep, key=lambda x:(int(x[1]),int(x[3:]))):
        prem = {k:v for k,v in rep[uid].items() if k.startswith('premature')}
        newc = {k:v for k,v in rep[uid].items() if k.startswith('newchar')}
        print(f'{uid}: premature {sum(prem.values())} ({len(prem)} types), newchar {sum(newc.values())}')
    json.dump({k:{kk:vv for kk,vv in v.items()} for k,v in rep.items()}, open('_audit_counts.json','w'), ensure_ascii=False, indent=1)
    json.dump({k:v for k,v in detail.items()}, open('_audit_detail.json','w'), ensure_ascii=False, indent=1)
    idi = idiom_scan(docs)
    json.dump({k:v for k,v in idi.items()}, open('_idiom_flags.json','w'), ensure_ascii=False, indent=1)
    print('== IDIOM FLAGS ==', sum(len(v) for v in idi.values()))
