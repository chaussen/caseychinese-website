# Stroke data

`stroke-data.json` holds stroke outlines and medians for every character on a character card in the four books (core and extension), in the format the original design's `stroke-cell.js` reads: `{ "口": { "s": [svg path d ...], "m": [[[x, y] ...] ...] } }`, 1024 units, Y up.

Source: the npm package `hanzi-writer-data` 2.0.1, which packages the Make Me a Hanzi data (https://github.com/skishore/makemeahanzi), the same source the original design used. Licence: Arphic Public License, `ARPHICPL.TXT` in this folder. Regenerate with the snippet in `_run2/DECISION_LOG.md` E45 if the character list changes.
