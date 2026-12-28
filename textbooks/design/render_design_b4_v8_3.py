#!/usr/bin/env python3
"""CFCS Book 4 (v8.3) Imageless Preview PDF Renderer — Extensible Multi-Band Design.

Reuses CFCS Series Band 4 pigment/typography tokens (Aubergine #833A7B; the CFCS kai font, LXGW WenKai),
Make-Me-a-Hanzi stroke-order SVG generation, Tianzige grids, and all Book 1 v7.4 layout fixes
(B1R-001..B1R-005), while adding full first-class support for all Book 4 v8.3 modules:
  - unit.spiral_links (温故知新 · cross-series links)
  - unit.core_sentences (核心句型 · opener card, B1R-004 style)
  - recite.appreciation_prompt (赏析思考)
  - text multi-form rendering (dialogue / article / prose / letter / speech)
  - culture.register_contrast (口语与书面语 · 跨文化对比)
  - take_home.parent_card_convention (可选家庭共读提示)
  - extension.reading multi-genre cards (letter / forum_post / notice / prose / email / interview / article)
  - extension.stretch_reading (深度阅读 / VCE 衔接: form badge, paragraphs, 45-term glossary, 24 after_tasks)
  - All 12 Book 4 exercise kinds with strict response_ui decoupling (none / blank / grid)
  - Clean labeled placeholders for draw_label visual slots (no image assets required)

Usage:
  python3 render_design_b4_v8_3.py \
      --content downloads/content_b4.json \
      --strokes work/bundle/textbooks/design/strokes/stroke-data.json \
      --out-pdf artifacts/file_generation/ttl=63d/output/book4_v8_3_imageless_preview.pdf \
      --out-html artifacts/file_generation/ttl=63d/intermediate/book4_v8_3_imageless_preview.html \
      --out-meta artifacts/file_generation/ttl=63d/intermediate/book4_v8_3_render_meta.json
"""
import argparse
import html
import json
import os
import re
import sys
import collections
from pathlib import Path

from weasyprint import HTML

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from render_r5 import KAI_FONT_FILE  # noqa: E402  (one place names the kai font)

# Series band configuration (inherited directly from render_design.py)
BANDS = {
    1: dict(book_zh="第一册", book_en="Book 1", pigment="朱", pig_en="Cinnabar",
            title="启蒙", subtitle="Band 1 · Foundation", years="Prep – Year 2",
            ac="#C0432B", ad="#82210E", at="#FFEBE3", at2="#FFD5C5", ar="#E9BFB5"),
    2: dict(book_zh="第二册", book_en="Book 2", pigment="青", pig_en="Celadon",
            title="初级", subtitle="Band 2 · Elementary", years="Year 3 – 4",
            ac="#217969", ad="#045248", at="#E1F5F0", at2="#C1EAE0", ar="#B7D1C9"),
    3: dict(book_zh="第三册", book_en="Book 3", pigment="靛", pig_en="Indigo",
            title="中级", subtitle="Band 3 · Intermediate", years="Year 5 – 6",
            ac="#2D62AF", ad="#183E7D", at="#E6F1FF", at2="#CCE1FF", ar="#BAC9DF"),
    4: dict(book_zh="第四册", book_en="Book 4", pigment="黛", pig_en="Aubergine",
            title="高级", subtitle="Band 4 · Senior", years="Year 9 – 10",
            ac="#833A7B", ad="#5D2255", at="#FAEBF7", at2="#F3D5ED", ar="#D6BDCF"),
}

NEUTRAL = dict(
    paper="#FDFAF6", paper2="#F7F4EE", paper3="#F0ECE5",
    ink="#2A241F", soft="#5C5550", faint="#8B8580",
    rule="#D9D3CC", rule2="#E6E2DC", halo="#FFFDF8",
)

CN_NUM = "零一二三四五六七八九十"

# Font stacks: the SC face always precedes the generic family, so fontconfig never picks a JP/KR cut.
PY = "'Andika', 'DejaVu Sans', 'Noto Sans CJK SC', sans-serif"
UI = "'DejaVu Sans', 'Noto Sans CJK SC', sans-serif"

GENRE_META = {
    "letter": ("书信", "Letter", "#6B3A7C"),
    "forum_post": ("校园论坛", "Forum Post", "#2D62AF"),
    "notice": ("通知", "Notice", "#B25E12"),
    "prose": ("叙事散文", "Prose", "#217969"),
    "email": ("电子邮件", "Email", "#1E6F7D"),
    "interview": ("专访", "Interview", "#8A3B5E"),
    "article": ("专栏文章", "Article", "#4A4E8C"),
    "dialogue": ("对话", "Dialogue", "#7B3A6E"),
    "speech": ("演讲稿", "Speech", "#833A7B"),
    "opinion_essay": ("议论文", "Opinion Essay", "#6D2E66"),
    "evaluative_article": ("评论文章", "Evaluative Article", "#3F4B87"),
    "formal_letter": ("正式建议信", "Formal Letter", "#1F6D70"),
}

KIND_LABELS = {
    "read_answer": ("阅读理解", "Read & Answer"),
    "write_sentence": ("造句写作", "Write a Sentence"),
    "listen_answer": ("听力理解", "Listen & Answer"),
    "speak": ("口头表达", "Speak"),
    "write_paragraph": ("段落写作", "Paragraph Writing"),
    "ask_answer": ("问答互动", "Ask & Answer"),
    "choose": ("选择辨析", "Choose"),
    "translate": ("中英互译", "Translate"),
    "fill_blank": ("选词填空", "Fill in the Blank"),
    "match": ("连线配对", "Match"),
    "draw_label": ("图示创作", "Draw & Label"),
    "reorder": ("排词成句", "Reorder"),
}

def esc(s):
    if s is None:
        return ""
    return html.escape(str(s), quote=True)

def fmt_inline_blanks(text):
    """Replace ＿＿ or ___ with crisp baseline-aligned inline blank rule (Patch 2)."""
    s = esc(text)
    s = re.sub(r"＿＿+|___+", '<span class="ibl"></span>', s)
    return s

def fmt_box1_line(text):
    """B1R-001: Replace closing blank with exactly 1 inline Tianzige box."""
    s = esc(text)
    return re.sub(r"＿＿+|___+", '<span class="box1"></span>', s, count=1)

def stroke_svg(ch, strokes_db, highlight_idx=None, size_mm=13, trace=False):
    """Render a Make-Me-a-Hanzi character inside a Tianzige square."""
    entry = strokes_db.get(ch)
    grid = (
        '<line x1="0" y1="512" x2="1024" y2="512" stroke="#E4D4E0" stroke-width="18" stroke-dasharray="36,28"/>'
        '<line x1="512" y1="0" x2="512" y2="1024" stroke="#E4D4E0" stroke-width="18" stroke-dasharray="36,28"/>'
        '<rect x="12" y="12" width="1000" height="1000" fill="none" stroke="#C9AEC2" stroke-width="24"/>'
    )
    if not entry or not entry.get("s"):
        color = "#C8B8C5" if trace else "#2A241F"
        return (
            f'<svg class="tz-svg" viewBox="0 0 100 100" style="width:{size_mm}mm;height:{size_mm}mm;">'
            f'<rect x="1" y="1" width="98" height="98" fill="#FFFDF8" stroke="#C9AEC2" stroke-width="2"/>'
            f'<line x1="0" y1="50" x2="100" y2="50" stroke="#E4D4E0" stroke-width="1.5" stroke-dasharray="3,2"/>'
            f'<line x1="50" y1="0" x2="50" y2="100" stroke="#E4D4E0" stroke-width="1.5" stroke-dasharray="3,2"/>'
            f'<text x="50" y="76" font-family="CFCSKai" font-size="72" text-anchor="middle" fill="{color}">{esc(ch)}</text>'
            f'</svg>'
        )
    paths = []
    for i, d in enumerate(entry["s"]):
        if trace:
            fill = "#D4C8D2"
        elif highlight_idx is None:
            fill = "#2A241F"
        elif i < highlight_idx:
            fill = "#4A4148"
        elif i == highlight_idx:
            fill = "#833A7B"
        else:
            fill = "#E5DCE3"
        paths.append(f'<path d="{d}" fill="{fill}"/>')
    return (
        f'<svg class="tz-svg" viewBox="0 0 1024 1024" style="width:{size_mm}mm;height:{size_mm}mm;background:#FFFDF8;">'
        f'{grid}'
        f'<g transform="scale(1,-1) translate(0,-900)">{"".join(paths)}</g>'
        f'</svg>'
    )

def empty_tianzige(size_mm=10):
    return (
        f'<svg class="tz-svg" viewBox="0 0 100 100" style="width:{size_mm}mm;height:{size_mm}mm;">'
        f'<rect x="1" y="1" width="98" height="98" fill="#FFFDF8" stroke="#C9AEC2" stroke-width="2"/>'
        f'<line x1="0" y1="50" x2="100" y2="50" stroke="#E8DCE5" stroke-width="1.2" stroke-dasharray="3,2"/>'
        f'<line x1="50" y1="0" x2="50" y2="100" stroke="#E8DCE5" stroke-width="1.2" stroke-dasharray="3,2"/>'
        f'</svg>'
    )

def render_char_card(card, strokes_db, tier_label=None):
    ch = card["character"]
    py = card.get("pinyin", "")
    en = card.get("meaning_en", "")
    rad = card.get("radical", "")
    sc = card.get("stroke_count", "")
    ety = card.get("etymology") or {}
    ety_zh = ety.get("zh", "")
    ety_en = ety.get("en", "")
    ety_kind = ety.get("kind", "")
    cmps = card.get("compounds") or []
    ex = card.get("example_sentence") or {}

    if ch not in strokes_db:
        MISSING_STROKES.add(ch)

    # Compact stroke-order step strip (up to 6 key steps, or all if <= 6)
    entry = strokes_db.get(ch)
    steps_html = ""
    if entry and entry.get("s"):
        n_s = len(entry["s"])
        if n_s <= 6:
            idxs = list(range(n_s))
        else:
            # Show first 2, middle, and last 3 steps cleanly (6 boxes)
            idxs = [0, 1, n_s // 2 - 1, n_s - 3, n_s - 2, n_s - 1]
            idxs = sorted(set(i for i in idxs if 0 <= i < n_s))
        steps_html = "".join(
            f'<div class="st-item">{stroke_svg(ch, strokes_db, highlight_idx=i, size_mm=6.4)}<span class="st-n">{i+1}</span></div>'
            for i in idxs
        )

    cmp_html = " · ".join(
        f'<span class="kai">{esc(c.get("word",""))}</span> <span class="cpy">{esc(c.get("pinyin",""))}</span>'
        for c in cmps[:4]
    )
    tier_pill = f'<span class="tier-pill">{esc(tier_label)}</span>' if tier_label else ""
    ety_tag = f'<span class="ety-tag">{esc(ety_kind)}</span>' if ety_kind else ""

    return f'''
    <div class="ccard">
      <div class="ccard-top">
        <div class="ccard-left">
          {stroke_svg(ch, strokes_db, size_mm=16.5)}
          <div class="trace-row">
            {stroke_svg(ch, strokes_db, size_mm=7.9, trace=True)}
            {empty_tianzige(size_mm=7.9)}
          </div>
        </div>
        <div class="ccard-mid">
          <div class="ccard-hd">
            <span class="ccard-py">{esc(py)}</span>
            <span class="ccard-meta">{esc(sc)}画 · 部首 <span class="kai">{esc(rad)}</span></span>
            {tier_pill}
          </div>
          <div class="ccard-en">{esc(en)}</div>
          <div class="ccard-st-strip">{steps_html}</div>
          {f'<div class="ccard-cmp">{cmp_html}</div>' if cmp_html else ''}
        </div>
      </div>
      <div class="ccard-ety">
        <div class="ety-zh">{ety_tag}{esc(ety_zh)}</div>
        {f'<div class="ety-en">{esc(ety_en)}</div>' if ety_en else ''}
      </div>
      {f'<div class="ccard-ex"><span class="ex-zh kai">{esc(ex.get("zh",""))}</span> <span class="ex-py">{esc(ex.get("pinyin",""))}</span><div class="ex-en">{esc(ex.get("en",""))}</div></div>' if ex.get("zh") else ''}
    </div>
    '''

def icon_sun():
    return (
        '<svg class="ic-sun" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="#833A7B" stroke-width="2" stroke-linecap="round">'
        '<circle cx="12" cy="12" r="4.2" fill="#F3D5ED"/>'
        '<line x1="12" y1="2.2" x2="12" y2="5.0"/><line x1="12" y1="19.0" x2="12" y2="21.8"/>'
        '<line x1="2.2" y1="12" x2="5.0" y2="12"/><line x1="19.0" y1="12" x2="21.8" y2="12"/>'
        '<line x1="5.1" y1="5.1" x2="7.0" y2="7.0"/><line x1="17.0" y1="17.0" x2="18.9" y2="18.9"/>'
        '<line x1="18.9" y1="5.1" x2="17.0" y2="7.0"/><line x1="7.0" y1="17.0" x2="5.1" y2="18.9"/>'
        '</svg>'
    )

MISSING_STROKES = set()

def block_header(label_zh, label_en, sub=None):
    sub_html = f'<span class="bh-sub">{esc(sub)}</span>' if sub else ""
    return f'<div class="bh"><span class="bh-bar"></span><span class="bh-zh kai">{esc(label_zh)}</span><span class="bh-en">{esc(label_en)}</span>{sub_html}</div>'

def genre_badge(gkey, custom_zh=None, custom_en=None):
    zh, en, col = GENRE_META.get(gkey, (gkey or "阅读", gkey or "Reading", "#833A7B"))
    if custom_zh:
        zh = custom_zh
    if custom_en:
        en = custom_en
    return f'<span class="gbadge" style="background:{col};">{esc(zh)} · {esc(en)}</span>'

def render_response_area(item):
    ui = item.get("response_ui", "none")
    kind = item.get("kind", "")
    if kind == "draw_label":
        return (
            '<div class="draw-placeholder">'
            '<div class="draw-ph-badge">图位 / 创作区 · Visual / Drawing Area</div>'
            '<div class="draw-ph-note">请在框内完成手绘示意图、时间标注或演讲卡片草图（无图预览版保留完整排版空间）</div>'
            '</div>'
        )
    if ui == "grid":
        if kind == "write_paragraph":
            rows = 4
            cols = 15
        elif kind == "write_sentence":
            rows = 2
            cols = 15
        else:
            rows = 1
            cols = 12
        grid_rows = []
        for _ in range(rows):
            cells = "".join('<span class="gcell"></span>' for _ in range(cols))
            grid_rows.append(f'<div class="grow">{cells}</div>')
        return f'<div class="write-grid">{"".join(grid_rows)}</div>'
    if ui == "blank":
        n_q = len(item.get("questions_zh") or [])
        n_lines = max(2, min(n_q, 4)) if n_q else (3 if kind == "write_paragraph" else 1)
        if kind in ("write_paragraph", "translate", "read_answer", "listen_answer"):
            lines = "".join('<div class="wline"></div>' for _ in range(n_lines))
            return f'<div class="wlines">{lines}</div>'
        return '<div class="wline-short"></div>'
    return ""

def render_exercise(idx, item):
    kind = item.get("kind", "")
    kzh, ken = KIND_LABELS.get(kind, (kind, kind))
    tier = item.get("tier")
    tier_badge = f'<span class="ex-tier ext">拓展</span>' if tier == "extension" else ""
    pzh = item.get("prompt_zh", "")
    pen = item.get("prompt_en", "")
    parts = []
    parts.append(
        f'<div class="ex-hd">'
        f'<span class="ex-num">{idx}</span>'
        f'<span class="ex-kind">{esc(kzh)} <span class="ex-kind-en">{esc(ken)}</span></span>'
        f'{tier_badge}'
        f'</div>'
    )
    if pzh:
        parts.append(f'<div class="ex-pzh kai">{fmt_inline_blanks(pzh)}</div>')
    if pen:
        parts.append(f'<div class="ex-pen">{esc(pen)}</div>')

    # Word bank
    if item.get("word_bank"):
        wb = " · ".join(f'<span class="kai">{esc(w)}</span>' for w in item["word_bank"])
        parts.append(f'<div class="ex-wb">词库：{wb}</div>')

    # Stem
    stem = item.get("stem_zh")
    if isinstance(stem, list) and stem:
        if kind == "choose":
            opts = "".join(
                f'<div class="ex-opt"><span class="opt-l">{chr(65+i)}</span> <span class="kai">{esc(x)}</span></div>'
                for i, x in enumerate(stem)
            )
            parts.append(f'<div class="ex-opts">{opts}</div>')
        else:
            st_items = "".join(f'<div class="ex-stem-li kai">{fmt_inline_blanks(s)}</div>' for s in stem if isinstance(s, str))
            if st_items:
                parts.append(f'<div class="ex-stem">{st_items}</div>')
    elif isinstance(stem, str) and stem.strip():
        parts.append(f'<div class="ex-stem kai">{fmt_inline_blanks(stem)}</div>')

    # Options (dict or list)
    opts = item.get("options")
    if isinstance(opts, list) and opts:
        opt_html = []
        for i, o in enumerate(opts):
            if isinstance(o, dict):
                lbl = o.get("label") or chr(65 + i)
                txt = o.get("zh") or o.get("text") or o.get("en") or ""
            else:
                lbl = chr(65 + i)
                txt = str(o)
            opt_html.append(f'<div class="ex-opt"><span class="opt-l">{esc(lbl)}</span> <span class="kai">{esc(txt)}</span></div>')
        parts.append(f'<div class="ex-opts">{"".join(opt_html)}</div>')

    # Match pairs
    pairs = item.get("pairs")
    if isinstance(pairs, list) and pairs:
        rows = []
        for p in pairs:
            if isinstance(p, dict):
                l = p.get("left") or p.get("zh") or ""
                r = p.get("right") or p.get("en") or ""
                rows.append(f'<tr><td class="kai">{esc(l)}</td><td class="match-gap">◯ ─────── ◯</td><td>{esc(r)}</td></tr>')
        if rows:
            parts.append(f'<table class="match-tbl">{"".join(rows)}</table>')

    # Questions list
    qzh = item.get("questions_zh") or []
    qen = item.get("questions_en") or []
    if qzh:
        qlis = []
        for qi, q in enumerate(qzh):
            qe = qen[qi] if qi < len(qen) else ""
            qlis.append(
                f'<li><span class="kai">{fmt_inline_blanks(q)}</span>'
                + (f'<div class="q-en">{esc(qe)}</div>' if qe else "")
                + f'</li>'
            )
        parts.append(f'<ol class="ex-qs">{"".join(qlis)}</ol>')

    parts.append(render_response_area(item))
    return f'<div class="ex-item">{"".join(parts)}</div>'

def render_text_block(tb):
    form = tb.get("form") or tb.get("text_type") or "prose"
    title = tb.get("title_zh", "")
    setting = tb.get("setting")
    body = []
    body.append(f'<div class="text-hd">{genre_badge(form)}<span class="text-title kai">{esc(title)}</span></div>')
    if setting:
        if isinstance(setting, dict):
            szh = setting.get("zh", "")
            sen = setting.get("en", "")
            if szh:
                body.append(f'<div class="text-setting kai" style="font-style:normal;">{esc(szh)}</div>')
            if sen:
                body.append(f'<div class="text-setting" style="margin-top:-1.8mm;">{esc(sen)}</div>')
        else:
            body.append(f'<div class="text-setting">{esc(setting)}</div>')

    if tb.get("turns"):
        turns_html = []
        for i, t in enumerate(tb["turns"]):
            spk = t.get("speaker_zh") or t.get("speaker") or ""
            line = t.get("line_zh", "")
            side = "spk-a" if i % 2 == 0 else "spk-b"
            turns_html.append(
                f'<div class="turn {side}">'
                f'<div class="turn-spk kai">{esc(spk)}</div>'
                f'<div class="turn-line kai">{esc(line)}</div>'
                f'</div>'
            )
        body.append(f'<div class="turns">{"".join(turns_html)}</div>')
    elif tb.get("paragraphs_zh"):
        cls = f"prose-body form-{esc(form)}"
        ps = "".join(f'<p class="kai">{esc(p)}</p>' for p in tb["paragraphs_zh"])
        body.append(f'<div class="{cls}">{ps}</div>')

    at = tb.get("after_tasks") or []
    if at:
        alis = "".join(
            f'<li><span class="kai">{esc(t.get("zh",""))}</span>'
            + (f'<div class="at-en">{esc(t["en"])}</div>' if t.get("en") else "")
            for t in at
        )
        body.append(f'<div class="after-box"><div class="after-hd">读后思考 · After Reading</div><ol>{alis}</ol></div>')
    return f'<div class="text-card">{"".join(body)}</div>'

def render_extension_reading(rd):
    gkey = rd.get("text_type") or rd.get("form") or "prose"
    title_zh = rd.get("title_zh", "")
    title_en = rd.get("title_en", "")
    paras = rd.get("paragraphs_zh") or []
    ps = "".join(f'<p class="kai">{esc(p)}</p>' for p in paras)

    at = rd.get("after_tasks") or []
    at_html = ""
    if at:
        alis = "".join(
            f'<li><span class="kai">{esc(t.get("zh",""))}</span>'
            + (f'<div class="at-en">{esc(t["en"])}</div>' if t.get("en") else "")
            for t in at
        )
        at_html = f'<div class="after-box"><div class="after-hd">阅读理解与文体观察 · Questions</div><ol>{alis}</ol></div>'

    return f'''
    <div class="ext-read-card genre-{esc(gkey)}">
      <div class="er-hd">
        {genre_badge(gkey)}
        <div class="er-titles">
          <div class="er-tzh kai">{esc(title_zh)}</div>
          {f'<div class="er-ten">{esc(title_en)}</div>' if title_en else ''}
        </div>
      </div>
      <div class="er-body">{ps}</div>
      {at_html}
    </div>
    '''

def render_stretch_reading(sr):
    gkey = sr.get("form", "article")
    fzh = sr.get("form_label_zh", "")
    fen = sr.get("form_label_en", "")
    title_zh = sr.get("title_zh", "")
    title_en = sr.get("title_en", "")
    paras = sr.get("paragraphs_zh") or []
    glossary = sr.get("glossary") or []
    tasks = sr.get("after_tasks") or []

    ps = "".join(f'<p class="kai">{esc(p)}</p>' for p in paras)
    grows = "".join(
        f'<div class="sr-gitem">'
        f'<span class="sr-gt kai">{esc(g.get("term_zh",""))}</span> '
        f'<span class="sr-gp">{esc(g.get("pinyin",""))}</span> '
        f'<span class="sr-ge">{esc(g.get("en",""))}</span>'
        + (f'<div class="sr-gn kai">{esc(g["note_zh"])}</div>' if g.get("note_zh") else "")
        + f'</div>'
        for g in glossary
    )
    tlis = "".join(
        f'<li><span class="kai">{esc(t.get("prompt_zh",""))}</span>'
        + (f'<span class="focus-tag">{esc(t["focus"])}</span>' if t.get("focus") else "")
        + (f'<div class="at-en">{esc(t["prompt_en"])}</div>' if t.get("prompt_en") else "")
        + f'<div class="wline"></div></li>'
        for t in tasks
    )

    return f'''
    <div class="stretch-card">
      <div class="sr-banner">
        <span class="sr-kicker">{esc(sr.get("label_zh","深度阅读"))} · {esc(sr.get("label_en","Stretch Reading"))}</span>
        {genre_badge(gkey, fzh, fen)}
      </div>
      <div class="sr-tzh kai">{esc(title_zh)}</div>
      {f'<div class="sr-ten">{esc(title_en)}</div>' if title_en else ''}
      <div class="sr-body">{ps}</div>
      {f'<div class="sr-gloss"><div class="sr-ghd">词汇注释 · Glossary ({len(glossary)})</div><div class="sr-ggrid">{grows}</div></div>' if glossary else ''}
      {f'<div class="sr-tasks"><div class="sr-thd">思辨与理解 · Reading Tasks</div><ol>{tlis}</ol></div>' if tasks else ''}
    </div>
    '''

def build_css(cfg, kai_font_uri):
    return f'''
@font-face {{
  font-family: 'CFCSKai';
  src: url('{kai_font_uri}') format('truetype');
  font-weight: normal;
  font-style: normal;
}}
@page {{
  size: 216mm 303mm;
  margin: 18mm 17mm 19mm 17mm;
  background: {NEUTRAL['paper']};
  @bottom-left {{
    content: "{cfg['book_zh']} · {cfg['title']}";
    font-family: 'CFCSKai', serif;
    font-size: 7.5pt;
    color: {NEUTRAL['faint']};
  }}
  @bottom-right {{
    content: counter(page);
    font-family: {UI};
    font-size: 8pt;
    font-weight: bold;
    color: {cfg['ad']};
  }}
}}
@page cover {{
  margin: 0;
  @bottom-left {{ content: none; }}
  @bottom-right {{ content: none; }}
}}
@page fm {{
  @bottom-left {{ content: "Casey Foundation Chinese School · {cfg['book_en']}"; font-family: {UI}; font-size: 7pt; color: {NEUTRAL['faint']}; }}
}}

* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  padding: 0;
  font-family: 'DejaVu Sans', 'Noto Sans CJK SC', sans-serif;
  font-size: 9pt;
  line-height: 1.5;
  color: {NEUTRAL['ink']};
  background: {NEUTRAL['paper']};
}}
.kai {{ font-family: 'CFCSKai', serif; }}
.conv-py, .cs-py, .ppy, .ccard-py, .ex-py, .cpy, .voc-py, .sr-gp, .py {{ font-family: {PY}; }}
.page-break {{ break-before: page; page-break-before: always; }}
.avoid-break {{ break-inside: avoid; page-break-inside: avoid; }}

/* Cover */
.cover-page {{
  page: cover;
  width: 216mm;
  height: 303mm;
  background: linear-gradient(155deg, {cfg['ad']} 0%, {cfg['ac']} 58%, #9D4C92 100%);
  color: #fff;
  padding: 28mm 22mm 24mm 22mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
}}
.cover-frame {{
  border: 1.2pt solid rgba(255,255,255,0.45);
  border-radius: 6mm;
  padding: 18mm 14mm;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.cover-series {{
  letter-spacing: 2.5pt;
  font-size: 9pt;
  opacity: 0.9;
}}
.cover-center {{
  text-align: center;
  margin-top: -10mm;
}}
.cover-pigment {{
  display: inline-block;
  width: 18mm;
  height: 18mm;
  line-height: 18mm;
  border-radius: 50%;
  background: rgba(255,255,255,0.16);
  border: 1pt solid rgba(255,255,255,0.55);
  font-size: 20pt;
  margin-bottom: 6mm;
}}
.cover-book {{ font-size: 15pt; letter-spacing: 3pt; opacity: 0.95; margin-bottom: 3mm; }}
.cover-title {{ font-size: 62pt; line-height: 1.1; letter-spacing: 12pt; margin: 0 0 4mm 0; }}
.cover-sub {{ font-size: 14pt; letter-spacing: 1.5pt; opacity: 0.92; margin-bottom: 2mm; }}
.cover-years {{ font-size: 10.5pt; opacity: 0.82; }}
.cover-badge {{
  display: inline-block;
  margin-top: 9mm;
  padding: 2mm 6mm;
  border-radius: 20pt;
  background: rgba(255,255,255,0.18);
  font-size: 8.5pt;
  letter-spacing: 0.5pt;
}}
.cover-footer {{
  text-align: center;
  border-top: 0.6pt solid rgba(255,255,255,0.35);
  padding-top: 6mm;
}}
.cover-school-zh {{ font-size: 15pt; letter-spacing: 4pt; margin-bottom: 1.5mm; }}
.cover-school-en {{ font-size: 8.5pt; letter-spacing: 1pt; opacity: 0.85; }}

/* Front Matter */
.fm-section {{ page: fm; }}
.fm-hd {{
  border-bottom: 1.8pt solid {cfg['ac']};
  padding-bottom: 2.5mm;
  margin-bottom: 5mm;
}}
.fm-hd-zh {{ font-size: 20pt; color: {cfg['ad']}; margin-right: 4mm; }}
.fm-hd-en {{ font-size: 11pt; color: {NEUTRAL['soft']}; }}
.dear-p {{ font-size: 11.5pt; line-height: 1.85; margin: 0 0 3.5mm 0; }}
.dear-en {{ font-size: 8.8pt; line-height: 1.6; color: {NEUTRAL['soft']}; background: {NEUTRAL['paper2']}; padding: 4mm; border-radius: 2.5mm; margin-top: 4mm; }}
.conv-grid {{ display: flex; flex-wrap: wrap; gap: 3mm; }}
.conv-item {{ width: 48.5%; border: 0.6pt solid {cfg['ar']}; border-radius: 2mm; padding: 2.5mm 3mm; background: #fff; break-inside: avoid; }}
.conv-zh {{ font-size: 11pt; color: {cfg['ad']}; font-weight: bold; }}
.conv-py {{ font-size: 7.5pt; color: {NEUTRAL['faint']}; margin-left: 2mm; }}
.conv-en {{ font-size: 7.8pt; color: {NEUTRAL['soft']}; margin-top: 1mm; line-height: 1.4; }}

.toc-tbl {{ width: 100%; table-layout: fixed; border-collapse: collapse; margin-top: 2mm; word-wrap: break-word; }}
.toc-tbl th {{
  text-align: left; font-size: 7.5pt; color: {cfg['ad']};
  border-bottom: 1.2pt solid {cfg['ac']}; padding: 2mm 1.5mm;
}}
.toc-tbl td {{
  font-size: 8.5pt; border-bottom: 0.5pt solid {NEUTRAL['rule2']}; padding: 2.3mm 1.5mm; vertical-align: top;
}}
.toc-pg::after {{ content: target-counter(attr(href), page); font-weight: bold; color: {cfg['ad']}; }}
.toc-link {{ text-decoration: none; color: inherit; }}

.chip-grid {{ display: flex; flex-wrap: wrap; gap: 2.2mm; margin-top: 3mm; }}
.char-chip {{
  width: 14mm; height: 14mm; line-height: 14mm; text-align: center;
  border: 0.6pt solid {cfg['ar']}; border-radius: 1.8mm; background: #fff; font-size: 15pt;
}}
.inst-tbl {{ width: 100%; border-collapse: collapse; margin-top: 3mm; }}
.inst-tbl th {{ text-align: left; font-size: 7.5pt; color: {cfg['ad']}; border-bottom: 1pt solid {cfg['ac']}; padding: 1.5mm; }}
.inst-tbl td {{ font-size: 8.5pt; border-bottom: 0.5pt solid {NEUTRAL['rule2']}; padding: 1.6mm; }}

/* Unit Opener */
.unit-opener {{
  background: {cfg['at']};
  border: 1pt solid {cfg['ar']};
  border-left: 4pt solid {cfg['ac']};
  border-radius: 3mm;
  padding: 5mm 6mm;
  margin-bottom: 5mm;
  break-inside: avoid;
}}
.uo-top {{ display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 2mm; }}
.uo-num {{ font-size: 10pt; color: {cfg['ac']}; font-weight: bold; letter-spacing: 1pt; }}
.uo-title-zh {{ font-size: 24pt; color: {cfg['ad']}; margin: 0 3mm; }}
.uo-title-en {{ font-size: 12pt; color: {NEUTRAL['soft']}; }}
.uo-anchor {{
  display: inline-block; width: 11mm; height: 11mm; line-height: 11mm; text-align: center;
  border-radius: 50%; background: {cfg['ac']}; color: #fff; font-size: 16pt;
}}

/* Core Sentences Box (B1R-004) */
.cs-box {{
  background: #fff;
  border: 0.8pt solid {cfg['ar']};
  border-radius: 2.5mm;
  padding: 3.5mm 4mm;
  margin: 3mm 0 3mm 0;
  break-inside: avoid;
}}
.box-mini-hd {{ font-size: 8pt; font-weight: bold; color: {cfg['ad']}; margin-bottom: 2mm; letter-spacing: 0.3pt; }}
.cs-grid {{ display: flex; flex-direction: column; gap: 2mm; }}
.cs-row {{ border-left: 2pt solid {cfg['ac']}; padding-left: 2.5mm; }}
.cs-py {{ font-size: 7.5pt; color: {cfg['ac']}; line-height: 1.25; }}
.cs-zh {{ font-size: 10.5pt; color: {NEUTRAL['ink']}; line-height: 1.4; }}
.cs-en {{ font-size: 7.6pt; color: {NEUTRAL['soft']}; }}
.cs-note {{ font-size: 7.2pt; color: {NEUTRAL['faint']}; font-style: italic; }}

/* Spiral Links (B4 v8.3 new) */
.spiral-box {{
  background: {NEUTRAL['paper2']};
  border: 0.7pt dashed {cfg['ar']};
  border-radius: 2.5mm;
  padding: 3mm 4mm;
  margin-bottom: 4mm;
  break-inside: avoid;
}}
.sp-row {{ display: flex; gap: 2.5mm; }}
.sp-item {{ flex: 1; background: #fff; border: 0.5pt solid {NEUTRAL['rule']}; border-radius: 2mm; padding: 2mm 2.5mm; }}
.sp-ref {{ display: inline-block; font-size: 6.8pt; font-weight: bold; color: #fff; background: {cfg['ac']}; border-radius: 1.2mm; padding: 0.3mm 1.5mm; margin-right: 1.2mm; }}
.sp-prior {{ font-size: 10.5pt; color: {cfg['ad']}; font-weight: bold; }}
.sp-ext {{ font-size: 8pt; color: {NEUTRAL['ink']}; margin-top: 1mm; }}
.sp-note {{ font-size: 6.9pt; color: {NEUTRAL['faint']}; margin-top: 0.8mm; line-height: 1.3; }}

/* Block Header */
.bh {{
  display: flex; align-items: baseline; gap: 2.5mm;
  margin: 5mm 0 2.8mm 0;
  border-bottom: 0.9pt solid {cfg['ar']};
  padding-bottom: 1.2mm;
  break-after: avoid;
}}
.bh-bar {{ display: inline-block; width: 2.2mm; height: 4.5mm; background: {cfg['ac']}; border-radius: 0.6mm; align-self: center; }}
.bh-zh {{ font-size: 13.5pt; color: {cfg['ad']}; }}
.bh-en {{ font-size: 8.5pt; color: {NEUTRAL['soft']}; }}
.bh-sub {{ font-size: 7.5pt; color: {NEUTRAL['faint']}; margin-left: auto; }}

/* Review */
.rev-card {{ background: #fff; border: 0.6pt solid {NEUTRAL['rule']}; border-radius: 2mm; padding: 3mm 4mm; break-inside: avoid; }}
.rev-chars {{ display: flex; flex-wrap: wrap; gap: 2mm; margin-bottom: 2.5mm; }}
.rev-ch {{ padding: 1mm 2.5mm; border: 0.6pt solid {cfg['ar']}; border-radius: 1.5mm; background: {cfg['at']}; font-size: 11.5pt; color: {cfg['ad']}; }}
.rev-list {{ margin: 1.5mm 0 0 4.5mm; padding: 0; font-size: 9.5pt; }}
.rev-list li {{ margin-bottom: 1.5mm; }}
.rev-en {{ font-size: 7.5pt; color: {NEUTRAL['soft']}; }}

/* Recite (Poem starts on new page per Patch 5; B1R-002 pinyin above Hanzi) */
.recite-card {{
  background: {NEUTRAL['paper2']};
  border: 0.8pt solid {cfg['ar']};
  border-radius: 3mm;
  padding: 5mm 6mm;
  break-inside: avoid;
}}
.poem-hd {{ text-align: center; margin-bottom: 3.5mm; }}
.poem-title {{ font-size: 17pt; color: {cfg['ad']}; }}
.poem-meta {{ font-size: 8.5pt; color: {NEUTRAL['soft']}; margin-top: 1mm; }}
.poem-lines {{ text-align: center; margin: 3mm 0 4mm 0; }}
.pline {{ margin-bottom: 3mm; }}
.ppy {{ font-size: 8.5pt; color: {cfg['ac']}; line-height: 1.25; margin-bottom: 0.6mm; }}
.pzh {{ font-size: 15pt; color: {NEUTRAL['ink']}; letter-spacing: 1pt; line-height: 1.35; }}
.poem-gloss {{ font-size: 8.2pt; color: {NEUTRAL['soft']}; text-align: center; font-style: italic; margin-bottom: 3mm; }}
.apprec-box {{
  background: #fff; border-left: 3pt solid {cfg['ac']}; border-radius: 1.5mm;
  padding: 2.5mm 3.5mm; margin-top: 3mm;
}}
.apprec-hd {{ font-size: 7.8pt; font-weight: bold; color: {cfg['ad']}; margin-bottom: 1mm; }}
.apprec-zh {{ font-size: 10pt; }}
.apprec-en {{ font-size: 7.6pt; color: {NEUTRAL['soft']}; margin-top: 0.8mm; }}

/* Character Cards (2 per row, B4 SIZES spec) */
.cards-grid {{ display: block; }}
.ccard-row {{ display: flex; gap: 3mm; margin-bottom: 3mm; break-inside: avoid; page-break-inside: avoid; }}
.ccard-spacer {{ width: 49%; flex: 1; }}
.ccard {{
  width: 49%;
  flex: 1;
  border: 0.6pt solid {cfg['ar']};
  border-radius: 2mm;
  background: #fff;
  padding: 2.2mm 2.5mm;
  break-inside: avoid;
}}
.ccard-top {{ display: flex; gap: 2.5mm; align-items: flex-start; }}
.ccard-left {{ width: 17mm; flex-shrink: 0; }}
.trace-row {{ display: flex; gap: 0.7mm; margin-top: 1mm; }}
.tz-svg {{ display: block; }}
.ccard-mid {{ flex: 1; min-width: 0; }}
.ccard-hd {{ display: flex; align-items: baseline; flex-wrap: wrap; gap: 1.8mm; }}
.ccard-py {{ font-size: 10.5pt; font-weight: bold; color: {cfg['ad']}; }}
.ccard-meta {{ font-size: 7pt; color: {NEUTRAL['faint']}; }}
.tier-pill {{ font-size: 6.5pt; color: #fff; background: {cfg['ac']}; padding: 0.2mm 1.4mm; border-radius: 1mm; }}
.ccard-en {{ font-size: 7.8pt; color: {NEUTRAL['soft']}; margin: 0.6mm 0 1.2mm 0; }}
.ccard-st-strip {{ display: flex; gap: 0.8mm; flex-wrap: wrap; margin-bottom: 1.2mm; }}
.st-item {{ display: flex; flex-direction: column; align-items: center; }}
.st-n {{ font-size: 5.5pt; color: {NEUTRAL['faint']}; line-height: 1.1; }}
.ccard-cmp {{ font-size: 8pt; color: {NEUTRAL['ink']}; border-top: 0.4pt solid {NEUTRAL['rule2']}; padding-top: 1mm; }}
.cpy {{ font-size: 6.8pt; color: {NEUTRAL['faint']}; }}
.ccard-ety {{ margin-top: 1.4mm; border-top: 0.4pt solid {NEUTRAL['rule2']}; padding-top: 1.2mm; }}
.ety-tag {{ display: inline-block; font-size: 6pt; color: {cfg['ac']}; border: 0.4pt solid {cfg['ar']}; border-radius: 0.8mm; padding: 0 1mm; margin-right: 1mm; vertical-align: middle; }}
.ety-zh {{ font-size: 8.2pt; line-height: 1.42; color: {NEUTRAL['ink']}; }}
.ety-en {{ font-size: 6.9pt; line-height: 1.32; color: {NEUTRAL['soft']}; margin-top: 0.5mm; }}
.ccard-ex {{ margin-top: 1.2mm; background: {NEUTRAL['paper2']}; border-radius: 1.2mm; padding: 1.2mm 1.8mm; }}
.ex-zh {{ font-size: 8.3pt; color: {NEUTRAL['ink']}; }}
.ex-py {{ font-size: 6.7pt; color: {cfg['ac']}; margin-left: 1mm; }}
.ex-en {{ font-size: 6.8pt; color: {NEUTRAL['soft']}; }}

.rec-row {{
  margin-top: 3mm; background: {cfg['at']}; border: 0.6pt solid {cfg['ar']};
  border-radius: 2mm; padding: 2.2mm 3.5mm; display: flex; align-items: center; gap: 3mm; break-inside: avoid;
}}
.rec-row-lbl {{ font-size: 8pt; font-weight: bold; color: {cfg['ad']}; white-space: nowrap; }}
.rec-row-chars {{ font-size: 13pt; letter-spacing: 3mm; color: {NEUTRAL['ink']}; }}

/* Vocabulary (3 cols per B4 SIZES spec) */
.voc-grid {{ display: flex; flex-wrap: wrap; gap: 2mm; }}
.voc-item {{
  width: 32.3%; border: 0.5pt solid {NEUTRAL['rule']}; border-radius: 1.5mm;
  padding: 1.8mm 2.2mm; background: #fff; break-inside: avoid;
}}
.voc-w {{ font-size: 11pt; color: {cfg['ad']}; font-weight: bold; }}
.voc-py {{ font-size: 7.4pt; color: {cfg['ac']}; margin-left: 1mm; }}
.voc-en {{ font-size: 7.4pt; color: {NEUTRAL['soft']}; margin-top: 0.4mm; }}
.voc-core {{ font-size: 6pt; color: {cfg['ac']}; float: right; border: 0.4pt solid {cfg['ar']}; border-radius: 0.8mm; padding: 0 1mm; }}

/* Genre Badge */
.gbadge {{
  display: inline-block; font-size: 7pt; color: #fff; font-weight: bold;
  padding: 0.6mm 2.2mm; border-radius: 1.2mm; letter-spacing: 0.3pt; vertical-align: middle; margin-right: 2mm;
}}

/* Text Block */
.text-card {{ background: #fff; border: 0.7pt solid {cfg['ar']}; border-radius: 2.5mm; padding: 4mm 5mm; }}
.text-hd {{ display: flex; align-items: center; margin-bottom: 2.5mm; border-bottom: 0.5pt solid {NEUTRAL['rule2']}; padding-bottom: 2mm; }}
.text-title {{ font-size: 14pt; color: {cfg['ad']}; }}
.text-setting {{ font-size: 7.8pt; color: {NEUTRAL['faint']}; margin-bottom: 2.5mm; font-style: italic; }}
.prose-body p {{ font-size: 11.2pt; line-height: 1.82; margin: 0 0 2.5mm 0; text-indent: 2em; }}
.prose-body.form-letter p:first-child, .prose-body.form-letter p:last-child {{ text-indent: 0; }}
.prose-body.form-speech p {{ text-indent: 0; border-left: 1.5pt solid {cfg['ar']}; padding-left: 3mm; }}
.turns {{ display: flex; flex-direction: column; gap: 2mm; }}
.turn {{ display: flex; gap: 3mm; padding: 1.8mm 2.5mm; border-radius: 1.8mm; border: 0.5pt solid {NEUTRAL['rule2']}; break-inside: avoid; }}
.turn.spk-a {{ background: {NEUTRAL['paper2']}; }}
.turn.spk-b {{ background: {cfg['at']}; border-color: {cfg['ar']}; }}
.turn-spk {{ width: 16mm; flex-shrink: 0; font-size: 9.8pt; font-weight: bold; color: {cfg['ad']}; }}
.turn-line {{ flex: 1; font-size: 10.8pt; line-height: 1.65; }}
.after-box {{ margin-top: 3.5mm; background: {NEUTRAL['paper2']}; border-radius: 2mm; padding: 2.5mm 3.5mm; break-inside: avoid; }}
.after-hd {{ font-size: 7.8pt; font-weight: bold; color: {cfg['ad']}; margin-bottom: 1.2mm; }}
.after-box ol {{ margin: 0 0 0 4.5mm; padding: 0; font-size: 9.5pt; line-height: 1.5; }}
.after-box li {{ margin-bottom: 1.2mm; }}
.at-en {{ font-size: 7.4pt; color: {NEUTRAL['soft']}; }}

/* Culture & Register Contrast */
.cult-card {{ background: #FFFBF4; border: 0.7pt solid #DFCBB0; border-left: 3.5pt solid #B87B28; border-radius: 2.5mm; padding: 3.5mm 4.5mm; break-inside: avoid; }}
.cult-zh {{ font-size: 10.5pt; line-height: 1.7; margin: 0 0 2mm 0; }}
.cult-en {{ font-size: 8pt; line-height: 1.5; color: {NEUTRAL['soft']}; margin: 0 0 2.5mm 0; }}
.cult-terms {{ display: flex; flex-wrap: wrap; gap: 1.8mm; margin-bottom: 2.5mm; }}
.ct-chip {{ font-size: 7.8pt; background: #fff; border: 0.5pt solid #DFCBB0; border-radius: 1.2mm; padding: 0.6mm 2mm; }}
.rc-box {{ background: #fff; border: 0.6pt solid {cfg['ar']}; border-radius: 2mm; padding: 2.5mm 3mm; margin-top: 2mm; }}
.rc-cols {{ display: flex; gap: 3mm; margin-bottom: 1.8mm; }}
.rc-col {{ flex: 1; padding: 1.8mm 2.2mm; border-radius: 1.5mm; }}
.rc-col.spoken {{ background: {NEUTRAL['paper2']}; }}
.rc-col.formal {{ background: {cfg['at']}; }}
.rc-lbl {{ font-size: 6.8pt; font-weight: bold; color: {cfg['ad']}; margin-bottom: 0.6mm; }}
.rc-zh {{ font-size: 9.5pt; line-height: 1.45; }}
.rc-en {{ font-size: 7.1pt; color: {NEUTRAL['soft']}; margin-top: 0.5mm; }}
.rc-note {{ font-size: 7.6pt; color: {NEUTRAL['soft']}; border-top: 0.4pt dashed {NEUTRAL['rule']}; padding-top: 1.2mm; }}

/* Exercises */
.ex-item {{
  border: 0.5pt solid {NEUTRAL['rule2']}; border-radius: 2mm; padding: 2.4mm 3mm;
  margin-bottom: 2.6mm; background: #fff; break-inside: avoid;
}}
.ex-hd {{ display: flex; align-items: center; gap: 2mm; margin-bottom: 1mm; }}
.ex-num {{
  display: inline-block; width: 5.5mm; height: 5.5mm; line-height: 5.5mm; text-align: center;
  border-radius: 50%; background: {cfg['ac']}; color: #fff; font-size: 7.5pt; font-weight: bold;
}}
.ex-kind {{ font-size: 7.8pt; font-weight: bold; color: {cfg['ad']}; }}
.ex-kind-en {{ font-weight: normal; color: {NEUTRAL['faint']}; margin-left: 1mm; }}
.ex-tier.ext {{ margin-left: auto; font-size: 6.5pt; background: {cfg['at2']}; color: {cfg['ad']}; padding: 0.2mm 1.8mm; border-radius: 1mm; font-weight: bold; }}
.ex-pzh {{ font-size: 10.5pt; line-height: 1.55; }}
.ex-pen {{ font-size: 7.6pt; color: {NEUTRAL['soft']}; margin-bottom: 1mm; }}
.ex-wb {{ font-size: 8.8pt; background: {NEUTRAL['paper2']}; padding: 1.2mm 2.2mm; border-radius: 1.2mm; margin: 1mm 0; }}
.ex-stem {{ margin: 1mm 0; padding-left: 2.5mm; border-left: 1.5pt solid {cfg['ar']}; }}
.ex-stem-li {{ font-size: 10pt; line-height: 1.55; margin-bottom: 0.5mm; }}
.ex-opts {{ display: flex; flex-wrap: wrap; gap: 2mm; margin: 1.2mm 0; }}
.ex-opt {{ font-size: 9.2pt; background: {NEUTRAL['paper2']}; border: 0.4pt solid {NEUTRAL['rule']}; border-radius: 1.2mm; padding: 0.8mm 2mm; }}
.opt-l {{ font-weight: bold; color: {cfg['ad']}; margin-right: 1mm; }}
.ex-qs {{ margin: 1mm 0 1mm 4.5mm; padding: 0; font-size: 9.8pt; }}
.ex-qs li {{ margin-bottom: 0.8mm; }}
.q-en {{ font-size: 7.2pt; color: {NEUTRAL['soft']}; }}
.match-tbl {{ width: 100%; border-collapse: collapse; margin: 1.2mm 0; font-size: 9pt; }}
.match-tbl td {{ padding: 0.8mm 1.5mm; }}
.match-gap {{ text-align: center; color: {NEUTRAL['faint']}; width: 28mm; }}

/* Inline blank & Box1 (Patch 2 & B1R-001) */
.ibl {{ display: inline-block; width: 12mm; border-bottom: 0.9pt solid {cfg['ad']}; margin: 0 1mm; vertical-align: baseline; height: 1em; }}
.box1 {{ display: inline-block; width: 8mm; height: 8mm; border: 0.9pt solid {cfg['ac']}; background: #FFFDF8; vertical-align: -1.6mm; margin: 0 1mm; }}

.wlines {{ margin-top: 1.6mm; }}
.wline {{ height: 6.8mm; border-bottom: 0.6pt solid {NEUTRAL['rule']}; }}
.wline-short {{ width: 55%; height: 6.5mm; border-bottom: 0.6pt solid {NEUTRAL['rule']}; margin-top: 1mm; }}
.write-grid {{ margin-top: 1.6mm; }}
.grow {{ display: flex; }}
.gcell {{ width: 8.5mm; height: 8.5mm; border: 0.5pt solid #C9AEC2; background: #FFFDF8; margin-right: -0.5pt; margin-bottom: -0.5pt; }}
.draw-placeholder {{
  margin-top: 2mm; border: 1.2pt dashed {cfg['ac']}; border-radius: 2.5mm;
  background: {cfg['at']}; padding: 12mm 6mm; text-align: center;
}}
.draw-ph-badge {{ font-size: 8.5pt; font-weight: bold; color: {cfg['ad']}; margin-bottom: 1.5mm; }}
.draw-ph-note {{ font-size: 7.5pt; color: {NEUTRAL['soft']}; }}

/* Activity / Speaking / I Can */
.act-card {{ background: {NEUTRAL['paper2']}; border: 0.6pt solid {NEUTRAL['rule']}; border-radius: 2.2mm; padding: 3mm 4mm; break-inside: avoid; }}
.act-title {{ font-size: 11.5pt; color: {cfg['ad']}; margin-bottom: 1.5mm; }}
.act-steps {{ margin: 0 0 2mm 4.5mm; padding: 0; font-size: 9.5pt; }}
.spk-card {{ background: #fff; border-left: 3pt solid {cfg['ac']}; border: 0.6pt solid {cfg['ar']}; border-left-width: 3pt; border-radius: 2mm; padding: 3mm 4mm; break-inside: avoid; }}
.ican-card {{ background: {cfg['at']}; border: 0.7pt solid {cfg['ar']}; border-radius: 2.5mm; padding: 3mm 4mm; break-inside: avoid; }}
.ican-row {{ display: flex; align-items: flex-start; gap: 2mm; margin-bottom: 1.2mm; font-size: 9.6pt; }}
.ican-chk {{ display: inline-block; width: 3.6mm; height: 3.6mm; border: 0.8pt solid {cfg['ad']}; background: #fff; flex-shrink: 0; position: relative; top: 0.5mm; }}
.ican-close {{ margin-top: 2.5mm; padding-top: 2mm; border-top: 0.5pt dashed {cfg['ar']}; font-size: 10.5pt; }}

/* Take Home (B1R-003 sun icon + vertical flex column, zero overlap) */
.th-tbl {{ width: 100%; border-collapse: collapse; margin-top: 1.5mm; }}
.th-tbl th {{ background: {cfg['ac']}; color: #fff; font-size: 8pt; padding: 1.6mm 2mm; text-align: left; }}
.th-tbl td {{ border: 0.5pt solid {NEUTRAL['rule']}; padding: 1.8mm 2.2mm; font-size: 8.6pt; vertical-align: top; }}
.dayc {{ width: 11mm; text-align: center; vertical-align: middle !important; background: {cfg['at']}; }}
.dayc-inner {{ display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.8mm; }}
.ic-sun {{ display: block; width: 5mm; height: 5mm; }}
.day-n {{ font-size: 8.5pt; font-weight: bold; color: {cfg['ad']}; line-height: 1; }}
.pc-note {{
  margin-top: 2.2mm; background: {NEUTRAL['paper2']}; border: 0.5pt dashed {cfg['ar']};
  border-radius: 1.5mm; padding: 1.8mm 2.5mm; font-size: 7.4pt; color: {NEUTRAL['soft']};
}}

/* Extension Reading (Multi-genre) */
.ext-read-card {{
  border: 0.8pt solid {cfg['ar']}; border-radius: 2.5mm; background: #fff;
  padding: 3.8mm 4.5mm; margin-top: 3mm;
}}
.ext-read-card.genre-forum_post {{ border-left: 4pt solid #2D62AF; background: #F7FAFF; }}
.ext-read-card.genre-notice {{ border-left: 4pt solid #B25E12; background: #FFFCF7; }}
.ext-read-card.genre-email {{ border-left: 4pt solid #1E6F7D; background: #F5FBFD; }}
.ext-read-card.genre-interview {{ border-left: 4pt solid #8A3B5E; background: #FDF7FA; }}
.ext-read-card.genre-letter {{ border-left: 4pt solid #6B3A7C; background: #FCF8FE; }}
.ext-read-card.genre-article {{ border-left: 4pt solid #4A4E8C; background: #F8F8FD; }}
.ext-read-card.genre-prose {{ border-left: 4pt solid #217969; background: #F7FCFA; }}
.er-hd {{ display: flex; align-items: flex-start; gap: 2mm; margin-bottom: 2.5mm; border-bottom: 0.5pt solid {NEUTRAL['rule2']}; padding-bottom: 2mm; }}
.er-tzh {{ font-size: 13pt; color: {cfg['ad']}; line-height: 1.3; }}
.er-ten {{ font-size: 7.8pt; color: {NEUTRAL['soft']}; }}
.er-body p {{ font-size: 10.5pt; line-height: 1.75; margin: 0 0 2mm 0; }}

.wtask-card {{ margin-top: 3mm; background: {NEUTRAL['paper2']}; border: 0.6pt solid {cfg['ar']}; border-radius: 2mm; padding: 3mm 3.5mm; break-inside: avoid; }}

/* Stretch Reading (VCE Bridge, B4 v8.3 new) */
.stretch-card {{
  margin-top: 3mm;
  border: 1pt solid {cfg['ac']};
  border-radius: 3mm;
  background: #fff;
  padding: 4mm 5mm;
}}
.sr-banner {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 2mm; border-bottom: 0.8pt solid {cfg['ar']}; padding-bottom: 1.5mm; }}
.sr-kicker {{ font-size: 8.5pt; font-weight: bold; color: {cfg['ad']}; letter-spacing: 0.5pt; }}
.sr-tzh {{ font-size: 14.5pt; color: {cfg['ad']}; margin-bottom: 0.8mm; }}
.sr-ten {{ font-size: 8pt; color: {NEUTRAL['soft']}; margin-bottom: 2.8mm; }}
.sr-body p {{ font-size: 10.4pt; line-height: 1.78; margin: 0 0 2.2mm 0; text-indent: 2em; }}
.sr-gloss {{ margin-top: 3mm; background: {cfg['at']}; border-radius: 2mm; padding: 2.5mm 3mm; break-inside: avoid; }}
.sr-ghd {{ font-size: 7.8pt; font-weight: bold; color: {cfg['ad']}; margin-bottom: 1.5mm; }}
.sr-ggrid {{ display: flex; flex-wrap: wrap; gap: 1.8mm; }}
.sr-gitem {{ width: 49%; background: #fff; border: 0.4pt solid {cfg['ar']}; border-radius: 1.2mm; padding: 1.2mm 2mm; }}
.sr-gt {{ font-size: 9.2pt; font-weight: bold; color: {cfg['ad']}; }}
.sr-gp {{ font-size: 7pt; color: {cfg['ac']}; }}
.sr-ge {{ font-size: 7pt; color: {NEUTRAL['soft']}; }}
.sr-gn {{ font-size: 6.9pt; color: {NEUTRAL['faint']}; margin-top: 0.4mm; }}
.sr-tasks {{ margin-top: 3mm; break-inside: avoid; }}
.sr-thd {{ font-size: 8pt; font-weight: bold; color: {cfg['ad']}; margin-bottom: 1.2mm; }}
.sr-tasks ol {{ margin: 0 0 0 4.5mm; padding: 0; font-size: 9.4pt; }}
.sr-tasks li {{ margin-bottom: 2mm; }}
.focus-tag {{ display: inline-block; font-size: 6.2pt; color: {cfg['ac']}; border: 0.4pt solid {cfg['ar']}; border-radius: 0.8mm; padding: 0 1.2mm; margin-left: 1.5mm; vertical-align: middle; }}

/* Back Matter */
.bm-tbl {{ width: 100%; border-collapse: collapse; font-size: 7.6pt; margin-top: 2mm; }}
.bm-tbl th {{ background: {cfg['ad']}; color: #fff; padding: 1.3mm 1.5mm; text-align: left; }}
.bm-tbl td {{ border-bottom: 0.4pt solid {NEUTRAL['rule2']}; padding: 1.1mm 1.5mm; }}
.tot-grid {{ display: flex; flex-wrap: wrap; gap: 2.5mm; margin: 3mm 0; }}
.tot-box {{ flex: 1; min-width: 24mm; background: {cfg['at']}; border: 0.6pt solid {cfg['ar']}; border-radius: 2mm; padding: 2.5mm; text-align: center; }}
.tot-n {{ font-size: 16pt; font-weight: bold; color: {cfg['ad']}; }}
.tot-l {{ font-size: 6.8pt; color: {NEUTRAL['soft']}; }}
'''

def build_html(data, strokes_db, kai_font_uri, band_no=4):
    cfg = BANDS[band_no]
    bd = data["bands"][0]
    fm = bd["front_matter"]
    bm = bd["back_matter"]
    units = bd["units"]

    out = []
    # Cover
    out.append(f'''
    <div class="cover-page">
      <div class="cover-frame">
        <div class="cover-series">中文课本 · CHINESE LANGUAGE SERIES</div>
        <div class="cover-center">
          <div class="cover-pigment kai">{cfg['pigment']}</div>
          <div class="cover-book">{cfg['book_zh']} · {cfg['book_en'].upper()}</div>
          <h1 class="cover-title kai">{cfg['title']}</h1>
          <div class="cover-sub">{cfg['subtitle']}</div>
          <div class="cover-years">{cfg['years']} · 凯西中文学校中文教材</div>
          <div class="cover-badge">无图排版预览版 · v8.3 Imageless Preview</div>
        </div>
        <div class="cover-footer">
          <div class="cover-school-zh kai">凯西中文学校</div>
          <div class="cover-school-en">Casey Foundation Chinese School · Simplified Chinese · Putonghua</div>
        </div>
      </div>
    </div>
    ''')

    # Front matter: Dear Student
    ds = fm["dear_student"]
    ps_zh = "".join(f'<p class="dear-p kai">{esc(p)}</p>' for p in ds["paragraphs"])
    out.append(f'''
    <div class="fm-section page-break" id="fm-dear">
      <div class="fm-hd"><span class="fm-hd-zh kai">写给同学</span><span class="fm-hd-en">Dear Student</span></div>
      {ps_zh}
      <div class="dear-en">{esc(ds.get("en",""))}</div>
    </div>
    ''')

    # Front matter: Conventions
    convs = "".join(
        f'<div class="conv-item"><div><span class="conv-zh kai">{esc(c.get("zh",""))}</span>'
        f'<span class="conv-py">{esc(c.get("pinyin",""))}</span></div>'
        f'<div class="conv-en">{esc(c.get("en",""))}</div></div>'
        for c in fm.get("conventions", [])
    )
    out.append(f'''
    <div class="fm-section page-break" id="fm-conv">
      <div class="fm-hd"><span class="fm-hd-zh kai">体例说明</span><span class="fm-hd-en">How This Book Works</span></div>
      <div class="conv-grid">{convs}</div>
    </div>
    ''')

    # Front matter: TOC
    toc_rows = []
    for r in fm["contents"]["rows"]:
        un = r["unit_number"]
        toc_rows.append(
            f'<tr>'
            f'<td><strong>U{un}</strong></td>'
            f'<td><a class="toc-link" href="#unit-{un}"><strong class="kai">{esc(r["title_zh"])}</strong><br><span style="font-size:7pt;color:{NEUTRAL["soft"]};">{esc(r["title_en"])}</span></a></td>'
            f'<td class="kai">{esc(r.get("recite_zh",""))}</td>'
            f'<td class="kai">{esc(r.get("text_title_zh",""))}</td>'
            f'<td class="kai">{esc(r.get("extension_reading_zh",""))}</td>'
            f'<td style="text-align:right;"><a class="toc-link toc-pg" href="#unit-{un}"></a></td>'
            f'</tr>'
        )
    out.append(f'''
    <div class="fm-section page-break" id="fm-toc">
      <div class="fm-hd"><span class="fm-hd-zh kai">目录</span><span class="fm-hd-en">Contents</span></div>
      <table class="toc-tbl">
        <thead><tr><th style="width:7%;">课</th><th style="width:22%;">单元主题</th><th style="width:15%;">诵读</th><th style="width:19%;">课文</th><th style="width:30%;">拓展阅读</th><th style="width:7%;text-align:right;">页</th></tr></thead>
        <tbody>{"".join(toc_rows)}</tbody>
      </table>
      <div style="margin-top:5mm;font-size:8pt;color:{NEUTRAL['soft']};">
        书末总复习 · End-of-Book Review → <a class="toc-link toc-pg" href="#bm-review"></a> &nbsp;|&nbsp;
        附录 · Appendix → <a class="toc-link toc-pg" href="#bm-appendix"></a>
      </div>
    </div>
    ''')

    # Front matter: s_support & instruction_page
    ss_chips = "".join(f'<div class="char-chip kai">{esc(ch)}</div>' for ch in fm.get("s_support", []))
    ip = fm.get("instruction_page", {})
    ip_rows = "".join(
        f'<tr><td class="kai" style="font-size:11pt;color:{cfg["ad"]};">{esc(r.get("char") or r.get("zh",""))}</td>'
        f'<td class="py">{esc(r.get("pinyin",""))}</td>'
        f'<td>{esc(r.get("meaning_en") or r.get("en",""))}</td></tr>'
        for r in ip.get("rows", [])
    )
    out.append(f'''
    <div class="fm-section page-break" id="fm-support">
      <div class="fm-hd"><span class="fm-hd-zh kai">辅助字与读题字</span><span class="fm-hd-en">Support &amp; Instruction Characters</span></div>
      <div style="font-size:8.5pt;color:{NEUTRAL['soft']};margin-bottom:2mm;">本册新增辅助字（{len(fm.get("s_support",[]))} 字）：</div>
      <div class="chip-grid">{ss_chips}</div>
      <div style="margin-top:6mm;">
        <div class="bh"><span class="bh-bar"></span><span class="bh-zh kai">{esc(ip.get("title_zh","题目里的字"))}</span><span class="bh-en">{esc(ip.get("title_en","Instruction Characters"))}</span></div>
        <div style="font-size:7.8pt;color:{NEUTRAL['soft']};margin-bottom:2mm;">{esc(ip.get("note_zh",""))}</div>
        <table class="inst-tbl"><thead><tr><th>字</th><th>拼音</th><th>释义</th></tr></thead><tbody>{ip_rows}</tbody></table>
      </div>
    </div>
    ''')

    # Units 1–8
    for u in units:
        un = u["unit_number"]
        uz = u.get("title_zh", "")
        ue = u.get("title_en", "")
        bmap = {b["type"]: b for b in u["blocks"]}
        anchor = bmap.get("characters_core", {}).get("anchor", "")

        out.append(f'<div class="page-break" id="unit-{un}">')
        out.append(f'''
        <div class="unit-opener">
          <div class="uo-top">
            <div><span class="uo-num">第 {CN_NUM[un]} 课 · UNIT {un}</span>
            <span class="uo-title-zh kai">{esc(uz)}</span>
            <span class="uo-title-en">{esc(ue)}</span></div>
            {f'<span class="uo-anchor kai">{esc(anchor)}</span>' if anchor else ''}
          </div>
        </div>
        ''')

        # Core Sentences (B1R-004)
        cs_list = u.get("core_sentences") or []
        if cs_list:
            cs_rows = "".join(
                f'<div class="cs-row">'
                f'<div class="cs-py">{esc(cs.get("pinyin",""))}</div>'
                f'<div class="cs-zh kai">{fmt_inline_blanks(cs.get("zh",""))}</div>'
                f'<div class="cs-en">{esc(cs.get("en",""))}</div>'
                + (f'<div class="cs-note">{esc(cs["pattern_note_en"])}</div>' if cs.get("pattern_note_en") else "")
                + f'</div>'
                for cs in cs_list
            )
            out.append(f'<div class="cs-box"><div class="box-mini-hd">核心句型 · Key Sentences</div><div class="cs-grid">{cs_rows}</div></div>')

        # Spiral Links (B4 v8.3)
        sp_list = u.get("spiral_links") or []
        if sp_list:
            sp_items = "".join(
                f'<div class="sp-item">'
                f'<div><span class="sp-ref">{esc(sp.get("source_ref",""))}</span><span class="sp-prior kai">{esc(sp.get("prior_item",""))}</span></div>'
                f'<div class="sp-ext kai">→ {esc(sp.get("b4_extension",""))}</div>'
                + (f'<div class="sp-note">{esc(sp["bridge_note_en"])}</div>' if sp.get("bridge_note_en") else "")
                + f'</div>'
                for sp in sp_list
            )
            out.append(f'<div class="spiral-box"><div class="box-mini-hd">温故知新 · Cross-Series Spiral Links</div><div class="sp-row">{sp_items}</div></div>')

        # 1. Review
        rev = bmap.get("review")
        if rev:
            out.append(block_header("复习", "Review"))
            rchars = "".join(f'<span class="rev-ch kai">{esc(c)}</span>' for c in rev.get("read_chars", []))
            sp_lis = "".join(
                f'<li><span class="kai">{esc(s.get("zh",""))}</span>'
                + (f'<div class="rev-en">{esc(s["en"])}</div>' if s.get("en") else "")
                for s in rev.get("say_prompts", [])
            )
            ft = rev.get("find_task") or {}
            out.append(f'''
            <div class="rev-card">
              <div class="rev-chars">{rchars}</div>
              {f'<ul class="rev-list">{sp_lis}</ul>' if sp_lis else ''}
              {f'<div style="margin-top:2mm;font-size:9pt;color:{cfg["ad"]};"><span class="kai">{esc(ft.get("zh",""))}</span></div>' if ft.get("zh") else ''}
            </div>
            ''')

        # 2. Recite (starts on new page per Patch 5)
        rec = bmap.get("recite")
        if rec:
            out.append(f'<div class="page-break" id="u{un}-recite">')
            out.append(block_header("诵读", "Read Aloud", rec.get("kind", "")))
            plines = "".join(
                f'<div class="pline"><div class="ppy">{esc(ln.get("pinyin",""))}</div><div class="pzh kai">{esc(ln.get("zh",""))}</div></div>'
                for ln in rec.get("lines", [])
            )
            ap = rec.get("appreciation_prompt") or {}
            fa = rec.get("follow_along") or []
            fa_html = ""
            if fa:
                flis = "".join(f'<li class="kai">{esc(f.get("zh",""))}</li>' for f in fa)
                fa_html = f'<div style="margin-top:3mm;font-size:9pt;"><strong style="color:{cfg["ad"]};">跟读与思考：</strong><ol style="margin:1mm 0 0 4.5mm;padding:0;">{flis}</ol></div>'
            out.append(f'''
            <div class="recite-card">
              <div class="poem-hd">
                <div class="poem-title kai">《{esc(rec.get("title_zh",""))}》</div>
                <div class="poem-meta">{esc(rec.get("dynasty",""))} · <span class="kai">{esc(rec.get("author",""))}</span> · {esc(rec.get("title_en",""))}</div>
              </div>
              <div class="poem-lines">{plines}</div>
              {f'<div class="poem-gloss">{esc(rec.get("gloss_en",""))}</div>' if rec.get("gloss_en") else ''}
              {f'<div class="apprec-box"><div class="apprec-hd">赏析思考 · Appreciation Prompt</div><div class="apprec-zh kai">{esc(ap.get("zh",""))}</div><div class="apprec-en">{esc(ap.get("en",""))}</div></div>' if ap.get("zh") else ''}
              {fa_html}
            </div>
            </div>
            ''')

        # 3. Characters Core
        cc = bmap.get("characters_core")
        if cc:
            out.append(f'<div class="page-break" id="u{un}-chars">')
            out.append(block_header("写一写 · 认一认", "Core Characters", f'{len(cc.get("cards",[]))} 写 + {len(cc.get("recognise_row",[]))} 认'))
            c_list = [render_char_card(c, strokes_db, tier_label="核心") for c in cc.get("cards", [])]
            c_rows = []
            for _i in range(0, len(c_list), 2):
                _pair = c_list[_i:_i+2]
                if len(_pair) == 1:
                    _pair.append('<div class="ccard-spacer"></div>')
                c_rows.append(f'<div class="ccard-row">{"".join(_pair)}</div>')
            rr = " ".join(esc(x) for x in cc.get("recognise_row", []))
            out.append(f'<div class="cards-grid">{"".join(c_rows)}</div>')
            if rr:
                out.append(f'<div class="rec-row"><span class="rec-row-lbl">认一认 · Recognise ({len(cc.get("recognise_row",[]))})</span><span class="rec-row-chars kai">{rr}</span></div>')
            out.append('</div>')

        # 4. Vocabulary
        voc = bmap.get("vocabulary")
        if voc:
            must = set(voc.get("must_know") or [])
            vrows = "".join(
                f'<div class="voc-item">'
                + (f'<span class="voc-core">重点</span>' if r.get("word") in must or r.get("tier")=="core" else "") +
                f'<div><span class="voc-w kai">{esc(r.get("word",""))}</span><span class="voc-py">{esc(r.get("pinyin",""))}</span></div>'
                f'<div class="voc-en">{esc(r.get("meaning_en") or r.get("en",""))}</div>'
                f'</div>'
                for r in voc.get("rows", [])
            )
            out.append(block_header("词语", "Vocabulary", f'{len(voc.get("rows",[]))} 词'))
            out.append(f'<div class="voc-grid">{vrows}</div>')

        # 5. Text
        tb = bmap.get("text")
        if tb:
            out.append(f'<div class="page-break" id="u{un}-text">')
            out.append(block_header("课文", "Main Text", tb.get("form", "")))
            out.append(render_text_block(tb))
            out.append('</div>')

        # 6. Culture + register_contrast
        cul = bmap.get("culture")
        if cul:
            out.append(block_header("文化", "Culture & Register"))
            terms = "".join(
                f'<span class="ct-chip"><strong class="kai">{esc(t.get("zh",""))}</strong> <span class="py">{esc(t.get("pinyin",""))}</span> · {esc(t.get("en",""))}</span>'
                for t in (cul.get("terms") or [])
                if isinstance(t, dict)
            )
            rc = cul.get("register_contrast") or {}
            rc_html = ""
            if rc:
                rc_html = f'''
                <div class="rc-box">
                  <div class="box-mini-hd">{esc(rc.get("title_zh","口语与书面语 · 跨文化对比"))}</div>
                  <div class="rc-cols">
                    <div class="rc-col spoken">
                      <div class="rc-lbl">日常口语 · Spoken</div>
                      <div class="rc-zh kai">{esc(rc.get("spoken_zh",""))}</div>
                      <div class="rc-en">{esc(rc.get("spoken_en",""))}</div>
                    </div>
                    <div class="rc-col formal">
                      <div class="rc-lbl">书面表达 · Formal</div>
                      <div class="rc-zh kai">{esc(rc.get("formal_zh",""))}</div>
                      <div class="rc-en">{esc(rc.get("formal_en",""))}</div>
                    </div>
                  </div>
                  <div class="rc-note"><span class="kai">{esc(rc.get("intercultural_note_zh",""))}</span></div>
                </div>
                '''
            out.append(f'''
            <div class="cult-card">
              <p class="cult-zh kai">{esc(cul.get("body_zh",""))}</p>
              <p class="cult-en">{esc(cul.get("body_en",""))}</p>
              {f'<div class="cult-terms">{terms}</div>' if terms else ''}
              {rc_html}
            </div>
            ''')

        # 7. Exercises
        exb = bmap.get("exercises")
        if exb:
            out.append(f'<div class="page-break" id="u{un}-ex">')
            out.append(block_header("练习", "Exercises", f'{len(exb.get("items",[]))} 题'))
            for ei, it in enumerate(exb.get("items", []), 1):
                out.append(render_exercise(ei, it))
            out.append('</div>')

        # 8. Activity, 9. Speaking, 10. I Can
        act = bmap.get("activity")
        if act:
            out.append(block_header("活动", "Activity"))
            steps = "".join(f'<li class="kai">{esc(s.get("zh","") if isinstance(s,dict) else s)}</li>' for s in act.get("steps", []))
            out.append(f'<div class="act-card"><div class="act-title kai">{esc(act.get("title_zh",""))} <span style="font-size:8.5pt;color:{NEUTRAL["soft"]};">{esc(act.get("title_en",""))}</span></div><ol class="act-steps">{steps}</ol></div>')

        spk = bmap.get("speaking")
        if spk:
            out.append(block_header("说一说", "Speaking"))
            mod = spk.get("model") or {}
            out.append(f'<div class="spk-card"><div class="kai" style="font-size:10.5pt;line-height:1.7;">{esc(mod.get("zh","") if isinstance(mod,dict) else mod)}</div>' + (f'<div style="font-size:7.6pt;color:{NEUTRAL["soft"]};margin-top:1mm;">{esc(mod["en"])}</div>' if isinstance(mod,dict) and mod.get("en") else "") + '</div>')

        ic = bmap.get("i_can")
        if ic:
            out.append(block_header("这一课我会", "What I Can Do Now"))
            st_rows = "".join(
                f'<div class="ican-row"><span class="ican-chk"></span><div><span class="kai">{esc(s.get("zh",""))}</span>'
                + (f'<span style="font-size:7.4pt;color:{NEUTRAL["soft"]};margin-left:1.5mm;">{esc(s["en"])}</span>' if s.get("en") else "") + '</div></div>'
                for s in ic.get("statements", [])
            )
            cl = ic.get("closing_line_zh", "")
            out.append(f'<div class="ican-card">{st_rows}' + (f'<div class="ican-close kai">{fmt_box1_line(cl)}</div>' if cl else "") + '</div>')

        # 11. Take Home (B1R-003 sun icon + parent_card_convention)
        th = bmap.get("take_home")
        if th:
            out.append(block_header("带回家", "Take Home", "5 Days · 2 Tracks"))
            tracks = th.get("tracks") or []
            t1 = tracks[0].get("days", []) if len(tracks) > 0 else []
            t2 = tracks[1].get("days", []) if len(tracks) > 1 else []
            n_days = max(len(t1), len(t2))
            rows = []
            for d_i in range(n_days):
                d1 = t1[d_i].get("task_zh", "") if d_i < len(t1) else ""
                d2 = t2[d_i].get("task_zh", "") if d_i < len(t2) else ""
                rows.append(
                    f'<tr>'
                    f'<td class="dayc"><div class="dayc-inner">{icon_sun()}<span class="day-n">{d_i+1}</span></div></td>'
                    f'<td class="kai">{esc(d1)}</td>'
                    f'<td class="kai">{esc(d2)}</td>'
                    f'</tr>'
                )
            pc = th.get("parent_card_convention") or {}
            t1_lbl = tracks[0].get("label_zh", "听与说") if len(tracks) > 0 else "听与说"
            t2_lbl = tracks[1].get("label_zh", "读与写") if len(tracks) > 1 else "读与写"
            out.append(f'''
            <table class="th-tbl">
              <thead><tr><th>天</th><th>{esc(t1_lbl)}</th><th>{esc(t2_lbl)}</th></tr></thead>
              <tbody>{"".join(rows)}</tbody>
            </table>
            {f'<div class="pc-note"><span class="kai">{esc(pc.get("note_zh",""))}</span></div>' if pc.get("note_zh") else ''}
            ''')

        # 12. Extension (6 ext cards + multi-genre reading + writing_task + stretch_reading)
        ext = bmap.get("extension")
        if ext:
            out.append(f'<div class="page-break" id="u{un}-ext">')
            out.append(block_header("拓展", "Going Further", f'{len(ext.get("cards",[]))} 拓展字'))
            _ec_list = [render_char_card(c, strokes_db, tier_label="拓展") for c in ext.get("cards", [])]
            _ec_rows = []
            for _i in range(0, len(_ec_list), 2):
                _pair = _ec_list[_i:_i+2]
                if len(_pair) == 1:
                    _pair.append('<div class="ccard-spacer"></div>')
                _ec_rows.append(f'<div class="ccard-row">{"".join(_pair)}</div>')
            ecards = "".join(_ec_rows)
            out.append(f'<div class="cards-grid">{ecards}</div>')
            rd = ext.get("reading")
            if rd:
                out.append(f'<div id="u{un}-ext-reading">{render_extension_reading(rd)}</div>')
            wt = ext.get("writing_task") or {}
            if wt.get("zh"):
                out.append(
                    f'<div class="wtask-card">'
                    f'<div class="box-mini-hd">拓展写作 · Writing Task</div>'
                    f'<div class="kai" style="font-size:10pt;line-height:1.6;">{esc(wt.get("zh",""))}</div>'
                    f'<div style="font-size:7.6pt;color:{NEUTRAL["soft"]};margin-top:0.8mm;">{esc(wt.get("en",""))}</div>'
                    f'<div class="wlines"><div class="wline"></div><div class="wline"></div><div class="wline"></div></div>'
                    f'</div>'
                )
            sr = ext.get("stretch_reading")
            if sr:
                out.append(f'<div class="page-break" id="u{un}-stretch">{render_stretch_reading(sr)}</div>')
            out.append('</div>')

        out.append('</div>')  # end unit

    # Back Matter: Review
    rev_bm = bm.get("review") or {}
    out.append(f'<div class="page-break" id="bm-review">')
    out.append(f'<div class="fm-hd"><span class="fm-hd-zh kai">{esc(rev_bm.get("title_zh","书末总复习"))}</span><span class="fm-hd-en">{esc(rev_bm.get("title_en","End-of-Book Review"))}</span></div>')
    for b in rev_bm.get("blocks", []):
        bt = b.get("type")
        if bt == "review":
            chips = "".join(f'<span class="rev-ch kai">{esc(c)}</span>' for c in b.get("read_chars", []))
            out.append(f'<div class="rev-card" style="margin-bottom:3mm;"><div class="box-mini-hd">汉字再认 · Character Recall</div><div class="rev-chars">{chips}</div></div>')
        elif bt == "recite_index":
            items = "".join(f'<li><strong class="kai">《{esc(it.get("title_zh",""))}》</strong> — {esc(it.get("dynasty",""))} · <span class="kai">{esc(it.get("author",""))}</span></li>' for it in b.get("items", []))
            out.append(f'<div class="rev-card" style="margin-bottom:3mm;"><div class="box-mini-hd">八课诵读索引 · Recite Index</div><ol style="margin:1mm 0 0 4.5mm;padding:0;font-size:9.5pt;">{items}</ol></div>')
        elif bt == "character_recall":
            rows = "".join(f'<tr><td>U{r.get("unit","")}</td><td class="kai" style="font-size:11pt;">{esc(" ".join(r.get("chars",[])) if isinstance(r.get("chars"),list) else r.get("chars",""))}</td></tr>' for r in b.get("rows", []))
            out.append(f'<div class="rev-card" style="margin-bottom:3mm;"><div class="box-mini-hd">本册字表复习 · Unit-by-Unit</div><table class="bm-tbl">{rows}</table></div>')
        elif bt == "vocabulary_review":
            out.append(f'<div class="rev-card" style="margin-bottom:3mm;"><div class="box-mini-hd">重点词语复习 · Key Vocabulary</div><div style="font-size:8.5pt;color:{NEUTRAL["soft"]};">{esc(b.get("note_zh",""))}</div></div>')
        elif bt == "i_can":
            sts = "".join(f'<div class="ican-row"><span class="ican-chk"></span><span class="kai">{esc(s.get("zh",""))}</span></div>' for s in b.get("statements", []))
            out.append(f'<div class="ican-card">{sts}</div>')
    out.append('</div>')

    # Back Matter: Appendix
    apx = bm.get("appendix") or {}
    tots = apx.get("totals") or {}
    out.append(f'<div class="page-break" id="bm-appendix">')
    out.append(f'<div class="fm-hd"><span class="fm-hd-zh kai">附录</span><span class="fm-hd-en">Appendix &amp; Reference Tables</span></div>')
    tot_html = "".join(
        f'<div class="tot-box"><div class="tot-n">{esc(v)}</div><div class="tot-l">{esc(k)}</div></div>'
        for k, v in [
            ("核心写字", tots.get("core_W", "")),
            ("拓展写字", tots.get("extension_W", "")),
            ("本册写字合计", tots.get("band_W_total", "")),
            ("本册认读字", tots.get("recognise_R", "")),
            ("本册词汇行", tots.get("vocabulary_rows", "")),
            ("累计掌握写字", tots.get("distinct_W_cumulative_end_of_band", "")),
        ]
    )
    out.append(f'<div class="tot-grid">{tot_html}</div>')

    for title_zh, title_en, key in [
        ("核心写字总表", "Core Write Characters (104)", "core_characters"),
        ("拓展写字总表", "Extension Write Characters (48)", "extension_characters"),
    ]:
        rows_data = apx.get(key) or []
        if not rows_data:
            continue
        trows = "".join(
            f'<tr><td>{esc(r.get("n",""))}</td><td class="kai" style="font-size:10.5pt;color:{cfg["ad"]};">{esc(r.get("character",""))}</td>'
            f'<td class="py">{esc(r.get("pinyin",""))}</td><td>{esc(r.get("meaning_en",""))}</td>'
            f'<td>{esc(r.get("strokes",""))}</td><td class="kai">{esc(r.get("radical",""))}</td><td>U{esc(r.get("unit",""))}</td></tr>'
            for r in rows_data
        )
        out.append(block_header(title_zh, title_en))
        out.append(f'<table class="bm-tbl"><thead><tr><th>#</th><th>字</th><th>拼音</th><th>释义</th><th>画</th><th>部首</th><th>课</th></tr></thead><tbody>{trows}</tbody></table>')

    rec_data = apx.get("recognise_characters") or []
    if rec_data:
        rec_cells = "".join(
            f'<div style="width:12%;box-sizing:border-box;border:0.5pt solid {NEUTRAL["rule"]};border-radius:1.4mm;padding:1.2mm 1mm;text-align:center;background:#fff;break-inside:avoid;">'
            f'<div style="font-size:6.2pt;color:{NEUTRAL["faint"]};">#{esc(r.get("n",""))} · U{esc(r.get("unit",""))}</div>'
            f'<div class="kai" style="font-size:13pt;color:{cfg["ad"]};line-height:1.2;">{esc(r.get("character",""))}</div>'
            f'</div>'
            for r in rec_data
        )
        out.append(block_header("本册认读字总表", f"Recognise Characters ({len(rec_data)})"))
        out.append(f'<div style="display:flex;flex-wrap:wrap;gap:1.6mm;">{rec_cells}</div>')
    out.append('</div>')

    css = build_css(cfg, kai_font_uri)
    return f'<!DOCTYPE html><html lang="zh-Hans"><head><meta charset="utf-8"><title>{cfg["book_en"]} {cfg["title"]}</title><style>{css}</style></head><body>{"".join(out)}</body></html>'

def audit_rendered(doc):
    """Run automated layout checks on rendered WeasyPrint document."""
    mm = 72.0 / 25.4
    anchor_pages = {}
    right_overflow = []
    bottom_overflow = []
    blank_pages = []
    text_hits = collections.Counter()

    for pg, page in enumerate(doc.pages, 1):
        pb = page._page_box
        bottom = pb.margin_height() - pb.margin_bottom
        root = next((c for c in pb.children if type(c).__name__ != "MarginBox"), None)
        page_right = (root.content_box_x() + root.width) if root is not None else 1e9
        chars_on_page = 0

        def walk(box):
            nonlocal chars_on_page
            el = getattr(box, "element", None)
            if el is not None:
                i = el.get("id")
                if i and i not in anchor_pages:
                    anchor_pages[i] = pg
            nm = type(box).__name__
            if nm == "MarginBox":
                return
            if nm == "TextBox":
                t = getattr(box, "text", "") or ""
                chars_on_page += len(t.strip())
                if "**" in t:
                    text_hits["raw_md_bold"] += 1
                if "【" in t or "】" in t:
                    text_hits["lenticular"] += 1
                if "\ufffd" in t:
                    text_hits["ufffd"] += 1
                if re.search(r"\b(VCAA|VCE|VC2L[A-Z0-9]*)\b", t):
                    text_hits["vcaa_visible"] += 1
            if nm == "LineBox":
                kids = [c for c in getattr(box, "children", []) if hasattr(c, "margin_width")]
                if kids:
                    r = max(c.position_x + c.margin_width() for c in kids)
                    if r > page_right + 1.5 * mm:
                        right_overflow.append((pg, round((r - page_right) / mm, 1)))
                b = box.position_y + box.margin_height()
                if b > bottom + 1.5 * mm:
                    bottom_overflow.append((pg, round((b - bottom) / mm, 1)))
            for ch in getattr(box, "children", []):
                walk(ch)

        walk(pb)
        if pg > 1 and chars_on_page == 0:
            blank_pages.append(pg)

    return dict(
        total_pages=len(doc.pages),
        anchor_pages=anchor_pages,
        right_overflow=right_overflow[:20],
        right_overflow_count=len(right_overflow),
        bottom_overflow=bottom_overflow[:20],
        bottom_overflow_count=len(bottom_overflow),
        blank_pages=blank_pages,
        visible_text_hygiene=dict(text_hits),
        missing_strokes=sorted(MISSING_STROKES),
    )

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--content", required=True)
    ap.add_argument("--strokes", required=True)
    ap.add_argument("--kai-font", default=str(Path(__file__).resolve().parent / "fonts" / KAI_FONT_FILE),
                    help="the CFCS kai font (default: KAI_FONT_FILE in ../render_r5.py)")
    ap.add_argument("--out-pdf", required=True)
    ap.add_argument("--out-html", required=True)
    ap.add_argument("--out-meta", required=True)
    ap.add_argument("--band", type=int, default=4)
    args = ap.parse_args()

    data = json.loads(Path(args.content).read_text(encoding="utf-8"))
    strokes = json.loads(Path(args.strokes).read_text(encoding="utf-8"))
    kai_uri = Path(args.kai_font).resolve().as_uri()

    html_str = build_html(data, strokes, kai_uri, band_no=args.band)
    Path(args.out_html).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_html).write_text(html_str, encoding="utf-8")

    Path(args.out_pdf).parent.mkdir(parents=True, exist_ok=True)
    doc = HTML(string=html_str, base_url=str(Path(args.kai_font).resolve().parent)).render()
    audit = audit_rendered(doc)
    doc.write_pdf(args.out_pdf)

    Path(args.out_meta).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_meta).write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"RENDER COMPLETE: {args.out_pdf}")
    print(f"TOTAL PAGES: {audit['total_pages']}")
    print(f"BLANK PAGES: {audit['blank_pages']}")
    print(f"RIGHT OVERFLOW: {audit['right_overflow_count']} | BOTTOM OVERFLOW: {audit['bottom_overflow_count']}")
    print(f"MISSING STROKES: {audit['missing_strokes']}")
    print(f"VISIBLE TEXT HYGIENE: {audit['visible_text_hygiene']}")
    for k in sorted(audit["anchor_pages"].keys()):
        if k.startswith("unit-") or k.endswith("-stretch") or k.startswith("bm-"):
            print(f"  {k}: p.{audit['anchor_pages'][k]}")

if __name__ == "__main__":
    main()
