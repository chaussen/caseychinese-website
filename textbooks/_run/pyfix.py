import json,sys,re
band=int(sys.argv[1]); units=[int(x) for x in sys.argv[2:]]
p=f'content_b{band}.json'; d=json.load(open(p))
R=[(r'\b[Mm]íng míng\b','Míngming'),(r'\b[Xx]iǎo hóng\b','Xiǎohóng'),(r'\bAodàlìyà rén\b','Àodàlìyà rén'),(r'\bwáng lǎoshī\b','Wáng lǎoshī'),(r'Míngming (?=[a-zā-ü])',lambda m:m.group(0))]
n=0
for u in d['bands'][0]['units']:
    if u['unit_number'] not in units: continue
    t=[b for b in u['blocks'] if b['type']=='text'][0]
    for x in t.get('turns',[]):
        s=x['line_pinyin']
        for a,b in R[:4]: s=re.sub(a,b,s)
        if s!=x['line_pinyin']: x['line_pinyin']=s; n+=1
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=1)); print('fixed',n)
