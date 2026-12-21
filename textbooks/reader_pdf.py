#!/usr/bin/env python3
"""Print the reading edition (_r5_reader/bookN*.html) to PDF with WeasyPrint.
Run with the venv that has WeasyPrint:  /home/user/venv-py/bin/python reader_pdf.py [book1 book2 ...]
No browser needed. Ruby pinyin prints under the character (WeasyPrint has no ruby layout)."""
import os, sys
from weasyprint import HTML, CSS
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_r5_reader')
EXTRA = CSS(string='''
body, .zh, .char { font-family: "LXGW WenKai", "AR PL UKai CN", "WenQuanYi Zen Hei", serif; }
.en, .py, .pinyin, .small, .meta { font-family: "DejaVu Sans", "LXGW WenKai", sans-serif; }
ruby { display: inline-block; text-align: center; line-height: 1.1; vertical-align: top; }
rt { display: block; font-size: 0.5em; line-height: 1; }
''')
names = sys.argv[1:] or [f'book{n}{t}' for n in (1, 2, 3, 4) for t in ('', '_teacher')]
for n in names:
    src = os.path.join(BASE, n + '.html')
    doc = HTML(src).render(stylesheets=[EXTRA])
    doc.write_pdf(os.path.join(BASE, n + '.pdf'))
    print(n, len(doc.pages), 'pages')
