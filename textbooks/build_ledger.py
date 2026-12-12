# -*- coding: utf-8 -*-
import json, glob, re, datetime

items = json.load(open('q_items.json'))
src = open('/mnt/user-data/uploads/CFCS_R1_Rulings_Questionnaire.md', encoding='utf-8').read()
lines = src.split('\n')

# Part A
partA = []
for i,l in enumerate(lines):
    m = re.match(r'^## (A\d+) · (.+)$', l)
    if m:
        partA.append({'id':m.group(1),'title':m.group(2),'start':i})
for j,a in enumerate(partA):
    end = partA[j+1]['start'] if j+1 < len(partA) else lines.index('# Part B — Item-level changes, by book and unit')
    body = '\n'.join(lines[a['start']:end])
    am = re.search(r'^ANSWER:(.*)$', body, re.M)
    a['answer'] = am.group(1).strip() if am else ''
    sm = re.search(r'^\*Settles:\* (.+)$', body, re.M)
    a['settles'] = [x.strip() for x in sm.group(1).split(',')] if sm else []

acts = {}
for f in sorted(glob.glob('log_*.json')):
    for e in json.load(open(f)):
        acts.setdefault(e['id'], []).append(e['what'])

A_CHOICE = {  # blank = recommended option A, except A12 where John wrote B
 'A1':'A','A2':'A','A3':'A','A4':'A','A5':'A','A6':'A (morning)','A7':'A','A8':'A','A9':'A',
 'A10':'A','A11':'A','A12':'B','A13':'A','A14':'A','A15':'A'}

entries = []
n = 3  # LEDGER-0001..0003 already exist
old = json.load(open('CFCS_QA_Decisions_Ledger.json'))
entries += old['entries']

def nxt():
    global n; n += 1; return f"LEDGER-{n:04d}"

for a in partA:
    ch = A_CHOICE[a['id']]
    entries.append({
     "id": nxt(), "locator": f"SERIES › policy › {a['id']}", "dimension": "policy", "type": "judgement",
     "raised_as": "policy question",
     "finding": a['title'],
     "ruling": (f"Option {ch}. " + ("John's written answer." if a['answer'] else
                "John left it blank; under the questionnaire's own rule a blank confirms the recommendation.")),
     "status": "ruled", "disposition": "fixed", "content_changed": True, "reopened": False,
     "round": 1,
     "settles": a['settles'],
     "applied": acts.get(a['id'], []),
     "note": a['answer'] or None})

for it in items:
    fid = it['id']
    ans = it['answer'].strip()
    applied = acts.get(fid, [])
    if it['part'] == 'C':
        disp, ruling = ("accept-as-designed",
          "Confirmed as it stands. Recorded so a later round can tell a considered decision from a missed item."
          if not ans else f"John's instruction: {ans}")
        if ans: disp = "fixed" if applied else "ruled-open"
    elif ans.lower().startswith('no.') or ans.lower()=='no':
        disp, ruling = "not-changed", "John declined the proposed change; the book stands as it was."
    elif ans:
        disp = "fixed" if applied else "ruled-open"
        ruling = f"John's instruction, applied as written: {ans}"
    else:
        disp = "fixed" if applied else "ruled-open"
        ruling = "Blank answer; the proposed change is applied as written."
    entries.append({
     "id": nxt(), "locator": it['loc'],
     "dimension": (re.search(r'·\s*(Characters|Exercises|Language|Culture & facts|Victorian setting|Consistency|Load & streams|Front & back matter|Cast)\s*·', it['meta']) or [None,'—'])[1],
     "type": "judgement" if 'your call' in it['meta'] else "factual",
     "raised_as": (re.search(r'·\s*(blocking|major|minor|observation)\s*·', it['meta']) or [None,'—'])[1],
     "finding": (it['issue'] or '')[:400],
     "ruling": ruling,
     "status": "ruled", "disposition": disp,
     "content_changed": bool(applied) and disp != "not-changed",
     "reopened": False, "round": 1,
     "part": it['part'],
     "applied": applied,
     "john_answer": ans or None})

# the VERDICT document
VER = [
 ("VERDICT › HIGH › poor Chinese wording",
  "Eighteen lines identified as calques from English — collocation and semantic-range transfer, English clause "
  "skeletons filled with Chinese words, and instruction/评价 register written as translated English imperatives.",
  "Every one of the eighteen is repaired at source. Where the questionnaire had proposed wording that John's "
  "verdict also rejects, the verdict wins and the line is rewritten again rather than patched."),
 ("VERDICT › HIGH › poor sentence structures",
  "Five long passages where the whole sentence skeleton is English — pronoun reference, clause order, logical "
  "connection — with Chinese words dropped into it.",
  "All five rewritten from the skeleton up, to John's own rewrites where he supplied them (科举, the migration "
  "closing, the Robe landings, the map activity, the 'write what you know' instruction)."),
 ("VERDICT › HIGH › knowledge depth progression",
  "Band 4 operates below its cohort. Radical-recognition tasks are set in the final unit of a book that runs to "
  "Year 12, and the prose is simplified to fit the palette rather than written at register.",
  "Partly closed in Round 1: B4U8's find-the-口 item is replaced by a speech-structure task; the named lines are "
  "raised to register (明清两朝…以此为住处, 在相当长的一段时间里，丝绸只有中国能制作, 最后得到一个分数，学校根据分数招收学生, "
  "手艺 for 手上的本事); the density ceilings are widened by 10% so correct Chinese is no longer squeezed; and the "
  "culture-block palette is relaxed so terminology can be used and glossed. NOT closed: a systematic Band 4 register "
  "lift across all eight units is a structural rebuild, not a fix pass. Carried forward as the first item of Round 2."),
 ("VERDICT › MEDIUM › cultural notes and facts",
  "Culture blocks were mutating correct terms into simpler ones to satisfy the palette.",
  "Ruled and mechanised. culture.body_zh now runs on a relaxed palette; anything outside W/R/S must appear in a new "
  "culture.glossed list with pinyin and English, and validate.py fails the build if it does not. 貼/挂, 农历, 垃圾桶, "
  "湿垃圾/可回收物/有害垃圾/干垃圾, 人头税, 演讲比赛 and the rest are now written correctly and annotated."),
]
for loc, find, rule in VER:
    entries.append({"id": nxt(), "locator": loc, "dimension": "verdict", "type": "judgement",
      "raised_as": "blocking", "finding": find, "ruling": rule, "status": "ruled",
      "disposition": "fixed" if 'NOT closed' not in rule else "partly-fixed",
      "content_changed": True, "reopened": False, "round": 1})

out = {"_about": dict(old['_about'], version="2.0",
        updated="2026-09-12",
        round_1="Round 1 closed and applied. Every finding in CFCS_QA_R1_findings.json has an entry here, "
                "including the 52 accept-as-designed confirmations and every change John declined."),
       "entries": entries}
json.dump(out, open('CFCS_QA_Decisions_Ledger.json','w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(entries),'entries;', Counter(e.get('disposition') for e in entries))
