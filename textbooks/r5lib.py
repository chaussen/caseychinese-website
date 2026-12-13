#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""R5 shared helpers: load books, extract strict text, dump units for review."""
import json, re, os
HAN = re.compile(r"[\u4e00-\u9fff]")

def hz(s):
    return len(HAN.findall(s or ""))

def han_chars(s):
    return HAN.findall(s or "")

def load(b):
    return json.load(open(f"content_b{b}.json"))

def band(d):
    return d["bands"][0]

def units(d):
    return band(d)["units"]

def blocks(u):
    return {x["type"]: x for x in u["blocks"]}

def text_lines(t):
    """Return list of (speaker_or_None, line_zh) for a text block."""
    if t.get("form") == "dialogue":
        return [(x.get("speaker_zh"), x.get("line_zh", "")) for x in t.get("turns", [])]
    return [(None, p) for p in t.get("paragraphs_zh", [])]

def sentences(s):
    parts = re.split(r"(?<=[。！？…])", s or "")
    return [p.strip() for p in parts if hz(p) >= 1]

def exercise_texts(it):
    out = []
    for k in ("prompt_zh","stem_zh","questions_zh","options","answer","script_zh","pairs"):
        v = it.get(k)
        if isinstance(v, str): out.append(v)
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, str): out.append(x)
                elif isinstance(x, dict): out += [str(y) for y in x.values() if isinstance(y,str)]
    return out

def strict_texts(u):
    """Yield (context, text) for strict-context scanning."""
    B = blocks(u)
    t = B["text"]
    for sp, line in text_lines(t):
        yield ("text", line)
    for p in B["extension"]["reading"].get("paragraphs_zh", []):
        yield ("reading", p)
    yield ("culture", B["culture"].get("body_zh",""))
    for it in B["exercises"]["items"]:
        for x in exercise_texts(it):
            yield (f"ex{it["n"]}", x)
    for key, mk in (("speaking","model"),("activity","say_model")):
        if mk in B.get(key, {}):
            yield (key, B[key][mk].get("zh",""))
    for tr in B["take_home"]["tracks"]:
        for day in tr["days"]:
            yield (f"home_{tr["stream"]}_{day["day"]}", day.get("task_zh",""))
    for line in B["i_can"]["statements"]:
        yield ("i_can", line.get("zh",""))

def all_units():
    for b in range(1,5):
        d = load(b)
        for u in units(d):
            yield b, d, u

def uid(b,u):
    return f"B{b}U{u["unit_number"]}"

if __name__ == "__main__":
    os.makedirs("_r5_units", exist_ok=True)
    for b, d, u in all_units():
        print(uid(b,u), sum(hz(x) for _,x in strict_texts(u)))
