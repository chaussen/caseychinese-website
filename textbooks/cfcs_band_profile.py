#!/usr/bin/env python3
"""CFCS band profile: READ-ONLY counting script. Counts and locates; never judges.

Usage:
  python3 cfcs_band_profile.py tables        # exercise kind x book x unit, text metrics, markdown
  python3 cfcs_band_profile.py blind         # all 32 texts with `form` and all labels stripped (for blind classification)
  python3 cfcs_band_profile.py patterns     # first appearance and per-book counts of listed strings (count/locate only)
  python3 cfcs_band_profile.py forms         # declared form per text (run AFTER blind classification)
  python3 cfcs_band_profile.py dump B U      # one text, unstripped, with pinyin
"""
import json, re, sys, collections, pathlib
HERE = pathlib.Path(__file__).parent
HAN = re.compile(r'[\u4e00-\u9fff]')
SENT_END = re.compile(r'(?<=[。！？!?])')
# Counting convention only (not a quality judgement): what the learner has to produce.
RESPONSE = {
    'listen_point':'receptive','listen_answer':'receptive','listening':'receptive',
    'match':'receptive','choose':'receptive','true_false':'receptive','find_radical':'receptive',
    'read_answer':'receptive','reorder':'controlled','fill_blank':'controlled',
    'translate':'controlled','draw_label':'controlled',
    'ask_answer':'open','speak':'open','write_sentence':'open','write_paragraph':'open',
}
BAND = {1:'F-2',2:'3-5',3:'6-8',4:'9-10'}

def load(b): return json.load(open(HERE/f'content_b{b}.json'))
def units(b):
    for u in load(b)['bands'][0]['units']: yield u
def block(u, t): return next((x for x in u['blocks'] if x['type']==t), None)
def han(s): return len(HAN.findall(s))
def sentences(s): return [x for x in SENT_END.split(s) if han(x)]

def text_units(t):
    """return list of (speaker|None, zh string) utterance units for a text block (or reading payload)"""
    if 'turns' in t:
        return [(x.get('speaker_zh'), x['line_zh']) for x in t['turns']]
    return [(None,p) for p in t['paragraphs_zh']]

def text_metrics(t):
    us = text_units(t)
    ss = [s for _,z in us for s in sentences(z)]
    n = han(''.join(z for _,z in us))
    return dict(han=n, sents=len(ss), mean_sent=round(n/len(ss),1) if ss else 0,
                max_sent=max((han(s) for s in ss), default=0), units=len(us),
                speakers=len({s for s,_ in us if s}))

def tables():
    out=[]
    out.append('## A. Exercise kind x unit (count per unit)\n')
    kinds_all=collections.Counter()
    per={}
    for b in range(1,5):
        for u in units(b):
            ex = block(u,'exercises')['items']
            c=collections.Counter(i['kind'] for i in ex); per[(b,u['unit_number'])]=(c,ex); kinds_all.update(c)
    kinds=sorted(kinds_all, key=lambda k:-kinds_all[k])
    out.append('| Book | Band | Unit | items | '+' | '.join(kinds)+' |')
    out.append('|'+'---|'*(4+len(kinds)))
    for (b,un),(c,ex) in per.items():
        out.append(f'| B{b} | {BAND[b]} | U{un} | {len(ex)} | '+' | '.join(str(c.get(k,'')) or '.' for k in kinds)+' |')
    out.append('\n## B. Exercise response type by book (counting convention in script header: receptive / controlled / open)\n')
    out.append('| Book | Band | items | receptive | controlled | open | open share | unmapped kinds |')
    out.append('|---|---|---|---|---|---|---|---|')
    for b in range(1,5):
        r=collections.Counter(); un=set(); tot=0
        for (bb,_),(c,ex) in per.items():
            if bb!=b: continue
            for i in ex:
                tot+=1
                if i['kind'] in RESPONSE: r[RESPONSE[i['kind']]]+=1
                else: un.add(i['kind'])
        out.append(f"| B{b} | {BAND[b]} | {tot} | {r['receptive']} | {r['controlled']} | {r['open']} | {r['open']/tot:.0%} | {','.join(sorted(un)) or '-'} |")
    out.append('\n## C. Exercise kinds by book (totals)\n')
    out.append('| Kind | '+' | '.join(f'B{b}' for b in range(1,5))+' |'); out.append('|---|---|---|---|---|')
    for k in kinds:
        out.append(f'| {k} | '+' | '.join(str(sum(c.get(k,0) for (bb,_),(c,_) in per.items() if bb==b)) for b in range(1,5))+' |')
    out.append('\n## D. Text metrics (课文: the unit `text` block)\n')
    out.append('| Book | Unit | declared form | 汉字 | sentences | mean 汉字/sentence | longest sentence | utterance units | speakers |')
    out.append('|---|---|---|---|---|---|---|---|---|')
    agg=collections.defaultdict(list)
    for b in range(1,5):
        for u in units(b):
            t=block(u,'text'); m=text_metrics(t); agg[b].append(m)
            out.append(f"| B{b} | U{u['unit_number']} | {t['form']} | {m['han']} | {m['sents']} | {m['mean_sent']} | {m['max_sent']} | {m['units']} | {m['speakers'] or '-'} |")
    out.append('\n### Per-book summary (text)\n')
    out.append('| Book | Band | min 汉字 | mean 汉字 | max 汉字 | mean sentence | max sentence | dialogue | prose |'); out.append('|---|---|---|---|---|---|---|---|---|')
    for b in range(1,5):
        ms=agg[b]; forms=collections.Counter(block(u,'text')['form'] for u in units(b))
        out.append(f"| B{b} | {BAND[b]} | {min(m['han'] for m in ms)} | {sum(m['han'] for m in ms)/8:.0f} | {max(m['han'] for m in ms)} | {sum(m['mean_sent'] for m in ms)/8:.1f} | {max(m['max_sent'] for m in ms)} | {forms['dialogue']} | {forms['prose']} |")
    out.append('\n## E. 拓展阅读 (extension.reading) metrics, same method\n')
    out.append('| Book | Unit | 汉字 | sentences | mean 汉字/sentence | longest |'); out.append('|---|---|---|---|---|---|')
    for b in range(1,5):
        for u in units(b):
            e=block(u,'extension')['reading']
            try: m=text_metrics(e)
            except Exception as ex: out.append(f'| B{b} | U{u["unit_number"]} | ERR {ex} |'); continue
            out.append(f"| B{b} | U{u['unit_number']} | {m['han']} | {m['sents']} | {m['mean_sent']} | {m['max_sent']} |")
    out.append('\n## F. Other production-bearing blocks (count only)\n')
    out.append('| Book | activities | with say_model | speaking models | writing_task scaffold lines (sum) | take_home read_write days | take_home listen_speak days |'); out.append('|---|---|---|---|---|---|---|')
    for b in range(1,5):
        a=sm=sp=ws=0; rw=ls=0
        for u in units(b):
            for tr in block(u,'take_home')['tracks']:
                if tr['stream']=='read_write': rw+=len(tr['days'])
                else: ls+=len(tr['days'])
            act=block(u,'activity'); a+=1; sm+= bool(act.get('say_model'))
            sp+= bool(block(u,'speaking').get('model'))
            ws+= len(block(u,'extension')['writing_task'].get('scaffold_zh',[]))
        out.append(f'| B{b} | {a} | {sm} | {sp} | {ws} | {rw} | {ls} |')
    return '\n'.join(out)

PATTERNS = ['吗','呢','了','过','着','得','把','被','比','更','最','因为','所以','可是','但是','如果','就','才','都','还','也','先','再','然后','以后','以前','的时候','一边','越','只要','虽然','不但','既','是……的','一点儿','一下','要','会','能','可以','应该','不一定','对……','为什么','怎么','什么','谁']
def patterns():
    """Count and locate only. First text (in series order) containing each string, and per-book counts. A string hit is not proof of a grammar point."""
    rows=[]; n=0; texts=[]
    for b in range(1,5):
        for u in units(b):
            n+=1; t=block(u,'text'); texts.append((n,b,u['unit_number'],''.join(z for _,z in text_units(t))))
    out=['| pattern/string | first text | B1 | B2 | B3 | B4 |','|---|---|---|---|---|---|']
    for pat in PATTERNS:
        if '……' in pat: continue
        hits=[(n,b,u) for n,b,u,z in texts if pat in z]
        per=[sum(z.count(pat) for n,bb,u,z in texts if bb==b) for b in range(1,5)]
        first=f'T{hits[0][0]:02d} B{hits[0][1]}U{hits[0][2]}' if hits else '-'
        out.append(f'| {pat} | {first} | '+' | '.join(map(str,per))+' |')
    print('\n'.join(out))

def blind():
    n=0
    for b in range(1,5):
        for u in units(b):
            n+=1; t=block(u,'text')
            print(f'\n===== TEXT {n:02d} (id T{n:02d}) =====')
            for us,z in text_units(t):
                print((f'{us}：' if us else '')+z)
def forms():
    n=0
    for b in range(1,5):
        for u in units(b):
            n+=1; t=block(u,'text')
            print(f"T{n:02d} B{b}U{u['unit_number']} form={t['form']} title={t.get('title_zh')} setting={t.get('setting')}")
def dump(b,un):
    u=[x for x in units(b) if x['unit_number']==un][0]; print(json.dumps(block(u,'text'),ensure_ascii=False,indent=1))
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else 'tables'
    if a=='tables': print(tables())
    elif a=='blind': blind()
    elif a=='forms': forms()
    elif a=='patterns': patterns()
    elif a=='dump': dump(int(sys.argv[2]),int(sys.argv[3]))
