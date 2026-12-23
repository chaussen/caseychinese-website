#!/usr/bin/env python3
"""Book 1 · round 3 prompts (24 Dec 2026): the pictures the run 4–5 content rebuild added to the manifest
that no earlier pack covered. Reuses build_sheets.py's prompt pieces; prompts name pictures by their file
names in the Drive folder Book1-Chinese-Textbook-Illustrations, where Gemini reads them.

Not here, because they are made in code or from art already finished (make_extras.py):
b1_u03_ex07_bar_chart, b1_u07_ex07_plan, b1_u07_ex12_plan (exact diagrams), b1_u05_ex07_animals (four
finished picture cards), b1_u06_ex08_kele_cola (the cola card).

usage: python3 build_round3.py ../illustrations/manifest.json OUT_DIR   (writes ROUND3_PROMPTS.md, sheets_round3.json)
"""
import json, re, sys, os

man = json.load(open(sys.argv[1])); out = sys.argv[2]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_sheets.py')).read()
exec(src[:src.index('# --- layout ---')])          # man, imgs, G, STYLE_NEG, NT, char2ref, parts

REF_FILE = {'ref_mingming': 'ref_mingming.jpeg', 'ref_xiaohong': 'ref_xiaohong.jpeg', 'ref_wenwen': 'ref_wenwen.jpeg',
            'ref_wang_laoshi': 'ref_wang_laoshi.jpg', 'ref_mingming_family': 'ref_mingming_family_v2.jpg',
            'ref_xiaohong_family': 'ref_xiaohong_family.jpeg', 'ref_classmates': 'ref_classmates.jpeg',
            'ref_animals': 'ref_animals.jpeg'}
STYLE_GUIDE = 'b1_u01_opener_v3.jpg'
CARD_GUIDE = 'cards_u06.jpeg'
S = [
    dict(sheet='b1_cover', ids=['b1_cover'], grid=[1, 1], aspect='1:1'),
    dict(sheet='cards_u01_u04', ids=['b1_u01_card_nihao', 'b1_u01_card_laoshihao', 'b1_u01_card_tongxuemenhao', 'b1_u01_card_zaoshanghao',
                                     'b1_u01_card_zaijian', 'b1_u04_card_xiaoxin', 'b1_u04_card_shouzu', 'b1_u04_card_xinlixiang'],
         grid=[3, 3], aspect='1:1', panel='1:1'),
    dict(sheet='cards_u06b', ids=['b1_u06_card_yu_fishdish', 'b1_u06_card_shui_water', 'b1_u06_card_pisa_pizza', 'b1_u06_card_kafei_coffee',
                                  'b1_u06_card_qiaokeli_chocolate', 'b1_u06_card_kele_cola', 'b1_u06_card_sanmingzhi_sandwich',
                                  'b1_u06_card_hanbaobao_hamburger'], grid=[3, 3], aspect='1:1', panel='1:1'),
    dict(sheet='wide9_01', ids=['b1_u04_ex02_old_drawings', 'b1_u05_ex03_old_drawings'], grid=[2, 1], aspect='1:1', panel='9:4'),
    dict(sheet='wide9_02', ids=['b1_u04_ex05_compare', 'b1_u04_ex09_monsters'], grid=[2, 1], aspect='1:1', panel='9:4'),
    dict(sheet='wide9_03', ids=['b1_u07_ex04_where', 'b1_u07_ex05_desks'], grid=[2, 1], aspect='1:1', panel='9:4'),
    dict(sheet='wide9_04', ids=['b1_u08_ex02_photos', 'b1_u08_ex07_sequence'], grid=[2, 1], aspect='1:1', panel='9:4'),
    dict(sheet='half_11', ids=['b1_u02_ex06_xiaohong_family', 'b1_u04_ex04_body', 'b1_u08_ex02_map'], grid=[2, 2], aspect='4:3', panel='4:3'),
]
POS = {(1, 1): ['the single image'], (2, 1): ['top', 'bottom'], (2, 2): ['top-left', 'top-right', 'bottom-left', 'bottom-right'],
       (3, 3): ['top-left', 'top-centre', 'top-right', 'middle-left', 'centre', 'middle-right', 'bottom-left', 'bottom-centre', 'bottom-right']}
NAT = "no flags, maps or emblems that label anyone's nationality"
LESSONS = ('Keep it sparse like the Book 1 pictures: plain rice-paper background, the setting suggested with a few strokes. '
           'People are modern Melbourne children and adults in today\'s clothes. Give every face, neck and hand a pale flat wash in that '
           'person\'s own skin tone, never paper-white.')

md = ['# Book 1 · picture prompts, round 3 (24 Dec 2026)\n',
      'The pictures that the content rebuild added and no earlier prompt covered. Every prompt names its pictures by file name in the '
      'Drive folder Book1-Chinese-Textbook-Illustrations, where Gemini reads them. A copy sits there as `PROMPTS_Book1_round3`.\n',
      'Five more are made without Gemini: the bar chart and the two classroom plans are drawn as exact diagrams, the four-animal strip is put '
      'together from the Unit 5 picture cards, and the Unit 6 cola exercise reuses the cola card.\n']
for k, s in enumerate(S, 1):
    g = tuple(s['grid']); ids = s['ids']
    chars = []
    for i in ids:
        for c in imgs[i]['characters']:
            if c not in chars:
                chars.append(c)
    uses = sorted({REF_FILE[char2ref[c]] for c in chars if c in char2ref and char2ref[c] in REF_FILE})
    guide = CARD_GUIDE if s.get('panel') == '1:1' else STYLE_GUIDE
    uses.append(guide)
    if g == (1, 1):
        fr, _, sc = parts(imgs[ids[0]])
        head = G + ' ' + fr
        body = 'Scene: ' + sc
    else:
        n = g[0] * g[1]
        head = (G + f' One sheet containing {len(ids)} separate illustrations laid out in a grid of {g[0]} rows by {g[1]} columns'
                f' of equal-sized panels, each panel exactly {s["panel"]} in shape, separated by plain pure-white gutters about 3% of the sheet width,'
                ' with a white margin around the outside. Each panel is a complete, self-contained picture with its own background; nothing crosses'
                ' from one panel into another. No panel numbers, no captions, no frames or borders drawn around panels.'
                ' All panels share the same style, palette and character designs.')
        if len(ids) < n:
            head += f' The remaining {n - len(ids)} panel position(s) at the end stay empty plain white.'
        body = '\n\n'.join(f'Panel {p}: {parts(imgs[i])[0]} {parts(imgs[i])[2]}'.replace('  ', ' ') for p, i in zip(POS[g], ids))
    sty = f'Match the drawing style of {guide} from the Drive folder: the same brushwork, washes and amount of empty paper.'
    casts = []
    for i in ids:
        for c in parts(imgs[i])[1].split('; '):
            if c and c not in casts:
                casts.append(c)
    refs = [u for u in uses if u != guide]
    cast = (('Characters (read ' + ', '.join(refs) + ' from the Drive folder and match them exactly): ') if refs else 'Characters: ') + '; '.join(casts) + '.' if casts else ''
    avoid, natflag = [], False
    for p, i in zip(POS[g], ids):
        items = [a for a in imgs[i]['must_not_show'] if a != NAT]
        natflag |= len(items) != len(imgs[i]['must_not_show'])
        if items:
            avoid.append('; '.join(items) if len(ids) == 1 else f'{p} panel: ' + '; '.join(items))
    if natflag:
        avoid.append(NAT)
    txt = '\n\n'.join(t for t in [head, sty, cast, body, LESSONS if casts else '', 'Avoid: ' + STYLE_NEG + '.',
                                   ('Must not show: ' + ' | '.join(avoid) + '.') if avoid else '', NT] if t)
    s['prompt'] = txt; s['uses'] = uses
    md.append(f"### R3-{k} · save as `{s['sheet']}.jpg`\nAspect {s['aspect']} · grid {g[0]}×{g[1]} · pictures: {', '.join(ids)}\n"
              f"Uses: {', '.join('`' + u + '`' for u in uses)}\n\n```text\n{txt}\n```\n")
json.dump(dict(sheets=S), open(os.path.join(out, 'sheets_round3.json'), 'w'), indent=1, ensure_ascii=False)
open(os.path.join(out, 'ROUND3_PROMPTS.md'), 'w').write('\n'.join(md))
for s in S:
    print(s['sheet'], s['aspect'], len(s['ids']), len(s['prompt']), s['uses'])
