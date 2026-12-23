#!/usr/bin/env python3
"""Book 4 Gemini sheet prompts (run 7, 23 Dec 2026): the ageing test.

Reads ../illustrations/manifest.json and writes sheets.json, SHEET_PROMPTS.md and index.html beside this file.
Book 4's reference sheets are made FROM Book 1's finished sheets, seven years older, so the
same people are recognisable from the youngest book to the oldest. An extra sheet, age_ladder, puts
Mingming and Xiaohong at 8, 10, 12 and 15 side by side: the anchor for Books 2 and 3 later.

Prompts name pictures by their file names in John's Drive folder Book1-Chinese-Textbook-Illustrations, where Gemini reads
them: Book 1's files, and the names this pack asks him to save Book 4's sheets under (<sheet>.jpg).

Usage: python3 build_sheets.py   (no arguments; run from anywhere)
"""
import json, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
man = json.load(open(os.path.join(HERE, '..', 'illustrations', 'manifest.json'), encoding='utf-8'))
G0 = man['global_style'].strip()
NT = man['no_text_clause'].strip()
imgs = {x['id']: x for x in man['images']}
refs = {r['id']: r for r in man['reference_sheets']}
char2ref = {}
for r in man['reference_sheets']:
    for c in r['characters']:
        char2ref.setdefault(c, r['id'])

# Book 1 sheets in Drive (the youngest look) that each Book 4 sheet ages from
B1 = {
    'ref_b4_mingming': ['ref_mingming.jpeg'],
    'ref_b4_xiaohong': ['ref_xiaohong.jpeg'],
    'ref_b4_wang_laoshi': ['ref_wang_laoshi.jpg'],
    'ref_b4_mingming_family': ['ref_mingming_family_v2.jpg'],
    'ref_b4_supporting': ['ref_classmates.jpeg', 'ref_xiaohong_family.jpeg'],
}
AGE = {
    'ref_b4_mingming': 'the boy on ref_mingming.jpeg (Book 1\'s Mingming, 8 years old)',
    'ref_b4_xiaohong': 'the girl on ref_xiaohong.jpeg (Book 1\'s Xiaohong, 8 years old)',
    'ref_b4_wang_laoshi': 'the teacher on ref_wang_laoshi.jpg (Book 1\'s Ms Wang, early forties)',
    'ref_b4_mingming_family': 'Dad, Mum, the older brother, Mingming and little Xiaoming on ref_mingming_family_v2.jpg (Book 1\'s line-up; leave out the grandparents and Auntie, who are not on this sheet)',
    'ref_b4_supporting': 'the four classmates on ref_classmates.jpeg and Xiaohong\'s mum on ref_xiaohong_family.jpeg (Book 1)',
}
J = lambda r: r + '.jpg'   # the name each Book 4 sheet is saved under in the Drive folder

STYLE_NEG = ('soft watercolour blur, airbrush, glossy digital painting, smooth gradients, 3D shading, rim light, bokeh, '
             'highly detailed background, full detailed rooms, cute big-eyed cartoon, anime, chibi, pastel kawaii, generic AI illustration look')
# What Book 1's rounds taught (review of 22-23 Dec 2026)
LESSONS = ('Keep it sparse like the Book 1 pictures: plain rice-paper background, the setting suggested with a few strokes, '
           'no fully drawn rooms, windows or shelves. The people are modern Melbourne teenagers and adults in today\'s clothes '
           '(old Chinese clothing only where the scene itself is set in the past). Give every face, neck and hand a pale flat wash '
           'in that person\'s own skin tone, never paper-white, and paint hair in its own colour, so that who is who reads at a glance. '
           'Keep each person exactly as on their reference sheet: same face, hair, signature colours and height order.')


def parts(x):
    p = x['prompt'].replace(G0, '').replace(NT, '').strip()
    m = re.search(r'Characters \(draw exactly as described\):(.*?)(?= Scene:)', p, re.S)
    cast = m.group(1).strip().rstrip('.') if m else ''
    framing = p.split(' Characters (')[0].split(' Scene:')[0].strip()
    scene = p.split('Scene:', 1)[1].strip() if 'Scene:' in p else ''
    return framing, cast, scene


S = []


def sheet(name, ids, grid, aspect, kind, note=''):
    S.append(dict(sheet=name, ids=ids, grid=grid, aspect=aspect, kind=kind, note=note))


for r in man['reference_sheets']:
    sheet(r['id'], [r['id']], [1, 1], '4:3', 'reference')
sheet('age_ladder', ['age_ladder'], [1, 1], '16:9', 'ladder', 'not a book picture: the anchor for Books 2 and 3')
sheet('b4_cover', ['b4_cover'], [1, 1], '1:1', 'single')
order = sorted(man['images'], key=lambda x: x['order'])
for x in order:
    if x['placement'] == 'opener':
        sheet(x['id'], [x['id']], [1, 1], '16:9', 'single', 'crop to 2:1 (the slot); keep the top and bottom twelfth free of faces')
rest = [x['id'] for x in order if x['placement'] in ('scene', 'inset')]
for k in range(0, len(rest), 4):
    chunk = rest[k:k + 4]
    if len(chunk) == 1:
        sheet(chunk[0], chunk, [1, 1], '4:3', 'single')
    else:
        sheet('b4_half_%02d' % (k // 4 + 1), chunk, [2, 2], '4:3', 'grid')

POS = {(1, 1): ['the single image'], (2, 2): ['top-left', 'top-right', 'bottom-left', 'bottom-right']}
NAT = "no flags, maps or emblems that label anyone's nationality"
STYLE_GUIDE = 'b1_u01_opener_v2.jpg'   # Book 1's best finished scene: the style to match

for s in S:
    g = tuple(s['grid']); ids = s['ids']
    if s['kind'] == 'reference':
        r = refs[ids[0]]
        body = r['prompt'].replace(G0, '').replace(NT, '').strip()
        body = body.replace("Same face as Book 1's", 'Same face as').strip()
        txt = '\n\n'.join([
            G0,
            f'Read the Book 1 sheet from the Drive folder and draw {AGE[ids[0]]} seven years later, as the same people: keep each face, the eye shape, the hair colour and parting, '
            'skin tone and signature colours exactly as on that sheet; change only age, height, body proportions and clothes. '
            'Teenagers are about seven heads tall, adults keep their build and gain a little grey.',
            body,
            LESSONS,
            'Avoid: ' + STYLE_NEG + '.',
            NT])
        att = B1[ids[0]]
    elif s['kind'] == 'ladder':
        txt = '\n\n'.join([
            G0.replace('Teenagers drawn simply and naturally, about seven heads tall', 'Children and teenagers drawn simply and naturally'),
            'Wide 16:9 age line-up on plain rice-paper white, no setting. Two rows. Top row: Mingming at 8, 10, 12 and 15, standing side by side, full length, '
            'facing the viewer, feet on one ground line so the growth shows. Bottom row: Xiaohong at the same four ages, the same way. '
            'Read these from the Drive folder: age 8 is exactly the child on ref_mingming.jpeg and ref_xiaohong.jpeg; age 15 is exactly the teenager on ref_b4_mingming.jpg and ref_b4_xiaohong.jpg. '
            'Ages 10 and 12 are the steps between: the same face, hair and signature colours throughout, growing taller and leaner '
            '(about five heads tall at 8, six at 10 and 12, seven at 15). '
            'Mingming: mixed Chinese and Anglo-Australian, light warm-tan skin, short straight dark-brown hair with a small tuft at the crown, '
            'a yellow T-shirt (sunny yellow at 8, mustard at 15) with navy, green backpack. '
            'Xiaohong: Chinese, light-golden skin, very long straight black hair (loose at 8 and 10, in a low ponytail at 12 and 15), '
            'one small red clip above her left ear at every age, red cardigan or jacket with white and denim.',
            LESSONS,
            'Avoid: ' + STYLE_NEG + '.',
            NT])
        att = ['ref_mingming.jpeg', 'ref_xiaohong.jpeg', J('ref_b4_mingming'), J('ref_b4_xiaohong')]
    else:
        chars = []
        for i in ids:
            for c in imgs[i]['characters']:
                if c not in chars:
                    chars.append(c)
        att = sorted({J(char2ref[c]) for c in chars if c in char2ref})
        casts = []
        for i in ids:
            for c in parts(imgs[i])[1].split('; '):
                if c and c not in casts:
                    casts.append(c)
        if g == (1, 1):
            fr, _, sc = parts(imgs[ids[0]])
            if s['note'].startswith('crop'):
                fr = fr.replace('Wide 2:1 landscape image', 'Wide 16:9 landscape image (it is cut to 2:1, so keep the top and bottom twelfth free of faces)')
            head = G0 + ' ' + fr
            body = 'Scene: ' + sc
        else:
            n = g[0] * g[1]
            head = (G0 + f' One sheet containing {len(ids)} separate illustrations in a grid of {g[0]} rows by {g[1]} columns of equal-sized panels,'
                    ' each panel exactly 4:3, separated by plain pure-white gutters about 3% of the sheet width, with a white margin around the outside.'
                    ' Each panel is a complete, self-contained picture; nothing crosses from one panel into another.'
                    ' No panel numbers, no captions, no frames or borders drawn around panels. All panels share the same style, palette and character designs.')
            if len(ids) < n:
                head += f' The remaining {n - len(ids)} panel position(s) at the end stay empty plain white.'
            lines = []
            for p, i in zip(POS[g], ids):
                fr, _, sc = parts(imgs[i])
                lines.append(f'Panel {p}: {fr} {sc}'.replace('  ', ' '))
            body = '\n\n'.join(lines)
        cast = ('Characters (read the reference sheets ' + ', '.join(att) + ' from the Drive folder and match them exactly): ' + '; '.join(casts) + '.') if casts else ''
        avoid, natflag = [], False
        for p, i in zip(POS[g], ids):
            items = [a for a in imgs[i].get('must_not_show', []) if a != NAT]
            natflag |= len(items) != len(imgs[i].get('must_not_show', []))
            if items:
                avoid.append('; '.join(items) if len(ids) == 1 else f'{p} panel: ' + '; '.join(items))
        if natflag:
            avoid.append(NAT)
        att = att + [STYLE_GUIDE]
        sty = f'Match the drawing style of {STYLE_GUIDE} from the Drive folder (Book 1): the same brushwork, washes and amount of empty paper.'
        txt = '\n\n'.join(t for t in [head, sty, cast, body, LESSONS if chars else '', 'Avoid: ' + STYLE_NEG + '.',
                                       ('Must not show: ' + ' | '.join(avoid) + '.') if avoid else '', NT] if t)
    s['prompt'] = txt
    s['attach'] = att

json.dump(dict(sheets=S), open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1, ensure_ascii=False)

n_pics = sum(len(s['ids']) for s in S if s['kind'] in ('single', 'grid'))
STEPS = [
    '<b>Purpose:</b> test how the cast ages across the series. Book 1 (age 8) is the youngest look, Book 4 (age 15) the oldest; Books 2 and 3 will sit between them.',
    '<b>Reference sheets first, from Book 1.</b> Make the 5 <code>ref_b4_</code> sheets one at a time; each prompt names the Book 1 sheet it ages from. Keep the best try and save it in the Drive folder under its name (for example <code>ref_b4_mingming.jpg</code>), because every later prompt reads it from there.',
    '<b>Then the age ladder.</b> <code>age_ladder</code> puts Mingming and Xiaohong at 8, 10, 12 and 15 side by side. It is not a book picture: it shows whether the ageing works and becomes the guide for Books 2 and 3.',
    '<b>Then the cover, the 8 openers, the 6 picture sheets and the last single picture.</b> Each prompt names the reference sheets it reads, and <code>b1_u01_opener_v2.jpg</code> as the style to match.',
    '<b>Set the aspect ratio</b> shown on each sheet before you send (openers 16:9; Gemini has no 2:1, and the book cuts it). Use the highest resolution offered.',
    '<b>Check before keeping:</b> same faces as the reference sheets, skin tones that read, today\'s clothes, a sparse background, and no writing anywhere. If one panel is wrong, ask Gemini to redo that panel only.',
    '<b>Save</b> each file under the name shown (for example <code>b4_half_03.jpg</code>) in the same Drive folder, and tell me; I check them before anything goes into the book.',
]
md = ['# Book 4 · Gemini sheet prompts (Nano Banana Pro) · ageing test\n', 'Page with copy buttons: https://claude.ai/artifact/57fdtRVPcLySq3SwnAtsW4\n',
      'Every prompt names its pictures by file name in the Drive folder Book1-Chinese-Textbook-Illustrations, where Gemini reads them. A copy of this file sits there as `PROMPTS_Book4_ageing_pack`.\n',
      f'{len(S)} prompts: 5 reference sheets aged from Book 1, 1 age ladder, then {n_pics} book pictures (cover, 8 openers, 25 scenes and insets on 6 sheets of four and 1 single).\n']
for k, t in enumerate(STEPS, 1):
    md.append(f'{k}. ' + re.sub(r'</?(b|code)>', lambda m_: '**' if 'b' in m_.group(1) else '`', t))
md.append('')
for k, s in enumerate(S, 1):
    md.append(f"## {k}. {s['sheet']}\nAspect: {s['aspect']} · grid {s['grid'][0]}×{s['grid'][1]} · panels: {', '.join(s['ids'])}"
              + (f" · {s['note']}" if s['note'] else '') + f"\nSave as: {s['sheet']}.jpg · reads: {', '.join(s['attach']) or 'nothing'}\n\n```text\n{s['prompt']}\n```\n")
open(os.path.join(HERE, 'SHEET_PROMPTS.md'), 'w', encoding='utf-8').write('\n'.join(md))

# index.html: same page as Book 1's sheet pack, Book 4's band colour (黛 #833A7B)
tpl = open(os.path.join(HERE, '..', '..', 'book1', 'gemini_sheets', 'index.html'), encoding='utf-8').read()
head = tpl[:tpl.find('<header>')].replace('Book 1 Gemini sheet prompts', 'Book 4 Gemini sheet prompts').replace('--acc:#c0392b', '--acc:#833A7B')
head = head.replace("children's Chinese textbook", "senior Chinese textbook").replace("which character reference sheets to attach", "which reference pictures it reads")
tail = tpl[tpl.find('const K='):].replace('Attach: ', 'Reads from Drive: ')
data = [dict(n=s['sheet'], a=s['aspect'], g=s['grid'], ids=s['ids'], att=s['attach'], p=s['prompt']) for s in S]
for d in data: d['a'] += ' · save as ' + d['n'] + '.jpg'
page = (head + '<header><h1>Book 4 picture sheets for Gemini</h1><p>The ageing test: the same cast as Book 1, seven years on. '
        f'{len(S)} prompts with copy buttons and a checklist. Nothing here goes into the book until you have checked it.</p></header>\n<main>\n<ol class="steps">'
        + ''.join(f'<li>{t}</li>' for t in STEPS) + '</ol>\n<div class="bar"><b id="cnt"></b><button class="ghost" id="reset">Clear ticks</button></div>\n<div id="list"></div>\n</main>\n'
        + '<script>\n{\nconst S=' + json.dumps(data, ensure_ascii=False) + ';\n' + tail.replace("'b1sheets-done'", "'b4sheets-done'"))
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(page)
print(len(S), 'prompts;', n_pics, 'book pictures')
for s in S:
    print(s['sheet'], s['aspect'], len(s['ids']), len(s['prompt']), s['attach'])
