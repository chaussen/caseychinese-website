import json,re
PAT=re.compile(r'(怕|急|累|饿|困|高兴|吓|气|痛|忙|急得|乐|伤心|难过|冷|热)得(?![0-9])')
for n in (1,2,3,4):
    d=json.load(open(f'content_b{n}.json')); b=d['bands'][0]
    def walk(o,path=''):
        if isinstance(o,dict):
            for k,v in o.items(): walk(v,f'{path}.{k}' if path else k)
        elif isinstance(o,list):
            for i,v in enumerate(o): walk(v,f'{path}[{i}]')
        elif isinstance(o,str) and not path.endswith('_en') and 'pinyin' not in path:
            for m in PAT.finditer(o):
                print(f'B{n}',path,'|',o[max(0,m.start()-12):m.end()+14])
    for i,u in enumerate(b['units']):
        for j,blk in enumerate(u['blocks']):
            walk(blk,f'U{i+1}.{blk["type"]}')
