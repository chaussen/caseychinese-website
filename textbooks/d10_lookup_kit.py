#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CFCS D10 frequency-lookup kit (Round 3). Rebuilds the collocation DB from scratch in ~5 min
on one core, then answers lookups. No layer decides anything: a count is evidence, 0 is *no evidence*.

  pip install jieba
  python3 d10_lookup_kit.py build            # downloads ~380 MB, writes cfcs_colloc.db (~115 MB)
  python3 d10_lookup_kit.py q 变成+现实 变成+真的 %张+卡片 %个+卡片     # % = SQL wildcard

Run it next to cfcs_vocab.json and content_b1..b4.json. Poles: original (Leipzig zho_news 2020 +
zho_wikipedia 2018), translated (OPUS News-Commentary + OpenSubtitles zh_cn, first 3M lines),
spoken (the subtitles alone — translated, but the only conversational evidence available).
Pairs are ordered, same clause, window <= 4 tokens, both words in the books' vocabulary.
Schema is compatible with colloc.py / idiom_gate.py (the 'textbook' pole is present but empty)."""
import sys, re, json, gzip, tarfile, io, os, sqlite3, urllib.request
from collections import Counter
SRC = {'news': 'https://downloads.wortschatz-leipzig.de/corpora/zho_news_2020_300K.tar.gz',
       'wiki': 'https://downloads.wortschatz-leipzig.de/corpora/zho_wikipedia_2018_300K.tar.gz',
       'nc':   'https://object.pouta.csc.fi/OPUS-News-Commentary/v16/mono/zh.txt.gz',
       'subs': 'https://object.pouta.csc.fi/OPUS-OpenSubtitles/v2018/mono/zh_cn.txt.gz'}
POLES = {'original': ['news', 'wiki'], 'translated': ['nc', 'subs'], 'spoken': ['subs'], 'textbook': []}
HAN = re.compile(r'[\u4e00-\u9fff]')
PUNCT = re.compile(r'[，。！？；：、“”‘’（）《》…—\s,.!?;:()\[\]"\'-]+')
TRAD = set('們這個為國來會時說對學還開關長門問間東車見貝頁風馬魚鳥點麼樣實體聲書畫愛應與業於寫發經過處樂無')
DB = 'cfcs_colloc.db'

def lines(src):
    fn = os.path.basename(SRC[src])
    if not os.path.exists(fn): print('downloading', fn); urllib.request.urlretrieve(SRC[src], fn)
    if src in ('news', 'wiki'):
        name = fn[:-7]; f = tarfile.open(fn).extractfile(f'{name}/{name}-sentences.txt')
        for l in io.TextIOWrapper(f, encoding='utf8'): yield l.split('\t', 1)[-1]
    else:
        for n, l in enumerate(gzip.open(fn, 'rt', encoding='utf8')):
            if src == 'subs' and n >= 3000000: break
            yield l

def build():
    import jieba; jieba.setLogLevel(60)
    V = set(json.load(open('cfcs_vocab.json')))
    for b in '1234':
        for m in re.findall(r'[\u4e00-\u9fff]{2,40}', open(f'content_b{b}.json', encoding='utf8').read()):
            V.update(jieba.cut(m))
    V = sorted(V); idx = {w: i for i, w in enumerate(V)}
    for w in V:
        if len(w) <= 4: jieba.add_word(w)
    counts = {}
    for src in SRC:
        uni, co, ntok = Counter(), Counter(), 0
        for l in lines(src):
            if any(c in TRAD for c in l): continue
            for seg in PUNCT.split(l):
                if len(seg) < 2: continue
                toks = [idx.get(w, -1) for w in jieba.cut(seg) if HAN.match(w)]; ntok += len(toks)
                for i, a in enumerate(toks):
                    if a < 0: continue
                    uni[a] += 1
                    for b in toks[i + 1:i + 5]:
                        if b >= 0: co[(a, b)] += 1
        counts[src] = (ntok, uni, co); print(src, ntok, 'tokens', len(co), 'pairs')
    if os.path.exists(DB): os.remove(DB)
    db = sqlite3.connect(DB)
    db.executescript('CREATE TABLE pole(pole TEXT,n INT);CREATE TABLE uni(w TEXT,pole TEXT,n INT);'
                     'CREATE TABLE co(a TEXT,b TEXT,pole TEXT,n INT);')
    for p, srcs in POLES.items():
        U, C, tot = Counter(), Counter(), 0
        for s in srcs: tot += counts[s][0]; U.update(counts[s][1]); C.update(counts[s][2])
        db.execute('INSERT INTO pole VALUES(?,?)', (p, tot))
        db.executemany('INSERT INTO uni VALUES(?,?,?)', [(V[i], p, n) for i, n in U.items()])
        db.executemany('INSERT INTO co VALUES(?,?,?,?)', [(V[a], V[b], p, n) for (a, b), n in C.items()])
    db.executescript('CREATE INDEX i1 ON uni(w);CREATE INDEX i2 ON co(a,b);CREATE INDEX i3 ON co(b);'); db.commit()

def q(args):
    db = sqlite3.connect(DB); tot = dict(db.execute('SELECT pole,n FROM pole'))
    for arg in args:
        a, b = arg.split('+')
        c = dict(db.execute('SELECT pole,SUM(n) FROM co WHERE a LIKE ? AND b LIKE ? GROUP BY pole', (a, b)))
        fa = dict(db.execute('SELECT pole,SUM(n) FROM uni WHERE w LIKE ? GROUP BY pole', (a,)))
        fb = dict(db.execute('SELECT pole,SUM(n) FROM uni WHERE w LIKE ? GROUP BY pole', (b,)))
        exp = fa.get('original', 0) * fb.get('original', 0) / max(tot['original'], 1) * 4
        print(f"{arg}: original {c.get('original',0)} (expected {exp:.1f}) · translated {c.get('translated',0)} "
              f"· spoken {c.get('spoken',0)} || f(a) orig/spoken {fa.get('original',0)}/{fa.get('spoken',0)} "
              f"f(b) {fb.get('original',0)}/{fb.get('spoken',0)}")

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'build': build()
    elif len(sys.argv) > 2 and sys.argv[1] == 'q': q(sys.argv[2:])
    else: print(__doc__)
