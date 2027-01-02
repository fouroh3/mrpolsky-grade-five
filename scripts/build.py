#!/usr/bin/env python3
"""Build the Grade 5 website from content/*.json into dist/.

    python scripts/build.py                # private review build (noindex, no ads, no analytics)
    python scripts/build.py --production   # gradefive.mrpolsky.com build

Content lives in content/. Shared static files (styles, scripts, icons) live
in site/ and are copied as-is. Every internal link is written as a relative
URL so the same build works on GoDaddy and on a private review site.

The look matches the Grade 8 site: its stylesheets are copied into
site/assets/ from fouroh3/mrpolsky-grade-eight (see site/assets/README.md).
"""
import datetime, hashlib, html, json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import extras
import backbone
import research
import assessment
from posixpath import relpath, dirname

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
PROD = '--production' in sys.argv
TODAY = datetime.date.today().isoformat()
LAUNCH = '--launch' in sys.argv   # launch build: review-only hubs (publish:false in site.json) are published too
SITE = json.loads((ROOT / 'content/site.json').read_text())
HOST = SITE['host']
BASE = f'https://{HOST}/'
REGIONS_MAP = json.loads((ROOT / 'content/canada-regions-map.json').read_text())

CUSTOM_UNITS = {'regions-of-canada'}   # units with their own builder in this file
PAGES = []   # every page written: {path,title,description,publish,index}
e = lambda s: html.escape(str(s), quote=True)

def unit_file(uid):
    p = ROOT / 'content/units' / f'{uid}.json'
    return json.loads(p.read_text()) if p.exists() else None

UNITS = {}
for subj in SITE['subjects']:
    for u in subj['units']:
        data = unit_file(u['id'])
        if data:
            UNITS[u['id']] = data

def asset_version(name):
    p = ROOT / 'site/assets' / name
    return hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.exists() else '0'

def link(frm, to):
    """Relative URL from page `frm` to site path `to` (both like 'math/x.html')."""
    if to.startswith(('http://', 'https://', 'mailto:', '#')):
        return to
    to = to.lstrip('/')
    frag = ''
    if '#' in to:
        to, frag = to.split('#', 1)
        frag = '#' + frag
    if to == '':
        to = 'index.html'
    r = relpath(to, dirname(frm) or '.')
    return r + frag

def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="{{ROOT}}assets/icons.svg#{name}"/></svg>'

CHEVRON = '<svg viewBox="0 0 12 8" aria-hidden="true"><path d="m1 1 5 5 5-5"/></svg>'

# ---------------------------------------------------------------- layout

def subject_of(sid):
    return next(s for s in SITE['subjects'] if s['id'] == sid)

def unit_path(uid):
    u = UNITS.get(uid)
    return u['path'] if u else None

SOCIALS = [('instagram', 'Instagram', '@mr.polsky', 'https://www.instagram.com/mr.polsky'),
           ('tiktok', 'TikTok', '@mr_polsky', 'https://www.tiktok.com/@mr_polsky'),
           ('facebook', 'Facebook', 'mrpolsky.yyc', 'https://www.facebook.com/mrpolsky.yyc'),
           ('youtube', 'YouTube', '@mr.polsky', 'https://www.youtube.com/@mr.polsky'),
           ('x', 'X', '@mr_polsky', 'https://x.com/mr_polsky')]
HEADER_SOCIALS = ('instagram', 'tiktok', 'facebook')  # YouTube and X appear on the About page only

def social_icon(k):
    return f'<svg class="social-icon" aria-hidden="true" focusable="false"><use href="{{ROOT}}assets/social-icons.svg#{k}"/></svg>'

def header(frm, active):
    L = lambda p: link(frm, p)
    grades = ''.join(
        f'<a class="grade-current" href="{L("index.html")}" aria-label="Grade 5 home" aria-current="true"><span>GRADE</span> 5</a>' if g.get('current')
        else f'<a href="{e(g["url"])}">{e(g["label"])}</a>' for g in SITE['grades'])
    menus = []
    for s in SITE['subjects']:
        ready = [u for u in s['units'] if u['id'] in UNITS]
        items = ''.join(f'<li><a href="{L(UNITS[u["id"]]["path"])}">{e(u["title"])}</a></li>' for u in ready)
        soon = [u for u in s['units'] if u['id'] not in UNITS]
        if soon:
            items += ''.join(f'<li><span class="nav-soon">{e(u["title"])} <small>coming soon</small></span></li>' for u in soon)
        cls = ' active' if s['id'] == active else ''
        menus.append(
            f'<div class="subject-nav"><button class="subject-nav-trigger{cls}" aria-expanded="false" aria-controls="nav-{s["id"]}">{e(s["title"])}{CHEVRON}</button>'
            f'<div class="subject-nav-panel" id="nav-{s["id"]}" hidden><a class="subject-nav-overview" href="{L(s["path"])}">{e(s["title"])} overview <span aria-hidden="true">→</span></a>'
            + (f'<span class="subject-nav-label">Units</span><ul>{items}</ul>' if items else '<p class="nav-soon">Being rebuilt. Check back soon!</p>')
            + '</div></div>')
    return (f'<a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="nav-inner">'
            f'<div class="brand-family"><a class="brand" href="https://mrpolsky.com/" aria-label="Mr. Polsky main website">MR. POLSKY</a>'
            f'<nav class="grade-navigation" aria-label="Choose a grade">{grades}</nav></div>'
            f'<nav class="desktop-nav" aria-label="Main navigation">{"".join(menus)}</nav>'
            f'<button class="header-search" data-open-search aria-label="Open topic search">{icon("search")}<span>Search anything…</span></button>'
            f'<nav class="header-social" aria-label="Mr. Polsky on social media">' + ''.join(
                f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n} (opens in a new tab)" title="{n}">{social_icon(k)}</a>'
                for k, n, h, u in SOCIALS if k in HEADER_SOCIALS) + '</nav>'
            f'<button class="icon-button" id="theme-toggle" aria-label="Switch to dark theme" aria-pressed="false">{icon("sun")}</button>'
            '</div></header>')

def sitemap_cols(frm):
    """Every subject with its ready units: used in the footer and the search dialog so any page is two taps from anywhere."""
    L = lambda p: link(frm, p)
    cols = ''
    for s in SITE['subjects']:
        ready = [u for u in s['units'] if u['id'] in UNITS]
        if not ready:
            continue
        items = ''.join(f'<li><a href="{L(UNITS[u["id"]]["path"])}">{e(u["title"])}</a></li>' for u in ready)
        cols += f'<div><h3><a href="{L(s["path"])}">{e(s["title"])}</a></h3><ul>{items}</ul></div>'
    return cols

def pin_link(frm):
    """'Save to Pinterest' for pages with a tall pin image (teachers and parents pin lessons to boards)."""
    from urllib.parse import quote
    if not social_img(frm, True) or frm in ('404.html', 'offline.html'):
        return ''
    page_url = BASE + ('' if frm == 'index.html' else frm)
    href = ('https://www.pinterest.com/pin/create/button/?url=' + quote(page_url, safe='') + '&media=' + quote(BASE + 'assets/social/' + social_img(frm, True), safe='')
            + '&description=' + quote('Free Grade 5 lesson from Mr. Polsky', safe=''))
    return f'<a class="footer-pin" href="{href}" target="_blank" rel="noopener nofollow">Save to Pinterest</a>'

def footer(frm, active):
    L = lambda p: link(frm, p)
    url = BASE + frm.replace('index.html', '') if frm != 'index.html' else BASE
    bottom = [('index.html', 'home', 'Home', 'home')] + [
        (s['path'], s['icon'], s['title'] if s['id'] != 'social' else 'Social', s['id'])
        for s in SITE['subjects'] if s['units']]
    nav = ''.join(f'<a href="{L(p)}" class="{"active" if k == active else ""}"{" aria-current=\"page\"" if k == active else ""}>{icon(ic)}<span>{e(t)}</span></a>' for p, ic, t, k in bottom)
    return (f'<footer class="site-footer"><div class="footer-map" aria-label="Site map">{sitemap_cols(frm)}'
            f'<div class="footer-people"><h3>For students</h3><ul><li><a href="{L("start-here.html")}">How to use this site</a></li><li><a href="{L("games/index.html")}">Games</a></li><li><a href="{L("math/glossary.html")}">Math glossary</a></li><li><a href="{L("science/glossary.html")}">Science glossary</a></li></ul>'
            f'<h3>For grown-ups</h3><ul><li><a href="{L("grown-ups.html")}">For parents and teachers</a></li><li><a href="{L("research/index.html")}">Research tools for teachers</a></li></ul></div></div>'
            f'<div class="footer-base"><span class="footer-copy">© MR. POLSKY · Grade 5 · Made for curious minds.</span>'
            f'<nav class="footer-links" aria-label="About and help"><a href="{L("about.html")}">About me</a><a href="{L("privacy.html")}">Privacy &amp; accessibility</a>'
            f'<button type="button" class="install-btn" data-install hidden>Add to Home Screen</button><a href="{L("contact.html")}">Contact</a></nav>'
            f'<span class="footer-end">{pin_link(frm)}<a href="#main" class="footer-top">Back to top ↑</a></span></div></footer>'
            '<dialog id="install-dialog" class="dialog install-dialog" aria-labelledby="install-title"><form method="dialog"><h2 id="install-title">Add Grade 5 to your Home Screen</h2>'
            '<p>Open the lessons like an app, with one tap. Pick your device:</p>'
            '<details open data-os="ios"><summary>iPhone or iPad (Safari)</summary><ol><li>Tap the <strong>Share</strong> button (the square with an arrow).</li><li>Scroll down and tap <strong>Add to Home Screen</strong>.</li><li>Tap <strong>Add</strong>.</li></ol></details>'
            '<details data-os="android"><summary>Android (Chrome)</summary><ol><li>Tap the <strong>⋮ menu</strong> at the top right.</li><li>Tap <strong>Install app</strong> or <strong>Add to Home screen</strong>.</li><li>Tap <strong>Install</strong>.</li></ol></details>'
            '<details data-os="desktop"><summary>Computer (Chrome, Edge or Safari)</summary><ol><li>Chrome or Edge: click the <strong>install icon</strong> at the right end of the address bar.</li><li>Safari on Mac: choose <strong>File → Add to Dock</strong>.</li></ol></details>'
            '<button class="primary install-go" type="button" data-install-prompt hidden>Install now</button><button class="secondary" value="close">Close</button></form></dialog>'
            f'<nav class="bottom-nav" aria-label="Mobile navigation">{nav}</nav>'
            '<dialog id="search-dialog" class="dialog" aria-label="Search the site"><form class="sx-head" id="sx-form" role="search" method="dialog">'
            f'{icon("search")}<input id="sx-q" type="search" aria-label="Search lessons, words and people" placeholder="Search lessons, words, people…" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search">'
            '<button type="button" class="sx-x sx-clear" aria-label="Clear search" hidden>✕</button><button type="button" class="sx-close" aria-label="Close search">Close</button></form>'
            '<div class="sx-chips" id="sx-chips" role="group" aria-label="Search in"></div>'
            '<div class="sx-body"><p class="sx-note" id="sx-note" role="status" aria-live="polite"></p><div id="sx-results"></div></div>'
            '<div class="sx-foot"><span><kbd>↑</kbd> <kbd>↓</kbd> move · <kbd>Enter</kbd> open · <kbd>Esc</kbd> close</span><span>Press <kbd>/</kbd> to search from anywhere</span></div></dialog>')

def slug_of(path):
    return re.sub(r'[^a-z0-9]+', '-', path.lower().replace('.html', '')).strip('-') or 'home'

def social_img(path, pin=False):
    """Name of the share card for this page (made by scripts/social_cards.py), or '' if there isn't one."""
    n = slug_of(path) + ('-pin' if pin else '') + '.jpg'
    return n if (ROOT / 'site/assets/social' / n).exists() else ''

def social_meta(path, title):
    """Open Graph + Twitter large card using the page's own 1200x630 card; Pinterest gets the tall 2:3 pin through pin:media."""
    img, pin = social_img(path), social_img(path, True)
    if not img:
        return (f'<meta property="og:image" content="{BASE}assets/icons/icon-512.png"><meta name="twitter:card" content="summary">'), ''
    out = (f'<meta property="og:image" content="{BASE}assets/social/{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
           f'<meta property="og:image:alt" content="{e(title)}: free Grade 5 lesson"><meta name="twitter:card" content="summary_large_image">'
           f'<meta name="twitter:image" content="{BASE}assets/social/{img}">')
    if pin:
        out += f'<meta name="pin:media" content="{BASE}assets/social/{pin}"><meta name="pinterest-rich-pin" content="true">'
    return out, pin

def page(path, title, description, body, active='', crumbs=(), publish=True, kind='WebPage', teaches=None, scripts=(), styles=()):
    """Write one complete HTML page."""
    frm = path
    root = link(frm, 'x')[:-1]  # relative prefix to the site root ('' or '../')
    full_title = f'{title} | Mr. Polsky'
    publish = publish or LAUNCH
    canonical = BASE + ('' if path == 'index.html' else path)
    robots = ('<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">'
              if PROD and publish else '<meta name="robots" content="noindex,nofollow">')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', '@id': BASE + '#website', 'url': BASE, 'name': 'Mr. Polsky', 'alternateName': 'Mr. Polsky Grade 5', 'inLanguage': 'en-CA'},
        {'@type': kind, '@id': canonical + '#page', 'url': canonical, 'name': title, 'description': description, 'inLanguage': 'en-CA',
         'isPartOf': {'@id': BASE + '#website'}, 'educationalLevel': 'Grade 5', **({'teaches': teaches} if teaches else {})}]}
    if crumbs:
        ld['@graph'].append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': BASE + p} for i, (n, p) in enumerate([('Home', ''), *crumbs])]})
    social, pin = social_meta(path, title)
    if social_img(path):
        ld['@graph'][1]['image'] = BASE + 'assets/social/' + social_img(path)
    # One named, verifiable author: the About page documents the teacher's school and degrees, so search and AI systems can tie lessons to a real teacher.
    teacher = {'@type': 'Person', '@id': BASE + 'about.html#teacher', 'name': 'Mr. Polsky', 'url': BASE + 'about.html',
               'jobTitle': 'Grade 5 teacher', 'worksFor': {'@type': 'School', 'name': 'Lakeshore School', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Calgary', 'addressRegion': 'AB', 'addressCountry': 'CA'}},
               'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'University of British Columbia'}, {'@type': 'CollegeOrUniversity', 'name': 'University of Calgary'}]}
    ld['@graph'][0]['publisher'] = {'@id': teacher['@id']}
    ld['@graph'][1]['author'] = {'@id': teacher['@id']}
    ld['@graph'].append(teacher)
    ld['@graph'][1].update({'isAccessibleForFree': True, 'audience': {'@type': 'EducationalAudience', 'educationalRole': 'student'}})
    if kind == 'LearningResource':
        ld['@graph'][1].update({'learningResourceType': 'lesson', 'interactivityType': 'mixed', 'typicalAgeRange': '10-11'})
    # Pinterest Rich Pins need og:type=article plus an author; lessons get both, so any saved pin shows the lesson's title and description.
    article_meta = (f'<meta property="article:author" content="Mr. Polsky"><meta property="article:section" content="{e(crumbs[0][0]) if crumbs else "Grade 5"}">'
                    if kind == 'LearningResource' else '')
    v = asset_version
    analytics = ''
    if PROD:
        analytics = f'<script src="{root}assets/analytics.js?v={v("analytics.js")}" data-measurement-id="{e(SITE["analytics_id"])}" defer></script><script src="{root}assets/advertising.js?v={v("advertising.js")}" defer></script>'
    extra = ''.join(f'<link rel="stylesheet" href="{root}assets/{s}?v={v(s)}">' for s in styles) + ''.join(f'<script src="{root}assets/{s}?v={v(s)}" defer></script>' for s in scripts)
    out = ('<!doctype html><html lang="en-CA"><head><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
           f'<title>{e(full_title)}</title><meta name="description" content="{e(description)}">{robots}'
           f'<link rel="canonical" href="{e(canonical)}"><meta name="theme-color" content="#102640">'
           '<meta name="application-name" content="Mr. Polsky"><meta name="apple-mobile-web-app-title" content="Mr. Polsky"><meta name="mobile-web-app-capable" content="yes">'
           f'<link rel="manifest" href="{root}manifest.webmanifest"><link rel="icon" href="{root}favicon.ico?v=3" sizes="any">'
           f'<link rel="icon" href="{root}assets/favicon.svg?v=3" type="image/svg+xml"><link rel="apple-touch-icon" sizes="180x180" href="{root}apple-touch-icon.png?v=3">'
           f'<meta property="og:title" content="{e(full_title)}"><meta property="og:description" content="{e(description)}">'
           f'<meta property="og:type" content="{"article" if kind == "LearningResource" else "website"}">{article_meta}<meta property="og:site_name" content="Mr. Polsky"><meta property="og:locale" content="en_CA">'
           f'<meta property="og:url" content="{e(canonical)}">{social}'
           f'<meta name="twitter:title" content="{e(full_title)}"><meta name="twitter:description" content="{e(description)}">'
           f'<meta name="site-root" content="{root}">'
           + ('' if PROD else '<meta name="g5-mode" content="review">') +
           f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
           '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
           '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;450;500;550;600;650;700&amp;family=Manrope:wght@500;600;650;700;750;800&amp;display=swap">'
           f'<link rel="stylesheet" href="{root}assets/site.css?v={v("site.css")}"><link rel="stylesheet" href="{root}assets/design-system.css?v={v("design-system.css")}">'
           f'<link rel="stylesheet" href="{root}assets/subject-navigation.css?v={v("subject-navigation.css")}"><link rel="stylesheet" href="{root}assets/grade5.css?v={v("grade5.css")}"><link rel="stylesheet" href="{root}assets/search.css?v={v("search.css")}">'
           f'<script src="{root}assets/subject-navigation.js?v={v("subject-navigation.js")}" defer></script>'
           f'<script src="{root}assets/grade5.js?v={v("grade5.js")}" defer></script><script src="{root}assets/search.js?v={v("search.js")}" defer></script><script src="{root}assets/install.js?v={v("install.js")}" defer></script>'
           f'<script src="{root}assets/design-system.js?v={v("design-system.js")}" defer></script>{extra}{analytics}'
           f'</head><body>{header(frm, active)}<main id="main" class="shell">{body}</main>{footer(frm, active)}</body></html>')
    out = out.replace('{ROOT}', root)
    dest = DIST / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)
    PAGES.append({'path': path, 'title': title, 'description': description, 'publish': publish, 'kind': kind, 'crumbs': [c[0] for c in crumbs]})

# ---------------------------------------------------------------- shared pieces

def ad(frm, placement, label='Responsive display ad', side=False):
    cls = 'advertising-break advertising-side advertising-left' if side else 'advertising-break'
    if PROD:
        # Same slot and fixed sizes as the Grade 8 site: a short banner in the page, a small box in the side rail.
        size = 'min-width:160px;max-width:300px;height:100px' if side else 'min-width:240px;max-width:728px'
        slot = SITE.get('adSlots', {}).get(placement) or SITE.get('adSlots', {}).get('default', '1651340209')
        inner = (f'<ins class="adsbygoogle polsky-display-ad" style="display:block;{size};width:100%;margin:auto" '
                 f'data-ad-client="{SITE["adsense_client"]}" data-ad-slot="{slot}" data-full-width-responsive="false"></ins>')
    else:
        inner = f'<div class="ad-preview"><span>Ad space preview</span><small>{e(label)}</small></div>'
    return f'<aside class="{cls}" data-ad-placement="{placement}" aria-label="Advertisements"><span class="ad-label">Advertisements</span>{inner}</aside>'

def unit_rail(frm, subj, current):
    L = lambda p: link(frm, p)
    rows = []
    for u in subj['units']:
        data = UNITS.get(u['id'])
        mark = f'<b class="unit-symbol mark-{u["mark"]}" aria-hidden="true">{e(u["symbol"])}</b>'
        if data:
            cur = ' aria-current="page"' if u['id'] == current else ''
            rows.append(f'<a href="{L(data["path"])}"{cur}>{mark}<span>{e(u["title"])}</span></a>')
        else:
            rows.append(f'<span class="rail-soon">{mark}<span>{e(u["title"])}<small>Coming soon</small></span></span>')
    return (f'<aside class="subject-rail shared-unit-rail"><div class="unit-rail-sticky"><a class="unit-back" href="{L(subj["path"])}">← {e(subj["title"])}</a>'
            f'<p class="eyebrow">{e(subj["eyebrow"])}</p><nav aria-label="{e(subj["title"])} units">{"".join(rows)}</nav>{ad(frm, "left-sidebar", "Display ad", side=True)}</div></aside>')

def section_nav(sections):
    return '<nav class="unit-section-nav" aria-label="Page sections">' + ''.join(f'<a href="#{i}">{e(t)}</a>' for i, t in sections) + '</nav>'

def glossary_tool(frm):
    top = frm.split('/')[0]
    return [(f'{top.title()} glossary', f'{top}/glossary.html')] if top in ('math', 'science') and not frm.endswith('glossary.html') else []

def companion(frm, sections, tools):
    L = lambda p: link(frm, p)
    return ('<aside class="unit-companion"><section class="reading-guide" aria-label="Reading navigation"><h2>On This Page</h2><nav aria-label="Reading sections">'
            + ''.join(f'<a href="#{i}">{e(t)}</a>' for i, t in sections) + '</nav></section>'
            '<section class="unit-tools"><h2>Unit Tools</h2><nav aria-label="Unit tools">'
            + ''.join(f'<a href="{L(p)}">{e(t)}</a>' for t, p in tools + glossary_tool(frm)) + '</nav></section></aside>')

def hero(frm, title, intro, crumbs, unit, actions=''):
    L = lambda p: link(frm, p)
    # The current page is the H1 right below, so the visible trail stops at its parent (the full trail stays in the JSON-LD).
    trail = '<span>›</span>'.join(f'<a href="{L(p)}">{e(n)}</a>' for n, p in crumbs[:-1])
    nav = '<nav class="breadcrumb" aria-label="Breadcrumb">' + trail + '</nav>' if trail else ''
    # The url() sits in a custom property that the stylesheet in assets/ uses, so the browser resolves it
    # against assets/, not the page. Write it relative to assets/ so it works at every page depth.
    art = f'--unit-art:url({relpath(unit["art"].lstrip("/"), "assets")});' if unit.get('art') else ''
    return (f'<header class="topic-heading immersive-heading" style="{art}--unit-accent:{unit.get("accent", "#2563c5")}">'
            f'{nav}<h1>{e(title)}</h1><p>{e(intro)}</p>{actions}</header>')

def hub_actions(frm, unit):
    """Hub hero buttons: one clear first step for students, one door for grown-ups."""
    L = lambda p: link(frm, p)
    first = unit['lessons'][0]
    return (f'<div class="hero-actions"><a class="primary hero-start" href="{L(first["path"])}">Start with lesson 1 <span aria-hidden="true">→</span></a>'
            f'<a class="hero-ghost" href="#helping">Helping at home or in class?</a>' + ('<a class="hero-ghost" href="#research">🔎 Research it</a>' if research.load(unit['id']) else '') + '</div>')

def lesson_steps(frm, unit, i, title_key='title'):
    """Where am I? A row of numbered dots, one per lesson, with the current one marked. Sits above the previous/next buttons."""
    L = lambda p: link(frm, p)
    # "Meet ..." character pages are extras, not numbered lessons.
    core = [(k, l) for k, l in enumerate(unit['lessons']) if not l['path'].rsplit('/', 1)[-1].startswith('meet-')]
    n = len(core)
    dots = ''.join(f'<a href="{L(l["path"])}" data-lesson-path="{e(l["path"])}"{" aria-current=\"page\"" if k == i else ""} aria-label="Lesson {j + 1}: {e(l.get(title_key) or l["title"])}" title="{e(l.get(title_key) or l["title"])}">{j + 1}</a>'
                   for j, (k, l) in enumerate(core))
    pos = next((j + 1 for j, (k, l) in enumerate(core) if k == i), None)
    lead = f'Lesson {pos} of {n} in' if pos else 'A character page in'
    return (f'<nav class="lesson-steps" aria-label="Lessons in {e(unit["title"])}"><p>{lead} <a href="{L(unit["path"])}">{e(unit["title"])}</a></p>'
            f'<div class="step-dots">{dots}</div></nav>')

def lesson_picker(frm, unit, current_path):
    L = lambda p: link(frm, p)
    opts = f'<option value="{L(unit["path"])}"{" selected" if current_path == unit["path"] else ""}>Unit overview</option>'
    opts += ''.join(f'<option value="{L(l["path"])}"{" selected" if l["path"] == current_path else ""}>{e(l["title"])}</option>' for l in unit['lessons'])
    return f'<label class="mobile-topic-picker">Jump to a lesson<select data-lesson-picker>{opts}</select></label>'

TYPE_LABEL = {'video': 'Video', 'interactive': 'Interactive activity', 'game': 'Game', 'explanation': 'Step-by-step explanation',
              'reference': 'Illustrated reference', 'printable': 'Printable', 'practice': 'Practice'}

def inline_links(frm, items, n):
    """Activities marked "idea": N sit under Learn It idea N as small link chips instead of in the bottom grid."""
    mine = [a for a in items if a.get('idea') == n]
    if not mine:
        return ''
    icon = {'video': '\u25b6', 'interactive': '\u25c9', 'printable': '\u2193'}
    chips = ''.join(
        f'<a class="idea-link type-{a["type"]}" href="{e(a["url"] if a["url"].startswith("http") else link(frm, a["url"]))}" target="_blank" rel="noopener" title="{e(a["desc"])}">'
        f'<span aria-hidden="true">{icon.get(a["type"], chr(0x2197))}</span><b>{e(a["title"])}</b><small>{e(a["provider"])}</small></a>' for a in mine)
    return f'<div class="idea-links"><span>Go deeper</span>{chips}</div>'

ACT_GROUPS = [
    ('play', 'Play and try', 'Games, interactives and practice you can start right now.', ('interactive', 'game', 'practice', 'activity')),
    ('read', 'Read, watch and explore', 'Trusted places to dig deeper into the big ideas.', ('video', 'explanation', 'reference', 'website', 'image')),
    ('print', 'Print and write', 'Printables, projects and questions for paper or a screen.', ('printable',)),
]
ACT_ICON = {'video': '▶', 'interactive': '✦', 'game': '★', 'explanation': '✎', 'reference': '📖', 'printable': '🖨', 'practice': '✔', 'website': '🌐', 'activity': '✦', 'image': '🖼'}

def _activity_card(frm, a, featured=False):
    url = a['url']
    external = url.startswith('http')
    href = url if external else link(frm, url)
    is_pdf = url.lower().endswith('.pdf')
    opens = 'Opens another website' if external else ('Opens a PDF' if is_pdf else 'Opens on this site')
    if not PROD and url.startswith('/ewExternalFiles'):
        opens += ' (on the live site once published; not in this preview)'
    t = a['type']
    return (f'<a class="activity-card act-{t}{" is-featured" if featured else ""}" href="{e(href)}" target="_blank" rel="noopener">'
            f'<span class="act-icon" aria-hidden="true">{ACT_ICON.get(t, "✦")}</span>'
            f'<span class="act-body"><span class="activity-type type-{t}">{e(TYPE_LABEL.get(t, t))}</span>'
            f'<strong>{e(a["title"])}</strong><span class="activity-desc">{e(a["desc"])}</span>'
            f'<small>{e(a["provider"])} · {opens} <span aria-hidden="true">↗</span></small></span></a>')

def activities_section(frm, items, heading='Activities & extra help', sid='activities'):
    seen, uniq = set(), []
    for a in items:
        if a.get('idea'):
            continue
        k = (a['url'], a['title'])
        if k in seen:
            continue
        seen.add(k)
        uniq.append(a)
    placed, blocks = set(), []
    for gid, gtitle, glead, types in ACT_GROUPS:
        grp = [a for a in uniq if a['type'] in types]
        placed.update(id(a) for a in grp)
        if not grp:
            continue
        shown, more = grp[:6], grp[6:]
        cards = ''.join(_activity_card(frm, a, featured=(i == 0 and len(grp) > 3)) for i, a in enumerate(shown))
        extra = ''
        if more:
            extra = (f'<details class="act-more"><summary>Show {len(more)} more</summary><div class="activity-grid">'
                     + ''.join(_activity_card(frm, a) for a in more) + '</div></details>')
        blocks.append(f'<div class="act-group act-group-{gid}"><div class="act-head"><h3>{e(gtitle)} <span class="act-count">{len(grp)}</span></h3><p>{e(glead)}</p></div>'
                      f'<div class="activity-grid">{cards}</div>{extra}</div>')
    rest = [a for a in uniq if id(a) not in placed]
    if rest:
        blocks.append('<div class="act-group"><div class="act-head"><h3>More to explore</h3></div><div class="activity-grid">'
                      + ''.join(_activity_card(frm, a) for a in rest) + '</div></div>')
    return (f'<section id="{sid}" class="topic-section activities-section"><div class="section-kicker">Keep going</div><h2>{e(heading)}</h2>'
            '<p>Pick one that fits how you like to learn. Each card says what it is and where it opens.</p>'
            f'{"".join(blocks)}</section>')

def video_section(v, sid='video', kicker='Watch and think'):
    note = f'<p class="video-note"><strong>Heads up:</strong> {e(v["note"])}</p>' if v.get('note') else ''
    return (f'<section id="{sid}" class="topic-section video-section"><div class="section-kicker">{e(kicker)}</div><h2>{e(v["title"])}</h2>'
            f'<p class="video-notice"><strong>While you watch:</strong> {e(v["notice"])}</p>{note}{extras.video_extras(v)}'
            f'<div class="video-frame" data-youtube="{e(v["id"])}" data-title="{e(v["title"])}">'
            f'<button class="video-play" type="button" aria-label="Play video: {e(v["title"])}">'
            f'<img src="https://i.ytimg.com/vi/{e(v["id"])}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="video-play-icon" aria-hidden="true">▶</span><span class="video-play-title">{e(v["title"])}</span></button></div>'
            f'<p class="video-credit">Video: {e(v["channel"])} on YouTube · about {v["minutes"]} minute{"" if v["minutes"] == 1 else "s"} · '
            f'<a href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>{extras.video_after(v)}</section>')

def quiz_section(questions, sid, kicker, heading, intro):
    data = json.dumps(questions, ensure_ascii=False)
    return (f'<section id="{sid}" class="topic-section quiz-section" data-quiz><div class="section-kicker">{e(kicker)}</div><h2>{e(heading)}</h2><p>{e(intro)}</p>'
            '<div class="quiz-card"><div class="quiz-top"><span class="quiz-count"></span><span class="quiz-score" aria-live="polite"></span></div>'
            '<h3 class="quiz-question"></h3><div class="quiz-choices" role="group"></div>'
            '<div class="quiz-feedback" role="status" aria-live="polite"></div>'
            '<div class="quiz-actions"><button class="primary quiz-next" type="button" hidden>Next question →</button><button class="text-button quiz-restart" type="button" hidden>Start again</button></div></div>'
            f'<script type="application/json" class="quiz-data">{data}</script>'
            '<noscript><ol class="quiz-static">' + ''.join(f'<li>{e(q["q"])} <em>Answer: {e(q["choices"][q["answer"]])}.</em> {e(q["explain"])}</li>' for q in questions) + '</ol></noscript>'
            '</section>')

def region_map(frm, highlight=None, interactive=True):
    """Inline SVG map of Canada's physical regions (Natural Earth data, simplified borders)."""
    names = {'cordillera': 'Cordillera', 'plains': 'Interior Plains', 'shield': 'Canadian Shield', 'arctic': 'Arctic',
             'greatlakes': 'Great Lakes–St. Lawrence Lowlands', 'atlantic': 'Atlantic'}
    paths = {l['region']: l['path'] for l in UNITS['regions-of-canada']['lessons']}
    d = REGIONS_MAP
    shapes = []
    for r, pd in d['regions'].items():
        cls = 'region-shape region-' + r + (' is-highlight' if r == highlight else '') + (' is-dim' if highlight and r != highlight else '')
        if interactive:
            shapes.append(f'<a href="{link(frm, paths[r])}" class="region-link" data-region="{r}" aria-label="{e(names[r])}"><path class="{cls}" d="{pd}" fill-rule="evenodd"/></a>')
        else:
            shapes.append(f'<path class="{cls}" d="{pd}" fill-rule="evenodd"/>')
    labels = ''.join(
        f'<text class="region-label{" is-highlight" if r == highlight else ""}" x="{x}" y="{y}" text-anchor="middle">{e(names[r].replace("Great Lakes–St. Lawrence Lowlands", "Great Lakes–St. Lawrence"))}</text>'
        for r, (x, y) in d['label_points'].items() if not highlight or r == highlight or interactive)
    return (f'<figure class="region-map"><svg viewBox="0 0 {d["width"]} {d["height"]}" role="img" aria-labelledby="map-title">'
            '<title id="map-title">Map of Canada\'s six physical regions</title>'
            f'{"".join(shapes)}<path class="province-lines" d="{d["borders"]}"/>{labels}</svg>'
            '<figcaption>Simplified map. Region borders are approximate and vary a little between maps. Map data: Natural Earth.</figcaption></figure>')

def region_explorer(frm, unit):
    """The hub's centrepiece: a large map you tap to see a region's snapshot, with a link into its lesson."""
    L = lambda p: link(frm, p)
    chips = ''.join(f'<a class="rx-chip region-{l["region"]}" href="{L(l["path"])}" data-region="{l["region"]}"><i aria-hidden="true"></i>{e(l["nav_title"])}</a>'
                    for l in unit['lessons'])
    cards = ''
    for n, l in enumerate(unit['lessons']):
        facts = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in l['facts'])
        cards += (f'<article class="rx-card region-{l["region"]}" data-card="{l["region"]}"{"" if n == 0 else " hidden"}>'
                  f'<span class="rx-kicker">Region {n + 1} of {len(unit["lessons"])}</span><h3>{e(l["title"])}</h3><p class="rx-tagline">{e(l["tagline"])}</p>'
                  f'<dl class="rx-facts">{facts}</dl><a class="rx-open" href="{L(l["path"])}">Open the {e(l["nav_title"])} lesson <span aria-hidden="true">→</span></a></article>')
    return (f'<section id="regions" class="rx" data-region-explorer><div class="rx-head"><div class="section-kicker">Lessons: start exploring</div>'
            f'<h2>Six regions, one huge country</h2><p>A physical region is an area where the land, climate and plants are alike. Tap a region on the map, or pick one below.</p></div>'
            f'<div class="rx-stage"><div class="rx-map">{region_map(frm)}</div>'
            f'<div class="rx-panel" aria-live="polite">{cards}</div></div>'
            f'<nav class="rx-chips" aria-label="The six regions" data-progress-list>{chips}</nav>{region_cards(frm, unit)}</section>')

# ---------------------------------------------------------------- page types

def region_cards(frm, unit):
    if not all(l.get('card') for l in unit['lessons']):
        return ''
    cards = ''.join(f'<a class="lesson-card" href="{link(frm, l["path"])}"><span class="lesson-card-art"><img src="{link(frm, l["card"])}" alt="" loading="lazy" width="760" height="340"></span>'
                    f'<span class="lesson-card-body"><b>Region {n + 1}</b><strong>{e(l["title"])}</strong><small>{e(l.get("builds") or l["tagline"])}</small></span></a>' for n, l in enumerate(unit['lessons']))
    return f'<div class="lesson-card-grid rx-cards">{cards}</div>'

def idea_big(x):
    b = x.get('big')
    return f'<div class="idea-big"><strong>{e(b[0])}</strong><span>{e(b[1])}</span></div>' if b else ''


def region_visit(frm, l):
    """Explore: step into a drawn scene of the region and tap things to learn about them (site/interactives/region-place)."""
    if not l.get('place'):
        return ''
    import unit_pages
    x = {'type': 'interactive', 'name': 'region-place', 'query': 'r=' + l['place']['scene'], 'height': 620,
         'title': l['place']['title'], 'description': l['place']['description']}
    return (f'<section id="explore" class="topic-section"><div class="section-kicker">Explore</div><h2>{e(l["place"]["heading"])}</h2>'
            f'<p>{e(l["place"]["lead"])}</p>{unit_pages.explore_block(sys.modules[__name__], frm, x)}</section>')

def region_lab(frm, l):
    """A second, hands-on Explore: one slider lab per region (site/interactives/region-lab)."""
    if not l.get('lab'):
        return ''
    import unit_pages
    x = dict(l['lab'], type='interactive', height=560)
    return (f'<section id="lab" class="topic-section"><div class="section-kicker">Try it</div><h2>{e(x["heading"])}</h2>'
            f'<p>{e(x["lead"])}</p>{unit_pages.explore_block(sys.modules[__name__], frm, x)}</section>')

def region_look_closer(l):
    """'Look closer' mystery (clue by clue) and 'Spot the mistake' for a region lesson."""
    import unit_pages
    out = ''
    if l.get('examples'):
        out += ('<section id="examples" class="topic-section example-section"><div class="section-kicker">Think like a detective</div><h2>Look closer</h2>'
                f'<p>Reveal one clue at a time. Guess what comes next before you tap.</p>{unit_pages.worked(l["examples"], e, True)}</section>')
    if l.get('misconception'):
        m = l['misconception']
        out += (f'<aside class="misconception"><div class="section-kicker">Spot the mistake</div><h2>{e(m["claim"])}</h2>'
                f'<details><summary>Why doesn’t that work?</summary><p>{e(m["why"])}</p></details></aside>')
    return out

def region_write(unit, l):
    wp = l.get('write_prompt')
    if not wp:
        return ''
    wid = f'{unit["id"]}-{l["slug"]}-write'
    return (f'<section id="write" class="topic-section"><div class="section-kicker">In your own words</div><h2>{e(wp["q"])}</h2>'
            f'<div class="write-q"><textarea id="{wid}" class="write-box" data-save="answer:{wid}" rows="4" placeholder="Type your answer in full sentences…" aria-label="{e(wp["q"])}"></textarea>'
            '<span class="write-saved" aria-live="polite"></span>'
            f'<details class="strong-answer"><summary>Compare with a strong answer</summary><p><b>A strong answer mentions:</b> {e(wp["strong"])}</p></details></div></section>')

def build_region_lesson(unit, i, l):
    subj = subject_of(unit['subject'])
    frm = l['path']
    L = lambda p: link(frm, p)
    crumbs = [(subj['title'], subj['path']), (unit['title'], unit['path']), (l['nav_title'], l['path'])]
    facts = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in l['facts'])
    import region_visuals
    def vis(n, x):
        v = x.get('visual') or region_visuals.for_idea(l['slug'], n, link(frm, l['card']), f'A drawn picture of the {l["nav_title"]} region. It shows typical things, not one real place.')
        return f'<div class="idea-visual">{v}</div>' if v else ''
    ideas = ''.join(f'<article class="idea"{extras.say_attr(x)}><span>{n + 1:02d}</span><div><h3>{e(x["title"])}</h3><p>{e(x["body"])}</p>{idea_big(x)}{vis(n, x)}</div></article>' for n, x in enumerate(l['learn']))
    glance = (f'<div class="snapshot-map">{region_map(frm, l["region"], interactive=False)}</div>'
              f'<dl class="fact-list glance-facts" aria-label="{e(l["title"])} at a glance">{facts}</dl>')
    prev_l = unit['lessons'][i - 1] if i > 0 else None
    next_l = unit['lessons'][i + 1] if i + 1 < len(unit['lessons']) else None
    pager = '<nav class="lesson-pager" aria-label="Previous and next region">'
    pager += f'<a class="pager-prev" href="{L(prev_l["path"])}"><small>← Previous region</small><strong>{e(prev_l["nav_title"])}</strong></a>' if prev_l else f'<a class="pager-prev" href="{L(unit["path"])}"><small>← Back to</small><strong>All regions</strong></a>'
    pager += f'<a class="pager-next" href="{L(next_l["path"])}"><small>Next region →</small><strong>{e(next_l["nav_title"])}</strong></a>' if next_l else f'<a class="pager-next" href="{L(unit["path"])}"><small>Finished? →</small><strong>Mixed review</strong></a>'
    pager += '</nav>'
    blocks = [
        ('learn', 'learn', f'<section id="learn" class="topic-section"><div class="section-kicker">Learn it</div><h2>Get to know the {e(l["nav_title"])}.</h2>'
                           f'<div class="idea-list">{ideas}</div>{extras.photos(l)}{extras.vocab_list(l["vocab"])}{extras.dig_deeper(l)}</section>'),
        ('check', 'check', extras.quick_check(l)),
        ('video', 'video', video_section(l['video'])),
        ('video2', 'video2', video_section(l['video2'], 'video2', 'More to watch') if l.get('video2') else ''),
        ('stories', 'stories', extras.stories(l)), ('meet', 'meet', extras.meet(l, lambda p: link(frm, p))),
        ('ad_early', '', ad(frm, 'early')),
        ('visit', 'explore', region_visit(frm, l)), ('lab', 'lab', region_lab(frm, l)),
        ('map', 'map', f'<section id="map" class="topic-section"><div class="section-kicker">Explore the map</div><h2>Where is the {e(l["nav_title"])}?</h2>'
                       f'<p>{e(l["explore_prompt"])} Tap any region to visit it.</p>{region_map(frm, l["region"])}</section>'),
        ('examples', 'examples', region_look_closer(l)),
        ('practice', 'practice', quiz_section(l['check'], 'practice', 'Quick check', 'Did it click?', 'Choose an answer. You will see why it is right or what to rethink.')),
        ('fresh', 'fresh', assessment.retrieval_section(e, sys.modules[__name__], frm, unit, l)),
        ('connections', 'connections', f'<section id="connections" class="topic-section"><div class="section-kicker">Connections</div><h2>In the real world</h2>'
                                       f'<div class="context-callout"><strong>Did you know?</strong><p>{e(l["connections"]["real_world"])}</p></div>'
                                       f'<div class="context-callout think-callout"><strong>Think about it</strong><p>{e(l["connections"]["think"])}</p></div></section>'),
        ('write', 'write', region_write(unit, l)),
        ('challenge', 'challenge', extras.challenge(l)), ('ad_break', '', ad(frm, 'reading-break')),
        ('research', '', research.bar(sys.modules[__name__], frm, unit['id'], l['slug'])),
        ('activities', 'activities', activities_section(frm, l['activities'])),
        ('grownups', '', extras.grownups(l)),
    ]
    _, secs = backbone.assemble(blocks + [('big_picture', 'big-picture', '<i></i>')], True)
    blocks.append(('big_picture', 'big-picture', extras.big_picture(l, secs, aside=glance)))
    page_html, secs = backbone.assemble(blocks, True)
    body = (f'<div class="unit-system unit-lesson" style="--unit-accent:{unit.get('accent', '#2563c5')}"><div class="reference-unit">{unit_rail(frm, subj, unit["id"])}<div class="reference-unit-main">'
            f'{lesson_picker(frm, unit, l["path"])}{hero(frm, l["title"], l["intro"], crumbs, unit)}{ad(frm, "under-hero")}'
            f'<div class="reference-columns"><div class="reference-content">{section_nav(secs)}{page_html}{lesson_steps(frm, unit, i, 'nav_title')}{pager}{extras.lexicon(unit)}</div>'
            f'{companion(frm, secs, [("All regions", unit["path"]), ("Regions map", unit["path"] + "#explore"), ("Mixed review", unit["path"] + "#review")])}'
            '</div></div></div></div>')
    page(frm, l.get('seo_title', l['title']), f'{l["intro"]} Grade 5 Social Studies lesson with a map, video and quiz.', body, active=unit['subject'],
         crumbs=[(c[0], c[1]) for c in crumbs], kind='LearningResource', teaches=l['teaches'], scripts=assessment.SCRIPTS, styles=assessment.STYLES)

def region_compare(unit, L):
    """Hub section: the six regions side by side, from Environment Canada 1991-2020 normals (one city each) plus each lesson's lead story."""
    import json as _json, pathlib
    d = _json.loads((pathlib.Path(__file__).resolve().parent.parent / 'review/data/ec-normals-1991-2020.json').read_text())['stations']
    city = {'cordillera': 'Vancouver', 'interior-plains': 'Regina', 'canadian-shield': 'Sudbury', 'great-lakes': 'Toronto', 'atlantic': 'Halifax', 'arctic': 'Iqaluit'}
    rows = []
    for l in unit['lessons']:
        c = city.get(l['slug'])
        if not c or c not in d:
            return ''
        st = d[c]
        rows.append((l, c, st['avg'][0], st['avg'][6], round(sum(st['pr']))))
    top = max(r[4] for r in rows)
    body = ''
    for l, c, jan, jul, pr in rows:
        story = (l.get('stories') or {}).get('items', [{}])[0]
        body += (f'<tr><th scope="row"><a href="{L(l["path"])}">{e(l["nav_title"])}</a><small>{e(c)}</small></th><td>{jan:+.0f} °C</td><td>{jul:+.0f} °C</td>'
                 f'<td><span class="cmp-bar" style="--w:{pr / top * 100:.0f}%"><i></i></span><b>{pr:,} mm</b></td>'
                 f'<td>{e(story.get("title", ""))}</td></tr>')
    return ('<section id="compare" class="topic-section compare-section"><div class="section-kicker">Compare</div><h2>Six regions, side by side</h2>'
            '<p>One city stands for each region. Look for patterns: which is wettest? Which has the biggest gap between January and July? Which is the driest?</p>'
            '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Region</th><th>January</th><th>July</th><th>Rain and snow in a year</th><th>A story to read</th></tr></thead>'
            f'<tbody>{body}</tbody></table></div>'
            '<p class="muted">Average daily temperatures and yearly precipitation (rain and snow melted into water), 1991 to 2020. Source: Environment and Climate Change Canada climate normals.</p></section>')

def build_regions_hub(unit):
    subj = subject_of(unit['subject'])
    frm = unit['path']
    L = lambda p: link(frm, p)
    crumbs = [(subj['title'], subj['path']), (unit['title'], unit['path'])]
    secs = [('regions', 'Lessons'), ('compare', 'Compare'), ('goals', 'Learning goals')] + ([('words', 'Word wall')] if extras.word_wall(unit, L) else []) + [('video', 'Video'), ('review', 'Mixed review'), ('checkpoint', 'Checkpoint'), ('challenge', 'Challenge'), ('activities', 'Activities & extra help'), ('helping', 'For grown-ups')]
    goals = ''.join(f'<li>{e(g)}</li>' for g in unit['goals'])
    ch = unit['challenge']
    body = (f'<div class="unit-system unit-hub" style="--unit-accent:{unit.get('accent', '#2563c5')}"><div class="reference-unit">{unit_rail(frm, subj, unit["id"])}<div class="reference-unit-main">'
            f'{lesson_picker(frm, unit, unit["path"])}{hero(frm, unit["title"], unit["intro"], crumbs, unit, hub_actions(frm, unit))}{ad(frm, "under-hero")}'
            f'<div class="reference-columns"><div class="reference-content">{section_nav(secs)}{extras.unit_big_picture(unit, L, journey=False)}{region_explorer(frm, unit)}{region_compare(unit, L)}'
            f'{extras.goals_box(unit["goals"], unit.get("curriculum_note", ""))}'
            f'{extras.word_wall(unit, L)}{video_section(unit["hub_video"], kicker="Video")}{ad(frm, "early")}'
            + quiz_section(unit['hub_review'], 'review', 'Mixed review', 'Can you tell the regions apart?', 'These questions mix all six regions. Use the map if you need it.')
            + assessment.hub_card(sys.modules[__name__], frm, unit)
            + f'<section id="challenge" class="topic-section challenge-section"><div class="section-kicker">Unit challenge</div><h2>{e(ch["title"])}</h2><p>{e(ch["text"])}</p>'
            f'<ol class="challenge-steps">{"".join(f"<li>{e(s)}</li>" for s in ch["steps"])}</ol></section>'
            f'{ad(frm, "reading-break")}{research.bar(sys.modules[__name__], frm, unit["id"])}{activities_section(frm, unit["activities"])}'
            f'<section id="helping" class="topic-section helping-section helping-slim"><div class="helping-head"><span class="section-kicker">For grown-ups</span><h2>Helping with this unit?</h2></div><div class="helping-cols">'
            f'<div><h3><span aria-hidden="true">\U0001F3E0</span> At home</h3><p>{e(unit["helping"]["parents"])}</p></div><div><h3><span aria-hidden="true">\U0001F3EB</span> In class</h3><p>{e(unit["helping"]["teachers"])}</p></div></div></section>'
            f'{extras.lexicon(unit)}</div>{companion(frm, secs, [(subj["title"] + " home", subj["path"]), ("Regions map", "#regions"), ("Mixed review", "#review")])}'
            '</div></div></div></div>')
    page(frm, unit.get('seo_title', unit['title']), unit['description'], body, active=unit['subject'], crumbs=crumbs, kind='CollectionPage',
         scripts=assessment.SCRIPTS, styles=assessment.STYLES)

UNIT_HOOKS = {
 'place-value': 'Big numbers and tiny decimals', 'whole-number-operations': 'Add, multiply and divide with confidence',
 'patterns-and-algebra': 'Find the rule, balance the equation', 'fractions': 'Parts, wholes and everything between',
 'decimal-operations': 'Money math and beyond', 'geometry-measurement': 'Shapes, area and volume',
 'data-probability': 'Graphs, chance and surprises',
 'matter': 'Solids, liquids, gases and particles', 'flight-floating': 'Why planes fly and boats float',
 'energy-resources': 'Where our power comes from', 'weather-climate': 'Clouds, storms and climate',
 'sun-moon-sky': 'Seasons, moon phases and eclipses', 'body-systems': 'How your body and plants work',
 'wetland-ecosystems': 'Life in the marsh', 'coding-design': 'Code it, test it, fix it',
 'investigations': 'Ask questions and run fair tests',
 'hatchet': 'Survive the wilderness with Brian', 'wonder': 'Meet Auggie and his classmates',
 'tuck-everlasting': 'Would you live forever?', 'story-writing': 'Plan and write a great story',
 'grammar': 'Sentences, spelling and punctuation', 'poetry': 'Rhythm, rhyme and imagery',
 'reading-responses': 'Talk and write about books', 'inform-persuade-present': 'Research it, write it, share it',
 'word-study': 'Where words come from', 'grammar-toolbox': 'Quick fixes for tricky grammar',
 'ancient-civilizations': 'Pyramids, empires and early cities', 'informed-citizenship': 'Facts, news and having a say',
 'regions-of-canada': 'Six regions, one country', 'stories-of-canada': 'Close calls and big moments in our history',
}
# Resource tiles under a subject's unit grid: (icon, label, tooltip/one-liner, url). Only links checked in a real browser.
SUBJECT_RESOURCES = {
 'math': ('Helpful for every math unit', [
   ('assets/logos/khan.svg', 'Khan Academy', 'Practice by topic', 'https://www.khanacademy.org/math/cc-fifth-grade-math'),
   ('assets/logos/math-playground.png', 'Math Playground', 'Free math games', 'https://www.mathplayground.com/'),
   ('assets/logos/polypad.png', 'Polypad', 'Virtual manipulatives', 'https://polypad.amplify.com/'),
   ('assets/logos/desmos.svg', 'Desmos', 'Graph anything', 'https://www.desmos.com/calculator'),
   ('assets/logos/math-glossary.png', 'Math glossary', 'Every math word, explained', 'math/glossary.html')]),
 'science': ('Helpful for every science unit', [
   ('assets/logos/phet.png', 'PhET', 'Free science simulations', 'https://phet.colorado.edu/en/simulations/browse'),
   ('assets/logos/nasa-space-place.png', 'NASA Space Place', 'Space and Earth science for kids', 'https://spaceplace.nasa.gov/'),
   ('assets/logos/natgeo-kids.png', 'National Geographic Kids', 'Animal and nature videos and facts', 'https://kids.nationalgeographic.com/'),
   ('assets/logos/science-glossary.png', 'Science glossary', 'Every science word, explained', 'science/glossary.html')]),
 'social': ('Helpful for every social studies unit', [
   ('assets/logos/canadas-history.png', "Canada's History", 'Stories, videos and lessons', 'https://www.canadashistory.ca/education'),
   ('assets/logos/historica.png', 'Historica Canada', 'Learning tools and Heritage-style stories', 'https://education.historicacanada.ca/'),
   ('assets/logos/ducksters.png', 'Ducksters History', 'Ancient history for kids', 'https://www.ducksters.com/history/')]),
 'la': ('Helpful for every language arts unit', [
   ('assets/logos/storyline-online.png', 'Storyline Online', 'Famous people read picture books aloud', 'https://storylineonline.net/'),
   ('assets/logos/readwritethink.png', 'ReadWriteThink', 'Reading and writing tools and lessons', 'https://www.readwritethink.org/')]),
}

def resource_row(frm, subj):
    r = SUBJECT_RESOURCES.get(subj['id'])
    if not r:
        return ''
    tiles = ''
    for art, name, tip, url in r[1]:
        ext = url.startswith('http')
        href = url if ext else link(frm, url)
        attrs = ' target="_blank" rel="noopener"' if ext else ''
        if art and art.startswith(('assets/', 'http')):
            src = art if art.startswith('http') else link(frm, art)
            face = f'<img src="{src}" alt="{e(name)}" loading="lazy">'
        elif art:
            face = f'<span class="res-icon">{icon(art)}<b>{e(name)}</b></span>'
        else:
            face = f'<span class="res-name">{e(name)}</span>'
        tiles += f'<a class="res-tile" href="{href}"{attrs} title="{e(name)}: {e(tip)}" aria-label="{e(name)}: {e(tip)}">{face}</a>'
    return f'<section class="res-row" aria-label="{e(r[0])}"><h2>{e(r[0])}</h2><div class="res-tiles">{tiles}</div></section>'

def unit_card(frm, u, subj):
    """A picture card for one unit: used on the home page, subject pages and the audience pages."""
    L = lambda p: link(frm, p)
    data = UNITS[u['id']]
    n = len(data.get('lessons', []))
    art = f'<span class="unit-card-art"><img src="{L(data["art"])}" alt="" loading="lazy" width="640" height="360"></span>' if data.get('art') else ''
    return (f'<a class="unit-card" href="{L(data["path"])}" style="--accent:{data.get("accent", "#2563c5")}">{art}'
            f'<span class="unit-card-body"><small><span class="uc-subj">{e(subj["title"])} · </span>{n} lessons</small><strong>{e(u["title"])}</strong>'
            f'<span class="unit-card-hook">{e(UNIT_HOOKS.get(u["id"], ""))}</span><span class="unit-card-desc">{e(data["description"])}</span><em>Open the unit <span aria-hidden="true">→</span></em></span></a>')

def soon_list(subj):
    soon = [u for u in subj['units'] if u['id'] not in UNITS]
    if not soon:
        return ''
    return ('<section class="topic-section soon-section"><div class="section-kicker">On the way</div><h2>Coming soon</h2>'
            '<ul class="soon-list">' + ''.join(f'<li><b class="unit-symbol mark-{u["mark"]}" aria-hidden="true">{e(u["symbol"])}</b>{e(u["title"])}</li>' for u in soon) + '</ul>'
            '<p class="muted">These units are still being rebuilt. The older pages stay on the website until they are ready.</p></section>')

def hero_art(frm, unit_ids):
    """A fan of three unit pictures for landing-page banners (decorative)."""
    imgs = [link(frm, UNITS[u]['art']) for u in unit_ids if u in UNITS and UNITS[u].get('art')][:3]
    if len(imgs) < 2:
        return ''
    return '<div class="hero-art" aria-hidden="true">' + ''.join(f'<img src="{i}" alt="" loading="eager" width="640" height="360">' for i in imgs) + '</div>'

def build_subject(subj):
    frm = subj['path']
    L = lambda p: link(frm, p)
    publish = subj.get('publish', True)
    ready = [u for u in subj['units'] if u['id'] in UNITS]
    total = sum(len(UNITS[u['id']].get('lessons', [])) for u in ready)
    if subj.get('collections'):
        groups = ''
        for ci, c in enumerate(subj['collections']):
            cards = ''.join(unit_card(frm, u, subj) for u in ready if u.get('collection') == ci)
            if cards:
                groups += f'<section class="topic-section"><div class="section-kicker">{e(c["text"])}</div><h2>{e(c["title"])}</h2><div class="unit-card-grid" data-n="{cards.count('class=\"unit-card\"')}">{cards}</div></section>'
        groups += f'<section class="topic-section">{resource_row(frm, subj)}</section>'
    elif ready:
        groups = f'<section class="topic-section"><h2>Pick a unit</h2><div class="unit-card-grid subject-units" data-n="{len(ready)}" data-cols="{4 if len(ready) <= 8 else 5}" data-tcols="{next(c for c in (3, 4, 2, 5) if len(ready) % c != 1)}">{"".join(unit_card(frm, u, subj) for u in ready)}</div>{resource_row(frm, subj)}</section>'
    else:
        groups = '<section class="topic-section"><h2>Coming soon</h2><p>This subject is being rebuilt. The current pages are still on the live website.</p></section>'
    stats = f'<p class="hero-stats"><b>{len(ready)}</b> {"unit" if len(ready) == 1 else "units"} · <b>{total}</b> lessons</p>' if ready else ''
    help_link = f'<a class="hero-ghost" href="{L("grown-ups.html")}#{subj["id"]}">Helping at home or in class? <span aria-hidden="true">→</span></a>'
    gloss_link = f'<a class="hero-ghost" href="{L(subj["id"] + "/glossary.html")}">📖 {e(subj["title"])} glossary</a>' if subj['id'] in ('math', 'science') else ''
    art = hero_art(frm, [u['id'] for u in ready])
    body = (f'<div class="subject-landing"><header class="subject-hero{" has-art" if art else ""}"><div class="hero-text"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="{L("index.html")}">Home</a></nav>'
            f'<p class="eyebrow">{e(subj["eyebrow"])}</p><h1>{e(subj["title"])}</h1><p>{e(subj["intro"])}</p>{stats}'
            f'<div class="hero-actions"><button class="primary hero-search" data-open-search>{icon("search")} Search {e(subj["title"])}</button>{help_link}{gloss_link if not SUBJECT_RESOURCES.get(subj["id"]) else ""}</div></div>{art}</header>'
            f'{ad(frm, "subject-top")}{groups}{soon_list(subj)}{ad(frm, "subject")}</div>')
    page(frm, subj['title'], subj['description'], body, active=subj['id'], crumbs=[(subj['title'], subj['path'])], publish=publish, kind='CollectionPage')

def home_data():
    """Stories, wow facts and real photos gathered from every unit, for the home page."""
    stories, facts, photos = [], [], []
    for sj in SITE['subjects']:
        for u in sj['units']:
            d = UNITS.get(u['id'])
            if not d:
                continue
            for l in d.get('lessons', []):
                ts = l.get('true_story')
                if ts and l.get('card') and ts.get('title') and ts.get('dek'):
                    stories.append({'t': ts['title'], 'd': ts['dek'], 's': sj['title'], 'sid': sj['id'], 'u': u['title'], 'img': l['card'], 'href': l['path'] + '#true-story', 'lesson': l['title']})
                wf = l.get('wow_facts')
                for it in (wf or {}).get('items', []):
                    if isinstance(it, (list, tuple)) and len(it) == 2 and len(it[0]) <= 14 and len(it[1]) <= 120 and any(c.isdigit() for c in it[0]) and not it[0].endswith('-'):
                        facts.append({'k': it[0], 'v': it[1], 's': sj['title'], 'sid': sj['id'], 'href': l['path'], 'lesson': l['title']})
                for ph in l.get('photos', []) or []:
                    photos.append({**ph, 's': sj['title'], 'sid': sj['id'], 'href': l['path'], 'lesson': l['title']})
    return stories, facts, photos

LABS = [('moon-phases-lab', 'Moon phases', 'Science', 'Spin the Moon around Earth and see why it changes shape.', 'sun-moon-sky'),
        ('particle-lab', 'Particle lab', 'Science', 'Heat it, cool it, squeeze it. Watch the particles move.', 'matter'),
        ('place-value-studio', 'Place value studio', 'Math', 'Build giant numbers from ones, tens and hundreds.', 'place-value'),
        ('chance-lab', 'Chance lab', 'Math', 'Flip, spin and roll. How lucky can you get?', 'data-probability')]

def build_home():
    import games
    frm = 'index.html'
    L = lambda p: link(frm, p)
    h = SITE['home']
    stories, facts, photos = home_data()
    nlessons = sum(len(d.get('lessons', [])) for d in UNITS.values())
    nvideos = sum(1 for d in UNITS.values() for l in d.get('lessons', []) if l.get('video'))
    def tile(s):
        ready = [u for u in s['units'] if u['id'] in UNITS]
        n = sum(len(UNITS[u['id']].get('lessons', [])) for u in ready)
        us = sorted(ready, key=lambda u: u['id'] not in FEATURED)   # featured units lead
        ims = []
        for u in us:   # one scene per unit: the first lesson's picture card
            cards = [l['card'] for l in UNITS[u['id']].get('lessons', []) if l.get('card')]
            if cards:
                ims.append(cards[0])
        shots = ''.join(f'<img src="{L(i)}" alt="" loading="lazy" width="480" height="220">' for i in ims[:3])
        names = ' · '.join(e(u['title']) for u in ready[:3])
        return (f'<a class="home-subject home-subject-pic subj-{s["id"]}" href="{L(s["path"])}"><span class="hs-pics n{min(len(ims),3)}" aria-hidden="true">{shots}</span>'
                f'<span class="hs-body">{icon(s["icon"])}<strong>{e(s["title"])}</strong><small>{names} and more</small>'
                f'<em>{len(ready)} {"unit" if len(ready) == 1 else "units"} · {n} lessons <span aria-hidden="true">→</span></em></span></a>')
    tiles = ''.join(tile(s) for s in SITE['subjects'] if any(u['id'] in UNITS for u in s['units']))
    feats = ''.join(unit_card(frm, u, s) for s in SITE['subjects'] for u in s['units'] if u['id'] in UNITS and u['id'] in FEATURED)
    paths = [('Students', 'I am learning', 'Start here: how a lesson works, and where to begin.', 'start-here.html', 'student'),
             ('Parents', 'I am helping at home', 'What each unit covers, and a question to ask at the dinner table.', 'grown-ups.html#parents', 'parent'),
             ('Teachers', 'I am teaching a class', 'Lessons you can project, review questions and ideas for class.', 'grown-ups.html#teachers', 'teacher')]
    audience = ''.join(f'<a class="audience-card aud-{k}" href="{L(href)}"><span class="aud-tag">{who}</span><strong>{e(t)}</strong><small>{e(d)}</small><em aria-hidden="true">→</em></a>' for who, t, d, href, k in paths)
    # one story per subject first, so the shelf and the daily story mix subjects
    by = {}
    for st in stories:
        by.setdefault(st['sid'], []).append(st)
    shelf, i = [], 0
    while len(shelf) < 8 and any(by.values()):
        for sid in list(by):
            if by[sid] and len(shelf) < 8:
                shelf.append(by[sid].pop(len(by[sid]) // 2 if i % 2 else 0))
        i += 1
    first = next((st for st in stories if st['sid'] == 'social'), stories[0] if stories else None)
    def story_card(st, big=False):
        return (f'<a class="story-card subj-{st["sid"]}{" big" if big else ""}" href="{L(st["href"])}"><span class="sc-img"><img src="{L(st["img"])}" alt="" loading="{"eager" if big else "lazy"}" width="480" height="220"></span>'
                f'<span class="sc-body"><small>True story · {e(st["s"])}</small><strong>{e(st["t"])}</strong><span>{e(st["d"])}</span><em>Read the story <span aria-hidden="true">→</span></em></span></a>')
    shelf_html = ''.join(story_card(st) for st in shelf)
    fact_cards = ''.join(f'<a class="fact-card subj-{f["sid"]}" href="{L(f["href"])}"><b>{e(f["k"])}</b><span>{e(f["v"])}</span><small>{e(f["lesson"])}</small></a>' for f in facts[:4])
    lab_tabs = ''.join(f'<button type="button" class="lab-tab{" on" if i == 0 else ""}" data-lab="{L("interactives/" + n + "/index.html")}" data-title="{e(t)}" data-text="{e(tx)}" data-unit="{L(UNITS[un]["path"])}" aria-pressed="{"true" if i == 0 else "false"}">{e(t)}<small>{sj}</small></button>'
                       for i, (n, t, sj, tx, un) in enumerate(LABS))
    lab0 = LABS[0]
    # six photos, one per unit, taking turns across subjects so the shelf mixes Math, Social, Science and Language Arts
    byj, seen_units = {}, set()
    for ph in photos:
        uk = ph['href'].rsplit('/', 1)[0]
        if uk in seen_units:
            continue
        seen_units.add(uk)
        byj.setdefault(ph['sid'], []).append(ph)
    picked = []
    while len(picked) < 6 and any(byj.values()):
        for sid in list(byj):
            if byj[sid] and len(picked) < 6:
                picked.append(byj[sid].pop(len(byj[sid]) // 3))
    ph_html = ''
    for ph in picked:
        ph_html += (f'<figure class="photo-tile"><a href="{L(ph["href"])}"><img src="{e(ph["src"])}" alt="{e(ph["alt"])}" loading="lazy" width="{ph["w"]}" height="{ph["h"]}" style="object-position:{e(ph.get("pos", "50% 50%"))}">'
                    f'<figcaption><b>{e(ph["lesson"])}</b><span>{e(ph["caption"])}</span></figcaption></a><small>Photo: {e(ph["credit"])} · {e(ph["license"])}</small></figure>')
    data = json.dumps({'stories': [{**st, 'img': L(st['img']), 'href': L(st['href'])} for st in stories],
                       'facts': [{**f, 'href': L(f['href'])} for f in facts]}, ensure_ascii=False).replace('</', '<\\/')
    punits = ''.join(f'<a class="hp-unit" href="{L(UNITS[u["id"]]["path"])}" style="--accent:{UNITS[u["id"]].get("accent", "#2563c5")}"><img src="{L(UNITS[u["id"]]["art"])}" alt="" loading="lazy" width="72" height="72"><span><strong>{e(u["title"])}</strong><small>{e(sj["title"])} · {len(UNITS[u["id"]].get("lessons", []))} lessons</small></span></a>'
                     for sj in SITE['subjects'] for u in sj['units'] if u['id'] in UNITS and u['id'] in FEATURED and UNITS[u['id']].get('art'))
    plabs = ''.join(f'<li><a href="{L("interactives/" + n + "/index.html")}"><img src="{L(UNITS[un]["art"])}" alt="" loading="lazy" width="56" height="42"><span><strong>{e(t)}</strong><small>{sj} · {e(tx)}</small></span></a></li>' for n, t, sj, tx, un in LABS)
    pstories = ''.join(f'<li><a class="subj-{st["sid"]}" href="{L(st["href"])}"><img src="{L(st["img"])}" alt="" loading="lazy" width="64" height="48"><span><strong>{e(st["t"])}</strong><small>{e(st["s"])} · {e(st["d"])}</small></span></a></li>' for st in shelf[:4])
    hero_story = story_card(first, True) if first else ''
    body = (f'<div class="home-landing"><header class="home-hero2"><div class="hh-text"><p class="eyebrow">Grade 5 · Mr. Polsky</p><h1>{e(h["headline"])}</h1>'
            f'<p>True stories, videos and hands-on labs for Math, Social Studies, Science and Language Arts. Free, with no sign-in.</p>'
            f'<button class="home-search-bar" data-open-search type="button" aria-label="Search lessons and units">{icon("search")}<span>Search lessons, videos and games…<i class="try"> try “regions” or “decimals”</i></span></button>'
            f'</div>'
            f'<div class="hh-story" aria-live="polite"><div class="hh-story-head"><span>Story of the day</span><button type="button" class="hh-shuffle" aria-label="Show another true story">Another story ↻</button></div><div id="hh-story-slot">{hero_story}</div></div></header>'
            f'{ad(frm, "home")}'
            f'<section class="continue-card" data-continue hidden aria-live="polite"></section>'
            f'<section class="topic-section"><div class="section-kicker">Four subjects</div><h2>What do you want to explore?</h2><div class="home-subjects">{tiles}</div></section>'
            f'{games.home_strip(L, asset_version)}'
            f'<section class="hp-sec"><h2>Popular units</h2><div class="hp-units">{punits}</div></section>'
            f'<div class="hp-two"><section class="hp-sec"><h2>Try a lab</h2><ul class="hp-list">{plabs}</ul></section>'
            f'<section class="hp-sec"><h2>Near-misses, mysteries and big ideas</h2><ul class="hp-list" id="hp-stories">{pstories}</ul></section></div>'
            f'<section class="hp-sec"><h2>Who is this for?</h2><nav class="hp-who" aria-label="Pages for students, parents and teachers">'
            f'<a href="{L("start-here.html")}"><strong>Students</strong><small>How a lesson works and where to begin</small></a>'
            f'<a href="{L("grown-ups.html#parents")}"><strong>Parents</strong><small>What each unit covers, and a dinner-table question</small></a>'
            f'<a href="{L("research/index.html")}"><strong>Teachers</strong><small>Research tools, printables and class ideas</small></a></nav></section>'
            f'<script type="application/json" id="home-data">{data}</script></div>')
    page(frm, h['title'], h['description'], body, active='home', publish=h.get('publish', True), scripts=('home.js',), styles=('games.css',))

FEATURED = {'regions-of-canada', 'ancient-civilizations', 'place-value', 'weather-climate', 'hatchet', 'sun-moon-sky'}

def build_student_start():
    frm = 'start-here.html'
    L = lambda p: link(frm, p)
    flow = [('Learn It', 'Short ideas with pictures. Press Listen to hear any idea read out loud.'), ('Video', 'A short video with a job to do while you watch.'),
            ('Explore', 'Touch it, drag it, change it. See how it works.'), ('Examples', 'See the thinking, one step at a time.'),
            ('Guided practice', 'Try it with hints beside you.'), ('Practice', 'Questions that explain every mistake.'),
            ('Connections', 'Spot it in the real world.'), ('Activities & extra help', 'Games, printables and more help.')]
    steps = ''.join(f'<li><b>{i}</b><span><strong>{t}</strong>{d}</span></li>' for i, (t, d) in enumerate(flow, 1))
    subj = ''.join(f'<a class="home-subject subj-{s["id"]}" href="{L(s["path"])}">{icon(s["icon"])}<strong>{e(s["title"])}</strong><small>{e(s["intro"])}</small></a>'
                   for s in SITE['subjects'] if any(u['id'] in UNITS for u in s['units']))
    tools = [('🔊', 'Listen', 'Press the Listen button on a page to hear it read aloud.'), ('🔍', 'Search', 'Tap the magnifier, or press / on a keyboard, and type what you want to learn.'),
             ('🌙', 'Dark mode', 'The sun and moon button switches to an easier-on-the-eyes dark theme.'), ('✅', 'Your progress', 'Finish a practice set and the lesson gets a check mark. It is saved on this device only.'),
             ('📚', 'Word wall', 'Every unit has a word wall. Tap a word to hear it and see what it means.'), ('↩', 'Stuck?', 'Use the Previous lesson button, or the lessons list in the unit, to go back and try again.')]
    tl = ''.join(f'<li><span aria-hidden="true">{i}</span><div><strong>{t}</strong><p>{d}</p></div></li>' for i, t, d in tools)
    body = (f'<div class="subject-landing audience-page"><header class="subject-hero"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="{L("index.html")}">Home</a></nav>'
            '<p class="eyebrow">For students</p><h1>Start here</h1><p>Every lesson works the same way, so once you learn one you know them all. Pick a subject, pick a unit, and follow the steps.</p></header>'
            f'<section class="topic-section"><div class="section-kicker">Every lesson</div><h2>Eight steps in every lesson</h2><ol class="flow-steps">{steps}</ol>'
            '<p class="muted">Every lesson opens with <b>Start here</b>: the big picture and, in many lessons, a story. The quick check (“Did it click?”) sits right after the video. True stories, people, labs and maps live inside <b>Explore</b>. Social Studies and Language Arts call Examples “Look closer”. You can skip around. Use “On this page” (or the buttons at the top on a phone) to jump to any step.</p></section>'
            f'<section class="topic-section"><div class="section-kicker">Pick one</div><h2>Where do you want to go?</h2><div class="home-subjects">{subj}</div></section>'
            f'<section class="topic-section"><div class="section-kicker">Helpful buttons</div><h2>Things that make learning easier</h2><ul class="tool-list">{tl}</ul></section></div>')
    page(frm, 'Start here: how to use this site', 'A quick guide for students: how Grade 5 lessons work, where to begin and what the Listen, search and progress buttons do.', body, active='home', crumbs=[('Start here', frm)], publish=True)

def build_grownups():
    frm = 'grown-ups.html'
    L = lambda p: link(frm, p)
    groups = ''
    for s in SITE['subjects']:
        ready = [u for u in s['units'] if u['id'] in UNITS]
        if not ready:
            continue
        items = ''
        for u in ready:
            d = UNITS[u['id']]
            hp = d.get('helping', {})
            items += (f'<details class="helping-item"><summary><b class="unit-symbol mark-{u["mark"]}" aria-hidden="true">{e(u["symbol"])}</b><span><strong>{e(u["title"])}</strong>'
                      f'<small>{len(d.get("lessons", []))} lessons</small></span></summary><div class="helping-body">'
                      f'<p class="helping-what">{e(d["description"])}</p>'
                      f'<h4 class="aud-h-parent">At home</h4><p>{e(hp.get("parents", ""))}</p><h4 class="aud-h-teacher">In class</h4><p>{e(hp.get("teachers", ""))}</p>'
                      f'<a class="rx-open" href="{L(d["path"])}">Open the unit <span aria-hidden="true">→</span></a></div></details>')
        groups += f'<section class="topic-section" id="{s["id"]}"><div class="section-kicker">{e(s["eyebrow"])}</div><h2>{e(s["title"])}</h2><div class="helping-list">{items}</div></section>'
    body = (f'<div class="subject-landing audience-page"><header class="subject-hero"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="{L("index.html")}">Home</a></nav>'
            '<p class="eyebrow">For parents and teachers</p><h1>Helping a Grade 5 learner</h1><p>Everything here is free, with no accounts and no sign-ups. Find a unit below to see what it covers and how to help.</p>'
            '<p class="hero-jumps"><a href="#parents">Parents</a><a href="#teachers">Teachers</a><a href="#units">Unit by unit</a></p></header>'
            '<div class="two-col-tips"><section class="topic-section tips-card" id="parents"><div class="section-kicker">Parents</div><h2>Helping at home</h2><ul>'
            '<li><strong>Let them lead.</strong> Ask them to show you a lesson. Explaining it is the best practice.</li>'
            '<li><strong>Use the dinner-table questions.</strong> Each unit below has a question to talk about together.</li>'
            '<li><strong>Press Listen.</strong> Every idea can be read aloud, which helps readers who are still building confidence.</li>'
            '<li><strong>Mistakes are useful.</strong> Practice questions explain every wrong answer, so a miss is a clue, not a failure.</li>'
            '<li><strong>Short and often.</strong> One lesson, ten to twenty minutes, is plenty.</li></ul></section>'
            '<section class="topic-section tips-card" id="teachers"><div class="section-kicker">Teachers</div><h2>Using it in class</h2><ul>'
            '<li><strong>Project a lesson.</strong> Learn It, a video and an Explore interactive make a ready-to-go mini-lesson.</li>'
            f'<li><strong>Build a research project.</strong> Big questions, trusted sources, a notes organizer and a rubric are ready on the <a href="{L("research/index.html")}">research tools page</a>.</li>'
            '<li><strong>Use the Mixed review.</strong> Every unit ends with questions that mix all its lessons: a handy exit ticket.</li>'
            '<li><strong>Assign Practice.</strong> Students get instant feedback, and progress stays on their own device.</li>'
            '<li><strong>Word walls.</strong> Each unit has a word wall with audio for vocabulary routines.</li>'
            '<li><strong>Printables.</strong> Look for “Activities & extra help” at the bottom of each lesson.</li></ul></section></div>'
            f'<div id="units"></div>{groups}'
            '<section class="topic-section"><div class="section-kicker">About this site</div><h2>What to know</h2><p>The site is free to use, and no student accounts are needed. '
            'Answers and progress are saved only on the device being used and are never sent anywhere. The live site is paid for by a few small ads placed between sections.</p>'
            f'<p>Questions or ideas? <a href="mailto:{e(SITE["contact"])}">Email Mr. Polsky</a>.</p></section></div>')
    page(frm, 'For parents and teachers', 'How parents and teachers can use the free Grade 5 lessons, plus what every unit covers and how to help at home or in class.', body, active='home', crumbs=[('Parents and teachers', frm)], publish=True)

def glossary_terms(subject):
    """Math: hand-written kid-friendly terms. Science: every lesson's vocab list, merged by word. Each term carries its unit."""
    out = []
    if subject == 'math':
        G = json.loads((ROOT / 'content/math-glossary.json').read_text())
        for t in G['terms']:
            parts = (t.get('lesson') or '').split('/')
            uid = parts[1] if len(parts) > 2 else ''
            out.append(dict(t, unit=UNITS[uid]['title'] if uid in UNITS else 'More math words'))
        return out, G.get('pdfs', [])
    seen = {}
    for u in UNITS.values():
        if u.get('subject') != subject:
            continue
        for l in u['lessons']:
            for v in l.get('vocab') or []:
                k = v[0].strip().lower()
                if k in seen:
                    continue
                seen[k] = {'term': v[0].strip(), 'meaning': v[1], 'say': v[2] if len(v) > 2 else '', 'lesson': l['path'], 'unit': u['title'], 'example': ''}
    return sorted(seen.values(), key=lambda t: t['term'].lower()), []

def build_glossary(subject, name, eyebrow, placeholder, extra_note=''):
    terms, pdfs_data = glossary_terms(subject)
    if not terms:
        return
    terms.sort(key=lambda t: t['term'].lower())
    frm = f'{subject}/glossary.html'
    L = lambda p: link(frm, p)
    unit_order = [u['title'] for u in UNITS.values() if u.get('subject') == subject]
    units = [u for u in unit_order if any(t['unit'] == u for t in terms)] + sorted({t['unit'] for t in terms} - set(unit_order))
    chips = '<button type="button" class="gloss-chip" data-unit="" aria-pressed="true">All words</button>' + ''.join(
        f'<button type="button" class="gloss-chip" data-unit="{e(u)}" aria-pressed="false">{e(u)}</button>' for u in units)
    letters = sorted({t['term'][0].upper() for t in terms})
    jump = ''.join(f'<a href="#g-{c}">{c}</a>' for c in letters)
    groups = ''
    for c in letters:
        cards = ''
        for t in terms:
            if t['term'][0].upper() != c:
                continue
            say = f' <span class="gloss-say">say: {e(t["say"])}</span>' if t.get('say') else ''
            ex = f'<p class="gloss-ex"><b>Example:</b> {e(t["example"])}</p>' if t.get('example') else ''
            more = f'<a class="gloss-more" href="{e(L(t["lesson"]))}">See the lesson <span aria-hidden="true">→</span></a>' if t.get('lesson') else ''
            cards += (f'<div class="gloss-card" data-unit="{e(t["unit"])}" data-term="{e(t["term"].lower())} {e(t["meaning"].lower())}"><dt>{e(t["term"])}{say}</dt>'
                      f'<dd><p>{e(t["meaning"])}</p>{ex}<span class="gloss-unit">{e(t["unit"])}</span>{more}</dd></div>')
        groups += f'<section class="gloss-group" id="g-{c}" data-letter="{c}"><h2>{c}</h2><dl>{cards}</dl></section>'
    pdfs = ''.join(f'<li><a href="{e(p["url"])}" target="_blank" rel="noopener"><strong>{e(p["title"])}</strong><span>{e(p["range"])}</span></a></li>' for p in pdfs_data)
    pdf_sec = (f'<section class="topic-section"><div class="section-kicker">Want even more words?</div><h2>Mr. Polsky\u2019s Math Dictionary (PDF)</h2>'
               f'<p>The original printable dictionary has pictures and extra words. Open the part you need.</p><ul class="gloss-pdfs">{pdfs}</ul></section>') if pdfs else ''
    other = 'science' if subject == 'math' else 'math'
    art = hero_art(frm, [u['id'] for u in UNITS.values() if u.get('subject') == subject])
    body = (f'<div class="subject-landing glossary-page"><header class="subject-hero{" has-art" if art else ""}"><div class="hero-text"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="{L("index.html")}">Home</a><span>›</span><a href="{L(subject + ".html")}">{e(SUBJ_NAME[subject])}</a></nav>'
            f'<p class="eyebrow">{e(eyebrow)}</p><h1>{e(name)}</h1><p>{len(terms)} words explained in plain language. Type a word to find it, pick a unit, or tap a letter. {e(extra_note)}</p>'
            f'<label class="gloss-search"><span class="sr-only">Search the glossary</span><input type="search" id="gloss-q" placeholder="{e(placeholder)}" autocomplete="off"></label></div>{art}</header>'
            f'<div class="gloss-finder"><label class="gloss-select"><span>Show words from</span><select id="gloss-unit"><option value="">All words</option>{"".join(f'<option value="{e(u)}">{e(u)}</option>' for u in units)}</select></label><div class="gloss-chips" style="--cols:{next((c for c in (5, 4, 6, 3) if (len(units) + 1) % c == 0), 5)}" role="group" aria-label="Show words from">{chips}</div>'
            f'<p class="gloss-jump" aria-label="Jump to a letter">{jump}</p></div>'
            f'<p id="gloss-none" class="muted" hidden>No match yet. Try a shorter word or choose “All words”.</p>'
            f'<div id="gloss-list">{groups}</div>{pdf_sec}<p class="gloss-other"><a href="{L(other + "/glossary.html")}">Looking for {e(SUBJ_NAME[other].lower())} words? Open the {e(SUBJ_NAME[other])} Glossary →</a></p></div>'
            '<script>(function(){var q=document.getElementById("gloss-q"),n=document.getElementById("gloss-none"),sel=document.getElementById("gloss-unit"),u="";if(!q)return;'
            'function run(){var v=q.value.trim().toLowerCase(),any=false;document.querySelectorAll(".gloss-group").forEach(function(g){var s=0;'
            'g.querySelectorAll(".gloss-card").forEach(function(c){var m=(!v||c.dataset.term.indexOf(v)>-1)&&(!u||c.dataset.unit===u);c.hidden=!m;if(m)s++});g.hidden=!s;if(s)any=true});n.hidden=any}'
            'q.addEventListener("input",run);document.querySelectorAll(".gloss-chip").forEach(function(b){b.addEventListener("click",function(){u=b.dataset.unit;'
            'document.querySelectorAll(".gloss-chip").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});sel.value=u;run()})});'
            'sel.addEventListener("change",function(){u=sel.value;document.querySelectorAll(".gloss-chip").forEach(function(x){x.setAttribute("aria-pressed",x.dataset.unit===u?"true":"false")});run()})})();</script>')
    page(frm, name, f'Grade 5 {SUBJ_NAME[subject].lower()} words in plain language, grouped by unit. Search any word.', body, active=subject, crumbs=[(SUBJ_NAME[subject], subject + '.html'), (name, frm)], publish=True)

SUBJ_NAME = {'math': 'Math', 'science': 'Science'}

def build_math_glossary():
    build_glossary('math', 'Math Glossary', 'Grade 5 Math', 'Search: fraction, angle, remainder ...')
    build_glossary('science', 'Science Glossary', 'Grade 5 Science', 'Search: particle, habitat, force ...')

# ---------------------------------------------------------------- run

def build_404():
    body = ('<div class="landing"><section class="topic-section" style="max-width:640px;margin:3rem auto;text-align:center">'
            '<div class="section-kicker">Page not found</div><h1>We couldn\u2019t find that page</h1>'
            '<p>It may have moved when the site was rebuilt. Try the search at the top, or start from one of these:</p>'
            f'<p><a href="{link("404.html", "index.html")}">Grade 5 home</a> · <a href="{link("404.html", "social-studies.html")}">Social Studies</a> · '
            f'<a href="{link("404.html", "regionsofcanada/regions-index.html")}">Regions of Canada</a> · <a href="{link("404.html", "math.html")}">Math</a></p></section></div>')
    page('404.html', 'Page not found', 'This page could not be found on the Grade 5 site.', body, publish=True, kind='WebPage')
    f = DIST / '404.html'   # served at any depth, so its relative links must resolve from the site root
    # This page is served at any depth, so it needs a base. GoDaddy serves the site at the domain root; the GitHub Pages preview
    # serves it under /<repo>/, so the base is worked out in the browser before any stylesheet or link loads.
    bs = ('<script>document.write(\'<base href="\'+(location.hostname.slice(-9)==="github.io"?"/"+location.pathname.split("/")[1]+"/":"/")+\'">\')</script>'
          '<noscript><base href="/"></noscript>')
    t = f.read_text().replace('<head>', '<head>' + bs, 1)
    if '<meta name="robots"' not in t:
        t = t.replace('<head>', '<head><meta name="robots" content="noindex">', 1)
    f.write_text(t)
    PAGES[-1]['index'] = False

def build_offline_and_sw():
    """Offline fallback page and a small service worker (network first; only this page and its styles are cached)."""
    body = ('<div class="landing"><section class="topic-section" style="max-width:640px;margin:3rem auto;text-align:center">'
            '<div class="section-kicker">No connection</div><h1>You\u2019re offline</h1>'
            '<p>Grade 5 lessons need an internet connection. Reconnect, then try again.</p>'
            '<p><a href="index.html">Try the Grade 5 home page</a></p></section></div>')
    page('offline.html', 'You\u2019re offline', 'Reconnect to open Grade 5 lessons.', body, publish=True, kind='WebPage')
    f = DIST / 'offline.html'
    t = f.read_text()
    if '<meta name="robots"' not in t:
        t = t.replace('<head>', '<head><meta name="robots" content="noindex">', 1)
    f.write_text(t)
    PAGES[-1]['index'] = False
    import hashlib
    sheets = re.findall(r'<link rel="stylesheet" href="(assets/[^"?]+\.css)', t)
    pre = ['offline.html', 'assets/icons/icon-192.png'] + sheets
    ver = hashlib.sha256(''.join(f'{x}{(DIST / x).stat().st_size}' for x in pre if (DIST / x).exists()).encode()).hexdigest()[:8]
    (DIST / 'sw.js').write_text(
        '/* Network first for pages. Only the offline page, its styles and one icon are cached; no lessons, ads or analytics. */\n'
        f'const CACHE="g5-shell-{ver}",PRE={json.dumps(pre)};\n'
        "self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>Promise.all(PRE.map(u=>c.add(new Request(u,{cache:'reload'})).catch(()=>{})))));self.skipWaiting();});\n"
        "self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('g5-shell-')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});\n"
        "self.addEventListener('fetch',e=>{const r=e.request;if(new URL(r.url).origin!==self.location.origin)return;\n"
        " if(r.mode==='navigate'){e.respondWith(fetch(r).catch(()=>caches.match('offline.html',{ignoreSearch:true})));return;}\n"
        " if(r.destination==='style'||r.destination==='font'||r.destination==='image'){e.respondWith(fetch(r).catch(()=>caches.match(r,{ignoreSearch:true})));}});\n")

def write_support_files():
    pub = [p for p in PAGES if p['publish']]
    urls = ''.join(f'<url><loc>{BASE}{"" if p["path"] == "index.html" else p["path"]}</loc><lastmod>{TODAY}</lastmod></url>' for p in pub if p.get('index', True))
    (DIST / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (DIST / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n' if PROD else 'User-agent: *\nDisallow: /\n')
    # Search index: each lesson and unit knows its subject, unit, kind and vocabulary so results can be grouped and found by word-wall terms.
    meta = {}
    for sj in SITE['subjects']:
        meta[sj['path']] = {'subject': sj['title'], 'kind': 'Subject'}
        for u in sj['units']:
            d = UNITS.get(u['id'])
            if not d:
                continue
            terms = lambda l: ' '.join(v[0] for v in l.get('vocab', []) if isinstance(v, (list, tuple)))
            meta[d['path']] = {'subject': sj['title'], 'unit': u['title'], 'kind': 'Unit',
                               'terms': ' '.join(terms(l) for l in d['lessons'])[:600]}
            for l in d['lessons']:
                meta[l['path']] = {'subject': sj['title'], 'unit': u['title'], 'kind': 'Lesson', 'terms': terms(l)}
    import search_index
    n = search_index.write(DIST, PAGES, meta)
    print(f'Search index: {n} entries')
    (DIST / 'manifest.webmanifest').write_text(json.dumps({
        'id': './', 'lang': 'en-CA', 'scope': './', 'categories': ['education', 'kids'],
        'description': 'Free Grade 5 lessons, videos, games and practice for Math, Social Studies, Science and Language Arts.',
        'shortcuts': [{'name': s['title'], 'url': s['path']} for s in SITE['subjects'] if s['units']],
        'name': 'Mr. Polsky Grade 5', 'short_name': 'Grade 5', 'start_url': './', 'display': 'standalone',
        'background_color': '#f4f7fb', 'theme_color': '#102640',
        'icons': [{'src': f'assets/icons/icon-{s}.png?v=3', 'sizes': f'{s}x{s}', 'type': 'image/png'} for s in (192, 512)]
                 + [{'src': 'assets/icons/icon-maskable-512.png?v=3', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}, indent=1))
    (DIST / 'ads.txt').write_text('google.com, pub-1733322131653865, DIRECT, f08c47fec0942fa0\n')
    # Everything that may go to GoDaddy: every built file except review-only pages and this manifest.
    # (The search index and all interactives must ship too; they are not pages in PAGES.)
    review_only = {p['path'] for p in PAGES if not p['publish']}
    files = sorted(str(f.relative_to(DIST)) for f in DIST.rglob('*') if f.is_file()
                   and str(f.relative_to(DIST)) not in review_only and f.name != 'publish-manifest.json')
    (DIST / 'publish-manifest.json').write_text(json.dumps(files, indent=1))

def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / 'site', DIST)
    (DIST / 'assets/art').mkdir(exist_ok=True)
    import art
    art.write_all(DIST / 'assets/art', REGIONS_MAP)
    build_home()
    build_student_start()
    build_grownups()
    build_math_glossary()
    import about_page
    about_page.build(sys.modules[__name__])
    import legal_pages
    legal_pages.build(sys.modules[__name__])
    import games
    games.build(sys.modules[__name__])
    for subj in SITE['subjects']:
        build_subject(subj)
    reg = UNITS['regions-of-canada']
    build_regions_hub(reg)
    for i, l in enumerate(reg['lessons']):
        build_region_lesson(reg, i, l)
    import unit_pages
    unit_pages.build(sys.modules[__name__])
    assessment.build(sys.modules[__name__])
    research.build(sys.modules[__name__])
    build_404()
    build_offline_and_sw()
    import hosting
    text, written, skipped = hosting.htaccess(ROOT, HOST, [p['path'] for p in PAGES if p['publish']])
    (DIST / '.htaccess').write_text(text)
    print(f'.htaccess: {written} old-URL redirects written, {skipped} waiting for their new page to go live')
    import pinterest
    pinterest.build(sys.modules[__name__])   # before write_support_files: that writes publish-manifest.json, which must list the feeds
    write_support_files()
    print(f'Built {len(PAGES)} pages ({sum(p["publish"] for p in PAGES)} for publishing); mode={"production" if PROD else "private review"}')

if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).parent))
    main()
