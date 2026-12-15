"""Pre-publish gate for the production build. Exits non-zero if anything that must not go live is found.

    python3 scripts/build.py --production --launch && python3 tools/selfhost_photos.py && python3 tools/prepublish_check.py

Checks (all against dist/, the exact files that would be uploaded):
  - every file in publish-manifest.json exists; no review-only page (noindex) is in the manifest
  - published pages have no noindex, a canonical on gradefive.mrpolsky.com, analytics (G-479K2VMMQ0) and AdSense tags
  - no review-mode marker or ad placeholder text
  - none of the private/"gone" files are present, linked or redirected
  - no photo still hotlinked from upload.wikimedia.org (self-hosted), and the old-file link check passes
  - every internal link and image src in published pages resolves to a file (or an old server file)
  - robots.txt allows crawling and names the sitemap; ads.txt and .htaccess are present
"""
import csv, json, re, subprocess, sys
from pathlib import Path
from urllib.parse import unquote, urldefrag, urljoin

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
errs, warns = [], []

def err(m): errs.append(m)

def main():
    man = json.loads((DIST / 'publish-manifest.json').read_text())
    site = json.loads((ROOT / 'content/site.json').read_text())
    old = {unquote(r['old_url']) for r in csv.DictReader(open(ROOT / 'content/old-site/inventory.csv')) if r['action'] in ('keep-file', 'review')}
    gone = [unquote(g) for g in json.loads((ROOT / 'content/redirects.json').read_text())['gone']]
    for f in man:
        if not (DIST / f).exists():
            err(f'in manifest but missing: {f}')
    pages = [f for f in man if f.endswith('.html')]
    for f in pages:
        t = (DIST / f).read_text(errors='ignore')
        interactive = f.startswith(('interactives/', 'worlds/'))   # framed tools and full-screen worlds: noindex by design, reached from lessons
        if not interactive:
            if re.search(r'name="robots"[^>]*noindex', t) and f not in ('404.html', 'offline.html'):
                err(f'noindex on a published page: {f}')
            if site['analytics_id'] not in t:
                err(f'no analytics tag: {f}')
            if 'pagead2.googlesyndication' not in t and 'advertising.js' not in t:
                err(f'no AdSense loader: {f}')
            if f not in ('404.html', 'offline.html') and f'<link rel="canonical" href="https://{site["host"]}/' not in t:
                err(f'canonical missing or wrong host: {f}')
        if not interactive:
            for m in re.finditer(r'(?:og:image|twitter:image|pin:media)" content="https://' + re.escape(site['host']) + r'/([^"]+)"', t):
                if not (DIST / m.group(1)).exists():
                    err(f'share image missing ({m.group(1)}): {f}')
            if f not in ('404.html', 'offline.html') and 'og:image:width' not in t:
                warns.append(f'no page share card (run scripts/social_cards.py), using the logo instead: {f}')
        if 'g5-mode" content="review' in t or 'Ad space preview' in t:
            err(f'review-mode marker or ad placeholder: {f}')
        if 'upload.wikimedia.org' in t:
            err(f'photo still hotlinked (run tools/selfhost_photos.py): {f}')
        if not interactive:
            markup = re.sub(r'<script\b[^>]*>.*?</script>', '', t, flags=re.S)   # links built by scripts are not static links
            for m in re.finditer(r'(?:href|src)="([^"#]+)(?:#[^"]*)?"', markup):
                u = m.group(1).replace('&amp;', '&')
                if re.match(r'(https?:|mailto:|tel:|data:|javascript:|//)', u) or u.startswith('{'):
                    continue
                target = unquote(urldefrag(urljoin('http://x/' + f, u.split('?')[0]))[0])[len('http://x/'):]
                if target == '' or target.endswith('/'):
                    target += 'index.html'
                if not (DIST / target).exists() and target not in old and not (DIST / target / 'index.html').exists():
                    err(f'broken internal link in {f}: {u}')
    for g in gone:
        if (DIST / g).exists():
            err(f'private file present in dist: {g}')
    ht = (DIST / '.htaccess').read_text()
    for g in gone:
        if re.search(r'RewriteRule [^\n]*\s/[^\n]*' + re.escape(g.split('/')[-1].replace('%20', ' ')), ht):
            err(f'private file mentioned as a redirect target: {g}')
    rb = (DIST / 'robots.txt').read_text()
    if 'Disallow: /' in rb.replace('Disallow: /\n\n', '') and 'Allow: /' not in rb:
        err('robots.txt blocks crawling')
    if 'Sitemap:' not in rb:
        err('robots.txt has no sitemap')
    sm = (DIST / 'sitemap.xml').read_text()
    for loc in re.findall(r'<loc>https://' + re.escape(site['host']) + r'/([^<]*)</loc>', sm):
        if not (DIST / (loc or 'index.html')).exists():
            err(f'sitemap lists a page that is not built: {loc}')
    wm = json.loads((DIST / 'manifest.webmanifest').read_text())
    for ic in wm['icons']:
        if not (DIST / ic['src'].split('?')[0]).exists():
            err(f'web app icon missing: {ic["src"]}')
    for need in ('ads.txt', '.htaccess', 'sitemap.xml'):
        if need not in man:
            err(f'{need} not in manifest')
    r = subprocess.run([sys.executable, str(ROOT / 'tools/old_site/check_file_links.py')], capture_output=True, text=True)
    if r.returncode:
        err('old-file link check failed:\n' + r.stdout[-600:])
    print(f'{len(man)} files, {len(pages)} html files checked')
    for w in warns[:20]:
        print('WARN', w)
    if len(warns) > 20:
        print(f'... and {len(warns) - 20} more warnings')
    for e in errs[:60]:
        print('FAIL', e)
    if len(errs) > 60:
        print(f'... and {len(errs) - 60} more')
    print('NOT READY TO PUBLISH' if errs else 'READY: all pre-publish checks passed')
    sys.exit(1 if errs else 0)

main()
