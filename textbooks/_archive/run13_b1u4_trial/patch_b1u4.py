#!/usr/bin/env python3
"""Book 1 Unit 4 on writing table V3 (signed by John, 29 Dec 2026: 签字，先做 B1U4). Field patches, written by hand.

    python3 _archive/run13_b1u4_trial/patch_b1u4.py        run once from textbooks/, on the content of main bcd0b64
"""
import json, re


def new_n(n):
    """Exercise numbers: 写谜语 comes in as 8 and 写问题 as 14, so the items after them move down."""
    return n if n < 8 else n + 1 if n < 13 else n + 2


def load(p): return json.load(open(p, encoding='utf-8'))
def save(p, d, indent=1, nl=False):
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=indent) + ('\n' if nl else ''))

D = load('content_b1.json')
U = D['bands'][0]['units'][3]
B = {b['type']: b for b in U['blocks']}
assert U['title_zh'] == '我的身体' and 'unit_test' not in B, 'already patched'

# ------------------------------------------------------------------ key sentences
cs = U['core_sentences']
cs[0] = {"zh": "这是什么？这是我的头。", "pinyin": "Zhè shì shénme? Zhè shì wǒ de tóu.",
         "en": "What is this? This is my head.",
         "pattern_note_en": "什么 asks 'what'. It stands where the answer will stand."}
new2 = {"zh": "我的手很小，爸爸的手很大。", "pinyin": "Wǒ de shǒu hěn xiǎo, bàba de shǒu hěn dà.",
        "en": "My hands are small; Dad's hands are big.",
        "pattern_note_en": "很 joins a thing to what it is like. There is no 是."}
hair = {"zh": "我的头发不长，小红的头发很长。", "pinyin": "Wǒ de tóufa bù cháng, Xiǎohóng de tóufa hěn cháng.",
        "en": "My hair is not long; Xiaohong's hair is long.",
        "pattern_note_en": "To say 'not', put 不 where 很 was."}
U['core_sentences'] = [cs[0], cs[1], new2, hair]

# ------------------------------------------------------------------ character cards
core, ext = B['characters_core'], B['extension']
old = {c['character']: c for c in core['cards'] + ext['cards']}
old['长']['compounds'] = [old['长']['compounds'][1], old['长']['compounds'][0], old['长']['compounds'][2]]
def card(ch, py, en, n, rad, kind, ezh, een, comps, ex):
    return {"character": ch, "pinyin": py, "meaning_en": en, "stroke_count": n, "radical": rad,
            "etymology": {"kind": kind, "zh": ezh, "en": een},
            "compounds": [dict(zip(("word", "pinyin", "meaning_en"), c)) for c in comps],
            "example_sentence": dict(zip(("zh", "pinyin", "en"), ex)), "status": "W"}
new = {
 '很': card('很', 'hěn', 'very', 9, '彳', 'documented',
   "“很”左边是“彳”，跟走路有关；右边的“艮”提示读音。这个字早先的意思是不听话，后来大家借它来说“很大”“很小”。",
   "The left side, 彳, is half of a crossroads; the right side, 艮 (gèn), gives a hint of the sound. Long ago the character meant 'to refuse to listen'. Later it was borrowed to say 'very'. Count the short strokes at the top left: 彳 has two, 亻 has one.",
   [("很大", "hěn dà", "big, very big"), ("很小", "hěn xiǎo", "small, very small"), ("很好", "hěn hǎo", "very good")],
   ("我的头很大，我的手很小。", "Wǒ de tóu hěn dà, wǒ de shǒu hěn xiǎo.", "My head is big and my hands are small.")),
 '什': card('什', 'shén', '(in 什么) what', 4, '亻', 'documented',
   "“什”左边是“亻”，右边是“十”，本来说的是十个人。今天最常用在“什么”里，读 shén。",
   "A person, 亻, beside the number ten, 十: it first meant a group of ten people. Today you meet it most in 什么, 'what'.",
   [("什么", "shénme", "what"), ("什么人", "shénme rén", "who, what sort of person"), ("什么颜色", "shénme yánsè", "what colour")],
   ("你叫什么？我叫明明。", "Nǐ jiào shénme? Wǒ jiào Míngming.", "What are you called? I'm called Mingming.")),
 '么': card('么', 'me', '(in 什么) what', 3, '丿', 'documented',
   "“么”以前写作“麼”，有十四画。今天只写三画：一撇，再写下面两画。",
   "么 was once written 麼, with 14 strokes. Today it has only three. It always leans on the character before it: 什么, 这么.",
   [("什么", "shénme", "what"), ("这么大", "zhème dà", "this big")],
   ("这是什么？这是我的手。", "Zhè shì shénme? Zhè shì wǒ de shǒu.", "What is this? This is my hand.")),
 '们': card('们', 'men', '(makes a word for people plural)', 5, '亻', 'documented',
   "“们”左边是“亻”，说的是人；右边是“门”，告诉你怎么读。",
   "亻 says that it is about people; 门 (a door, mén) gives the sound. Put 们 after 我 or 你 and one person becomes many.",
   [("我们", "wǒmen", "we, us"), ("你们", "nǐmen", "you (more than one)"), ("人们", "rénmen", "people")],
   ("你们好！我们叫明明和小红。", "Nǐmen hǎo! Wǒmen jiào Míngming hé Xiǎohóng.", "Hello, everyone! We are Mingming and Xiaohong.")),
 '颜': card('颜', 'yán', 'face; (in 颜色) colour', 15, '页', 'documented',
   "“颜”右边的“页”画的是一个人的头。“颜”本来说的是脸，后来“颜色”说的是红、黄、蓝。",
   "The right side, 页, draws a person's head, so 颜 is a body word too: it first meant the face. Today you meet it in 颜色, 'colour'.",
   [("颜色", "yánsè", "colour"), ("什么颜色", "shénme yánsè", "what colour")],
   ("小红的头发是什么颜色的？", "Xiǎohóng de tóufa shì shénme yánsè de?", "What colour is Xiaohong's hair?")),
 '位': card('位', 'wèi', 'place; (a polite way to count people)', 7, '亻', 'documented',
   "一个人（亻）站着（立）的地方，就是他的“位”。",
   "A person, 亻, standing, 立: the place where someone stands. It also counts people politely.",
   [("一位", "yí wèi", "one (person)"), ("下一位", "xià yí wèi", "the next person")],
   ("请一位同学来说一说。", "Qǐng yí wèi tóngxué lái shuō yi shuō.", "One student, please, to come and tell us.")),
 '只': card('只', 'zhī / zhǐ', 'counts hands, eyes and animals; only', 5, '口', 'documented',
   "数手、耳朵和小动物，用“一只、两只”，读 zhī；这个字以前写作“隻”，画的是手里有一只鸟。读 zhǐ 的时候，意思是“没有别的”。",
   "Read zhī, it counts hands, ears and small animals: it was once written 隻, a bird held in a hand. Read zhǐ, it means 'only'.",
   [("一只手", "yì zhī shǒu", "one hand"), ("只有", "zhǐyǒu", "to have only")],
   ("我有两只耳朵，只有一张嘴。", "Wǒ yǒu liǎng zhī ěrduo, zhǐyǒu yì zhāng zuǐ.", "I have two ears but only one mouth.")),
}
core['cards'] = [old['头'], old['手'], old['大'], old['小'], old['长'], new['很'], new['什'], new['么'], new['们']]
ear = old['耳']
ear['compounds'] = [c for c in ear['compounds'] if c['word'] != '耳目']
ext['cards'] = [new['颜'], old['毛'], new['位'], new['只'], ear]

# ------------------------------------------------------------------ words
voc = B['vocabulary']
voc['must_know'].append('长')

# ------------------------------------------------------------------ text
t = B['text']
P = ["你们好！我叫明明，我来说一说我的身体。你们看，这是什么？这是我的头，这是我的手。",
     "我有两只手：左手和右手。我还有两只眼睛、两只耳朵、一个鼻子和一张嘴。",
     "“目”就是眼睛，“足”就是脚。我的头很大，脚不大不小。",
     "我的头发不长，小红的头发又长又黑。她说：“你的手真大！我的手很小，我们不一样。”",
     "我天天刷牙、洗手。我用右手刷牙，也能用左手画画。你们呢？",
     "你们的手大不大？你们的头发是什么颜色的？老师说：“请一位同学来说一说。”"]
Y = ["Nǐmen hǎo! Wǒ jiào Míngming, wǒ lái shuō yi shuō wǒ de shēntǐ. Nǐmen kàn, zhè shì shénme? Zhè shì wǒ de tóu, zhè shì wǒ de shǒu.",
     t['paragraphs_pinyin'][1],
     "“Mù” jiù shì yǎnjing, “zú” jiù shì jiǎo. Wǒ de tóu hěn dà, jiǎo bú dà bù xiǎo.",
     "Wǒ de tóufa bù cháng, Xiǎohóng de tóufa yòu cháng yòu hēi. Tā shuō: “Nǐ de shǒu zhēn dà! Wǒ de shǒu hěn xiǎo, wǒmen bù yíyàng.”",
     "Wǒ tiāntiān shuāyá, xǐshǒu. Wǒ yòng yòushǒu shuāyá, yě néng yòng zuǒshǒu huà huà. Nǐmen ne?",
     "Nǐmen de shǒu dà bu dà? Nǐmen de tóufa shì shénme yánsè de? Lǎoshī shuō: “Qǐng yí wèi tóngxué lái shuō yi shuō.”"]
assert P[1] == t['paragraphs_zh'][1]
t['paragraphs_zh'], t['paragraphs_pinyin'] = P, Y

# ------------------------------------------------------------------ exercises
items = B['exercises']['items']
for i in items:
    i['n'] = new_n(i['n'])
    if 'follows' in i:
        i['follows'] = new_n(i['follows'])
I = {i['n']: i for i in items}

I[3].clear(); I[3].update({
 "n": 3, "kind": "fill_blank", "label_zh": "数笔画，写一写",
 "prompt_zh": "看字卡上的笔顺，数一数：“头、手、大、小、长、很、什、么、们”，每个字有几画？在田字格里写一写，每个字写一次。",
 "prompt_pinyin": "Kàn zìkǎ shàng de bǐshùn, shǔ yi shǔ: “tóu, shǒu, dà, xiǎo, cháng, hěn, shén, me, men”, měi gè zì yǒu jǐ huà? Zài tiánzìgé lǐ xiě yi xiě, měi gè zì xiě yí cì.",
 "prompt_en": "Look at the stroke numbers on the character cards. How many strokes does each of the nine characters have? Write each one once, in the right row.",
 "stem_zh": ["三画：＿＿ ＿＿ ＿＿", "四画：＿＿ ＿＿ ＿＿", "五画：＿＿ ＿＿", "九画：＿＿"],
 "stem_pinyin": ["Sān huà: ＿＿ ＿＿ ＿＿", "Sì huà: ＿＿ ＿＿ ＿＿", "Wǔ huà: ＿＿ ＿＿", "Jiǔ huà: ＿＿"],
 "answer": ["大", "小", "么", "手", "长", "什", "头", "们", "很"],
 "answer_note": {"zh": "同一行里，先写哪个字都可以。写的时候，一边写一边数：一、二、三……",
                 "en": "Any order within a row is right. Children count the strokes aloud as they write. Every core character of the unit is written once here, so this page shows at a glance which one needs more practice."},
 "stream": "core", "purpose": "WC", "skill": "读写", "response_ui": "blank",
 "must_write": ["头", "手", "大", "小", "长", "很", "什么", "们"]})

I[4].update({
 "prompt_zh": "填一填：头、手、大、小、长、很（每个用一次）",
 "prompt_pinyin": "Tián yi tián: tóu, shǒu, dà, xiǎo, cháng, hěn (měi gè yòng yí cì)",
 "prompt_en": "Fill each blank with 头, 手, 大, 小, 长 or 很. Use each one once. Then read the sentences aloud.",
 "stem_zh": ["我天天洗＿＿。", "小红的＿＿发又长又黑。", "我的脚不＿＿也不小。", "弟弟的手很＿＿，哥哥的手很大。",
             "妈妈的头发很＿＿，是黑色的。", "爸爸的脚＿＿大。"],
 "stem_pinyin": ["Wǒ tiāntiān xǐ ＿＿.", "Xiǎohóng de ＿＿ fa yòu cháng yòu hēi.", "Wǒ de jiǎo bù ＿＿ yě bù xiǎo.",
                 "Dìdi de shǒu hěn ＿＿, gēge de shǒu hěn dà.", "Māma de tóufa hěn ＿＿, shì hēisè de.", "Bàba de jiǎo ＿＿ dà."],
 "answer": ["手", "头", "大", "小", "长", "很"],
 "must_write": ["头", "手", "大", "小", "长", "很"]})
I[4]['answer_note'] = {"zh": "填好以后，大家读一读。",
 "en": "Read the sentences aloud once filled. The Pinyin prints the first 不 of line 3 as bù so that its tone does not give the answer away; read it bú dà."}

riddle = {
 "n": 8, "kind": "write_sentence", "label_zh": "写谜语",
 "prompt_zh": "自己写两个谜语，请同学猜一猜。第一个是样子（是什么？牙！），不用抄。",
 "prompt_pinyin": "Zìjǐ xiě liǎng gè míyǔ, qǐng tóngxué cāi yi cāi. Dì-yī gè shì yàngzi (shì shénme? Yá!), búyòng chāo.",
 "prompt_en": "Write two riddles of your own and ask a classmate to guess. Number 1 is the model (the answer is teeth); you do not need to copy it.",
 "stem_zh": ["我很小，也很白。我是什么？", "我很＿＿。我是什么？", "我很＿＿，也很＿＿。我是什么？"],
 "stem_pinyin": ["Wǒ hěn xiǎo, yě hěn bái. Wǒ shì shénme?", "Wǒ hěn ＿＿. Wǒ shì shénme?", "Wǒ hěn ＿＿, yě hěn ＿＿. Wǒ shì shénme?"],
 "model_first": True,
 "answer": ["我很小，也很白。我是什么？", "我很长。我是什么？", "我很大，也很长。我是什么？"],
 "answer_note": {"zh": "答案可以不一样。第二个说的可以是头发，第三个可以是脚。“也”看着抄。想写颜色的同学，可以写拼音。",
                 "en": "Sample answers: riddle 2 could be hair, riddle 3 feet. Children write the whole riddle, then read it to a partner, who guesses. More than one guess can be right: ask the writer. 也 is copied from the line; a colour may be written in Pinyin."},
 "stream": "core", "purpose": "WS", "skill": "读写", "response_ui": "grid",
 "must_write": ["我", "是", "什么", "很", "大", "小", "长"]}
items.insert(7, riddle)
question = {
 "n": 14, "kind": "write_sentence", "label_zh": "写问题",
 "prompt_zh": "看答案，写问题。第一个是样子，不用抄。写好了，拿这些问题去问同学。",
 "prompt_pinyin": "Kàn dá'àn, xiě wèntí. Dì-yī gè shì yàngzi, búyòng chāo. Xiě hǎo le, ná zhèxiē wèntí qù wèn tóngxué.",
 "prompt_en": "Here are the answers. What were the questions? Write them. Number 1 is the model; do not copy it. Then ask a classmate your questions.",
 "stem_zh": ["问：你有几只手？ 答：我有两只手。", "问：＿＿＿？ 答：我叫明明。", "问：＿＿＿？ 答：这是我的手。", "问：＿＿＿？ 答：我们有两只眼睛。", "问：＿＿＿？ 答：我家有四口人。"],
 "stem_pinyin": ["Wèn: Nǐ yǒu jǐ zhī shǒu? Dá: Wǒ yǒu liǎng zhī shǒu.", "Wèn: ＿＿＿? Dá: Wǒ jiào Míngming.",
                 "Wèn: ＿＿＿? Dá: Zhè shì wǒ de shǒu.", "Wèn: ＿＿＿? Dá: Wǒmen yǒu liǎng zhī yǎnjing.", "Wèn: ＿＿＿? Dá: Wǒ jiā yǒu sì kǒu rén."],
 "model_first": True,
 "answer": ["你有几只手？", "你叫什么？", "这是什么？", "你们有几只眼睛？", "你家有几口人？"],
 "answer_note": {"zh": "“这”和“只眼睛”看着答案抄。中文的问题里，“什么”“几”就站在答案的地方。",
                 "en": "这 and 只眼睛 are copied from the answers. Point out that the word order does not change: 什么 and 几 stand exactly where the answer stands (我叫明明 / 你叫什么). In English 'what' jumps to the front."},
 "stream": "core", "purpose": "WS", "skill": "读写", "response_ui": "grid",
 "must_write": ["你", "们", "叫", "是", "有", "几", "什么", "家", "口", "人"]}
items.insert(13, question)
I = {i['n']: i for i in items}

I[9].update({
 "prompt_zh": "数一数，从这三个字里选一个抄一抄：张、只、个。",
 "prompt_pinyin": "Shǔ yi shǔ, cóng zhè sān gè zì lǐ xuǎn yí gè chāo yi chāo: zhāng, zhī, gè.",
 "prompt_en": "Count the body parts in the picture. Choose 张, 只 or 个 for each one and copy it into the box.",
 "must_write": []})

I[12]['must_write'] = ["手"]
I[15]['must_write'] = ["手", "大", "小", "长"]

tf = I[17]
tf['stem_zh'].append("小狗的身上没有毛。"); tf['stem_pinyin'].append("Xiǎogǒu de shēnshang méiyǒu máo.")
tf['answer'].append("不对")
tf['answer_note']['zh'] = tf['answer_note']['zh'].rstrip() + "第六句：小狗的身上有毛。"
tf['answer_note']['en'] = tf['answer_note']['en'].replace(" Children enjoy", " Sentence 6: 小狗的身上有毛. Children enjoy")

w = I[19]
w.update({
 "prompt_zh": "第一句是样子，不用抄。想一想第十八题，写第二、第三句；再想一想家里人，写第四句。第三句可以用“一样大”“一样长”。",
 "prompt_pinyin": "Dì-yī jù shì yàngzi, búyòng chāo. Xiǎng yi xiǎng dì-shíbā tí, xiě dì-èr, dì-sān jù; zài xiǎng yi xiǎng jiā lǐ rén, xiě dì-sì jù. Dì-sān jù kěyǐ yòng “yíyàng dà” “yíyàng cháng”.",
 "prompt_en": "Sentence 1 is the model; do not copy it. Write sentences 2 and 3 about you and your partner from item 18. Write sentence 4 about you and someone at home. For sentence 3 you can use 一样大 (the same size) or 一样长 (the same length).",
 "stem_zh": ["我的手大，你的手小。", "我的＿＿＿，你的＿＿＿。", "我们的＿＿一样＿＿。", "＿＿的手很＿＿，我的手很＿＿。"],
 "stem_pinyin": ["Wǒ de shǒu dà, nǐ de shǒu xiǎo.", "Wǒ de ＿＿＿, nǐ de ＿＿＿.", "Wǒmen de ＿＿ yíyàng ＿＿.", "＿＿ de shǒu hěn ＿＿, wǒ de shǒu hěn ＿＿."],
 "model_first": True,
 "answer": ["我的手大，你的手小。", "我的头大，你的头小。", "我们的手一样大。", "爸爸的手很大，我的手很小。"],
 "answer_note": {"zh": "答案可以不一样。第二、第三句要和第十八题比的一样。要是两个人没有一样的地方，第三句可以写“我们的手不一样大。”写头发、脚的同学，“发”“脚”可以看着抄。",
                 "en": "Sample answers. Sentences 2 and 3 must match what the partners found in item 18. If nothing is the same, sentence 3 can be 我们的手不一样大. A child who writes about 头发 or 脚 copies 发 or 脚 from item 18. Sentence 4 works with 妈妈, 老师 or anyone else."},
 "must_write": ["我", "你", "的", "们", "头", "手", "大", "小", "长", "很"]})

d = I[21]
d['questions_zh'].insert(0, "他叫什么？"); d['questions_pinyin'].insert(0, "Tā jiào shénme?")
d['answer'].insert(0, "他叫大头。")
d['answer_note']['en'] = d['answer_note']['en'].replace("item 23's", "item 25's")
d['must_write'] = ["叫", "大", "头", "三", "一", "很", "长"]

I[22]['answer_note']['en'] = I[22]['answer_note']['en'].replace('Items 21 to 23', 'Items 23 to 25')

I[23].update({
 "prompt_zh": "画一个小怪物，先不要给同学看。自己写上“头”和“手”，别的看着抄。",
 "prompt_pinyin": "Huà yí gè xiǎo guàiwu, xiān búyào gěi tóngxué kàn. Zìjǐ xiě shàng “tóu” hé “shǒu”, biéde kànzhe chāo.",
 "prompt_en": "Draw a secret creature: any number of heads, eyes, ears and hands. Do not show your partner! Label its parts. Write 头 and 手 on your own; copy the others from the box.",
 "must_write": ["头", "手"]})
I[23]['answer_note'] = {"zh": "小怪物用“他”或“她”。第二十四题、第二十五题要用这张画。",
 "en": "The creature is a funny person: describe it with 他 or 她 (它 comes in Unit 5). Items 24 and 25 use the drawing."}

I[24].update({
 "label_zh": "小怪物说",
 "prompt_zh": "第二十三题画的小怪物会说话！第一个是大头说的，是样子，不用抄。你的小怪物说什么？补全，再写一遍。",
 "prompt_pinyin": "Dì-èrshísān tí huà de xiǎo guàiwu huì shuōhuà! Dì-yī gè shì Dàtóu shuō de, shì yàngzi, búyòng chāo. Nǐ de xiǎo guàiwu shuō shénme? Bǔquán, zài xiě yí biàn.",
 "prompt_en": "The creature you drew in item 23 can talk! Number 1 is what Datou says; it is the model, so do not copy it. What does your creature say? Complete each line, then write it out.",
 "stem_zh": ["你们好！我叫大头。我有一个头、四只手。我的头很大。", "你们好！我叫＿＿。", "我有＿个头、＿只手。", "我的＿＿很＿＿，我的＿＿不＿＿。"],
 "stem_pinyin": ["Nǐmen hǎo! Wǒ jiào Dàtóu. Wǒ yǒu yí gè tóu, sì zhī shǒu. Wǒ de tóu hěn dà.", "Nǐmen hǎo! Wǒ jiào ＿＿.",
                 "Wǒ yǒu ＿ gè tóu, ＿ zhī shǒu.", "Wǒ de ＿＿ hěn ＿＿, wǒ de ＿＿ bù ＿＿."],
 "model_first": True,
 "answer": ["你们好！我叫大头。我有一个头、四只手。我的头很大。", "你们好！我叫大手。", "我有三个头、六只手。", "我的手很大，我的头不大。"],
 "answer_note": {"zh": "答案可以不一样，要和第二十三题的画一样。“个、只、不”看着抄。名字可以用“大、小、长、头、手”自己起。",
                 "en": "Sample answers; what is written must match the drawing in item 23. 个, 只 and 不 are copied from the line. Children can make a name from the unit's characters: 大手, 小头, 长手."},
 "must_write": ["你们", "好", "我", "叫", "有", "的", "头", "手", "很", "大", "小", "长"]})

I[25].update({
 "prompt_zh": "背对背：看着第二十四题，说一说你的小怪物，同学听了，把小怪物画出来。",
 "prompt_pinyin": "Bèi duì bèi: kànzhe dì-èrshísì tí, shuō yi shuō nǐ de xiǎo guàiwu, tóngxué tīng le, bǎ xiǎo guàiwu huà chūlai.",
 "prompt_en": "Describe and draw. Sit back to back. Look at item 24 and describe your creature in four or five sentences; your partner draws it and may ask 几只？ or 什么颜色？ once. Compare drawings, then swap."})
assert I[19]['follows'] == 18 and I[24]['follows'] == 23 and I[25]['follows'] == 24

# ------------------------------------------------------------------ I can
B['i_can']['statements'].append({
 "zh": "我会自己写“我的手很小”，还会写“你叫什么？”",
 "en": "On my own I can write 我的手很小 and 你叫什么？",
 "pinyin": "Wǒ huì zìjǐ xiě “wǒ de shǒu hěn xiǎo”, hái huì xiě “nǐ jiào shénme?”"})

# ------------------------------------------------------------------ one homework sheet
rw = next(x for x in B['take_home']['tracks'] if x['stream'] == 'read_write')
rw['days'] = [
 {"day": 1, "task_zh": "在本子上写头、手、大、小、长，每个字写六遍。",
  "task_en": "In your exercise book write 头, 手, 大, 小 and 长, six times each.",
  "task_pinyin": "Zài běnzi shàng xiě tóu, shǒu, dà, xiǎo, cháng, měi gè zì xiě liù biàn.",
  "purpose": "HC", "must_write": ["头", "手", "大", "小", "长"],
  "choice": {"zh": "想做选做？这五个字只写三遍，再写耳、毛、位，每个写三遍。",
             "en": "Taking 选做? Write these five only three times each, then 耳, 毛 and 位 three times each. It is about the same amount of writing.",
             "pinyin": "Xiǎng zuò xuǎnzuò? Zhè wǔ gè zì zhǐ xiě sān biàn, zài xiě ěr, máo, wèi, měi gè xiě sān biàn."}},
 {"day": 2, "task_zh": "写很、什、么、们，每个字写六遍。",
  "task_en": "Write 很, 什, 么 and 们, six times each.",
  "task_pinyin": "Xiě hěn, shén, me, men, měi gè zì xiě liù biàn.",
  "purpose": "HC", "follows": 1, "must_write": ["很", "什么", "们"],
  "choice": {"zh": "想做选做？这四个字只写三遍，再写颜、只，每个写三遍。",
             "en": "Taking 选做? Write these four only three times each, then 颜 and 只 three times each.",
             "pinyin": "Xiǎng zuò xuǎnzuò? Zhè sì gè zì zhǐ xiě sān biàn, zài xiě yán, zhī, měi gè xiě sān biàn."}},
 {"day": 3, "task_zh": "读课文，圈出“什么、我们、你们、很”，再把有这些词的句子读一遍。",
  "task_en": "Read the text and circle 什么, 我们, 你们 and 很. Then read aloud each sentence that has one of them.",
  "task_pinyin": "Dú kèwén, quān chū “shénme, wǒmen, nǐmen, hěn”, zài bǎ yǒu zhèxiē cí de jùzi dú yí biàn.",
  "purpose": "HF"},
 {"day": 4, "task_zh": "不看书，写两句话，说一说你自己的头和手。每一句都用“很”。",
  "task_en": "Without looking at the book, write two sentences about your own head and hands. Use 很 in both.",
  "task_pinyin": "Bú kàn shū, xiě liǎng jù huà, shuō yi shuō nǐ zìjǐ de tóu hé shǒu. Měi yí jù dōu yòng “hěn”.",
  "purpose": "HW", "must_write": ["我", "的", "头", "手", "很", "大", "小"], "answer": ["我的头很大。", "我的手很小。"]},
 {"day": 5, "task_zh": "把家里的一个人画出来，写三句话：头、手、头发是什么样的？“发”可以看着书抄，不会写的字可以写拼音。",
  "task_en": "Draw someone at home and write three sentences under the picture: what are their head, hands and hair like? Copy 发 from the book, and use Pinyin for any character you cannot write yet.",
  "task_pinyin": "Bǎ jiā lǐ de yí gè rén huà chūlai, xiě sān jù huà: tóu, shǒu, tóufa shì shénmeyàng de? “Fà” kěyǐ kànzhe shū chāo, bú huì xiě de zì kěyǐ xiě pīnyīn.",
  "purpose": "HT", "must_write": ["的", "头", "手", "很", "大", "小", "长"], "pinyin_ok": True,
  "answer": ["妈妈的头不大。", "妈妈的手很小。", "妈妈的头发很长。"]}]

# ------------------------------------------------------------------ optional writing after the reading
wt = ext['writing_task']
wt['choice'] = True
wt['scaffold_zh'] = ["小明长大了。", "他的手很＿＿，脚也很＿＿。", "他的头发很＿＿，是＿＿颜色的。", "他说：“哥哥，＿＿＿＿！”"]

# ------------------------------------------------------------------ the unit test
U['blocks'].append({
 "type": "unit_test", "title_zh": "小测", "title_en": "Unit Test",
 "note": {"zh": "第一题到第四题，每个同学都做。先做第一、第二题，再看下一页。第五题选做：想做就做，不做也没关系。",
          "en": "Everyone does questions 1 to 4. Finish questions 1 and 2 before you turn the page. Question 5 is 选做: do it only if you want to. It is fine to leave it out.",
          "pinyin": "Dì-yī tí dào dì-sì tí, měi gè tóngxué dōu zuò. Xiān zuò dì-yī, dì-èr tí, zài kàn xià yí yè. Dì-wǔ tí xuǎnzuò: xiǎng zuò jiù zuò, bú zuò yě méi guānxi."},
 "parts": [
  {"n": 1, "kind": "pinyin_write", "skill": "读写",
   "prompt_zh": "看拼音，写汉字。", "prompt_pinyin": "Kàn pīnyīn, xiě Hànzì.", "prompt_en": "Read the Pinyin and write the characters.",
   "words": [{"answer": "大头", "answer_pinyin": "dàtóu", "en": "big head"}, {"answer": "小手", "answer_pinyin": "xiǎo shǒu", "en": "small hands"},
             {"answer": "很长", "answer_pinyin": "hěn cháng", "en": "very long"}, {"answer": "什么", "answer_pinyin": "shénme", "en": "what"},
             {"answer": "我们", "answer_pinyin": "wǒmen", "en": "we, us"}],
   "must_write": ["大", "头", "小", "手", "很", "长", "什么", "我们"]},
  {"n": 2, "kind": "write_sentences", "skill": "读写",
   "prompt_zh": "自己写四句话。", "prompt_pinyin": "Zìjǐ xiě sì jù huà.", "prompt_en": "Write four sentences on your own, in characters.",
   "cues": [{"zh": "你的头是什么样的？用“很”。", "pinyin": "Nǐ de tóu shì shénmeyàng de? Yòng “hěn”.", "en": "What is your head like? Use hěn."},
            {"zh": "你的手是什么样的？用“很”。", "pinyin": "Nǐ de shǒu shì shénmeyàng de? Yòng “hěn”.", "en": "What are your hands like? Use hěn."},
            {"zh": "问新同学叫什么名字，怎么问？", "pinyin": "Wèn xīn tóngxué jiào shénme míngzi, zěnme wèn?", "en": "You want to know a new classmate's name. What do you ask?"},
            {"zh": "跟全班同学问好，怎么说？", "pinyin": "Gēn quánbān tóngxué wènhǎo, zěnme shuō?", "en": "Say hello to the whole class. What do you say?"}],
   "answer": ["我的头很大。", "我的手很小。", "你叫什么？", "你们好！"],
   "must_write": ["我", "的", "头", "手", "很", "大", "小", "你们", "好", "叫", "什么"]},
  {"n": 3, "new_page": True, "kind": "listen_circle", "skill": "听说",
   "prompt_zh": "听老师说，圈一圈。", "prompt_pinyin": "Tīng lǎoshī shuō, quān yi quān.", "prompt_en": "Listen to your teacher and circle what you hear.",
   "rows": [["大手", "小手", "左手"], ["很大", "很小", "很长"], ["我们", "你们", "他们"], ["眼睛", "耳朵", "鼻子"], ["头发", "头", "嘴"]],
   "script_zh": ["小手", "很长", "你们", "耳朵", "头发"], "answer": ["小手", "很长", "你们", "耳朵", "头发"]},
  {"n": 4, "kind": "read_match", "skill": "读写",
   "prompt_zh": "读一读，连一连。", "prompt_pinyin": "Dú yi dú, lián yi lián.", "prompt_en": "Read each sentence and match it to its meaning.",
   "pairs": [{"left": "这是什么？", "right": "What is this?"}, {"left": "我的头发很长。", "right": "My hair is long."},
             {"left": "你的眼睛真大！", "right": "Your eyes are really big!"}, {"left": "我天天洗手。", "right": "I wash my hands every day."},
             {"left": "他的脚不大也不小。", "right": "His feet are not big and not small."}, {"left": "我们有两只手。", "right": "We have two hands."}],
   "order": [3, 5, 0, 4, 2, 1], "answer": "as listed"},
  {"n": 5, "kind": "choice_write", "skill": "读写", "choice": True,
   "prompt_zh": "用“颜、毛、位、只、耳”里的一个字写一句话，写在下面。",
   "prompt_pinyin": "Yòng “yán, máo, wèi, zhī, ěr” lǐ de yí gè zì xiě yí jù huà, xiě zài xiàmiàn.",
   "prompt_en": "Choose one of 颜, 毛, 位, 只 and 耳 and write a sentence with it, in the space below. Use Pinyin for any other character you need.",
   "answer": ["我有两只手。", "你的头发是什么颜色的？"]}]})
# (kept in this order: these lines correct the ones above)
# ------------------------------------------------------------------ after two fresh readers did the unit (29 Dec 2026)
B['recite']['follow_along'][1]['zh'] = "说一说：这首儿歌里，说身体的词有几个？"
I[2].update({
 "prompt_zh": "这些字以前是图画。看一看图片，再把字和意思连起来。",
 "prompt_pinyin": "Zhèxiē zì yǐqián shì túhuà. Kàn yi kàn túpiàn, zài bǎ zì hé yìsi lián qǐlai.",
 "prompt_en": "These characters began as pictures. Look at the pictures, then match each character to its meaning. The meanings are in the same order as the pictures."})
for n, zh, py, en in ((5, "选一选，写字母：“目”就是什么？", "Xuǎn yi xuǎn, xiě zìmǔ: “Mù” jiù shì shénme?", "Choose the everyday word for each single character. Write its letter."),
                      (7, "读一读，猜一猜：是什么？写字母。", "Dú yi dú, cāi yi cāi: shì shénme? Xiě zìmǔ.", "Read each riddle, choose the body word that solves it and write its letter. Then point to it on yourself.")):
    it = I[n]; L = "ABCDE"; m = {o: f"{L[k]} {o}" for k, o in enumerate(it['options'])}
    it['options_pinyin'] = [f"{L[k]} {p}" for k, p in enumerate(it['options_pinyin'])]
    it['options'] = [m[o] for o in it['options']]; it['answer'] = [m[a] for a in it['answer']]
    it['prompt_zh'], it['prompt_pinyin'], it['prompt_en'] = zh, py, en
WHOLE = ("把整句写在格子里", "bǎ zhěng jù xiě zài gézi lǐ")
I[8].update({
 "prompt_zh": "自己写两个谜语，答案是身体上的。把整句写在格子里，再请同学猜一猜。第一个是例子（答案是牙），不用抄。",
 "prompt_pinyin": "Zìjǐ xiě liǎng gè míyǔ, dá'àn shì shēntǐ shàng de. Bǎ zhěng jù xiě zài gézi lǐ, zài qǐng tóngxué cāi yi cāi. Dì-yī gè shì lìzi (dá'àn shì yá), búyòng chāo.",
 "prompt_en": "Write two riddles of your own. The answer must be a part of the body. Write the whole riddle in the boxes, then ask a classmate to guess. Number 1 is the example (the answer is teeth); do not copy it."})
I[10]['prompt_zh'] = I[10]['prompt_zh'].rstrip("。") + "。有一个字用两次。"
I[10]['prompt_pinyin'] = I[10]['prompt_pinyin'].rstrip(".") + ". Yǒu yí gè zì yòng liǎng cì."
I[10]['prompt_en'] = I[10]['prompt_en'].replace("Choose 大, 小 or 长.", "Choose 大, 小 or 长 and write it. You will use one of them twice.")
I[10]['must_write'] = ["大", "小", "长"]
I[11].update({
 "prompt_zh": "左手还是右手？问四个同学，把这张表填好，再数一数。",
 "prompt_pinyin": "Zuǒshǒu háishi yòushǒu? Wèn sì gè tóngxué, bǎ zhè zhāng biǎo tián hǎo, zài shǔ yi shǔ.",
 "prompt_en": "Which hand do you write with? Ask four classmates. Make one tally mark in the table for each of them, then count and write the number at the bottom."})
I[12].update({
 "prompt_zh": "画你不写字的那只手，在手心画一颗红色的心，再把句子补完整。“左、右”可以看着抄。",
 "prompt_pinyin": "Huà nǐ bù xiě zì de nà zhī shǒu, zài shǒuxīn huà yì kē hóngsè de xīn, zài bǎ jùzi bǔ wánzhěng. “Zuǒ, yòu” kěyǐ kànzhe chāo.",
 "prompt_en": "Draw the hand you do not write with. Draw a red heart in the palm. Is it your left hand or your right hand? Finish the sentence with 左手 or 右手: copy 左 or 右 from the box and write 手 yourself."})
I[13].update({
 "prompt_zh": "听一听，选一选：老师说的是谁？一共三个人。（小明是明明的弟弟。）",
 "prompt_pinyin": "Tīng yi tīng, xuǎn yi xuǎn: lǎoshī shuō de shì shéi? Yígòng sān gè rén. (Xiǎomíng shì Míngming de dìdi.)",
 "prompt_en": "Your teacher describes three people, one after another. Listen and tick who it is each time. Xiaoming is Mingming's little brother.",
 "questions_zh": ["第一个人是谁？", "第二个人是谁？", "第三个人是谁？"],
 "questions_pinyin": ["Dì-yī gè rén shì shéi?", "Dì-èr gè rén shì shéi?", "Dì-sān gè rén shì shéi?"],
 "tick_each": True})
I[14].update({
 "prompt_zh": "看答案，写问题，把整句写在格子里。第一个是例子，不用抄。写好了，拿这些问题去问同学。",
 "prompt_pinyin": "Kàn dá'àn, xiě wèntí, bǎ zhěng jù xiě zài gézi lǐ. Dì-yī gè shì lìzi, búyòng chāo. Xiě hǎo le, ná zhèxiē wèntí qù wèn tóngxué.",
 "prompt_en": "Here are the answers. What were the questions? Write each whole question in the boxes. Number 1 is the example; do not copy it. Then ask a classmate your questions."})
I[14]['answer_note']['en'] += " For number 3, 这是谁的手？ is right too."
I[15]['must_write'] = ["头", "手", "大", "小", "长", "很", "有"]
I[21]['must_write'] = ["叫", "大", "头", "有", "三", "一", "很", "长"]
I[16]['prompt_en'] = "Your teacher reads three lines. Act each one, point to its picture, then say in English what the Chinese means."
I[19].update({
 "prompt_zh": "第一句是例子，不用抄。想一想第十八题，写第二、第三句；再想一想家里人，写第四句。把整句写在格子里。第三句可以用“一样大”“一样长”。“头发、脚”可以看着抄。",
 "prompt_pinyin": "Dì-yī jù shì lìzi, búyòng chāo. Xiǎng yi xiǎng dì-shíbā tí, xiě dì-èr, dì-sān jù; zài xiǎng yi xiǎng jiā lǐ rén, xiě dì-sì jù. Bǎ zhěng jù xiě zài gézi lǐ. Dì-sān jù kěyǐ yòng “yíyàng dà” “yíyàng cháng”. “Tóufa, jiǎo” kěyǐ kànzhe chāo.",
 "prompt_en": "Sentence 1 is the example; do not copy it. Write sentences 2 and 3 about you and your partner from item 18, and sentence 4 about you and someone at home. Write each whole sentence in the boxes. For sentence 3 you can use 一样大 (the same size) or 一样长 (the same length). You may copy 头发 (hair) and 脚 (feet)."})
I[19]['answer'][1] = "我的头发长，你的头发不长。"
I[23].update({
 "prompt_zh": "画一个有颜色的小怪物，先别给同学看。自己写上“头”和“手”，别的看着抄。",
 "prompt_pinyin": "Huà yí gè yǒu yánsè de xiǎo guàiwu, xiān bié gěi tóngxué kàn. Zìjǐ xiě shàng “tóu” hé “shǒu”, biéde kànzhe chāo.",
 "prompt_en": "Draw a secret creature: any number of heads, eyes, ears and hands. Colour it in, and do not show your partner yet! Label its parts. Write 头 and 手 on your own; copy the others from the box.",
 "stem_zh": ["眼睛　耳朵　嘴　头发"], "stem_pinyin": ["yǎnjing　ěrduo　zuǐ　tóufa"]})
I[24].update({
 "prompt_zh": "第二十三题画的小怪物会说话！第一个是大头说的，是例子，不用抄。你的小怪物说什么？把整句写在格子里。",
 "prompt_pinyin": "Dì-èrshísān tí huà de xiǎo guàiwu huì shuōhuà! Dì-yī gè shì Dàtóu shuō de, shì lìzi, búyòng chāo. Nǐ de xiǎo guàiwu shuō shénme? Bǎ zhěng jù xiě zài gézi lǐ.",
 "prompt_en": "The creature you drew in item 23 can talk! Number 1 is what Datou says; it is the example, so do not copy it. What does your creature say? Write each whole sentence in the boxes. For 'two' use 两, as Datou does."})
I[24]['stem_zh'][0] = I[24]['answer'][0] = "你们好！我叫大头。我有一个头、两只耳朵。我的头很大。"
I[24]['stem_pinyin'][0] = "Nǐmen hǎo! Wǒ jiào Dàtóu. Wǒ yǒu yí gè tóu, liǎng zhī ěrduo. Wǒ de tóu hěn dà."
I[24]['answer_note']['zh'] = I[24]['answer_note']['zh'].replace("“个、只、不”", "“个、只、不、两”")
I[24]['answer_note']['en'] = I[24]['answer_note']['en'].replace("个, 只 and 不 are copied from the line.", "个, 只, 不 and 两 are copied from the lines.")
I[25]["follows"] = 23
I[25].update({
 "prompt_zh": "背对背：看着第二十三题的画，说一说你的小怪物。同学听了，画在本子上。",
 "prompt_pinyin": "Bèi duì bèi: kànzhe dì-èrshísān tí de huà, shuō yi shuō nǐ de xiǎo guàiwu. Tóngxué tīng le, huà zài běnzi shàng.",
 "prompt_en": "Describe and draw. Sit back to back. Look at your drawing in item 23 (your sentences in item 24 can help) and describe your creature in four or five sentences. Your partner draws it in an exercise book and may ask 几只？ or 什么颜色？ once. Compare the two drawings, then swap."})
B['speaking']['prompt'] = {"zh": "读一读，再说一说你自己的小怪物。", "pinyin": "Dú yi dú, zài shuō yi shuō nǐ zìjǐ de xiǎo guàiwu.",
                           "en": "Read it aloud. Then talk about your own monster in the same way."}
voc['must_know'].append('右手')
ls = next(x for x in B['take_home']['tracks'] if x['stream'] == 'listen_speak')
ls['days'][1].update({
 "task_zh": "说三句话，说一说你自己：“我有两只眼睛。”“我的头发＿＿。”“我的手＿＿。”",
 "task_pinyin": "Shuō sān jù huà, shuō yi shuō nǐ zìjǐ: “Wǒ yǒu liǎng zhī yǎnjing.” “Wǒ de tóufa ＿＿.” “Wǒ de shǒu ＿＿.”",
 "task_en": "Say three sentences about yourself. For your hair use 很长 or 不长, for your hands 很大, 很小 or 不大不小."})
OLDQ = "想做选做？"
for d_ in rw['days'][:2]:
    c = d_['choice']; assert c['zh'].startswith(OLDQ)
    c['zh'] = "想多写几个字？" + c['zh'][len(OLDQ):]
    c['pinyin'] = c['pinyin'].replace("Xiǎng zuò xuǎnzuò?", "Xiǎng duō xiě jǐ gè zì?")
    c['en'] = c['en'].replace("Taking 选做? Write", "Your choice: write the extra characters too? Then write")
rw['days'][3].update({
 "task_zh": "不看书，写两句话，写一写你自己的头和手。每一句都用“很”。",
 "task_pinyin": "Bú kàn shū, xiě liǎng jù huà, xiě yi xiě nǐ zìjǐ de tóu hé shǒu. Měi yí jù dōu yòng “hěn”.",
 "task_en": "Close the book and write two sentences about your own head and hands. Use hěn in both."})
rw['days'][4].update({
 "task_zh": "把家里的一个人画出来，写三句话：头、手、头发是什么样的？“头发”可以看着书抄，不会写的字可以写拼音。",
 "task_pinyin": "Bǎ jiā lǐ de yí gè rén huà chūlai, xiě sān jù huà: tóu, shǒu, tóufa shì shénmeyàng de? “Tóufa” kěyǐ kànzhe shū chāo, bú huì xiě de zì kěyǐ xiě pīnyīn.",
 "task_en": "Draw someone at home and write three sentences under the picture: what are their head, hands and hair like? Copy 头发 from the book, and use Pinyin for any character you cannot write yet."})
wt['zh'] = wt['zh'].replace("他是什么样子？", "他是什么样子的？"); assert "样子的" in wt['zh'], wt['zh']
wt['scaffold_zh'][2] = "他的头发很＿＿，是＿＿色的。"
T = U['blocks'][-1]; assert T['type'] == 'unit_test'
T['note'] = {"zh": "第一题到第四题，每个同学都做。做第一、第二题的时候，不看左边那一页；做好了，再看下一页。第五题选做：想做就做，不做也没关系。",
 "pinyin": "Dì-yī tí dào dì-sì tí, měi gè tóngxué dōu zuò. Zuò dì-yī, dì-èr tí de shíhou, bú kàn zuǒbian nà yí yè; zuò hǎo le, zài kàn xià yí yè. Dì-wǔ tí xuǎnzuò: xiǎng zuò jiù zuò, bú zuò yě méi guānxi.",
 "en": "Everyone does questions 1 to 4. Cover the page on the left while you do questions 1 and 2, then turn over. Question 5 is your choice (选做): do it only if you want to. It is fine to leave it out."}
lc = next(p for p in T['parts'] if p['kind'] == 'listen_circle')
lc['rows'][3] = ["眼睛", "耳朵", "右手"]; lc['rows'][4] = ["牙", "脚", "嘴"]
lc['script_zh'][4] = lc['answer'][4] = "脚"
cards_ = {c['character']: c for c in core['cards'] + ext['cards']}
cards_['长']['radical'] = '长'
cards_['们']['example_sentence'].update({"zh": "你们好！我们是明明和小红。", "pinyin": "Nǐmen hǎo! Wǒmen shì Míngming hé Xiǎohóng."})
I[12]['stem_zh'][1] = I[12]['stem_zh'][1].replace("＿＿", "＿＿＿＿"); I[12]['stem_pinyin'][1] = I[12]['stem_pinyin'][1].replace("＿＿", "＿＿＿＿")
for pr in I[2]['pairs']:
    pr['right'] = pr['right'].replace("a person standing side-on", "a person seen from the side")
assert any(pr['right'] == "a person seen from the side" for pr in I[2]['pairs'])
st3 = B['activity']['steps'][2]; assert st3['zh'] == "老师听一句，画一笔。"
st3['zh'] = "老师听一句，就画出来。"
cards_['头']['etymology'].update({
 "zh": "“头”从前写作“頭”，里面的“頁”画的是一个人，头画得特别大。今天的“头”比较好写：上面两点，下面像一个“大”。",
 "en": "头 was once written 頭. The 頁 inside it draws a person with an outsized head. Today's short form is quicker to write: two dots above something like a 大."})
cards_['毛']['etymology'].update({
 "zh": "“毛”像一根末端弯曲的毛发。小猫、小狗身上长满毛；人头上长的，叫“头发”。",
 "en": "毛 draws a single hair curving over at the tip. Cats and dogs are covered in 毛; what grows on your head is called 头发."})
save('content_b1.json', D)

# ------------------------------------------------------------------ pictures: anchors follow the item numbers
m = load('design/book1/illustrations/manifest.json')
for e in m['images']:
    if e['unit'] == 4 and e['block'] == 'exercises':
        e['anchor'] = re.sub(r'item (\d+)', lambda x: f'item {new_n(int(x[1]))}', e['anchor'])
save('design/book1/illustrations/manifest.json', m)

# ------------------------------------------------------------------ progression, schedule, support, radical names
prog = load('character_progression_v2.json')
ch = prog['characters']
have = {c['character']: c for c in ch}
b1u4 = [c for c in ch if (c['band'], c['unit']) == (1, 4)]
at = ch.index(b1u4[0])
hen = have['很']; assert (hen['band'], hen['unit']) == (2, 8)
ch[:] = [c for c in ch if c not in b1u4 and c is not hen]
rows = [dict(character=c['character'], pinyin=c['pinyin'], band=1, unit=4, tier=tier)
        for tier, cs_ in (('core', core['cards']), ('ext', ext['cards'])) for c in cs_]
for r in rows:
    if r['character'] in have: r['pinyin'] = have[r['character']]['pinyin']
ch[at:at] = rows
prog['writing_table_v3'] = {"signed": "John, 29 Dec 2026: 签字，先做 B1U4", "table": "writing_plan_v3.json",
    "units": {"B1U4": {"core": 9, "ext": 5}},
    "note": "Units listed here follow the signed writing table V3; every other unit still follows the table of December 13. A unit is added when it is rebuilt."}
save('character_progression_v2.json', prog, 2)

raw = open('recognise_schedule.json', encoding='utf-8').read()
r = json.loads(raw)
u4 = r['units']['B1U4']
u4[:] = [x for x in u4 if x['character'] != '位'] + [{"character": c, "pinyin": p, "place": "kept"} for c, p in (('目', 'mù'), ('足', 'zú'), ('牙', 'yá'))]
r['changes'].append({"date": "2026-12-29", "what": "Writing table V3, signed by John (签字，先做 B1U4). In B1U4 目, 足 and 牙 have no writing card any more and are read only; 位 has a 选做 card in the same unit, so it leaves the row. 很 is written in B1U4 instead of B2U8, so it needs no late outcome.",
                     "added": {"B1U4": "目足牙"}, "removed": {"B1U4": "位"}})
r['late_outcomes'] = [x for x in r['late_outcomes'] if x['character'] != '很']
r['write_cards_later_in_book'] = [x for x in r['write_cards_later_in_book'] if x['character'] != '很']
save('recognise_schedule.json', r, 1, raw.endswith('\n'))

raw = open('radical_names.json', encoding='utf-8').read()
raw = raw.replace('"合": {"zh": "口字底", "pinyin": "kǒuzìdǐ"}', '"合": {"zh": "口字底", "pinyin": "kǒuzìdǐ"}, "只": {"zh": "口字头", "pinyin": "kǒuzìtóu"}')
k = '  "牙": {"zh": "牙字部", "pinyin": "yázìbù", "en": "tooth"},\n'
assert raw.count(k) == 1          # 长 is a radical of its own in the national table (GF 0011-2009), not 丿
raw = raw.replace(k, k + '  "长": {"zh": "长字部", "pinyin": "chángzìbù", "en": "long"},\n')
assert '口字头' in raw; json.loads(raw)
open('radical_names.json', 'w', encoding='utf-8').write(raw)

raw = open('support_approved.json', encoding='utf-8').read()
a = json.loads(raw)
a['books']['1']['测'] = "title of the unit test (小测), which every unit rebuilt to writing table V3 has"
a['books']['1']['页'] = "the radical of 颜, named on its card in Unit 4"
save('support_approved.json', a, 1, raw.endswith('\n'))

# ------------------------------------------------------------------ teacher-side Unit of Work records
def refs(txt, lead):
    """Renumber '<lead> item 12', '<lead> items 8 and 9', '<lead> items 21–22'."""
    return re.sub('(' + lead + r' items? )(\d+(?:(?:–|, | and )\d+)*)',
                  lambda m: m[1] + re.sub(r'\d+', lambda x: str(new_n(int(x[0]))), m[2]), txt)

for k in range(5, 9):
    f = f'vcaa/units/b1u0{k}.json'
    raw = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(refs(raw, 'B1U4'))
f = 'vcaa/units/b1u04.json'
raw = open(f, encoding='utf-8').read()
v = json.loads(refs(raw, 'this unit'))
for e in v['exercise_map']:
    e['n'] = new_n(e['n'])
v['exercise_map'][2]['builds_on'] = "the character cards of this unit (stroke numbers); B1U3 item 1 (counting)"
v['exercise_map'][2]['elaborations'] = ["VC2LC2U04/e2"]
v['exercise_map'][3]['builds_on'] = "this unit item 3 (the characters written once each, now used in sentences)"
v['exercise_map'].insert(7, {"n": 8, "step": 22, "codes": ["VC2LC2C05", "VC2LC2C04"], "elaborations": [],
    "builds_on": "this unit item 7 (riddles read; now riddles written with 很, 什么 and the unit's adjectives)"})
v['exercise_map'].insert(13, {"n": 14, "step": 23, "codes": ["VC2LC2U04", "VC2LC2C05"], "elaborations": ["VC2LC2U04/e3"],
    "builds_on": "B1U1 (你叫什么？ said and read); B1U2 (几 asked aloud); now the questions are written"})
for st in v['exercise_path']:
    if st['step'] == 11:
        st['what_students_do'] = "Count the strokes of the nine core characters on the cards and write each one once in the row for its number of strokes."
        st['suggested_kind'], st['builds_on'] = 'fill_blank', 'the character cards of this unit'
    if st['step'] == 12:
        st['what_students_do'] = "Put 头, 手, 大, 小, 长 and 很 into the sentences they belong to."
        st['builds_on'] = "this unit item 3 (the characters written once each, now used in sentences)"
v['exercise_path'] += [
 {"step": 22, "stage": "guided use", "what_students_do": "Write two riddles of their own (我很……，也很……。我是什么？) and ask a classmate to guess.", "suggested_kind": "write_sentence",
  "purpose": "WS", "skill": "读写", "codes": ["VC2LC2C05", "VC2LC2C04"], "builds_on": "this unit item 7", "added": "writing table V3"},
 {"step": 23, "stage": "guided use", "what_students_do": "Read an answer and write the question that was asked (你叫什么？这是什么？你们有几只眼睛？), then use the questions with a classmate.", "suggested_kind": "write_sentence",
  "purpose": "WS", "skill": "读写", "codes": ["VC2LC2U04", "VC2LC2C05"], "builds_on": "B1U1 and B1U2 questions said aloud", "added": "writing table V3"}]
v['learning_intentions'].append("We are learning to write nine characters and to use them in our own sentences and questions.")
v['success_criteria'].append("I can write 我的手很小 and 你叫什么？ on my own.")
v['key_language'] += ["我的手很小", "这是什么？", "你叫什么？", "我们、你们"]
v['take_home_intent'] = ("One sheet for everyone. Say: the chant, three sentences about yourself, 老师说, compare hands at home, describe someone. "
    "Write: the nine core characters over two days, find 什么, 我们, 你们 and 很 in the text, two sentences from memory, three sentences under a drawing. "
    "A student who takes 选做 writes the core characters fewer times and the five 选做 characters instead: about the same number of strokes.")
v['writing_table_v3'] = {
 "signed": "John, 29 Dec 2026: 签字，先做 B1U4",
 "core": "头手大小长很什么们", "choice": "颜毛位只耳", "read_only": "左右朵眼睛鼻脚又真洗嘴心身体能目足牙",
 "time_note": "John, 29 Dec 2026: a Saturday class is 3 hours with about 2 hours of real teaching; core learning should close within that and leave room. How many Saturdays a unit gets is not settled, so the unit is planned in four parts, not lessons. All minutes are estimates, not yet tried in class.",
 "parts": [
  "Part 1, core about 85 minutes: review and chant; cards 头 手 大 小 长 很; body words; items 1, 4, 7. If there is time (about 15): items 2, 5, 6. Home: day 1.",
  "Part 2, core about 90 minutes: cards 什 么 们; the text 这是我; items 3, 8, 9, 10 (item 3 waits until all nine cards are done). If there is time (about 30): items 11, 12, culture. Home: days 2 and 3.",
  "Part 3, core about 70 minutes: items 13, 14, 15, 18, 19. If there is time (about 25): items 16, 17, 20. Home: day 4.",
  "Part 4, core about 80 minutes: items 21, 23, 24, speaking, I can, the test. If there is time (about 50): items 22, 25, class monster, radical corner, the reading 我的弟弟. Home: day 5."
 ],
 "time_total": "Core about 5 and a half hours, the rest about 2 hours (estimates).",
 "core_only_by_the_end": "Without help the student writes 我的手很小，爸爸的手很大。 and 你叫什么？, and reads every character of the unit.",
 "choice_note": "选做 is decided unit by unit. Nothing in the texts, exercises, homework or test questions 1 to 4 needs it. For the senior written examination a student needs both parts by the end of Book 4; the characters left out in Books 1 and 2 can be caught up later."}
save(f, v, 1, raw.endswith('\n'))
print('patched')
