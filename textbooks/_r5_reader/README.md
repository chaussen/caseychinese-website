# CFCS R5 reader

Minimal reading edition generated from content_b1.json .. content_b4.json.

| File | What it is |
|---|---|
| index.html | Entry page with links to all four books (HTML and PDF). |
| book1.html .. book4.html | Full book: front matter, 8 units, appendix, back review. |

The PDFs are build output and are not tracked here. To get them (about 20 MB total, 155-191 pages per book):

    chromium --headless --no-pdf-header-footer --print-to-pdf=book1.pdf book1.html

Regenerate the HTML from the JSON in the parent folder:

    python3 ../render_r5.py

The edition is deliberately plain: serif body, pinyin under Chinese lines, tables for vocabulary and appendix, no JavaScript, no images. It is for reading, not for classroom projection.
