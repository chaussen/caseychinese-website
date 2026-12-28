# Run 4 · layout pass after the content upgrade

The content of Books 1 and 4 of the CFCS Chinese textbooks has just been rewritten (new exercise sets, new task forms). The design engine `textbooks/design/render_design.py` (with its fill planner, `bookN/layout_plan.json`, `DESIGN_SYSTEM.md`, `README.md`) was signed by the publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`, checks L1–L21) on the old content. The new content needs a layout pass, then an independent re-sign.

Repo: /home/user/caseychinese-website. Render with `/home/user/venv-py/bin/python textbooks/design/render_design.py --book N` from the repo root (full: planner + HTML + PDF, about 10 min; run long renders in the background with nohup and poll, the tool call limit is 10 minutes; `--from-plan` ~3 min; `--html-only` ~1 min). Tools: pdftoppm, pdftotext, pdfinfo in /usr/local/bin. Latest render logs: /home/user/run4/render/fp1.log and fp4.log.

Known from the last render:
- Book 1 (136 pages): 3 pages more than 60 mm short (p64 and p126 are unit last pages at 68–69 %; p117 60.5 mm), 13 over 30 mm; word-space check fails (3 ruby word spaces over 1.5 mm, widest 2.32 mm).
- Book 4 (154 pages): p81 109 mm short (L-A), p98 52 mm, p52 51 mm, 10 over 30 mm; manifest `slot_px` out of date for b4_u02_culture, b4_u03_ext_reading, b4_u07_culture, b4_u07_ext_reading.
- New components added for this run (check they look right and meet L1–L21): read_answer `passages` (labelled text panels), `questions_en` and `answer_lang: "en"` (English questions with ruled lines), open `listen_answer` questions with answer boxes or lines, `listen_point` stem rows (Book 1 tone rows printed as pinyin).
- Book 1's picture list changed (new exercise pictures; some entries marked "dropped_run4": true): placeholders must sit with the right items, dropped entries must not print.
