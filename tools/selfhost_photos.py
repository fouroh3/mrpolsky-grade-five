"""Download every hotlinked Wikimedia photo used by the built site into dist/assets/photos/ and point the pages at the copies.

Run after a production build, before publishing (it needs internet; the GitHub publish workflow does this):
    python3 scripts/build.py --production --launch
    python3 tools/selfhost_photos.py
Credits and the "Wikimedia Commons" licence links stay as they are. Adds the files to dist/publish-manifest.json.
Exits non-zero if any photo can't be downloaded, so a broken photo never ships.
Test without internet:  G5_FETCH_STUB=1 python3 tools/selfhost_photos.py   (writes 1-byte placeholders)
"""
import hashlib, json, os, re, sys, time, urllib.request
from pathlib import Path
from urllib.parse import unquote, urlparse

DIST = Path(__file__).resolve().parents[1] / 'dist'
OUT = DIST / 'assets/photos'
PAT = re.compile(r'https://upload\.wikimedia\.org/[^"\'\s<>]+')

def fetch(url):
    if os.environ.get('G5_FETCH_STUB'):
        return b'0'
    req = urllib.request.Request(url, headers={'User-Agent': 'Grade5SiteBuild/1.0 (self-hosting open-licensed photos; contact via site owner)'})
    for attempt in range(4):   # Wikimedia sometimes answers 429/5xx under load: wait and retry
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            time.sleep(0.15)   # be polite to Wikimedia
            return data
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))

def main():
    pages = [f for f in DIST.rglob('*.html')]
    urls = sorted({m.group(0) for f in pages for m in PAT.finditer(f.read_text(errors='ignore'))})
    OUT.mkdir(parents=True, exist_ok=True)
    mapping, bad = {}, []
    for u in urls:
        ext = Path(unquote(urlparse(u).path)).suffix.lower() or '.jpg'
        name = hashlib.sha1(u.encode()).hexdigest()[:12] + ext
        try:
            data = fetch(u)
            if len(data) < 1 and not os.environ.get('G5_FETCH_STUB'):
                raise ValueError('empty')
            (OUT / name).write_bytes(data)
            mapping[u] = name
        except Exception as ex:
            bad.append((u, str(ex)))
    for f in pages:
        t = f.read_text(errors='ignore')
        rel = os.path.relpath(OUT, f.parent).replace(os.sep, '/')
        n = PAT.sub(lambda m: f'{rel}/{mapping[m.group(0)]}' if m.group(0) in mapping else m.group(0), t)
        if n != t:
            f.write_text(n)
    man = DIST / 'publish-manifest.json'
    if man.exists():
        files = set(json.loads(man.read_text())) | {f'assets/photos/{n}' for n in mapping.values()}
        man.write_text(json.dumps(sorted(files), indent=1))
    print(f'self-hosted {len(mapping)} of {len(urls)} photos into assets/photos/')
    for u, e in bad:
        print('FAILED', u, e)
    sys.exit(1 if bad else 0)

main()
