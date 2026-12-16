#!/usr/bin/env python3
"""Round 6 exercise-audit field patches (structure-side marking guides only).

Every patch quotes the exact locator and the current value it expects. The
script is idempotent: a second run changes no byte. No Chinese exercise stem
or prompt is rewritten here.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))


def load(book):
    path = os.path.join(BASE, f'content_b{book}.json')
    return path, json.load(open(path, encoding='utf-8'))


def item(data, unit, n):
    u = next(x for x in data['bands'][0]['units'] if x['unit_number'] == unit)
    ex = next(x for x in u['blocks'] if x['type'] == 'exercises')
    return next(x for x in ex['items'] if x['n'] == n)


def main():
    edits = []

    path, d = load(1)
    # B1 listen_point: teacher-led target set, not a single key.
    for u in range(1, 9):
        it = item(d, u, 1)
        assert it['kind'] == 'listen_point', (u, it['kind'])
        if 'answer_note' in it:
            continue
        it['answer_note'] = {
            'zh': '参考答案。这是老师指读活动：老师读列表中的任意一个词，学生指出对应的一项；所印列表是可能的读音集合，不是唯一答案。',
            'en': 'Teacher-led pointing activity. The teacher says any one word from the list and the student points to it. The printed list is the set of possible targets, not a single key.',
        }
        edits.append(f'B1U{u}#1 answer_note')
    # B1U2/U4 #10 notes described a different task (names).
    for u in (2, 4):
        it = item(d, u, 10)
        old = it['answer_note']
        if '写自己的名字、同学的名字' not in old['zh']:
            continue
        it['answer_note'] = {
            'zh': '参考答案。学生按题目写自己的情况，句子完整、用词正确即可。',
            'en': 'Sample answer only. Accept any complete, correct sentence that answers the prompt.',
        }
        edits.append(f'B1U{u}#10 answer_note')
    # B1U4#3: both hand-size orders are defensible.
    it = item(d, 4, 3)
    assert it['kind'] == 'fill_blank' and '弟弟的手' in ' '.join(it['stem_zh'])
    if 'answer_note' not in it:
        it['answer_note'] = {
            'zh': '参考答案。题目比较两个人的手，大、小和小、大都能成立；句子完整即可。',
            'en': 'Both 大、小 and 小、大 are acceptable if the sentence is complete.',
        }
        edits.append('B1U4#3 answer_note')

    # B2U4#8: 打什么球 admits 篮球 alone as well as the full text sentence.
    path2, d2 = load(2)
    it = item(d2, 4, 8)
    assert '打什么球' in ' '.join(it['questions_zh'])
    if 'answer_note' not in it:
        it['answer_note'] = {
            'zh': '参考答案。明明打篮球，也踢足球；只写“篮球”或写“篮球，也踢足球”都可以。',
            'en': 'Both 篮球 alone and 篮球，也踢足球 answer 打什么球; accept either.',
        }
        edits.append('B2U4#8 answer_note')

    # B3U8#3: 福 is 礻+畐 and is taught in this unit.
    path3, d3 = load(3)
    it = item(d3, 8, 3)
    if it['answer'] == ['礼', '祝', '神', '社'] and '福' in it['options']:
        it['answer'] = ['礼', '祝', '神', '社', '福']
        edits.append('B3U8#3 answer +福')
    # B3 listening word banks must contain what the script actually says.
    for u_n, wanted in (
        (1, ['社区图书馆', '邮局', '超市', '医院', '社区中心']),
        (2, ['面包', '零食', '糖', '米饭', '鱼', '蛋', '蔬菜']),
        (4, ['中国', '澳洲', '北京', '堪培拉', '北方', '南方']),
    ):
        it = item(d3, u_n, 1)
        assert it['kind'] == 'listen_answer' and it.get('script_zh'), u_n
        if it['options'] != wanted:
            it['options'] = wanted
            edits.append(f'B3U{u_n}#1 options')

    # B4U4#6: 西安 is ancient 长安; the key stands, the inference is explicit.
    path4, d4 = load(4)
    it = item(d4, 4, 6)
    assert any('丝绸之路是从长安开始的' in x for x in it['stem_zh'])
    if 'answer_note' not in it:
        it['answer_note'] = {
            'zh': '参考答案。课文说丝绸“从西安走出去”，西安就是古代的长安，所以这一句是对的。',
            'en': 'Xi’an is ancient Chang’an. The text says silk went out from 西安, so ✓ is correct.',
        }
        edits.append('B4U4#6 answer_note')
    # B4U3#7: alternate reorderings are grammatical; match sibling units.
    it = item(d4, 3, 7)
    assert any('垃圾' in x for x in it['stem_zh'])
    if 'answer_note' not in it:
        it['answer_note'] = {
            'zh': '参考答案。两种语序都对：这个议题我们要讨论一下／我们要讨论一下这个议题；垃圾是被人扔在地上的／垃圾是被人在地上扔的。',
            'en': 'Both orders are correct for each of the two sentences.',
        }
        edits.append('B4U3#7 answer_note')

    for path, data in ((path, d), (path2, d2), (path3, d3), (path4, d4)):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print('patched', len(edits), 'fields:')
    for e in edits:
        print(' -', e)


if __name__ == '__main__':
    main()
