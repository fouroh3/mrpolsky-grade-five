"""Check every old-site file (ewExternalFiles/...) that the built pages link to.

Offline (default): each linked file must be a known file on the old server (a keep-file row in
content/old-site/inventory.csv) and must never be a `gone` (private) file.
Live:  python3 tools/old_site/check_file_links.py --live https://gradefive.mrpolsky.com/
sends a HEAD request for each linked file and lists any that don't answer 200. Run it after publishing.

Needs a built site:  python3 scripts/build.py && python3 tools/old_site/check_file_links.py
"""
import csv, json, re, sys, urllib.request
from pathlib import Path
from urllib.parse import unquote, quote, urljoin

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / 'dist'

def main():
    rows = list(csv.DictReader(open(ROOT / 'content/old-site/inventory.csv')))
    known = {unquote(r['old_url']) for r in rows if r['action'] in ('keep-file', 'review')}
    gone = {unquote(g) for g in json.load(open(ROOT / 'content/redirects.json'))['gone']}
    linked = {}
    for f in DIST.rglob('*.html'):
        page = str(f.relative_to(DIST))
        for m in re.finditer(r'href="([^"#?]*ewExternalFiles/[^"#?]+)"', f.read_text(errors='ignore')):
            href = m.group(1).replace('&amp;', '&')
            if re.match(r'(https?:)?//', href):   # other sites (e.g. the Grade 6 site) are checked by their owners
                continue
            full = urljoin('http://x/' + page, href)[len('http://x/'):]
            linked.setdefault(unquote(full), set()).add(page)
    bad = False
    for path, pages in sorted(linked.items()):
        if path in gone:
            print('PRIVATE FILE LINKED:', path, sorted(pages)[:2]); bad = True
        elif path not in known:
            print('not in inventory (may not exist on the server):', path, sorted(pages)[:2]); bad = True
    print(f'{len(linked)} distinct files linked from {DIST.name}/')
    if '--live' in sys.argv:
        base = sys.argv[sys.argv.index('--live') + 1].rstrip('/') + '/'
        for path in sorted(linked):
            try:
                req = urllib.request.Request(base + quote(path, safe='/&'), method='HEAD')
                code = urllib.request.urlopen(req, timeout=20).status
            except Exception as ex:
                code = getattr(ex, 'code', str(ex))
            if code != 200:
                print('LIVE', code, path); bad = True
    print('PROBLEMS FOUND' if bad else 'all linked files OK')
    sys.exit(1 if bad else 0)

main()
