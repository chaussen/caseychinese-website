#!/usr/bin/env python3
"""Book 1 Units 1-3 on writing table V3, in the layout John approved for Units 4 and 5 (30 Dec 2026: "i approve this version").

    python3 _archive/run16_b1u1_u3/patch_b1u123.py       run once from textbooks/, on commit f8872d0, then
    pinyin_sync --fix for the four books and build_backmatter twice (see AGENTS.md)

Content changes stay small: the exercises keep their words; what changes is which characters are written (table V3), the order
and section headings, which exercises are 拓展, the take-home copying, one 闯关小挑战 a unit, and the card data.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from cards_u123 import NEW_CARDS, PARTS, ROWS          # noqa: E402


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
if 'unit_test' in {b['type'] for b in UNITS[0]['blocks']}:
    sys.exit('already run')
OLD = {}                  # every character card the three units have today
for u in UNITS[:5]:
    for b in u['blocks']:
        if b['type'] in ('characters_core', 'extension'):
            for c in b['cards']:
                OLD.setdefault(c['character'], c)

# ---------------------------------------------------------------- order of the exercises, in OLD numbers (0 and 't' are new)
ORDER = {1: [1, 2, 3, 8, 4, 'r', 5, 6, 7, 9, 10, 11, 13, 'k', 12, 14, 15, 16, 17, 18, 19, 20, 21, 22],
         2: [1, 0, 2, 3, 6, 8, 4, 5, 7, 9, 10, 11, 12, 15, 14, 16, 21, 18, 19, 22, 13, 17, 20, 23],
         3: [1, 3, 2, 4, 5, 14, 11, 6, 12, 7, 8, 9, 10, 'w', 13, 15, 16, 17, 21, 18, 20, 19, 22, 23]}
NEW = {n: {old: k for k, old in enumerate(o, 1) if isinstance(old, int) and old} for n, o in ORDER.items()}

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
SECTIONS = {1: [(1, LISTEN), (4, WORDS), (9, WRITING), (12, READING), (19, ASK)],
            2: [(1, LISTEN), (4, WORDS), (9, WRITING), (15, READING),
                (19, ('画一画，说一说我的家', 'Huà yi huà, shuō yi shuō wǒ de jiā', 'Draw and talk about your family'))],
            3: [(1, LISTEN), (11, WORDS), (7, WRITING), (15, READING), (20, ASK)]}
# 拓展, and what a child can do alone (teacher page only). Old numbers; 0 and 't' are the new exercises.
EXT = {1: {5, 15, 17, 18, 20}, 2: {7, 13, 14, 20, 21}, 3: {6, 16, 17, 19, 21, 'w'}}
SOLO = {1: {4, 7, 12, 14, 17, 21}, 2: {0, 7, 10, 11, 14, 15, 18, 19}, 3: {3, 6, 8, 11, 12, 'w'}}
# writing tasks: old number -> (key words, may be written in Pinyin)
WRITE = {
    1: {9: ('你好我是叫人不再见', False), 10: ('叫 是 人 再', False), 11: ('我 是 不', False), 13: ('我 叫', True),
        16: ('不 是 人', False), 17: ('我', False), 21: ('我 叫', False)},
    2: {9: ('的爸妈家有几口个也', False), 10: ('的 有', False), 12: ('我 有', True), 14: ('', True), 16: ('家 有 口 人', False),
        18: ('', False), 19: ('爸 妈 我', False), 21: ('爸 妈 家 有 口 人 的', False), 22: ('我 是 爸 家 有 口 人', False)},
    3: {7: ('一二三四五六七八九十', False), 8: ('二 四 五 六 十', False), 10: ('是 的 一 二 三', True), 13: ('是 的 我 个', False),
        15: ('有 的 一 三 也', True), 21: ('九 个 三 一 也', False), 22: ('我 的 有 个', True)}}
FRAMES = {1: ['我叫', '叫什么', '我是', '老师好'], 2: ['几口人', '我家有', '没有', '这是我'], 3: ['一到十|数一数', '张', '什么颜色', '喜欢.色']}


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
    assert sorted(items) == sorted(x for x in ORDER[n] if isinstance(x, int) and x), (n, sorted(items))
    items.update(new_items)
    out = [dict(items[old], n=k) for k, old in enumerate(ORDER[n], 1)]
    for i in out:
        if 'follows' in i:
            i['follows'] = m[i['follows']]
    B['exercises']['items'] = out
    at = {old: k for k, old in enumerate(ORDER[n], 1)}
    B['exercises']['sections'] = [S(at[old], *h) for old, h in SECTIONS[n]]
    return u, B, {old: out[k - 1] for old, k in at.items()}


# John, 30 Dec: a writing exercise may offer Pinyin as an option (a hint, not a way of teaching)
NEW_WORDS = dict(hint_zh='生词可写拼音', hint_pinyin='Shēngcí kě xiě pīnyīn', hint_en='Pinyin is fine for new words.')


def finish(n, B, E):
    """E: the exercises by OLD number."""
    want = PLAN[f'B1U{n}']
    for old, i in E.items():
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


def match(label, prompt, py, en, pairs, order, note):
    return {'kind': 'match', 'label_zh': label, 'prompt_zh': prompt, 'prompt_pinyin': py, 'prompt_en': en, 'pairs': pairs,
            'answer': 'as listed', 'order': order, 'answer_note': note, 'stream': 'core', 'purpose': 'RM', 'skill': '读写', 'response_ui': 'none'}


def home(B, days):
    rw = next(x for x in B['take_home']['tracks'] if x['stream'] == 'read_write')
    old = {d['day']: d for d in rw['days']}
    rw['days'] = [d(old) if callable(d) else d for d in days]


def test_block(parts):
    return {'type': 'unit_test', 'title_zh': '闯关小挑战', 'title_en': 'Mini Challenge', 'parts': parts}


def pinyin_write(words, must):
    return {'n': 1, 'kind': 'pinyin_write', 'skill': '读写', 'prompt_zh': '看拼音，写汉字。', 'prompt_pinyin': 'Kàn pīnyīn, xiě Hànzì.',
            'prompt_en': 'Read the Pinyin and write the characters.',
            'words': [dict(zip(('answer', 'answer_pinyin', 'en'), w.split('|'))) for w in words], 'must_write': must.split(' ')}


def write_sentences(cues, answer, must):
    return {'n': 2, 'kind': 'write_sentences', 'skill': '读写', 'prompt_zh': '自己写四句话。', 'prompt_pinyin': 'Zìjǐ xiě sì jù huà.',
            'prompt_en': 'Write four sentences on your own, in characters.',
            'cues': [dict(zip(('zh', 'pinyin', 'en'), c)) for c in cues], 'answer': answer, 'must_write': must.split(' ')}


def listen_circle(rows, script):
    return {'n': 3, 'new_page': True, 'kind': 'listen_circle', 'skill': '听说', 'prompt_zh': '听老师说，圈一圈。', 'prompt_pinyin': 'Tīng lǎoshī shuō, quān yi quān.',
            'prompt_en': 'Listen to your teacher and circle what you hear.', 'rows': rows, 'script_zh': script, 'answer': script}


def read_match(pairs):
    return {'n': 4, 'kind': 'read_match', 'skill': '读写', 'prompt_zh': '读一读，连一连。', 'prompt_pinyin': 'Dú yi dú, lián yi lián.',
            'prompt_en': 'Read each sentence and match it to its meaning.',
            'pairs': [dict(left=a, right=b) for a, b in pairs], 'order': [3, 5, 0, 4, 2, 1], 'answer': 'as listed'}


def choice_write(chars, py, en, answer):
    return {'n': 5, 'kind': 'choice_write', 'skill': '读写', 'choice': True,
            'prompt_zh': f'用“{chars}”里的一个字写一句话，写在这一页下面。', 'prompt_pinyin': f'Yòng “{py}” lǐ de yí gè zì xiě yí jù huà, xiě zài zhè yí yè xiàmiàn.',
            'prompt_en': f'Choose one of {en} and write a sentence with it at the bottom of this page. Use Pinyin for any other character you need.',
            'answer': answer}


# ================================================================ Unit 1
RADICAL = {'kind': 'find_radical', 'label_zh': '找一找单人旁', 'prompt_zh': '找一找有单人旁的字，圈出来。',
           'prompt_pinyin': 'Zhǎo yi zhǎo yǒu dānrénpáng de zì, quān chūlai.',
           'prompt_en': 'Which characters have 亻 on the left (单人旁)? Circle them.',
           'options': ['你', '好', '们', '叫', '他', '她', '什', '我'],
           'options_pinyin': ['nǐ', 'hǎo', 'men', 'jiào', 'tā', 'tā', 'shén', 'wǒ'],
           'answer': ['你', '们', '他', '什'],
           'answer_note': {'zh': '“亻”就是“人”。“她”的左边是“女”，不是“亻”：和“他”比一比。',
                           'en': '亻 is 人, a person. 她 has 女 on the left, not 亻: compare it with 他.'},
           'stream': 'core', 'purpose': 'RC', 'skill': '读写', 'response_ui': 'none'}
ABOUT_ME = {'kind': 'write_sentence', 'label_zh': '是和不是', 'prompt_zh': '照第一句写两句话，整句写在格子里。第一句是例子。',
            'prompt_pinyin': 'Zhào dì-yī jù xiě liǎng jù huà, zhěng jù xiě zài gézi lǐ. Dì-yī jù shì lìzi.',
            'prompt_en': 'Write two sentences about yourself like the first one, which is the example: what you are and what you are not. Write each whole sentence in the squares.',
            'stem_zh': ['我不是老师。', '我是……', '我不是……'],
            'stem_pinyin': ['Wǒ bú shì lǎoshī.', 'Wǒ shì ……', 'Wǒ bú shì ……'],
            'model_first': True, 'answer': ['我不是老师。', '我是学生。', '我不是王老师。'],
            'answer_note': {'zh': '“我”“是”“不”写汉字，别的词可以看着书抄，也可以写拼音。',
                            'en': 'Write 我, 是 and 不 in characters; other words may be copied from the book or written in Pinyin.'},
            'must_write': ['我', '是', '不'], 'pinyin_ok': True,
            'stream': 'core', 'purpose': 'WS', 'skill': '读写', 'response_ui': 'grid'}
u, B, E = unit(1, {'r': RADICAL, 'k': ABOUT_ME})
# three to a row: the nine characters stay on one page (by eye)
E[9].update(stem_zh=['你好我', '是叫人', '不再见'], answer=['你好我', '是叫人', '不再见'])
E[17]['answer'] = ['她', '他', '她', '我']
E[17]['answer_note'] = {'zh': '① 画王老师；② 画明明；③ 画小红；④ 画自己。', 'en': 'Draw Ms Wang for 1, Mingming for 2, Xiaohong for 3 and yourself for 4.'}
E[21]['answer'] = ['我叫……。']
# the name goes on a ruled line: letters of a name do not fit squares
E[13].update(model_first=True, response_ui='blank', prompt_en='Write 我叫 and your own name, like the example.')
finish(1, B, E)
B['i_can']['statements'].append({'zh': '我会自己写“你好”“再见”和“我叫……”。', 'en': 'On my own I can write 你好, 再见 and 我叫…….',
                                 'pinyin': 'Wǒ huì zìjǐ xiě “nǐ hǎo” “zàijiàn” hé “wǒ jiào ……”.'})
home(B, [
    {'day': 1, 'task_zh': '写你、好、我、是、叫，每个字写六遍。', 'task_en': 'Write 你, 好, 我, 是 and 叫, six times each.',
     'task_pinyin': 'Xiě nǐ, hǎo, wǒ, shì, jiào, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'must_write': list('你好我是叫'),
     'choice': {'zh': '上面五个字改成写三遍，再把姓写九遍。', 'en': 'Write the five characters above three times each instead, then 姓 nine times.',
                'pinyin': 'Shàngmiàn wǔ gè zì gǎi chéng xiě sān biàn, zài bǎ xìng xiě jiǔ biàn.'}},
    {'day': 2, 'task_zh': '写人、不、再、见，每个字写六遍。', 'task_en': 'Write 人, 不, 再 and 见, six times each.',
     'task_pinyin': 'Xiě rén, bù, zài, jiàn, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'follows': 1, 'must_write': list('人不再见'),
     'choice': {'zh': '上面四个字改成写三遍，再把亚写六遍。', 'en': 'Write the four characters above three times each instead, then 亚 six times.',
                'pinyin': 'Shàngmiàn sì gè zì gǎi chéng xiě sān biàn, zài bǎ yà xiě liù biàn.'}},
    lambda o: dict(o[2], day=3, task_zh=o[2]['task_zh'].rstrip('。') + '。再读拓展阅读《我们班》，圈出“老师”和“同学”。',
                   task_en=o[2]['task_en'] + ' Then read the extension text "Our Class" and circle 老师 and 同学.',
                   task_pinyin=o[2]['task_pinyin'].rstrip('.') + '. ' + o[3]['task_pinyin']),
    lambda o: dict(o[4], day=4, must_write=['好', '我', '叫'], pinyin_ok=True, answer=['王老师好！我叫……。']),
    lambda o: dict(o[5], day=5, must_write=['你', '好', '我', '叫', '再', '见'], pinyin_ok=True, answer=['你好！我叫……。再见！'])])
B['extension']['writing_task']['choice'] = True
u['blocks'].append(test_block([
    pinyin_write(['你好|nǐ hǎo|hello', '再见|zàijiàn|goodbye', '我是|wǒ shì|I am', '不是|bú shì|is not', '好人|hǎorén|a good person'],
                 '你 好 再 见 我 是 不 人'),
    write_sentences([('跟新同学问好，怎么说？', 'Gēn xīn tóngxué wènhǎo, zěnme shuō?', 'Say hello to a new classmate.'),
                     ('老师问：“你叫什么名字？”你怎么回答？', 'Lǎoshī wèn: “Nǐ jiào shénme míngzi?” Nǐ zěnme huídá?', 'Your teacher asks your name. Answer in a full sentence.'),
                     ('老师问：“你是不是老师？”用三个字回答。', 'Lǎoshī wèn: “Nǐ shì bu shì lǎoshī?” Yòng sān gè zì huídá.', 'Your teacher asks if you are a teacher. Answer in three characters: I am not.'),
                     ('下课了，跟老师说什么？', 'Xiàkè le, gēn lǎoshī shuō shénme?', 'Class is over. What do you say?')],
                    ['你好！', '我叫……。', '我不是。', '再见！'], '你 好 我 叫 不 是 再 见'),
    listen_circle([['你好', '您好', '老师好'], ['早上好', '再见', '你好'], ['是', '不是', '叫'], ['我们', '你们', '他们'], ['对不起', '谢谢', '不客气']],
                  ['您好', '再见', '不是', '他们', '对不起']),
    read_match([('你叫什么名字？', 'What is your name?'), ('我不是中国人。', 'I am not Chinese.'), ('她是中文老师。', 'She is a Chinese teacher.'),
                ('这是小红。', 'This is Xiaohong.'), ('我们都学中文。', 'We all learn Chinese.'), ('老师再见！', 'Goodbye, teacher!')]),
    choice_write('姓、亚', 'xìng, yà', '姓 and 亚', ['我姓王。', '我是澳大利亚人。'])]))

# ================================================================ Unit 2
_t = next(b for b in UNITS[1]['blocks'] if b['type'] == 'text')
assert _t['paragraphs_zh'][2].startswith('我爸爸是中国人，我妈妈是澳大利亚人。')
_t['paragraphs_zh'][2] = _t['paragraphs_zh'][2].replace('我妈妈是澳大利亚人', '我妈妈不是中国人，她是澳大利亚人')
_a = 'wǒ māma shì Àodàlìyàrén'
assert _a in _t['paragraphs_pinyin'][2]
_t['paragraphs_pinyin'][2] = _t['paragraphs_pinyin'][2].replace(_a, 'wǒ māma bú shì Zhōngguórén, tā shì Àodàlìyàrén')
u, B, E = unit(2, {0: match(
    '几口人', '数一数图上的人，再读一读，连一连。', 'Shǔ yi shǔ tú shàng de rén, zài dú yi dú, lián yi lián.',
    'Count the people in each picture, read the words and match each family to its people.',
    [{'left': w, 'left_pinyin': p, 'icon': ic, 'right': r} for w, p, ic, r in (
        ('两口人', 'liǎng kǒu rén', 'ppl2', '妈妈和我'),
        ('三口人', 'sān kǒu rén', 'ppl3', '爸爸、妈妈和我'),
        ('四口人', 'sì kǒu rén', 'ppl4', '爸爸、妈妈、弟弟和我'),
        ('五口人', 'wǔ kǒu rén', 'ppl5', '爸爸、妈妈、哥哥、弟弟和我'))],
    [2, 0, 3, 1],
    {'zh': '第一次来的同学也能做第一题和第二题。连好以后，问一问：“你家有几口人？”',
     'en': 'A child on a first visit can do items 1 and 2. Once matched, ask round: 你家有几口人？'})})
E[9].update(stem_zh=list('的爸妈家有几口个也'), answer=list('的爸妈家有几口个也'))
E[19]['answer'] = ['爸爸、妈妈、我……']
E[19]['answer_note'] = {'zh': '画家人，每个人写上：爸爸、妈妈……不会写的可以写拼音。', 'en': 'Draw your family and label each person. Pinyin is fine for a word you cannot write yet.'}
B['review']['find_task'] = {'zh': '想一想：见面说什么？走的时候说什么？圈出这两句话里的字，读一遍。',
                            'en': 'Think back: what do you say when you meet, and when you leave? Circle the characters for those two and read them aloud.',
                            'pinyin': 'Xiǎng yi xiǎng: jiànmiàn shuō shénme? Zǒu de shíhou shuō shénme? Quān chū zhè liǎng jù huà lǐ de zì, dú yí biàn.'}
finish(2, B, E)
B['i_can']['statements'].append({'zh': '我会自己写“我家有＿口人”。', 'en': 'On my own I can write 我家有＿口人.', 'pinyin': 'Wǒ huì zìjǐ xiě “wǒ jiā yǒu ＿ kǒu rén”.'})
home(B, [
    {'day': 1, 'task_zh': '写的、爸、妈、家、有，每个字写六遍。', 'task_en': 'Write 的, 爸, 妈, 家 and 有, six times each.',
     'task_pinyin': 'Xiě de, bà, mā, jiā, yǒu, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'must_write': list('的爸妈家有'),
     'choice': {'zh': '上面五个字改成写三遍，再把阿、姨、婆各写三遍。', 'en': 'Write the five characters above three times each instead, then 阿, 姨 and 婆 three times each.',
                'pinyin': 'Shàngmiàn wǔ gè zì gǎi chéng xiě sān biàn, zài bǎ ā, yí, pó gè xiě sān biàn.'}},
    {'day': 2, 'task_zh': '写几、口、个、也，每个字写六遍。', 'task_en': 'Write 几, 口, 个 and 也, six times each.',
     'task_pinyin': 'Xiě jǐ, kǒu, gè, yě, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'follows': 1, 'must_write': list('几口个也'),
     'choice': {'zh': '上面四个字改成写三遍，再把弟、妹各写两遍。', 'en': 'Write the four characters above three times each instead, then 弟 and 妹 twice each.',
                'pinyin': 'Shàngmiàn sì gè zì gǎi chéng xiě sān biàn, zài bǎ dì, mèi gè xiě liǎng biàn.'}},
    lambda o: dict(o[2], day=3),
    lambda o: dict(o[4], day=4, must_write=['我', '是', '人'], pinyin_ok=True, answer=['这是我爷爷。他是中国人。']),
    lambda o: {'day': 5, 'task_zh': '画一张家人图：左边是爸爸家的人，右边是妈妈家的人，写上他们是谁。在图下面写三句话：这是谁？家里有几口人？有没有哥哥、姐姐？',
               'task_en': o[3]['task_en'] + ' ' + o[5]['task_en'].replace('Under your family chart, write', 'Under it write'),
               'task_pinyin': o[3]['task_pinyin'].rstrip('.') + '. Zài tú xiàmiàn xiě sān jù huà: Zhè shì shéi? Jiā lǐ yǒu jǐ kǒu rén? Yǒu méiyǒu gēge, jiějie?',
               'purpose': 'HT', 'must_write': ['爸', '妈', '家', '有', '几', '口', '人'], 'pinyin_ok': True,
               'answer': ['爸爸家、妈妈家……', '这是我爸爸。', '我家有四口人。', '我没有哥哥。']}])
B['extension']['writing_task']['choice'] = True
u['blocks'].append(test_block([
    pinyin_write(['爸爸|bàba|dad', '妈妈|māma|mum', '我家|wǒ jiā|my family', '几口|jǐ kǒu|how many people', '也有|yě yǒu|also have'],
                 '爸 妈 我 家 几 口 也 有'),
    write_sentences([('你家有几口人？数字可以写 1、2、3。', 'Nǐ jiā yǒu jǐ kǒu rén? Shùzì kěyǐ xiě 1, 2, 3.', 'How many people are in your family? Numbers may be digits.'),
                     ('问同学家里有几口人，怎么问？', 'Wèn tóngxué jiā lǐ yǒu jǐ kǒu rén, zěnme wèn?', 'Ask a classmate how many people are in their family.'),
                     ('同学说：“我家有4口人。”你家也是4口人，用“也”说一说。', 'Tóngxué shuō: “Wǒ jiā yǒu 4 kǒu rén.” Nǐ jiā yě shì 4 kǒu rén, yòng “yě” shuō yi shuō.', 'A classmate says their family has four people. So does yours: say so with 也.'),
                     ('写一个家里人叫什么名字，用“我”和“叫”。', 'Xiě yí gè jiā lǐ rén jiào shénme míngzi, yòng “wǒ” hé “jiào”.', 'Write the name of someone in your family, using 我 and 叫. The name may be in Pinyin.')],
                    ['我家有4口人。', '你家有几口人？', '我家也有4口人。', '我妈妈叫……。'], '我 家 有 口 人 你 几 也 妈 叫'),
    listen_circle([['爸爸', '妈妈', '爷爷'], ['哥哥', '弟弟', '姐姐'], ['外公', '阿姨', '外婆'], ['有', '没有', '也有'], ['两口', '几口', '五口']],
                  ['妈妈', '弟弟', '阿姨', '没有', '几口']),
    read_match([('我家有五口人。', 'There are five people in my family.'), ('我没有妹妹。', 'I have no younger sister.'), ('他们都说中文。', 'They all speak Chinese.'),
                ('这是谁？', 'Who is this?'), ('你家有几口人？', 'How many people are in your family?'), ('我的弟弟还小。', 'My younger brother is still little.')]),
    choice_write('姨、阿、婆、弟、妹', 'yí, ā, pó, dì, mèi', '姨, 阿, 婆, 弟 and 妹', ['我有弟弟。', '阿姨好！'])]))

# ================================================================ Unit 3
OWN = {'kind': 'write_sentence', 'label_zh': '我的卡片', 'prompt_zh': '画几张卡片，涂上颜色。照第一句写两句话。第一句是例子。',
       'prompt_pinyin': 'Huà jǐ zhāng kǎpiàn, tú shàng yánsè. Zhào dì-yī jù xiě liǎng jù huà. Dì-yī jù shì lìzi.',
       'prompt_en': 'Draw some cards and colour them. Write two sentences like the first one, which is the example. Write each whole sentence in the boxes.',
       'stem_zh': ['我有三张红色的。', '我有＿张＿色的。', '我有＿张＿色的。'],
       'stem_pinyin': ['Wǒ yǒu sān zhāng hóngsè de.', 'Wǒ yǒu ＿ zhāng ＿ sè de.', 'Wǒ yǒu ＿ zhāng ＿ sè de.'],
       'model_first': True, 'answer': ['我有三张红色的。', '我有两张蓝色的。', '我有一张绿色的。'],
       'answer_note': {'zh': '数字用汉字写。颜色字看着书抄，也可以写拼音。', 'en': 'Write the number in characters. The colour may be copied from the book or written in Pinyin.'},
       'stream': 'core', 'purpose': 'WS', 'skill': '读写', 'response_ui': 'grid', 'must_write': ['我', '有', '一', '二', '三', '的'], 'pinyin_ok': True}
u, B, E = unit(3, {'w': OWN})
NUM = dict(zip('一二三四五六七八九十', range(1, 11)))
E[3]['pairs'] = [{'left': '', 'icon': f"dots{NUM[p['left']]}", 'right': p['left']} for p in E[3]['pairs']]
E[3].update(prompt_zh='数一数有几个点，连一连。', prompt_pinyin='Shǔ yi shǔ yǒu jǐ gè diǎn, lián yi lián.',
            prompt_en='Count the dots and match each group to its number.', order=[3, 6, 0, 7, 2, 5, 1, 4])
E[8]['stem_zh'] += ['十加二是＿＿。', '十加五是＿＿。', '四个十是＿＿。']
E[8]['stem_pinyin'] += ['Shí jiā èr shì ＿＿.', 'Shí jiā wǔ shì ＿＿.', 'Sì gè shí shì ＿＿.']
E[8]['answer'] += ['十二', '十五', '四十']
E[20]['questions_zh'].append('几个人喜欢红色？')
E[20]['questions_pinyin'].append('Jǐ gè rén xǐhuan hóngsè?')
E[20]['answer'].append('＿个人喜欢红色。')
B['review']['find_task'] = {'zh': '想一想：上一课哪些字有女字旁？圈出来，读一遍。', 'en': 'Think back: which characters from the last unit have 女 on the left? Circle them and read them aloud.',
                            'pinyin': 'Xiǎng yi xiǎng: shàng yí kè nǎxiē zì yǒu nǚzìpáng? Quān chūlai, dú yí biàn.'}
finish(3, B, E)
B['i_can']['statements'].append({'zh': '我会自己写一到十。', 'en': 'On my own I can write the numbers one to ten.', 'pinyin': 'Wǒ huì zìjǐ xiě yī dào shí.'})
home(B, [
    {'day': 1, 'task_zh': '写一、二、三、四、五，每个字写六遍。', 'task_en': 'Write 一, 二, 三, 四 and 五, six times each.',
     'task_pinyin': 'Xiě yī, èr, sān, sì, wǔ, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'must_write': list('一二三四五'),
     'choice': {'zh': '上面五个字改成写三遍，再把黄、蓝各写两遍。', 'en': 'Write the five characters above three times each instead, then 黄 and 蓝 twice each.',
                'pinyin': 'Shàngmiàn wǔ gè zì gǎi chéng xiě sān biàn, zài bǎ huáng, lán gè xiě liǎng biàn.'}},
    {'day': 2, 'task_zh': '写六、七、八、九、十，每个字写六遍。', 'task_en': 'Write 六, 七, 八, 九 and 十, six times each.',
     'task_pinyin': 'Xiě liù, qī, bā, jiǔ, shí, měi gè zì xiě liù biàn.', 'purpose': 'HC', 'follows': 1, 'must_write': list('六七八九十'),
     'choice': {'zh': '上面五个字改成写两遍，再把绿、数各写两遍。', 'en': 'Write the five characters above twice each instead, then 绿 and 数 twice each.',
                'pinyin': 'Shàngmiàn wǔ gè zì gǎi chéng xiě liǎng biàn, zài bǎ lǜ, shù gè xiě liǎng biàn.'}},
    lambda o: dict(o[2], day=3, task_zh=o[2]['task_zh'].rstrip('。') + '。再读拓展阅读《小红的卡片》，回答后面的问题。',
                   task_en=o[2]['task_en'] + ' Then read "Xiaohong’s Cards" and answer the questions after it.',
                   task_pinyin=o[2]['task_pinyin'].rstrip('.') + '. ' + o[3]['task_pinyin']),
    lambda o: dict(o[4], day=4, must_write=['爸'], pinyin_ok=True, answer=['爸爸喜欢红色。']),
    lambda o: dict(o[5], day=5, must_write=['有', '个', '我', '的'], pinyin_ok=True, answer=['喜欢红色的有两个。', '我喜欢蓝色。'])])
B['extension']['writing_task']['choice'] = True
u['blocks'].append(test_block([
    pinyin_write(['一个|yí gè|one (of something)', '十五|shíwǔ|fifteen', '七个|qī gè|seven (of something)', '九口|jiǔ kǒu|nine people', '四十|sìshí|forty'],
                 '一 个 十 五 七 九 口 四'),
    write_sentences([('“十二”和“二十”用汉字怎么写？', '“Shí’èr” hé “èrshí” yòng Hànzì zěnme xiě?', 'Write “twelve” and “twenty” in characters.'),
                     ('五加二是几？用“是”回答。', 'Wǔ jiā èr shì jǐ? Yòng “shì” huídá.', 'What is five plus two? Answer with 是.'),
                     ('“8个”用汉字怎么写？', '“Bā gè” yòng Hànzì zěnme xiě?', 'Write “8个” in characters.'),
                     ('一、二、三，后面是什么？写三个数。', 'Yī, èr, sān, hòumiàn shì shénme? Xiě sān gè shù.', 'One, two, three: write the next three numbers.')],
                    ['十二、二十。', '是七。', '八个。', '四、五、六。'], '十 二 是 七 八 个 四 五 六') | {'prompt_zh': '用汉字写一写。', 'prompt_pinyin': 'Yòng Hànzì xiě yi xiě.', 'prompt_en': 'Write the answers in characters.'},
    listen_circle([['四', '十', '十四'], ['红色', '黄色', '绿色'], ['蓝色', '黑色', '白色'], ['两张', '三张', '几张'], ['八个', '六个', '九个']],
                  ['十四', '黄色', '蓝色', '两张', '六个']),
    read_match([('我会数一到十。', 'I can count from one to ten.'), ('那个是什么颜色？', 'What colour is that one?'), ('三张是红色的。', 'Three are red.'),
                ('我想要白色的。', 'I would like the white one.'), ('我们班有十二个同学。', 'There are twelve students in our class.'),
                ('喜欢蓝色的有四个。', 'Four like blue.')]),
    choice_write('黄、蓝、绿、数', 'huáng, lán, lǜ, shù', '黄, 蓝, 绿 and 数', ['我喜欢蓝色。', '数一数。'])]))

# front matter: the numbers of characters are the ones the book now teaches
fm = D['bands'][0]['front_matter']
par = fm['dear_student']['paragraphs']
# the writing exercises where a child puts in words of their own, by printed number; the name line in
# Unit 1 has none, since any name can be written on it
HINTS = {1: {14: NEW_WORDS}, 2: {13: NEW_WORDS, 19: NEW_WORDS, 20: NEW_WORDS}, 3: {13: NEW_WORDS, 14: NEW_WORDS, 23: NEW_WORDS}}
for n, hints in HINTS.items():
    B = {b['type']: b for b in UNITS[n - 1]['blocks']}
    for i in B['exercises']['items']:
        if i['n'] in hints:
            assert i['kind'] in ('write_sentence', 'draw_label'), (n, i['n'], i['kind'])
            i.update(hints[i['n']])
    B['extension']['writing_task'].update(NEW_WORDS)

for k, a, b in ((2, '每一课有七个要写的字（第三课有十个）、十三到十六个要认的字', '每一课有七到十个要写的字，要认的字有十二到十八个'),
                (6, '你会写五十九个字，会读二十四个拓展字，还会认一百二十二个常用字', '你会写六十七个字，会读二十九个拓展字，还会认一百二十个常用字'),
                (6, '还可以再多写二十四个', '还可以再多写二十九个')):
    assert par[k].count(a) == 1, (k, a, par[k])
    par[k] = par[k].replace(a, b)


def put(x, k, a, b):
    assert x[k].count(a) == 1, (k, a, x[k])
    x[k] = x[k].replace(a, b)


en_ = fm['dear_student']
for a, b in (('Each unit has seven characters to write (ten in Unit 3), between 13 and 16 to recognise', 'Each unit has between seven and ten characters to write, between 12 and 18 to recognise'),
             ('you will write 59 core characters, read 24 extension characters, and recognise 122', 'you will write 67 core characters, read 29 extension characters, and recognise 120'),
             ('you can write 24 more', 'you can write 29 more')):
    put(en_, 'en', a, b)
cv = fm['conventions']
put(cv[0], 'en', 'Seven characters a unit (ten in Unit 3)', 'Between seven and ten characters a unit')
put(cv[1], 'en', 'Between 13 and 16 characters a unit, 122 in the book', 'Between 12 and 18 characters a unit, 120 in the book')
put(cv[-1], 'en', 'Everyone does every exercise.', 'Everyone does every exercise except the ones marked 拓展, which are for anyone who wants more.')
save('content_b1.json', D)
raw = open(os.path.join(TB, 'support_approved.json'), encoding='utf-8').read()
sa = json.loads(raw)
sa['books']['1']['攵'] = 'the radical of 数, named on its card in Unit 3'
save('support_approved.json', sa)

# layout choices made by eye for these units named the old exercise numbers: the planner starts them afresh
seeds = load('design/book1/plan_seeds.json')
for n in ('1', '2', '3'):
    seeds[n] = {}
seeds['3'] = {'al-x3-16': 1}      # by eye: one line an answer keeps the last question of the reading on its page
save('design/book1/plan_seeds.json', seeds)

# ================================================================ pictures: anchors follow the exercise numbers
p = 'design/book1/illustrations/manifest.json'
M = load(p)
for e in M['images']:
    if e['unit'] in (1, 2, 3):
        if e['block'] == 'exercises':
            e['anchor'] = refs(e['anchor'], NEW[e['unit']])
save(p, M)

# ================================================================ stroke data and parts
STROKES = load('design/strokes/stroke-data.json')
PKG = os.environ.get('HANZI_DATA', '/home/user/hw/package')
for ch in sorted(set(NEW_CARDS) | {c for r in ROWS.values() for c in r}):
    if ch not in STROKES:
        a = json.load(open(os.path.join(PKG, ch + '.json'), encoding='utf-8'))
        STROKES[ch] = {'s': a['strokes'], 'm': a['medians']}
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
pin = {c['character']: c['pinyin'] for u_ in UNITS[:3] for b in u_['blocks'] if b['type'] in ('characters_core', 'extension') for c in b['cards']}
for n in (1, 2, 3):
    want = PLAN[f'B1U{n}']
    rows = [dict(character=c, pinyin=have[c]['pinyin'] if c in have else pin[c], band=1, unit=n, tier=t)
            for t, k in (('core', 'core'), ('ext', 'choice')) for c in want[k]]
    mine = [c for c in ch_ if (c['band'], c['unit']) == (1, n)]
    at = ch_.index(mine[0])
    ch_[:] = [c for c in ch_ if c not in mine and c['character'] not in {r['character'] for r in rows}]
    ch_[at:at] = rows
    prog['writing_table_v3']['units'][f'B1U{n}'] = {'core': len(want['core']), 'ext': len(want['choice'])}
prog['writing_table_v3']['units'] = dict(sorted(prog['writing_table_v3']['units'].items()))
save('character_progression_v2.json', prog, 2)

r = load('recognise_schedule.json')
change = {'B1U1': ('不亚姓', '他她'), 'B1U2': ('个姨阿婆妹', '哥姐'), 'B1U3': ('绿数', '红')}
reading = {'他': 'tā', '她': 'tā', '哥': 'gē', '姐': 'jiě', '红': 'hóng'}
removed, added = {}, {}
for k, (out_, in_) in change.items():
    row = r['units'][k]
    assert set(out_) <= {x['character'] for x in row} and not set(in_) & {x['character'] for x in row}, (k, row)
    row[:] = [x for x in row if x['character'] not in out_] + [{'character': c, 'pinyin': reading[c], 'place': 'kept'} for c in in_]
    removed[k], added[k] = out_, in_
r['changes'].append({'date': '2026-12-30', 'what': 'Writing table V3 in B1U1-B1U3 (John approved the Units 4-5 version, 30 Dec 2026, and asked for it to continue). '
                     '他, 她, 哥, 姐 and 红 have no writing card in these units any more and are read only; 哥, 姐 and 红 are written later (B2U8, B2U3). '
                     '不, 个, 亚, 姓, 姨, 阿, 婆, 妹, 绿 and 数 have cards of their own now, so they leave the rows.',
                     'added': added, 'removed': removed})
save('recognise_schedule.json', r)

# ================================================================ teacher-side Unit of Work records
for n in (1, 2, 3):
    f = f'vcaa/units/b1u0{n}.json'
    v = load(f)
    v = refs(v, NEW[n])
    for e in v['exercise_map']:
        e['n'] = NEW[n].get(e['n'], e['n'])
    v['exercise_map'].sort(key=lambda e: e['n'])
    items = next(b for b in UNITS[n - 1]['blocks'] if b['type'] == 'exercises')['items']
    for i in items:                      # the new exercises get a record beside the one they are closest to
        if not any(e['n'] == i['n'] for e in v['exercise_map']):
            near = next(e for e in v['exercise_map'] if e['n'] == i['n'] + 1 or e['n'] == i['n'] - 1)
            v['exercise_map'].append(dict(near, n=i['n'], builds_on='added with writing table V3 (30 Dec 2026)'))
    v['exercise_map'].sort(key=lambda e: e['n'])
    v['level_marks'] = {'about': load('vcaa/units/b1u05.json')['level_marks']['about'], 'optional': [i['n'] for i in items if i.get('stream') == 'L'],
                        'core_sentence_frames': FRAMES[n]}
    want = PLAN[f'B1U{n}']
    v['writing_table_v3'] = {'signed': 'John, 29 Dec 2026: 签字，先做 B1U4; rolled to Units 1-3 on 30 Dec 2026',
                             'core': want['core'], 'choice': want['choice'], 'read_only': ''.join(ROWS[n]),
                             'choice_note': '选做 is decided unit by unit. Nothing in the texts, exercises, homework or test questions 1 to 4 needs it.',
                             'time_note': 'A Saturday class is 3 hours with about 2 hours of real teaching. All minutes are estimates, not yet tried in class.'}
    save(f, v)
# other units' records that point at these units' exercises
for n, path in [(k, f'vcaa/units/b1u0{k}.json') for k in range(2, 9)]:
    raw = open(os.path.join(TB, path), encoding='utf-8').read()
    for q in (1, 2, 3):
        raw = re.sub(rf'(B1U{q} items? )(\d+(?:(?:–|, | and )\d+)*)',
                     lambda g: g[1] + re.sub(r'\d+', lambda y: str(NEW[q].get(int(y[0]), int(y[0]))), g[2]), raw)
    open(os.path.join(TB, path), 'w', encoding='utf-8').write(raw)
print('patched')
