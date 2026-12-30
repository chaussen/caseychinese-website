#!/usr/bin/env python3
"""Teacher pages for Book 1 Units 6-8 (writing table V3): plan, how one teacher runs it, listening scripts, answers.

    python3 _archive/run17_b1u6_u8/teacher678.py OUT.pdf PAGE1 PAGE2 PAGE3      (the page of each unit's 拓展字)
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
PAGE = dict(zip((6, 7, 8), sys.argv[2:5]))

D = {
 6: dict(name='好吃的', rows=[
  ('一', '复习 5 · 悯农 10 · 词语 15 · 练习 {1} 5 · 练习 {3} 10 · 练习 {4} 10 · 练习 {5} 5 · 练习 {7} 5 · 练习 {8} 10 · 字卡 吃喝水果面 30 · 练习 {9} 5 · 练习 {10} 10', '{9} {10}', '{2} {6}', '第 1 天'),
  ('二', '复习 5 · 字卡 包子可以 20 · 课文 30 · 练习 {11} 5 · 练习 {12} 5 · 练习 {13} 10 · 练习 {14} 5 · 练习 {16} 10 · 练习 {17} 15 · 练习 {19} 10', '{11} {12} {14}', '{15}', '第 2、3 天'),
  ('三', '复习 5 · 练习 {20} 10 · 练习 {22} 15 · 练习 {23} 10 · 练习 {25} 20 · 说一说和“这一课我会” 10 · 闯关小挑战 25', '{22}', '{18} {21}；两个人都做完了，{24}；拓展阅读，拓展写作', '第 4、5 天')],
  tips=['<b>第一次上课：</b>先听《悯农》，再做 {1}：看图就能指，不认识字的同学也能做。',
        '<b>忌口和过敏：</b>有的孩子不能吃鸡蛋、牛奶，有的家里不吃牛肉。说吃什么的时候让他说自己能吃的，不用解释。',
        '<b>吃和喝（{9}）：</b>汤在中文里说“喝汤”。“牛奶”“牛肉”都有“牛”，问一问为什么。',
        '<b>可以（{20}）：</b>写之前，先问答几遍“我可以喝水吗？”“可以！”。',
        '<b>不会写的字：</b>可以照书抄，也可以写拼音，您在旁边指一指就好。']),
 7: dict(name='我的教室', rows=[
  ('一', '复习 5 · 上课歌 10 · 词语 15 · 练习 {1} 5 · 练习 {2} 5 · 练习 {3} 5 · 练习 {4} 5 · 练习 {5} 10 · 练习 {7} 5 · 练习 {8} 5 · 练习 {9} 10 · 字卡 书上下中看 30 · 练习 {10} 10', '{2} {8} {9} {10}', '{6}', '第 1 天'),
  ('二', '复习 5 · 字卡 写老师在 20 · 课文 30 · 练习 {11} 5 · 练习 {12} 15 · 练习 {13} 10 · 练习 {15} 15 · 练习 {16} 10 · 练习 {17} 10', '{11}', '{14}', '第 2、3 天'),
  ('三', '复习 5 · 练习 {18} 10 · 练习 {19} 15 · 练习 {21} 10 · 练习 {22} 10 · 说一说和“这一课我会” 15 · 闯关小挑战 25', '{19}', '{20} {23}；两个人都做完了，{24} {25}；拓展阅读，拓展写作', '第 4、5 天')],
  tips=['<b>课前：</b>{3} 用一个真的书包和一支笔来做，“上面、下面、里面”一看就懂。',
        '<b>“在”有两种说法：</b>“在书包里”说哪里，“在看书”说正在做什么。{18} 之前先做几个动作让大家说。',
        '<b>没有黑板的教室：</b>白板也叫“黑板”，或者教一声“白板”。',
        '<b>九个要写的字：</b>分两次教。“看、师”笔画多，先在黑板上带着写一遍。',
        '<b>不会写的字：</b>可以照书抄，也可以写拼音，您在旁边指一指就好。']),
 8: dict(name='春节', rows=[
  ('一', '复习 5 · 元日 10 · 词语 15 · 练习 {1} 5 · 练习 {2} 5 · 练习 {3} 10 · 练习 {4} 10 · 练习 {5} 10 · 练习 {6} 5 · 练习 {7} 5 · 练习 {8} 10 · 字卡 春年节过来 30', '{7} {8}', '', '第 1 天'),
  ('二', '复习 5 · 字卡 去爷奶了 20 · 课文 30 · 练习 {9} 5 · 练习 {10} 5 · 练习 {11} 10 · 练习 {12} 10 · 练习 {16} 15 · 练习 {18} 10 · 练习 {19} 10', '{9} {10}', '{13} {14} {15}', '第 2、3 天'),
  ('三', '复习 5 · 练习 {20} 15 · 练习 {21} 10 · 练习 {22} 10 · 练习 {25} 15 · 说一说和“这一课我会” 10 · 闯关小挑战 25', '{21}', '{17} {23}；两个人都做完了，{24}；拓展阅读，拓展写作', '第 4、5 天')],
  tips=['<b>不过春节的家庭：</b>听和指照做；{21} 画自己家最热闹的一天。',
        '<b>红包：</b>用空的红纸袋，不放钱。接的时候用两只手。',
        '<b>课前备好：</b>{17} 要红纸和笔；活动“舞龙”要一块长布或者一串纸。',
        '<b>您和你：</b>{19} {20} 写给长辈用“您”，写给朋友用“你”。',
        '<b>不会写的字：</b>可以照书抄，也可以写拼音，您在旁边指一指就好。']),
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
    cn = '六七八'[n - 6]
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
            s = '　'.join(f'{e(z["left"])}–{e(z["right"])}' if z['left'] else f'图 {k_}：{e(z["right"])}' for k_, z in enumerate(i['pairs'], 1))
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
HTML(string=f'<html lang="zh-Hans"><style>{css}</style><title>第六到八课 老师用</title><body>' + '<div class="nb"></div>'.join(unit(n) for n in (6, 7, 8))
     + '</body></html>').write_pdf(sys.argv[1])
print('ok')
