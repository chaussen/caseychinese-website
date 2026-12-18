"""Fill empty line_pinyin / paragraphs_pinyin in the 课文 block of given units using pinyin_gen's lexicon (run with a Python that has pypinyin).
Usage: python pyfill.py BAND UNIT [UNIT...]   Output follows the books' authored style: ASCII punctuation, sentence-initial capitals."""
import sys, json, re, glob
sys.path.insert(0,'.')
import pinyin_gen as pg
band=int(sys.argv[1]); units=[int(x) for x in sys.argv[2:]]
path=f'content_b{band}.json'; book=json.load(open(path))
lex={}
for other in sorted(glob.glob('content_b*.json')):
    try: lex.update(pg.build_lexicon(json.load(open(other))))
    except Exception: pass
lex.update(pg.build_lexicon(book))
P={'，':',','。':'.','？':'?','！':'!','：':':','；':';','、':',','“':'"','”':'"','（':'(','）':')','——':'-','…':'...'}
def style(s):
    for k,v in P.items(): s=s.replace(k,v)
    s=re.sub(r'\s+([,.?!:;"\)])',r'\1',s)
    s=re.sub(r'([\("])\s+',r'\1',s)
    s=re.sub(r'(^|[.?!]\s+|: ?")([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ])',lambda m:m.group(1)+m.group(2).upper(),s)
    return s.strip()
def py(zh): return style(pg.pinyin(zh,lex))
n=0
for u in book['bands'][0]['units']:
    if u['unit_number'] not in units: continue
    t=[b for b in u['blocks'] if b['type']=='text'][0]
    if 'turns' in t:
        for x in t['turns']:
            if not x.get('line_pinyin'): x['line_pinyin']=py(x['line_zh']); n+=1
            if not x.get('speaker_pinyin'): x['speaker_pinyin']=py(x['speaker_zh']); n+=1
    elif band in (1,2) and t.get('paragraphs_pinyin') is not None and any(not p for p in t['paragraphs_pinyin']):
        t['paragraphs_pinyin']=[p or py(z) for p,z in zip(t['paragraphs_pinyin'],t['paragraphs_zh'])]; n+=1
open(path,'w').write(json.dumps(book,ensure_ascii=False,indent=1))
print('filled',n)
