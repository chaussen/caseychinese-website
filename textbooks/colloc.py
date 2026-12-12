# -*- coding: utf-8 -*-
"""Layer A — collocation attestation against the CFCS-targeted frequency DB."""
import sqlite3, re, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
HAN = re.compile(r'^[\u4e00-\u9fff]+$')
PUNCT = re.compile(r'[，。！？；：、“”‘’（）《》…—\n\s]')
WIN = 4.0
ORIG = ('original', 'textbook')

# grammatical words: never the interesting half of a collocation
FUNC = set('的了着过地得和跟与或及也都很就还再又不没有是在把被从对给让叫要会能可以这那我你他她它们个一二三四五六七八九十'
           '什么怎么为什么可是但是所以因为如果虽然而且并且然后以后以前时候上面下面里面外面前面后面旁边一起没有'
           '吗呢吧啊呀哦嗯之其此该等各每些多少最更太很好不太还是或者以及由于因此')

class Colloc:
    def __init__(self, path=None):
        self.db = sqlite3.connect(path or os.path.join(HERE, 'cfcs_colloc.db'))
        self.tot = {r[0]: r[1] for r in self.db.execute('SELECT * FROM pole')}
        self.N = sum(self.tot[p] for p in ORIG)
        self._u, self._c = {}, {}

    def uni(self, w):
        if w not in self._u:
            d = {p: 0 for p in self.tot}
            for p, n in self.db.execute('SELECT pole,n FROM uni WHERE w=?', (w,)): d[p] = n
            self._u[w] = d
        return self._u[w]

    def co(self, a, b):
        k = (a, b)
        if k not in self._c:
            d = {p: 0 for p in self.tot}
            for p, n in self.db.execute('SELECT pole,n FROM co WHERE a=? AND b=?', (a, b)): d[p] = n
            self._c[k] = d
        return self._c[k]

    def f_orig(self, w):
        u = self.uni(w); return u['original'] + u['textbook'] * 30   # textbook upweighted (small corpus)

    def n_orig(self, a, b):
        c = self.co(a, b); return c['original'] + c['textbook'] * 30

    def score(self, a, b, min_f=40, min_exp=1.0):
        fa, fb = self.f_orig(a), self.f_orig(b)
        if min(fa, fb) < min_f: return None            # too rare to judge
        exp = fa * fb / self.N * WIN
        if exp < min_exp: return None
        obs = self.n_orig(a, b)
        tr = self.co(a, b)['translated']
        return {'a': a, 'b': b, 'f_a': fa, 'f_b': fb, 'expected': round(exp, 1),
                'obs': obs, 'obs_translated': tr,
                'surprise': round(math.log10(exp + 1) - math.log10(obs + 1), 3),
                'translated_only': obs == 0 and tr >= 3}

    def alternatives(self, slot, other, side, k=6, pos=None):
        """What does original Chinese actually put in this slot?  side='a' or 'b'.

        `pos` is the jieba tag of the word being replaced; candidates are filtered to
        the same coarse class, which is what stops the list filling with co-occurring
        nouns when you asked for a verb."""
        import jieba.posseg as _pg
        col = 'a' if side == 'a' else 'b'
        other_col = 'b' if side == 'a' else 'a'
        q = (f'SELECT {col}, SUM(CASE WHEN pole="textbook" THEN n*30 ELSE n END) s '
             f'FROM co WHERE {other_col}=? AND pole IN ("original","textbook") GROUP BY {col} '
             f'ORDER BY s DESC LIMIT 400')
        cls = (pos or '?')[0]
        out = []
        for w, sc in self.db.execute(q, (other,)):
            if w == slot or w in FUNC or not HAN.match(w) or len(w) > 4: continue
            if self.f_orig(w) < 30: continue
            if cls in 'vand':
                tags = [t for _, t in _pg.cut(w)]
                if not tags or tags[0][0] != cls: continue
            out.append((w, sc))
            if len(out) >= k: break
        return out

def pairs(text, pos_cut):
    """All content-word pairs within a clause, window <= 4."""
    out = []
    for seg in PUNCT.split(text):
        if len(seg) < 2: continue
        toks = [(w, f) for w, f in pos_cut(seg) if HAN.match(w)]
        for i, (w1, t1) in enumerate(toks):
            if w1 in FUNC: continue
            for j in range(i + 1, min(i + 5, len(toks))):
                w2, t2 = toks[j]
                if w2 in FUNC: continue
                kind = None
                if t1[0] == 'v' and t2[0] == 'n': kind = 'verb_object'
                elif t1[0] == 'n' and t2[0] == 'v': kind = 'subject_verb'
                elif t1[0] == 'a' and t2[0] == 'n': kind = 'adj_noun'
                elif t1[0] == 'n' and t2[0] == 'a': kind = 'noun_pred'
                elif t1[0] == 'd' and t2[0] in 'va': kind = 'adverb_head'
                elif t1[0] == 'v' and t2[0] == 'a': kind = 'verb_complement'
                elif t1[0] == 'q' and t2[0] == 'n': kind = 'classifier_noun'
                elif t1[0] == 'v' and t2[0] == 'v': kind = 'verb_verb'
                if kind: out.append({'kind': kind, 'a': w1, 'b': w2, 'gap': j - i - 1,
                                     'context': seg.strip()})
    return out
