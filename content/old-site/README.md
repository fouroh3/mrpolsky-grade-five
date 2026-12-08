# Old site inventory, redirects and SEO plan

Everything gradefive.mrpolsky.com exposes today, where each URL goes in the rebuild, and the search plan that protects and regrows its traffic.

Crawled read-only on Dec 1 2026 (sitemap.xml: 214 URLs, 67 pages + 147 PDFs; plus pages and files found by following links and in Search Console). `inventory.csv` includes Google clicks and impressions for the last 16 months (Search Console, `tools/old_site/gsc_pages.tsv`).

| File | What |
|---|---|
| `inventory.csv` | One row per old URL: kind, subject, unit, title, old topic, new-curriculum fit, action, new home, priority, size, notes |
| `../redirects.json` | 301 map for the builder's `.htaccess` (`from`/`to` are root-relative, URL-encoded exactly as on the server) plus a `gone` list |
| `../../tools/old_site/build_inventory.py` | Source of both files. Edit the tables there, then run `python3 tools/old_site/build_inventory.py` |

## How unit threads use this

- Filter `inventory.csv` by your `unit`. Every `keep` page is yours to rebuild **at that exact path**. Every `keep-file` PDF/image stays at its exact path on the server; link it from your lesson's **Activities & extra help** using the old URL.
- `review` rows (Apple/LEGO/Alberta Education documents, dated class handouts) are **not** to be linked until Daniel decides.
- The scanned *Voices of Canada* chapters (Ch 1–12) and their question PDFs are cleared: Daniel confirmed on Dec 1 2026 he may share them. Link each from the matching region or Canada's story lesson.
- `gone` rows (class lists, student names, consent forms, full-text novels) must never be restored, linked or redirected.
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
| PDFs for Daniel to decide | 6 | Third-party/old-curriculum docs (12 *Voices of Canada* chapters cleared Dec 1 2026) |
| Resource images | 16 | Kept at old URL |
| Old iWeb-era URLs (404 today) | 8 | 301 to the current page |
| EverWeb broken links inside news posts (`News/Entries/<year>/math.html` etc.) | ~220 | 301 to the real page |
| Private / copyrighted files | 19 | 8 are **still live** under `News/ewExternalFiles/` (student names, class list, consent form, full-text novels): Daniel must delete them on GoDaddy. `.htaccess` answers 404 for all 19 |
| Live files missing from the sitemap (found via Search Console) | 47 | Old copies, photo pages, 2014/2015 newsletters, chapter-question PDFs |
| Mistyped URLs Google has seen | 19 | 301 to the right page |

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
- `Person` for Mr. Polsky on `polsky.html`, linked as `author` from lessons (real teacher, ten years teaching Grade 5, mrpolsky.com running since about 2013: strong trust and authority signals worth stating on the About page).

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

### 7. Priority topics and keywords (from Search Console)

Ordered by real Google clicks (16 months to Nov 29 2026) and by impressions we are failing to turn into clicks.

| Priority | Topic | Page(s) | 16-mo clicks | What the data says | Phrases to target |
|---|---|---|---|---|---|
| 1 | Regions of Canada | `regionsofcanada/*` (7 pages) | 18,515 | 2.08M impressions, under 1% CTR. "interior plains" alone: 48K impressions, 370 clicks; "western cordillera" 39K / 69; "cordillera" 25K / 65 | interior plains, western cordillera, cordillera region canada, physical regions of canada (map), st lawrence lowlands, arctic lowlands, canadian shield map, regions of canada for kids, X natural resources, X landforms |
| 1 | Social Studies hub | `social-studies.html` | 4,014 | Brand + "grade 5 social studies alberta" | grade 5 social studies alberta, mr polsky grade 5 social |
| 1 | Canada maps | `Maps & Atlas.pdf`, map images | 1,277 | "map of canada pdf", "canada map pdf", "map of canada with provinces and capitals pdf" (≈370 clicks) | printable map of canada pdf, provinces and capitals |
| 1 | Hatchet novel study | 4 chapter-question PDFs + final project | 3,661 | Biggest non-Canada draw. Queries: hatchet chapter questions, hatchet questions and answers pdf, hatchet final project | Build an HTML Hatchet novel-study page linking the PDFs |
| 1 | Brand | home, hubs | 2,564 home | "mr polsky grade 5" 1,031 clicks, "mr polsky" 527 | Keep "Mr. Polsky" in every title |
| 1 | Voices of Canada chapter PDFs | `Ch 1`–`Ch 12` | 3,297 | "voices of canada", "grade 5 social studies textbook pdf alberta". Cleared by Daniel to share | Link each chapter from its region page |
| 2 | Division practice | `Division2x1/2x2.pdf`, long division | 1,153 | "4-digit by 2-digit division worksheets with answers" | long division worksheets, DMSB |
| 2 | Math hub | `math.html` | 1,083 | "grade 5 math alberta", "alberta grade 5 math worksheets" | grade 5 math alberta worksheets |
| 2 | Language Arts hub | `languagearts.html`, story rubric | 1,051 | | |
| 2 | Weather | clouds, instruments, links, symbols | 391 | "weather instruments grade 5"; instruments page has 34K impressions | types of clouds for kids, weather instruments |
| 2 | Electricity | study guide, project, Series Parallel Explained, links | 571 | Series/parallel PDF: 59K impressions, 107 clicks | series and parallel circuits for kids |
| 2 | CPR, Famous Five, current events, newcomers, NWMP | | 432 | Small today; evergreen topics worth growing | canadian pacific railway for kids, famous five canada |
| 3 | Science hub, wetlands, chemistry, STEM, March Madness | | <600 | | |

Takeaways:
- Traffic fell 61% (Sep–Nov 2025: 13,789 clicks; Sep–Nov 2026: 5,309). Impressions fell 59%, so Google is showing the pages less (mobile-unfriendly, stale), not just fewer people clicking.
- The Regions pages rank for huge queries at low positions. Mobile-friendly rebuilt pages with the region name first in the title ("The Interior Plains of Canada: Landforms, Climate and Resources | Mr. Polsky") are the single biggest opportunity.
- Year-round PDFs (Hatchet questions, maps, division worksheets) earn ~20% of clicks. Give each an HTML landing page so the page, not the bare PDF, ranks (and can carry the site's navigation and ads).
- School-year seasonality: Sep–Nov and Jan peak, Jul–Aug trough. Launching before late August 2027 catches the next peak; earlier is better.

### 8. Keep it alive

- Each unit thread: replace dead outbound links rather than importing them (house rule).
- After launch: compare Search Console clicks per old URL (baseline pulled before launch) at 2, 4 and 8 weeks; any page that drops more than 30% gets checked for redirect or content loss.
- AdSense: no change to placement rules (non-intrusive, like Grade 8). Faster, mobile-friendly pages raise page views per visit, which matters more than ad density.

## Publish rule for old files (GoDaddy)

The PDFs and images under `ewExternalFiles/`, `News/ewExternalFiles/` and `regionsofcanada/ewExternalFiles/` are **not in this repo**; lessons link them at their old addresses, so they only work if those files stay on the server.

- Publish the new site **on top of** the old one. Never clear or replace `ewExternalFiles/` folders.
- Delete only the `gone` files listed in `content/redirects.json` (class lists, student names, consent forms, full-text novels).
- Before and after launch run `python3 scripts/build.py && python3 tools/old_site/check_file_links.py` (offline: every linked file is a known old file and none is private). After publishing, run it again with `--live https://gradefive.mrpolsky.com/` to confirm every linked file answers 200.
- Known unverified: `IMG_1925.jpg` (Reading Responses poster) is linked but is not in the inventory. Confirm it exists on the server, or upload it.
