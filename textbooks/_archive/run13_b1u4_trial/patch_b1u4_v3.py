#!/usr/bin/env python3
"""B1U4 trial, version 3 (John, 29 Dec 2026, after version 2). Run once on the content of 466c9a0, then
build_backmatter.py twice for every book.

1 the recognise characters carry more: a meaning, two words and, where it helps, a short memory hint;
2 the exercises stand in eight short sections, each with its skill in the heading, in the order a lesson uses them;
3 no "you do not need to" on the student pages of this unit;
4 a stand-in for the 手足 picture, and the request for the new one.
"""
import json
import os
import re
import sys

TB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MOVE = {7: 4, 6: 5, 16: 6, 11: 7, 12: 8, 13: 9, 4: 10, 5: 11, 9: 12, 10: 13, 8: 15, 15: 16}      # version 2 -> 3


def load(p):
    with open(os.path.join(TB, p), encoding='utf-8') as f:
        return json.load(f)


def save(p, d, indent):
    s = json.dumps(d, ensure_ascii=False, indent=indent)
    old = open(os.path.join(TB, p), encoding='utf-8').read()
    with open(os.path.join(TB, p), 'w', encoding='utf-8') as f:
        f.write(s + ('\n' if old.endswith('\n') else ''))


def mv(n):
    return MOVE.get(int(n), int(n))


def nums(s):
    return re.sub(r'\d+', lambda m: str(mv(m[0])), s)


d = load('content_b1.json')
u = d['bands'][0]['units'][3]
B = {b['type']: b for b in u['blocks']}
ex, cc, t = B['exercises'], B['characters_core'], B['unit_test']
if ex.get('sections'):
    sys.exit('already run')

# ---- 1 the recognise characters ----
W = lambda w, p, e: {'word': w, 'pinyin': p, 'meaning_en': e}
N = {
    '左': ('left', [W('左手', 'zuǒshǒu', 'left hand'), W('左边', 'zuǒbian', 'the left side')], 'Look inside: 左 has 工, 右 has 口.'),
    '右': ('right', [W('右手', 'yòushǒu', 'right hand'), W('右边', 'yòubian', 'the right side')], None),
    '朵': ('(in 耳朵) ear', [W('耳朵', 'ěrduo', 'ears'), W('一朵花', 'yì duǒ huā', 'one flower')], '朵 also counts flowers.'),
    '眼': ('eye', [W('眼睛', 'yǎnjing', 'eyes'), W('左眼', 'zuǒ yǎn', 'the left eye')], '目, an eye, is on the left.'),
    '睛': ('(in 眼睛) eye', [W('眼睛', 'yǎnjing', 'eyes'), W('大眼睛', 'dà yǎnjing', 'big eyes')], '目 is an eye. 青 (qīng) helps with the sound.'),
    '鼻': ('nose', [W('鼻子', 'bízi', 'nose'), W('长鼻子', 'cháng bízi', 'a long nose')], '自 at the top was once a drawing of a nose.'),
    '脚': ('foot', [W('左脚', 'zuǒ jiǎo', 'left foot'), W('洗脚', 'xǐ jiǎo', 'to wash your feet')], '月 on the left: a part of the body.'),
    '又': ('both … and …', [W('又大又长', 'yòu dà yòu cháng', 'both big and long'), W('又长又黑', 'yòu cháng yòu hēi', 'both long and black')], None),
    '真': ('really', [W('真大', 'zhēn dà', 'really big'), W('真好', 'zhēn hǎo', 'really good')], None),
    '洗': ('to wash', [W('洗手', 'xǐ shǒu', 'to wash your hands'), W('洗脸', 'xǐ liǎn', 'to wash your face')], '氵 on the left is water.'),
    '嘴': ('mouth', [W('大嘴', 'dà zuǐ', 'a big mouth'), W('张嘴', 'zhāng zuǐ', 'to open your mouth')], '口, a mouth, is on the left.'),
    '心': ('heart', [W('小心', 'xiǎoxīn', 'be careful'), W('手心', 'shǒuxīn', 'the palm of the hand')], 'It began as a drawing of a heart.'),
    '身': ('body', [W('身体', 'shēntǐ', 'body'), W('身上', 'shēn shang', 'on the body')], 'It began as a drawing of a person with a round belly.'),
    '体': ('body', [W('身体', 'shēntǐ', 'body'), W('体育', 'tǐyù', 'sport (PE)')], '亻, a person, and 本 (běn), a root.'),
    '能': ('can', [W('能看', 'néng kàn', 'can see'), W('不能', 'bù néng', 'cannot')], None),
    '目': ('eye (the written word)', [W('目光', 'mùguāng', 'a look, a gaze'), W('题目', 'tímù', 'a question in an exercise')], 'An eye turned on its side.'),
    '足': ('foot (the written word)', [W('手足', 'shǒuzú', 'brothers and sisters'), W('足球', 'zúqiú', 'soccer')], 'The leg is at the top and the foot below.'),
    '牙': ('tooth, teeth', [W('刷牙', 'shuā yá', 'to brush your teeth'), W('牙医', 'yáyī', 'dentist')], 'Top and bottom teeth biting together.'),
}
assert list(N) == cc['recognise_row']
cc['recognise_notes'] = {c: {'meaning_en': m, 'words': w, **({'hint_en': h} if h else {})} for c, (m, w, h) in N.items()}

# ---- 2 the exercises: new order, new numbers, section headings ----
for i in ex['items']:
    i['n'] = mv(i['n'])
    if i.get('follows'):
        i['follows'] = mv(i['follows'])
ex['items'].sort(key=lambda i: i['n'])
assert [i['n'] for i in ex['items']] == list(range(1, 26))
S = lambda n, z, p, e: {'before': n, 'zh': z, 'pinyin': p, 'en': e}
ex['sections'] = [
    S(1, '听一听', 'Tīng yi tīng', 'Listen'),
    S(2, '读一读', 'Dú yi dú', 'Read'),
    S(6, '听一听，说一说，画一画', 'Tīng yi tīng, shuō yi shuō, huà yi huà', 'Listen, talk and draw'),
    S(9, '听一听', 'Tīng yi tīng', 'Listen'),
    S(10, '写一写', 'Xiě yi xiě', 'Write'),
    S(16, '读一读', 'Dú yi dú', 'Read'),
    S(18, '说一说，写一写', 'Shuō yi shuō, xiě yi xiě', 'Talk, then write'),
    S(21, '大头和小怪物', 'Dàtóu hé xiǎo guàiwu', 'Datou and the little monsters: read, listen, draw and talk')]

# ---- 3 the tone (the 例子 tag and the missing boxes already say that the example is done) ----
I = {i['n']: i for i in ex['items']}
for k, f, x, y in (
        (14, 'prompt_zh', '第一个是例子，不用抄。', '第一个是例子。'), (14, 'prompt_pinyin', 'Dì-yī gè shì lìzi, búyòng chāo.', 'Dì-yī gè shì lìzi.'),
        (14, 'prompt_en', 'Number 1 is the example; do not copy it.', 'Number 1 is the example.'),
        (15, 'prompt_zh', '第一个是例子（答案是牙），不用抄。', '第一个是例子，答案是牙。'),
        (15, 'prompt_pinyin', 'Dì-yī gè shì lìzi (dá\'àn shì yá), búyòng chāo.', 'Dì-yī gè shì lìzi, dá\'àn shì yá.'),
        (15, 'prompt_en', None, 'Write two riddles about parts of the body in the boxes, then ask a classmate to guess. Number 1 is the example (teeth).'),
        (16, 'prompt_en', None, 'Read the text and the passage below, "We Are Not the Same", then answer the questions.'),
        (19, 'prompt_zh', '第一句是例子，不用抄。', '第一句是例子。'), (19, 'prompt_pinyin', 'Dì-yī jù shì lìzi, búyòng chāo.', 'Dì-yī jù shì lìzi.'),
        (19, 'prompt_en', 'Sentence 1 is the example; do not copy it.', 'Sentence 1 is the example.'),
        (24, 'prompt_zh', '第一个是大头说的，是例子，不用抄。', '第一个是大头说的，是例子。'),
        (24, 'prompt_pinyin', 'shì lìzi, búyòng chāo.', 'shì lìzi.'),
        (24, 'prompt_en', 'it is the example, so do not copy it.', 'it is the example.')):
    if x is None:
        I[k][f] = y
        continue
    assert I[k][f].count(x) == 1, (k, f, I[k][f])
    I[k][f] = I[k][f].replace(x, y)
# found by a fresh reader: 6 now comes before the culture page, so its script says the words of the pictures plainly;
# the last answer of 16 is as short as its line
assert I[6]['script_zh'][2].startswith('古代中国人认为') and '一颗心' in I[16]['answer'][2]
I[6]['script_zh'][2] = '“心里想”就是用心想一想。'
I[16]['answer'][2] = '他们都有两只手、两只脚。'

# ---- 3 the tone of the test's note ----
n = t['note']
for k, a, b in (('zh', '第五题选做：想做就做，不做也没关系。', '第五题选做：想做的同学可以做。'),
                ('pinyin', 'Dì-wǔ tí xuǎnzuò: xiǎng zuò jiù zuò, bú zuò yě méi guānxi.', 'Dì-wǔ tí xuǎnzuò: xiǎng zuò de tóngxué kěyǐ zuò.'),
                ('en', 'Question 5 is your choice (选做): do it only if you want to. It is fine to leave it out.',
                 'Question 5 is your choice (选做): try it if you would like to.')):
    assert n[k].count(a) == 1, k
    n[k] = n[k].replace(a, b)
save('content_b1.json', d, 1)

# ---- the unit's curriculum file ----
v = load('vcaa/units/b1u04.json')
LIST = r'(this unit items? )(\d+(?:(?:, |–| and )\d+)*)'
renum = lambda s: re.sub(LIST, lambda m: m[1] + nums(m[2]), s)
for e in v['exercise_map']:
    e['n'] = mv(e['n'])
for e in v['exercise_map'] + v['exercise_path']:
    if e.get('builds_on'):
        e['builds_on'] = renum(e['builds_on'])
v['exercise_map'].sort(key=lambda e: e['n'])
M = {e['n']: e for e in v['exercise_map']}
M[7]['builds_on'] = 'this unit word list (左手, 右手); B1U3 item 20 (the colour survey of four classmates)'
M[9]['builds_on'] = 'the 课文 (大, 小, 长 used to describe) and 《我的弟弟》'
w = v['writing_table_v3']
w['parts'] = [
    'Saturday 1, core about 110 minutes: review, chant, body words, items 1 and 2; cards 头 手 大 小 长 很; items 3, 4, 6, 7. Home: day 1.',
    'Saturday 2, core about 100 minutes: cards 什 么 们; the text 这是我; items 9 to 14. Home: days 2, 3 and 4.',
    'Saturday 3, core about 105 minutes: items 16, 18, 19, 21, 22, 23, 25 with the speaking model, the test. In class 21 and 23 are '
    'outline drawings; the written answers of 21, the colouring and the last sentence of 19 go home. Home: day 5 and I can.']
L = v['level_marks']
L['about'] = ('John, 29 Dec 2026, on version 2: must-do carries no mark; 选做 has one label and a light frame; the skill stands in the section '
              'headings (exercises.sections); the exercises a child can do alone are listed on the teacher page only (solo stays in the data). '
              '选做: a second practice of the same skill, open writing, a longer role play. Every listening item is must-do.')
L['optional'] = sorted(i['n'] for i in ex['items'] if i['stream'] == 'L')
L['solo'] = sorted(i['n'] for i in ex['items'] if i.get('solo'))
assert L['optional'] == [5, 8, 15, 17, 20, 24] and L['solo'] == [2, 3, 5, 8, 10, 11, 12, 13, 17, 23, 24]
c = L['changed_from_the_plan']
c['24 optional'] = c['24 optional'].replace('items 4, 14 and 19', 'items 10, 14 and 19')
c['身 体 毛'] = c['身 体 毛'].replace('instructions of 2 and 7', 'instructions of 2 and 4')
c['17 on her own'] = c.pop('17 pencil')
c['24 on her own'] = c.pop('24 pencil')
c = {k.replace('on her own', 'alone'): x for k, x in c.items()}
L['changed_from_the_plan'] = c
save('vcaa/units/b1u04.json', v, 1)

# ---- the other units' notes that name an exercise of this unit ----
for x in sorted(os.listdir(os.path.join(TB, 'vcaa/units'))):
    if x == 'b1u04.json' or not x.endswith('.json'):
        continue
    p = os.path.join(TB, 'vcaa/units', x)
    s = open(p, encoding='utf-8').read()

    def seg(m):
        return re.sub(r'(?<=item )\d+|(?<=items )\d+(?:–\d+)?', lambda k: nums(k[0]), m[0])
    r = re.sub(r'B1U4 (?:(?!this unit|B\dU\d)[^";])*', seg, s)
    if r != s:
        print(x, [a for a, b in zip(re.findall(r'B1U4[^";]*', r), re.findall(r'B1U4[^";]*', s)) if a != b])
        open(p, 'w', encoding='utf-8').write(r)

# ---- the pictures: the new numbers; the 手足 stand-in and the request for its redraw ----
p = 'design/book1/illustrations/manifest.json'
man = load(p)
for e in man['images']:
    if e['unit'] == 4 and e['anchor'].startswith('exercises item '):
        e['anchor'] = re.sub(r'(?<=exercises item )\d+', lambda m: str(mv(m[0])), e['anchor'])
    if e['id'] == 'b1_u04_card_shouzu':
        e.update(alt_zh='明明和哥哥手拉手。', alt_en='Mingming and his older brother hold hands.', characters=['mingming', 'mm_gege'],
                 purpose='Unlabelled picture card for 手足 (exercise 6): the teacher acts the scene, the child points to its picture.',
                 must_show=['Two brothers close in age (8 and 11) walking side by side, holding hands, smiling at each other; '
                            'the older one taller by half a head at most; both plainly children'],
                 must_not_show=['any label, text or speech bubble', 'an adult, or anyone who could be taken for a father',
                                'a toddler', 'a height difference of a head or more'],
                 stand_in='29 Dec 2026: images/b1_u04_card_shouzu.png is cut from b1_u04_culture (Mingming and his brother). The first '
                          'picture read as father and child (Gemini, report 25); it is kept in images_before_retouch. Redraw wanted.')
        a = e['prompt']
        i, j = a.index('Characters (draw exactly as described):'), a.index('Plain soft background. Absolutely no text')
        e['prompt'] = (a[:i] + "Characters (draw exactly as described): Mingming, an 8-year-old Australian boy of mixed Chinese and Anglo-Australian "
                       'heritage, light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, wearing a sunny-yellow '
                       "crew-neck T-shirt, an open navy zip hoodie, navy shorts and white sneakers; Mingming's older brother, an 11-year-old boy "
                       'with the same light warm-tan skin, slightly wavy dark-brown hair, a round childlike face, narrow shoulders, wearing a grey '
                       'hoodie, dark shorts and sneakers. The brother is taller by half a head at most: the top of Mingming\'s head reaches his '
                       "brother's eyes. Both are plainly primary-school children. Scene: the two brothers walk side by side, holding hands, and smile "
                       'at each other, full figures, seen from the front. ' + a[j:])
        e['negative_prompt'] += ', adult, father, parent, teenager with adult build, toddler, large height difference, broad shoulders, long trousers on a tall figure'
save(p, man, 1)
print('ok')
