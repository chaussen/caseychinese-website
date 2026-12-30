#!/usr/bin/env python3
"""Book 1 Units 6-8 on writing table V3, in the layout of Units 1-5 (John, 31 Dec 2026: "做六到八，然后八课分页放一起").

    python3 _archive/run17_b1u6_u8/patch_b1u678.py       run once from textbooks/, after run16's patch_b1u123.py, then
    pinyin_sync --fix for the four books and build_backmatter twice (see AGENTS.md)

The exercises keep their words. What changes: which characters are written (table V3), the order and section headings, which
exercises are 拓展, a few added exercises, the take-home copying, one 闯关小挑战 a unit, and the card data.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from cards_u678 import NEW_CARDS, PARTS, ROWS          # noqa: E402


def load(p):
    with open(os.path.join(TB, p), encoding='utf-8') as f:
        return json.load(f)


def save(p, d, indent=1, nl=None, sep=None):
    old = open(os.path.join(TB, p), encoding='utf-8').read()
    nl = old.endswith('\n') if nl is None else nl
    with open(os.path.join(TB, p), 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, ensure_ascii=False, indent=indent, separators=sep) + ('\n' if nl else ''))


PLAN = load('writing_plan_v3.json')['units']
D = load('content_b1.json')
UNITS = D['bands'][0]['units']
if 'unit_test' in {b['type'] for b in UNITS[5]['blocks']}:
    sys.exit('already run')
if 'unit_test' not in {b['type'] for b in UNITS[0]['blocks']}:
    sys.exit('run run16/patch_b1u123.py first')
OLD = {}                  # every character card the book has today
for u in UNITS:
    for b in u['blocks']:
        if b['type'] in ('characters_core', 'extension'):
            for c in b['cards']:
                OLD.setdefault(c['character'], c)

# ---------------------------------------------------------------- order of the exercises, in OLD numbers (letters are new)
ORDER = {6: [1, 2, 6, 11, 19, 16, 10, 3, 4, 5, 8, 9, 12, 'T', 14, 15, 7, 20, 21, 'W', 17, 'D', 13, 18, 22],
         7: [1, 'P', 2, 7, 10, 16, 3, 4, 5, 6, 13, 11, 12, 14, 8, 9, 19, 'W', 15, 20, 17, 'A', 18, 21, 22],
         8: [1, 2, 3, 4, 6, 5, 8, 9, 10, 11, 12, 13, 14, 15, 17, 7, 21, 'W', 20, 22, 'D', 18, 16, 19, 23]}
NEW = {n: {old: k for k, old in enumerate(o, 1) if isinstance(old, int)} for n, o in ORDER.items()}

CN = ['零', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四', '十五', '十六', '十七', '十八', '十九',
      '二十', '二十一', '二十二', '二十三', '二十四', '二十五']
PYN = ['líng', 'yī', 'èr', 'sān', 'sì', 'wǔ', 'liù', 'qī', 'bā', 'jiǔ', 'shí', 'shíyī', 'shí’èr', 'shísān', 'shísì', 'shíwǔ', 'shíliù',
       'shíqī', 'shíbā', 'shíjiǔ', 'èrshí', 'èrshíyī', 'èrshí’èr', 'èrshísān', 'èrshísì', 'èrshíwǔ']


def refs(x, m):
    """Every 'exercise N' inside a text, in the three spellings, moved to its new number."""
    if isinstance(x, dict):
        return {k: refs(v, m) for k, v in x.items()}
    if isinstance(x, list):
        return [refs(v, m) for v in x]
    if not isinstance(x, str):
        return x
    x = re.sub('第(' + '|'.join(sorted(CN, key=len, reverse=True)) + ')题', lambda g: f'第{CN[m.get(CN.index(g[1]), CN.index(g[1]))]}题', x)
    x = re.sub('dì-(' + '|'.join(sorted(PYN, key=len, reverse=True)) + ') tí', lambda g: f'dì-{PYN[m.get(PYN.index(g[1]), PYN.index(g[1]))]} tí', x)
    return re.sub(r'([Ii]tems? )(\d+(?:(?:–|, | and )\d+)*)',
                  lambda g: g[1] + re.sub(r'\d+', lambda y: str(m.get(int(y[0]), int(y[0]))), g[2]), x)


def S(before, zh, py, en):
    return {'before': before, 'zh': zh, 'pinyin': py, 'en': en}


LISTEN = ('听一听，说一说', 'Tīng yi tīng, shuō yi shuō', 'Listen and talk')
WORDS = ('读一读：字和词', 'Dú yi dú: zì hé cí', 'Read characters and words')
WRITING = ('写一写', 'Xiě yi xiě', 'Write')
READING = ('读一读：短文和句子', 'Dú yi dú: duǎnwén hé jùzi', 'Read passages and sentences')
ASK = ('问一问，说一说', 'Wèn yi wèn, shuō yi shuō', 'Ask and talk')
# (old number of the first exercise under the heading, heading)
SECTIONS = {6: [(1, LISTEN), (3, WORDS), (12, READING), (7, WRITING), (13, ASK)],
            7: [(1, LISTEN), (3, WORDS), (11, READING), (8, WRITING), (17, ASK)],
            8: [(1, LISTEN), (5, WORDS), (11, READING), (7, WRITING), (18, ASK)]}
# 拓展, and what a child can do alone (teacher page only)
EXT = {6: {2, 14, 16, 17, 18, 20}, 7: {14, 16, 18, 20, 21, 22}, 8: {14, 15, 16, 17, 19, 21}}
SOLO = {6: {4, 5, 8, 9, 'T', 'D'}, 7: {'P', 4, 5, 6, 13, 15}, 8: {8, 9, 10, 11, 14, 'D'}}
# writing tasks: old number -> (key words, may be written in Pinyin)
WRITE = {
    6: {5: ('果 子', False), 7: ('吃喝水果面包子可以', False), 9: ('', False), 12: ('吃 喝 水', True), 14: ('吃 子', True),
        15: ('水 面', True), 17: ('我 吃 水果', True), 20: ('包子 面', False), 21: ('我 面 喝 水', True), 'W': ('我 可以 喝 水', True),
        'D': ('面包 水果', True)},
    7: {8: ('书上下中看写老师在', False), 9: ('书 包 上 面 下 看 老师 在', False), 11: ('在', True), 12: ('在 书 上 下', True),
        15: ('书 包', True), 19: ('我 的 书 在 上 下', True), 20: ('在 书', True), 21: ('在', True), 'W': ('我 在 看 书 写 老师', True)},
    8: {7: ('春年节过来去爷奶了', False), 8: ('九', False), 9: ('年', False), 12: ('爷 奶', False), 13: ('爷 奶 年', True),
        15: ('来', True), 17: ('', False), 20: ('年 我 你', True), 21: ('春 我 家', False), 22: ('年 我 了 爱', True),
        'D': ('春节 过年 爷爷 奶奶', True), 'W': ('过 年 了 我 来 爷 奶', True)}}
FRAMES = {6: ['吃', '喝', '我要|请给我', '可以'], 7: ['在', '老师', '上面|下面', '看书|写字'], 8: ['年', '了', '来', '过年']}


def keys(s, whole):
    """'我 是 不' -> list; a unit's whole set of characters given without spaces -> one entry a character."""
    return s.split(' ') if ' ' in s else list(s) if len(s) > 2 and s == whole else ([s] if s else [])


def unit(n, new_items):
    u = UNITS[n - 1]
    B = {b['type']: b for b in u['blocks']}
    m = NEW[n]
    for k in ('exercises', 'speaking', 'take_home', 'activity'):
        B[k].update(refs(B[k], m))
    items = {i['n']: i for i in B['exercises']['items']}
    assert sorted(items) == sorted(x for x in ORDER[n] if isinstance(x, int)), (n, sorted(items))
    assert set(new_items) == {x for x in ORDER[n] if isinstance(x, str)}, (n, sorted(new_items))
    items.update(new_items)
    out = [dict(items[old], n=k) for k, old in enumerate(ORDER[n], 1)]
    for i in out:
        if 'follows' in i:
            i['follows'] = m[i['follows']]
    B['exercises']['items'] = out
    at = {old: k for k, old in enumerate(ORDER[n], 1)}
    B['exercises']['sections'] = [S(at[old], *h) for old, h in SECTIONS[n]]
    return u, B, {old: out[k - 1] for old, k in at.items()}


def finish(n, B, E):
    """E: the exercises by OLD number."""
    want = PLAN[f'B1U{n}']
    for old, i in E.items():
        i.pop('must_write', None)
        if old in EXT[n]:
            i['stream'] = 'L'
        if old in SOLO[n]:
            i['solo'] = True
        if old in WRITE[n]:
            s, pinyin_ok = WRITE[n][old]
            i['must_write'] = keys(s, want['core'])
            if pinyin_ok:
                i['pinyin_ok'] = True
    cards = {}
    for c in list(OLD.values()) + list(NEW_CARDS.values()):
        cards[c['character']] = c
    for k, tag in (('characters_core', 'core'), ('extension', 'choice')):
        B[k]['cards'] = [json.loads(json.dumps(cards[c], ensure_ascii=False)) for c in want[tag]]
    cc = B['characters_core']
    cc['recognise_row'] = list(ROWS[n])
    cc['recognise_notes'] = ROWS[n]
    B['extension']['writing_task']['choice'] = True


def new(kind, label, prompt, py, en, **more):
    d = dict(kind=kind, label_zh=label, prompt_zh=prompt, prompt_pinyin=py, prompt_en=en, stream='core', skill='读写')
    d.update(more)
    return d


def note(zh, en):
    return {'zh': zh, 'en': en}


def home(B, days):
    rw = next(x for x in B['take_home']['tracks'] if x['stream'] == 'read_write')
    old = {d['day']: d for d in rw['days']}
    rw['days'] = [d(old) if callable(d) else d for d in days]


def copy_day(day, chars, py, swap_zh, swap_en, swap_py, follows=None):
    """写 X、Y，每个字写六遍, and the 拓展 swap: three times each, then the extra character."""
    n_ = {4: '四', 5: '五'}[len(chars)]
    d = {'day': day, 'task_zh': '写' + '、'.join(chars) + '，每个字写六遍。',
         'task_en': 'Write ' + ', '.join(chars[:-1]) + ' and ' + chars[-1] + ', six times each.',
         'task_pinyin': f'Xiě {py}, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'must_write': list(chars),
         'choice': {'zh': f'上面{n_}个字改成写三遍，再把{swap_zh}。', 'en': swap_en, 'pinyin': swap_py}}
    if follows:
        d['follows'] = follows
    return d


def merged(day, a, b):
    """Two reading days of the old five in one."""
    return lambda o: dict(o[a], day=day, task_zh=o[a]['task_zh'].rstrip('。') + '。' + o[b]['task_zh'],
                          task_en=o[a]['task_en'].rstrip() + ' ' + o[b]['task_en'],
                          task_pinyin=o[a]['task_pinyin'].rstrip('.') + '. ' + o[b]['task_pinyin'])


def test_block(parts):
    return {'type': 'unit_test', 'title_zh': '闯关小挑战', 'title_en': 'Mini Challenge', 'parts': parts}


def pinyin_write(words):
    must = []
    for w in words:
        must += [c for c in w.split('|')[0] if c not in must]
    return {'n': 1, 'kind': 'pinyin_write', 'skill': '读写', 'prompt_zh': '看拼音，写汉字。', 'prompt_pinyin': 'Kàn pīnyīn, xiě Hànzì.',
            'prompt_en': 'Read the Pinyin and write the characters.',
            'words': [dict(zip(('answer', 'answer_pinyin', 'en'), w.split('|'))) for w in words], 'must_write': must}


def write_sentences(rows):
    """rows: (cue zh, cue pinyin, cue en, model answer)."""
    must = []
    for r in rows:
        must += [c for c in r[3] if '\u4e00' <= c <= '\u9fff' and c not in must]
    return {'n': 2, 'kind': 'write_sentences', 'skill': '读写', 'prompt_zh': '自己写四句话。', 'prompt_pinyin': 'Zìjǐ xiě sì jù huà.',
            'prompt_en': 'Write four sentences on your own, in characters.',
            'cues': [dict(zip(('zh', 'pinyin', 'en'), r[:3])) for r in rows], 'answer': [r[3] for r in rows], 'must_write': must}


def listen_circle(rows, script):
    return {'n': 3, 'new_page': True, 'kind': 'listen_circle', 'skill': '听说', 'prompt_zh': '听老师说，圈一圈。', 'prompt_pinyin': 'Tīng lǎoshī shuō, quān yi quān.',
            'prompt_en': 'Listen to your teacher and circle what you hear.', 'rows': rows, 'script_zh': script, 'answer': script}


def read_match(pairs):
    return {'n': 4, 'kind': 'read_match', 'skill': '读写', 'prompt_zh': '读一读，连一连。', 'prompt_pinyin': 'Dú yi dú, lián yi lián.',
            'prompt_en': 'Read each sentence and match it to its meaning.',
            'pairs': [dict(left=a, right=b) for a, b in pairs], 'order': [3, 5, 0, 4, 2, 1], 'answer': 'as listed'}


def choice_write(prompt, py, en, answer):
    return {'n': 5, 'kind': 'choice_write', 'skill': '读写', 'choice': True, 'prompt_zh': prompt, 'prompt_pinyin': py,
            'prompt_en': en, 'answer': answer}


# ================================================================ Unit 6
u, B, E = unit(6, {
    'T': new('true_false', '对不对', '读课文，选一选：对 / 不对。', 'Dú kèwén, xuǎn yi xuǎn: duì / bú duì.',
             'Read the text again. Circle 对 (true) or 不对 (not true).',
             stem_zh=['今天有三个菜。', '明明最爱吃鱼。', '妈妈常常让明明多吃肉。', '吃完饭，他们吃包子。', '苹果一人一个。'],
             stem_pinyin=['Jīntiān yǒu sān gè cài.', 'Míngming zuì ài chī yú.', 'Māma chángcháng ràng Míngming duō chī ròu.',
                          'Chī wán fàn, tāmen chī bāozi.', 'Píngguǒ yì rén yí gè.'],
             options=['对', '不对'], answer=['对', '对', '不对', '不对', '对'],
             answer_note=note('第三句：妈妈让明明多吃青菜。第四句：吃完饭，他们吃水果。', 'Line 3: Mum tells Mingming to eat more 青菜. Line 4: they have fruit after the meal.'),
             purpose='RC', response_ui='none'),
    'W': new('write_sentence', '我可以吗', '照第一句用“可以”写两句话。第一句是例子。', 'Zhào dì-yī jù yòng “kěyǐ” xiě liǎng jù huà. Dì-yī jù shì lìzi.',
             'Say two things you may do, with 可以, like the first one, which is the example. Write each whole sentence in the boxes.',
             stem_zh=['我可以喝水。', '我可以＿＿。', '我可以＿＿。'],
             stem_pinyin=['Wǒ kěyǐ hē shuǐ.', 'Wǒ kěyǐ ＿＿.', 'Wǒ kěyǐ ＿＿.'],
             model_first=True, answer=['我可以喝水。', '我可以吃面包。', '我可以吃水果。'],
             answer_note=note('写完，读给老师听。', 'Children read their sentences aloud.'),
             purpose='WS', response_ui='grid'),
    'D': new('draw_label', '我的午饭', '画一画你吃饭吃什么，写上它们的名字。', 'Huà yi huà nǐ chī fàn chī shénme, xiě shàng tāmen de míngzi.',
             'Draw what you eat at a meal and label each thing in characters.',
             stem_zh=['米饭 mǐfàn　面包 miànbāo　水果 shuǐguǒ ……'],
             answer=['米饭、面包、水果……'],
             answer_note=note('画什么都可以；会写的字写汉字。', 'Any lunch. Characters the child can write go in characters.'),
             purpose='WS', response_ui='blank')})
E[4].update(prompt_zh='选一选：吃，还是喝？', prompt_pinyin='Xuǎn yi xuǎn: chī, háishi hē?', prompt_en='Choose 吃 (eat) or 喝 (drink) for each one.')
E[4]['answer_note'] = note('可以问：“牛奶”“牛肉”为什么都有“牛”？', 'You may ask why 牛奶 and 牛肉 both have 牛: both come from a cow.')
E[7].update(prompt_zh='看笔顺，先描红，再写一写。', prompt_pinyin='Kàn bǐshùn, xiān miáohóng, zài xiě yi xiě.',
            prompt_en='Follow the stroke order: trace first, then write one of your own.', label_zh='田字格',
            stem_zh=['吃喝水', '果面包', '子可以'], answer=['吃喝水', '果面包', '子可以'], response_ui='trace')
E[7].pop('stem_pinyin', None)
E[7]['answer_note'] = note('一笔一笔写，先描，再自己写一个。', 'One stroke at a time in the right order: trace first, then write one on your own.')
finish(6, B, E)
B['review']['find_task'] = {'zh': '想一想：上一课哪些字是说动物和朋友的？圈出来，读一遍。',
                            'en': 'Think back: which characters from the last unit are about animals and friends? Circle them and read them aloud.',
                            'pinyin': 'Xiǎng yi xiǎng: shàng yí kè nǎxiē zì shì shuō dòngwù hé péngyou de? Quān chūlai, dú yí biàn.'}
B['i_can']['statements'].append({'zh': '我会自己写“我可以＿＿”。', 'en': 'On my own I can write 我可以＿＿.', 'pinyin': 'Wǒ huì zìjǐ xiě “wǒ kěyǐ ＿＿”.'})
home(B, [
    copy_day(1, list('吃喝水果面'), 'chī, hē, shuǐ, guǒ, miàn', '米写六遍', 'Write the five characters above three times each instead, then 米 six times.',
             'Shàngmiàn wǔ gè zì gǎi chéng xiě sān biàn, zài bǎ mǐ xiě liù biàn.'),
    copy_day(2, list('包子可以'), 'bāo, zǐ, kě, yǐ', '米写三遍', 'Write the four characters above three times each instead, then 米 three times.',
             'Shàngmiàn sì gè zì gǎi chéng xiě sān biàn, zài bǎ mǐ xiě sān biàn.', follows=1),
    merged(3, 2, 3),
    lambda o: dict(o[4], day=4, must_write=['我', '吃'], pinyin_ok=True, answer=['我早饭吃面包。我晚饭吃面。']),
    lambda o: dict(o[5], day=5, must_write=['我', '吃', '面'], pinyin_ok=True, answer=['阿姨，谢谢您！我最爱吃您做的面。'])])
u['blocks'].append(test_block([
    pinyin_write(['好吃|hǎochī|delicious', '喝水|hē shuǐ|to drink water', '水果|shuǐguǒ|fruit', '包子|bāozi|steamed bun', '可以|kěyǐ|may, all right']),
    write_sentences([('告诉大家：你爱吃面。', 'Gàosu dàjiā: nǐ ài chī miàn.', 'Tell everyone that you love noodles.', '我爱吃面。'),
                     ('请朋友喝水。用“可以”。', 'Qǐng péngyou hē shuǐ. Yòng “kěyǐ”.', 'Tell your friend they may have some water. Use 可以.', '你可以喝水。'),
                     ('问同学在吃什么。', 'Wèn tóngxué zài chī shénme.', 'Ask a classmate what they are eating.', '你吃什么？'),
                     ('他不喝水，他吃水果。说一说。', 'Tā bù hē shuǐ, tā chī shuǐguǒ. Shuō yi shuō.', 'Say that he is not drinking water, he is eating fruit.', '他不喝水，他吃水果。')]),
    listen_circle([['米饭', '面包', '包子'], ['喝水', '喝茶', '喝牛奶'], ['苹果', '鸡蛋', '青菜'], ['吃肉', '吃鱼', '吃面'], ['一碗', '一个', '一点']],
                  ['包子', '喝茶', '苹果', '吃面', '一碗']),
    read_match([('我们吃米饭。', 'We eat rice.'), ('我最爱吃鱼。', 'I love fish best.'), ('请给我一个包子。', 'Please give me a bun.'),
                ('我想喝牛奶。', 'I would like to drink milk.'), ('菜很好吃。', 'The food is delicious.'), ('你要不要茶？', 'Do you want tea?')]),
    choice_write('用“米”写一句话，写在这一页下面。', 'Yòng “mǐ” xiě yí jù huà, xiě zài zhè yí yè xiàmiàn.',
                 'Write a sentence with 米 at the bottom of this page.', ['我吃米。'])]))

# ================================================================ Unit 7
u, B, E = unit(7, {
    'P': new('match', '看图，连一连', '看图，连一连。', 'Kàn tú, lián yi lián.', 'Match each picture to its word.',
             pairs=[{'left': '', 'pic': f'b1_u07_card_{p}', 'right': w} for p, w in (
                 ('shu_book', '书'), ('bi_pen', '笔'), ('zhi_paper', '纸'), ('shubao_schoolbag', '书包'),
                 ('zhuozi_desk', '桌子'), ('heiban_blackboard', '黑板'))],
             answer='as listed', order=[2, 4, 0, 5, 1, 3], purpose='RM', response_ui='none',
             answer_note=note('第一次来的同学也能做第一题和第二题。', 'A child on a first visit can do items 1 and 2.')),
    'W': new('write_sentence', '我在做什么', '照第一句写两句话。第一句是例子。', 'Zhào dì-yī jù xiě liǎng jù huà. Dì-yī jù shì lìzi.',
             'Say what someone is doing, like the first one, which is the example. Write each whole sentence in the boxes.',
             stem_zh=['我在看书。', '我在＿＿。', '老师在＿＿。'], stem_pinyin=['Wǒ zài kàn shū.', 'Wǒ zài ＿＿.', 'Lǎoshī zài ＿＿.'],
             model_first=True, answer=['我在看书。', '我在写字。', '老师在看书。'],
             answer_note=note('“在”后面说正在做的事。', '在 before a verb says what is going on now.'), purpose='WS', response_ui='grid'),
    'A': new('ask_answer', '这是什么', '指着教室里的东西问一问，答一答。', 'Zhǐzhe jiàoshì lǐ de dōngxi wèn yi wèn, dá yi dá.',
             'Point at things in the classroom. Ask and answer.',
             questions_zh=['这是什么？', '那是什么？', '那是谁的书包？'],
             questions_pinyin=['Zhè shì shénme?', 'Nà shì shénme?', 'Nà shì shéi de shūbāo?'],
             answer=['这是书。', '那是黑板。', '那是小红的书包。'], purpose='SI', skill='听说', response_ui='none',
             answer_note=note('比一比“这”和“那”。', '这 for what is near, 那 for what is farther off.'))})
E[8].update(prompt_zh='看笔顺，先描红，再写一写。', prompt_pinyin='Kàn bǐshùn, xiān miáohóng, zài xiě yi xiě.',
            prompt_en='Follow the stroke order: trace first, then write one of your own.',
            stem_zh=['书上下', '中看写', '老师在'], answer=['书上下', '中看写', '老师在'], response_ui='trace')
E[8].pop('stem_pinyin', None)
E[8]['answer_note'] = note('一笔一笔写，先描，再自己写一个。', 'One stroke at a time in the right order: trace first, then write one on your own.')
E[9].update(prompt_zh='看拼音，写汉字。', prompt_pinyin='Kàn pīnyīn, xiě Hànzì.', prompt_en='Read the Pinyin and write the characters.',
            stem_zh=['shūbāo　＿＿', 'shàngmiàn　＿＿', 'xiàmiàn　＿＿', 'kàn shū　＿＿', 'lǎoshī　＿＿', 'zài　＿'],
            answer=['书包', '上面', '下面', '看书', '老师', '在'])
E[9].pop('stem_pinyin', None)
E[9]['answer_note'] = note('六个词的字都学过写了。', 'Every character here has been taught to write by now.')
finish(7, B, E)
B['i_can']['statements'].append({'zh': '我会自己写“我在看书”。', 'en': 'On my own I can write 我在看书.', 'pinyin': 'Wǒ huì zìjǐ xiě “wǒ zài kàn shū”.'})
home(B, [
    copy_day(1, list('书上下中看'), 'shū, shàng, xià, zhōng, kàn', '笔写六遍', 'Write the five characters above three times each instead, then 笔 six times.',
             'Shàngmiàn wǔ gè zì gǎi chéng xiě sān biàn, zài bǎ bǐ xiě liù biàn.'),
    copy_day(2, list('写老师在'), 'xiě, lǎo, shī, zài', '条写三遍', 'Write the four characters above three times each instead, then 条 three times.',
             'Shàngmiàn sì gè zì gǎi chéng xiě sān biàn, zài bǎ tiáo xiě sān biàn.', follows=1),
    merged(3, 2, 3),
    lambda o: dict(o[4], day=4, must_write=['在', '上', '下'], pinyin_ok=True, answer=['书在桌子上面。书包在桌子下面。']),
    lambda o: dict(o[5], day=5, must_write=['书', '在', '上'], pinyin_ok=True, answer=['书在桌子上面。门在前面。'])])
u['blocks'].append(test_block([
    pinyin_write(['看书|kàn shū|to read', '老师|lǎoshī|teacher', '上面|shàngmiàn|on top', '下面|xiàmiàn|underneath', '书包|shūbāo|schoolbag']),
    write_sentences([('跟老师问好。', 'Gēn lǎoshī wènhǎo.', 'Say hello to your teacher.', '老师好！'),
                     ('说你在看书。', 'Shuō nǐ zài kàn shū.', 'Say that you are reading.', '我在看书。'),
                     ('书在哪里？书包上面。', 'Shū zài nǎlǐ? Shūbāo shàngmiàn.', 'Say that the book is on top of the schoolbag.', '书在书包上面。'),
                     ('问同学：他在写什么？', 'Wèn tóngxué: tā zài xiě shénme?', 'Ask what he is writing.', '他在写什么？')]),
    listen_circle([['前面', '后面', '里面'], ['上课', '下课', '开门'], ['书包', '笔', '纸'], ['桌子', '椅子', '黑板'], ['坐下', '起立', '举手']],
                  ['后面', '下课', '书包', '椅子', '坐下']),
    read_match([('老师在前面。', 'The teacher is at the front.'), ('请打开书。', 'Please open your books.'), ('我坐在小红的后面。', 'I sit behind Xiaohong.'),
                ('下课了。', 'The lesson is over.'), ('请关门。', 'Please close the door.'), ('书包里有一本书。', 'There is a book in the schoolbag.')]),
    choice_write('用“笔、条”里的一个字写一句话，写在这一页下面。', 'Yòng “bǐ, tiáo” lǐ de yí gè zì xiě yí jù huà, xiě zài zhè yí yè xiàmiàn.',
                 'Choose 笔 or 条 and write a sentence with it at the bottom of this page.', ['这是我的笔。', '这是一条小鱼。'])]))

# ================================================================ Unit 8
u, B, E = unit(8, {
    'W': new('write_sentence', '来了', '照第一句写两句话。第一句是例子。', 'Zhào dì-yī jù xiě liǎng jù huà. Dì-yī jù shì lìzi.',
             'Say what has happened, with 了, like the first one, which is the example. Write each whole sentence in the boxes.',
             stem_zh=['过年了！', '我吃了＿＿。', '＿＿来了！'], stem_pinyin=['Guònián le!', 'Wǒ chī le ＿＿.', '＿＿ lái le!'],
             model_first=True, answer=['过年了！', '我吃了饺子。', '爷爷、奶奶来了！'],
             answer_note=note('“了”常常说事情做好了。', '了 says something is done or has changed.'), purpose='WS', response_ui='grid'),
    'D': new('draw_label', '我家过年', '画一画你家过年，画一个“福”字，写上“春节”和你画的人。', 'Huà yi huà nǐ jiā guònián, huà yí gè “fú” zì, xiě shàng “Chūnjié” hé nǐ huà de rén.',
             'Draw New Year at your home with a 福 sign in it. Write 春节 and who the people are.',
             stem_zh=['春节　过年　爷爷　奶奶　福'] , answer=['春节、过年、爷爷、奶奶……'],
             answer_note=note('不过春节的，画自己家最热闹的一天。', 'A family that does not keep Lunar New Year draws its own big day.'),
             purpose='WS', response_ui='blank')})
E[7].update(prompt_zh='看笔顺，先描红，再写一写。', prompt_pinyin='Kàn bǐshùn, xiān miáohóng, zài xiě yi xiě.',
            prompt_en='Follow the stroke order: trace first, then write one of your own.',
            stem_zh=['春年节', '过来去', '爷奶了'], answer=['春年节', '过来去', '爷奶了'], response_ui='trace')
E[7].pop('stem_pinyin', None)
E[7]['answer_note'] = note('一笔一笔写，先描，再自己写一个。', 'One stroke at a time in the right order: trace first, then write one on your own.')
finish(8, B, E)
B['vocabulary']['rows'].append({'word': '福字', 'pinyin': 'fú zì', 'meaning_en': 'the character 福, put up for good fortune', 'tier': 'core'})
E[5]['options'] = E[5]['options'] + ['火']
E[5]['answer'] = E[5]['answer'] + ['火']
if 'options_pinyin' in E[5]:
    E[5]['options_pinyin'] = E[5]['options_pinyin'] + ['huǒ']
B['review']['find_task'] = {'zh': '想一想：上一课学了哪几个说在哪里的字？圈出来，读一遍。',
                            'en': 'Think back: which characters from the last unit say where something is? Circle them and read them aloud.',
                            'pinyin': 'Xiǎng yi xiǎng: shàng yí kè xué le nǎ jǐ gè shuō zài nǎlǐ de zì? Quān chūlai, dú yí biàn.'}
B['i_can']['statements'].append({'zh': '我会自己写“过年了”。', 'en': 'On my own I can write 过年了.', 'pinyin': 'Wǒ huì zìjǐ xiě “guònián le”.'})
home(B, [
    copy_day(1, list('春年节过来'), 'chūn, nián, jié, guò, lái', '龙写六遍', 'Write the five characters above three times each instead, then 龙 six times.',
             'Shàngmiàn wǔ gè zì gǎi chéng xiě sān biàn, zài bǎ lóng xiě liù biàn.'),
    copy_day(2, list('去爷奶了'), 'qù, yé, nǎi, le', '灯写三遍', 'Write the four characters above three times each instead, then 灯 three times.',
             'Shàngmiàn sì gè zì gǎi chéng xiě sān biàn, zài bǎ dēng xiě sān biàn.', follows=1),
    merged(3, 2, 4),
    lambda o: dict(o[5], day=4, must_write=['我', '人', '吃'], pinyin_ok=True, answer=['我们一家人去爷爷家。年夜饭，我们吃饺子。']),
    lambda o: {'day': 5, 'task_zh': '给爷爷、奶奶做一张新年卡，写上新年的话和你的名字。',
               'task_en': 'Make a New Year card for Grandpa and Grandma, with a New Year wish and your name.',
               'task_pinyin': 'Gěi yéye, nǎinai zuò yì zhāng xīnnián kǎ, xiě shàng xīnnián de huà hé nǐ de míngzi.',
               'purpose': 'HT', 'must_write': ['爷', '奶', '年', '我'], 'pinyin_ok': True, 'answer': ['爷爷、奶奶：过年好！我爱你们！']}])
u['blocks'].append(test_block([
    pinyin_write(['春节|Chūnjié|Spring Festival', '过年|guònián|to celebrate New Year', '爷爷|yéye|grandpa', '奶奶|nǎinai|grandma', '去年|qùnián|last year']),
    write_sentences([('过年了，跟爷爷问好。', 'Guònián le, gēn yéye wènhǎo.', 'It is New Year: wish Grandpa well.', '爷爷，过年好！'),
                     ('奶奶来了！告诉大家。', 'Nǎinai lái le! Gàosu dàjiā.', 'Tell everyone that Grandma has arrived.', '奶奶来了！'),
                     ('说：你去爷爷家过年。', 'Shuō: nǐ qù yéye jiā guònián.', 'Say that you are going to Grandpa’s home for New Year.', '我去爷爷家过年。'),
                     ('问一问来了几个人。', 'Wèn yi wèn lái le jǐ gè rén.', 'Ask how many people have come.', '来了几个人？')]),
    listen_circle([['红包', '灯笼', '春联'], ['饺子', '包子', '年夜饭'], ['烟花', '舞龙', '鞭炮'], ['今年', '每年', '新年'], ['七岁', '九岁', '十岁']],
                  ['灯笼', '饺子', '舞龙', '每年', '九岁']),
    read_match([('过年了！', 'It is New Year!'), ('爷爷给我红包。', 'Grandpa gives me a red packet.'), ('门口挂了灯笼。', 'Lanterns hang by the door.'),
                ('我们一起包饺子。', 'We make dumplings together.'), ('快来看烟花！', 'Come quickly and see the fireworks!'),
                ('奶奶，您快看！', 'Grandma, look, quick!')]),
    choice_write('用“龙、饺、灯”里的一个字写一句话，写在这一页下面。', 'Yòng “lóng, jiǎo, dēng” lǐ de yí gè zì xiě yí jù huà, xiě zài zhè yí yè xiàmiàn.',
                 'Choose 龙, 饺 or 灯 and write a sentence with it at the bottom of this page.', ['我看舞龙。', '这是灯。'])]))

# ================================================================ front matter: the numbers the book now teaches
total = {'core': sum(len(PLAN[f'B1U{n}']['core']) for n in range(1, 9)), 'choice': sum(len(PLAN[f'B1U{n}']['choice']) for n in range(1, 9))}
rows = [len([b for b in x['blocks'] if b['type'] == 'characters_core'][0]['recognise_row']) for x in UNITS]
total['rec'] = sum(rows)


def cn(n):
    d = '零一二三四五六七八九'
    if n < 100:
        return (d[n // 10] if n >= 20 else '') + ('十' if n >= 10 else '') + (d[n % 10] if n % 10 else '')
    t, o = divmod(n - 100, 10)
    return '一百' + ((d[t] + '十' + (d[o] if o else '')) if t else ('零' + d[o] if o else ''))


def put(x, k, a, b):
    assert x[k].count(a) == 1, (k, a, x[k])
    x[k] = x[k].replace(a, b)


fm = D['bands'][0]['front_matter']
par = fm['dear_student']['paragraphs']
put(par, 2, '每一课有七到十个要写的字，要认的字有十二到十八个', f'每一课有九到十个要写的字，要认的字有{cn(min(rows))}到{cn(max(rows))}个'
    if min(len(PLAN[f'B1U{n}']['core']) for n in range(1, 9)) >= 9 else par[2].split('，还有')[0])
put(par, 6, '你会写六十七个字', f'你会写{cn(total["core"])}个字')
put(par, 6, '会读二十九个拓展字', f'会读{cn(total["choice"])}个拓展字')
put(par, 6, '还会认一百二十个常用字', f'还会认{cn(total["rec"])}个常用字')
put(par, 6, '还可以再多写二十九个', f'还可以再多写{cn(total["choice"])}个')
en_ = fm['dear_student']
lo, hi = min(len(PLAN[f'B1U{n}']['core']) for n in range(1, 9)), max(len(PLAN[f'B1U{n}']['core']) for n in range(1, 9))
NUM_EN = {7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten'}
span = f'between {NUM_EN[lo]} and {NUM_EN[hi]}'
put(en_, 'en', 'between seven and ten characters to write, between 12 and 18 to recognise',
    f'{span} characters to write, between {min(rows)} and {max(rows)} to recognise')
put(en_, 'en', 'you will write 67 core characters, read 29 extension characters, and recognise 120',
    f'you will write {total["core"]} core characters, read {total["choice"]} extension characters, and recognise {total["rec"]}')
put(en_, 'en', 'you can write 29 more', f'you can write {total["choice"]} more')
cv = fm['conventions']
put(cv[0], 'en', 'Between seven and ten characters a unit', f'{span[0].upper() + span[1:]} characters a unit')
put(cv[1], 'en', 'Between 12 and 18 characters a unit, 120 in the book', f'Between {min(rows)} and {max(rows)} characters a unit, {total["rec"]} in the book')
save('content_b1.json', D)
raw = open(os.path.join(TB, 'support_approved.json'), encoding='utf-8').read()
sa = json.loads(raw)
sa['books']['1']['巾'] = 'the radical of 师, named on its card in Unit 7'
save('support_approved.json', sa)
print('totals', total, 'rows', rows)

seeds = load('design/book1/plan_seeds.json')
for n in ('6', '7', '8'):
    seeds[n] = {}
save('design/book1/plan_seeds.json', seeds)

# ================================================================ pictures: anchors follow the exercise numbers
p = 'design/book1/illustrations/manifest.json'
M = load(p)
for e in M['images']:
    if e['unit'] in (6, 7, 8) and e['block'] == 'exercises' and e['anchor'].startswith('exercises item'):
        e['anchor'] = refs(e['anchor'], NEW[e['unit']])
save(p, M)

# ================================================================ stroke data and parts
STROKES = load('design/strokes/stroke-data.json')
PKG = os.environ.get('HANZI_DATA', '/home/user/hw/package')
for ch in sorted(set(NEW_CARDS) | {c for r in ROWS.values() for c in r}):
    if ch not in STROKES:
        a = json.load(open(os.path.join(PKG, ch + '.json'), encoding='utf-8'))
        STROKES[ch] = {'s': a['strokes'], 'm': a['medians']}
for ch, c in NEW_CARDS.items():
    assert c['stroke_count'] == len(STROKES[ch]['s']), (ch, c['stroke_count'], len(STROKES[ch]['s']))
save('design/strokes/stroke-data.json', STROKES, None, sep=(',', ':'))
pp = load('design/strokes/parts.json')
for ch, v in PARTS.items():
    lens = [int(x) for x in v.split()]
    assert sum(lens) == len(STROKES[ch]['s']), (ch, lens, len(STROKES[ch]['s']))
    pp['parts'][ch] = lens
save('design/strokes/parts.json', pp, 0)

# ================================================================ progression, schedule
prog = load('character_progression_v2.json')
ch_ = prog['characters']
have = {c['character']: c for c in ch_}
pin = {c['character']: c['pinyin'] for u_ in UNITS for b in u_['blocks'] if b['type'] in ('characters_core', 'extension') for c in b['cards']}
for n in (6, 7, 8):
    want = PLAN[f'B1U{n}']
    new_rows = [dict(character=c, pinyin=have[c]['pinyin'] if c in have else pin[c], band=1, unit=n, tier=t)
                for t, k in (('core', 'core'), ('ext', 'choice')) for c in want[k]]
    mine = [c for c in ch_ if (c['band'], c['unit']) == (1, n)]
    at = ch_.index(mine[0])
    ch_[:] = [c for c in ch_ if c not in mine and c['character'] not in {r['character'] for r in new_rows}]
    ch_[at:at] = new_rows
    prog['writing_table_v3']['units'][f'B1U{n}'] = {'core': len(want['core']), 'ext': len(want['choice'])}
prog['writing_table_v3']['units'] = dict(sorted(prog['writing_table_v3']['units'].items()))
save('character_progression_v2.json', prog, 2)

r = load('recognise_schedule.json')
added, removed = {}, {}
for n in (6, 7, 8):
    k = f'B1U{n}'
    row = r['units'][k]
    old = {x['character']: x for x in row}
    now = []
    for c in ROWS[n]:
        if c in old:
            now.append(old[c])
        else:
            now.append({'character': c, 'pinyin': OLD[c]['pinyin'] if c in OLD else ROWS[n][c]['words'][0]['pinyin'], 'place': 'kept'})
    removed[k] = ''.join(c for c in old if c not in ROWS[n])
    added[k] = ''.join(c for c in ROWS[n] if c not in old)
    r['units'][k] = now
r['changes'].append({'date': '2026-12-31', 'what': 'Writing table V3 in B1U6-B1U8 (John, 31 Dec 2026: 做六到八). Characters with a writing card of their own now '
                     'leave the rows; 菜, 肉, 蛋, 门, 坐, 纸, 福, 火, 乐, 新 and 岁 have no card in these units any more and are read only '
                     '(all are written later in Books 2-4).', 'added': added, 'removed': removed})
save('recognise_schedule.json', r)

# ================================================================ teacher-side Unit of Work records
ABOUT = load('vcaa/units/b1u05.json')['level_marks']['about']
for n in (6, 7, 8):
    f = f'vcaa/units/b1u0{n}.json'
    v = load(f)
    v = refs(v, NEW[n])
    for e in v['exercise_map']:
        e['n'] = NEW[n].get(e['n'], e['n'])
    items = next(b for b in UNITS[n - 1]['blocks'] if b['type'] == 'exercises')['items']
    done = {e['n'] for e in v['exercise_map']}
    for i in items:                      # the new exercises get a record beside the one they are closest to
        if i['n'] not in done:
            near = min(v['exercise_map'], key=lambda e: abs(e['n'] - i['n']))
            v['exercise_map'].append(dict(near, n=i['n'], builds_on='added with writing table V3 (31 Dec 2026)'))
    v['exercise_map'].sort(key=lambda e: e['n'])
    v['level_marks'] = {'about': ABOUT, 'optional': [i['n'] for i in items if i.get('stream') == 'L'], 'core_sentence_frames': FRAMES[n]}
    want = PLAN[f'B1U{n}']
    v['writing_table_v3'] = {'signed': 'John, 29 Dec 2026: 签字，先做 B1U4; rolled to Units 6-8 on 31 Dec 2026',
                             'core': want['core'], 'choice': want['choice'], 'read_only': ''.join(ROWS[n]),
                             'choice_note': '选做 is decided unit by unit. Nothing in the texts, exercises, homework or test questions 1 to 4 needs it.',
                             'time_note': 'A Saturday class is 3 hours with about 2 hours of real teaching. All minutes are estimates, not yet tried in class.'}
    save(f, v)
# other units' records that point at these units' exercises
for k in range(1, 9):
    path = f'vcaa/units/b1u0{k}.json'
    raw = open(os.path.join(TB, path), encoding='utf-8').read()
    for q in (6, 7, 8):
        if k != q:
            raw = re.sub(rf'(B1U{q} items? )(\d+(?:(?:–|, | and )\d+)*)',
                         lambda g: g[1] + re.sub(r'\d+', lambda y: str(NEW[q].get(int(y[0]), int(y[0]))), g[2]), raw)
    open(os.path.join(TB, path), 'w', encoding='utf-8').write(raw)
print('patched')
