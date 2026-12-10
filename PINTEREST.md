# Pinterest for the Grade 5 site

Pinterest teachers search "grade 5 fractions lesson"; these three pieces put the lessons in front of them without hand-made pins.

| Piece | Where | What it does |
|---|---|---|
| Bulk CSVs | `pinterest/*.csv` | One row per lesson and unit hub (235 pins), one set per subject, max 200 rows per file. Upload once to back-fill. |
| RSS feeds | `https://gradefive.mrpolsky.com/feeds/pinterest-<math\|social-studies\|science\|language-arts>.xml` | Pinterest auto-pins anything new within 24 h. Lists only pages not in `content/pinterest-pinned.json`. |
| Rich Pins | `og:type=article`, `article:author`, `pinterest-rich-pin` on every lesson | Any pin of a lesson shows its title and description. |

Pinterest rules checked Dec 10 2026: RSS 2.x only (not Atom), each item link must be on the claimed domain, images from `media:content`/`enclosure`, up to 200 pins/day, one feed per board. Bulk CSV: 8 columns (Title, Media URL, Pinterest board, Thumbnail, Description, Link, Publish date, Keywords), Title 100 / Description 500 characters, 200 rows per file, UTF-8.

## One-time setup (Daniel)
1. Pinterest business account; claim `gradefive.mrpolsky.com`.
2. Create 4 boards: Grade 5 Math Lessons, Grade 5 Social Studies Lessons, Grade 5 Science Lessons, Grade 5 Language Arts Lessons.
3. Business hub > Create > Create Pins > Bulk create: upload the 4 CSVs.
4. Settings > Claimed accounts > website > Add RSS feed: one feed per board (URLs above).
5. Validate one lesson at https://developers.pinterest.com/tools/url-debugger/.

## When lessons change
- New lesson: add it, run `python3 scripts/social_cards.py` for its card, merge. It appears in its subject feed and is pinned automatically.
- Regenerate CSVs: `python3 scripts/build.py --production --launch --pinterest-csv`.
- After uploading CSVs: `... --pinterest-seed` records those pages as pinned so feeds skip them.
