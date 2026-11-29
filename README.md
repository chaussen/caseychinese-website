# caseychinese.org — Casey Foundation Chinese School

Static website for Casey Foundation Chinese School (Casey 中文学校), a Saturday
community language school in Narre Warren, Victoria.

## Hosting

Served by **GitHub Pages** from the `main` branch, on the custom domain
`caseychinese.org` (configured via the `CNAME` file). There is no build step —
pushing to `main` deploys the site as-is within a few minutes.

Because GitHub Pages cannot send custom HTTP headers, the Content-Security-Policy
is delivered through a `<meta http-equiv="Content-Security-Policy">` tag in the
`<head>` of each page. If you add a new third-party script or resource, add its
origin to that tag on every page that uses it.

## Pages

| File | What it is |
|---|---|
| `index.html` | The whole main site: about, programs, textbooks, fees, enrolment, FAQ, 2026 schedule, events, gallery, contact. All CSS/JS is inline. |
| `characters.html` | "Learn a Character · 识字小馆" — interactive stroke-order explorer for 300 common characters in themed groups. Supports deep links: `characters.html?ch=人` opens that character. |
| `learn/characters/` | **Generated** static SEO pages — one crawlable reference page per character (stroke order, pinyin, meaning, origin, word + sentence with audio) plus an `index.html` hub grouped by theme. Built by `scripts/build-char-pages.py`; don't edit by hand. These exist because the explorer renders everything with JS, which search engines can't index — the static pages are what ranks for "learn Chinese characters" queries. |
| `llms.txt` | Plain-text site summary for AI assistants / answer engines (generative-engine optimisation). Update it when key facts (address, times, contact) change. |
| `404.html` | Custom not-found page; also catches URLs from the retired old site. |
| `learn/char-data.js` | **Generated** character content (pinyin, meaning, origin story, a common word **and** an example sentence each, stroke paths) — built by `scripts/build-char-data.py`. |
| `learn/explorer.js` | The explorer engine: stroke animation, options, keyboard navigation. |
| `learn/radical-data.js` | Hand-curated info for the 24 most useful radicals (nickname, meaning, story, position, extra examples). |
| `learn/radicals.js` | Renders the "Radical corner" section; example characters are matched live from `char-data.js` by radical, and clicking one opens it in the explorer. |

## Common updates

- **Photos** — see `images/README.md`. Gallery photos are `images/gallery-N.jpg`;
  add the next number and a matching tile in `#galleryGrid` in `index.html`.
  Keep files under ~500 KB.
- **Term dates / fees** — edit the matching section in `index.html`
  (search for `id="schedule"`, `id="fees"`).
- **Events** — add an `<article class="event" data-date="YYYY-MM-DD">` block in
  the `#events` section. Past events hide themselves automatically, and a
  "check back soon" note appears when none are upcoming — so old entries never
  need deleting, just add new ones.
  Upcoming events are grouped by term with a `<div class="events-term">`
  label; featured events (ceremonies, the Free Trial Day) add
  `event--feature` and a thumbnail `<figure class="event-thumb">`.
  Once an event has passed, move it into the "Looking back" archive list
  (`<ul class="events-past-list">` — that markup has no `data-date`, so the
  auto-hide script never touches it).
  Event images live in `images/events/` as WebP under 200 KB, with sources
  and licences recorded in `images/events/CREDITS.md`; CC BY / CC BY-SA
  images must also keep their visible credit line in the Events section.
- **Enrolment form** — the form is a Google Form, opened in a new tab
  from the "Open the enrolment form" button in the `#enrolment` section of
  `index.html` (deliberately **not** an iframe: it has five pages and collects
  sensitive data, and an embedded scroll area is poor on mobile and for
  keyboard / screen-reader users; the page CSP therefore has no `frame-src`).
  Edit the form in Google Forms as usual — no site change needed. To point the
  site at a different form, replace the `href` on that button. The privacy
  notice under the button lists the data the form collects; update it if you
  add or remove questions. The "copy of your answers is emailed to you" and
  "edit later" claims depend on the Form's *Send responders a copy* and
  *Allow response editing* settings, and "no Google account needed" requires
  file-upload questions and "Limit to 1 response" to stay off. Keep the
  response spreadsheet in a school-owned account, shared with at least two
  people. `enrolment-form.pdf` stays as the printable fallback — it is
  deliberately year-neutral (the form itself carries no year, and the
  `#enrolment` section text avoids one too), so the section stays the same
  across years. Replace the file and update the link in `index.html` only if
  the form itself changes.
- **Characters** — don't edit `learn/char-data.js` by hand. Add or change an
  entry in the curated table at the top of `scripts/build-char-data.py`
  (character, pinyin, gloss, theme group, example word) and run
  `python3 scripts/build-char-data.py`. The script fetches stroke paths and
  medians from [makemeahanzi](https://github.com/skishore/makemeahanzi)
  (cached in `.cache/`), sanity-checks pinyin against its dictionary, and
  regenerates the file. The wall, counter, theme filter, and navigation pick
  up changes automatically. Hand-written origin stories and example sentences
  live in the `OVERRIDES`/`ORIGIN_FIX` tables in the same script.
  **After changing the character set**, also run
  `python3 scripts/gen-audio.py` (audio files are keyed by array index) and
  `python3 scripts/build-char-pages.py` (regenerates the static pages under
  `learn/characters/` and `sitemap.xml`).
- **New pages** — add the page, link it from the nav, and add it to the
  `sitemap()` function in `scripts/build-char-pages.py` (that script
  regenerates `sitemap.xml`, so hand edits to the XML get overwritten).

## Checks

Every push and pull request runs `.github/workflows/checks.yml`:
`scripts/check-links.py` verifies that every local `src`/`href` resolves to a
real file, and `html-validate` (configured in `.htmlvalidate.json`) lints the
HTML. Run both locally the same way before pushing if you want a head start.

## Conventions

- English first, Chinese alongside; Chinese text gets `lang="zh-Hans"`.
- Stroke animations respect `prefers-reduced-motion`: nothing plays
  automatically for those users, but explicit Replay/tap actions still animate
  (the strokes are the lesson content).
- Images use `loading="lazy"` except the hero, which uses
  `fetchpriority="high"`.
- The explorer's read-aloud buttons play pre-generated MP3s from `learn/audio/`
  (Microsoft Azure Neural voices, built by `scripts/gen-audio.py`). If a file is
  missing or fails to load, they fall back silently to the browser's Web Speech
  API. Audio is fetched on demand per click — nothing is preloaded.
- Old URLs from the retired site (`about/classes/contact/enrolment.html`) are
  kept as tiny redirect stubs pointing at the matching `index.html` section.
