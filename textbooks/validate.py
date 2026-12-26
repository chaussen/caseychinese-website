#!/usr/bin/env python3
"""CFCS content validator: structure, budgets, character palette, progression, cross-refs."""
import json, re, sys, collections

BLOCK_ORDER = ["review","recite","characters_core","vocabulary","text","culture",
               "exercises","activity","speaking","i_can","take_home","extension"]
BUDGET = {1:{"core":7,"ext":3,"recognise":8,"text":[120,160],"reading":[60,80]},
          2:{"core":9,"ext":4,"recognise":8,"text":[180,240],"reading":[120,160]},
          3:{"core":11,"ext":5,"recognise":8,"text":[280,350],"reading":[200,260]},
          4:{"core":13,"ext":6,"recognise":8,"text":[400,500],"reading":[300,380]}}
HZ = re.compile(r'[\u4e00-\u9fff]')
PUNCT = re.compile(r'[\s，。！？、：；“”‘’（）《》—…·,.!?;:"\'()\[\]0-9A-Za-z]')

def hz(s): return len(HZ.findall(s))

def load(n):
    return json.load(open(f'content_b{n}.json'))

def unit_key(band, unit): return (band, unit)

def build_palette(ref, docs=None):
    W = ref['first_taught']['W']; R = ref['first_taught']['R']
    sc = ref['series_constants']; bands = ref['bands']
    # cumulative W/R by (band,unit)
    taught = {}  # (band,unit) -> set
    S = {}
    for u in ref['units']:
        S[(u['band'], u['unit'])] = set(u.get('s_support') or [])
    keys = sorted(S)
    # every character that appears in any glossed word, by first gloss unit
    glossed_at = {}
    if docs:
        for bn, doc in docs.items():
            band = doc['bands'][0]['band_number']
            for u in doc['bands'][0]['units']:
                un = u['unit_number']; k = (band, un)
                words = []
                for blk in u['blocks']:
                    t = blk['type']
                    if t == 'vocabulary':
                        words += [r['word'] for r in blk['rows']]
                    elif t == 'characters_core':
                        for c in blk['cards']:
                            words.append(c['character']); words += [x['word'] for x in c['compounds']]
                    elif t == 'extension':
                        for c in blk['cards']:
                            words.append(c['character']); words += [x['word'] for x in c['compounds']]
                    elif t == 'culture':
                        words += [x['zh'] for x in blk.get('terms') or []]
                        words += [x['zh'] for x in blk.get('glossed') or []]
                for w in words:
                    for ch in HZ.findall(w):
                        if ch not in glossed_at: glossed_at[ch] = k
    cum = set()
    for k in keys:
        b, un = k
        for ch, info in W.items():
            if (info['band'], info['unit']) <= k: cum.add(ch)
        for ch, info in R.items():
            if (info['band'], info['unit']) <= k: cum.add(ch)
        for ch, kk in glossed_at.items():
            if kk <= k: cum.add(ch)
        cum |= S[k]
        taught[k] = set(cum)
    # band instruction lexicon + assumed prior
    lex = {int(b): set(v.get('instruction_lexicon') or '') for b, v in bands.items()}
    prior = {int(b): set(v.get('assumed_prior_recognise') or '') for b, v in bands.items()}
    return taught, lex, prior

def check(ref, docs, verbose=True):
    errs = []; warns = []
    taught, lex, prior = build_palette(ref, docs)
    for bn, doc in docs.items():
        b = doc['bands'][0]; band = b['band_number']
        bud = BUDGET[band]
        units = b['units']
        if len(units) != 8: errs.append(f"B{band}: {len(units)} units")
        if [u['unit_number'] for u in units] != list(range(1,9)):
            errs.append(f"B{band}: unit numbers not 1..8")
        # contents consistency
        rows = {r['unit_number']: r for r in b['front_matter']['contents']['rows']}
        for u in units:
            un = u['unit_number']; k = (band, un)
            allowed = taught[k] | lex[band] | prior[band]
            types = [x['type'] for x in u['blocks']]
            if types != BLOCK_ORDER:
                errs.append(f"B{band}U{un}: block order {types}")
            # characters
            cc = next((x for x in u['blocks'] if x['type']=='characters_core'), None)
            ext = next((x for x in u['blocks'] if x['type']=='extension'), None)
            if cc:
                want_core = 10 if (band == 1 and un == 3) else bud['core']
                if len(cc['cards']) != want_core:
                    errs.append(f"B{band}U{un}: {len(cc['cards'])} core cards != {want_core}")
                if len(cc['recognise_row']) != bud['recognise']:
                    errs.append(f"B{band}U{un}: recognise_row {len(cc['recognise_row'])}")
                for c in cc['cards']:
                    if c['status'] != 'W': errs.append(f"B{band}U{un}: card {c['character']} status {c['status']}")
                    if not c.get('compounds') or not c.get('example_sentence'): errs.append(f"B{band}U{un}: card {c['character']} missing compounds/example")
                    if c.get('stroke_count') in (None,0): errs.append(f"B{band}U{un}: card {c['character']} stroke_count")
            if ext and len(ext['cards']) != bud['ext']:
                errs.append(f"B{band}U{un}: {len(ext['cards'])} ext cards != {bud['ext']}")
            # text budget
            tx = next((x for x in u['blocks'] if x['type']=='text'), None)
            if tx:
                body = ''.join(tx.get('paragraphs_zh') or [t['line_zh'] for t in tx.get('turns',[])])
                n = hz(body); lo,hi = bud['text']
                if not (lo-10 <= n <= hi+10): warns.append(f"B{band}U{un}: text hanzi {n} outside {lo}-{hi}")
                if tx['form']=='dialogue' and not tx.get('turns'): errs.append(f"B{band}U{un}: dialogue without turns")
                if tx['form']=='prose' and not tx.get('paragraphs_zh'): errs.append(f"B{band}U{un}: prose without paragraphs")
            if ext:
                r = ext['reading']; n = hz(''.join(r['paragraphs_zh'])); lo,hi = bud['reading']
                if not (lo-10 <= n <= hi+10): warns.append(f"B{band}U{un}: reading hanzi {n} outside {lo}-{hi}")
            # palette scan per field
            for blk in u['blocks']:
                t = blk['type']
                texts = []
                def walk(o, path='', key=''):
                    if isinstance(o, str): texts.append((path,key,o))
                    elif isinstance(o, dict):
                        for kk,vv in o.items(): walk(vv, f"{path}.{kk}", kk)
                    elif isinstance(o, list):
                        for i,vv in enumerate(o): walk(vv, f"{path}[{i}]", key)
                walk(blk, t)
                gloss = set()
                if t == 'culture':
                    for g in blk.get('glossed') or []:
                        gloss |= set(HZ.findall(g['zh']))
                # contexts that are S by construction (rubric/excerpt/gloss page furniture)
                if t == 'recite': continue
                for path, key, s in texts:
                    if not HZ.search(s): continue
                    if 'pinyin' in key.lower() or key in ('en','meaning_en','explain_en','prompt_en','task_en'):
                        continue
                    if t in ('characters_core','extension') and (path.count('etymology') or 'explain' in path):
                        continue
                    if t == 'culture' and key not in ('body_zh','terms','glossed'):
                        continue
                    bad = sorted(set(HZ.findall(s)) - allowed - gloss)
                    if bad:
                        errs.append(f"B{band}U{un} {path}: out-of-palette {''.join(bad)} :: {s[:60]}")
            # pinyin presence
            if tx and band >= 3:
                pass  # Bands 3-4 print pinyin only where needed; never full-text ruby
            elif tx:
                if tx['form']=='prose' and len(tx.get('paragraphs_pinyin') or []) != len(tx['paragraphs_zh']):
                    errs.append(f"B{band}U{un}: paragraphs_pinyin length mismatch")
                if tx['form']=='dialogue':
                    for i,tt in enumerate(tx['turns']):
                        if not tt.get('line_pinyin'): errs.append(f"B{band}U{un}: turn {i} missing pinyin")
            # recite
            rc = next(x for x in u['blocks'] if x['type']=='recite')
            if not rc['lines'] or any(not l.get('pinyin') for l in rc['lines']): errs.append(f"B{band}U{un}: recite lines/pinyin")
            if not rc.get('gloss_signed_off'): warns.append(f"B{band}U{un}: recite gloss not signed off")
            # exercises
            ex = next(x for x in u['blocks'] if x['type']=='exercises')
            kinds = collections.Counter(i['kind'] for i in ex['items'])
            if not (10 <= len(ex['items']) <= 16): warns.append(f"B{band}U{un}: {len(ex['items'])} exercise items")
            for i,it in enumerate(ex['items']):
                if it.get('answer') in (None,''): errs.append(f"B{band}U{un} ex[{i}] {it['kind']}: missing answer")
                if it['kind'] in ('choose','true_false','listen_point') and not it.get('options') and it['kind']!='true_false':
                    errs.append(f"B{band}U{un} ex[{i}] {it['kind']}: no options")
                if it['kind']=='match' and not it.get('pairs'): errs.append(f"B{band}U{un} ex[{i}] match: no pairs")
            # take_home
            th = next(x for x in u['blocks'] if x['type']=='take_home')
            tr = {t['stream']: t for t in th['tracks']}
            for s in ('listen_speak','read_write'):
                if s not in tr: errs.append(f"B{band}U{un}: take_home missing {s}")
                else:
                    if len(tr[s].get('days') or []) != 5: errs.append(f"B{band}U{un}: take_home {s} days != 5")
                    for d in tr[s].get('days') or []:
                        if not d.get('task_zh') or not d.get('task_en'): errs.append(f"B{band}U{un}: take_home {s} day {d.get('day')} missing text")
            # i_can
            ic = next(x for x in u['blocks'] if x['type']=='i_can')
            if len(ic['statements']) < 4: warns.append(f"B{band}U{un}: i_can {len(ic['statements'])} statements")
            # contents row
            r = rows.get(un)
            if r:
                if r['title_zh'] != u['title_zh']: errs.append(f"B{band}U{un}: contents title mismatch")
                if cc and r.get('core_characters') != [c['character'] for c in cc['cards']]:
                    errs.append(f"B{band}U{un}: contents core chars mismatch")
                if ext and r.get('extension_characters') != [c['character'] for c in ext['cards']]:
                    errs.append(f"B{band}U{un}: contents ext chars mismatch")
            elif not b['front_matter']['contents'].get('generated'):
                errs.append(f"B{band}U{un}: no contents row")
        # back matter core list
        bm = b['back_matter']['appendix'].get('core_characters') or []
        if bm:
            cards = [(c['character'], u['unit_number']) for u in units for c in next(x for x in u['blocks'] if x['type']=='characters_core')['cards']]
            got = [(r['character'], r['unit']) for r in bm]
            if got != cards: errs.append(f"B{band}: back_matter core_characters out of sync with cards")
    return errs, warns

if __name__ == '__main__':
    ref = json.load(open('CFCS_QA_Reference_Pack.json'))
    docs = {n: load(n) for n in (1,2,3,4)}
    errs, warns = check(ref, docs)
    print(f"ERRORS {len(errs)}  WARNINGS {len(warns)}")
    for e in errs[:80]: print("E", e)
    if len(errs)>80: print(f"... {len(errs)-80} more")
    for w in warns[:60]: print("W", w)
    json.dump({"errors":errs,"warnings":warns}, open('_validate_report.json','w'), ensure_ascii=False, indent=1)
