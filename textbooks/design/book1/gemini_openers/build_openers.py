"""Book 1 unit openers: one Gemini (Nano Banana Pro) prompt per unit.
usage: python3 build_openers.py ../illustrations/manifest.json OUT_DIR
Writes OPENER_PROMPTS.md and index.html. Scenes, must-show and cast come from the manifest."""
import json, sys, html
man = json.load(open(sys.argv[1])); out = sys.argv[2]
char2ref = {}
for r in man['reference_sheets']:
    for c in r['characters']: char2ref.setdefault(c, r['id'])
CAST = {
 'wang_laoshi': "Ms Wang, the Chinese teacher: a Chinese-Australian woman in her early forties, chin-length straight black bob, jade-green cardigan over a cream blouse, charcoal trousers, a lanyard with a blank card",
 'mingming': "Mingming: an 8-year-old boy of mixed Chinese and Anglo-Australian heritage, light warm-tan skin, short dark-brown hair with a small tuft at the crown, sunny-yellow T-shirt, open navy zip hoodie, navy shorts, white sneakers",
 'xiaohong': "Xiaohong: an 8-year-old Chinese girl, very long straight black hair worn loose to the middle of her back with one small red clip above her left ear, red cardigan over a white T-shirt, denim pinafore dress, red shoes",
 'classmate_a': "a classmate boy of Chinese heritage: buzz-cut black hair, round black-framed glasses, grey T-shirt with a red chest stripe, blue jeans",
 'classmate_b': "a younger classmate girl of Chinese heritage: two short pigtails with yellow bobbles, pink hoodie, black leggings",
 'classmate_c': "a classmate boy of South Asian heritage: warm brown skin, short curly black hair, orange polo shirt, khaki shorts",
 'classmate_d': "a classmate girl of Anglo-Australian heritage: freckles, red-blonde curly ponytail, lilac T-shirt, denim shorts",
 'mm_baba': "Mingming's dad: a tall, slim Chinese man about forty, short neat black hair, rectangular dark-framed glasses, navy polo shirt, beige chinos",
 'mm_mama': "Mingming's mum: an Anglo-Australian woman about forty, fair skin with light freckles, wavy light-brown hair in a low loose ponytail, coral-pink linen shirt, blue jeans",
 'mm_gege': "Mingming's older brother: a 12-year-old boy, a head taller than Mingming, slightly wavy dark-brown hair, grey hoodie, black track pants",
 'mm_didi': "Xiaoming, the little brother: a chubby 3-year-old with a soft dark-brown fringe, plain orange T-shirt, green shorts",
 'mm_yeye': "Grandpa: a Chinese man about seventy, short silver-grey hair, brown knitted cardigan over a light-blue shirt",
 'mm_nainai': "Grandma: a Chinese woman in her late sixties, short permed grey-black hair, plum-purple floral blouse",
 'mm_cat': "Mingming's cat: one small, young, all-white short-haired cat with a pink nose and green eyes",
 'mm_dog': "Mingming's dog: one big friendly golden-tan dog with floppy ears, a red collar and a long feathery tail",
}
STYLE = ("Paint it as a page illustration for a Chinese primary-school textbook, in light Chinese ink-and-wash (水墨淡彩): "
 "fluent brush-ink outlines that vary in weight, simple rounded shapes, pale flat washes of mineral colours (soft indigo, pale ochre, "
 "cinnabar red, celadon green, ink grey) on warm rice-paper white, and plenty of quiet empty space. Children are drawn simply and naturally, "
 "about five heads tall, with small calm faces and dot eyes. It should look hand-painted and printed on paper: flat colour, no gradients, "
 "no glow, no 3D shading, no glossy cartoon or anime look.")
FRAME = ("Wide 16:9 landscape that fills the frame edge to edge. Keep the bottom fifth simple ground or floor, because a title band sits just below it.")
CUT = (" The printed page also trims about a tenth from the top and the bottom, so keep every face, hand and the main action inside the middle of the height.")
CHECK = ("Draw every person with one head, two arms, two legs and five fingers on each hand, and every animal with one head; nothing merges into anything else. "
 "Faces and clothes must match the attached reference sheets exactly.")
NOTEXT = ("There is no writing anywhere in the picture: no letters, numbers, Chinese characters, pseudo-writing, signs, labels, logos or watermark.")
items = []
for x in man['images']:
    if x['placement'] != 'opener': continue
    p = x['prompt']; scene = p.split('Scene:', 1)[1].split('Absolutely no text')[0].strip()
    cast = [CAST[c] for c in x['characters'] if c in CAST]
    missing = [c for c in x['characters'] if c not in CAST]
    assert not missing, (x['id'], missing)
    refs = sorted({char2ref[c] for c in x['characters'] if c in char2ref})
    avoid = [a for a in x['must_not_show'] if 'flag' not in a and a not in ('text', 'any text or sign')]
    frame = FRAME + (CUT if 'slot cut' in x.get('slot_note', '') else '')
    parts = [STYLE, frame, 'The scene: ' + scene,
             'Must show: ' + '; '.join(x['must_show']) + '.',
             'The people and animals (see the attached reference sheets): ' + '; '.join(cast) + '.',
             ('Leave out: ' + '; '.join(avoid) + '.') if avoid else '',
             CHECK, NOTEXT]
    items.append(dict(id=x['id'], unit=x['unit'], refs=refs, prompt='\n\n'.join(t for t in parts if t)))
md = ['# Book 1 unit openers: Gemini prompts (Nano Banana Pro)\n',
      'One picture per unit. In Gemini: choose 16:9, attach the reference sheets listed, paste the prompt. Save the result as `<id>.png` and put it in `design/book1/images/` (the book crops it to the slot).\n']
for it in items:
    md.append(f"## Unit {it['unit']} · `{it['id']}`\nAttach: {', '.join(it['refs'])} · Aspect 16:9 · 4K\n\n```text\n{it['prompt']}\n```\n")
open(out + '/OPENER_PROMPTS.md', 'w').write('\n'.join(md))
cards = ''.join(f'''<section class="card"><div class="top"><h2>Unit {it['unit']}</h2><code>{it['id']}.png</code>
<button class="cp" data-i="{k}">Copy prompt</button></div><p class="att"><b>Attach:</b> {', '.join(it['refs'])} · <b>Aspect</b> 16:9</p>
<pre>{html.escape(it['prompt'])}</pre></section>''' for k, it in enumerate(items))
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Book 1 unit openers: Gemini prompts</title>
<meta name="claude:search" content="Eight ready-to-paste Gemini prompts, one per Book 1 unit opener, with the reference sheets to attach and a copy button each.">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fffdf8,#1b1412);--ink:light-dark(#241a16,#f3ebe4);--mut:light-dark(#6b5a52,#bfaea4);--acc:#c0432b;--card:light-dark(#fff,#261c19);--line:light-dark(#ead9cf,#3d2e29)}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,sans-serif}}
header{{background:var(--acc);color:#fff;padding:24px 18px}}header h1{{margin:0 0 6px;font-size:26px}}header p{{margin:0;max-width:62ch}}
main{{max-width:900px;margin:0 auto;padding:16px 14px 60px}}.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin:12px 0}}
.top{{display:flex;gap:10px;align-items:center;flex-wrap:wrap}}.top h2{{margin:0;font-size:20px}}.top code{{color:var(--mut)}}
.cp{{margin-left:auto;background:var(--acc);color:#fff;border:0;border-radius:8px;padding:8px 14px;font:inherit;cursor:pointer}}
.att{{color:var(--mut);margin:6px 0}}pre{{white-space:pre-wrap;background:light-dark(#faf5f0,#1f1714);border:1px solid var(--line);border-radius:8px;padding:10px;font:13px/1.5 ui-monospace,monospace}}
</style></head><body><header><h1>Book 1 unit openers · Gemini prompts</h1>
<p>One picture per unit. Choose 16:9 in Gemini, attach the reference sheets named on the card, paste the prompt, and save the picture with the file name shown.</p></header>
<main>{cards}</main>
<script>const P={json.dumps([it['prompt'] for it in items], ensure_ascii=False)};
document.querySelectorAll('.cp').forEach(b=>b.onclick=async()=>{{try{{await navigator.clipboard.writeText(P[+b.dataset.i]);b.textContent='Copied'}}catch(e){{const r=document.createRange();r.selectNodeContents(b.closest('.card').querySelector('pre'));getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Selected: press copy'}}setTimeout(()=>b.textContent='Copy prompt',1800)}});</script>
</body></html>'''
open(out + '/index.html', 'w').write(page)
print(len(items), 'openers'); [print(it['id'], it['refs'], len(it['prompt'])) for it in items]
