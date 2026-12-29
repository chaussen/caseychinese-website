#!/usr/bin/env python3
"""B1U4 trial, version 4 (John's eight closing points, 30 Dec 2026, after version 3). Run once on the content of
369b774, then build_backmatter.py twice for every book.

1 the look-back task of the review: think first, then look (the characters are printed right above it);
2 a heading only over two exercises or more, and no two headings alike;
3 the unit test is 闯关小挑战, and its question 5 names the 拓展字;
4 the five 拓展字 stand in 拓展, after 这一课我会: the homework says where their strokes are, and no answer of the test
  carries a printed reading (耳 now does, before its card).
"""
import json
import os
import sys

TB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load(p):
    with open(os.path.join(TB, p), encoding='utf-8') as f:
        return json.load(f)


def save(p, d):
    old = open(os.path.join(TB, p), encoding='utf-8').read()
    with open(os.path.join(TB, p), 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if old.endswith('\n') else ''))


def swap(x, k, a, b):
    assert x[k].count(a) == 1, (k, a, x[k])
    x[k] = x[k].replace(a, b)


d = load('content_b1.json')
B = {b['type']: b for b in d['bands'][0]['units'][3]['blocks']}
t = B['unit_test']
if t['title_zh'] != '小测':
    sys.exit('already run')

# ---- 1 the look-back task ----
f = B['review']['find_task']
f['zh'] = '先盖住上面的字，想一想：上一课哪些字只有两笔？再看一看，圈出来，读一遍。'
f['pinyin'] = 'Xiān gàizhù shàngmiàn de zì, xiǎng yi xiǎng: shàng yí kè nǎxiē zì zhǐ yǒu liǎng bǐ? Zài kàn yi kàn, quān chūlai, dú yí biàn.'
f['en'] = 'Cover the characters above and think: which ones from the last unit have only two strokes? Now look, circle them and read them aloud.'

# ---- 2 the headings: exercise 1 stands alone and has none; exercise 9 joins the group before it ----
S = lambda n, z, p, e: {'before': n, 'zh': z, 'pinyin': p, 'en': e}
B['exercises']['sections'] = [
    S(2, '读一读：字和词', 'Dú yi dú: zì hé cí', 'Read characters and words'),
    S(6, '听一听，说一说，画一画', 'Tīng yi tīng, shuō yi shuō, huà yi huà', 'Listen, talk and draw'),
    S(10, '写一写', 'Xiě yi xiě', 'Write'),
    S(16, '读一读：短文和句子', 'Dú yi dú: duǎnwén hé jùzi', 'Read a passage and sentences'),
    S(18, '说一说，写一写', 'Shuō yi shuō, xiě yi xiě', 'Talk, then write'),
    S(21, '大头和小怪物', 'Dàtóu hé xiǎo guàiwu', 'Datou and the little monsters: read, listen, draw and talk')]

# ---- 3 the test ----
t['title_zh'], t['title_en'] = '闯关小挑战', 'Mini Challenge'
q = {p['n']: p for p in t['parts']}
swap(q[5], 'prompt_zh', '用“颜、毛、位、只、耳”里的一个字', '用拓展字“颜、毛、位、只、耳”里的一个字')
swap(q[5], 'prompt_pinyin', 'Yòng “yán, máo, wèi, zhī, ěr” lǐ', 'Yòng tuòzhǎn zì “yán, máo, wèi, zhī, ěr” lǐ')
swap(q[5], 'prompt_en', 'Choose one of 颜, 毛, 位, 只 and 耳 and write', 'Choose one of the extra characters 颜, 毛, 位, 只 and 耳 and write')
assert q[3]['rows'][3] == ['眼睛', '耳朵', '右手'] and q[3]['answer'][3] == q[3]['script_zh'][3] == '耳朵'
q[3]['answer'][3] = q[3]['script_zh'][3] = '眼睛'

# ---- 4 the homework ----
for day in next(x for x in B['take_home']['tracks'] if x['stream'] == 'read_write')['days'][:2]:
    c = day['choice']
    swap(c, 'zh', '想多写几个字？', '想写拓展字吗？')
    swap(c, 'pinyin', 'Xiǎng duō xiě jǐ gè zì?', 'Xiǎng xiě tuòzhǎn zì ma?')
    c['zh'] += '笔顺在“拓展”里。'
    c['pinyin'] += ' Bǐshùn zài “Tuòzhǎn” lǐ.'
    swap(c, 'en', 'write the extra characters too? Then write', 'write the extra characters (strokes in Going Further)? Then write')
    c['en'] = c['en'].replace(' It is about the same amount of writing.', '')
save('content_b1.json', d)

# ---- the unit's curriculum file: the names the pages now use ----
v = load('vcaa/units/b1u04.json')
swap(v, 'take_home_intent', 'A student who takes 选做 writes the core characters fewer times and the five 选做 characters instead',
     'A student who takes the 选做 swap writes the core characters fewer times and the five 拓展字 instead')
w, L = v['writing_table_v3'], v['level_marks']
swap(w['parts'], 2, 'the speaking model, the test.', 'the speaking model, 闯关小挑战 (the unit test).')
swap(w, 'choice_note', '选做 is decided unit by unit.', 'Writing the 拓展字 is decided unit by unit.')
swap(L, 'about', 'John, 29 Dec 2026, on version 2:', 'John, 29 and 30 Dec 2026, on versions 2 and 3:')
swap(L, 'about', 'the skill stands in the section headings (exercises.sections);',
     'a heading (exercises.sections) stands only over two exercises or more and names the action, with no skill tag anywhere; 选做 is a word for '
     'exercises, the characters are 必写字, 会认字 and 拓展字;')
save('vcaa/units/b1u04.json', v)
print('ok')
