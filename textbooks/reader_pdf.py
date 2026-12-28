#!/usr/bin/env python3
"""Print the reading edition (_r5_reader/bookN*.html) to PDF with WeasyPrint.
Run with the venv that has WeasyPrint:  /home/user/venv-py/bin/python reader_pdf.py [book1 book2 ...]
No browser needed. The fonts come from the page itself (render_r5.py KAI_FONT_FILE: the CFCS kai font). WeasyPrint
has no ruby layout, so each ruby is set as a small box with its reading above the character."""
import os, re, sys
from weasyprint import HTML, CSS
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_r5_reader')
EXTRA = CSS(string='''
@page { margin: 13mm 14mm 14mm; @bottom-center { content: counter(page); font: 8pt 'Andika', sans-serif; color: #777; } }
html, body { font-size: 13px !important; }
.rw { display: inline-block; text-align: center; line-height: 1.1; vertical-align: baseline; text-indent: 0; }
.rw .rt { display: block; font-size: .7rem; line-height: 1; color: #555; font-weight: 400;
          font-family: "Andika", "DejaVu Sans", sans-serif; }
.rw .rb { display: block; }
.cards { display: block !important; orphans: 1; widows: 1; }
.card, .card.small { display: inline-block !important; width: 48.5% !important; max-width: none !important; margin: 0 0 .5rem .3rem; }
''')
RUBY = re.compile(r'<ruby>(.*?)<rt>(.*?)</rt></ruby>')
names = sys.argv[1:] or [f'book{n}{t}' for n in (1, 2, 3, 4) for t in ('', '_teacher')]
for n in names:
    src = os.path.join(BASE, n + '.html')
    with open(src, encoding='utf-8') as f:
        page = RUBY.sub(r'<span class="rw"><span class="rt">\2</span><span class="rb">\1</span></span>', f.read())
    doc = HTML(string=page, base_url=src).render(stylesheets=[EXTRA])
    doc.write_pdf(os.path.join(BASE, n + '.pdf'))
    print(n, len(doc.pages), 'pages')
