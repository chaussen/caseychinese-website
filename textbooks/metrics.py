# -*- coding: utf-8 -*-
"""Translationese / Europeanisation metrics. Regex only — no segmentation."""
import re
HAN  = re.compile(r'[\u4e00-\u9fff]')
SENT = re.compile(r'[^。！？…]*[。！？…]|[^。！？…]+$')
CLAU = re.compile(r'[，,；;：:。！？…]')
PRON = re.compile(r'他们|她们|它们|我们|你们|他|她|它|我|你')
PRON3= re.compile(r'他们|她们|它们|他|她|它')
CONN = re.compile(r'因为|所以|但是|可是|然而|而且|并且|虽然|尽管|如果|由于|因此|不但|不仅|除了|以及|同时|另外')
BA   = re.compile(r'把')
BEI  = re.compile(r'被|受到|遭到')
DE   = re.compile(r'的')
DECHAIN = re.compile(r'的[^，。！？；的]{1,6}的')
YIGE = re.compile(r'一个|一些|一种|一名|一位|一项|一场')
SHI  = re.compile(r'是')
JINX = re.compile(r'进行|作出|加以|给予|予以|实现|产生')      # light-verb calques
DUIYU= re.compile(r'对于|关于|在.{1,8}方面|在.{1,8}情况下|通过')

FEATURES = ['de_rate','dechain_rate','pron_rate','pron3_rate','pron_subj_rate','conn_rate',
            'ba_rate','bei_rate','yige_rate','shi_rate','lightverb_rate','prep_rate',
            'sent_len','clause_len','clauses_per_sent']

def profile(text):
    """text: a paragraph or block of Chinese. Returns a dict of rates."""
    h = len(HAN.findall(text))
    if h < 20: return None
    sents = [s for s in (x.strip() for x in SENT.findall(text)) if len(HAN.findall(s)) >= 3]
    if not sents: return None
    ns = len(sents)
    clauses = [c for c in CLAU.split(text) if len(HAN.findall(c)) >= 2]
    nc = max(len(clauses), 1)
    p100 = lambda rx: 100.0 * len(rx.findall(text)) / h
    subj = sum(1 for s in sents if PRON.match(s.lstrip('“”‘’「」 ')))
    return {
      'de_rate': p100(DE), 'dechain_rate': p100(DECHAIN),
      'pron_rate': p100(PRON), 'pron3_rate': p100(PRON3),
      'pron_subj_rate': 100.0 * subj / ns,
      'conn_rate': 100.0 * len(CONN.findall(text)) / ns,
      'ba_rate': p100(BA), 'bei_rate': p100(BEI), 'yige_rate': p100(YIGE),
      'shi_rate': p100(SHI), 'lightverb_rate': p100(JINX), 'prep_rate': p100(DUIYU),
      'sent_len': h / ns, 'clause_len': h / nc, 'clauses_per_sent': nc / ns,
    }

def blocks(path, size=400):
    buf = ''
    for line in open(path, encoding='utf-8'):
        buf += line.strip()
        if len(buf) >= size:
            yield buf; buf = ''
    if len(buf) >= 100: yield buf
