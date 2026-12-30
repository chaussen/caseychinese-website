"""Card, reading-row and stroke-part data for Book 1 Units 6-8 (writing table V3). Read by patch_b1u678.py."""


def card(ch, py, en, n, rad, kind, ezh, een, comps, ex, short=None):
    c = {'character': ch, 'pinyin': py, 'meaning_en': en, 'stroke_count': n, 'radical': rad,
         'etymology': {'kind': kind, 'zh': ezh, 'en': een},
         'compounds': [dict(zip(('word', 'pinyin', 'meaning_en'), x)) for x in comps],
         'example_sentence': dict(zip(('zh', 'pinyin', 'en'), ex)), 'status': 'W'}
    if short:
        c['short_en'] = short
    return c


NEW_CARDS = {c['character']: c for c in [
    # ------------------------------------------------------------ Unit 6
    card('子', 'zǐ / zi', 'child; (ends many words)', 3, '子', 'documented',
         '“子”本来画的是一个小娃娃：大大的头，张开的手。今天很多东西的名字后面有它，读得很轻：包子、桌子。',
         '子 was a drawing of a baby: a big head and two arms held out. Today it ends the names of many things, said lightly: 包子, 桌子.',
         [('包子', 'bāozi', 'steamed filled bun'), ('儿子', 'érzi', 'son'), ('孩子', 'háizi', 'child')],
         ('我爱吃包子。', 'Wǒ ài chī bāozi.', 'I love steamed buns.'), 'child'),
    card('可', 'kě', 'may, can', 5, '口', 'mnemonic',
         '“可”里面有一个“口”。大人开口说“可以”，就是“行”。',
         'There is a 口, a mouth, inside 可. A grown-up opens their mouth and says 可以: yes, you may.',
         [('可以', 'kěyǐ', 'may, can'), ('可爱', 'kě’ài', 'cute'), ('可是', 'kěshì', 'but')],
         ('我可以喝水。', 'Wǒ kěyǐ hē shuǐ.', 'I may drink some water.')),
    card('以', 'yǐ', '(in 可以) may; with', 4, '人', 'mnemonic',
         '“以”常常跟“可”在一起：可以。一共四笔：竖提、点、撇、点。',
         '以 usually goes with 可: 可以. It has four strokes: a rising vertical, a dot, a left fall and a dot.',
         [('可以', 'kěyǐ', 'may, can'), ('以后', 'yǐhòu', 'afterwards'), ('以前', 'yǐqián', 'before')],
         ('你可以吃一个。', 'Nǐ kěyǐ chī yí gè.', 'You may have one.'), '(in 可以) may'),
    # ------------------------------------------------------------ Unit 7
    card('老', 'lǎo', 'old; (in 老师) teacher', 6, '老', 'documented',
         '“老”很早以前画的是一个长头发的老人，手里拿着一根棍子。称呼老师，也用这个字。',
         'Long ago 老 was a drawing of an old person with long hair, leaning on a stick. It is also part of the word for a teacher.',
         [('老师', 'lǎoshī', 'teacher'), ('老人', 'lǎorén', 'old person'), ('老虎', 'lǎohǔ', 'tiger')],
         ('王老师很好。', 'Wáng lǎoshī hěn hǎo.', 'Ms Wang is very nice.'), 'old'),
    card('师', 'shī', 'teacher', 6, '巾', 'documented',
         '“师”从前写作“師”，本来说的是很多人的队伍。后来教人本事的人也叫“师”。',
         '师 was once written 師 and meant a large body of troops. Later it came to mean a person who teaches a skill.',
         [('老师', 'lǎoshī', 'teacher'), ('师生', 'shīshēng', 'teachers and students')],
         ('老师说：请关门。', 'Lǎoshī shuō: qǐng guān mén.', 'The teacher says: please close the door.')),
    card('在', 'zài', 'at, in; (doing now)', 6, '土', 'documented',
         '“在”左上边是“才”变来的样子，告诉你大概怎么读；下面是“土”。',
         'The upper left of 在 was once 才 (cái), a hint of the sound; 土 (earth) is underneath.',
         [('现在', 'xiànzài', 'now'), ('在家', 'zài jiā', 'at home')],
         ('书在书包上面。', 'Shū zài shūbāo shàngmiàn.', 'The book is on top of the schoolbag.')),
    card('条', 'tiáo', '(counts long, thin things); strip', 7, '木', 'documented',
         '“条”下面是“木”，本来说的是细细的树枝。现在长长的东西常常说“一条”。',
         '木 (wood) is underneath: 条 first meant a thin branch. Now long, thin things are counted with it.',
         [('一条', 'yì tiáo', 'one (long thing)'), ('面条', 'miàntiáo', 'noodles'), ('纸条', 'zhǐtiáo', 'a slip of paper')],
         ('这是一条小鱼。', 'Zhè shì yì tiáo xiǎo yú.', 'This is a little fish.')),
    # ------------------------------------------------------------ Unit 8
    card('过', 'guò', 'to pass; to celebrate (a festival)', 6, '辶', 'documented',
         '“过”下面的“辶”和走路有关。走过去是“过”，过节、过年也是“过”。',
         '辶 is to do with walking. 过 is to go past, and it is also how you say you keep a festival: 过年.',
         [('过年', 'guònián', 'to celebrate New Year'), ('过来', 'guòlái', 'to come over'), ('过去', 'guòqù', 'the past; go over')],
         ('过年了，门上有福字。', 'Guònián le, mén shàng yǒu fú zì.', 'It is New Year and there is a 福 on the door.'), 'to pass; to celebrate'),
    card('来', 'lái', 'to come', 7, '木', 'documented',
         '“来”很早以前画的是一棵麦子。后来大家借它的读音说“过来”的“来”。',
         'Long ago 来 was a drawing of a wheat plant. Its sound was borrowed to say ‘come’.',
         [('过来', 'guòlái', 'to come over'), ('回来', 'huílái', 'to come back')],
         ('奶奶来了！', 'Nǎinai lái le!', 'Grandma is here!')),
    card('去', 'qù', 'to go', 5, '厶', 'documented',
         '“去”很早以前画的是一个人离开住的地方。今天的意思就是“走到别的地方”。',
         'Long ago 去 showed a person leaving the place where they lived. It means to go.',
         [('出去', 'chūqù', 'to go out'), ('回去', 'huíqù', 'to go back'), ('去年', 'qùnián', 'last year')],
         ('我们去爷爷家。', 'Wǒmen qù yéye jiā.', 'We are going to Grandpa’s home.')),
    card('爷', 'yé', 'grandpa (Dad’s dad)', 6, '父', 'documented',
         '“爷”上面是“父”，说的是家里的男长辈。叫爷爷，说两遍。',
         '父 (father) is on top: an older man of the family. Say it twice for Grandpa.',
         [('爷爷', 'yéye', 'grandpa'), ('老爷爷', 'lǎoyéye', 'old man')],
         ('爷爷放烟花，像火一样红。', 'Yéye fàng yānhuā, xiàng huǒ yíyàng hóng.', 'Grandpa lets off fireworks, as red as fire.'), 'grandpa'),
    card('奶', 'nǎi', 'grandma (Dad’s mum); milk', 5, '女', 'documented',
         '“奶”左边是“女”，右边是“乃”（nǎi），告诉你怎么读。',
         '女 (a woman) is on the left; 乃 (nǎi) on the right gives the sound.',
         [('奶奶', 'nǎinai', 'grandma'), ('牛奶', 'niúnǎi', 'milk')],
         ('奶奶，过年好！', 'Nǎinai, guònián hǎo!', 'Happy New Year, Grandma!')),
    card('了', 'le', '(something has happened or changed)', 2, '亅', 'mnemonic',
         '“了”只有两笔。事情变了，或者做完了，句子里常常有它：过年了！',
         '了 has just two strokes. A sentence often has it when something has changed or is done: 过年了!',
         [('好了', 'hǎo le', 'all right, done'), ('来了', 'lái le', 'has come'), ('下课了', 'xiàkè le', 'class is over')],
         ('春节来了！', 'Chūnjié lái le!', 'Spring Festival is here!')),
    card('饺', 'jiǎo', '(in 饺子) dumpling', 9, '饣', 'documented',
         '“饺”左边的“饣”和吃的有关，右边是“交”（jiāo），告诉你大概怎么读。',
         '饣 on the left is to do with food; 交 (jiāo) on the right gives a hint of the sound.',
         [('饺子', 'jiǎozi', 'dumplings'), ('水饺', 'shuǐjiǎo', 'boiled dumplings'), ('包饺子', 'bāo jiǎozi', 'to make dumplings')],
         ('我们包饺子。', 'Wǒmen bāo jiǎozi.', 'We are making dumplings.'), 'dumpling'),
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
    6: notes(
        ('菜', 'vegetable; a dish', '青菜|qīngcài|green vegetables；做菜|zuò cài|to cook', '艹, grass, is on top.'),
        ('肉', 'meat', '牛肉|niúròu|beef；鸡肉|jīròu|chicken', None),
        ('蛋', 'egg', '鸡蛋|jīdàn|egg；蛋糕|dàngāo|cake', '虫 is at the bottom.'),
        ('做', 'to make, to do', '做菜|zuò cài|to cook；做饭|zuò fàn|to make a meal', '亻, a person, is on the left.'),
        ('青', 'green (young plants)', '青菜|qīngcài|green vegetables；青草|qīngcǎo|green grass', None),
        ('饭', 'cooked rice; a meal', '米饭|mǐfàn|cooked rice；吃饭|chī fàn|to eat a meal', '饣, food, is on the left.'),
        ('碗', 'bowl', '一碗|yì wǎn|a bowl of；饭碗|fànwǎn|rice bowl', '石, stone, is on the left.'),
        ('最', 'most', '最爱|zuì ài|love best；最好|zuì hǎo|best', None),
        ('苹', '(in 苹果) apple', '苹果|píngguǒ|apple', '艹, grass, is on top.'),
        ('鸡', 'chicken', '鸡肉|jīròu|chicken；鸡蛋|jīdàn|egg', '鸟, a bird, is on the right.'),
        ('茶', 'tea', '喝茶|hē chá|to drink tea；茶水|cháshuǐ|tea', '艹, grass, is on top.'),
        ('就', 'then, right away', '吃完就…|chī wán jiù|finish eating, then …；这就是|zhè jiù shì|this is', None),
        ('让', 'to let; to tell (someone to)', '让我|ràng wǒ|let me', '讠, speech, is on the left.'),
        ('今', 'today, now', '今天|jīntiān|today；今年|jīnnián|this year', None),
        ('筷', 'chopstick', '筷子|kuàizi|chopsticks', '⺮, bamboo, is on top.'),
        ('吧', '(makes a suggestion)', '吃吧|chī ba|do eat；好吧|hǎo ba|all right', '口, a mouth, is on the left.')),
    7: notes(
        ('门', 'door', '门口|ménkǒu|doorway；开门|kāimén|open the door', None),
        ('坐', 'to sit', '坐下|zuòxià|sit down；请坐|qǐng zuò|please sit', None),
        ('纸', 'paper', '白纸|báizhǐ|white paper；纸条|zhǐtiáo|a slip of paper', '纟, silk, is on the left.'),
        ('教', 'to teach', '教室|jiàoshì|classroom；教师|jiàoshī|teacher', None),
        ('室', 'room', '教室|jiàoshì|classroom', '宀, a roof, is on top.'),
        ('前', 'front; before', '前面|qiánmiàn|in front；前门|qiánmén|front door', None),
        ('板', 'board', '黑板|hēibǎn|blackboard', '木, wood, is on the left.'),
        ('后', 'back; after', '后面|hòumiàn|behind；后门|hòumén|back door', None),
        ('里', 'inside', '里面|lǐmiàn|inside；家里|jiā lǐ|at home', None),
        ('本', '(counts books)', '一本书|yì běn shū|one book；课本|kèběn|textbook', None),
        ('开', 'to open', '开门|kāimén|open the door；打开|dǎkāi|open', None),
        ('去', 'to go', '出去|chūqù|go out；下去|xiàqù|go down', None),
        ('关', 'to close', '关门|guānmén|close the door', None),
        ('桌', 'table, desk', '桌子|zhuōzi|table', '木, wood, is at the bottom.'),
        ('椅', 'chair', '椅子|yǐzi|chair', '木, wood, is on the left.'),
        ('用', 'to use', '有用|yǒuyòng|useful；不用|búyòng|no need', None),
        ('进', 'to go in', '请进|qǐng jìn|please come in；走进|zǒujìn|walk in', '辶, walking, is underneath.')),
    8: notes(
        ('福', 'good fortune', '福字|fú zì|the character 福；幸福|xìngfú|happiness', None),
        ('火', 'fire', '火车|huǒchē|train；大火|dàhuǒ|big fire', None),
        ('乐', 'happy', '快乐|kuàilè|happy', None),
        ('新', 'new', '新年|xīnnián|New Year；新书|xīn shū|new book', None),
        ('岁', 'years old', '几岁|jǐ suì|how old；九岁|jiǔ suì|nine years old', None),
        ('到', 'to arrive; to', '到了|dào le|has arrived；看到|kàndào|to see', None),
        ('夜', 'night', '年夜饭|niányèfàn|New Year’s Eve dinner；夜里|yèlǐ|at night', None),
        ('给', 'to give', '给我|gěi wǒ|give me', '纟, silk, is on the left.'),
        ('烟', 'smoke', '烟花|yānhuā|fireworks', '火, fire, is on the left.'),
        ('花', 'flower', '烟花|yānhuā|fireworks；红花|hónghuā|red flower', '艹, grass, is on top.'),
        ('每', 'every', '每年|měi nián|every year；每个|měi gè|every one', None),
        ('快', 'quick; (in 快乐) happy', '快乐|kuàilè|happy；快来|kuài lái|come quickly', '忄, the heart, is on the left.'),
        ('您', 'you (polite)', '您好|nín hǎo|hello (polite)', '心, a heart, is at the bottom.'),
        ('闹', 'noisy', '热闹|rènao|lively', '门, a door, is on the outside.'),
        ('挂', 'to hang', '挂灯笼|guà dēnglong|hang up lanterns', '扌, a hand, is on the left.')),
}

# strokes of each part, in writing order (checked against stroke-data.json by patch_b1u678.py)
PARTS = {'可': '1 3 1', '以': '2 2', '老': '4 2', '师': '2 4', '在': '3 3', '条': '3 4', '过': '3 3', '去': '3 2', '爷': '4 2', '奶': '3 2',
         '饺': '3 6', '笔': '6 4', '灯': '4 2',
         '菜': '3 8', '蛋': '5 6', '做': '2 5 4', '青': '4 4', '饭': '3 4', '碗': '5 8', '最': '4 8', '苹': '3 5', '鸡': '2 5', '茶': '3 6',
         '就': '8 4', '让': '2 3', '筷': '6 7', '吧': '3 4',
         '坐': '4 3', '纸': '3 4', '教': '7 4', '室': '3 6', '前': '3 4 2', '板': '4 4', '后': '3 3', '关': '2 4', '桌': '6 4', '椅': '4 8',
         '进': '4 3',
         '福': '4 9', '新': '9 4', '岁': '3 3', '到': '6 2', '给': '3 6', '烟': '4 6', '花': '3 4', '每': '2 5', '快': '3 4', '您': '7 4',
         '闹': '3 5', '挂': '3 6'}
