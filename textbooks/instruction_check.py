#!/usr/bin/env python3
"""Task lines on the student page (John, 31 Dec 2026: 全书学生页口径一次性定死).

    python3 instruction_check.py              # all four books
    python3 instruction_check.py --selftest

  I1  every exercise and test question opens with a verb from the fixed list, or with a standard textbook prompt that
      needs no verb in front (看拼音，看笔顺，看图，照…: John, 31 Dec 2026, "Exempt already-clear standard prompts")
  I2  the verb fits the skill in the data (skill 听说 or 读写, kept for this check and the teacher's book)
  I3  Book 1's built page prints no 听说 / 读写 label on an exercise (the take-home tables keep their two columns)

I1 and I2 hold for all four books. I3 reads a built page, so it covers Book 1 only until the others are built.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HEAR_SAY = '听说问演指猜唱做数'
READ_WRITE = '读写圈连选填排画找涂抄描做数'
VERBS = set(HEAR_SAY + READ_WRITE)
GATED = (1, 2, 3, 4)
BUILT = (1,)
# standard prompts that stand without "写一写："-style verbs (John, 31 Dec 2026); 看图 must still be followed by a verb
STANDARD = ('看笔顺', '看拼音', '看字卡上的笔顺', '照第', '照样子', '照例子', '照提示')


def lines(doc):
    for u in doc['bands'][0]['units']:
        for b in u['blocks']:
            if b['type'] in ('exercises', 'unit_test'):
                for i in b.get('items') or b.get('parts') or []:
                    yield f"U{u['unit_number']} {b['type']} {i['n']}", i


def fault(i):
    """'I1', 'I2' or None."""
    z = i.get('prompt_zh') or ''
    if z.startswith(STANDARD):
        return 'I2' if i.get('skill') == '听说' else None
    if z.startswith('看图，'):
        z = z[3:]
    first = z[:1]
    if first not in VERBS:
        return 'I1'
    want = {'听说': HEAR_SAY, '读写': READ_WRITE}.get(i.get('skill'))
    return 'I2' if want and first not in want else None


def labels(path):
    """听说 / 读写 printed inside an exercise or a test question of the built page."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(open(path, encoding='utf-8'), 'lxml')
    out = []
    for x in soup.select('[data-ex]'):
        for tag in x.select('.pill-listen, .pill-write, .rw-tag'):
            if '听说' in tag.get_text() or '读写' in tag.get_text():
                out.append((x.get('data-ex'), tag.get_text()))
    return out


def selftest():
    assert fault({'prompt_zh': '看一看。', 'skill': '读写'}) == 'I1'
    assert fault({'prompt_zh': '听一听。', 'skill': '读写'}) == 'I2'
    assert fault({'prompt_zh': '连一连：看图。', 'skill': '读写'}) is None
    assert fault({'prompt_zh': '演一演：两个人。', 'skill': '听说'}) is None
    assert fault({'prompt_zh': '看拼音，写汉字。', 'skill': '读写'}) is None
    assert fault({'prompt_zh': '看图，连一连。', 'skill': '听说'}) == 'I2'
    assert fault({'prompt_zh': '看看图。', 'skill': '读写'}) == 'I1'
    print('selftest ok')


def main(argv):
    if '--selftest' in argv:
        selftest()
        return 0
    bad = 0
    for b in (1, 2, 3, 4):
        with open(os.path.join(HERE, f'content_b{b}.json'), encoding='utf-8') as f:
            doc = json.load(f)
        got = [(w, fault(i), i.get('prompt_zh')) for w, i in lines(doc)]
        n1, n2 = sum(c == 'I1' for _, c, _ in got), sum(c == 'I2' for _, c, _ in got)
        if b in GATED:
            for w, c, z in got:
                if c:
                    print(f'FAIL {c} B{b} {w}: {z}')
            tags = labels(os.path.join(HERE, 'design', f'book{b}', f'book{b}_design.html')) if b in BUILT else []
            for ex, t in tags:
                print(f'FAIL I3 B{b} exercise {ex}: label {t}')
            bad += n1 + n2 + len(tags)
            print(f'instruction_check: Book {b}: {len(got)} task lines, {n1} without an opening verb, {n2} verb against skill, {len(tags)} labels')
        else:
            print(f'instruction_check: Book {b} (counted only): {len(got)} task lines, {n1} without an opening verb, {n2} verb against skill')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
