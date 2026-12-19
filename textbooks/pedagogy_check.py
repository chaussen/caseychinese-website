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


def main():
    strict = '--strict' in sys.argv
    gs = json.load(open(os.path.join(BASE, 'grammar_sequence.json')))['patterns']
    found = []

    def loc(code, where, msg):
        found.append((code, where, msg))

    seen = set()
    for b in (1, 2, 3, 4):
        units = load(b)['bands'][0]['units']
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
    counts = {}
    for c, _, _ in found:
        counts[c] = counts.get(c, 0) + 1
    print(f'\n{len(found)} location(s) for the pedagogy reviewer'
          + (': ' + ', '.join(f'{k} {v}' for k, v in sorted(counts.items())) if counts else '')
          + (f' ({nw} waived by a reader verdict in pedagogy_waivers.json)' if nw else ''))
    return 1 if (strict and found) else 0


if __name__ == '__main__':
    sys.exit(main())
