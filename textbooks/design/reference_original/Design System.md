# Chinese Textbook Series — Design System

Source of truth: `assets/textbook.css`. Documents the shared visual language across all four bands (Band 1 Foundation → Band 4 Aubergine).

## Colour

**Paper & ink** (warm neutral, shared across all bands):
- `--paper` oklch(0.987 0.006 85) — page background
- `--paper-2` oklch(0.967 0.008 84) — recessed panels (notes, exercise rows, word boxes)
- `--paper-3` oklch(0.945 0.010 82) — deepest neutral tint
- `--ink` oklch(0.265 0.012 60) — body text
- `--ink-soft` oklch(0.455 0.012 62) — secondary text, English glosses
- `--ink-faint` oklch(0.620 0.010 65) — captions, metadata
- `--rule` / `--rule-soft` oklch(0.870/0.915 … 78–80) — borders and dividers

**Accent** — one hue per band, swapped via `body[data-band]`, each tuned to L≈0.5–0.55, C≈0.08–0.17:
| Band | Name | Accent | Deep | Tint |
|---|---|---|---|---|
| 1 | 朱 Cinnabar | oklch(0.555 .165 33) | oklch(0.405 .135 33) | oklch(0.958 .028 40) |
| 2 | 青 Celadon | oklch(0.520 .085 178) | oklch(0.395 .070 180) | oklch(0.955 .022 178) |
| 3 | 靛 Indigo | oklch(0.500 .135 258) | oklch(0.375 .115 260) | oklch(0.955 .024 258) |
| 4 | 黛 Aubergine | oklch(0.470 .130 332) | oklch(0.360 .110 333) | oklch(0.955 .022 332) |

Each band also has `--accent-tint2` (stronger tint, for pill backgrounds) and `--accent-ring` (accent at 30–32% alpha, for hairline borders/dashes). Accent is used for: numbering badges, pills, block icons, kickers/labels, panel borders and tints. Never more than one accent hue per book.

## Type

Four families, fixed roles — never mixed across roles:
- **`--font-display`** Schibsted Grotesk — UI chrome, kickers, English headings/labels, numerals
- **`--font-label`** Schibsted Grotesk — small caps-style uppercase labels, pinyin-as-label, tags
- **`--font-body`** Source Serif 4 (italic for English glosses/asides) — running English prose
- **`--font-cn`** Noto Sans SC — all Chinese running text, dialogue, vocab, exercises
- **`--font-cn-serif`** Noto Serif SC — Chinese display: cover title, unit theme, character-card glyphs, poem text, section titles

Scale (desktop page, 210mm canvas):
- Cover title 128px / unit theme 48px / section title 36px — `--font-cn-serif`, weight 700–900
- Unit number 74px `--font-display` 800
- Lesson block title 18.5px `--font-cn` 700
- Body/exercise/dialogue-gloss text 14–16px
- Dialogue line (`.scriptturn .say`) 21px, line-height 2.0 — deliberately large, spoken-aloud text
- Poem (`.recite__poem`) 25px, line-height 1.85, centered
- Labels/kickers 10.5–11.5px uppercase, letter-spacing .12–.2em

Ruby (pinyin): one `<ruby>` per character, `ruby-position: over`, `rt` sized in `em` relative to its base glyph (never fixed px), `rt { color: inherit }` on any colored/dark background.

## Spacing & structure

- Page canvas 210mm, padding 30mm × 21mm, 1px rule border + soft drop shadow (`0 1px 0 rule, 0 30px 60px -42px rgba(40,30,20,.45)`), `border-radius: 3px`
- Lesson block (`.lblock`) is the atomic unit: numbered/pilled head + body indented `padding-left: 42px`. Every content block (note, culture corner, recite, charstudy, exercises, speak, readbox, wordbox) shares that same **42px left margin**, aligning to the head's icon column.
- Radius scale: 4px (chips/tags) · 6–8px (notes, small panels) · 10px (culture, recite, speak, readbox, wordbox) · 12px (charcard, homework/extension wrappers)
- Section band (`.partband`, 核心/拓展 dividers): Chinese numeral + uppercase English + a 2px accent-ring rule filling the remaining width
- Two-color-per-book rule: paper neutral + single accent; tints/rings are the only variation

## Block styles

**Lesson block head** — 30×30px accent-filled rounded-square number badge (or `.pill` accent capsule for named sub-sections), Chinese title (`--font-cn` 700, 18.5px) with optional English in `--font-display` 600 alongside.

**Character card** (`.charcard`) — two-column grid: left a 108×108px tianzige-style cell (paper bg, 1.5px accent border, dashed center cross-hairs) holding the colour-coded stroke-order SVG; right column stacks pinyin (accent-deep, 17px bold label font), italic English gloss, stroke-count chip + stroke-breakdown chips, radical/组词/句子 facts. Card shell: 1px rule border, 12px radius, `--paper-2` fill.

**Dialogue / script** (`.scriptturn`) — grid `96px name column | 1fr speech`, name right-aligned (Chinese bold 14px + pinyin 10.5px underneath), speech in 21px Chinese with ruby ropinyin at .46em, rows separated by a soft top rule (no cards/bubbles — it reads like a printed play script).

**Culture corner** (`.culture`) — accent-tint background panel, accent-ring border, 10px radius, a 26×26px accent square with "文" glyph inset top-left as the icon, uppercase accent-deep label, Chinese body text 15px.

**Recite / poem** (`.recite`) — accent-tint panel, accent-ring border, 10px radius, generous padding (22×26px); serif poem centered at 25px/1.85 with letter-spacing; source/English in small italic serif underneath.

**Exercises** (`.exercises`) — plain numbered list, no card: each item top-ruled, a circular accent-ring number badge (24px) at the left, type tag (e.g. FILL-IN) as a small accent-tint2 pill inline before the prompt.

**Extension / Further Study** (`.ext`) — heavier framing than in-lesson blocks: 1.5px solid **ink** (not accent) border, 12px radius, dark header bar with reversed-color badge — visually distinct as the "optional, end-of-unit" wrapper vs. accent-toned core content.

**Word box / vocab** — `--paper-2` fill (the neutral/quiet group) with a **dashed accent-ring border** (the accent color only marks it as fill-in/optional, not the panel itself). Words are individual chips (`white-space: nowrap`, never stacked vertically) on `--paper`, ruby pinyin at .4em when shown.

**Take-home** (`.track`, 带回家 — every unit, two parallel tracks) — one `.track` shell per stream (听说作业 / 读写作业), 1.5px accent-ring border, 12px radius, `--paper` body. Each opens with a solid **accent header bar** (`.track__head`, white text) naming the stream + a small italic English subtitle; the reading/writing track's header uses `--accent-deep` instead of `--accent` to read as the heavier of the two. Body is a borderless 5-row table (`table.hwgrid`): day label (accent-deep, bold, centered 42px column) + task text (15px Chinese, English gloss inline) + a checkbox column, rows top-ruled. Closes with a `.track__done` bar (checkbox + "done" label) below a full rule.

**Activity** (`.activity`, 活动/说给同学听 — every unit) — no card shell at all; a plain numbered `<ol>` of prompts (15px Chinese, gloss beneath each). Where a prompt needs to show a model sentence to say aloud, it's set in a `.saybubble`: accent-tint fill, accent-ring border, thick 4px accent left-border, right-rounded only (10px), pinyin label above a 19px Chinese line. Visually this is the same left-accent-bar shape as `.lblock--note`, just accent-toned instead of neutral.

**Radical corner** (`.radcorner`, 部首角 — every unit) — plain `--paper` background (not tinted), 1px rule border, 10px radius — deliberately the quietest of the recurring panels. Chinese heading (`.radcorner__h`, 15.5px bold, accent-deep) with English alongside, explanatory paragraph(s) at 14.5px, then a `.radfam` row of character chips (`.rc`): each a small `--paper-2` rounded rectangle stacking character / pinyin / English gloss, illustrating the shared radical family.

**Speak / assessed reflect** (`.speak`) — `--paper-2` fill, plain `--rule` border, 10px radius (neutral group, not accent-tint — despite reading as a highlighted prompt). Label is a small accent-deep uppercase tag with a solid accent dot bullet before it; body is a plain 15.5px Chinese sentence.

**I Can / 我能** (`.cando`) — accent-tint fill, accent-ring border, 10px radius (accent group). Uppercase accent-deep label, then the can-do statement at 17px medium-weight Chinese with an English gloss line beneath.

**Recognise row** (`.recognise`, 认一认) — `--paper-2` fill, **dashed** rule border, 8px radius (neutral + dashed, same family as wordbox). Bold accent-deep Chinese label with small English beneath, followed by word chips at a large 27px Chinese size (this is a look-only row, not write-and-trace, hence the oversized display type).

## Consistent motifs
- Numbering badges are always rounded squares (content blocks) or circles (exercise items) filled with accent, never both randomly mixed within one context.
- **Accent-tint fill** marks blocks that state taught content or a goal — culture, recite, cando, saybubble. **`--paper-2` neutral fill** marks structural, procedural, or plain-reference blocks — notes, charcards, speak, recognise, wordbox, readbox. **Plain `--paper`** (no tint at all) marks the quietest reference panels — radcorner, track body. Border color can cross this line independently (e.g. wordbox and recognise are neutral-filled but still take a dashed *accent*-ring border) — fill and border are not the same signal.
- Dashed borders specifically flag optional/supplementary or fill-in interactions (wordbox, recognise, write-legend "review" swatch); solid borders are default.
- A solid **accent header bar** (white text on `--accent`/`--accent-deep`) marks the small set of blocks with real internal structure needing a title row of their own: take-home tracks, homework, extension wrapper — not used on simpler content panels.

## Continuous prose vs. dialogue (课文)
The 课文 block is not one shape — the CSS already provides two, chosen by content:
- **`.scriptturn`** — multi-speaker dialogue (Band 1–2 skits): grid `96px name column | 1fr speech`, name right-aligned above the line, speech at 21px with ruby. Requires named speakers; not used when there isn't one.
- **`.readbox`** — continuous prose (monologues, essays, letters, speeches — the norm in Band 3–4, e.g. 我的社区, 保护环境，从我做起): plain `--paper` panel, 1px rule border, 10px radius; a bold serif title line, then paragraphs at 16px/line-height 2 with `text-indent: 2em` (classic Chinese prose indent), no speaker column at all.
No new variant is needed for the monologue case — `.readbox` already is that fallback; the rule is simply *dialogue → scriptturn, everything else → readbox*.

## Extension (拓展) characters — one shape, not two
Checked against Band 1–4 markup: 拓展 sections in every band reuse the same `.charcard` (with trace box) for any *new* character introduced there, and use `.lblock--read`/`.lblock--write` (plain text blocks, no character grid) for the reading/writing tasks that recycle already-taught characters. There is no separate compact character table in Bands 2–4 — the shape is consistent series-wide; the only difference band to band is how many 拓展 characters exist, not their layout.

## Band-level pages
These sit outside the unit system and use their own classes:
- **Cover** (`.cover`) — dark accent-colored full-bleed page; see §Cover pattern below.
- **Colophon/imprint** (`.imprint`) — serif body text, definition-list grid (`dt`/`dd`) for publication metadata, plus a dashed-border `.editorial-note` callout.
- **Dear Student** — standard `.sec-title` + `.lead` paragraphs, with a `.twopaths` pair of cards (`.twopaths__card`) introducing the 听说/读写 streams side by side.
- **Conventions** — `ol.convs`: numbered list, each item a bold Chinese+ruby lead-in (accent-deep numeral) followed by explanatory English.
- **Contents** — `.toc-title` (large serif ruby heading) + `ol.toc` of `.toc__row` entries, each a baseline-aligned row with a bottom rule.
- **Character Ledger / Appendix** (`.led-*`) — reference tables: a `.led-keys` legend strip (paper-2, bordered), then per-unit `.led-wtable`/`.led-srow` rows recording every character's W/R/S status, unit of first use, and stroke count.
