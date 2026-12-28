# Book 1 design render · brief for the design agents

John (owner of the CFCS Chinese textbook series; senior Chinese teacher; Casey Foundation Chinese School, Melbourne) asked on 19 Dec 2026:

> "can you run a few design agents to render one book fully with visual placeholders? according to the plan, i will need prompt package to put in illustrations later. if you can use scripts to create images directly, add the agent and do it. otherwise not. generate PDF and html for image replacement. full workflow autonomous with every decision made for me."

Decisions already made by the run lead:
- **Book 1** (启蒙 Foundation, ages about 5–8, VCAA F–2; `textbooks/content_b1.json`, 8 units). It is the book John reads first and the one that most needs pictures.
- **No image generation.** This workspace has no image-generation model or service, so no agent creates illustrations. Every illustration is a placeholder plus a prompt in the package. (Drawing placeholder boxes with code is fine; drawing "illustrations" with code is not wanted.)
- **The plan** (`textbooks/Rebuild_Workflow_v4.md`): content is authored in JSON; Design renders it from a design system and a handoff brief; Design never parses prose and content carries no layout metadata. So: the content files are not edited; everything design-side lives under `textbooks/design/`.
- **Image swap:** each picture has a stable id and a file path `textbooks/design/book1/images/<id>.png`. The render script embeds the image when that file exists and draws a labelled placeholder (id, size, one-line brief) when it does not. To swap: drop the PNG in, re-run the script; the HTML and PDF update. The HTML additionally shows the placeholder if an image fails to load.
- **Output:** A4 portrait print PDF (WeasyPrint, `/home/user/venv-py/bin/python`; Chromium is not available) and HTML, student edition only. Fonts available here: WenQuanYi Zen Hei (CJK) and DejaVu; declare a better font stack (e.g. a Kai or Song face for Chinese, a rounded sans for English) with these as fallbacks, and record the intended production fonts in the design system.
- **Existing renderer:** `textbooks/render_r5.py` is the plain QA reader. Do not change it. The design renderer is a new script that may import its helpers.

Rules for every agent: work only in your stated output paths; never edit `textbooks/content_b*.json`, `character_progression_v2.json` or the ledger; do not run git; do not call any `mcp__hearthbot__` tool. You run on Opus.
