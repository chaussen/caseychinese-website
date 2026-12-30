#!/usr/bin/env python3
"""B1U4, version 5, on the layout of the two page samples John passed on 30 Dec 2026. Run once on the content of 9643516.

1 no line on a student page says how to use the page or how to study (John's iron rule): such lines go to the teacher page;
2 颜 毛 位 只 耳 all stand in the core pages, so they are 会认字 everyone reads, in the 拓展 frame of that section;
3 the homework, the test and the optional writing follow; 只写三遍 (read as the measure word 只) is gone.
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
if 'note' not in B['unit_test']:
    sys.exit('already run')

# ---- review, chant ----
B['review']['find_task'] = {
    'zh': '想一想：上一课哪些字只有两笔？圈出来，读一遍。',
    'en': 'Think back: which characters from the last unit have only two strokes? Circle them and read them aloud.',
    'pinyin': 'Xiǎng yi xiǎng: shàng yí kè nǎxiē zì zhǐ yǒu liǎng bǐ? Quān chūlai, dú yí biàn.'}
f = B['recite']['follow_along']
f[:] = [{'zh': '一边读，一边做动作。', 'en': 'Say it and do the actions.'}, f[1]]

# ---- 会认字 in the 拓展 frame: two words on each card, a meaning that fits it ----
X = {c['character']: c for c in B['extension']['cards']}
X['毛']['compounds'] = [{'word': '长毛', 'pinyin': 'cháng máo', 'meaning_en': 'long fur'}, {'word': '羽毛', 'pinyin': 'yǔmáo', 'meaning_en': 'feathers'}]
X['颜']['short_en'] = '(in 颜色) colour'
X['位']['short_en'] = '(counts people)'
X['只']['short_en'] = '(counts hands, animals …); only'

# ---- exercises ----
E = {i['n']: i for i in B['exercises']['items']}
swap(E[1], 'prompt_en', ' Then a child leads.', '')
swap(E[4], 'prompt_en', ' Then point to it on yourself.', '')
E[8]['prompt_zh'] = '把平时不写字的那只手画下来，在手心画一颗红色的心，再把句子补完整。'
E[8]['prompt_pinyin'] = 'Bǎ píngshí bù xiě zì de nà zhī shǒu huà xiàlai, zài shǒuxīn huà yì kē hóngsè de xīn, zài bǎ jùzi bǔ wánzhěng.'
E[8]['prompt_en'] = 'Draw the hand you do not write with. Draw a red heart in the palm. Is it your left hand or your right hand? Finish the sentence.'
swap(E[9], 'prompt_en', ' You can see Mingming and Xiaohong in the picture beside the text.', '')
swap(E[11], 'prompt_en', ' Then read the sentences to yourself.', '')
swap(E[12], 'prompt_zh', '看图，想一想课文里怎么说，选一个字抄一抄：', '看图，选一个字抄一抄：')
swap(E[12], 'prompt_pinyin', 'Kàn tú, xiǎng yi xiǎng kèwén lǐ zěnme shuō, xuǎn yí gè zì', 'Kàn tú, xuǎn yí gè zì')
swap(E[12], 'prompt_en', 'Look at the picture and remember how the text says it. Copy', 'Look at the picture. Copy')
swap(E[13], 'prompt_en', " Notice that there is no word for 'is' in these sentences.", '')
E[19]['prompt_zh'] = '第一句是例子。照第十八题比的，写第二、第三句：你们的手、脚、头发一样不一样？第四句写家里人。把整句写在格子里。'
E[19]['prompt_pinyin'] = ('Dì-yī jù shì lìzi. Zhào dì-shíbā tí bǐ de, xiě dì-èr, dì-sān jù: nǐmen de shǒu, jiǎo, tóufa yíyàng bu yíyàng? '
                          'Dì-sì jù xiě jiā lǐ rén. Bǎ zhěng jù xiě zài gézi lǐ.')
E[19]['prompt_en'] = ('Sentence 1 is the example. Write sentences 2 and 3 about what you and your partner compared in item 18: hands, feet or hair. '
                      'Write sentence 4 about you and someone at home. Write each whole sentence in the boxes.')
swap(E[23], 'prompt_zh', '先别给同学看。自己写上“头”和“手”，别的看着抄。', '先别给同学看。再写上身体各部分的名字。')
swap(E[23], 'prompt_pinyin', 'Zìjǐ xiě shàng “tóu” hé “shǒu”, biéde kànzhe chāo.', 'Zài xiě shàng shēntǐ gè bùfen de míngzi.')
swap(E[23], 'prompt_en', ' Label its parts. Write 头 and 手 on your own; copy the others from the box.', ' Then label its parts.')
swap(E[24], 'prompt_en', " For 'two' use 两, as Datou does.", '')
swap(E[25], 'prompt_en', ' (if you did item 24, your sentences can help)', '')

# ---- homework ----
rw = next(x for x in B['take_home']['tracks'] if x['stream'] == 'read_write')['days']
rw[0]['choice'] = {'zh': '上面五个字改写三遍，再把耳、毛、位各写三遍。',
                   'en': 'Write the five characters above three times each instead, then 耳, 毛 and 位 three times each.',
                   'pinyin': 'Shàngmiàn wǔ gè zì gǎi xiě sān biàn, zài bǎ ěr, máo, wèi gè xiě sān biàn.'}
rw[1]['choice'] = {'zh': '上面四个字改写三遍，再把颜、只各写三遍。',
                   'en': 'Write the four characters above three times each instead, then 颜 and 只 three times each.',
                   'pinyin': 'Shàngmiàn sì gè zì gǎi xiě sān biàn, zài bǎ yán, zhī gè xiě sān biàn.'}
swap(rw[4], 'task_zh', '“头发”可以看着书抄，不会写的字可以写拼音。', '')
swap(rw[4], 'task_pinyin', ' “Tóufa” kěyǐ kànzhe shū chāo, bú huì xiě de zì kěyǐ xiě pīnyīn.', '')
swap(rw[4], 'task_en', ' Copy 头发 from the book, and use Pinyin for any character you cannot write yet.', '')

c = next(c for c in B['characters_core']['cards'] if c['character'] == '们')
c['example_sentence'] = {'zh': '你们好！我们是同学。', 'pinyin': 'Nǐmen hǎo! Wǒmen shì tóngxué.', 'en': 'Hello, everyone! We are classmates.'}

# ---- 拓展 ----
x = B['extension']
rc = x['radical_corner']
swap(rc, 'explain_zh', '看到“口”，先想一想：这个字和嘴有没有关系？', '')
swap(rc, 'explain_en', ' When you meet a 口, ask yourself first whether the character has anything to do with the mouth.', '')
x['reading']['after_tasks'].insert(2, {'zh': '小明天天做什么？', 'en': 'What does Xiaoming do every day?'})
x['writing_task']['cells'] = 48

# ---- the test ----
t = B['unit_test']
del t['note']
q = {p['n']: p for p in t['parts']}
swap(q[5], 'prompt_zh', '用拓展字“', '用“')
swap(q[5], 'prompt_pinyin', 'Yòng tuòzhǎn zì “', 'Yòng “')
q[5]['prompt_en'] = 'Choose one of 颜, 毛, 位, 只 and 耳 and write a sentence with it below.'
save('content_b1.json', d)

# ---- the unit's curriculum file ----
v = load('vcaa/units/b1u04.json')
swap(v, 'take_home_intent', 'A student who takes the 选做 swap', 'A student who takes the 拓展 swap')
swap(v, 'take_home_intent', 'the five 拓展字 instead', 'the five characters of the 拓展 frame instead')
w, L = v['writing_table_v3'], v['level_marks']
swap(w, 'choice_note', 'Writing the 拓展字 is decided', 'Writing the characters of the 拓展 frame (last row of 会认字; everyone reads them) is decided')
L['about'] = ('John, 29 and 30 Dec 2026: what everyone does carries no mark; what is there for more stands on the pale green ground with the one word 拓展, explained once '
              'in the front matter, and no line on a page says how to use it. stream "L" is that level in the data. A heading (exercises.sections) stands only over two exercises '
              'or more and names the action. The exercises a child can do alone are listed on the teacher page only (solo stays in the data). At this level: a second practice of the '
              'same skill, open writing, a longer role play. Every listening item is for everyone.')
save('vcaa/units/b1u04.json', v)
print('ok')
