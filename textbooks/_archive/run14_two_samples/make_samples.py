"""Two samples for John (30 December 2026, choices 1A 2A 3A 4A 5A of hand-off 42): Book 1 Unit 5 (会认字, 拓展阅读) and
Book 4 Unit 2 (拓展阅读). The books are not changed: the content is written into a copy of the textbooks folder.

    python make_samples.py TEXTBOOKS COPY      # then render: COPY/design/render_design.py --book 1 --units 5 / --book 4 --units 2
"""
import json
import os
import shutil
import sys

SRC, DST = sys.argv[1], sys.argv[2]


def c(ch, py, en, words, hint=None, more=False):
    d = dict(character=ch, pinyin=py, meaning_en=en, words=[dict(word=w, pinyin=p, meaning_en=e) for w, p, e in words])
    d.update(word=words[0][0], word_pinyin=words[0][1], word_en=words[0][2])
    if hint:
        d['hint_en'] = hint
    if more:
        d['write_more'] = True
    return d


SIGHT = [
    c('动', 'dòng', 'to move', [('动物', 'dòngwù', 'animal'), ('运动', 'yùndòng', 'sport')]),
    c('物', 'wù', 'thing', [('动物', 'dòngwù', 'animal'), ('礼物', 'lǐwù', 'a present')], '牛, an ox, is on the left.'),
    c('它', 'tā', 'it', [('它的', 'tā de', 'its'), ('它们', 'tāmen', 'they')], '它 is for animals and things.'),
    c('尾', 'wěi', 'tail', [('尾巴', 'wěiba', 'tail'), ('鱼尾', 'yúwěi', 'a fish tail')], '毛, fur, is inside.'),
    c('巴', 'bā', '(in 尾巴) tail', [('尾巴', 'wěiba', 'tail'), ('嘴巴', 'zuǐba', 'mouth')]),
    c('虫', 'chóng', 'insect, bug', [('虫子', 'chóngzi', 'a bug'), ('小虫', 'xiǎochóng', 'a tiny bug')], 'It began as a drawing of a snake.'),
    c('虎', 'hǔ', 'tiger', [('老虎', 'lǎohǔ', 'tiger'), ('小老虎', 'xiǎo lǎohǔ', 'a tiger cub')]),
    c('蛇', 'shé', 'snake', [('大蛇', 'dàshé', 'a big snake'), ('蛇年', 'shénián', 'Year of the Snake')], '虫 is on the left.'),
    c('兔', 'tù', 'rabbit', [('兔子', 'tùzi', 'rabbit'), ('白兔', 'báitù', 'a white rabbit')], 'The dot is its little tail.'),
    c('羊', 'yáng', 'sheep, goat', [('小羊', 'xiǎoyáng', 'a lamb'), ('羊毛', 'yángmáo', 'wool')], 'Two horns at the top.'),
    c('猪', 'zhū', 'pig', [('小猪', 'xiǎozhū', 'a piglet'), ('猪年', 'zhūnián', 'Year of the Pig')], '犭 on the left: an animal.'),
    c('鼠', 'shǔ', 'mouse, rat', [('老鼠', 'lǎoshǔ', 'mouse, rat'), ('鼠年', 'shǔnián', 'Year of the Rat')]),
    c('袋', 'dài', 'bag, pocket', [('袋鼠', 'dàishǔ', 'kangaroo'), ('口袋', 'kǒudai', 'pocket')], '袋鼠: a “pocket mouse”!'),
    c('条', 'tiáo', '(counts long things)', [('一条鱼', 'yì tiáo yú', 'one fish'), ('一条蛇', 'yì tiáo shé', 'one snake')]),
    c('常', 'cháng', 'often', [('常常', 'chángcháng', 'often'), ('常来', 'cháng lái', 'to come often')]),
    c('知', 'zhī', '(in 知道) to know', [('知道', 'zhīdào', 'to know'), ('不知道', 'bù zhīdào', 'don’t know')]),
    c('道', 'dào', 'way, road', [('知道', 'zhīdào', 'to know'), ('道路', 'dàolù', 'road')]),
    c('猫', 'māo', 'cat', [('小猫', 'xiǎomāo', 'kitten'), ('白猫', 'báimāo', 'a white cat')], more=True),
    c('狗', 'gǒu', 'dog', [('小狗', 'xiǎogǒu', 'puppy'), ('大狗', 'dàgǒu', 'a big dog')], more=True),
    c('鸟', 'niǎo', 'bird', [('小鸟', 'xiǎoniǎo', 'little bird'), ('鸟儿', 'niǎor', 'bird')], more=True),
    c('鱼', 'yú', 'fish', [('小鱼', 'xiǎoyú', 'little fish'), ('大鱼', 'dàyú', 'big fish')], more=True),
]


def ext(ch, py, en, w, wp, we):
    return dict(character=ch, pinyin=py, meaning_en=en, word=w, word_pinyin=wp, word_en=we)


def b1u5(u):
    u['v3_sample'] = True
    b = {x['type']: x for x in u['blocks']}
    old = {x['character']: x for x in b['characters_core']['cards'] + b['extension']['cards']}
    # only the 必写 cards that exist already; the other six are written when the unit is rebuilt (their pages are not in the sample; 虫 and 兔 only fill a place)
    b['characters_core'].update(cards=[old[x] for x in '马牛虫兔爱'], recognise_row=[x['character'] for x in SIGHT], recognise_cards=SIGHT)
    b['extension']['cards'] = []
    rc = b['extension']['radical_corner']          # what the part means stays; how to use it when reading goes
    rc['explain_en'] = rc['explain_en'].split(' When you meet')[0]
    b['extension']['reading'].update(
        pic_mm=(56, 37.7), pic_after=1,
        strip=[ext('草', 'cǎo', 'grass', '吃草', 'chī cǎo', 'to eat grass'), ext('毛', 'máo', 'fur, wool', '羊毛', 'yángmáo', 'wool'),
               ext('院', 'yuàn', 'yard', '院子', 'yuànzi', 'yard'), ext('慢', 'màn', 'slow', '慢慢走', 'mànmàn zǒu', 'to walk slowly')])
    q = b['extension']['reading']['after_tasks']
    q[0]['en'] = 'How many animals live in Xiaohong’s yard?'
    q.insert(2, dict(zh='兔子和羊爱吃什么？', en='What do the rabbit and the sheep love to eat?'))


TEXT = [
    '昨晚睡前，我本来只想看十分钟手机，结果一刷就是一个半小时。今天早上，除了一个好笑的猫视频，别的什么都想不起来！我爷爷七十岁了，每天晚上七点准时看半小时电视新闻，看完还会跟我爸争几句。我妈用手机看四十集的电视剧，一个星期就能追完，看以前还要先查评分。我有点好奇：你们平时都怎么看？为什么我看了很多，却记不住？',
    '同感！我以前也是一看就停不下来。后来爷爷问我：“你今天看的东西里，哪一个明天还记得？”我愣住了，一个也说不出来。他说，他年轻的时候，一天只有半小时新闻，反而条条都记得住。现在信息太多，我们要学会自己选，而不是让算法替我们选。',
    '我想的不一样！看视频就是为了开心，为什么都要记住？短视频也有好处，比如学做菜，或者看看墨尔本周末有什么好玩的，只要控制好时间就行。我让手机二十分钟以后提醒我，而且只关注几个真正有内容的创作者。现在我看得比以前少，也比以前开心。',
    '谢谢两位！小周的爷爷问得真好。我决定做一个小实验：每天晚上只看三个短视频，每看完一个就写一句话，记下它好在哪儿。下个星期我再回来告诉大家有没有用！',
]
H = lambda z, p, e: dict(zh=z, pinyin=p, en=e)
HELP = [
    [H('论坛', 'lùntán', 'forum'), H('帖', 'tiě', 'a post on a forum'), H('刷', 'shuā', 'here: to scroll through your phone'), H('准时', 'zhǔnshí', 'on time, every time'), H('却', 'què', 'but, yet')],
    [H('反而', 'fǎn’ér', 'instead, on the contrary'), H('信息', 'xìnxī', 'information'), H('算法', 'suànfǎ', 'algorithm: it decides what an app shows you next'), H('替', 'tì', 'for, in place of')],
    [H('控制', 'kòngzhì', 'to control'), H('关注', 'guānzhù', 'to follow (someone online)'), H('内容', 'nèiróng', 'content, substance'), H('创作者', 'chuàngzuòzhě', 'creator')],
    [H('决定', 'juédìng', 'to decide')],
]
# the reading on every character the books have not taught by this unit, at its first place in the reading
MARKS = [
    [('结', 'jié'), ('准', 'zhǔn'), ('争', 'zhēng'), ('句', 'jù'), ('剧', 'jù'), ('集', 'jí'), ('评', 'píng'), ('追', 'zhuī'), ('奇', 'qí'), ('平', 'píng'), ('却', 'què')],
    [('感', 'gǎn'), ('停', 'tíng'), ('愣', 'lèng'), ('反', 'fǎn'), ('法', 'fǎ'), ('替', 'tì')],
    [('墨尔', 'Mò’ěr'), ('末', 'mò'), ('控制', 'kòngzhì'), ('提醒', 'tíxǐng'), ('且', 'qiě'), ('注', 'zhù'), ('内容', 'nèiróng'), ('创', 'chuàng')],
    [('决', 'jué'), ('验', 'yàn')],
]


def b4u2(u):
    u['v3_sample'] = True
    b = {x['type']: x for x in u['blocks']}
    e = b['extension']
    e['cards'] = []
    r = e['reading']
    r.pop('paragraphs_pinyin', None)
    w = e['writing_task']
    w.update(cells=350, cell_mm=7.4, scaffold_zh=w['scaffold_zh'].replace('\n标题', '　标题').replace('\n笔名', '　笔名'))
    r.update(
        title_marks=[('论坛', 'lùntán')], no_picture=True, facing=True,
        before=dict(zh='谁跟谁想的不一样？', en='Who disagrees with whom?'),
        by=['主帖', '回复一（小周）', '回复二（Maya）', '回复三（林安）'],
        head=[dict(zh='发帖人：林安（10B）｜主题：你们昨天刷过的视频，今天还记得几个？', marks=[('帖', 'tiě'), ('林', 'Lín'), ('题', 'tí')])],
        paragraphs_zh=TEXT, marks=MARKS, help=HELP,
        strip=[ext('剧', 'jù', 'drama', '电视剧', 'diànshìjù', 'TV drama'), ext('集', 'jí', 'episode', '四十集', 'sìshí jí', 'forty episodes'),
               ext('评', 'píng', 'to judge', '评分', 'píngfēn', 'a rating')],
        after_tasks=[
            dict(zh='林安和林安的爷爷、妈妈，平时都怎么看？有什么不同？', en='How do Lin An and Lin An’s grandpa and mum each watch? What is different?'),
            dict(zh='小周和Maya的看法，哪里一样，哪里不一样？', en='Where do Xiao Zhou and Maya agree, and where do they differ?'),
            dict(zh='“追完”“同感”“愣住了”是什么意思？你是从哪里猜出来的？', en='What do 追完, 同感 and 愣住了 mean? Which words helped you guess?'),
            dict(zh='林安最后决定做什么？你觉得这个办法对你有用吗？', en='What does Lin An decide to do in the end? Would it work for you?'),
            dict(zh='论坛跟课文《真的还是假的》有什么不同？他们用哪些话来回答别人？', en='How is a forum different from the article in this unit? Which phrases do people use to respond to each other?'),
        ])


if __name__ == '__main__':
    if os.path.exists(DST):
        sys.exit('the copy exists already: ' + DST)
    shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns('_archive', '*.pdf', 'gemini_*', 'images_before_retouch', 'images', '__pycache__', '*_proof.*'))
    for b in (1, 4):          # the pictures are read, never changed
        os.symlink(os.path.join(os.path.abspath(SRC), 'design', f'book{b}', 'images'), os.path.join(DST, 'design', f'book{b}', 'images'))
    for name, k, fn in (('content_b1.json', 4, b1u5), ('content_b4.json', 1, b4u2)):
        p = os.path.join(DST, name)
        d = json.load(open(p, encoding='utf-8'))
        fn(d['bands'][0]['units'][k])
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)