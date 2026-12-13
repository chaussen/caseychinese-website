#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R5 structural metrics: progression, load, pacing, template consistency."""
import json, re, statistics, collections
from r5lib import *

CN = {"零":0,"一":1,"二":2,"两":2,"三":3,"四":4,"五":5,"六":6,"七":7,"八":8,"九":9,"十":10,
      "十一":11,"十二":12,"十三":13,"十四":14,"十五":15,"十六":16,"十七":17,"十八":18,"十九":19,
      "二十":20,"二十四":24,"三十":30,"四十":40,"五十":50,"五十六":56,"六十":60,"六十四":64,
      "七十":70,"八十":80,"九十":90,"一百":100}

def cn_num(s):
    if s in CN: return CN[s]
    m = re.fullmatch(r"([一二三四五六七八九])?十([一二三四五六七八九])?", s)
    if m:
        return (CN.get(m.group(1) or "一",1))*10 + CN.get(m.group(2) or "",0)
    return None

def num_claims(txt):
    """Find number+classifier claims in Chinese text, e.g. 七個字/十六个字."""
    out = []
    for m in re.finditer(r"([零一二两三四五六七八九十百]+)\s*个\s*(字|词|词语|句子|地方|人|朋友|问题)", txt or ""):
        n = cn_num(m.group(1))
        if n is not None: out.append((n, m.group(2), m.group(0)))
    return out

def sent_stats(lines):
    sents = []
    for s in lines: sents += sentences(s)
    hs = [hz(s) for s in sents if hz(s)>0]
    if not hs: return {"sents":0,"avg_sent":0,"max_sent":0,"sent_hanzi":0}
    return {"sents":len(hs),"avg_sent":round(sum(hs)/len(hs),1),"max_sent":max(hs),"sent_hanzi":sum(hs)}

def pinyin_ok_lines(lines):
    if not lines: return 0.0
    return round(sum(1 for x in lines if (x.get("pinyin") or "").strip())/len(lines),2)

ref = json.load(open("CFCS_QA_Reference_Pack.json"))
W = ref["first_taught"]["W"]; R = ref["first_taught"]["R"]
order = [(b,u) for b in range(1,5) for u in range(1,9)]

# cumulative taught by (b,u)
def taught_at(b,u):
    cum = set()
    for ch,info in W.items():
        if (info["band"],info["unit"]) <= (b,u): cum.add(ch)
    for ch,info in R.items():
        if (info["band"],info["unit"]) <= (b,u): cum.add(ch)
    return cum

instr = {}
for b in range(1,5):
    d = load(b)
    instr[b] = set(han_chars(d["s_tier_policy"].get("instruction_lexicon","")))

seen_words = {}
rows = []
core_seen = {}
vocab_all = []
for b, d, u in all_units():
    B = blocks(u); U = u["unit_number"]
    core = [c["character"] for c in B["characters_core"]["cards"]]
    ext = [c["character"] for c in B["extension"]["cards"]]
    rec = B["characters_core"].get("recognise_row", [])
    strokes = {c["character"]: c["stroke_count"] for c in B["characters_core"]["cards"]}
    extstrokes = {c["character"]: c["stroke_count"] for c in B["extension"]["cards"]}
    vocab = B["vocabulary"]["rows"]
    new_words = []
    for r in vocab:
        w = r["word"]
        if w not in seen_words:
            seen_words[w] = (b,U); new_words.append(w)
    vocab_all += [(b,U,r) for r in vocab]
    tl = [x[1] for x in text_lines(B["text"])]
    rl = B["extension"]["reading"].get("paragraphs_zh", [])
    tstat = sent_stats(tl); rstat = sent_stats(rl)
    s_support = set(han_chars(u.get("s_support",""))) if isinstance(u.get("s_support"),str) else set(u.get("s_support") or [])
    S = set()
    for r in vocab: S |= set(han_chars(r["word"]))
    for t in B["culture"].get("terms",[]) or []: S |= set(han_chars(t.get("zh","")))
    S |= set(han_chars(B["recite"].get("title_zh",""))) | set(han_chars(B["recite"].get("author","")))
    S |= s_support | instr[b]
    taught = taught_at(b,U)
    strict = list(strict_texts(u))
    occ = [ch for _,x in strict for ch in han_chars(x)]
    s_tokens = sum(1 for ch in occ if ch in S and ch not in taught)
    oop = sorted(set(ch for ch in occ if ch not in taught and ch not in S))
    # core usage inside own unit strict contexts
    joined = "".join(x for _,x in strict)
    core_used = {c: joined.count(c) for c in core}
    # exercises
    items = B["exercises"]["items"]
    kinds = [it["kind"] for it in items]
    prompt_hz = sum(hz(it.get("prompt_zh","")) for it in items)
    opts = [len(it.get("options") or []) for it in items if it.get("options")]
    # take home
    tasks = [(tr["stream"], day["day"], day.get("task_zh","")) for tr in B["take_home"]["tracks"] for day in tr["days"]]
    task_hz = sum(hz(t[2]) for t in tasks)
    day4 = [t[2] for t in tasks if t[1]==4]
    # i_can
    ic = B["i_can"]["statements"]
    # writing task
    wt = B["extension"].get("writing_task",{})
    rows.append({
        "id": uid(b,u), "band": b, "unit": U, "title_zh": u["title_zh"], "title_en": u.get("title_en"),
        "anchor": B["characters_core"].get("anchor"),
        "core": core, "core_n": len(core), "core_strokes": sum(strokes.get(c,0) for c in core),
        "ext": ext, "ext_n": len(ext), "ext_strokes": sum(extstrokes.get(c,0) for c in ext),
        "recognise": rec, "recognise_n": len(rec),
        "vocab_rows": len(vocab), "must_know_n": len(B["vocabulary"].get("must_know",[])),
        "new_words": new_words, "new_word_n": len(new_words),
        "vocab_word_hz": sum(hz(r["word"]) for r in vocab),
        "text_form": B["text"].get("form"), "text_hanzi": sum(hz(x) for x in tl),
        "text_sents": tstat["sents"], "text_avg_sent": tstat["avg_sent"], "text_max_sent": tstat["max_sent"],
        "text_units": len(tl), "text_pinyin": bool(B["text"].get("paragraphs_pinyin")) or B["text"].get("form")=="dialogue",
        "reading_hanzi": sum(hz(x) for x in rl), "reading_sents": rstat["sents"], "reading_avg_sent": rstat["avg_sent"],
        "reading_pinyin": bool(B["extension"]["reading"].get("paragraphs_pinyin")),
        "culture_hanzi": hz(B["culture"].get("body_zh","")), "culture_terms": len(B["culture"].get("terms",[]) or []),
        "ex_n": len(items), "ex_kinds": kinds, "ex_prompt_hz": prompt_hz, "ex_opt_avg": round(sum(opts)/len(opts),1) if opts else 0,
        "ex_optional": sum(1 for it in items if it.get("optional")),
        "home_tasks": len(tasks), "home_task_hz": task_hz, "home_streams": sorted(set(t[0] for t in tasks)),
        "home_day4_extension": all(("拓展" in x or "阅读" in x or "读" in x) for x in day4),
        "recite_kind": B["recite"].get("kind"), "recite_lines": len(B["recite"].get("lines",[])),
        "recite_hanzi": sum(hz(x["zh"]) for x in B["recite"].get("lines",[])),
        "recite_pinyin": pinyin_ok_lines(B["recite"].get("lines",[])),
        "recite_title": B["recite"].get("title_zh"), "recite_author": B["recite"].get("author"), "recite_dynasty": B["recite"].get("dynasty"),
        "speaking_hanzi": hz(B["speaking"]["model"].get("zh","")),
        "activity_steps": len(B["activity"].get("steps",[])), "activity_model_hanzi": hz(B["activity"]["say_model"].get("zh","")),
        "i_can_n": len(ic), "i_can_claims": [c for s in ic for c in num_claims(s.get("zh",""))],
        "writing_task_hz": hz(wt.get("zh","")), "scaffold_n": len(wt.get("scaffold_zh",[]) or []),
        "s_support_n": len(s_support), "s_density": round(100*s_tokens/len(occ),1) if occ else 0,
        "out_of_palette": oop, "oop_n": len(oop),
        "review_read_n": len(B["review"].get("read_chars",[])),
        "core_used_min": min(core_used.values()) if core_used else 0,
        "core_unused": [c for c,n in core_used.items() if n==0],
        "core_seen_before": [c for c in core if c in core_seen],
    })
    for c in core: core_seen.setdefault(c, (b,U))

# series-level
for r in rows:
    r["cum_core"] = sum(x["core_n"] for x in rows if (x["band"],x["unit"]) <= (r["band"],r["unit"]))
    r["cum_ext"] = sum(x["ext_n"] for x in rows if (x["band"],x["unit"]) <= (r["band"],r["unit"]))
    r["cum_rec"] = sum(x["recognise_n"] for x in rows if (x["band"],x["unit"]) <= (r["band"],r["unit"]))
    r["cum_new_words"] = sum(x["new_word_n"] for x in rows if (x["band"],x["unit"]) <= (r["band"],r["unit"]))

json.dump({"units":rows,"vocab":[{"b":b,"u":u,"word":x["word"],"tier":x.get("tier"),"pinyin":x.get("pinyin")} for b,u,x in vocab_all]}, open("_r5_metrics.json","w"), ensure_ascii=False, indent=1)

# print summary tables
print(f"{'unit':6} {'core':>4} {'ext':>3} {'rec':>3} {'vocab':>5} {'new':>3} {'text':>4} {'sent':>4} {'avg':>4} {'read':>4} {'ex':>2} {'home':>4} {'strokes':>7} {'S%':>4} {'oop':>3}")
for r in rows:
    print(f"{r['id']:6} {r['core_n']:4} {r['ext_n']:3} {r['recognise_n']:3} {r['vocab_rows']:5} {r['new_word_n']:3} {r['text_hanzi']:4} {r['text_sents']:4} {r['text_avg_sent']:4} {r['reading_hanzi']:4} {r['ex_n']:2} {r['home_tasks']:4} {r['core_strokes']:7} {r['s_density']:4} {r['oop_n']:3}")

print("\nBAND MEDIANS")
for b in range(1,5):
    rs=[r for r in rows if r["band"]==b]
    def med(k): return statistics.median([r[k] for r in rs])
    print(f"B{b}: core {med('core_n')} ext {med('ext_n')} text {med('text_hanzi')} sent {med('text_avg_sent')} read {med('reading_hanzi')} vocab {med('vocab_rows')} new {med('new_word_n')} strokes {med('core_strokes')} homeHz {med('home_task_hz')} S% {med('s_density')}")
