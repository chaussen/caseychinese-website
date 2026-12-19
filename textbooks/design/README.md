# textbooks/design — Book 1 design render

The designed student edition of Book 1 (中文课本 第一册 · 启蒙 Foundation), built from `textbooks/content_b1.json` and the art director's design system. Pictures are labelled placeholders until their PNGs exist.

## What is here

| Path | What it is |
|---|---|
| `render_design.py` | The layout script. Reads the content and the illustration manifest; writes the HTML and the PDF. Imports helpers from `../render_r5.py` and `../pinyin_align.py` (never changes them). |
| `book1/DESIGN_SYSTEM.md` | Page, grid, type, colour and block styles (art director), plus the layout engineer's *Implementation notes* at the end. |
| `book1/CHARACTERS.md` | Cast sheet for the illustrators. |
| `book1/PROMPT_PACKAGE.md` | How to make the pictures and drop them in. |
| `book1/illustrations/manifest.json` | Every picture: id, anchor, placement size, prompt. Source of truth for ids. |
| `book1/illustrations/prompts.csv` | The same prompts for batch tools. |
| `book1/images/` | Put finished pictures here as `<id>.png`. Reference sheets go in `images/reference/` (not printed). |
| `book1/book1_design.html` | One self-contained HTML file (CSS inline; pictures referenced as `images/<id>.png`). |
| `book1/book1_design.pdf` | A4 print PDF, 3 mm bleed (page box 216 × 303 mm with an A4 TrimBox). |

Student edition only: no answers, answer notes, listening scripts, exercise purposes or teacher notes are printed (the same rule as `render_r5.py`).

## Render

From the repository root:

```bash
/home/user/venv-py/bin/python textbooks/design/render_design.py              # HTML + PDF (about 80 s)
/home/user/venv-py/bin/python textbooks/design/render_design.py --html-only  # HTML only (under 1 s)
/home/user/venv-py/bin/python textbooks/design/render_design.py --status     # which pictures exist
```

On another machine: `pip install weasyprint pypinyin Pillow` (WeasyPrint also needs Pango: `brew install pango` on macOS, the GTK runtime on Windows), then run the same commands with `python3` in place of the path above. Install the production fonts (LXGW WenKai GB, Source Han Serif SC, Source Han Sans SC, Andika, Nunito) before a print render; otherwise the PDF uses whatever fallback fonts the machine has. The run prints how many manifest ids were placed (all 115) and the PDF page count. The HTML is deterministic: rendering twice gives byte-identical HTML.

## Swap a picture in

1. Save the PNG as `book1/images/<id>.png` (the id is in `illustrations/manifest.json` and on each placeholder box).
2. Re-run the render command above. The HTML and the PDF now show the picture in the same box at the same size; reused pictures (avatars, picture cards) update everywhere at once.
3. A file that is missing, unreadable or not a PNG is drawn as the placeholder (the script prints a warning). In the HTML, an image that fails to load in the browser also falls back to its placeholder.

Pictures may be added a few at a time; nothing else needs to change.

## Which pictures are still missing

```bash
/home/user/venv-py/bin/python textbooks/design/render_design.py --status
```

lists every manifest id under PRESENT or MISSING with its placement, minimum pixel size and one-line brief, then the eight reference sheets. Opening the HTML shows the same count in a note at the top (screen only).
