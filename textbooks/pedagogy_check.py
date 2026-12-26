#!/usr/bin/env python3
"""Pedagogy check: count and locate only (Oracle Part II). Added 2026-12-19, run 2.

This script supports the pedagogy reviewer (CFCS_Pedagogy_Reviewer.md). It never
judges. Every line it prints is a place for the reviewer to read; the reviewer's
verdict, not this script, decides whether it is a defect.

What it locates (the codes match the reviewer contract and Oracle D11, D13, D14):

  D14-A  the first unit of the series carries a review block, or words that
         assume earlier learning (学过, 复习, 还记得, 上一课 ...)
  D14-B  a review say_prompt uses a character this unit introduces (core, extension
         or recognise) that has not appeared in an earlier unit's 课文 or cards
  D14-C  a review find_task that does not point at the previous unit (上一课)
  D11-A  a dialogue where one speaker has two turns in a row
  D11-B  a text that talks to the reader (你/你们/你呢/请你/说一说 ...) outside
         quoted speech, in a text type whose convention does not address a
         reader (everything except presentation, letter, speech, article)
  D11-C  a diary or letter that opens like a conversation (你好！我叫…)
  D11-D  a `setting` that asks a question instead of describing the scene
  D11-E  a `text_type` outside the band's list in CFCS_Pedagogy_Reviewer.md §3
  D2-Q   a copy task (抄一抄) quotes a sentence that is not in its own 课文
  M10    a must-know word that is never read or practised in its unit (not in
         the 课文, the 拓展阅读 or any exercise), John's observation M10
  D13-T  a grammar pattern in a student-facing text before the band (or, in
         Book 1, the unit) where grammar_sequence.json first allows it

Student-facing text means: 课文 lines and setting, after_tasks, review
say_prompts, speaking model, activity say_model and the 拓展阅读 paragraphs.
Instructions (prompt_zh, take-home tasks) carry pinyin and English and are
outside D13 by design (S_Tier_Policy.md).

    python3 pedagogy_check.py            # all four books
    python3 pedagogy_check.py --strict   # exit 1 if anything is located
"""
import json
import os
import re
import sys
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
HAN = re.compile(r'[\u4e00-\u9fff]')
QUOTE = re.compile(r'[“"「][^”"」]*[”"」]')
BACKREF = re.compile(r'复习|学过|还记得|上一课|上一次学|以前学的|前面学的|已经会|会说的中文|会说什么中文')
READER = re.compile(r'你|您|请你|说一说|画一画|写一写')
READER_TYPES_OK = {'letter', 'speech', 'article', 'presentation'}

# Pedagogy reviewer contract §3 (VCAA-derived text types by band). Keep in step.
BAND_TYPES = {
    1: {'dialogue', 'presentation', 'description', 'narrative', 'diary', 'note', 'label'},
    2: {'dialogue', 'presentation', 'description', 'narrative', 'diary', 'note', 'message', 'invitation', 'plan'},
    3: {'dialogue', 'narrative', 'letter', 'email', 'report', 'instructions', 'essay', 'description', 'diary'},
    4: {'dialogue', 'letter', 'email', 'speech', 'article', 'interview', 'report', 'essay', 'narrative'},
}


def load(b):
    with open(os.path.join(BASE, f'content_b{b}.json')) as f:
        return json.load(f)


def blocks(u):
    return {x['type']: x for x in u['blocks']}


def text_lines(t):
    if 'turns' in t:
        return [(f"turns[{i}] {x['speaker_zh']}", x['line_zh']) for i, x in enumerate(t['turns'])]
    return [(f'paragraphs_zh[{i}]', p) for i, p in enumerate(t.get('paragraphs_zh') or [])]


def student_strings(u):
    bb = blocks(u)
    out = []
    t = bb['text']
    out += [(f'text.{k}', s) for k, s in text_lines(t)]
    if t.get('setting'):
        out.append(('text.setting', t['setting'].get('zh', '')))
    out += [(f'text.after_tasks[{i}]', a['zh']) for i, a in enumerate(t.get('after_tasks') or [])]
    if 'review' in bb:
        out += [(f'review.say_prompts[{i}]', p['zh']) for i, p in enumerate(bb['review'].get('say_prompts') or [])]
    if bb.get('speaking', {}).get('model'):
        out.append(('speaking.model', bb['speaking']['model']['zh']))
    if bb.get('activity', {}).get('say_model'):
        out.append(('activity.say_model', bb['activity']['say_model']['zh']))
    rd = bb.get('extension', {}).get('reading') or {}
    out += [(f'extension.reading.paragraphs_zh[{i}]', p) for i, p in enumerate(rd.get('paragraphs_zh') or [])]
    return out


def pattern_hits(s, p):
    if p.get('regex'):
        return re.search(p['regex'], s) is not None
    if not all(m in s for m in p['match']):
        return False
    if p.get('min_count') and s.count(p['match'][0]) < p['min_count']:
        return False
    return True


# === Layer 4 Post-UAT Automated Checks (added 2026-12-26) ===

def _iter_strings(obj, path=""):
    """Yield (json_path, string_value) recursively."""
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _iter_strings(v, f"{path}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _iter_strings(v, f"{path}.{k}" if path else k)


# Approved non-Chinese tokens allowed in *_zh / *.zh fields
ALLOWED_LATIN_ZH = {
    "pinyin", "hanzi", "english", "chinese", "hello", "goodbye",
    "mr", "ms", "mrs", "cfcs", "vcaa", "pdf", "app", "url",
}

# Patterns that legitimately contain "，也" as an explicit taught grammar frame
ALLOWED_YE_FRAMES = re.compile(
    r"(不.{1,4}[，,]\s*也不|没有.{1,4}[，,]\s*也没有|会.{1,6}[，,]\s*也会|有.{1,6}[，,]\s*也有)"
)

# Cultural topic keywords to detect cross-unit duplication inside a single book
CULTURE_TOPIC_KEYWORDS = {
    "zodiac": ("十二生肖", "十二个生肖", "生肖", "属什么"),
    "spring_festival": ("春联", "压岁钱", "年夜饭", "元宵节"),
    "solar_terms": ("二十四节气", "立春", "立冬"),
    "mid_autumn": ("中秋节", "月饼", "嫦娥"),
    "dragon_boat": ("端午节", "粽子", "屈原", "赛龙舟"),
}


def check_post_uat_language_and_design(book_data, book_label="BOOK"):
    """Post-UAT locate-only checks: 也 calques, Latin in zh, 描红 UI, distant follows, 写一句+blank."""
    errors = []
    warnings = []
    units = book_data.get("bands", [{}])[0].get("units", [])

    for u in units:
        unum = u.get("unit_number", "?")
        for bi, b in enumerate(u.get("blocks", [])):
            bt = b.get("type", "UNKNOWN")
            prefix = f"{book_label} U{unum}.{bt}[{bi}]"

            for path, s in _iter_strings(b, prefix):
                is_zh = path.endswith("_zh") or path.endswith(".zh")
                if re.search(r"很多.{0,12}[，,]\s*也很多", s):
                    errors.append(f"[LANG-YE-HENDUO] {path}: {s[:80]}")
                if is_zh and not ALLOWED_YE_FRAMES.search(s):
                    ye_cnt = len(re.findall(r"[，,]\s*也", s))
                    if ye_cnt >= 2:
                        errors.append(f"[LANG-YE-DENSE:{ye_cnt}] {path}: {s[:80]}")
                    elif ye_cnt == 1 and len(s) < 28:
                        warnings.append(f"[LANG-YE-CHECK] {path}: {s[:80]}")
                if re.search(r"\bCiao\b", s, re.IGNORECASE):
                    errors.append(f"[LANG-BANNED-CIAO] {path}: {s[:80]}")
                elif is_zh:
                    latin = [
                        w for w in re.findall(r"\b[A-Za-z]{3,}\b", s)
                        if w.lower() not in ALLOWED_LATIN_ZH
                    ]
                    if latin:
                        warnings.append(f"[LANG-LATIN-IN-ZH:{','.join(latin)}] {path}: {s[:80]}")
                if is_zh and "写一句" in s and re.search(r"_{2,}|＿＿|（\s*）", s):
                    errors.append(f"[EX-XIEYIJU-BLANK] {path}: {s[:80]}")

            if bt == "exercises" or isinstance(b.get("items"), list):
                items = b.get("items", [])
                id_to_idx = {
                    it.get("n"): idx for idx, it in enumerate(items)
                    if isinstance(it, dict) and it.get("n") is not None
                }
                for idx, it in enumerate(items):
                    if not isinstance(it, dict):
                        continue
                    it_id = it.get("id") or it.get("n", f"idx{idx}")
                    prompt_txt = " ".join(
                        str(it.get(k, "")) for k in ("prompt_zh", "instruction_zh", "stem_zh", "prompt", "instruction")
                    )
                    if "描红" in prompt_txt and it.get("response_ui") != "trace":
                        errors.append(
                            f"[EX-MIAOHONG-UI] {prefix} item {it_id}: has '描红' but response_ui={it.get('response_ui')!r} (expected 'trace')"
                        )
                    ref = it.get("follows")
                    if ref:
                        ref_idx = id_to_idx.get(ref)
                        if ref_idx is None:
                            errors.append(f"[EX-FOLLOWS-MISSING] {prefix} item {it_id}: follows={ref!r} not found in same unit")
                        elif abs(idx - ref_idx) > 2:
                            errors.append(
                                f"[EX-FOLLOWS-DISTANT] {prefix} item {it_id} (idx={idx}) follows {ref!r} (idx={ref_idx}, gap={abs(idx - ref_idx)} > 2)"
                            )
    return errors, warnings


def check_culture_duplicates(book_data, book_label="BOOK"):
    """Flag cultural topics taught as substantial blocks in more than 1 unit of the same book."""
    errors = []
    topic_hits = defaultdict(list)
    units = book_data.get("bands", [{}])[0].get("units", [])
    for u in units:
        unum = u.get("unit_number", "?")
        for b in u.get("blocks", []):
            if b.get("type") != "culture":
                continue
            body = b.get("body_zh", "") or ""
            for topic, kws in CULTURE_TOPIC_KEYWORDS.items():
                matched = [kw for kw in kws if kw in body]
                if len(matched) >= 2 or (topic == "zodiac" and "：" in body and "鼠" in body):
                    topic_hits[topic].append((unum, matched))
    for topic, hits in topic_hits.items():
        if len(hits) > 1:
            unit_list = ", ".join(f"U{unum}({','.join(kws)})" for unum, kws in hits)
            errors.append(f"[CULTURE-DUP:{topic}] {book_label} duplicates topic across units: {unit_list}")
    return errors


def main():
    strict = '--strict' in sys.argv
    gs = json.load(open(os.path.join(BASE, 'grammar_sequence.json')))['patterns']
    found = []

    def loc(code, where, msg):
        found.append((code, where, msg))

    seen = set()
    post_errors = []
    post_warnings = []
    for b in (1, 2, 3, 4):
        book_data = load(b)
        units = book_data['bands'][0]['units']
        if b in (1, 2):  # post-UAT checks apply to the UAT'd books (Book 1 and Book 2)
            pe, pw = check_post_uat_language_and_design(book_data, f'B{b}')
            post_errors += pe
            post_warnings += pw
            post_errors += check_culture_duplicates(book_data, f'B{b}')
        for u in units:
            n = u['unit_number']
            w = f'B{b}U{n}'
            bb = blocks(u)
            t = bb['text']
            tt = t.get('text_type')

            # D14-A
            if b == 1 and n == 1:
                if 'review' in bb:
                    loc('D14-A', w, 'first unit of the series has a review block')
                for k, s in student_strings(u) + [(f'take_home.tracks[{i}].days[{j}]', dd['task_zh'])
                                                  for i, tr in enumerate(bb['take_home']['tracks'])
                                                  for j, dd in enumerate(tr['days'])]:
                    if BACKREF.search(s):
                        loc('D14-A', f'{w} {k}', f'assumes earlier learning: {s[:40]}')

            # D14-B, D14-C (added after the independent read of run 2b)
            if 'review' in bb:
                here = set(c['character'] for c in bb['characters_core']['cards']) \
                    | set(c['character'] for c in bb['extension']['cards']) \
                    | set(bb['characters_core'].get('recognise_row') or [])
                fresh = here - seen
                for i, p in enumerate(bb['review'].get('say_prompts') or []):
                    hit = [ch for ch in p['zh'] if ch in fresh]
                    if hit:
                        loc('D14-B', f'{w} review.say_prompts[{i}]', f"uses this unit's new {''.join(hit)}: {p['zh'][:30]}")
                fz = (bb['review'].get('find_task') or {}).get('zh', '')
                if fz and '上一课' not in fz:
                    loc('D14-C', f'{w} review.find_task', f'does not point at the previous unit: {fz[:30]}')
            seen |= set(c['character'] for c in bb['characters_core']['cards'])
            seen |= set(c['character'] for c in bb['extension']['cards'])
            seen |= set(bb['characters_core'].get('recognise_row') or [])
            seen |= set(''.join(x for _, x in text_lines(t)))

            # D11-A
            if 'turns' in t:
                sp = [x['speaker_zh'] for x in t['turns']]
                for i in range(1, len(sp)):
                    if sp[i] == sp[i - 1]:
                        loc('D11-A', f'{w} text.turns[{i}]', f'{sp[i]} speaks twice in a row')

            # D11-B
            if tt not in READER_TYPES_OK:
                for k, s in text_lines(t):
                    bare = QUOTE.sub('', s)
                    if 'turns' in t:
                        # in a dialogue 你 is normal; flag only prompts aimed past the scene
                        if re.search(r'请你也|说一说|画一画|写一写', bare):
                            loc('D11-B', f'{w} text.{k}', f'speaks to the reader: {s[:40]}')
                    elif READER.search(bare):
                        loc('D11-B', f'{w} text.{k}', f'speaks to the reader: {s[:40]}')

            # D11-B also for the 拓展阅读, which everyone reads (prose; no text_type field)
            rd = bb.get('extension', {}).get('reading') or {}
            for i, s in enumerate(rd.get('paragraphs_zh') or []):
                if READER.search(QUOTE.sub('', s)):
                    loc('D11-B', f'{w} extension.reading.paragraphs_zh[{i}]', f'speaks to the reader: {s[:40]}')

            # D2-Q (structure lane, located here because rewrites of a 课文 break it)
            whole = ''.join(x for _, x in text_lines(t))
            for it in bb['exercises']['items']:
                if it.get('label_zh') == '抄一抄':
                    for s in it.get('stem_zh') or []:
                        if isinstance(s, str) and s not in whole:
                            loc('D2-Q', f'{w} exercises #{it["n"]}', f'copy task quotes a sentence not in the 课文: {s[:30]}')

            # M10
            def _zh(x):
                if isinstance(x, dict):
                    for k2, v in x.items():
                        if not (k2.endswith('pinyin') or k2.endswith('_en') or k2 == 'en'):
                            yield from _zh(v)
                elif isinstance(x, list):
                    for v in x:
                        yield from _zh(v)
                elif isinstance(x, str):
                    yield x
            met = whole + ''.join((bb.get('extension', {}).get('reading') or {}).get('paragraphs_zh') or []) \
                + ''.join(_zh(bb['exercises']))
            for wd in bb['vocabulary'].get('must_know') or []:
                if wd not in met:
                    loc('M10', f'{w} vocabulary', f'must-know {wd} is never read or practised in the unit')

            # D11-C
            lines = text_lines(t)
            if tt in ('diary', 'letter') and lines and re.match(r'你好|我叫', lines[0][1]):
                loc('D11-C', f'{w} text', f'{tt} opens like a conversation: {lines[0][1][:20]}')

            # D11-D
            if '？' in (t.get('setting') or {}).get('zh', ''):
                loc('D11-D', f'{w} text.setting', 'setting asks a question')

            # D11-E
            if tt not in BAND_TYPES[b]:
                loc('D11-E', f'{w} text', f'text_type {tt!r} not in the Band {b} list')

            # D13-T
            for p in gs:
                fb = p.get('proposed_first_band', 1)
                fu = p.get('proposed_first_unit', 1) if fb == 1 else 1
                early = b < fb or (b == fb == 1 and n < fu)
                if not early:
                    continue
                for k, s in student_strings(u):
                    if k.startswith('extension.') and p.get('extension_first_band') and b >= p['extension_first_band']:
                        continue
                    if pattern_hits(QUOTE.sub('', s) if p.get('outside_quotes') else s, p):
                        where = f'B{fb}' + (f'U{fu}' if fb == 1 else '')
                        loc('D13-T', f'{w} {k}', f"{p['pattern']} before {where}: {s[:40]}")

    wv = os.path.join(BASE, 'pedagogy_waivers.json')
    waived = {(x['code'], x['locator']) for x in json.load(open(wv))['waived']} if os.path.exists(wv) else set()
    nw = len(found)
    found = [f for f in found if not any(f[0] == c and f[1].startswith(l) for c, l in waived)]
    nw -= len(found)
    for code, where, msg in found:
        print(f'{code}  {where}: {msg}')
    for e in post_errors:
        print(f'ERROR: {e}')
    for w in post_warnings:
        print(f'WARN: {w}')
    counts = {}
    for c, _, _ in found:
        counts[c] = counts.get(c, 0) + 1
    total_found = len(found) + len(post_errors)
    print(f'\n{total_found} location(s) for the pedagogy reviewer'
          + (': ' + ', '.join(f'{k} {v}' for k, v in sorted(counts.items())) if counts else '')
          + (f' (+{len(post_errors)} post-UAT ERROR(s))' if post_errors else '')
          + (f' ({nw} waived by a reader verdict in pedagogy_waivers.json)' if nw else ''))
    return 1 if (strict and total_found) else 0


if __name__ == '__main__':
    sys.exit(main())
