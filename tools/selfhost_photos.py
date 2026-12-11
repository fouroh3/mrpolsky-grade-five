"""Download every hotlinked Wikimedia photo used by the built site into dist/assets/photos/ and point the pages at the copies.

Run after a production build, before publishing (it needs internet; the GitHub publish workflow does this):
    python3 scripts/build.py --production --launch
    python3 tools/selfhost_photos.py
Credits and the "Wikimedia Commons" licence links stay as they are. Adds the files to dist/publish-manifest.json.
Exits non-zero if any photo can't be downloaded, so a broken photo never ships.
Test without internet:  G5_FETCH_STUB=1 python3 tools/selfhost_photos.py   (writes 1-byte placeholders)
"""
import hashlib, html, json, os, re, sys, time, urllib.request
from pathlib import Path
from urllib.parse import unquote, urlparse

DIST = Path(__file__).resolve().parents[1] / 'dist'
OUT = DIST / 'assets/photos'
CACHE = DIST.parent / 'content/photos'   # committed to the repo: a photo's file name is a hash of its URL, so a stored file is always the right one
PAT = re.compile(r'https://upload\.wikimedia\.org/[^"\'\s<>]+')

def fetch(url):
    if os.environ.get('G5_FETCH_STUB'):
        return b'0'
    req = urllib.request.Request(url, headers={'User-Agent': 'Grade5SiteBuild/1.0 (https://github.com/fouroh3/mrpolsky-grade-five; self-hosting open-licensed Commons photos)'})
    for attempt in range(6):   # Wikimedia answers 429/5xx under load: honour Retry-After, then retry
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except Exception as ex:
            if attempt == 5:
                raise
            wait = 5 * (attempt + 1)
            ra = getattr(getattr(ex, 'headers', None), 'get', lambda k: None)('Retry-After')
            if ra and str(ra).isdigit():
                wait = min(int(ra), 60)
            time.sleep(wait)

def get_one(u):
    ext = Path(unquote(urlparse(u).path)).suffix.lower() or '.jpg'
    name = hashlib.sha1(u.encode()).hexdigest()[:12] + ext
    cached = CACHE / name
    if cached.exists() and cached.stat().st_size > 0:
        (OUT / name).write_bytes(cached.read_bytes())
        return name
    data = fetch(html.unescape(u))   # pages hold &#x27; etc.: ask Wikimedia for the real URL
    if len(data) < 1:
        raise ValueError('empty')
    if not os.environ.get('G5_FETCH_STUB'):
        CACHE.mkdir(exist_ok=True)
        cached.write_bytes(data)
    (OUT / name).write_bytes(data)
    return name

def main():
    pages = [f for f in DIST.rglob('*.html')]
    urls = sorted({m.group(0) for f in pages for m in PAT.finditer(f.read_text(errors='ignore'))})
    OUT.mkdir(parents=True, exist_ok=True)
    mapping, bad = {}, []
    from concurrent.futures import ThreadPoolExecutor, as_completed
    done = 0
    with ThreadPoolExecutor(max_workers=1 if os.environ.get('G5_FETCH_STUB') else 2) as ex:
        futs = {ex.submit(get_one, u): u for u in urls}
        for fu in as_completed(futs):
            u = futs[fu]
            done += 1
            try:
                mapping[u] = fu.result()
            except Exception as e:
                bad.append((u, str(e)))
            if done % 10 == 0 or done == len(urls):
                print(f'{done}/{len(urls)} photos ({len(bad)} failed)', flush=True)
    if bad and not os.environ.get('G5_FETCH_STUB'):   # slow second pass for anything Wikimedia throttled
        time.sleep(45)
        again, bad = bad, []
        for u, _ in again:
            try:
                mapping[u] = get_one(u)
            except Exception as e:
                bad.append((u, str(e)))
            time.sleep(2)
        print(f'second pass: {len(again) - len(bad)} recovered, {len(bad)} still failing', flush=True)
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
