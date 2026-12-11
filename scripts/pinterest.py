#!/usr/bin/env python3
"""Pinterest, automated: RSS feeds (auto-pin new lessons) and bulk-upload CSVs (back-fill every existing lesson).

Every lesson (and unit hub) already has a tall 2:3 pin image from scripts/social_cards.py. This module turns that into:

1. Four RSS feeds, written on every build to dist/feeds/pinterest-<subject>.xml. Pinterest "Auto-publish Pins from RSS"
   reads one feed per board. A feed lists the subject's landing page (so it is never empty) plus pages NOT yet in content/pinterest-pinned.json, so a new lesson becomes a pin
   by itself and nothing already pinned by the CSV is pinned twice.
2. Bulk-upload CSVs (Pinterest "Create multiple Pins": max 200 per file), written only when asked:
       python3 scripts/build.py --production --launch --pinterest-csv
   Files land in pinterest/ (one set per subject, split at 200 rows). Then record them as pinned so the feeds skip them:
       python3 scripts/build.py --production --launch --pinterest-seed
Never put student names or photos in a pin: every title/description here comes from the public lesson page.
"""
import csv, datetime, email.utils, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / 'content/pinterest-pinned.json'
BOARDS = {  # subject title -> (board name, feed file, keyword stem)
    'Math': ('Grade 5 Math Lessons', 'pinterest-math.xml', 'math'),
    'Social Studies': ('Grade 5 Social Studies Lessons', 'pinterest-social-studies.xml', 'social studies'),
    'Science': ('Grade 5 Science Lessons', 'pinterest-science.xml', 'science'),
    'Language Arts': ('Grade 5 Language Arts Lessons', 'pinterest-language-arts.xml', 'language arts'),
}
CSV_COLS = ['Title', 'Media URL', 'Pinterest board', 'Thumbnail', 'Description', 'Link', 'Publish date', 'Keywords']

def clip(text, n):
    text = re.sub(r'\s+', ' ', text).strip()
    if len(text) <= n:
        return text
    return text[:n - 1].rsplit(' ', 1)[0].rstrip(' ,;:.') + '…'

def pins(b):
    """One dict per pin-able page: lessons and unit hubs that are published and have a tall pin image."""
    out = []
    for p in b.PAGES:
        if not p['publish'] or p.get('index') is False or p['kind'] not in ('LearningResource', 'CollectionPage') or not p['crumbs']:
            continue
        subject = p['crumbs'][0]
        if subject not in BOARDS or len(p['crumbs']) < 2:   # skips the four subject pages and anything outside a unit
            continue
        img = b.social_img(p['path'], True)
        if not img:
            continue
        unit, lesson = p['crumbs'][1], p['kind'] == 'LearningResource'
        board, feed, stem = BOARDS[subject]
        title = clip(re.sub(r'\s*\|\s*Mr\. Polsky$', '', p['title']), 100)
        desc = re.sub(r'^Grade 5 [a-z ]*?(lesson|guide|unit)?:\s*', '', p['description'].strip(), flags=re.I)
        kind_word = 'lesson' if lesson else 'unit'
        tail = f' Free Grade 5 {subject} {kind_word} for students, teachers and parents, with video, interactive practice and activities. Mr. Polsky, Alberta.'
        description = clip(desc[:1].upper() + desc[1:], 500 - len(tail)) + tail
        words = dict.fromkeys(w for w in [f'grade 5 {stem}', f'grade 5 {unit.lower()}', f'{unit.lower()} {kind_word}', f'{stem} lesson',
                                          'grade 5 lesson', 'grade 5', f'grade 5 {stem} unit', 'free lesson', 'teacher resources', 'elementary'] if w)
        out.append({'path': p['path'], 'url': b.BASE + ('' if p['path'] == 'index.html' else p['path']), 'image': b.BASE + 'assets/social/' + img,
                    'imgfile': b.ROOT / 'site/assets/social' / img, 'title': title, 'description': description, 'subject': subject,
                    'unit': unit, 'board': board, 'feed': feed, 'keywords': ', '.join(words), 'lesson': lesson})
    return out

def subject_pins(b):
    """The four subject landing pages. They are not in the CSVs, so each feed always carries one genuinely new pin
    (Pinterest refuses a feed with no items) and nothing is pinned twice."""
    out = []
    for p in b.PAGES:
        if p['publish'] and p['kind'] == 'CollectionPage' and len(p['crumbs']) == 1 and p['crumbs'][0] in BOARDS:
            subject = p['crumbs'][0]
            img = b.social_img(p['path'], True)
            if not img:
                continue
            board, feed, stem = BOARDS[subject]
            desc = re.sub(r'\s+', ' ', p['description']).strip()
            out.append({'path': p['path'], 'url': b.BASE + p['path'], 'image': b.BASE + 'assets/social/' + img, 'imgfile': b.ROOT / 'site/assets/social' / img,
                        'title': clip(f'Grade 5 {subject}: Free Lessons, Videos and Practice', 100),
                        'description': clip(desc, 380) + f' Free Grade 5 {subject} lessons for students, teachers and parents. Mr. Polsky, Alberta.',
                        'subject': subject, 'board': board, 'feed': feed})
    return out

def feed_xml(b, subject, items):
    board, feed, _ = BOARDS[subject]
    now = email.utils.format_datetime(datetime.datetime.now(datetime.timezone.utc))
    esc = html.escape
    rows = ''
    for it in items:
        size = it['imgfile'].stat().st_size
        rows += (f'<item><title>{esc(it["title"])}</title><link>{esc(it["url"])}</link><guid isPermaLink="true">{esc(it["url"])}</guid>'
                 f'<description>{esc(it["description"])}</description><pubDate>{now}</pubDate>'
                 f'<enclosure url="{esc(it["image"])}" length="{size}" type="image/jpeg"/>'
                 f'<media:content url="{esc(it["image"])}" medium="image" type="image/jpeg" width="800" height="1200"/></item>')
    return ('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f'<title>Mr. Polsky Grade 5 {esc(subject)}: new lessons</title><link>{b.BASE}</link>'
            f'<description>New free Grade 5 {esc(subject)} lessons from Mr. Polsky. Feeds the "{esc(board)}" Pinterest board.</description>'
            f'<language>en-ca</language><atom:link href="{b.BASE}feeds/{feed}" rel="self" type="application/rss+xml"/>{rows}</channel></rss>\n')

def build(b):
    if not b.PROD:
        return                     # the private review build has no feeds
    allpins = pins(b)
    pinned = set(json.loads(LEDGER.read_text())) if LEDGER.exists() else set()
    (b.DIST / 'feeds').mkdir(exist_ok=True)
    counts = {}
    for subject, (_, feed, _) in BOARDS.items():
        new = [x for x in subject_pins(b) if x['subject'] == subject] + [x for x in allpins if x['subject'] == subject and x['path'] not in pinned]
        (b.DIST / 'feeds' / feed).write_text(feed_xml(b, subject, new))
        counts[subject] = len(new)
    print(f'Pinterest: {len(allpins)} pin-able pages, {len(pinned)} already pinned; feed items {counts}')
    if '--pinterest-csv' in sys.argv:
        out = ROOT / 'pinterest'
        out.mkdir(exist_ok=True)
        for f in out.glob('*.csv'):
            f.unlink()
        for subject, (board, _, stem) in BOARDS.items():
            rows = [x for x in allpins if x['subject'] == subject]
            for n in range(0, len(rows), 200):
                part = rows[n:n + 200]
                name = f'pins-grade5-{stem.replace(" ", "-")}-{n // 200 + 1}.csv'
                with open(out / name, 'w', newline='', encoding='utf-8') as fh:
                    w = csv.writer(fh)
                    w.writerow(CSV_COLS)
                    for x in part:
                        w.writerow([x['title'], x['image'], x['board'], '', x['description'], x['url'], '', x['keywords']])
                print(f'  wrote pinterest/{name} ({len(part)} pins)')
    if '--pinterest-seed' in sys.argv:
        LEDGER.write_text(json.dumps(sorted(x['path'] for x in allpins), indent=1) + '\n')
        print(f'  recorded {len(allpins)} pages as pinned in {LEDGER.relative_to(ROOT)}')
