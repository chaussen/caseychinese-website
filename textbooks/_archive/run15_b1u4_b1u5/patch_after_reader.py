#!/usr/bin/env python3
"""B1U4 and B1U5 after a fresh reader did every exercise with no answers (30 Dec 2026). Runs after the two unit patches."""
import json
import os

TB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(TB, 'content_b1.json')
d = json.load(open(P, encoding='utf-8'))
units = d['bands'][0]['units']


def blocks(n):
    return {b['type']: b for b in units[n - 1]['blocks']}


def swap(x, k, a, b):
    assert x[k].count(a) == 1, (k, a, x[k])
    x[k] = x[k].replace(a, b)


A, B = blocks(4), blocks(5)
for u in (A, B):          # 改写 reads as "rewrite in other words"; the last test question had nothing "below" it
    t = json.dumps(u['take_home'], ensure_ascii=False)
    assert t.count('个字改写三遍') == 2
    t = t.replace('个字改写三遍', '个字改成写三遍').replace(' gè zì gǎi xiě sān biàn', ' gè zì gǎi chéng xiě sān biàn').replace(' gè zì gǎixiě sān biàn', ' gè zì gǎi chéng xiě sān biàn')
    u['take_home'].clear(); u['take_home'].update(json.loads(t))
    q = u['unit_test']['parts'][4]
    swap(q, 'prompt_zh', '写在下面', '写在这一页下面'); swap(q, 'prompt_pinyin', 'xiě zài xiàmiàn', 'xiě zài zhè yí yè xiàmiàn')
    swap(q, 'prompt_en', 'write a sentence with it below.', 'write a sentence with it at the bottom of this page.')

# unit 4
A['activity']['minimum'] = {'zh': '每个同学说一句话。', 'en': 'Every child says one sentence.'}
swap(A['extension']['writing_task'], 'en', ': what is he like now, and what does he say to his big brother?', ': what is he like now?')

# unit 5
B['review']['find_task'] = {'zh': '想一想：上一课哪些字有单人旁？圈出来，读一遍。', 'pinyin': 'Xiǎng yi xiǎng: shàng yí kè nǎxiē zì yǒu dānrénpáng? Quān chūlai, dú yí biàn.',
                            'en': 'Think back: which characters from the last unit have 亻 on the left? Circle them and read them aloud.'}
W = {c['character']: c for c in B['characters_core']['cards']}
swap(W['马']['etymology'], 'en', W['马']['etymology']['en'].split('. ')[1], 'Written quickly for hundreds of years, the four legs became the one flat stroke at the bottom.'.rstrip('.') + '.')
swap(W['爱']['etymology'], 'en', 'The modern 爱 replaces the foot with 友, the 友 of 朋友.', 'The modern 爱 has lost its heart and has 友 at the bottom, the 友 of 朋友.')
E = {i['n']: i for i in B['exercises']['items']}
E[3].update(prompt_zh='看一看：这些字以前长什么样？再把字和意思连起来。', prompt_pinyin='Kàn yi kàn: zhèxiē zì yǐqián zhǎng shénme yàng? Zài bǎ zì hé yìsi lián qǐlai.',
            prompt_en='These characters began as pictures. Look at the pictures, then match each character to its meaning. The meanings are in the same order as the pictures.')
E[7].update(prompt_zh='听老师读，指一指：妈，还是马？', prompt_pinyin='Tīng lǎoshī dú, zhǐ yi zhǐ: Mā, háishi mǎ?', prompt_en='Listen. Which word do you hear? Point to 妈 or 马.')
for k in (1, 2):
    E[10]['stem_zh'][k] = E[10]['stem_zh'][k].replace('里面有', '有'); E[10]['stem_pinyin'][k] = E[10]['stem_pinyin'][k].replace('Lǐmiàn yǒu', 'Yǒu')
swap(E[10]['answer_note'], 'zh', '“友”自己也算“里面有友”。', '“友”自己也算有“友”。')
E[16].update(prompt_zh='读课文，回答问题。', prompt_pinyin='Dú kèwén, huídá wèntí.', prompt_en='Read the text, then answer the questions.')
swap(E[21], 'prompt_en', ' Then find your own animal.', '')
swap(E[26], 'prompt_en', '一只还是一条？为什么？', '一只还是一条？')
w = B['extension']['writing_task']
swap(w, 'zh', '它的耳朵、尾巴是什么样的？', '它的耳朵、尾巴和毛是什么样的？')
if w.get('pinyin'):
    swap(w, 'pinyin', 'ěrduo, wěiba shì', 'ěrduo, wěiba hé máo shì')
swap(w, 'en', 'its ears and tail, and what', 'its ears, tail and coat, and what')
q = {p['n']: p for p in B['unit_test']['parts']}
q[1]['words'][3:5] = [{'answer': '这是', 'answer_pinyin': 'zhè shì', 'en': 'this is'}, {'answer': '那是', 'answer_pinyin': 'nà shì', 'en': 'that is'}]
q[1]['must_write'] = ['小', '马', '大', '牛', '朋友', '这', '那', '是']
q[2]['must_write'].remove('爸')
q[2]['cues'][1] = {'zh': '明明爱马。用“他”写一句话。', 'pinyin': 'Míngming ài mǎ. Yòng “tā” xiě yí jù huà.', 'en': 'Mingming loves horses. Say so, and start with ‘he’.'}
q[2]['answer'][1] = '他爱马。'
q[3]['rows'][3] = ['白色', '黑色', '绿色']; q[3]['rows'][4] = ['尾巴', '动物', '知道']
q[3]['script_zh'][3] = q[3]['answer'][3] = '绿色'
for x in q[4]['pairs']:
    if x['left'] == '这是我的好朋友。': x.update(left='我们都爱小鸟。', right='We all love little birds.')
    if x['left'] == '那是谁的马？': x.update(left='你家有没有猫？', right='Do you have a cat at home?')
with open(P, 'w', encoding='utf-8') as f:
    f.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
print('ok')
