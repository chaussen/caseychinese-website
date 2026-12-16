#!/usr/bin/env python3
"""Round 6 exercise audit — answer-free sheets and answer reveal.

Usage:
    python3 r6_exercise_blind.py sheet BOOK UNIT     # BOOK 1..4, UNIT 1..8
    python3 r6_exercise_blind.py reveal BOOK UNIT

`sheet` prints the unit's taught material followed by each exercise item with
prompts, stems, questions, options and listening script. It never prints an
answer, answer note or English note. `match` right columns are shuffled with a
fixed seed so row alignment cannot give the key away. `reveal` prints only the
locator and the stored key material.

This script is a locating/counting tool only. Every verdict comes from reading.
"""
import json
import os
import random
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
FORBIDDEN = ('answer', 'note_en', 'answer_note')
# Noise for a cold answer: etymology prose and stroke data are not needed to
# decide an exercise, and printing them would bury the taught text.
SKIP_KEYS = {'etymology', 'stroke_count', 'gloss_signed_off', 'status'}


def load(book, unit):
    d = json.load(open(os.path.join(BASE, f'content_b{book}.json'), encoding='utf-8'))
    bd = d['bands'][0]
    us = [u for u in bd['units'] if u['unit_number'] == unit]
    if len(us) != 1:
        raise SystemExit(f'book {book} unit {unit}: expected one unit, got {len(us)}')
    return d, bd, us[0]


def flatten(value, prefix=''):
    """Yield (path, scalar) for authored material, skipping answer material."""
    if any(f in prefix.lower() for f in FORBIDDEN):
        return
    if isinstance(value, dict):
        for k, v in value.items():
            if k in SKIP_KEYS:
                continue
            yield from flatten(v, f'{prefix}.{k}' if prefix else str(k))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from flatten(v, f'{prefix}[{i}]')
    elif value not in (None, '', [], {}):
        yield prefix, value


def taught(u):
    out = []
    for blk in u.get('blocks', []):
        if blk.get('type') == 'exercises':
            continue
        out.append(f'--- block: {blk.get("type", "?")} ---')
        for path, val in flatten(blk):
            out.append(f'{path}: {val}')
    return '\n'.join(out)


def shuffled_pairs(item, book, unit):
    pairs = item.get('pairs') or []
    if len(pairs) < 2:
        return pairs
    rights = [x.get('right', '') for x in pairs]
    rng = random.Random(f'cfcs-r6-{book}-{unit}-{item.get("n")}')
    # Deterministic derangement: rotate by a seed-derived non-zero offset.
    offset = rng.randrange(1, len(rights))
    rotated = rights[offset:] + rights[:offset]
    return [{'left': x.get('left', ''), 'right': r} for x, r in zip(pairs, rotated)]


def item_sheet(item, book, unit):
    out = [f'--- item {item.get("n")} | kind={item.get("kind")} | stream={item.get("stream")} ---']
    for key in ('prompt_zh', 'prompt_pinyin', 'prompt_en', 'stem_en'):
        if item.get(key):
            out.append(f'{key}: {item[key]}')
    for key in ('stem_zh', 'questions_zh', 'options'):
        if item.get(key):
            out.append(f'{key}: {item[key]}')
    if item.get('pairs'):
        out.append(f'pairs: {shuffled_pairs(item, book, unit)}')
    for key in ('script_zh', 'script_en'):
        if item.get(key):
            out.append(f'{key}: {item[key]}')
    return '\n'.join(out)


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ('sheet', 'reveal'):
        raise SystemExit(__doc__)
    mode, b, u = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    _, _, unit = load(b, u)
    items = []
    for blk in unit.get('blocks', []):
        if blk.get('type') == 'exercises':
            items = blk.get('items', [])
    if mode == 'reveal':
        for it in items:
            print(f'--- item {it.get("n")} ---')
            print(f'answer: {it.get("answer")}')
            if it.get('answer_note'):
                print(f'answer_note: {it["answer_note"]}')
            if it.get('note_en'):
                print(f'note_en: {it["note_en"]}')
        return
    print(f'=== Book {b} Unit {u}: {unit.get("title_zh", "")} ===')
    print(taught(unit))
    print('=== exercises (answers withheld) ===')
    for it in items:
        print(item_sheet(it, b, u))


if __name__ == '__main__':
    main()
