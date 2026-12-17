#!/usr/bin/env python3
"""Round 6 language-agent patches (held R3/R4/R5/L46/L47 + wording).

Every edit quotes the exact old string. Run once; a second run is a no-op.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))


def load(book):
    path = os.path.join(BASE, f'content_b{book}.json')
    return path, json.load(open(path, encoding='utf-8'))


def culture(data, unit):
    u = next(x for x in data['bands'][0]['units'] if x['unit_number'] == unit)
    return next(x for x in u['blocks'] if x['type'] == 'culture')


CULTURE = {
    1: (
        "在中国的城市里，很多人住在“小区”里。小区有门，有院子，也常常有自己的小超市和小公园。早上和晚上，很多人在小区里走路、做运动。邻居的家很近，天天见面，见了面会说“你好”。有的小区外面有警察局，走几步路就到。在澳大利亚，我们说“社区”。社区里常常有图书馆、社区中心和公园，大家在那儿唱歌、运动、学习。图书馆里有中文书，也有英文书，小朋友可以看书，也可以借书带回家。图书馆旁边是公园。早上，老人在公园里走路、做运动；下午，小朋友在公园里踢球。星期天，很多一家人一起去公园玩。社区中心有中文班：星期六，小朋友在那儿学中文，老人一起唱歌、做运动。澳大利亚的社区没有院门，中国的“小区”有门，可是两个国家的人都喜欢和邻居做朋友，也都喜欢住在自己的社区里。",
        "In Chinese cities many people live in a xiaoqu, a housing estate with its own gate, courtyard and often a small supermarket and a little park. In the morning and evening people walk and exercise there. Neighbours live close by, see each other every day and greet each other with 你好. Some estates have a police station just a short walk away. In Australia we talk about the 'community': it usually has a library, a community centre and a park where people sing, exercise and learn together. The library has Chinese and English books; children can read there or borrow books to take home. Next to the library is the park. In the morning older people walk or exercise there; in the afternoon children play ball. On Sundays whole families go to the park. The community centre runs a Chinese class: on Saturday children learn Chinese there while older people sing and exercise together. An Australian community has no gate, while a Chinese xiaoqu does — but people in both countries like making friends with their neighbours and like living in their own community.",
    ),
    2: (
        "中国人很看重“吃”。见面的时候常常问：“你吃饭了吗？”中国人常说“早饭要吃好”。早饭常常有包子、面条、米粥和豆浆，有的人还吃一个蛋。小朋友上学以前，妈妈常常对他说：“多喝水。”中午，很多人带饭盒，里面有米饭、菜和肉。午饭和晚饭常常是米饭、热菜和汤，一家人一起吃，菜放在中间，大家一起夹。晚饭的时候，一家人坐在一起吃，也说说一天的事。很多中国人喜欢喝热水和热茶，觉得对身体好。在澳大利亚，午饭常常只吃一个三明治和一个水果，晚饭才是一天里最大的一顿。学校里常常吃三明治和水果；回家以后，晚饭才是一家人说话的时候。两个国家的人都说：吃得好，身体才好。",
        "Eating matters a lot in Chinese culture; a common greeting is 'Have you eaten?' There is a saying: eat a good breakfast. Breakfast often has steamed buns, noodles, rice porridge and soy milk, and some people also have an egg. Before school, mothers often say, 'Drink plenty of water.' At noon many people bring a lunchbox with rice, dishes and meat. Lunch and dinner are usually rice, hot dishes and soup, eaten together with the dishes in the middle for everyone to share. At dinner the family sits down together and talks about the day. Many Chinese people like hot water and hot tea and believe they are good for the body. In Australia lunch is often just a sandwich and a piece of fruit, and dinner is the biggest meal of the day. Schools often serve sandwiches and fruit; at home, dinner is the time when the family talks. Both countries agree: eat well to be well.",
    ),
    3: (
        "在中国的大城市里，很多人不开车。城里的地铁又多又快，有一张交通卡就能坐；出门前先看看手机，就知道下一班车什么时候到。坐地铁要先看地图，知道自己在哪儿下车。车站里有工作人员，可以问他们。车上人很多的时候，要把座位给老人。城市和城市之间有“高铁”，从北京到上海一千多公里，坐高铁四五个小时就到了。在澳大利亚，很多家庭有两辆车，去哪儿都开车，因为车站常常离家比较远。在墨尔本，城中心有很多电车，上车以前要用交通卡刷一下。城里也有公交车和火车。所以中国来的客人常常说：“你们这儿的车真多！”澳大利亚去中国的客人也常常说：“你们这儿不用车也能到处走！”",
        "In big Chinese cities many people do not drive. The metro is dense and fast; one travel card gets you on, and a glance at your phone before leaving tells you when the next train comes. You check the map first and know where to get off. There are staff at the station you can ask. When the train is crowded, give your seat to an older person. Between cities there is the 高铁 high-speed rail: Beijing to Shanghai is over a thousand kilometres, covered in four or five hours. In Australia many families own two cars and drive everywhere, because stops are often a long way from home. In Melbourne there are many trams through the middle of the city — touch your travel card before you get on. Cities also have buses and trains. So visitors from China say, 'You have so many cars here!', and Australians in China say, 'You can get everywhere here without a car!'",
    ),
    4: (
        "首都是一个国家政府所在的城市。中国的首都是北京，北京有长城，也有很多大学，人口两千多万。北京在北边，南京在南边，两个城市的名字里都有方向。你还能想出别的这样的地名吗？北京在北方，上海在南方。上海是中国最大的城市，南京在它的旁边。中国的南方和北方，天气和吃的都不一样。澳大利亚的首都不是最大的城市：最大的是悉尼，可是首都是堪培拉。一百多年前，悉尼和墨尔本都想做首都，谁也不让谁，最后大家就在两个城市中间建了一座新城——堪培拉。很多人以为悉尼是首都，因为悉尼最大。可是首都只是一个国家政府所在的城市，不一定是最大的城市。",
        "A capital is the city where a country's government sits. China's capital is Beijing: it has the Great Wall and many universities, and a population of over twenty million. Beijing is in the north, Nanjing in the south — both names contain a direction. Can you think of other place names like that? Beijing is in the north and Shanghai in the south. Shanghai is China's biggest city, with Nanjing beside it. North and south China differ in weather and in food. Australia's capital is not its biggest city: Sydney is the biggest, but the capital is Canberra. More than a century ago Sydney and Melbourne both wanted to be the capital and neither would give way, so a new city was built between them — Canberra. Many people think Sydney is the capital because it is the biggest. But a capital is simply the city where a country's government sits; it need not be the largest.",
    ),
    7: (
        "在中国的大城市，扔垃圾要分类。上海、北京这样的城市，楼下放的不是一个桶，是四个：厨余放一个桶，可以回收的放一个桶，有害垃圾放一个桶，别的放一个桶。扔以前，人要想一想。刚开始的时候大家都不会分，有人在桶边上帮着看；现在，连小学生都会了。中国人从前就说“节约”。爷爷奶奶那时候的人，纸的两面都写，一件东西用很多年，能用的都不扔。他们不叫这个“环保”，他们说：“东西还好好的，为什么要扔？”在澳洲，很多人家门外有三个桶，每个桶上写着放什么。可以回收的东西放一个桶，吃剩的东西、花园里的草和树枝放另一个桶，别的垃圾再放一个桶。有些地方还有一个装玻璃的桶。每个星期，垃圾车来收一次。垃圾桶要放在门口，等垃圾车来收。",
        "In China's big cities, rubbish has to be sorted. In cities like Shanghai and Beijing there is not one bin downstairs but four: one for food waste, one for recyclables, one for hazardous waste, and one for everything else. You have to think before you throw. At first nobody could do it and there were people standing by the bins to help; now even primary school children manage. Thrift is an older idea than any of this. In the grandparents' generation people wrote on both sides of a sheet of paper and kept a thing going for years; if it still worked, they did not throw it out. They did not call it environmentalism. They said: it still works — why would you throw it out? In Australia many homes have three bins outside, each marked with what it takes: one for recyclables, one for food scraps, garden grass and branches, and one for everything else. Some councils also have a separate bin for glass. The rubbish truck comes once a week. The bins go out at the front, ready for the truck.",
    ),
    8: (
        "中国的节日，日子每年都不一样：春节有时候在一月，有时候在二月。这是因为中国的节日都按农历算，农历看月亮：月亮圆一次，是一个月。所以中秋节就是月亮最圆的那一天，端午节就是农历五月初五。农历第一个月的第十五天，是元宵节。那天晚上，人出门看灯，灯上写着一个一个的问题，叫“灯谜”，答对了有小奖品。街上还有舞狮，两个人做一头狮子，一前一后。有的地方有庙会：一条街上有小吃，有玩的，也有人进庙里烧香。中国这么大，南边北边的风俗不一样：北边的人除夕包饺子，南边的人做别的吃的。可是有一样是一样的——那一天，人都要回家，一家人在一起，团圆才高兴。",
        "Chinese festival dates move from year to year: Spring Festival sometimes falls in January and sometimes in February. That is because Chinese festivals are counted by the lunar calendar, which follows the moon: one full moon is one month. So Mid-Autumn is the day the moon is fullest, and Dragon Boat is the fifth day of the fifth lunar month. The fifteenth day of the first lunar month is the Lantern Festival. That evening people go out to look at lanterns with riddles written on them — lantern riddles — and there are small prizes for a right answer. There are lion dances in the street too, two people to one lion, one in front and one behind. Some places hold a temple fair: a street of snacks and games, and people going into the temple to burn incense. China is large, and northern and southern customs differ: northerners make dumplings on New Year's Eve, southerners make other food. But one thing is the same — on that day everyone goes home, and the family is together, which is what makes it a happy festival.",
    ),
}

# B4 extension reading insertions: only U1 and U6 (text has no room in U1;
# U6 text is 543 of 550). Extension ceiling is 418 Han.
B4_EXT = {
    1: [
        ("她对我们说，她八岁的时候，最想当的是画家。",
         "她对我们说，她八岁的时候，最想当的是画家。家里人也希望她当老师。"),
        ("她每年都给自己定一个目标，做一个计划。",
         "她每年都给自己定一个目标，做一个计划。她说：“成功不是一天的事，未来也不是一天想出来的。”"),
    ],
    6: [
        ("一个是英文名，是我自己在小学的时候选的。",
         "一个是英文名，是我自己在小学的时候选的。我们家是从中国来的移民，跨过很远的海。"),
        ("我说：“他们读不出来。”",
         "我说：“他们读不出来。”其实他们认识的是我的英文名。"),
        ("他跟着我读，读得不太对，可是他读了。",
         "他跟着我读，读得不太对，可是他读了。这个名字属于我，也属于我的家。"),
    ],
}

# B4 text insertions for core characters missing from the unit reading.
B4_TEXT_INSERT = {
    2: [
        ("看的人多了，他就能赚钱。",
         "看的人多了，他就能赚钱。有的新闻很流行，配上了音乐和画面，会影响很多人。"),
        ("这样的事，网上一天有很多。",
         "这样的事，网上一天有很多。小红说，她是个影迷，可不是哪个明星的粉丝；她喜欢看众人怎么说。"),
    ],
    5: [
        ("是一个合适的人。", "是一个合适的人。每个职业都有难的地方。"),
        ("我的经验是零。", "我的经验是零。我还要学习很多。"),
        ("你适合它，它也要适合你。", "你适合它，它也要适合你。她说，她以前也在一家公司上班。"),
    ],
    7: [
        ("好的描写不是把话说完，是让读的人自己看见。",
         "好的描写不是把话说完，是让读的人自己看见那个情景。"),
        ("比喻是把一样东西说成别的东西。",
         "比喻是把一样东西说成别的东西，把心里的意思说出来。"),
        ("读起来也有自己的节奏。", "读起来也有自己的节奏。写文章也要一段一段来。"),
        ("好的句子，是把你心里有过的感觉写出来。",
         "好的句子，是把你心里有过的感觉写出来。写诗是一种艺术，也是一种表达。"),
    ],
    8: [
        ("明明准备了三天。", "明明准备了三天。顺序他记住了，可是心里还是怕。"),
        ("比赛那天，明明站上去，心跳得很快。", "比赛那天，明明终于站了上去，心跳得很快。"),
        ("清楚比好听更重要。”", "清楚比好听更重要。”如果再说一次，明明还是会怕。"),
    ],
}

# B4U1 text: L46 + L47, with an equal cut (看了看 -> nothing) to stay at 550.
B4U1_TEXT = [
    ("哪一个是我的将来", "哪一个会是我的将来"),
    ("王老师看了看，说：", "王老师说："),
    ("这对你们是一个挑战。", "这对你们来说是一个挑战。"),
]


def main():
    edits = []
    path3, d3 = load(3)
    for unit, (zh, en) in CULTURE.items():
        c = culture(d3, unit)
        if c['body_zh'] != zh:
            c['body_zh'] = zh
            c['body_en'] = en
            edits.append(f'B3U{unit} culture rewrite')
    with open(path3, 'w', encoding='utf-8') as f:
        json.dump(d3, f, ensure_ascii=False, indent=1)
        f.write('\n')

    path4, d4 = load(4)
    u1 = next(x for x in d4['bands'][0]['units'] if x['unit_number'] == 1)
    t1 = next(x for x in u1['blocks'] if x['type'] == 'text')
    for old, new in B4U1_TEXT:
        if old in ' '.join(t1['paragraphs_zh']):
            assert sum(p.count(old) for p in t1['paragraphs_zh']) == 1, old
            t1['paragraphs_zh'] = [p.replace(old, new) for p in t1['paragraphs_zh']]
            edits.append(f'B4U1 text {old[:12]}')
    for unit, pairs in B4_EXT.items():
        u = next(x for x in d4['bands'][0]['units'] if x['unit_number'] == unit)
        ext = next(x for x in u['blocks'] if x['type'] == 'extension')
        rd = ext['reading']
        for old, new in pairs:
            joined = '\n'.join(rd['paragraphs_zh'])
            if old in joined and new not in joined:
                assert joined.count(old) == 1, (unit, old)
                rd['paragraphs_zh'] = [p.replace(old, new) for p in rd['paragraphs_zh']]
                edits.append(f'B4U{unit} extension insert')
    for unit, pairs in B4_TEXT_INSERT.items():
        u = next(x for x in d4['bands'][0]['units'] if x['unit_number'] == unit)
        t = next(x for x in u['blocks'] if x['type'] == 'text')
        for old, new in pairs:
            joined = '\n'.join(t['paragraphs_zh'])
            if old in joined and new not in joined:
                assert joined.count(old) == 1, (unit, old)
                t['paragraphs_zh'] = [p.replace(old, new) for p in t['paragraphs_zh']]
                edits.append(f'B4U{unit} text insert')
    with open(path4, 'w', encoding='utf-8') as f:
        json.dump(d4, f, ensure_ascii=False, indent=1)
        f.write('\n')

    path2, d2 = load(2)
    # B2U3#10: align stem with the taught text (秋天风不大).
    u3 = next(x for x in d2['bands'][0]['units'] if x['unit_number'] == 3)
    ex3 = next(x for x in u3['blocks'] if x['type'] == 'exercises')
    it10 = next(x for x in ex3['items'] if x['n'] == 10)
    if '秋天风大，＿＿不太冷。' in it10['stem_zh']:
        it10['stem_zh'] = [s.replace('秋天风大，＿＿不太冷。', '秋天风不大，＿＿不太冷。') for s in it10['stem_zh']]
        edits.append('B2U3#10 stem')
    # B2U5#10 and B2U7#10: state option reuse.
    for u_n, extra_zh, extra_en in (
        (5, '（有的词可以用两次）', ' Some options may be used twice.'),
        (7, '（有的字可以用两次）', ' Some options may be used twice.'),
    ):
        u = next(x for x in d2['bands'][0]['units'] if x['unit_number'] == u_n)
        ex = next(x for x in u['blocks'] if x['type'] == 'exercises')
        it = next(x for x in ex['items'] if x['n'] == 10)
        if extra_zh not in it['prompt_zh']:
            it['prompt_zh'] += extra_zh
            it['prompt_en'] += extra_en
            edits.append(f'B2U{u_n}#10 reuse statement')
    # B2U6 radical corner: replace the repeated 亻 with 宀.
    u6 = next(x for x in d2['bands'][0]['units'] if x['unit_number'] == 6)
    ext6 = next(x for x in u6['blocks'] if x['type'] == 'extension')
    rc = ext6['radical_corner']
    if rc['radical'] == '亻':
        rc['radical'] = '宀'
        rc['explain_zh'] = '“宝盖头”像一座房子的屋顶。带宝盖头的字，常常和房子、家里有关：“家”是屋顶下面住着一家人；“室”是屋子里的房间；“字”是屋顶下面有一个孩子，孩子在学写字；“宜”是屋顶下面放着东西，放得正好，就是合适。看到宝盖头，你可以先想一想：这个字，是不是跟房子或者家有关？'
        rc['explain_en'] = 'The 宀 roof radical looks like the roof of a house. Characters with it usually have something to do with a house or a home: 家 is a family under one roof, 室 is a room inside a house, 字 is a child under a roof learning to write, and 宜 is things placed just right under a roof — fitting, suitable. When you meet 宀, ask yourself: is this character about a house or a home?'
        rc['family'] = [
            {'character': '家', 'pinyin': 'jiā', 'meaning_en': 'home; family'},
            {'character': '室', 'pinyin': 'shì', 'meaning_en': 'room'},
            {'character': '字', 'pinyin': 'zì', 'meaning_en': 'written character'},
            {'character': '宜', 'pinyin': 'yí', 'meaning_en': 'fitting, suitable'},
        ]
        edits.append('B2U6 radical 亻 -> 宀')
    with open(path2, 'w', encoding='utf-8') as f:
        json.dump(d2, f, ensure_ascii=False, indent=1)
        f.write('\n')

    path1, d1 = load(1)
    ds = d1['bands'][0]['front_matter']['dear_student']
    old = '如果你把“拓展”里的字也写了，还可以再多写二十四个。'
    if any(old in p for p in ds['paragraphs']):
        ds['paragraphs'] = [p.replace(old, '“拓展”里的字，每个人都读；愿意写的，还可以再多写二十四个。') for p in ds['paragraphs']]
        ds['en'] = ds['en'].replace(
            'If you also write the characters in each 拓展 section, you can write 24 more.',
            'Everyone reads the characters in each 拓展 section; if you also write them, you can write 24 more.')
        edits.append('B1 dear_student M1')
    ds2 = d2['bands'][0]['front_matter']['dear_student']
    old2 = '“拓展”里还有四个，愿意写的可以再写。'
    if any(old2 in p for p in ds2['paragraphs']):
        ds2['paragraphs'] = [p.replace(old2, '“拓展”里还有四个，每个人都读，愿意写的可以再写。') for p in ds2['paragraphs']]
        ds2['en'] = ds2['en'].replace(
            'with four more in each 拓展 section if you go further.',
            'with four more in each 拓展 section: everyone reads them, and those who go further write them.')
        edits.append('B2 dear_student M1')
    with open(path1, 'w', encoding='utf-8') as f:
        json.dump(d1, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(path2, 'w', encoding='utf-8') as f:
        json.dump(d2, f, ensure_ascii=False, indent=1)
        f.write('\n')

    # Conventions in all four books.
    for book in (1, 2, 3, 4):
        path, d = load(book)
        cv = d['bands'][0]['front_matter']['conventions']
        for c in cv:
            if c.get('zh') == '拓展':
                c['en'] = 'Going further. Extra characters, another reading that uses them, and a writing task. Everyone reads them; writing the extra characters and doing the writing task is optional.'
                edits.append(f'B{book} convention 拓展')
            if c.get('zh') == '核心与拓展':
                c['en'] = 'Every exercise set has core items and extension (拓展) items. Everyone does the core items; the 拓展 items are extra practice. Everyone also reads the 拓展 card and its reading.'
                edits.append(f'B{book} convention 核心与拓展')
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write('\n')

    print('patched', len(edits), 'fields:')
    for e in edits:
        print(' -', e)


if __name__ == '__main__':
    main()
