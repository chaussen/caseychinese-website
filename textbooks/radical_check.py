#!/usr/bin/env python3
"""Every character card names its radical by where the part stands in it (X字旁 at the side, X字头, X字底, X字部), and a
person has looked: radical_positions.json holds each character's label as reviewed. A new character, or a changed label,
fails until someone reads it and writes it there (--write after reading the lines it prints)."""
import json, os, sys
from page_ruby import radical_name

TB = os.path.dirname(os.path.abspath(__file__))
SEEN = os.path.join(TB, 'radical_positions.json')


def labels():
    out = {}
    def walk(o):
        if isinstance(o, dict):
            if o.get('character') and isinstance(o.get('radical'), str):
                nm = radical_name(o['radical'], o['character'])
                out[o['character']] = f"{o['radical']} {nm['zh'] if nm else '?'}"
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for b in (1, 2, 3, 4):
        walk(json.load(open(os.path.join(TB, f'content_b{b}.json'), encoding='utf-8')))
    return dict(sorted(out.items()))


def main(argv):
    now = labels()
    if '--write' in argv:
        with open(SEEN, 'w', encoding='utf-8') as f:
            f.write('{\n' + ',\n'.join(f' {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in now.items()) + '\n}\n')
        print(f'radical_check: wrote {len(now)} reviewed labels')
        return 0
    seen = json.load(open(SEEN, encoding='utf-8'))
    fails = [f'{c}: {v} (reviewed: {seen.get(c, "never")})' for c, v in now.items() if seen.get(c) != v]
    for x in fails:
        print('FAIL', x)
    print(f'radical_check: {len(fails)} failures, {len(now)} characters')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
