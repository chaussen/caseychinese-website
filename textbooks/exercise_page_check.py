#!/usr/bin/env python3
"""The four student-page rules John signed off on 1 Jan 2027, and two that keep them true after a renumbering.
Book 1 only (John: oral first and plain kit are strict for Book 1). See STUDENT_PAGE_RULES.md.

    python3 exercise_page_check.py                      # content_b1.json and its picture list
    python3 exercise_page_check.py CONTENT MANIFEST     # any other pair
    python3 exercise_page_check.py --selftest

NO_EXTERNAL_PROPS      an exercise asks for nothing beyond the book and a pencil.
NO_CROSS_ITEM_JUMP     an item that needs another names it (or says 上面) and carries `follows`; design/page_turn_check.py
                       then requires the two to be seen together, with no exemption for the child's own work.
EXAMPLE_STEM_ALIGN     sentence lines with different patterns have one model each, unless the item says one_pattern.
ZH_EN_SUPPLY_PARITY    neither language names an object the other does not.
STEPS                  typed steps join back to the full instruction, with one English line each.
REFERENCES             第N题 and "item N" point at an item of the unit; a picture stays on the item it was drawn for.
"""
import json
import re
import sys

PROPS = r'举卡片|举两张|举起[^。]*笔|蜡笔|彩笔|颜色笔|名字卡|红纸|贴在[^。]*门|胶水|剪刀|剪下|crayon|name card|red paper|coloured cards|hold up the|glue|scissors'
PARITY = [('colouring pens', r'蜡笔|彩笔|颜色笔', r'crayon|coloured pencil|felt pen'), ('paper', r'纸', r'\bpaper\b|\bsheets?\b'),
          ('notebook', r'本子', r'notebook|exercise book'), ('cards', r'卡', r'\bcards?\b')]
STUDENT = ('label_zh', 'prompt_zh', 'prompt_en', 'stem_zh', 'stem_en', 'questions_zh', 'questions_en', 'bank_zh', 'steps_zh',
           'steps_en', 'answer_note')
ZH_NUM = '零一二三四五六七八九'


def zh_int(s):
    if s.isdigit():
        return int(s)
    a, t, c = s.partition('十')
    return (ZH_NUM.index(a) if a else 1) * 10 + (ZH_NUM.index(c) if c else 0) if t else ZH_NUM.index(s)


def text(v):
    if isinstance(v, str):
        return v
    if isinstance(v, dict):
        return ' '.join(text(x) for x in v.values())
    return ' '.join(text(x) for x in v) if isinstance(v, list) else ''


def named(s):
    out = {zh_int(m) for m in re.findall(r'第([一二三四五六七八九十]+|\d+)题', s)}
    for m in re.findall(r'\b[Ii]tems? (\d+(?:(?:, | and | or )\d+)*)', s):
        out |= {int(x) for x in re.findall(r'\d+', m)}
    return out


def check_item(i, numbers):
    n, out = i.get('n'), []
    for k in STUDENT:
        m = re.search(PROPS, text(i.get(k)), re.I)
        if m:
            out.append(f'NO_EXTERNAL_PROPS {k}: {m.group(0)}')
    if i.get('script_zh') and i.get('response_ui') == 'colour':
        out.append('NO_EXTERNAL_PROPS a listening item is answered by circling, not colouring')
    asked = text(i.get('prompt_zh'))
    for src in sorted(named(asked)):
        if src != n and i.get('follows') != src:
            out.append(f'NO_CROSS_ITEM_JUMP the instruction names item {src} and follows is {i.get("follows")}')
    if re.search(r'上面的(图|表|画)|上一题', asked) and not i.get('follows'):
        out.append('NO_CROSS_ITEM_JUMP 上面 without follows')
    st, ex = i.get('stem_zh'), i.get('example_zh')
    if i.get('kind') == 'write_sentence' and isinstance(st, list) and len(st) > 1 and ex and not i.get('one_pattern'):
        if len(ex) != len(st) and len(set(st)) > 1:
            out.append(f'EXAMPLE_STEM_ALIGN {len(st)} lines, {len(ex)} model(s)')
    note = i.get('answer_note') or {}
    for zh, en, where in ((text(i.get('prompt_zh')), text(i.get('prompt_en')), 'instruction'),
                          (note.get('zh', ''), note.get('en', ''), 'answer_note')):
        for name, z, e in PARITY[:1] + (PARITY[1:] if where == 'answer_note' else []):
            a, c = re.search(z, zh), re.search(e, en, re.I)
            if bool(a) != bool(c):
                out.append(f'ZH_EN_SUPPLY_PARITY {where}: {name} only in {"Chinese" if a else "English"}')
    if i.get('steps_zh'):
        if i.get('prompt_zh', '').split('：', 1)[-1] != ''.join(i['steps_zh']):
            out.append('STEPS do not join back to prompt_zh')
        if len(i.get('steps_en') or []) != len(i['steps_zh']) or len(i.get('steps_pinyin') or []) != len(i['steps_zh']):
            out.append('STEPS need one Pinyin and one English line each')
    for k in ('prompt_zh', 'prompt_en', 'answer_note'):
        for src in sorted(named(text(i.get(k))) - numbers):
            out.append(f'REFERENCES {k} names item {src}, which the unit does not have')
    if i.get('follows') and i['follows'] not in numbers:
        out.append(f'REFERENCES follows {i["follows"]}, which the unit does not have')
    return out


def check(content, manifest):
    out, items = [], {}
    for u in content['bands'][0]['units']:
        its = [i for b in u['blocks'] if b['type'] == 'exercises' for i in b['items']]
        numbers = {i['n'] for i in its}
        if [i['n'] for i in its] != list(range(1, len(its) + 1)):
            out.append(f'U{u["unit_number"]} REFERENCES items are not numbered 1 to {len(its)}')
        for i in its:
            items[(u['unit_number'], i['n'])] = i
            out += [f'U{u["unit_number"]}Q{i["n"]} {x}' for x in check_item(i, numbers)]
    for e in manifest.get('images', []):
        spots = [(e['unit'], m) for m in [re.match(r'^exercises item (\d+)', e.get('anchor', ''))] if m]
        spots += [(int(m.group(1)), m) for m in (re.match(r'^unit (\d+) exercises item (\d+)', r) for r in e.get('reused_at') or []) if m]
        for unit, m in spots:
            n = int(m.group(m.lastindex))
            want = (e.get('item_text') or {}).get(f'{unit}.{n}')
            have = (items.get((unit, n)) or {}).get('prompt_zh', '')
            if not want or not have.startswith(want):
                out.append(f'U{unit}Q{n} REFERENCES picture {e["id"]} was drawn for another item: {have[:14]!r}, not {want!r}')
    return out


def selftest():
    ok = dict(n=1, kind='speak', prompt_zh='说一说：问好。', prompt_en='Greet.')
    assert not check_item(ok, {1})
    for rule, bad in [('NO_EXTERNAL_PROPS', dict(ok, prompt_zh='听一听，举卡片。')),
                      ('NO_CROSS_ITEM_JUMP', dict(ok, n=2, prompt_zh='说一说：看第一题的表。')),
                      ('EXAMPLE_STEM_ALIGN', dict(ok, kind='write_sentence', stem_zh=['我是＿。', '我有＿。'], example_zh=['我是学生。'])),
                      ('ZH_EN_SUPPLY_PARITY', dict(ok, answer_note=dict(zh='读两遍。', en='Hold a white card.'))),
                      ('STEPS', dict(ok, steps_zh=['问好。', '再见。'], steps_en=['a', 'b'], steps_pinyin=['a', 'b'])),
                      ('REFERENCES', dict(ok, answer_note=dict(zh='第九题要用。', en='Item 9 uses it.')))]:
        got = check_item(bad, {1, 2})
        assert any(x.startswith(rule) for x in got), (rule, got)
    print('exercise_page_check selftest: 7 cases ok')
    return 0


def main(argv):
    if argv == ['--selftest']:
        return selftest()
    content, manifest = argv or ['content_b1.json', 'design/book1/illustrations/manifest.json']
    out = check(json.load(open(content, encoding='utf-8')), json.load(open(manifest, encoding='utf-8')))
    for x in out:
        print('  FAIL', x)
    print(f'exercise_page_check: {len(out)} failure(s)')
    return 1 if out else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
