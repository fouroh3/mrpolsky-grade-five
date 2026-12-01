# Old site inventory, redirects and SEO plan

Everything gradefive.mrpolsky.com exposes today, where each URL goes in the rebuild, and the search plan that protects and regrows its traffic.

Crawled read-only on Dec 1 2026 (sitemap.xml: 214 URLs, 67 pages + 147 PDFs; plus pages and files found by following links).

| File | What |
|---|---|
| `inventory.csv` | One row per old URL: kind, subject, unit, title, old topic, new-curriculum fit, action, new home, priority, size, notes |
| `../redirects.json` | 301 map for the builder's `.htaccess` (`from`/`to` are root-relative, URL-encoded exactly as on the server) plus a `gone` list |
| `../../tools/old_site/build_inventory.py` | Source of both files. Edit the tables there, then run `python3 tools/old_site/build_inventory.py` |

## How unit threads use this

- Filter `inventory.csv` by your `unit`. Every `keep` page is yours to rebuild **at that exact path**. Every `keep-file` PDF/image stays at its exact path on the server; link it from your lesson's **Activities & extra help** using the old URL.
- `review` rows (scanned textbook chapters, Apple/LEGO/Alberta Education documents) are **not** to be linked until Daniel decides.
- `gone` rows (class lists, student names, consent forms, full-text novels) are already 404. Never restore, link or redirect them.
- If you retire or rename something, add it in `build_inventory.py`, not by hand.

## What the crawl found

| | Count | Plan |
|---|---|---|
| Subject hubs (`math.html`, `social-studies.html`, `science.html`, `languagearts.html`, `stem.html`) | 5 | Keep URLs; become striking hubs |
| Lesson-like pages | 23 | Keep URLs; rebuilt as full lessons (Regions of Canada: done) |
| Link-list page folded into a hub | 1 | `socialstudies-regionslinks.html` → Regions hub |
| Class pages (calendar, photos, news front/archive) | 7 | Retire → 301 |
| Class newsletters 2017–2023 | 36 | Retire → 301 home (6 from 2023 were never in the sitemap) |
| PDFs kept at old URL | 131 | Linked from the matching unit |
| PDFs for Daniel to decide | 18 | 12 scanned *Voices of Canada* chapters, 6 third-party/old-curriculum docs |
| Resource images | 16 | Kept at old URL |
| Old iWeb-era URLs (404 today) | 8 | 301 to the current page |
| EverWeb broken links inside news posts (`News/Entries/<year>/math.html` etc.) | ~220 | 301 to the real page |
| Private files | 11 | Already 404, stay gone |

### Problems on the live site today (why traffic is sliding)

1. **Not mobile-friendly.** Every page sets `<meta name="viewport" content="width=1000">`. Google ranks on the mobile version; most Grade 5 students search on phones and Chromebooks.
2. **Broken sharing tags.** The home page carries placeholder Open Graph tags (`og:title "I am a title"`, `og:url "IamAUrl.yes"`, `og:image "imageURL.cool"`) after the real ones.
3. **Thin or missing descriptions.** Only 9 of 67 pages have a meta description (two of those are broken markup); Social Studies, every Regions page, CPR, Famous Five and NWMP have none. Titles are generic ("Social Studies | Regions of Canada | Cordillera").
4. **Canonical points at `http://`**, `lang="en-AU"`, no `robots.txt` (404), sitemap includes class newsletters and misses the 2023 posts.
5. **Link rot.** Pages link to about 1,500 outside pages beyond the shared header (math.html alone over 200), many to hosts that look retired or moved (members.shaw.ca personal pages, chemistry.about.com, hrsbstaff.ednet.ns.ca). Not yet link-checked one by one; unit threads check theirs. Dead outbound links read as an abandoned site.
6. **Heavy PDFs, little HTML.** The best teaching (math dictionary, DMSB, place value chart, Famous Five, newcomer biographies) is locked in PDFs, so Google can't rank it as a lesson.
7. **Old curriculum labels** ("Unit SLEs", Program of Studies wording) and an old curriculum-at-a-glance PDF.
8. Huge files: `World Flags.png` 12 MB, `Maps & Atlas.pdf` 9.5 MB, Apple coding guide 19 MB.

## SEO plan

### 1. Protect what ranks (launch blockers)

- Every old URL either serves the rebuilt page at the same path or 301s (this inventory). Zero old URL may 404 at launch unless it is in `gone`.
- **Deploy must never delete server files that are not in the build.** `publish-manifest.json` lists only new pages and assets; the 150 old PDFs and images live only on GoDaddy. The FTPS publish must upload, not mirror-delete. (Builder owner: please confirm.)
- `.htaccess`: force `https://` and the bare host, then the 301s from `redirects.json`, then `ErrorDocument 404 /404.html` (a friendly 404 with search).
- Before launch, crawl the review build with every `inventory.csv` URL and assert 200 or a single-hop 301.

### 2. Titles and descriptions

- Title: `Lesson Name | Mr. Polsky` (builder already does this). Put the searched phrase first and the grade in the name where it reads naturally: "Regions of Canada for Grade 5", "Long Division Steps (DMSB)", "The Famous Five and the Persons Case".
- Hubs: "Grade 5 Math", "Grade 5 Social Studies", etc.; home: "Grade 5 Lessons, Videos and Practice".
- Description: one sentence a 10-year-old and a parent understand, 120–155 characters, says what you can *do* on the page. Every page gets one (builder field `description` is required).
- One `<h1>` that matches the title; section headings in lesson order (Learn It, Video, Explore, ...).

### 3. Structured data (builder already emits WebSite, WebPage/CollectionPage, BreadcrumbList)

- Lessons: add `LearningResource` (`educationalLevel: Grade 5`, `learningResourceType`, `teaches`, `educationalAlignment` to the Alberta outcome, `isAccessibleForFree: true`).
- Practice quizzes: `Quiz` with `hasPart` questions where the quiz is on the page.
- Videos: `VideoObject` only for videos we host; for YouTube embeds use the embed's own markup (no fake VideoObject).
- Glossary pages: `DefinedTermSet` / `DefinedTerm` (math dictionary, vocabulary lists).
- `Person` for Mr. Polsky on `polsky.html`, linked as `author` from lessons (real teacher, ten years in Grade 5: a trust signal).

### 4. Sharing previews

- Per-unit share image (1200×630) drawn from the unit's hero art, not the generic icon; `twitter:card summary_large_image`.
- `og:locale en_CA`, `lang="en-CA"` (builder already does this).

### 5. Sitemap and crawl

- Builder sitemap lists only published pages: good. Add `<lastmod>` per page and keep the old PDFs we still link in a second `sitemap-files.xml` so Google keeps them indexed.
- `robots.txt` with the sitemap line (builder does this in production).
- Submit the new sitemap in Search Console on launch day; watch Coverage and Pages reports weekly for 8 weeks.

### 6. Turn PDF-only teaching into HTML pages (biggest growth lever)

These are proven Mr. Polsky resources that only exist as PDFs. Each becomes an HTML lesson section or page that links its PDF as a printable:

1. Math dictionary (6 PDFs) → one searchable Grade 5 math glossary with diagrams.
2. DMSB long division + Long Division Key & Notes → long division lesson with a step-by-step interactive.
3. Place value chart, expanded/standard/word form images → Place Value unit.
4. Fractions 1–5 notes → Fractions unit lessons.
5. Famous Five biographies (7 PDFs) → five short biography sections on the Famous Five page.
6. Alberta newcomer biographies (John Ware, Wong Yet, Charles Ora Card, ...) → Newcomers lesson.
7. Roadblock & Detour region games → interactive on each region page.
8. Wetland types (swamp, fen, bog, marsh), cloud types, weather instruments → science lessons.

### 7. Priority topics and keywords

Ranked by historic importance (Daniel: Social Studies was always the main draw) until Search Console data confirms. Update this list once real clicks are pulled.

| Priority | Topic | Page | Search phrases to target |
|---|---|---|---|
| 1 | Regions of Canada (6 regions) | `regionsofcanada/*` | regions of canada grade 5, physical regions of canada, cordillera region facts, canadian shield for kids, interior plains region, arctic region canada, atlantic region, great lakes st lawrence lowlands |
| 1 | Famous Five | `social-studies-famousfive.html` | famous five canada for kids, persons case, nellie mcclung, emily murphy |
| 1 | CPR | `socialstudies-cpr.html` | canadian pacific railway for kids, last spike, a mari usque ad mare |
| 1 | NWMP / March West | `socialstudies-nwmp-links.html` | north-west mounted police for kids, march west, fort macleod |
| 1 | Newcomers / settling the West | `socialstudies-newcomerslinks.html` | settlers in alberta, john ware, chinese railway workers |
| 1 | Long division (DMSB) | Whole-number operations | long division steps, DMSB, divide multiply subtract bring down |
| 1 | Place value | Place Value unit | grade 5 place value chart, expanded form, standard form |
| 1 | Math dictionary | glossary | grade 5 math vocabulary, math dictionary for kids |
| 2 | Fractions | Fractions unit | equivalent fractions grade 5, improper fractions to mixed numbers |
| 2 | Weather | `science-weather*` | types of clouds for kids, weather instruments, weather symbols |
| 2 | Wetlands | `science-wetlandslinks.html` | types of wetlands bog fen marsh swamp, wetland food web |
| 2 | Pixar story rules | `languagearts-pixarstoryrules.html` | pixar story spine, pixar rules of storytelling for kids |
| 2 | March Madness math | `math-marchmadness.html` | march madness math project (seasonal, every March) |
| 3 | New curriculum gaps | Ancient Civilizations etc. | ancient civilizations grade 5 alberta (no kid-level competitor in Alberta) |

### 8. Keep it alive

- Each unit thread: replace dead outbound links rather than importing them (house rule).
- After launch: compare Search Console clicks per old URL (baseline pulled before launch) at 2, 4 and 8 weeks; any page that drops more than 30% gets checked for redirect or content loss.
- AdSense: no change to placement rules (non-intrusive, like Grade 8). Faster, mobile-friendly pages raise page views per visit, which matters more than ad density.
