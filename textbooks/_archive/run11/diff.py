import json,subprocess
TB='/home/user/caseychinese-website/textbooks/'
old={b:json.loads(subprocess.run(['git','-C',TB,'show',f'4017d73:textbooks/content_b{b}.json'],capture_output=True,text=True).stdout) for b in(1,2,3,4)}
new={b:json.load(open(f'{TB}content_b{b}.json')) for b in(1,2,3,4)}
L=json.load(open('/home/user/work/r11/log.json')); F={}
for x in L: F.setdefault((x['b'],x['u'],x['n']),[]); x['fid'] in F[x['b'],x['u'],x['n']] or F[x['b'],x['u'],x['n']].append(x['fid'])
def leaves(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from leaves(v,f'{p}.{k}' if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from leaves(v,f'{p}[{i}]')
    else: yield p,o
R=[];gen=[]
for b in new:
    for u,(a,c) in enumerate(zip(old[b]['bands'][0]['units'],new[b]['bands'][0]['units']),1):
        for x,y in zip(a['blocks'],c['blocks']):
            if x['type']=='exercises':
                for i,j in zip(x['items'],y['items']):
                    if i!=j:
                        A=dict(leaves(i));C=dict(leaves(j)); R.append((b,u,j['n'],[(k,A.get(k),C.get(k)) for k in list(dict.fromkeys(list(A)+list(C))) if A.get(k)!=C.get(k)]))
            elif x!=y:
                A=dict(leaves(x));C=dict(leaves(y)); gen.append((b,u,x['type'],[(k,A.get(k),C.get(k)) for k in dict.fromkeys(list(A)+list(C)) if A.get(k)!=C.get(k)]))
if __name__=='__main__':
    print(len(R),{b:sum(r[0]==b for r in R) for b in new}); print(set(F)-{(r[0],r[1],r[2]) for r in R},{(r[0],r[1],r[2]) for r in R}-set(F))
    for g in gen: print(g[0],g[1],g[2],str(g[3])[:300])
