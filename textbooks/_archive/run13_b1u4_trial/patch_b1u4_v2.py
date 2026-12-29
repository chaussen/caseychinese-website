#!/usr/bin/env python3
"""Version 2 of the B1U4 trial (hand-off 28, §3, 4, 5, 8). Run once on commit ee607ae, then build_backmatter twice.

  - the picture match (用什么做) moves from 6 to 2: 1, 6, 2, 3, 4, 5, 7 ... become 1 to 7; 7 to 25 keep their numbers
  - stream "L" marks the 选做 exercises, solo the ones a child can do quietly without the teacher (铅笔)
  - words changed so that every character the class reads is met in the text or a must-do exercise (身 体 毛)
"""
import json
import os
import re

TB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OPTIONAL = {6, 8, 12, 17, 20, 24}
SOLO = {2, 3, 4, 5, 6, 9, 10, 12, 17, 23, 24}
MOVE = {1: 1, 6: 2, 2: 3, 3: 4, 4: 5, 5: 6}


def load(p):
    with open(os.path.join(TB, p), encoding='utf-8') as f:
        return json.load(f)


def save(p, d, indent):
    with open(os.path.join(TB, p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=indent)
        f.write('\n')


doc = load('content_b1.json')
U = doc['bands'][0]['units'][3]
ex = next(b for b in U['blocks'] if b['type'] == 'exercises')
assert not any('solo' in i for i in ex['items']), 'already patched'
for i in ex['items']:
    i['n'] = MOVE.get(i['n'], i['n'])
ex['items'].sort(key=lambda i: i['n'])
I = {i['n']: i for i in ex['items']}
for n, i in I.items():
    i['stream'] = 'L' if n in OPTIONAL else 'core'
    if n in SOLO:
        i['solo'] = True

assert I[2]['label_zh'] == '用什么做'
I[2].update({
    'prompt_zh': '我们的身体能做什么？看图，连一连。',
    'prompt_pinyin': 'Wǒmen de shēntǐ néng zuò shénme? Kàn tú, lián yi lián.',
    'prompt_en': 'What can our body do? Look at the pictures and match each part to what it does.',
    'pairs': [
        {'left': '眼睛', 'left_pinyin': 'yǎnjing', 'icon': 'eye', 'right': '看 kàn · look'},
        {'left': '耳朵', 'left_pinyin': 'ěrduo', 'icon': 'ear', 'right': '听 tīng · listen'},
        {'left': '嘴', 'left_pinyin': 'zuǐ', 'icon': 'mouth', 'right': '说 shuō · speak'},
        {'left': '手', 'left_pinyin': 'shǒu', 'icon': 'hand', 'right': '写 xiě · write'},
        {'left': '脚', 'left_pinyin': 'jiǎo', 'icon': 'foot', 'right': '走 zǒu · walk'}]})
I[2]['order'] = [1, 3, 0, 4, 2]          # no word stands beside its own action
I[3]['order'] = [4, 5, 0, 1, 2, 3]       # the meanings in the order of the pictures, as printed before the move
I[2]['answer_note']['en'] = ('A child on a first visit can do items 1 and 2 with no earlier characters: the pictures, the Pinyin and '
                             'the English carry them. ' + I[2]['answer_note']['en'])
I[2]['answer_note']['zh'] = '第一次来的同学也能做第一题和第二题。' + I[2]['answer_note']['zh']



def sub(n, field, old, new):
    x = I[n][field]
    t = '\n'.join(x) if isinstance(x, list) else x
    assert t.count(old) == 1, (n, field, old)
    t = t.replace(old, new)
    I[n][field] = t.split('\n') if isinstance(x, list) else t


# what the fresh reader found on 29 Dec 2026
I[1]['options_en'] = ['clap your hands', 'touch your nose', 'hand up', 'wiggle your feet', 'touch your head', 'point to your ears']
sub(1, 'prompt_pinyin', 'tīng dào', 'tīngdào')
sub(4, 'prompt_en', 'on the character cards.', 'on the character cards at the start of this unit.')
sub(5, 'prompt_zh', '（每个用一次）', '（每个字用一次）')
sub(5, 'prompt_pinyin', '(měi gè yòng yí cì)', '(měi gè zì yòng yí cì)')
sub(7, 'prompt_zh', '是什么？', '是身体的哪一部分？')
sub(7, 'prompt_pinyin', 'shì shénme?', 'shì shēntǐ de nǎ yí bùfen?')
sub(8, 'prompt_zh', '答案是身体上的。', '答案是身体的一部分。')
sub(8, 'prompt_pinyin', "dá'àn shì shēntǐ shàng de.", "dá'àn shì shēntǐ de yí bùfen.")
I[9].update({'prompt_zh': '看图，想一想课文里怎么说，选一个字抄一抄：只（用两次）、个（用两次）、张（用一次）。',
             'prompt_pinyin': 'Kàn tú, xiǎng yi xiǎng kèwén lǐ zěnme shuō, xuǎn yí gè zì chāo yi chāo: zhī (yòng liǎng cì), gè (yòng liǎng cì), zhāng (yòng yí cì).',
             'prompt_en': 'Look at the picture and remember how the text says it. Copy one character into each box: 只 twice, 个 twice and 张 once.'})
I[9]['answer_note']['zh'] += '有人也说“一只鼻子”；这一课用课文里的“一个鼻子”。'
I[9]['answer_note']['en'] += ' Some speakers say 一只鼻子; here it is 一个鼻子, as in the text.'
I[11]['questions_zh'].append('我也用右手，我们一样！')
I[11]['questions_pinyin'].append('Wǒ yě yòng yòushǒu, wǒmen yíyàng!')
I[13]['prompt_en'] += ' You can see Mingming and Xiaohong in the picture beside the text.'
I[14]['answer_note']['zh'] += '第二个也可以写“你叫什么名字？”，第三个也可以写“这是谁的手？”'
sub(19, 'prompt_zh', '“一样大”“一样长”', '“一样大”或“一样长”')
sub(19, 'prompt_pinyin', '“yíyàng dà” “yíyàng cháng”', '“yíyàng dà” huò “yíyàng cháng”')
sub(23, 'prompt_zh', '画一个有颜色的小怪物，先别', '画一个小怪物，画上颜色，先别')
sub(23, 'prompt_pinyin', 'Huà yí gè yǒu yánsè de xiǎo guàiwu, xiān', 'Huà yí gè xiǎo guàiwu, huà shàng yánsè, xiān')
test = next(b for b in U['blocks'] if b['type'] == 'unit_test')['parts'][4]
assert test['prompt_en'].count('in the space below') == 1
test['prompt_en'] = test['prompt_en'].replace('in the space below', 'in the white space under this box')
a, b = '他的鼻子很长，嘴很小。', 'Tā de bízi hěn cháng, zuǐ hěn xiǎo.'
assert a in I[21]['stem_zh'] and b in I[21]['stem_pinyin']
I[21]['stem_zh'] = I[21]['stem_zh'].replace(a, a + '他身上的毛是红色的。')
I[21]['stem_pinyin'] = I[21]['stem_pinyin'].replace(b, b + ' Tā shēnshang de máo shì hóngsè de.')
I[21]['prompt_en'] = 'Read about Datou (Big Head), the class puppet. Draw him in colour, then answer the questions.'
# a pencil item asks for nothing that needs the teacher or a partner
assert I[17]['prompt_zh'].endswith('不对的，说一说怎么改。') and I[17]['prompt_pinyin'].endswith('shuō yi shuō zěnme gǎi.')
I[17]['prompt_zh'] = I[17]['prompt_zh'].replace('说一说怎么改', '想一想怎么改')
I[17]['prompt_pinyin'] = I[17]['prompt_pinyin'].replace('shuō yi shuō zěnme gǎi', 'xiǎng yi xiǎng zěnme gǎi')
I[17]['prompt_en'] = 'Some of these sentences are silly! Choose 对 (true) or 不对 (false). Then think how to put each silly one right.'
assert I[5]['prompt_en'].endswith('Then read the sentences aloud.')
I[5]['prompt_en'] = I[5]['prompt_en'].replace('Then read the sentences aloud.', 'Then read the sentences to yourself.')
c = '(your sentences in item 24 can help)'
assert c in I[25]['prompt_en']
I[25]['prompt_en'] = I[25]['prompt_en'].replace(c, '(if you did item 24, your sentences can help)')
save('content_b1.json', doc, 1 if open(os.path.join(TB, 'content_b1.json'), encoding='utf-8').readlines()[1].startswith(' "') else 2)

v = load('vcaa/units/b1u04.json')


def renum(s):
    return re.sub(r'(this unit items? )(\d+)', lambda m: m[1] + str(MOVE.get(int(m[2]), int(m[2]))), s)


for e in v['exercise_map']:
    e['n'] = MOVE.get(e['n'], e['n'])
    e['builds_on'] = renum(e['builds_on'])
v['exercise_map'].sort(key=lambda e: e['n'])
for e in v['exercise_map']:
    if e['n'] == 2:
        e['builds_on'] = 'item 1 (the body parts just heard and touched); B1U1 instructions 看, 听, 说, 写'
for e in v['exercise_path']:
    if 'this unit item' in e['builds_on']:
        e['builds_on'] = renum(e['builds_on'])
    if 'now what each body part does' in e['builds_on']:
        e['builds_on'] = 'this unit item 1 (the body parts just heard and touched); B1U1 instructions 看, 听, 说, 写'
w = v['writing_table_v3']
w['time_note'] = ('John, 29 Dec 2026: a Saturday class is 3 hours with about 2 hours of real teaching; the core closes within that and '
                  'leaves room. Planned as three Saturdays (hand-off 28, §2, not signed yet). All minutes are estimates, not yet tried in class. '
                  'No weeks, terms or year levels on the student pages.')
w['parts'] = [
    'Saturday 1, core about 105 minutes: review, chant, body words, items 1 and 2; cards 头 手 大 小 长 很; items 3, 5, 7, 11. Home: day 1.',
    'Saturday 2, core about 110 minutes: cards 什 么 们; the text 这是我; items 4, 9, 10, 13, 14, 15. Home: days 2, 3 and 4.',
    'Saturday 3, core about 110 minutes: items 16, 18, 19, 21, 22, 23, 25 with the speaking model, the test. Home: day 5 and I can.']
w['time_total'] = 'Core about 5 and a half hours, 选做 and the rest about 2 hours (estimates).'
v['level_marks'] = {
    'about': 'Hand-off 28, §3 and §8. 选做: a second practice of the same skill, open writing, a longer role play. 铅笔: the child '
             'needs no teacher. Every listening item is must-do.',
    'optional': sorted(OPTIONAL), 'solo': sorted(SOLO),
    'changed_from_the_plan': {
        '25 must-do': 'It is the only longer speaking task and the one the self-check line 我会说四句话 asks for.',
        '24 optional': 'Open writing; 你们 and the unit characters are written in items 4, 14 and 19. A quick child does it while the others finish the drawing.',
        '17 pencil': 'Short sentences to read and tick; nothing to ask the teacher.',
        '24 pencil': 'The frames, the example and the child\'s own drawing carry it, and every character asked for is one the '
                     'child can write; it is what a quick child does alone on Saturday 3.',
        '身 体 毛': '身体 stood only in 17 and 20, 毛 only in 17; now also in the instructions of 2 and 7 and in the reading of 21.'},
    'core_sentence_frames': ['这是|叫什么', '有[一两二三四五六七八九十]*[只个张]', '的[^，。？]{1,3}(很|大|小|长)', '不长|不大|不小']}
save('vcaa/units/b1u04.json', v, 1)
print('ok')

# the other units' notes that name an exercise of this unit, and the picture that belongs to old item 2
for p in ['vcaa/units/' + x for x in sorted(os.listdir(os.path.join(TB, 'vcaa/units')))]:
    s = open(os.path.join(TB, p), encoding='utf-8').read()
    t = re.sub(r'(B1U4 [^";]*?item )(\d+)\b', lambda m: m[1] + str(MOVE.get(int(m[2]), int(m[2]))), s)
    t = t.replace('B1U4 item 16 (小心) and item 4 (洗手)', 'B1U4 item 16 (小心) and item 5 (洗手)') if 'and item 4 (洗手)' in t else t
    if t != s:
        print(p, [x for x in re.findall(r'B1U4 [^"]*?item \d+[^"]{0,30}', t)][:12])
        open(os.path.join(TB, p), 'w', encoding='utf-8').write(t)
p = 'design/book1/illustrations/manifest.json'
s = open(os.path.join(TB, p), encoding='utf-8').read()
a = 'exercises item 2 (old drawings of 目 耳 手 足 人 口)'
assert s.count(a) == 1
open(os.path.join(TB, p), 'w', encoding='utf-8').write(s.replace(a, a.replace('item 2', 'item 3')))
