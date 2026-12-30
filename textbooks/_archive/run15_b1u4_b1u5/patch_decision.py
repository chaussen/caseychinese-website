#!/usr/bin/env python3
"""John's decision of 30 Dec 2026, 3:26 PM, on B1U4 and B1U5 (runs last): the characters everyone reads stand together with no 拓展 frame
(render_design.read_only_panel); here only the words that go with it, and two lines of the text of unit 5 that sounded like a textbook."""
import json
import os

TB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load(p):
    return json.load(open(os.path.join(TB, p), encoding='utf-8'))


def save(p, d):
    old = open(os.path.join(TB, p), encoding='utf-8').read()
    with open(os.path.join(TB, p), 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if old.endswith('\n') else ''))


d = load('content_b1.json')
B = {b['type']: b for b in d['bands'][0]['units'][4]['blocks']}
z, p = B['text']['paragraphs_zh'], B['text']['paragraphs_pinyin']


def put(k, a, b, pa, pb):
    assert z[k].count(a) == 1 and p[k].count(pa) == 1, (z[k], p[k])
    z[k] = z[k].replace(a, b); p[k] = p[k].replace(pa, pb)


put(4, '这是小红，她家有鱼，', '这是小红，她是我的好朋友。她家有鱼，', 'Zhè shì Xiǎohóng, tā jiā yǒu yú,', 'Zhè shì Xiǎohóng, tā shì wǒ de hǎo péngyou. Tā jiā yǒu yú,')
put(4, '她说：“虫子也是动物，也是我的好朋友！”', '她说：“虫子也是动物！”', 'Tā shuō: “Chóngzi yě shì dòngwù, yě shì wǒ de hǎo péngyou!”', 'Tā shuō: “Chóngzi yě shì dòngwù!”')
put(3, '是王老师家的', '是王老师的', 'Wáng lǎoshī jiā de', 'Wáng lǎoshī de')
put(5, '他说：“马很大，会走会跑。”', '他爱看马跑，我爱看马吃草。', 'Tā shuō: “Mǎ hěn dà, huì zǒu huì pǎo.”', 'Tā ài kàn mǎ pǎo, wǒ ài kàn mǎ chī cǎo.')
it = {i['n']: i for i in B['exercises']['items']}[16]
assert it['answer'][4].endswith('也是我的好朋友！”')
it['answer'][4] = '是。小红说：“虫子也是动物！”'
x = {c['character']: c for b in d['bands'][0]['units'][3]['blocks'] if b['type'] == 'extension' for c in b['cards']}['只']
assert x['short_en']
x['short_en'] = '(counts hands); only'
save('content_b1.json', d)
for n in (4, 5):
    v = load(f'vcaa/units/b1u0{n}.json')
    w = v['writing_table_v3']
    a = 'the characters of the 拓展 frame (last row of 会认字; everyone reads them)'
    assert a in w['choice_note']
    w['choice_note'] = w['choice_note'].replace(a, 'the choice characters (they stand in 会认字 with the others and carry no mark: everyone reads them)')
    v['take_home_intent'] = v['take_home_intent'].replace('the five characters of the 拓展 frame instead', 'the five choice characters instead')
    save(f'vcaa/units/b1u0{n}.json', v)
print('ok')
