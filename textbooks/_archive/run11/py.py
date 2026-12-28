import json,re,subprocess
TB='/home/user/caseychinese-website/textbooks/'; p=TB+'content_b1.json'
old=json.loads(subprocess.run(['git','-C',TB,'show','HEAD:textbooks/content_b1.json'],capture_output=True,text=True).stdout)
new=json.load(open(p)); N='èr|sān|sì|wǔ|liù|qī|bā|jiǔ|yī'
def fx(s):
    s=re.sub(rf"\b([Dd]ì) (?=(?:shí|èr|sān|sì|wǔ|liù|qī|bā|jiǔ|yī))",r'\1-',s)
    s=re.sub(r': ([A-ZĀÁǍÀ])(\w*)',lambda m:': '+(m.group(0)[2:] if m.group(1)+m.group(2) in('Míngming','Xiǎohóng') else m.group(1).lower()+m.group(2)),s)
    s=s.replace('Fúwù yuán','Fúwùyuán').replace('duì bú duì','duì bu duì').replace('yíyàng bù yíyàng','yíyàng bu yíyàng').replace('yíyàng hē de','yí yàng hē de').replace('liǎng yàng chī','liǎng yàng chī')
    s=s.replace('? (zuìhòu yí jù','? (Zuìhòu yí jù')
    return s
def w(o,n):
    if isinstance(n,dict):
        for k in n:
            a=o.get(k) if isinstance(o,dict) else None
            if isinstance(n[k],str):
                if n[k]!=a and 'pinyin' in k:
                    x=fx(n[k]); 
                    if x!=n[k]: print(x[:200]); n[k]=x
            else:
                if 'pinyin' in k and isinstance(n[k],list):
                    for i,v in enumerate(n[k]):
                        if isinstance(v,str) and not(isinstance(a,list) and v in a): n[k][i]=fx(v)
                w(a,n[k])
    elif isinstance(n,list):
        for i,v in enumerate(n): w(o[i] if isinstance(o,list) and i<len(o) else None,v)
w(old,new); t=open(p).read(); l=t.split('\n')[1]; open(p,'w').write(json.dumps(new,ensure_ascii=False,indent=len(l)-len(l.lstrip()))+('\n' if t.endswith('\n') else ''))
