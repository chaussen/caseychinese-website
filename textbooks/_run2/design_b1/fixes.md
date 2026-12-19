# Book 1 design render: fixes after the design review (19 Dec 2026)

Render: 265 pages (was 255). HTML byte-identical across two runs; `--status` runs (0 of 115 present, 8 reference sheets); `images/` holds only `.gitkeep`.
Layout check (WeasyPrint box tree, script in /tmp/fixchk/layout_check.py; it reproduced every DR-01 case on the old render): no page ends with a header or a lone exercise prompt; no `minimum`, vocabulary row, kept box or recite line splits; nothing runs past the right margin.

## D-B

- DR-01 · reviewer CSS (a)-(d) applied (listen_point/match/draw_label kept whole; prompt and prompt-en break-after: avoid; recite/split rows and `.minimum` unbreakable); culture = header + picture + `body_zh` in a `.keep` inline-block, English/terms/glossed in a second tinted box; 拓展阅读 = label + title + picture + text in a `.keep` (whole reading when 180 characters or fewer, all Book 1 readings; otherwise first paragraph). Speaking card row also kept whole · checked pp22, 31, 36, 133, 225-226, 244
- DR-02 · `.rp ruby` padding 0 0 .28em + margin 0 .1em · checked p4 (200 dpi)
- DR-03 · `.rline` nowrap; recite size now steps with the longest line (26 pt ≤6 characters, 24 pt at 7, 20 pt at 8, 18 pt at 9, 16 pt beyond) because 26 pt nowrap pushed the picture 3-6 mm past the right margin on U1, U4, U7 and U8 · checked pp13, 96, 186, 216
- DR-04 · inner span + `top` class for 艹⺮宀亠冖, `.radc.top > span {top: .3em}` · checked pp181 (艹), 211 (⺮)
- DR-05 · U4 vocabulary picture now centred above a full-width table; `table.vocab tr` unbreakable; brief text "beside it" changed to "in the table below it" in manifest + CSV · checked pp100-101 (刷牙 row whole)
- DR-06 · 28 pt mark was still a few points high (modifier-letter glyphs are tiny in every font), so the four marks are drawn as 20 × 10 mm SVG strokes; the content mark stays in the HTML as hidden text; neutral "—" stays type · checked p8 (300 dpi crop)
- DR-07 · empty dashed boxes, numbers 9 pt, caption "笔顺 stroke order (to come)", no glyph; PROMPT_PACKAGE §9, DESIGN_SYSTEM §6.3 and implementation note 5 now say no stroke data is wired in · checked p14
- DR-08 · puppy entry rewritten as reviewer gave (scene, must_show, must_not_show; alt now "sleeping puppy", also in PROMPT_PACKAGE §10 table); prompts.csv regenerated from manifest with the §7 snippet (124 rows; only the puppy and vocab-body rows differ) · manifest/CSV checked by diff; placeholder on p136

## D-C (the ones asked for)

- DR-10 (part) · "(answer: …)" removed from `b1_u02_review` purpose; `.ph` white-space normal + `.ph-brief` overflow-wrap so U5 culture briefs wrap · checked pp39, 133
- DR-11 · single-character fill-blanks draw one 田字格 box (`tz1`); DESIGN_SYSTEM §6.7 and note 7 updated · checked p24
- DR-13 · running-head padding-bottom 7 → 4 mm (text now about 7-11 mm inside trim); DESIGN_SYSTEM §1 row updated · checked pp14, 32, 96
- DR-14 · PROMPT_PACKAGE §7: `python3 textbooks/design/render_design.py`, `pip install weasyprint pypinyin Pillow`, Pango/GTK note, install production fonts first; README same note; §3 Midjourney: V7 `--oref/--ow`, V6 `--cref/--cw` · docs

## Also fixed (found while checking)

- Take-home tables overflowed the right margin by 11 mm before (48 mm after DR-02 widened ruby); speaking card by 5 mm (33 mm after). Both now `table-layout: fixed` · checked p32, p86 via layout check
- U2 exercise 1 full-width picture ran 10 mm past the margin (inside the 10 mm item indent); now pulled back to the text block · checked p49

## Not done (left for John, as instructed)

DR-09, DR-12, DR-10 `b1_avatar_wenwen.reused_at`, DR-15 to DR-18.
