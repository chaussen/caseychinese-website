# Publication-layout reviewer: contract and checklist

Created 20 Dec 2026 (layout round 3). Unsigned until John signs.

## 1. Why this role exists

On 20 Dec 2026 John looked at the round-2 render (Book 1 and Book 4) and sent seven screenshots (`review_shots_o16/`). He wrote:

> "mostly the layout issues including page gaps, numbering and headings … character cards: they can be big and take whole page, but then the page feels disconnected to others. the cards also don't spread well … all 拓展 parts seem to be wrapped in borders. however the boxes get cut on page breaks like those poor html page printing … numbering and heading are the biggest issue: do numbers always sit in the same line as headings? what if headings are too long? what is that red 听一听 for? what does that 'see quesion 2' mean? they are confusing and inconsistent … i need a new specialized review on publication layout because these issues are very obvious that anyone can notice."

Every earlier reviewer read the content: idiom (language agent), structure and counts (structure agent), form and level (pedagogy reviewer), the exercise set (exercise-design reviewer). The design reviews checked the render against the design system. Nobody looked at the printed pages the way a book typesetter does: is each page full, do boxes survive page breaks, does every number and heading follow one hierarchy, does the page look like a published textbook. This role does that. It signs off on the rendered PDFs before a render is pushed.

## 2. Who may run it

- **Never the session or agent that changed the render** (`render_design.py`, `DESIGN_SYSTEM.md`, CSS, or the PDFs being reviewed). If only one session is available, it records `self-review` and the sign-off is provisional until an independent reviewer confirms it.
- It reviews the rendered PDF, not the HTML or the code. Code is read only to name a cause.
- It does not judge wording, idiom, level or exercise design (other lanes). Labels the layout adds (item titles, chips, tags, block headers) are in its lane.
- It writes only its review files and, when the contract changes, this file. It never edits the renderer, the design system or content.
- Model: never Opus or Fable unless John asks for it by name (1 Jan 2027; replaces the 19 Dec ruling). Record the model.

## 3. How a review runs

1. Render every page to PNG: `pdftoppm -r 40 -png book.pdf /tmp/x/p` (all pages, read as contact sheets of eight) and `-r 100` for any page with a finding.
2. Measure page fill with a script (section 6), then look at **every page**: measurement finds gaps, eyes find everything else.
3. Record each finding as JSONL `{"book","page","code","severity","finding","rule"}`. The `rule` is stated so it fixes every page with the same problem, not only the one cited.
4. Group the findings into systemic causes (one fix in the engine clears many pages), then list page-specific ones.
5. Verdict: **pass** only with zero L-A findings in both books and every L-B either fixed or accepted by John in writing.

## 4. Severity

| Level | Meaning | Gate |
|---|---|---|
| **L-A** | Obvious: any reader notices it at a glance (a third of a page blank mid-unit, a box cut open at a page foot, a placeholder string printed, reading order broken, a number style that changes meaning). | Blocks publication. |
| **L-B** | A professional typesetter would fix it; most readers sense it without naming it (ragged rows, uneven spacing, small Chinese in English lines, short last lines). | Fix before print, or John accepts it in writing. |
| **L-C** | Suggestion; polish or production note. | Advisory. |

## 5. The checks

The standard is a published school textbook (人教版/部编版 primary readers; Cambridge/Oxford language coursebooks): full pages, one visible grid, one numbering hierarchy, boxes that never look cut.

### L1 · Page fill and gaps
- A body page inside a unit ends within **30 mm** of the text-block foot. 30–60 mm blank: L-B. **Over 60 mm: L-A.**
- A block is never pushed whole to the next page while more than 30 mm remain, unless it truly cannot break; then the next breakable block or the next narrow item is pulled up into the space.
- The last page of a unit is at least half full (L-B below half; L-A below a quarter, or with 130 mm or more blank). Re-balance, or give the space planned matter (a notes grid), never bare paper.
- Front matter: the contents never splits; no page carries only a few spilled rows.
- Measure: page fill script (section 6). Eyes confirm the cause (what was pushed and why).

### L2 · Column balance
- In two-column runs, the two columns of a page end within 30 mm of each other, except on a block's last page where the shorter column then holds nothing else.
- A column is never left empty beside a single item or block. A narrow item that would stand alone takes the full width or pairs with the next narrow item.
- Measure: last-ink position per column (section 6); eyes for intent.

### L3 · Widows, orphans and keeps
- A heading (block header, sub-header, item head) is never the last thing on a page: it keeps at least its first breakable unit (one card row, one item, one table row, three text lines).
- No paragraph leaves a single line at the head or foot of a page (widow/orphan), and no table leaves its header row alone.
- Measure: pdftotext `-layout` per page (last and first lines); the render's own keep report; eyes.

### L4 · Boxes and rules across page breaks
- **No open-sided frames.** A framed or tinted box either fits on its page or follows a proper continued treatment: it closes at the foot (bottom rule and radius) and reopens at the head of the next page with a top rule and a continued label (续 / continued).
- A box shorter than half a page never breaks; it moves, and the gap is handled by L1.
- A multi-page section (拓展) is not drawn as one box. It is marked by its section bar at the start and a running marker on every page it occupies (a margin tab or the running head), with ordinary unframed blocks inside.
- Measure: a script finds tint or vertical rules touching the text-block foot or head (section 6); eyes confirm.

### L5 · Reading order
- Blocks appear in content order, top to bottom and left to right. A block never starts before the block that comes before it in the unit (for example 这一课我会 starting in the right column while 说一说 goes overleaf).
- Items in a two-column exercise run follow one flow rule throughout the series: rows (left, right, then next row) or columns, never both.
- Eyes, against the unit's block order and item numbers.

### L6 · One numbering hierarchy
One style per level, the same in every book:

| Level | Form | Where it sits |
|---|---|---|
| Unit | 第N课 in the opener roundel; N in the contents | Opener band, contents, running head |
| Block | No number; the block tab (icon + Song + English small caps) | Block start |
| Exercise item | 7 mm filled band-colour circle (Book 4 6 mm) | First line of the instruction, hanging indent |
| Sub-item | (1) (2) | On the first Chinese baseline of its line; never alone on a line |
| Steps (activity, recite follow-along), 读后 questions | Plain bold numeral | Hanging indent |

- The filled circle means "exercise item" and nothing else.
- Measure: pdftotext counts of each form; eyes for placement.

### L7 · Item heads: number, title, instruction, tags
- Number and instruction always share the first line; the instruction wraps under itself, never under the number.
- An item title appears only where content gives `label_zh`; the layout never generates a title from the exercise kind and never prints an alternative string (`说一说 / 读一读`). Within one unit, either every item has a title or none does.
- A title runs in as a lead-in on the number's line; a long title wraps like the instruction.
- Tags follow the number in one fixed order; they do not wrap to a line of their own and are not flushed to the far margin away from the number.
- Shared options sit between the instruction and the first sub-item.
- Measure: count titled vs untitled items per unit from the HTML/PDF text; eyes.

### L8 · Cross-references
- One form, or none. If the instruction already names the item (再听一遍第二题), no chip.
- A kept reference names what it points to in words (见第2题 / see item 2; 接第3天 / after day 3), uses the same numeral form as the instruction, and has no arrow that could read as "previous page". A bare number is never a reference.

### L9 · Tags and colour
- Every tag and every colour has one meaning that a child (from the shape and icon) and a teacher (from the front-matter key) can tell. Weight (pale vs dark vs black) must not suggest a ranking that does not exist.
- Skill tags 听说/读写 share one shape; the optional marker 拓展 has its own form and appears only on optional material. No unexplained jargon on student pages ("Stream L").
- Band colour marks furniture (numbers, tabs, rules); learner Chinese is ink.

### L10 · Ruby and pinyin
- Hanzi keep their natural spacing. Pinyin never forces gaps between characters inside a word; where pinyin is wider than its word it is condensed or allowed to overhang first; any unavoidable space goes at word boundaries.
- Pinyin is centred over its word; tone marks are not clipped; punctuation stays attached to the preceding character.
- An English gloss after a ruby sentence starts on its own line, never on the pinyin row.
- Measure: share of ruby cells whose pinyin is wider than the character (HTML + font metrics); eyes on dense pages at 100 dpi.

### L11 · Kaiti size and readability
- All learner Chinese in Kai (DESIGN_SYSTEM.md §3.1) at the sizes of §3.3.
- Chinese inside an English line is one step larger than the English (Book 1 at least 10 pt, Book 4 at least 9 pt) and baseline-aligned.
- English instructions are smaller and lighter than the Chinese they explain.

### L12 · Card and grid consistency
- One character-card anatomy per book: the same stroke-cell size, trace layout and box size on every card. Variation is absorbed by the text area, not by different trace layouts.
- Card rows on a page have equal heights; a card page holds a whole number of rows and fills the page.
- Writing grids (田字格, 方格) use one box size per book and a count that fits the measure, aligned the same way everywhere, inside frames too.

### L13 · Grid, alignment and spacing
- Everything aligns to the page grid (two 88 mm columns, 4 mm gutter; thirds where specified).
- Spacing uses a small set of tokens (block gap, item gap, line gap) on a consistent increment; separator rules sit at a fixed distance above item numbers; tags sit on the number's centre line.
- Answer boxes (对/不对, ticks) sit at a fixed tab, close to their statements.

### L14 · Running heads, folios, openers, recto/verso
- Running heads on every body page (verso: book; recto: unit), none on openers and part-title pages; folios on every page except the cover and blank pages.
- Openers work on either side (units start on either side, by decision): the design mirrors cleanly.
- Imprint sits as a block at the foot of the title verso.

### L15 · Continued blocks
- Every page that a block continues onto opens with a slim continued header (the block's tab at reduced height + 续 / continued), so no page is anonymous.

### L16 · Front and back matter
- Contents on one page; front matter flows without spill pages; appendix tables keep their header row on each page; back-matter review lists use the item hierarchy of L6.

### L17 · Fonts in the proof
- The PDF embeds the specified faces for learner text, pinyin and headings; no synthesized bold, italic or small caps; no fallback for Kai or pinyin.
- Measure: `pdffonts` on the PDF.

### L18 · Panels and pictures
- Compact panels (radical corner, recognise strip, review) lay out on a fixed sub-grid; no single chip or tile alone on a row; placeholders are the size class the design system gives.

### L19 · Chinese line breaking
- 标点禁则 holds. No line of learner Chinese ends with fewer than three characters when the paragraph has more than one line; never break inside a word.
- Eyes; pdftotext for short last lines.

### L20 · Naming
- Block headers, sub-headers and item titles never share wording (写一写 is not a block, a sub-head and an item title at once).

### L21 · At a glance
- Anything else a reader would notice in two seconds (a printed placeholder string, overlapping text, a clipped glyph, an unexplained symbol) is L-A.

## 6. Measuring

Page fill (run on 40 dpi PNGs; A4 page with 3 mm bleed, so 303 mm high):

```python
import numpy as np; from PIL import Image
im = np.asarray(Image.open(png).convert('L')).astype(int); k = im.shape[0] / 303
band = (abs(im - 253) > 12)[int(19*k):int(284.3*k)]          # below running head, above folio
rows = np.where(band.sum(axis=1) > 1)[0]
last_mm = (rows.max() + 19*k) / k; blank_mm = 284.3 - last_mm   # L1
# per column: split at the page centre; |last_left - last_right| > 30 mm → L2 candidate
# L4 candidates: a column of dark pixels (a frame side) running through 268–284 mm or 19–30 mm,
# or tinted pixels (max−min channel > 12) filling more than half the width at 281–284 mm
```

Text: `pdftotext -layout` per page for first and last lines (L1 cause, L3, L19), numeral forms (L6, L8), titles (L7). Fonts: `pdffonts` (L17). Ruby: count `<ruby>` cells in the HTML whose pinyin is wider than the character at the rendered sizes (L10). WeasyPrint's box tree (`HTML(...).render().pages[i]._page_box`) can confirm which block ends a page and which box is split, when the image is unclear.

Needs eyes: reading order, hierarchy and meaning of numbers and tags, card consistency, ruby quality, anything at a glance (L21).

## 7. Output

- `layout_reviewN.md`: verdict, counts by severity, systemic causes in priority order, page-specific findings, answers to any questions John asked.
- `layout_reviewN.jsonl`: one finding a line, `{"book","page","code","severity","finding","rule"}`.
- A sign-off line: reviewer, model, date, PDFs and commit reviewed, verdict.
