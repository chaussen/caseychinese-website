#!/usr/bin/env python3
"""Teacher pages for Book 1 Units 1-3 (writing table V3): plan, how one teacher runs it, listening scripts, answers.

    python3 _archive/run16_b1u1_u3/teacher123.py OUT.pdf PAGE1 PAGE2 PAGE3      (the page of each unit's 拓展字)
"""
import html
import json
import os
import re
import sys

from weasyprint import HTML

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.dirname(os.path.dirname(HERE))
U = json.load(open(os.path.join(TB, 'content_b1.json'), encoding='utf-8'))['bands'][0]['units']
PLAN = json.load(open(os.path.join(TB, 'writing_plan_v3.json'), encoding='utf-8'))['units']
e = html.escape
PAGE = dict(zip((1, 2, 3), sys.argv[2:5]))

D = {
 1: dict(name='你好', rows=[
  ('一', '问好歌 10 · 词语 10 · 练习 {1} 5 · 练习 {2} 10 · 练习 {3} 5 · 练习 {4} 10 · 字卡 你好我是叫 30 · 练习 {5} 5 · 练习 {6} 5 · 练习 {8} 10', '{5}', '{7}', '第 1 天'),
  ('二', '复习 5 · 字卡 人不再见 20 · 课文 30 · 练习 {9} 5 · 练习 {10} 15 · 练习 {11} 10 · 练习 {12} 5 · 练习 {13} 10 · 练习 {14} 5 · 练习 {15} 10', '{9} {15}', '{17}', '第 2、3 天'),
  ('三', '复习 5 · 练习 {16} 10 · 练习 {18} 10 · 练习 {21} 10 · 练习 {23} 10 · 练习 {24} 15 · 说一说和“这一课我会” 10 · 闯关小挑战 25', '{16} {23}', '{19} {20}；两个人都做完了，{22}；拓展阅读，拓展写作', '第 4、5 天')],
  tips=['<b>第一次上课：</b>先唱《问好歌》，再做 {1}，不认识字的同学也能做。',
        '<b>他、她：</b>这一课只认，不用写（第五课再写）。三个字读音一样，先问“是男孩还是女孩？”。',
        '<b>问好和问名字（{21} {22}）：</b>一个老师，不要让大家排队来找您。四个人一组互相问，您走动着听。',
        '<b>名字：</b>可以用拼音写。“我叫”两个字要写汉字。',
        '<b>不会写的字：</b>可以照书抄，也可以写拼音，写话题和拓展写作都一样。']),
 2: dict(name='我的家', rows=[
  ('一', '复习 5 · 静夜思 10 · 词语 15 · 练习 {1} 5 · 练习 {2} 5 · 字卡 的爸妈家有 25 · 练习 {3} 5 · 练习 {4} 10 · 练习 {5} 5 · 练习 {6} 10 · 练习 {7} 5', '{2}', '', '第 1 天'),
  ('二', '复习 5 · 字卡 几口个也 20 · 课文 30 · 练习 {8} 5 · 练习 {10} 15 · 练习 {11} 10 · 练习 {12} 5 · 练习 {13} 10 · 练习 {14} 10', '{11} {12} {14}', '{9}', '第 2、3 天'),
  ('三', '复习 5 · 练习 {16} 10 · 练习 {18} 10 · 练习 {19} 15 · 练习 {20} 10 · 练习 {22} 10 · 练习 {24} 10 · 说一说和“这一课我会” 5 · 闯关小挑战 25', '{18} {19}', '{15} {17}；两个人都做完了，{21} {23}；拓展阅读，拓展写作', '第 4、5 天')],
  tips=['<b>家里人：</b>孩子的家不一样。没有哥哥姐姐的，说“我没有……”就好；没有爸爸或妈妈的，可以写家里别的人，不要追问。',
        '<b>叫法：</b>有的家里叫“姥姥、姥爷”，也对。爸爸的朋友叫“叔叔”，这个词在词语表里，口头教一下。',
        '<b>哪国人（{23}）：</b>别的国家名字，请您说给他，写拼音或者英文都可以。',
        '<b>数字：</b>这一课写人数可以用 1、2、3，第三课才学写汉字数字。']),
 3: dict(name='数字和颜色', rows=[
  ('一', '复习 5 · 山村咏怀 10 · 词语 10 · 练习 {1} 5 · 练习 {2} 5 · 练习 {3} 5 · 练习 {4} 5 · 练习 {5} 10 · 练习 {6} 10 · 字卡 一到十 35 · 练习 {7} 5', '{2} {7}', '{8}', '第 1、2 天'),
  ('二', '复习 5 · 课文 30 · 练习 {9} 5 · 练习 {10} 15 · 练习 {11} 10 · 练习 {12} 10 · 练习 {13} 15 · 练习 {15} 10', '{9} {11}', '{14}', '第 3 天'),
  ('三', '复习 5 · 练习 {16} 15 · 练习 {20} 5 · 练习 {21} 10 · 练习 {23} 15 · 练习 {24} 10 · 说一说和“这一课我会” 10 · 闯关小挑战 25', '', '{17} {18} {19}；两个人都做完了，{22}；拓展阅读，拓展写作', '第 4、5 天')],
  tips=['<b>人少的班：</b>{1} 按数字站组，人不够就只数到五。活动“数字排队”也可以一个人拿两张卡。',
        '<b>别的颜色：</b>喜欢粉色、紫色的同学，您告诉他怎么说，拼音写就可以。',
        '<b>十以上的数：</b>{11} 有 十二、十五、四十，先在黑板上摆一摆：十和二是十二，四个十是四十。',
        '<b>两张卡片的彩色笔：</b>{4} {12} {13} 都要彩色笔，上课前先发好。']),
}


def later(n):
    """The read-only characters of this unit: which are written in a later unit (table V3), which never."""
    order = [f'B{b}U{u}' for b in (1, 2, 3, 4) for u in range(1, 9)]
    B = {b['type']: b for b in U[n - 1]['blocks']}
    yes, no = [], []
    for c in B['characters_core']['recognise_row']:
        w = next((k for k in order[n:] if c in PLAN[k]['core'] + PLAN[k]['choice']), None)
        (yes if w else no).append(c)
    return ''.join(yes), ''.join(no)


def unit(n):
    u, d = U[n - 1], D[n]
    B = {b['type']: b for b in u['blocks']}
    its, t = B['exercises']['items'], B['unit_test']
    opt = {i['n'] for i in its if i.get('stream') == 'L'}
    solo = {i['n'] for i in its if i.get('solo')}
    x = lambda s: re.sub(r'\{(\d+)\}', lambda m: f'<span class="num{" op" if int(m[1]) in opt else ""}">{m[1]}</span>', s)
    mins = lambda s: sum(int(k) for k in re.findall(r' (\d+)(?= ·|$)', s))
    steps = lambda s: ' '.join(f'<span class="st">{x(k)}<span class="mn">{m}′</span></span>' for k, m in re.findall(r'(\S.*?) (\d+)(?: · |$)', s))
    nums = lambda k: {int(m) for r in d['rows'] for m in re.findall(r'\{(\d+)\}', r[k])}
    assert nums(1) == {i['n'] for i in its} - opt, (n, nums(1) ^ ({i['n'] for i in its} - opt))
    assert nums(3) == opt, (n, nums(3) ^ opt)
    assert nums(2) <= solo, (n, nums(2) - solo)
    cn = '一二三'[n - 1]
    o = [f'<h1>第{cn}课《{d["name"]}》老师用：三个周六</h1>',
         '<p class="s">给一位老师，没有助教。分钟数都是估计，还没有在课堂上试过。周六 3 小时，有效教学约 2 小时，必做的做完还剩一些；其余是衔接、放松和缓冲。带：彩色铅笔、本子。'
         f'<br>练习的次序就是上课的次序。<span class="num op">{min(opt)}</span> 这样有虚线框的是拓展，谁愿意谁做；别的都是全班做。</p>',
         '<table class="plan"><colgroup><col style="width:10mm"><col><col style="width:15mm"><col style="width:21mm"><col style="width:33mm"><col style="width:22mm"></colgroup>'
         '<tr><th>周六</th><th>全班一起（按顺序，′ 是分钟）</th><th>共约</th><th>安静题</th><th>做得快的接着做</th><th>带回家</th></tr>'
         + ''.join(f'<tr><td class="c b">{r[0]}</td><td class="seq">{steps(r[1])}</td><td class="c nw">{mins(r[1])}′</td><td>{x(r[2])}</td><td>{x(r[3])}</td><td>{x(r[4])}</td></tr>' for r in d['rows'])
         + '</table>',
         '<h2>安静题清单</h2><p>' + x('孩子看了就会做，不用问老师，也不用跟同学说话：' + ' '.join('{%d}' % k for k in sorted(solo)) + '。全班做这些题的时候，您可以叫三四个同学到身边，看笔顺，听他们读。') + '</p>',
         '<h2>一个人怎么带</h2><ul>' + ''.join(f'<li>{x(k)}</li>' for k in d['tips'])]
    read = len(B['characters_core']['recognise_row']) + len(B['extension']['cards'])
    ws = ''.join(c['character'] for c in B['characters_core']['cards'])
    ex = ''.join(c['character'] for c in B['extension']['cards'])
    yes, no = later(n)
    o.append(f'<li><b>会认字：</b>{read} 个字全班都要会读，不考写，也不另外排时间，边读边认。颜色帮学生看出一个字有几块、大致先写哪块，不是准确的笔顺；黑白复印就看不出先后了。</li>')
    o.append(f'<li><b>愿意多写的同学：</b>{"、".join(ex)} 的笔顺在第 {PAGE[n]} 页，一笔一格。</li>')
    o.append('<li><b>闯关小挑战：</b>做第一、二题的时候，请学生不翻看前面的页。</li>')
    o.append(f'<li><b>不会写的字：</b>可以照书抄，也可以写拼音。“必写”的 {len(ws)} 个字，请他先不看书试一试。</li></ul>')
    o.append(f'<h2>这一课的字，以后写不写</h2><p><b>必写（{len(ws)}）：</b>{ws}<br><b>现在只认，后面的课会写：</b>{yes or "无"}<br><b>只认，不用写：</b>{no or "无"}</p>')
    o.append(f'<p><b>有时间再做：</b>活动“{e(B["activity"]["title_zh"])}”、文化、部首、拓展阅读。时间不够，先放下这些，不要赶必做题。</p>')
    o.append(f'<div class="nb"></div><div class="an"><h1>第{cn}课：听力稿和答案</h1><h2>老师读（每段读两遍）</h2>')
    for i in its:
        if i.get('script_zh'):
            o.append(f'<p><b>练习 {i["n"]}</b>　' + ' / '.join(e(z) for z in i['script_zh']) + '</p>')
    for p in t['parts']:
        if p.get('script_zh'):
            o.append(f'<p><b>闯关小挑战 {p["n"]}</b>　' + ' / '.join(f'({k}) {e(z)}' for k, z in enumerate(p['script_zh'], 1)) + '</p>')
    o.append('<h2>答案（写的句子是例子，意思对就可以）</h2>')
    ans = lambda a, start=1: '　'.join(f'({k}) {e(str(z))}' for k, z in enumerate(a, start)) if isinstance(a, list) else e(str(a))
    for i in its:
        a, k = i.get('answer'), i['n']
        if i['kind'] == 'match' and i.get('pairs'):
            s = '　'.join(f'{e(z["left"] or z["right"])}–{e(z["right"].split(" · ")[0]) if z["left"] else str(int(z["icon"][4:])) + "个点"}' for z in i['pairs'])
        elif i.get('model_first'):
            s = ans(a[1:], 2)
        elif isinstance(a, list):
            s = ans(a) if len(a) > 1 else e(str(a[0]))
        else:
            s = e(str(a))
        o.append(f'<p><b>{k}</b>　{s}</p>')
    for p in t['parts']:
        if p['kind'] == 'read_match':
            s = '　'.join(f'{e(z["left"])}–{e(z["right"])}' for z in p['pairs'])
        elif p.get('words'):
            s = ans([w['answer'] for w in p['words']])
        elif p['n'] == 5:
            s = '例如：' + ' 或 '.join(p['answer'])
        else:
            s = ans(p['answer'])
        o.append(f'<p><b>闯关小挑战 {p["n"]}</b>　{s}</p>')
    return ''.join(o) + '</div>'


css = open(os.path.join(HERE, 'teacher.css'), encoding='utf-8').read()
HTML(string=f'<html lang="zh-Hans"><style>{css}</style><title>第一到三课 老师用</title><body>' + '<div class="nb"></div>'.join(unit(n) for n in (1, 2, 3))
     + '</body></html>').write_pdf(sys.argv[1])
print('ok')
