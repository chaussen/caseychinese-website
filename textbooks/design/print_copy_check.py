#!/usr/bin/env python3
"""The page prints images_print/, not images/. This fails when a print copy is
missing or was made from an older picture. Fix: python3 design/soften_images.py --book N
Standard library only."""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {'cover', 'opener'}   # same set as soften_images.py


def main():
    book = int(sys.argv[sys.argv.index('--book') + 1]) if '--book' in sys.argv else 1
    root = os.path.join(HERE, f'book{book}')
    man = json.load(open(os.path.join(root, 'illustrations', 'manifest.json')))
    rec = os.path.join(root, 'images_print', 'sources.json')
    made = json.load(open(rec)) if os.path.exists(rec) else {}
    bad = []
    for e in man['images']:
        src = os.path.join(root, 'images', e['id'] + '.png')
        if e['placement'] in SKIP or not os.path.exists(src):
            continue
        copy = os.path.join(root, 'images_print', e['id'] + '.png')
        if not os.path.exists(copy):
            bad.append((e['id'], 'no print copy'))
        elif made.get(e['id']) != hashlib.sha256(open(src, 'rb').read()).hexdigest():
            bad.append((e['id'], 'print copy is older than the picture'))
    for i, why in bad:
        print(f'FAIL {i}: {why}')
    print(f'print copies: {len(bad)} failures')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
