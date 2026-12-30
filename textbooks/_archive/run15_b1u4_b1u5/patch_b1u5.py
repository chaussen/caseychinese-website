#!/usr/bin/env python3
"""Book 1 Unit 5 on writing table V3, in the layout John passed on 30 Dec 2026 ("i am fine with current layout and style … now go ahead
with u4u5"). Run once on the content patch_b1u4_v5.py leaves, then pinyin_sync --fix, then build_backmatter.py twice for every book.

Written: 马 牛 朋 友 爱 他 她 这 那 (table V3). 拓展 frame of 会认字: 鱼 狗 猫 鸟. Read: the 17 of READ. Characters of the optional reading: 草 毛 院 慢.
Every other unit's text stays as it is; the review lists of Unit 6 and Unit 8 and the back matter are generated and follow.
"""
import copy
import json
import os
import re
import sys

TB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load(p):
    with open(os.path.join(TB, p), encoding='utf-8') as f:
        return json.load(f)


def save(p, d, indent=1):
    old = open(os.path.join(TB, p), encoding='utf-8').read()
    with open(os.path.join(TB, p), 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, ensure_ascii=False, indent=indent) + ('\n' if old.endswith('\n') else ''))


def swap(x, k, a, b):
    assert x[k].count(a) == 1, (k, a, x[k])
    x[k] = x[k].replace(a, b)


# exercise numbers: old -> new. 2, 8, 11 and 13 are new; 10 takes the place of the old 田字格 item 5
NEW = {1: 1, 2: 4, 3: 3, 4: 6, 5: 10, 6: 7, 7: 5, 8: 12, 9: 14, 10: 15, 11: 9, 12: 16, 13: 19, 14: 17, 15: 18, 16: 21, 17: 20, 18: 22, 19: 24,
       20: 23, 21: 25, 22: 26}

d = load('content_b1.json')
U = d['bands'][0]['units'][4]
B = {b['type']: b for b in U['blocks']}
if 'unit_test' in B:
    sys.exit('already run')

# ------------------------------------------------------------------ key sentences
c = U['core_sentences']
U['core_sentences'] = [
    {'zh': '你家有没有动物？我家有一只猫，还有一条鱼。', 'pinyin': 'Nǐ jiā yǒu méiyǒu dòngwù? Wǒ jiā yǒu yì zhī māo, hái yǒu yì tiáo yú.',
     'en': 'Do you have any animals at home? We have a cat and also a fish.', 'pattern_note_en': '只 for a cat or a bird, 条 for a fish.'},
    c[2], c[3],
    {'zh': '这是小红，她是我的好朋友。', 'pinyin': 'Zhè shì Xiǎohóng, tā shì wǒ de hǎo péngyou.',
     'en': 'This is Xiaohong. She is my good friend.', 'pattern_note_en': '他 for a boy or a man, 她 for a girl or a woman.'}]

# ------------------------------------------------------------------ review
B['review']['find_task'] = {
    'zh': '想一想：上一课哪些字画的是身体？圈出来，读一遍。',
    'en': 'Think back: which characters from the last unit are pictures of a body part? Circle them and read them aloud.',
    'pinyin': 'Xiǎng yi xiǎng: shàng yí kè nǎxiē zì huà de shì shēntǐ? Quān chūlai, dú yí biàn.'}
f = B['recite']['follow_along']
f[:] = [f[1], {'zh': '鹅的毛是什么颜色的？', 'en': 'What colour are the goose’s feathers?'}]


# ------------------------------------------------------------------ character cards
def card(ch, py, en, n, rad, kind, ezh, een, comps, ex):
    return {'character': ch, 'pinyin': py, 'meaning_en': en, 'stroke_count': n, 'radical': rad,
            'etymology': {'kind': kind, 'zh': ezh, 'en': een},
            'compounds': [dict(word=w, pinyin=p, meaning_en=m) for w, p, m in comps],
            'example_sentence': dict(zip(('zh', 'pinyin', 'en'), ex)), 'status': 'W'}


core, ext = B['characters_core'], B['extension']
old = {x['character']: x for x in core['cards'] + ext['cards']}
new = {x['character']: x for x in [
    card('朋', 'péng', '(in 朋友) friend', 8, '月', 'documented',
         '“朋”今天看上去是两个“月”，可是最早画的是两串贝。古人用贝当钱，两串一样多，放在一起叫一朋。后来“朋”就说在一起的人。',
         '朋 looks like two 月 (moons) side by side. It first drew two strings of shells, which people once used as money. The two strings are equal and hang together, and so do friends.',
         [('朋友', 'péngyou', 'friend'), ('好朋友', 'hǎo péngyou', 'a good friend'), ('小朋友', 'xiǎopéngyou', 'child, children')],
         ('小红是我的好朋友。', 'Xiǎohóng shì wǒ de hǎo péngyou.', 'Xiaohong is my good friend.')),
    card('友', 'yǒu', '(in 朋友) friend', 4, '又', 'documented',
         '“友”画的是两只右手，一只在上，一只在下，一起做一件事。',
         '友 draws two right hands, one above the other, working at the same thing. 又, at the bottom, is one of those hands.',
         [('朋友', 'péngyou', 'friend'), ('友好', 'yǒuhǎo', 'friendly'), ('朋友们', 'péngyoumen', 'friends')],
         ('我们都是好朋友。', 'Wǒmen dōu shì hǎo péngyou.', 'We are all good friends.')),
    card('他', 'tā', 'he; him', 5, '亻', 'documented',
         '左边是“亻”，说的是人；右边是“也”。说男孩子、男人，写“他”。',
         '亻 on the left says that it is a person; 也 is on the right. Write 他 for a boy or a man.',
         [('他们', 'tāmen', 'they, them'), ('他的', 'tā de', 'his')],
         ('他是明明，他爱马。', 'Tā shì Míngming, tā ài mǎ.', 'He is Mingming. He loves horses.')),
    card('她', 'tā', 'she; her', 6, '女', 'documented',
         '以前男女都写“他”。一百多年前，有人把“亻”换成“女”，专门用来说女孩子、女人。读音没有变。',
         '他 was once written for everyone. About a hundred years ago a writer put 女 (a woman) in place of 亻, and 她 was born. The two still sound the same.',
         [('她们', 'tāmen', 'they (girls or women)'), ('她的', 'tā de', 'her, hers')],
         ('她是小红，她家有鱼。', 'Tā shì Xiǎohóng, tā jiā yǒu yú.', 'She is Xiaohong. Her family has fish.')),
    card('这', 'zhè', 'this', 7, '辶', 'documented',
         '“这”以前写作“這”，本来的意思是“迎接”，所以有“辶”。后来大家借它来说近的东西。',
         '这 was once written 這. It first meant ‘to go and meet someone’, so it has 辶, walking. Later it was borrowed to point at something near you.',
         [('这个', 'zhège', 'this one'), ('这里', 'zhèlǐ', 'here'), ('这么大', 'zhème dà', 'this big')],
         ('这是我的狗。', 'Zhè shì wǒ de gǒu.', 'This is my dog.')),
    card('那', 'nà', 'that', 6, '阝', 'documented',
         '“那”右边的“阝”说的是人住的地方：这个字本来是一个地方的名字。后来大家借它来说远的东西。',
         '阝 on the right stands for a town: 那 was first the name of a place. Later it was borrowed to point at something further away.',
         [('那个', 'nàge', 'that one'), ('那里', 'nàlǐ', 'there'), ('那些', 'nàxiē', 'those')],
         ('那是谁的猫？', 'Nà shì shéi de māo?', 'Whose cat is that?'))]}
core['cards'] = [new.get(x) or old[x] for x in '马牛朋友爱他她这那']
ext['cards'] = [old[x] for x in '鱼狗猫鸟']


def two(ch, *ws):
    old[ch]['compounds'] = [dict(word=w, pinyin=p, meaning_en=e) for w, p, e in ws] + [k for k in old[ch]['compounds'] if k['word'] not in [w[0] for w in ws]][:1]


two('猫', ('小猫', 'xiǎomāo', 'kitten'), ('白猫', 'báimāo', 'a white cat'))
two('狗', ('小狗', 'xiǎogǒu', 'puppy'), ('大狗', 'dàgǒu', 'a big dog'))
two('鸟', ('小鸟', 'xiǎoniǎo', 'little bird'), ('鸟儿', 'niǎor', 'bird'))
two('鱼', ('小鱼', 'xiǎoyú', 'little fish'), ('大鱼', 'dàyú', 'big fish'))

W = lambda s: [dict(zip(('word', 'pinyin', 'meaning_en'), w.split('|'))) for w in s.split('；')]
READ = [
    ('动', 'dòng', 'to move', '动物|dòngwù|animal；运动|yùndòng|sport', None),
    ('物', 'wù', 'thing', '动物|dòngwù|animal；礼物|lǐwù|a present', '牛, an ox, is on the left.'),
    ('它', 'tā', 'it', '它的|tā de|its；它们|tāmen|they', '它 is for animals and things.'),
    ('尾', 'wěi', 'tail', '尾巴|wěiba|tail；鱼尾|yúwěi|a fish tail', '毛, fur, is inside.'),
    ('巴', 'bā', '(in 尾巴) tail', '尾巴|wěiba|tail；嘴巴|zuǐba|mouth', None),
    ('虫', 'chóng', 'insect, bug', '虫子|chóngzi|a bug；小虫|xiǎochóng|a tiny bug', 'It began as a drawing of a snake.'),
    ('虎', 'hǔ', 'tiger', '老虎|lǎohǔ|tiger；小老虎|xiǎo lǎohǔ|a tiger cub', None),
    ('蛇', 'shé', 'snake', '大蛇|dàshé|a big snake；蛇年|shénián|Year of the Snake', '虫 is on the left.'),
    ('兔', 'tù', 'rabbit', '兔子|tùzi|rabbit；白兔|báitù|a white rabbit', 'The dot is its little tail.'),
    ('羊', 'yáng', 'sheep, goat', '小羊|xiǎoyáng|a lamb；羊毛|yángmáo|wool', 'Two horns at the top.'),
    ('猪', 'zhū', 'pig', '小猪|xiǎozhū|a piglet；猪年|zhūnián|Year of the Pig', '犭 on the left: an animal.'),
    ('鼠', 'shǔ', 'mouse, rat', '老鼠|lǎoshǔ|mouse, rat；鼠年|shǔnián|Year of the Rat', None),
    ('袋', 'dài', 'bag, pocket', '袋鼠|dàishǔ|kangaroo；口袋|kǒudai|pocket', '袋鼠: a “pocket mouse”!'),
    ('条', 'tiáo', '(counts long things)', '一条鱼|yì tiáo yú|one fish；一条蛇|yì tiáo shé|one snake', None),
    ('常', 'cháng', 'often', '常常|chángcháng|often；常来|cháng lái|to come often', None),
    ('知', 'zhī', '(in 知道) to know', '知道|zhīdào|to know；不知道|bù zhīdào|don’t know', None),
    ('道', 'dào', 'way, road', '知道|zhīdào|to know；道路|dàolù|road', None)]
core['recognise_row'] = [x[0] for x in READ]
core['recognise_notes'] = {ch: dict(meaning_en=en, words=W(ws), **({'hint_en': h} if h else {})) for ch, _, en, ws, h in READ}

# ------------------------------------------------------------------ the text: the write characters 他 她 这 那 朋友 stand in it (they did not: 他 她 这)
t = B['text']
tz, tp = t['paragraphs_zh'], t['paragraphs_pinyin']
swap(tz, 1, '我的猫很小，是一只白猫。', '这是我的小白猫。')
swap(tp, 1, 'Wǒ de māo hěn xiǎo, shì yì zhī báimāo.', 'Zhè shì wǒ de xiǎo báimāo.')
swap(tz, 3, '王老师家有两只小鸟。', '那两只小鸟是王老师家的。')
swap(tp, 3, 'Wáng lǎoshī jiā yǒu liǎng zhī xiǎoniǎo.', 'Nà liǎng zhī xiǎoniǎo shì Wáng lǎoshī jiā de.')
swap(tz, 4, '小红家有鱼，还有一只小虫子。', '这是小红，她家有鱼，还有一只小虫子。')
swap(tp, 4, 'Xiǎohóng jiā yǒu yú, hái yǒu yì zhī xiǎo chóngzi.', 'Zhè shì Xiǎohóng, tā jiā yǒu yú, hái yǒu yì zhī xiǎo chóngzi.')
swap(tz, 4, '小红说：', '她说：')
swap(tp, 4, 'Xiǎohóng shuō:', 'Tā shuō:')
swap(tz, 5, '我还爱马。马很大很大，会走会跑。', '我和爸爸都爱马。他说：“马很大，会走会跑。”')
swap(tp, 5, 'Wǒ hái ài mǎ. Mǎ hěn dà hěn dà, huì zǒu huì pǎo.', 'Wǒ hé bàba dōu ài mǎ. Tā shuō: “Mǎ hěn dà, huì zǒu huì pǎo.”')

# ------------------------------------------------------------------ exercises
its = {NEW[i['n']]: i for i in B['exercises']['items']}
its[2] = {
    'n': 2, 'kind': 'match', 'label_zh': '小动物和什么', 'prompt_zh': '看图，想一想，连一连。', 'prompt_pinyin': 'Kàn tú, xiǎng yi xiǎng, lián yi lián.',
    'prompt_en': 'Look at the pictures. Match each animal to what goes with it.',
    'pairs': [
        {'left': '鸟', 'left_pinyin': 'niǎo', 'pic': 'b1_u05_card_niao_bird', 'right': '飞 fēi · fly'},
        {'left': '马', 'left_pinyin': 'mǎ', 'pic': 'b1_u05_card_ma_horse', 'right': '跑 pǎo · run'},
        {'left': '鱼', 'left_pinyin': 'yú', 'pic': 'b1_u05_card_yu_fish', 'right': '水 shuǐ · water'},
        {'left': '猫', 'left_pinyin': 'māo', 'pic': 'b1_u05_card_mao_cat', 'right': '吃鱼 chī yú · eat fish'},
        {'left': '牛', 'left_pinyin': 'niú', 'pic': 'b1_u05_card_niu_cow', 'right': '牛奶 niúnǎi · milk'}],
    'answer': 'as listed',
    'answer_note': {'zh': '第一次来的同学也能做第一题和第二题。连好，老师说“鸟”，大家说“飞！”，做动作。',
                    'en': 'A child on a first visit can do items 1 and 2 with no earlier characters. Once matched, play call and response: the teacher says 鸟, the class says 飞！ and acts it.'},
    'stream': 'core', 'purpose': 'RM', 'skill': '读写', 'response_ui': 'none', 'solo': True, 'order': [3, 0, 4, 2, 1]}
its[8] = {
    'n': 8, 'kind': 'ask_answer', 'label_zh': '这是谁，那是谁', 'prompt_zh': '指一指同学，问一问：这是谁？那是谁？', 'prompt_pinyin': 'Zhǐ yi zhǐ tóngxué, wèn yi wèn: zhè shì shéi? Nà shì shéi?',
    'prompt_en': 'With a partner, point to a classmate near you, then to one further away. Ask who it is and which animal he or she loves.',
    'questions_zh': ['这是谁？', '那是谁？', '他爱什么动物？／她爱什么动物？'], 'questions_pinyin': ['Zhè shì shéi?', 'Nà shì shéi?', 'Tā ài shénme dòngwù? / Tā ài shénme dòngwù?'],
    'answer': ['这是明明，他是我的同学。', '那是小红，她是我的好朋友。', '他爱马。／她爱小鸟。'],
    'answer_note': {'zh': '答案可以不一样。身边的同学说“这是……”，坐在那边的同学说“那是……”。第十三题写的就是这样的句子。',
                    'en': 'Sample answers. 这是…… for a classmate beside you, 那是…… for one across the room. Item 13 asks for the same kind of sentence in writing.'},
    'stream': 'core', 'purpose': 'SI', 'skill': '听说', 'response_ui': 'none'}
its[10] = {
    'n': 10, 'kind': 'fill_blank', 'label_zh': '找一找，写一写',
    'prompt_zh': '看一看“马、牛、朋、友、爱、他、她、这、那”，找一找，写在田字格里，每个字写一次。',
    'prompt_pinyin': 'Kàn yi kàn “mǎ, niú, péng, yǒu, ài, tā, tā, zhè, nà”, zhǎo yi zhǎo, xiě zài tiánzìgé lǐ, měi gè zì xiě yí cì.',
    'prompt_en': 'Look closely at the nine characters of this unit. Which ones fit each line? Write each character once.',
    'stem_zh': ['画的是动物：＿＿ ＿＿', '里面有“也”：＿＿ ＿＿', '里面有“友”：＿＿ ＿＿', '左边和右边一样：＿＿', '有“走之底”：＿＿', '有“右耳旁”：＿＿'],
    'stem_pinyin': ['Huà de shì dòngwù: ＿＿ ＿＿', 'Lǐmiàn yǒu “yě”: ＿＿ ＿＿', 'Lǐmiàn yǒu “yǒu”: ＿＿ ＿＿', 'Zuǒbian hé yòubian yíyàng: ＿＿',
                    'Yǒu “zǒuzhīdǐ”: ＿＿', "Yǒu “yòu'ěrpáng”: ＿＿"],
    'answer': ['马', '牛', '他', '她', '友', '爱', '朋', '这', '那'],
    'answer_note': {'zh': '同一行里，先写哪个字都可以。“走之底”是“辶”，“右耳旁”是“阝”，字卡上都有。“友”自己也算“里面有友”。写完，九个字都写到了，看得出哪个字还要多写几遍。',
                    'en': 'Any order within a row. 走之底 is 辶 and 右耳旁 is 阝: both are named on the cards. 友 counts for its own row, with 爱. All nine write characters are written once here, so the page shows which one needs more practice.'},
    'stream': 'core', 'purpose': 'WC', 'skill': '读写', 'response_ui': 'blank', 'must_write': ['马', '牛', '朋友', '爱', '他', '她', '这', '那'], 'solo': True}
its[11] = {
    'n': 11, 'kind': 'fill_blank', 'label_zh': '填一个字', 'prompt_zh': '填一填：马、牛、朋、爱、这、那（每个字用一次）',
    'prompt_pinyin': 'Tián yi tián: mǎ, niú, péng, ài, zhè, nà (měi gè zì yòng yí cì)',
    'prompt_en': 'Fill each blank with 马, 牛, 朋, 爱, 这 or 那. Use each one once.',
    'stem_zh': ['＿＿是我的手。', '你看外面，＿＿是谁的狗？', '小猫很＿＿吃鱼。', '＿＿奶是白色的。', '小红是我的好＿＿友。', '＿＿很大，会走，也会跑。'],
    'stem_pinyin': ['＿＿ shì wǒ de shǒu.', 'Nǐ kàn wàimiàn, ＿＿ shì shéi de gǒu?', 'Xiǎomāo hěn ＿＿ chī yú.', '＿＿ nǎi shì báisè de.',
                    'Xiǎohóng shì wǒ de hǎo ＿＿ you.', '＿＿ hěn dà, huì zǒu, yě huì pǎo.'],
    'answer': ['这', '那', '爱', '牛', '朋', '马'],
    'answer_note': {'zh': '自己的手，用“这”；外面的狗，用“那”。', 'en': 'Near things take 这 (my own hand), far ones 那 (a dog outside). Do 牛奶 first if the last line is hard: each character is used once.'},
    'stream': 'core', 'purpose': 'FC', 'skill': '读写', 'response_ui': 'blank', 'must_write': ['马', '牛', '朋', '爱', '这', '那'], 'solo': True}
e = its[12]                      # 他 她 它: chosen before, written now
e.update(kind='fill_blank', response_ui='blank', solo=True, must_write=['他', '她'],
         prompt_zh='填一填：他、她、它（“它”用三次）', prompt_pinyin='Tián yi tián: tā, tā, tā (“tā” yòng sān cì)',
         prompt_en='Fill each blank with 他 (he), 她 (she) or 它 (it, for an animal). You will use 它 three times. All three sound the same: tā.')
for k in ('options', 'options_pinyin'):
    del e[k]
its[13] = {
    'n': 13, 'kind': 'write_sentence', 'label_zh': '这是谁，那是谁', 'prompt_zh': '写一写家里人和朋友。第一句是例子，把整句写在格子里。',
    'prompt_pinyin': 'Xiě yi xiě jiā lǐ rén hé péngyou. Dì-yī jù shì lìzi, bǎ zhěng jù xiě zài gézi lǐ.',
    'prompt_en': 'Write about your family and friends. Sentence 1 is the example. Write each whole sentence in the boxes.',
    'stem_zh': ['这是小红，她是我的好朋友。', '这是＿＿，他是我的＿＿。', '那是＿＿，她爱＿＿。', '我爱＿＿，＿＿也爱我。'],
    'stem_pinyin': ['Zhè shì Xiǎohóng, tā shì wǒ de hǎo péngyou.', 'Zhè shì ＿＿, tā shì wǒ de ＿＿.', 'Nà shì ＿＿, tā ài ＿＿.', 'Wǒ ài ＿＿, ＿＿ yě ài wǒ.'],
    'answer': ['这是小红，她是我的好朋友。', '这是大头，他是我的朋友。', '那是妈妈，她爱小马。', '我爱爸爸，爸爸也爱我。'],
    'answer_note': {'zh': '答案可以不一样。人的名字可以写拼音。写男的用“他”，写女的用“她”；第二句要写男孩子或者男人，第三句写女孩子或者女人。',
                    'en': 'Sample answers. A name may be written in Pinyin. Sentence 2 has 他, so it is about a boy or a man; sentence 3 has 她, so a girl or a woman.'},
    'stream': 'core', 'purpose': 'WS', 'skill': '读写', 'response_ui': 'grid', 'model_first': True, 'pinyin_ok': True,
    'must_write': ['这', '那', '是', '他', '她', '我', '的', '朋友', '爱']}
B['exercises']['items'] = [dict(its[n], n=n) for n in range(1, 27)]
E = {i['n']: i for i in B['exercises']['items']}
for i in E.values():
    if 'follows' in i:
        i['follows'] = NEW[i['follows']]
for n in (9, 15, 19, 20, 24):          # more practice of a skill the class has met, open writing, a second passage
    E[n]['stream'] = 'L'
for n in (3, 5, 14, 15, 20):
    E[n]['solo'] = True
E[15].update(must_write=[], pinyin_ok=True, model_first=True)
E[16].update(must_write=['有', '小', '很', '长'], pinyin_ok=True)
E[18].update(must_write=['小', '手'])
E[19].update(must_write=[])
E[20].update(must_write=[], pinyin_ok=True)
E[21].update(must_write=[])
E[25].update(must_write=['有', '爱'], pinyin_ok=True)
swap(E[15], 'prompt_zh', '照第九题的样子', '照第十四题的样子')
swap(E[15], 'prompt_pinyin', 'Zhào dì-jiǔ tí', 'Zhào dì-shísì tí')
swap(E[15], 'prompt_en', 'Follow item 9:', 'Follow item 14:')
swap(E[15]['answer_note'], 'en', 'item 21', 'item 25')
swap(E[17], 'prompt_en', ' Act it out with picture cards.', '')
swap(E[23]['answer_note'], 'zh', '第二十一题', '第二十五题')
swap(E[23]['answer_note'], 'en', 'Item 21', 'Item 25')
swap(E[26], 'prompt_zh', '第二十一题', '第二十五题')
swap(E[26], 'prompt_pinyin', 'dì-èrshíyī tí', 'dì-èrshíwǔ tí')
swap(E[26], 'prompt_en', 'item 21', 'item 25')
swap(E[26], 'prompt_en', ' If a guess has the wrong tone (mā for 马, máo for 猫), say it back with the right tone.', '')
E[26]['answer_note']['zh'] = '猜的时候声调不对（把“马”说成 mā，把“猫”说成 máo），请写谜语的同学用对的声调再说一遍。' + E[26]['answer_note']['zh']
E[26]['answer_note']['en'] = 'If a guess has the wrong tone (mā for 马, máo for 猫), the writer says it back with the right tone. ' + E[26]['answer_note']['en']
S = lambda n, z, p, e: {'before': n, 'zh': z, 'pinyin': p, 'en': e}
B['exercises']['sections'] = [
    S(2, '读一读：字和词', 'Dú yi dú: zì hé cí', 'Read characters and words'),
    S(6, '听一听，说一说', 'Tīng yi tīng, shuō yi shuō', 'Listen and talk'),
    S(10, '写一写', 'Xiě yi xiě', 'Write'),
    S(16, '读一读：短文和句子', 'Dú yi dú: duǎnwén hé jùzi', 'Read passages and sentences'),
    S(21, '十二生肖', 'Shí’èr shēngxiào', 'The twelve zodiac animals'),
    S(23, '动物谜语', 'Dòngwù míyǔ', 'Animal riddles: listen, write and guess')]

# ------------------------------------------------------------------ 说一说, 这一课我会
B['speaking']['prompt'] = {'zh': '读一读，再说一说你爱的动物。', 'pinyin': 'Dú yi dú, zài shuō yi shuō nǐ ài de dòngwù.',
                           'en': 'Read it aloud. Then talk about an animal you love in the same way.'}
B['i_can']['statements'].append({'zh': '我会自己写“这是我的好朋友”，还会写“那是什么？”', 'en': 'On my own I can write 这是我的好朋友 and 那是什么？',
                                 'pinyin': 'Wǒ huì zìjǐ xiě “zhè shì wǒ de hǎo péngyou”, hái huì xiě “nà shì shénme?”'})

# ------------------------------------------------------------------ one homework sheet
tr = {x['stream']: x['days'] for x in B['take_home']['tracks']}
rw = tr['read_write']
rw[0] = {'day': 1, 'task_zh': '在本子上写马、牛、朋、友、爱，每个字写六遍。', 'task_en': 'In your exercise book write 马, 牛, 朋, 友 and 爱, six times each.',
         'task_pinyin': 'Zài běnzi shàng xiě mǎ, niú, péng, yǒu, ài, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'must_write': ['马', '牛', '朋友', '爱'],
         'choice': {'zh': '上面五个字改写三遍，再把鱼、鸟、狗各写三遍。', 'en': 'Write the five characters above three times each instead, then 鱼, 鸟 and 狗 three times each.',
                    'pinyin': 'Shàngmiàn wǔ gè zì gǎi xiě sān biàn, zài bǎ yú, niǎo, gǒu gè xiě sān biàn.'}}
hf = rw[1]
rw[1] = {'day': 2, 'task_zh': '写他、她、这、那，每个字写六遍。', 'task_en': 'Write 他, 她, 这 and 那, six times each.',
         'task_pinyin': 'Xiě tā, tā, zhè, nà, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'follows': 1, 'must_write': ['他', '她', '这', '那'],
         'choice': {'zh': '上面四个字改写三遍，再把猫写三遍。', 'en': 'Write the four characters above three times each instead, then 猫 three times.',
                    'pinyin': 'Shàngmiàn sì gè zì gǎi xiě sān biàn, zài bǎ māo xiě sān biàn.'}}
rw[2] = dict(hf, day=3)
rw[3] = {'day': 4, 'task_zh': '不看书，写两句话，写一写你的好朋友。每一句都用“他”或者“她”。',
         'task_en': 'Close the book and write two sentences about a good friend. Use tā in both: the right one for a boy or a girl.',
         'task_pinyin': 'Bú kàn shū, xiě liǎng jù huà, xiě yi xiě nǐ de hǎo péngyou. Měi yí jù dōu yòng “tā” huòzhě “tā”.',
         'purpose': 'HW', 'must_write': ['他', '她', '是', '我', '的', '好', '朋友', '爱'], 'answer': ['她是我的好朋友。', '她爱马。']}
rw[4].update(must_write=['我', '爱', '你'], pinyin_ok=True, answer=['小狗，你很大，你的头也很大。', '我爱你！'])

# ------------------------------------------------------------------ 拓展
rc = ext['radical_corner']
swap(rc, 'explain_zh', '看到“犭”，可以先想想：这个字是不是跟动物有关？', '')
rc['explain_en'] = rc['explain_en'].split(' When you meet')[0]
X = lambda ch, py, en, w, wp, we: dict(character=ch, pinyin=py, meaning_en=en, word=w, word_pinyin=wp, word_en=we)
r = ext['reading']
r.update(pic_mm=[56, 37.7], pic_after=1, strip=[
    X('草', 'cǎo', 'grass', '吃草', 'chī cǎo', 'to eat grass'),      # 毛 was read in unit 4
    X('院', 'yuàn', 'yard', '院子', 'yuànzi', 'yard'), X('慢', 'màn', 'slow', '慢慢走', 'mànmàn zǒu', 'to walk slowly')])
q = r['after_tasks']
q[0]['en'] = 'How many animals live in Xiaohong’s yard?'
q.insert(2, {'zh': '兔子和羊爱吃什么？', 'en': 'What do the rabbit and the sheep love to eat?'})
ext['writing_task'].update(choice=True, cells=36)

# ------------------------------------------------------------------ the test
U['blocks'].append({
    'type': 'unit_test', 'title_zh': '闯关小挑战', 'title_en': 'Mini Challenge',
    'parts': [
        {'n': 1, 'kind': 'pinyin_write', 'skill': '读写', 'prompt_zh': '看拼音，写汉字。', 'prompt_pinyin': 'Kàn pīnyīn, xiě Hànzì.',
         'prompt_en': 'Read the Pinyin and write the characters.',
         'words': [{'answer': a, 'answer_pinyin': p, 'en': e} for a, p, e in (
             ('小马', 'xiǎomǎ', 'little horse'), ('大牛', 'dà niú', 'big cow'), ('朋友', 'péngyou', 'friend'), ('这个', 'zhège', 'this one'), ('那个', 'nàge', 'that one'))],
         'must_write': ['小', '马', '大', '牛', '朋友', '这', '那', '个']},
        {'n': 2, 'kind': 'write_sentences', 'skill': '读写', 'prompt_zh': '自己写四句话。', 'prompt_pinyin': 'Zìjǐ xiě sì jù huà.',
         'prompt_en': 'Write four sentences on your own, in characters.',
         'cues': [{'zh': '告诉大家：你爱妈妈。', 'pinyin': 'Gàosu dàjiā: nǐ ài māma.', 'en': 'Tell everyone that you love Mum.'},
                  {'zh': '跟同学说一说你爸爸：他爱马。', 'pinyin': 'Gēn tóngxué shuō yi shuō nǐ bàba: tā ài mǎ.', 'en': 'Show a classmate a photo: this is your dad, and he loves horses.'},
                  {'zh': '小红是你的好朋友。用“她”写一句话。', 'pinyin': 'Xiǎohóng shì nǐ de hǎo péngyou. Yòng “tā” xiě yí jù huà.', 'en': 'Xiaohong is your good friend. Say so, and start with ‘she’.'},
                  {'zh': '外面有一只动物，你不知道是什么。怎么问？', 'pinyin': 'Wàimiàn yǒu yì zhī dòngwù, nǐ bù zhīdào shì shénme. Zěnme wèn?', 'en': 'There is an animal outside, a long way off. Ask what that is.'}],
         'answer': ['我爱妈妈。', '这是我爸爸，他爱马。', '她是我的好朋友。', '那是什么？'],
         'must_write': ['我', '爱', '妈', '这', '是', '爸', '他', '马', '她', '的', '好', '朋友', '那', '什么']},
        {'n': 3, 'new_page': True, 'kind': 'listen_circle', 'skill': '听说', 'prompt_zh': '听老师说，圈一圈。', 'prompt_pinyin': 'Tīng lǎoshī shuō, quān yi quān.',
         'prompt_en': 'Listen to your teacher and circle what you hear.',
         'rows': [['小猫', '小狗', '小鸟'], ['老虎', '老鼠', '兔子'], ['一只', '一条', '一个'], ['这个', '那个', '哪个'], ['尾巴', '动物', '朋友']],
         'script_zh': ['小鸟', '老鼠', '一条', '那个', '尾巴'], 'answer': ['小鸟', '老鼠', '一条', '那个', '尾巴']},
        {'n': 4, 'kind': 'read_match', 'skill': '读写', 'prompt_zh': '读一读，连一连。', 'prompt_pinyin': 'Dú yi dú, lián yi lián.',
         'prompt_en': 'Read each sentence and match it to its meaning.',
         'pairs': [{'left': a, 'right': b} for a, b in (
             ('这是我的好朋友。', 'This is my good friend.'), ('那是谁的马？', 'Whose horse is that?'), ('它的尾巴很长。', 'Its tail is long.'),
             ('他家有两条蛇。', 'His family has two snakes.'), ('她常常跟小狗玩。', 'She often plays with the puppy.'), ('虫子也是动物。', 'A bug is an animal too.'))],
         'order': [4, 2, 5, 0, 3, 1], 'answer': 'as listed'},
        {'n': 5, 'kind': 'choice_write', 'skill': '读写', 'choice': True, 'prompt_zh': '用“鱼、狗、猫、鸟”里的一个字写一句话，写在下面。',
         'prompt_pinyin': 'Yòng “yú, gǒu, māo, niǎo” lǐ de yí gè zì xiě yí jù huà, xiě zài xiàmiàn.',
         'prompt_en': 'Choose one of 鱼, 狗, 猫 and 鸟 and write a sentence with it below.', 'answer': ['我家有一只猫。', '小鸟很小。']}]})
save('content_b1.json', d)

# ------------------------------------------------------------------ progression and schedule
prog = load('character_progression_v2.json')
ch = prog['characters']
was = {x['character']: x for x in ch}
assert [(was[x]['band'], was[x]['unit']) for x in '他她朋友'] == [(1, 1), (1, 1), (2, 8), (2, 8)] and not any(x in was for x in '这那')
at = ch.index(was['马'])
gone = [x for x in ch if (x['band'], x['unit']) == (1, 5) or x['character'] in '他她朋友']
at -= sum(1 for x in gone if ch.index(x) < at)
ch[:] = [x for x in ch if x not in gone]
ch[at:at] = [dict(character=x['character'], pinyin=x['pinyin'], band=1, unit=5, tier=t) for t, cs in (('core', core['cards']), ('ext', ext['cards'])) for x in cs]
prog['writing_table_v3']['units']['B1U5'] = {'core': 9, 'ext': 4}
save('character_progression_v2.json', prog, 2)

r = load('recognise_schedule.json')
had = {x['character']: x for x in r['units']['B1U5']}
r['units']['B1U5'] = [had.get(c) or {'character': c, 'pinyin': p, 'place': 'kept'} for c, p, *_ in READ]
r['changes'].append({'date': '2026-12-30', 'what': 'Writing table V3 in B1U5 (John, 30 Dec 2026: now go ahead with u4u5). 朋 and 友 are written in this unit, so they leave the row. '
                     '虫, 兔 and 羊 have no writing card any more and are read only. 他, 她 (from B1U1) and 朋, 友 (from B2U8) are written here.',
                     'added': {'B1U5': '虫兔羊'}, 'removed': {'B1U5': '朋友'}})
save('recognise_schedule.json', r)

raw = open(os.path.join(TB, 'radical_names.json'), encoding='utf-8').read()
a = '"都": {"zh": "右耳旁", "pinyin": "yòu\'ěrpáng", "en": "town"}'
assert raw.count(a) == 1
open(os.path.join(TB, 'radical_names.json'), 'w', encoding='utf-8').write(raw.replace(a, a + ', "那": {"zh": "右耳旁", "pinyin": "yòu\'ěrpáng", "en": "town"}'))

# ------------------------------------------------------------------ pictures: anchors follow the item numbers
m = load('design/book1/illustrations/manifest.json')
for e in m['images']:
    if e['unit'] == 5 and e['block'] == 'exercises' and e['anchor'].startswith('exercises item'):
        e['anchor'] = re.sub(r'item (\d+)', lambda x: f'item {NEW[int(x[1])]}', e['anchor'], count=1)
save('design/book1/illustrations/manifest.json', m)


# ------------------------------------------------------------------ teacher-side Unit of Work records
def refs(txt, lead):
    return re.sub('(' + lead + r' items? )(\d+(?:(?:–|, | and )\d+)*)', lambda k: k[1] + re.sub(r'\d+', lambda x: str(NEW[int(x[0])]), k[2]), txt)


units = os.path.join(TB, 'vcaa', 'units')
for fn in sorted(os.listdir(units)):
    if fn != 'b1u05.json':
        p = os.path.join(units, fn)
        t0 = open(p, encoding='utf-8').read()
        t1 = refs(t0, 'B1U5')
        if t1 != t0:
            open(p, 'w', encoding='utf-8').write(t1)
v = load('vcaa/units/b1u05.json')
hist = {k: v[k] for k in v if '_changes_' in k or k.startswith('author_changes')}          # a record of old numbers: left alone
v = {**json.loads(refs(json.dumps({k: x for k, x in v.items() if k not in hist}, ensure_ascii=False), 'this unit'))}
swap(v['culminating_task'], 'description', 'from item 21', 'from item 25')
em = {NEW[x['n']]: dict(x, n=NEW[x['n']]) for x in v['exercise_map']}
em[10].update(codes=['VC2LC2U03'], elaborations=['VC2LC2U03/e1'], builds_on='the nine write cards of this unit; this unit item 4 (犭 found by eye; now parts found, then the character written)')
em[2] = {'n': 2, 'step': 20, 'codes': ['VC2LC2C03', 'VC2LC2U02'], 'elaborations': [], 'builds_on': 'B1U4 item 2 (body parts matched to what they do); a first-visit child can do it'}
em[11] = {'n': 11, 'step': 21, 'codes': ['VC2LC2C05'], 'elaborations': [], 'builds_on': 'this unit item 10 (the characters written once each, now used in sentences)'}
em[13] = {'n': 13, 'step': 22, 'codes': ['VC2LC2C05', 'VC2LC2C01'], 'elaborations': [], 'builds_on': 'B1U2 (这是我的家 said and read); this unit items 11 and 12 (这 / 那, 他 / 她 chosen; now in whole sentences)'}
em[8] = {'n': 8, 'step': 23, 'codes': ['VC2LC2C01', 'VC2LC2C02'], 'elaborations': [], 'builds_on': 'B1U1 (你是谁 asked and answered); 这 and 那, near and far, are new to say here and are written in items 11 and 13'}
v['exercise_map'] = [em[n] for n in sorted(em)]
for st in v['exercise_path']:
    if st['step'] == 2:
        swap(st, 'what_students_do', 'then write 马, 鸟 and 鱼 in the 田字格.', 'then find parts (也, 友, 走之底, 右耳旁) in the nine write characters and write each one once.')
    if st['step'] == 12:
        swap(st, 'what_students_do', 'Choose 他, 她 or 它', 'Write 他, 她 or 它')
        st['suggested_kind'] = 'fill_blank'
v['exercise_path'] += [
    {'step': 20, 'stage': 'notice', 'what_students_do': 'Match five animals (picture, character, Pinyin) to what goes with each: fly, run, water, eat fish, milk.', 'suggested_kind': 'match',
     'purpose': 'RM', 'skill': '读写', 'codes': ['VC2LC2C03', 'VC2LC2U02'], 'builds_on': 'B1U4 item 2', 'added': 'writing table V3'},
    {'step': 21, 'stage': 'practise', 'what_students_do': 'Put 马, 牛, 朋, 爱, 这 and 那 into the sentences they belong to.', 'suggested_kind': 'fill_blank',
     'purpose': 'FC', 'skill': '读写', 'codes': ['VC2LC2C05'], 'builds_on': 'this unit item 10', 'added': 'writing table V3'},
    {'step': 23, 'stage': 'practise', 'what_students_do': 'Point to a classmate near by and one further away and ask 这是谁？ 那是谁？ 他爱什么动物？', 'suggested_kind': 'ask_answer',
     'purpose': 'SI', 'skill': '听说', 'codes': ['VC2LC2C01', 'VC2LC2C02'], 'builds_on': 'B1U1', 'added': 'writing table V3'},
    {'step': 22, 'stage': 'guided use', 'what_students_do': 'Write three sentences about family and friends (这是……，他是……。那是……，她爱……。).', 'suggested_kind': 'write_sentence',
     'purpose': 'WS', 'skill': '读写', 'codes': ['VC2LC2C05', 'VC2LC2C01'], 'builds_on': 'this unit items 11 and 12', 'added': 'writing table V3'}]
v['learning_intentions'].append('We are learning to write nine characters and to say in writing who someone is: 这是……，她是……。')
v['success_criteria'].append('I can write 这是我的好朋友 and 那是什么？ on my own.')
v['key_language'] += ['这是我的好朋友', '那是什么？', '他爱马', '我爱你']
v['take_home_intent'] = ('One sheet for everyone. Say: 咏鹅, animal sounds, name each animal seen on a walk, ask the family 你属什么？, read the riddle. Write: the nine write characters over two days, '
                         'find five words in the text, two sentences about a friend from memory, a card to a pet or a favourite animal ending 我爱你！ A student who takes the 拓展 swap writes the '
                         'nine fewer times and 鱼 鸟 狗 猫 instead: no more strokes. The optional reading is no longer homework for everyone.')
swap(v, 'notes_for_author', 'Keep 咏鹅 (its 鹅，鹅，鹅 links to step 1).', 'Keep 咏鹅 (its 鹅，鹅，鹅 links to step 1; let the sound run long when reading it).')
v['writing_table_v3'] = {
    'signed': 'John, 29 Dec 2026: 签字，先做 B1U4; 30 Dec 2026: now go ahead with u4u5',
    'core': '马牛朋友爱他她这那', 'choice': '鱼狗猫鸟', 'read_only': ''.join(x[0] for x in READ),
    'time_note': 'Planned as three Saturdays, like B1U4 (not signed yet). All minutes are estimates, not yet tried in class. No weeks, terms or year levels on the student pages.',
    'choice_note': 'Writing the characters of the 拓展 frame (last row of 会认字; everyone reads them) is decided unit by unit. Nothing in the texts, exercises, homework or test questions 1 to 4 needs it.'}
v['level_marks'] = {
    'about': load('vcaa/units/b1u04.json')['level_marks']['about'],
    'optional': [n for n in sorted(E) if E[n]['stream'] == 'L'], 'solo': [n for n in sorted(E) if E[n].get('solo')],
    'why': {'9': 'A second speaking game after the listening items; the words come back in 18 and in the text.', '15': 'Open writing with 会 / 不会, after everyone has chosen them in 14.',
            '19': 'A second passage; the class reads the text and the zoo signs.', '20': 'Reading by drawing: long, and a quick child does it alone.', '24': 'A second question game before the riddle; 22 is the one everyone does.'},
    'core_sentence_frames': ['有没有|还有', '[只条]', '会[^。，]{0,2}(飞|跑|走)', '属', '是我的(好)?朋友|是我的']}
v.update(hist)
save('vcaa/units/b1u05.json', v)
print('ok')
