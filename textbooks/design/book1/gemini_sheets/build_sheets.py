import json, re, sys, collections
man = json.load(open(sys.argv[1])); out = sys.argv[2]
G0 = man['global_style'].strip(); G = G0; NT = man['no_text_clause'].strip()
imgs = {x['id']: x for x in man['images']}
refs = {r['id']: r for r in man['reference_sheets']}
STYLE = ("Minimalist illustration in the style of a mainland Chinese primary-school textbook, with the quiet feel of Chinese ink-and-wash painting (水墨淡彩, 白描): "
 "confident brush-ink outlines that vary in thickness, very few details, simple rounded shapes, flat pale washes of traditional mineral colours "
 "(soft indigo, pale ochre, cinnabar red, celadon green, light ink grey) on plain rice-paper white, lots of empty space (留白), backgrounds suggested "
 "with a few strokes or left blank. Children drawn simply and naturally, about five heads tall, small calm features, dot-like eyes, no blush gradients. "
 "Hand-painted, printed-book look; not digital, not glossy.")
STYLE_NEG = ("soft watercolour blur, airbrush, glossy digital painting, smooth gradients, 3D shading, rim light, bokeh, highly detailed background, "
 "cute big-eyed cartoon, anime, chibi, pastel kawaii, generic AI illustration look")
G = STYLE
char2ref = {}
for r in man['reference_sheets']:
    for c in r['characters']: char2ref.setdefault(c, r['id'])
def parts(x):
    p = x['prompt'].replace(G0, '').replace(NT, '').strip()
    m = re.search(r'Characters \(draw exactly as described\):(.*?)(?= Scene:)', p, re.S)
    cast = m.group(1).strip().rstrip('.') if m else ''
    framing = p.split(' Characters (')[0].split(' Scene:')[0].strip()
    scene = p.split('Scene:', 1)[1].strip() if 'Scene:' in p else ''
    return framing, cast, scene
# --- layout ---
S = []
def sheet(name, ids, grid, aspect, note=''):
    S.append(dict(sheet=name, ids=ids, grid=grid, aspect=aspect, note=note))
order = [x['id'] for x in man['images']]
by = collections.defaultdict(list)
for i in order:
    x = imgs[i]; by[x['placement']].append(i)
for r in man['reference_sheets']: sheet(r['id'], [r['id']], [1,1], '4:3', 'reference')
for i in by['opener']: sheet(i, [i], [1,1], '4:3')
fw = by['full-width']
for k in range(0, len(fw), 2):
    grp = fw[k:k+2]
    sheet('wide_%02d' % (k//2+1), grp, [2,1] if len(grp)==2 else [1,1], '4:5' if len(grp)==2 else '16:9')
four = by['half'] + by['quarter']
four.sort(key=order.index)
for k in range(0, len(four), 4): sheet('half_%02d' % (k//4+1), four[k:k+4], [2,2], '4:3')
cards = by['card']
tones = [c for c in cards if '_fm_tone' in c]; ucards = [c for c in cards if c not in tones]
for k in range(0, len(ucards), 9): sheet('cards_u%s' % ucards[k].split('_')[1][1:], ucards[k:k+9], [3,3], '1:1')
sheet('tones_avatars', tones + by['avatar'], [3,3], '1:1')
sheet('radicals', by['spot'], [3,3], '1:1', 'cell 9 left blank')
sheet('icons_line', by['icon'], [2,2], '1:1', 'cell 4 left blank; line-art style')
used = [i for s in S for i in s['ids']]
left = [i for i in order if i not in used]
json.dump(dict(sheets=S, held=left), open(out + '/sheets.json', 'w'), indent=1, ensure_ascii=False)
POS = {(1,1):['the single image'], (2,1):['top','bottom'], (2,2):['top-left','top-right','bottom-left','bottom-right'],
       (3,3):['top-left','top-centre','top-right','middle-left','centre','middle-right','bottom-left','bottom-centre','bottom-right']}
md = ['# Book 1 · Gemini sheet prompts (Nano Banana Pro)\n']
for s in S:
    g = tuple(s['grid']); ids = s['ids']
    if s['note'] == 'reference':
        r = refs[ids[0]]; txt = (G + ' ' + r['prompt'].replace('the same gouache picture-book style as the book', 'the same ink-and-wash textbook style').replace(NT, '').strip() + ' Simple outlines and flat colour in every view; leave the background blank.\n\nAvoid: ' + STYLE_NEG + '.\n\n' + NT) ; atts = []
    else:
        chars = []; [chars.append(c) for i in ids for c in imgs[i]['characters'] if c not in chars]
        atts = sorted({char2ref[c] for c in chars if c in char2ref})
        casts = []
        for i in ids:
            for c in parts(imgs[i])[1].split('; '):
                if c and c not in casts: casts.append(c)
        style = man['icon_style'] if 'icon' in s['sheet'] else G
        if g == (1,1):
            fr, _, sc = parts(imgs[ids[0]])
            head = style + ' ' + fr
            body = 'Scene: ' + sc
        else:
            n = g[0]*g[1]
            head = (style + f' One sheet containing {len(ids)} separate illustrations laid out in a grid of {g[0]} rows by {g[1]} columns'
                    f' of equal-sized panels, each panel exactly {"1:1" if s["aspect"]=="1:1" else ("4:3" if g==(2,2) else "5:3")} in shape,'
                    ' separated by plain pure-white gutters about 3% of the sheet width, with a white margin around the outside.'
                    ' Each panel is a complete, self-contained picture with its own background; nothing crosses from one panel into another.'
                    ' No panel numbers, no captions, no frames or borders drawn around panels. All panels share the same style, palette and character designs.')
            if len(ids) < n: head += f' The remaining {n-len(ids)} panel position(s) at the end stay empty plain white.'
            lines = []
            for p, i in zip(POS[g], ids):
                fr, _, sc = parts(imgs[i])
                lines.append(f'Panel {p}: {fr} {sc}'.replace('  ', ' '))
            body = '\n\n'.join(lines)
        cast = ('Characters (match the attached reference sheets exactly): ' + '; '.join(casts) + '.') if casts else ''
        NAT = 'no flags, maps or emblems that label anyone\'s nationality'
        avoid, natflag = [], False
        for p, i in zip(POS[g], ids):
            items = [a for a in imgs[i]['must_not_show'] if a != NAT]
            natflag |= len(items) != len(imgs[i]['must_not_show'])
            if items: avoid.append((items and ('; '.join(items) if len(ids) == 1 else f'{p} panel: ' + '; '.join(items))))
        if natflag: avoid.append(NAT)
        txt = '\n\n'.join(t for t in [head, cast, body, 'Avoid: ' + STYLE_NEG + '.', ('Must not show: ' + ' | '.join(avoid) + '.') if avoid else '', NT] if t)
    s['prompt'] = txt; s['attach'] = atts
    md.append(f"## {s['sheet']}\nAspect: {s['aspect']} · 4K · grid {g[0]}×{g[1]} · panels: {', '.join(ids)}\nAttach: {', '.join(atts) or 'none'}\n\n```text\n{txt}\n```\n")
json.dump(dict(sheets=S, held=left), open(out + '/sheets.json', 'w'), indent=1, ensure_ascii=False)
open(out + '/SHEET_PROMPTS.md', 'w').write('\n'.join(md))
print(len(S), 'sheets; held:', left)
for s in S: print(s['sheet'], s['grid'], len(s['ids']), len(s['prompt']), s['attach'])
