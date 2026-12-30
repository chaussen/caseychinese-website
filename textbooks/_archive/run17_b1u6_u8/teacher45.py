"""Teacher pages for B1U4 (version 5) and B1U5: plan, how one teacher runs it, scripts, answers. Four A4 pages."""
import json, html, re, sys
from weasyprint import HTML
T = '/home/user/caseychinese-website/textbooks/'
U = json.load(open(T + 'content_b1.json'))['bands'][0]['units']
e = html.escape
D = {
4: dict(name='我的身体', two='第一次上表里第一个周六的全部，加上字卡 什么们（约 120 分钟）；{10} {11} {12} {13} {14} 带回家。第二次：课文、{9} {16} {18} {19} {22}、说一说、闯关小挑战（约 110 分钟）；{21} {23} 带回家画，{25} 下次开头说。班上有刚来的同学，还是用三个周六。', light='{16} {21} 的回答，写几个字就可以，不用写整句。闯关小挑战第二题写不完四句，先写两句也算过。', rows=[
 ("一", "复习 10 · 身体歌 10 · 词语 10 · 练习 {1} 10 · 练习 {2} 5 · 字卡 头手大小长很 30 · 练习 {3} 5 · 练习 {4} 10 · 练习 {6} 10 · 练习 {7} 10", "110", "{2} {3}", "{5} {8}，再写 颜毛位只耳", "第 1 天"),
 ("二", "复习上次的字 5 · 字卡 什么们 10 · 课文 30 · 练习 {9} 10 · 练习 {10} 10 · 练习 {11} 5 · 练习 {12} 5 · 练习 {13} 5 · 练习 {14} 20", "100", "{10} {11} {12} {13}", "{15} {17}", "第 2、3、4 天"),
 ("三", "复习上次的字 5 · 练习 {16} 15 · 练习 {18} 5 · 练习 {19} 第二、第三句 10 · 练习 {21} 画轮廓、说答案 10 · 练习 {22} 5 · 练习 {23} 只画轮廓 10 · 说一说和练习 {25} 20 · 闯关小挑战 25", "105", "{23}", "{24}；两个人都做完了，一起演 {20}；拓展阅读，拓展写作", "第 5 天，{21} {23} 涂颜色，{21} 的答案，{19} 第四句，还有“这一课我会”")],
 tips=['<b>第三个周六：</b>{21} 和 {23} 课内只画轮廓，每个地方点一点颜色，{25} 就能说颜色了。涂满颜色、写 {21} 的答案和 {19} 的第四句，都带回家做。',
  '<b>第一次来的同学：</b>没学过前面的字，也能做 {1} 和 {2}。以后他可以做 {3}，在字卡上描“大、小、手”，跟大家一起听 {6} {9} {22}，画 {23}。',
  '<b>会认字：</b>23 个字全班都要会读，不考写，也不另外排时间，边读边认。颜色帮学生看出一个字有几块、大致先写哪块，不是准确的笔顺；黑白复印就看不出先后了。必做题里要写到的，看着抄就可以。',
  '<b>愿意多写的同学：</b>颜毛位只耳 的笔顺在第 79 页，一笔一格。',
  '<b>闯关小挑战：</b>两页是对着的，做第一、二题时把右边一页盖住。',
  '<b>不会写的字：</b>可以照书抄，也可以写拼音。“必写”的九个字，请他先不看书试一试。',
  '<b>部首“口”：</b>看到有“口”的字，可以问一句：“这个字和嘴有没有关系？”',
  '<b>做得慢、做得快：</b>没做完的安静题带回家；做得快的做拓展，不进下一课，全班一直在同一课。'],
 more='活动“大家画一个怪物”（15 分钟）、文化、部首、拓展阅读。时间不够，先放下这些，不要赶必做题。'),
5: dict(name='动物朋友', two='第一次上表里第一个周六的全部，加上字卡 他她这那（约 120 分钟）；{10} {11} {12} {13} {14} 带回家。第二次：{8}、课文、{16} {17} {18} {21} {23}、闯关小挑战（约 110 分钟）；{25} 带回家写，{22} {26} 下次开头说。班上有刚来的同学，还是用三个周六。', light='{16} {18} 读过课文就能自己写（约 20 分钟，您可以看字、听读），写几个字就可以，不用写整句。闯关小挑战第二题写不完四句，先写两句也算过。', rows=[
 ("一", "复习 10 · 咏鹅 10 · 词语 15 · 练习 {1} 5 · 练习 {2} 5 · 字卡 马牛朋友爱 25 · 练习 {3} 5 · 练习 {4} 5 · 练习 {5} 5 · 练习 {6} 10 · 练习 {7} 5", "100", "{2} {3} {5}", "写 鱼狗猫鸟", "第 1 天"),
 ("二", "复习上次的字 5 · 字卡 他她这那 20 · 练习 {8} 10 · 课文 30 · 练习 {10} 10 · 练习 {11} 5 · 练习 {12} 5 · 练习 {13} 15 · 练习 {14} 5", "105", "{10} {11} {12} {14}", "{9}（两个人都做完了一起玩） {15}", "第 2、3、4 天"),
 ("三", "复习上次的字 5 · 练习 {16} 10 · 练习 {17} 5 · 练习 {18} 10 · 练习 {21} 15 · 练习 {22} 5 · 练习 {23} 5 · 练习 {25} 15 · 说一说和练习 {26} 15 · 闯关小挑战 25", "110", "{16} {18}，写短的回答", "{19} {20}；两个人都做完了，一起玩 {24}；拓展阅读，拓展写作", "第 5 天，{16} {18} 没写完的答案，还有“这一课我会”")],
 tips=['<b>他、她、它：</b>三个字读音一样，都是 tā。先问“是男孩、女孩，还是动物？”，再写。',
  '<b>这、那：</b>指近的说“这”，指远的说“那”。做 {8} 的时候，请学生真的用手指。',
  '<b>闯关小挑战：</b>两页是对着的。做第一、二题的时候，请学生把右边一页盖住，右页上有几个要写的字。',
  '<b>会认字：</b>21 个字全班都要会读，不考写，也不另外排时间，边读边认。颜色帮学生看出一个字有几块、大致先写哪块，不是准确的笔顺；黑白复印就看不出先后了。必做题里要写到的，看着抄就可以。',
  '<b>愿意多写的同学：</b>鱼狗猫鸟 的笔顺在第 104 页，草院慢 的在第 121 页，一笔一格。',
  '<b>咏鹅：</b>三个“鹅”拖长一点，像鹅叫。<b>部首“犭”：</b>看到有“犭”的字，可以问一句：“这个字跟动物有没有关系？”',
  '<b>第一次来的同学：</b>可以做 {1} 和 {2}，在字卡上描“马、牛”，跟大家一起听 {6} {21} {23}。',
  '<b>不会写的字：</b>可以照书抄，也可以写拼音。“必写”的九个字，请他先不看书试一试。'],
 more='活动“十二只动物来比一比”（15 分钟）、文化、部首、拓展阅读。时间不够，先放下这些，不要赶必做题。')}


def unit(n):
    u = U[n - 1]; d = D[n]
    B = {b['type']: b for b in u['blocks']}
    its = B['exercises']['items']; t = B['unit_test']; o = []
    opt = {i['n'] for i in its if i['stream'] == 'L'}; solo = {i['n'] for i in its if i.get('solo')}
    x = lambda s: re.sub(r'\{(\d+)\}', lambda m: f'<span class="num{" op" if int(m[1]) in opt else ""}">{m[1]}</span>', s)
    steps = lambda s: ' '.join(f'<span class="st">{x(k)}<span class="mn">{m}′</span></span>' for k, m in re.findall(r'(\S.*?) (\d+)(?: · |$)', s))
    for r in d['rows']:
        s = sum(int(k) for k in re.findall(r' (\d+)(?= ·|$)', r[1])); assert s == int(r[2]), (n, r[0], s)
    num = lambda k: {int(m) for r in d['rows'] for m in re.findall(r'\{(\d+)\}', r[k])}
    must = [int(m) for r in d['rows'] for m in re.findall(r'\{(\d+)\}', r[1])]
    assert sorted(must) == sorted(i['n'] for i in its if i['n'] not in opt), must
    assert num(4) == opt, num(4) ^ opt
    o.append(f'<h1>第{"一二三四五"[n - 1]}课《{d["name"]}》老师用：三个周六，或者两个周六</h1>')
    o.append('<p class="s">给一位老师，没有助教。分钟数都是估计，还没有在课堂上试过。周六 3 小时，有效教学约 2 小时，必做的做完还剩 10 到 20 分钟；其余是衔接、放松和缓冲。带：彩色铅笔、本子。'
             '<br>练习的次序就是上课的次序。<span class="num op">' + str(min(opt)) + '</span> 这样有虚线框的是拓展，谁愿意谁做；别的都是全班做。</p>')
    o.append('<table class="plan"><colgroup><col style="width:10mm"><col><col style="width:15mm"><col style="width:21mm"><col style="width:33mm"><col style="width:33mm"></colgroup><tr><th>周六</th><th>全班一起（按顺序，′ 是分钟）</th><th>共约</th><th>安静题</th><th>做得快的接着做</th><th>带回家</th></tr>'
             + ''.join(f'<tr><td class="c b">{r[0]}</td><td class="seq">{steps(r[1])}</td><td class="c nw">{r[2]}′</td><td>{x(r[3])}</td><td>{x(r[4])}</td><td>{x(r[5])}</td></tr>' for r in d['rows']) + '</table>')
    o.append('<p><b>两个周六上完：</b>' + x(d['two']) + '</p>')
    o.append('<h2>安静题清单</h2><p>' + x('孩子看了就会做，不用问老师，也不用跟同学说话：' + ' '.join('{%d}' % k for k in sorted(solo)) + '。全班做这些题的时候，您可以叫三四个同学到身边，看笔顺，听他们读。') + '</p>')
    o.append('<h2>一个人怎么带</h2><ul>' + ''.join(f'<li>{x(k)}</li>' for k in d['tips'])
             + f'<li><b>轻轻地写：</b>{x(d["light"])}</li></ul>')
    o.append(f'<p><b>有时间再做：</b>{d["more"]}</p>')
    o.append('<div class="nb"></div><div class="an"><h1>第' + '一二三四五'[n - 1] + '课：听力稿和答案</h1><h2>老师读（每段读两遍）</h2>')
    for i in its:
        if i.get('script_zh'): o.append(f'<p><b>练习 {i["n"]}</b>　' + ' / '.join(e(z) for z in i['script_zh']) + '</p>')
    for p in t['parts']:
        if p.get('script_zh'): o.append(f'<p><b>闯关小挑战 {p["n"]}</b>　' + ' / '.join(f'({k}) {e(z)}' for k, z in enumerate(p['script_zh'], 1)) + '</p>')
    o.append('<h2>答案（写的句子是例子，意思对就可以）</h2>')
    ans = lambda a, start=1: '　'.join(f'({k}) {e(str(z))}' for k, z in enumerate(a, start)) if isinstance(a, list) else e(str(a))
    look = {4: '二 七 八 九 十', 5: '什 们 体 位'}[n]
    o.append(f'<p><b>复习“想一想”</b>　{look}</p>')
    sp = {(4, 10): '三画 大小么　四画 手长什　五画 头们　九画 很', (4, 23): '看学生的画。自己写：头、手', (4, 8): '这是我的左手……（用左手写字的同学写“右手”）',
          (5, 10): '(1) 马 牛　(2) 他 她　(3) 友 爱　(4) 朋　(5) 这　(6) 那。同一行里先写哪个都可以', (5, 9): '猜到就说“我知道！你是……！”，猜不到说“我不知道。”',
          (5, 20): '看学生的画：老虎大，尾巴长；小猪小，鼻子大，尾巴小；小老鼠在老虎的头上。名字自己起', (5, 24): '照自己想的动物回答', (5, 7): '妈、马、马、妈、马、妈'}
    for i in its:
        a = i['answer']; k = i['n']
        if (n, k) in sp: s = sp[n, k]
        elif n == 4 and k == 1: s = '只做有“老师说”的：' + '、'.join(a)
        elif i['kind'] == 'match': s = '　'.join(f'{e(z["left"])}–{e(z["right"].split(" · ")[0])}' for z in i['pairs'])
        elif n == 4 and k == 15: s = ans([a[1] + '（头发）', a[2] + '（脚）'], 2)
        elif i.get('model_first'): s = ans(a[1:], 2) + ('<br>也对：(2) 你叫什么名字？　(3) 这是谁的手？' if (n, k) == (4, 14) else '')
        elif n == 4 and k == 6: s = e('；'.join(a))
        elif n == 4 and k == 7: s = '　'.join(f'({j}) ' + ('例如（按班里实际情况）：' if j == 3 else '') + e(z) for j, z in enumerate(a, 1))
        elif n == 4 and k == 17: s = ans(a) + '<br>' + e(i['answer_note']['zh'])
        else: s = ans(a) if isinstance(a, list) and len(a) > 1 else e(a[0] if isinstance(a, list) else str(a))
        o.append(f'<p><b>{k}</b>　{s}</p>')
    also = {4: {3: '（也对：你叫什么名字？）', 4: '（也对：大家好！）'}, 5: {4: '（也对：它是什么？）'}}[n]
    for p in t['parts']:
        if p['kind'] == 'read_match': s = '　'.join(f'{e(z["left"])}–{e(z["right"])}' for z in p['pairs'])
        elif p.get('words'): s = ans([w['answer'] for w in p['words']])
        elif p['n'] == 5: s = '例如：' + ' 或 '.join(p['answer']) + '（写在这一页下面，没有格子）'
        elif p['n'] == 2: s = ans([z + also.get(k, '') for k, z in enumerate(p['answer'], 1)])
        else: s = ans(p['answer'])
        o.append(f'<p><b>闯关小挑战 {p["n"]}</b>　{s}</p>')
    return ''.join(o) + '</div>'


import os
css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'teacher.css'), encoding='utf-8').read()
HTML(string=f'<html lang="zh-Hans"><style>{css}</style><title>第四、五课 老师用</title><body>' + unit(4) + '<div class="nb"></div>' + unit(5) + '</body></html>').write_pdf(sys.argv[1])
