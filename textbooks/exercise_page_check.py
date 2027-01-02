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
REFERENCES             第N题 and "item N" point at an item of the unit; a picture stays on the item it was drawn for, and
                       a reference stays on the item it was written about (exercise_ref_stamps.json; --stamp rewrites it
                       after a person has checked every reference listed there).
STROKE_ORDER           看笔顺 prints the strokes (stroke_ref) of every character traced; "count its strokes" has a box.
OPTION_ORDER           two or more options stand in the order the instruction says them (四，还是十？ 张、个，还是口？). The English
                       lists them in that order too.
STROKE_WORDING         tracing is worded "Follow the stroke order".
PAIRED_MEASURE         one of a pair takes 只 (条 for legs), not 个.
PICTURE_ORDER          "in the same order as the pictures" is set by hand (`order`), never by the shuffle.
MEASURE_READING        只 offered as a measure word is read zhī.
QUESTION_PARITY        a Chinese question quoted in the English is asked in the Chinese instruction too.

Two page rules need the laid-out page and are in design/page_turn_check.py: a sub-item keeps its ticks, and no sub-item
is left alone on the next page.
"""
import json
import os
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


def han(s):
    return [c for c in re.sub(r'（[^）]*）', '', s) if '\u4e00' <= c <= '\u9fff']


def check_page_words(i):
    out = []
    asked = text(i.get('prompt_zh'))
    if re.search(r'看.{0,4}笔顺', asked):
        shown = set(i.get('stroke_ref') or [])
        traced = {c for x in i.get('stem_zh') or [] if isinstance(x, str) for c in han(x)} if i.get('response_ui') == 'trace' else set()
        if not shown or traced - shown:
            out.append(f'STROKE_ORDER 看笔顺 without the strokes of {"".join(sorted(traced - shown)) or "any character"}')
    if i.get('response_ui') == 'trace' and re.search(r'几笔|count (its|the) strokes', asked + ' ' + text(i.get('prompt_en')), re.I) \
            and not i.get('stroke_count_box'):
        out.append('STROKE_ORDER the strokes are counted and there is no box for the number')
    opts = i.get('options') or []
    said = re.sub('[“”]', '', asked).split('：')[-1]
    at = [said.find(x) for x in opts if isinstance(x, str)]
    if '还是' in said and len(at) == len(opts) >= 2 and min(at) >= 0 and at != sorted(at):
        want = '、'.join(sorted(opts, key=said.find))
        out.append(f'OPTION_ORDER the instruction says {want} and the options stand {"、".join(opts)}')
    en = text(i.get('prompt_en'))
    zopts = [x for x in opts if isinstance(x, str) and re.fullmatch(r'[\u4e00-\u9fff]+', x)]
    at_en = [en.find(x) for x in zopts]
    if len(zopts) == len(opts) >= 2 and min(at_en) >= 0 and at_en != sorted(at_en):
        out.append(f'OPTION_ORDER the English lists {"、".join(sorted(zopts, key=en.find))} and the options stand {"、".join(opts)}')
    if re.search('numbered strokes', en, re.I):
        out.append('STROKE_WORDING write "Follow the stroke order"')
    m = re.search(r'两个[长大小]?(耳朵|眼睛|手(?!指)|脚|腿|翅膀)', text(i))
    if m:
        out.append(f'PAIRED_MEASURE {m.group(0)} takes 只 (条 for legs)')
    if re.search('same order as the pictures', text(i.get('prompt_en'))) and i.get('pairs') and not i.get('order'):
        out.append('PICTURE_ORDER the meanings are said to follow the pictures and are left to the shuffle')
    if '只' in opts and re.search(r'[：:,，] ?[Zz]hǐ\b', text(i.get('prompt_pinyin'))):
        out.append('MEASURE_READING 只 the measure word is read zhǐ')
    zh = asked + text(i.get('steps_zh'))
    for q in re.findall(r'[\u4e00-\u9fff][\u4e00-\u9fff，、]*？', text(i.get('prompt_en')) + ' ' + text(i.get('steps_en'))):
        if q not in zh:
            out.append(f'QUESTION_PARITY the English asks {q} and the Chinese instruction does not')
    return sorted(set(out))


def refs(content):
    """{"unit.item>target": the start of the target's instruction}, for every item an instruction, note or follows names."""
    out = {}
    for u in content['bands'][0]['units']:
        its = {i['n']: i for b in u['blocks'] if b['type'] == 'exercises' for i in b['items']}
        for n, i in its.items():
            to = set().union(*(named(text(i.get(k))) for k in ('prompt_zh', 'prompt_en', 'answer_note')))
            to |= {i['follows']} if i.get('follows') else set()
            for t in sorted(to - {n}):
                out[f'{u["unit_number"]}.{n}>{t}'] = (its.get(t) or {}).get('prompt_zh', '')[:14]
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
    return out + check_page_words(i)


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
                      ('REFERENCES', dict(ok, answer_note=dict(zh='第九题要用。', en='Item 9 uses it.'))),
                      ('STROKE_ORDER', dict(ok, prompt_zh='看笔顺，先描红。', response_ui='trace', stem_zh=['一二'], stroke_ref=['一'])),
                      ('STROKE_ORDER', dict(ok, prompt_zh='描一描，数一数有几笔。', response_ui='trace', stem_zh=['一'])),
                      ('OPTION_ORDER', dict(ok, prompt_zh='指一指：四，还是十？', options=['十', '四'])),
                      ('OPTION_ORDER', dict(ok, prompt_zh='圈一圈：张、个，还是口？', options=['个', '口', '张'])),
                      ('OPTION_ORDER', dict(ok, prompt_en='Circle 您好 or 你好.', options=['你好', '您好'])),
                      ('STROKE_WORDING', dict(ok, prompt_en='Follow the numbered strokes.')),
                      ('PAIRED_MEASURE', dict(ok, example_zh='它有两个长耳朵。')),
                      ('PICTURE_ORDER', dict(ok, prompt_en='The meanings are in the same order as the pictures.', pairs=[{}])),
                      ('MEASURE_READING', dict(ok, prompt_zh='圈一圈：只，还是条？', options=['只', '条'],
                                               prompt_pinyin='Quān yi quān: Zhǐ, háishi tiáo?')),
                      ('QUESTION_PARITY', dict(ok, steps_en=['Then answer: 一只还是一条？'], steps_zh=['问好。'], steps_pinyin=['a'],
                                               prompt_zh='说一说：问好。'))]:
        got = check_item(bad, {1, 2})
        assert any(x.startswith(rule) for x in got), (rule, got)
    print('exercise_page_check selftest: 17 cases ok')
    return 0


def main(argv):
    if argv == ['--selftest']:
        return selftest()
    stamp = argv == ['--stamp']
    content, manifest = (not stamp and argv) or ['content_b1.json', 'design/book1/illustrations/manifest.json']
    book = json.load(open(content, encoding='utf-8'))
    saved = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'exercise_ref_stamps.json')
    if stamp:
        with open(saved, 'w', encoding='utf-8') as f:
            f.write(json.dumps(refs(book), ensure_ascii=False, indent=1) + '\n')
        return 0
    out = check(book, json.load(open(manifest, encoding='utf-8')))
    if not argv and os.path.exists(saved):
        want = json.load(open(saved, encoding='utf-8'))
        for k, v in refs(book).items():
            if want.get(k) != v:
                u, t = k.split('>')
                out.append(f'U{u.replace(".", "Q")} REFERENCES names item {t}, now {v!r}, and was written about {want.get(k)!r}')
    for x in out:
        print('  FAIL', x)
    print(f'exercise_page_check: {len(out)} failure(s)')
    return 1 if out else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
