"""Card, reading-row and stroke-part data for Book 1 Units 1-3 (writing table V3). Read by patch_b1u123.py."""


def card(ch, py, en, n, rad, kind, ezh, een, comps, ex, short=None):
    c = {'character': ch, 'pinyin': py, 'meaning_en': en, 'stroke_count': n, 'radical': rad,
         'etymology': {'kind': kind, 'zh': ezh, 'en': een},
         'compounds': [dict(zip(('word', 'pinyin', 'meaning_en'), x)) for x in comps],
         'example_sentence': dict(zip(('zh', 'pinyin', 'en'), ex)), 'status': 'W'}
    if short:
        c['short_en'] = short
    return c


NEW_CARDS = {c['character']: c for c in [
    card('不', 'bù', 'not', 4, '一', 'documented',
         '很早很早的时候，“不”画的大概是花下面的部分。后来大家借它的读音来说“不是”“不好”，这就是今天的意思。',
         'Long ago 不 probably drew the part under a flower. Its sound was then borrowed to say ‘not’, and that is what it means today.',
         [('不是', 'bú shì', 'is not'), ('不好', 'bù hǎo', 'not good'), ('不客气', 'bú kèqi', 'you’re welcome')],
         ('我不是老师。', 'Wǒ bú shì lǎoshī.', 'I am not a teacher.')),
    card('姓', 'xìng', 'family name', 8, '女', 'documented',
         '“姓”左边是“女”，右边是“生”。很早以前，孩子跟着妈妈姓，所以“姓”里有“女”。',
         '女 (a woman) is on the left and 生 (born) on the right. Long ago children took their mother’s family name, so 姓 has a woman in it.',
         [('姓名', 'xìngmíng', 'full name'), ('同姓', 'tóngxìng', 'having the same family name')],
         ('我姓王。', 'Wǒ xìng Wáng.', 'My family name is Wang.'), 'family name'),
    card('亚', 'yà', '(in names) Asia; second', 6, '一', 'documented',
         '“亚”以前写作“亞”，笔画很多。今天常用它记外国地名的声音：亚洲、澳大利亚。',
         '亚 was once written 亞, with more strokes. Today it is mostly used to write the sound in foreign place names: 亚洲 (Asia), 澳大利亚 (Australia).',
         [('亚洲', 'Yàzhōu', 'Asia'), ('澳大利亚', 'Àodàlìyà', 'Australia')],
         ('我是澳大利亚人。', 'Wǒ shì Àodàlìyàrén.', 'I am Australian.'), '(in 澳大利亚) Australia'),
    card('个', 'gè', 'the everyday counting word', 3, '人', 'documented',
         '“个”最早用来数竹子，一根竹子叫一个。后来什么都可以数：一个人、一个家。',
         '个 was first used for counting bamboo. Now it counts almost anything: 一个人, one person.',
         [('一个', 'yí gè', 'one (of something)'), ('几个', 'jǐ gè', 'how many'), ('两个', 'liǎng gè', 'two')],
         ('我有一个弟弟。', 'Wǒ yǒu yí gè dìdi.', 'I have one younger brother.')),
    card('也', 'yě', 'also, too', 3, '乙', 'mnemonic',
         '“也”常常站在动词前面，说“一样”：我也有，他也有。横折钩、竖、竖弯钩，记住这三笔。',
         '也 goes before the verb and says ‘the same goes for me’: 我也有, I have one too. It has three strokes.',
         [('也是', 'yě shì', 'is also'), ('我也', 'wǒ yě', 'me too')],
         ('我有弟弟，他也有弟弟。', 'Wǒ yǒu dìdi, tā yě yǒu dìdi.', 'I have a younger brother and he has one too.')),
    card('姨', 'yí', 'aunty', 9, '女', 'documented',
         '“姨”左边是“女”，说的是女的；右边是“夷”（yí），告诉你怎么读。',
         '女 on the left says it is a woman; 夷 (yí) on the right gives the sound.',
         [('阿姨', 'āyí', 'aunty'), ('大姨', 'dàyí', 'Mum’s older sister'), ('小姨', 'xiǎoyí', 'Mum’s younger sister')],
         ('阿姨好！', 'Āyí hǎo!', 'Hello, Aunty!'), 'aunty'),
    card('阿', 'ā', '(before a family word) aunty, grandpa', 7, '阝', 'mnemonic',
         '“阿”常常放在称呼前面，叫起来亲切：阿姨、阿公。左边是“阝”，右边是“可”。',
         '阿 goes in front of a word for a relative and makes it friendly: 阿姨, aunty. 阝 is on the left and 可 on the right.',
         [('阿姨', 'āyí', 'aunty'), ('阿公', 'āgōng', 'Grandpa (in some families)'), ('阿爸', 'ābà', 'Dad')],
         ('这是我的阿姨。', 'Zhè shì wǒ de āyí.', 'This is my aunty.'), '(in 阿姨) a friendly prefix'),
    card('婆', 'pó', 'grandmother; older woman', 11, '女', 'documented',
         '“婆”上面是“波”，告诉你怎么读；下面是“女”，说的是女的。',
         '波 (bō) on top gives the sound; 女 (a woman) is below.',
         [('外婆', 'wàipó', 'grandma (Mum’s mum)'), ('婆婆', 'pópo', 'grandma'), ('老婆婆', 'lǎopópo', 'old woman')],
         ('我的外婆很好。', 'Wǒ de wàipó hěn hǎo.', 'My grandma is very nice.'), 'grandmother'),
    card('妹', 'mèi', 'younger sister', 8, '女', 'documented',
         '“妹”左边是“女”，右边是“未”（wèi），告诉你大概怎么读。',
         '女 (a woman) is on the left; 未 (wèi) on the right gives a hint of the sound.',
         [('妹妹', 'mèimei', 'younger sister'), ('姐妹', 'jiěmèi', 'sisters'), ('小妹', 'xiǎomèi', 'little sister')],
         ('我有一个妹妹。', 'Wǒ yǒu yí gè mèimei.', 'I have one younger sister.'), 'younger sister'),
    card('绿', 'lǜ', 'green', 11, '纟', 'documented',
         '“绿”左边是“纟”（丝），本来说丝的颜色；右边是“录”（lù），提示读音。',
         '纟 (silk) on the left shows it first named a colour of silk; 录 (lù) on the right gives a hint of the sound.',
         [('绿色', 'lǜsè', 'green'), ('红红绿绿', 'hónghónglǜlǜ', 'full of reds and greens')],
         ('三张是绿色的。', 'Sān zhāng shì lǜsè de.', 'Three are green.'), 'green'),
    card('数', 'shù / shǔ', 'number; to count', 13, '攵', 'documented',
         '“数”右边画的是手里拿着小棍：一下一下地数。读 shǔ 是“数一数”，读 shù 是“数字”。',
         'The right side draws a hand with a stick, counting one by one. Read shǔ it means ‘to count’; read shù, ‘a number’.',
         [('数字', 'shùzì', 'number'), ('数一数', 'shǔ yi shǔ', 'count them'), ('数学', 'shùxué', 'mathematics')],
         ('数一数，你有几张？', 'Shǔ yi shǔ, nǐ yǒu jǐ zhāng?', 'Count: how many do you have?'), 'to count; number'),
]}


def notes(*rows):
    out = {}
    for ch, en, words, hint in rows:
        out[ch] = dict(meaning_en=en, words=[dict(zip(('word', 'pinyin', 'meaning_en'), w.split('|'))) for w in words.split('；')])
        if hint:
            out[ch]['hint_en'] = hint
    return out


# The characters everyone reads and no one writes yet, in the order they are taught on the page
ROWS = {
    1: notes(
        ('他', 'he; him', '他们|tāmen|they, them；他的|tā de|his', '亻, a person, is on the left.'),
        ('她', 'she; her', '她们|tāmen|they (girls)；她的|tā de|her, hers', '女, a woman, is on the left.'),
        ('们', '(more than one person)', '我们|wǒmen|we；你们|nǐmen|you (all)', '门, a door, gives the sound.'),
        ('学', 'to learn', '学生|xuésheng|student；学中文|xué Zhōngwén|learn Chinese', '子, a child, is at the bottom.'),
        ('生', 'to be born; student', '学生|xuésheng|student；生日|shēngrì|birthday', None),
        ('国', 'country', '中国|Zhōngguó|China；中国人|Zhōngguórén|Chinese (person)', 'A wall around 玉, jade.'),
        ('这', 'this', '这是|zhè shì|this is；这里|zhèlǐ|here', None),
        ('谁', 'who', '是谁|shì shéi|who is it?；谁的|shéi de|whose', '讠, speech, is on the left.'),
        ('也', 'also, too', '也是|yě shì|is also；我也|wǒ yě|me too', None),
        ('什', '(in 什么) what', '什么|shénme|what；什么人|shénme rén|who, what sort', None),
        ('么', '(in 什么) what', '什么|shénme|what；这么|zhème|like this', None),
        ('名', 'name', '名字|míngzi|name；有名|yǒumíng|famous', '口, a mouth, is underneath.'),
        ('了', '(something has changed)', '好了|hǎo le|all right, done；下课了|xià kè le|class is over', None),
        ('谢', 'to thank', '谢谢|xièxie|thank you；多谢|duōxiè|many thanks', '讠, speech, is on the left.'),
        ('对', 'right; (in 对不起) sorry', '对不起|duìbuqǐ|sorry；对不对|duì bu duì|is that right?', None)),
    2: notes(
        ('哥', 'older brother', '哥哥|gēge|older brother；大哥|dàgē|eldest brother', '可 on top of 可.'),
        ('姐', 'older sister', '姐姐|jiějie|older sister；大姐|dàjiě|eldest sister', '女, a woman, is on the left.'),
        ('爷', 'grandpa (Dad’s dad)', '爷爷|yéye|grandpa；老爷爷|lǎoyéye|old man', '父, father, is on top.'),
        ('奶', 'grandma (Dad’s mum); milk', '奶奶|nǎinai|grandma；牛奶|niúnǎi|milk', '女, a woman, is on the left.'),
        ('外', 'outside; Mum’s side', '外公|wàigōng|Mum’s dad；外婆|wàipó|Mum’s mum', None),
        ('还', 'also; still', '还有|hái yǒu|and also；还小|hái xiǎo|still little', None),
        ('都', 'all; both', '都是|dōu shì|all are；都有|dōu yǒu|all have', None),
        ('没', 'not (have)', '没有|méiyǒu|to not have；没关系|méi guānxi|that’s all right', None),
        ('两', 'two (of something)', '两个|liǎng gè|two；两口人|liǎng kǒu rén|two people', None),
        ('呢', 'and how about …?', '你呢|nǐ ne|and you?；他呢|tā ne|what about him?', '口, a mouth, is on the left.'),
        ('儿', 'child, son', '儿子|érzi|son；女儿|nǚ’ér|daughter', None),
        ('哪', 'which', '哪国人|nǎ guó rén|from which country；哪里|nǎlǐ|where', '口, a mouth, is on the left.'),
        ('和', 'and', '我和你|wǒ hé nǐ|you and me；和平|hépíng|peace', '禾 gives the sound.')),
    3: notes(
        ('色', 'colour', '颜色|yánsè|colour；红色|hóngsè|red', None),
        ('白', 'white', '白色|báisè|white；白天|báitiān|daytime', None),
        ('黑', 'black', '黑色|hēisè|black；天黑|tiān hēi|it gets dark', '灬, four dots, is at the bottom.'),
        ('红', 'red', '红色|hóngsè|red；红包|hóngbāo|red envelope', '纟, silk, is on the left.'),
        ('那', 'that', '那个|nàge|that one；那里|nàlǐ|there', None),
        ('颜', '(in 颜色) colour', '颜色|yánsè|colour；五颜六色|wǔyán liùsè|all colours', None),
        ('第', '(first, second …)', '第一|dì-yī|first；第二|dì-èr|second', '⺮, bamboo, is on top.'),
        ('想', 'to want; to think', '想要|xiǎng yào|would like；想一想|xiǎng yi xiǎng|have a think', '心, a heart, is at the bottom.'),
        ('些', 'some', '这些|zhèxiē|these；一些|yìxiē|some', None),
        ('太', 'too (much)', '太大|tài dà|too big；太好了|tài hǎo le|great!', None),
        ('字', 'character, word', '数字|shùzì|number；汉字|Hànzì|Chinese characters', '子, a child, is under a roof.'),
        ('只', '(counts hands, animals); only', '一只|yì zhī|one (hand, animal)；只有|zhǐyǒu|only', None)),
}

# strokes of each part, in writing order (checked against stroke-data.json by patch_b1u123.py)
PARTS = {'他': '2 3', '她': '3 3', '们': '2 3', '学': '5 3', '国': '2 5 1', '这': '4 3', '谁': '2 8', '什': '2 2', '名': '3 3', '谢': '2 7 3',
         '对': '2 3', '姓': '3 5', '哥': '5 5', '姐': '3 5', '爷': '4 2', '奶': '3 2', '外': '3 2', '还': '4 3', '都': '8 2', '没': '3 4',
         '两': '1 2 4', '呢': '3 5', '哪': '3 4 2', '和': '5 3', '姨': '3 6', '阿': '2 5', '婆': '8 3', '妹': '3 5', '色': '2 4', '黑': '8 4',
         '红': '3 3', '那': '4 2', '第': '6 5', '想': '9 4', '些': '6 2', '字': '3 3', '黄': '4 5 2', '蓝': '3 5 5', '绿': '3 8', '数': '9 4'}
