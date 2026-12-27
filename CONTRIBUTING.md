# Building on the Grade 5 site

Several build threads work on this repo at once. This page is the shared contract.

## Branches

- `main` is the integration branch. It holds the shell, design system, shared components and the Regions of Canada unit.
- Branch from it, work on your own branch, and open your PR **into `main`**, not `main`.
- **Ship to the preview often.** Mr. Polsky watches https://fouroh3.github.io/mrpolsky-grade-five/, which rebuilds from `main` about 2 minutes after every push. Whenever your branch is in a good state, open or update a PR into `main` and message the shell thread ("Rebuild the Grade 5 website") with its number. Thread sessions usually can't merge, so the shell thread merges it and the preview updates. Before you ask, make sure your branch:
  - builds cleanly with `python3 scripts/build.py`
  - passes a Playwright check of your pages at 375 and 1366px: no JS errors and no sideways scroll
  - leaves other units' pages unbroken

  Pull `main` into your branch first and resolve any conflicts there. Open a new PR for each round.
- Nobody merges into `main`. Merging to `main` is reserved for Mr. Polsky's explicit approval, and nothing reaches the live GoDaddy site without it.

## Build

```
python3 scripts/build.py              # private review build -> dist/ (noindex, ad placeholders, no analytics)
python3 scripts/build.py --production # live tags (GA G-479K2VMMQ0, AdSense) -- only for an approved launch
python3 -m http.server -d dist 8000   # look at it
```

`dist/` is build output and is not committed.

## Where things live

| What | Where |
|---|---|
| Site settings, subjects, unit list, publish flags | `content/site.json` (edit only your own unit entries) |
| One unit (hub + all its lessons) | `content/units/<unit-id>.json` (`<unit-id>` matches `site.json`) |
| Page shell, header, rails, video, quiz, activities | `scripts/build.py` |
| Generic unit hub + lesson builder (any subject) | `scripts/unit_pages.py` |
| Code-drawn hero art | `scripts/art.py` |
| Shared CSS / JS | `site/assets/grade5.css`, `site/assets/grade5.js` (Grade 8 design system in `site.css`, `design-system.css`) |
| Flagship interactives | `site/interactives/<name>/index.html` (one self-contained file each, `noindex`) |
| Unit-only images, PDFs, SVGs | `site/assets/units/<unit-id>/` |

Anything in `site/` is copied to `dist/` as-is. Keep your own files inside your own unit folders so threads do not collide. If you must change a shared file (`build.py`, `unit_pages.py`, `grade5.css/js`), keep the change small and say so in your PR.

## Publishing (when Mr. Polsky approves a launch)

- Upload only the files listed in `dist/publish-manifest.json`.
- Never delete files on the server that are outside the manifest. About 150 old PDFs and images live only on GoDaddy, and the new pages link to them.
- `dist/.htaccess` is generated from `content/redirects.json`. It writes a redirect only once its target page is published.
- Files on the "review" rows of `content/old-site/inventory.csv` are not linked until Mr. Polsky decides. That includes the scanned Voices of Canada chapters and the Apple and LEGO documents.

## URLs

- An old page that already exists on gradefive.mrpolsky.com keeps its exact old URL (the old-URL inventory thread owns that map).
- New pages: `<subject>/<unit-id>/index.html` for the hub and `<subject>/<unit-id>/<lesson-slug>.html` for lessons, where `<subject>` is `math`, `social`, `science` or `la`.
- Each `path` in the JSON is relative to the site root. All links are built relative, so any depth works.

## Unit JSON

Copy the shape from `content/units/regions-of-canada.json` for videos, quizzes and activities.

Hub fields: `path, title, description, intro, goals[], hub_video, hub_review[quiz], challenge{title,text,steps[]}, activities[], helping{parents,teachers}, lessons[], art, accent, class_notes[]?`

Lesson fields (every section except Learn It is optional and appears only if present, always in this order):

1. `learn_heading`, `learn[{title, body, visual?}]`, `vocab[[term, meaning]]`: **Learn It**
2. `video{provider:"youtube", id, title, channel, minutes, notice, note?}`: **Video** (directly below Learn It)
3. `explore{heading, text, type, ...}`: **Explore**. Use `type:"interactive"` with `name, title, height, description` to embed `site/interactives/<name>/index.html`.
4. `examples[{title, steps[]}]`, `misconception{claim, why}`: **Examples**
5. `guided{problem, steps[{q, answers[], hint, explain}]}`: **Guided Practice**
6. `practice[{q, choices[], answer, explain}]`: **Practice**
7. `connections{real_world, think?}`: **Connections**
8. `activities[{type, provider, title, url, desc}]`: **Activities & extra help** (all non-video resources go here)

Also: `path, title, intro, description, teaches`, and optional `seo_title` (hub or lesson) for the browser/search title. Lead it with the topic name searchers type, for example "The Interior Plains of Canada: Land, Climate and Resources".

## Adaptive practice (Math)

Every Math lesson has a themed, adaptive practice card right after its Practice quiz, in the same Practice step. Nothing else on the lesson moves.

- `content/adaptive-practice.json` lists the skills each lesson practises (by lesson `path`) and the topic theme of each unit. Add a lesson here to give it a card.
- `site/assets/adaptive-engine.js` is the question engine (no DOM). A skill is `def(id, label, gen)`: `gen(level, R)` returns a question built from its own numbers (prompt, picture, answer key, hints, worked steps, and `wrong` for common slips). Decimals use whole numbers scaled by 10^places, so there is no rounding error. Mastery (level, streak, last five outcomes) is saved in `localStorage` as `g5-learning-v1`; finishing a set also ticks the lesson in `g5-progress`.
- `site/assets/adaptive-practice.js` builds the card; `adaptive-practice.css` holds the seven themes (chalk, workshop, receipt, bakery, notebook, blueprint, gameshow), each with a dark version.
- Tests: `node scripts/check-adaptive.cjs` (every skill, level and seed; keys, wrong answers, variety, built pages) and `python3 scripts/verify_adaptive.py` (recomputes every answer a second way in Python with exact Fraction/Decimal arithmetic). Both run in the PR check. A new skill needs a branch in the Python verifier.

## House rules

- Student-friendly Grade 5 language everywhere.
- Page titles read "Lesson | Mr. Polsky" (the builder adds the suffix).
- Real curriculum outcomes only. Do not invent outcomes, sources or test claims. No AI-generated diagrams that teach math or science; draw accurate ones in code.
- Videos: check each one is real and embeddable before using it.
- Links: only Mr. Polsky's own material, the permitted sources (Black Gold Grade 5 sites, alexmunro.cbe.ab.ca) and well-known free sites. Never import dead old links.
- Flagship interactives follow the Grade 8 quality bar:
  - hands-on, and shows what paper cannot
  - never blocked
  - works with touch, mouse and keyboard
  - honest numbers, accessible
  - fits the screen with no scroll
  - visually rich craft on the real content, no mascots
  - follows the parent page's `.dark` class
- Verify in a real browser (Playwright) at 320, 375, 768 and 1366px before opening a PR.
- Never change or remove the analytics or AdSense IDs.

## Lesson backbone (scripts/backbone.py)
Every lesson builder gives its blocks to `backbone.assemble()`. Same order and same "On this page" labels on every lesson:
Start here, Learn It, Video (then the quick check "Did it click?"), Explore (true stories, people, labs, maps, interactives), Examples ("Look closer" in Social and LA), Guided practice, Practice (and writing), Connections (real world, go further, missions), Activities & extra help.
Do not add a new top-level section: add a block with an existing key, or give `backbone.ORDER` a new key inside the right step. Hubs: Lessons first, then stories, Try it, Word wall, Video, Mixed review, Challenge, Activities, For grown-ups.

## Site search
The header search (all pages) reads `search-index.json` and `search-text.json`, which `scripts/search_index.py` builds from the finished HTML at the end of `build.py`. It indexes pages, section headings, word-pill vocabulary, "Meet the people" characters and embedded interactives automatically. Nothing to maintain per unit. UI lives in `site/assets/search.js` and `search.css`; the dialog markup is in `footer()` in `build.py`.

## Search titles and descriptions

A page's search title and description normally come from its unit JSON. When a generated one is too long (Google cuts titles near 60 characters and descriptions near 160) or too short, add a hand-written one to `content/seo-overrides.json` (`titles` has no " | Mr. Polsky" suffix; keys are page paths). Titles must say plainly what the page is: no keyword stuffing. Do not touch Regions of Canada titles without checking Search Console first, because those pages carry the most traffic.

## Optional design reference

`fouroh3/ui-ux-pro-max-skill` is a free, MIT-licensed searchable library of UI styles, palettes, font pairings, accessibility and UX rules. Use it as a reference when designing a new hub or interactive (`python3 src/ui-ux-pro-max/scripts/search.py "<query>" --domain ux`). It is advice, not a template: Mr. Polsky's approved look and the checks above still win.
