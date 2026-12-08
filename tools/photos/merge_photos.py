"""Merge verified Wikimedia Commons photos into lesson `photos` (shown as "See the real thing" after Learn It).

Usage:  python3 tools/photos/merge_photos.py path/to/batch.json [--dry]

batch.json = {"<unit-id>": {"<lesson-file-name-without-.html>": [ {src, w, h, alt, caption, notice?, credit, license, page, pos?}, ... ]}}

Rules enforced here (the build then renders them with extras.photos):
- licence must be Public domain / CC0 / CC BY / CC BY-SA (no NC, no ND, no "fair use"); credit and page required
- src must be an upload.wikimedia.org URL, 480 to 1280 px wide; w/h are the real size of that URL
- at most 2 photos per lesson; the same Commons page is never reused anywhere on the site
- re-running a batch replaces that lesson's photos from the same batch file, never touches other lessons
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OK_LIC = re.compile(r'^(public domain|pd[- ]|cc0|cc[- ]by(?![- ]n)(?:[- ]sa)?(?:[- ]\d\.\d)?(?: .*)?$)', re.I)
REQ = ('src', 'w', 'h', 'alt', 'caption', 'credit', 'license', 'page')

def key(l):
    """Lesson key = its file name without .html (e.g. 'read-and-write-big-numbers')."""
    return Path(l['path']).stem

def check(p, where):
    errs = [f'{where}: missing {k}' for k in REQ if not p.get(k)]
    if errs:
        return errs
    out = []
    lic = p['license'].strip()
    if re.search(r'\b(nc|nd)\b', lic, re.I) or not OK_LIC.match(lic):
        out.append(f'{where}: licence not allowed: {lic}')
    if not p['src'].startswith('https://upload.wikimedia.org/'):
        out.append(f'{where}: src must be upload.wikimedia.org')
    if not p['page'].startswith('https://commons.wikimedia.org/wiki/File:'):
        out.append(f'{where}: page must be a Commons File: page')
    if not (480 <= int(p['w']) <= 1280):
        out.append(f'{where}: width {p["w"]} outside 480-1280 (use a 960px thumbnail URL)')
    if len(p['caption']) > 160 or len(p['alt']) > 200:
        out.append(f'{where}: caption/alt too long')
    return out

def main():
    batch = json.load(open(sys.argv[1]))
    dry = '--dry' in sys.argv
    used = {}
    for f in (ROOT / 'content/units').glob('*.json'):
        d = json.load(open(f))
        for l in d['lessons']:
            for ph in l.get('photos', []) or []:
                used[ph['page']] = (f.stem, key(l))
            ph = (l.get('true_story') or {}).get('photo')
            if ph and ph.get('page'):
                used[ph['page']] = (f.stem, key(l))
    errs, changed = [], 0
    for unit, lessons in batch.items():
        f = ROOT / 'content/units' / f'{unit}.json'
        raw = f.read_text()
        d = json.loads(raw)
        by = {key(l): l for l in d['lessons']}
        for slug, photos in lessons.items():
            if slug not in by:
                errs.append(f'{unit}/{slug}: no such lesson'); continue
            if len(photos) > 2:
                errs.append(f'{unit}/{slug}: more than 2 photos'); continue
            mine = {p['page'] for p in by[slug].get('photos', []) or []}
            for i, p in enumerate(photos):
                errs += check(p, f'{unit}/{slug}[{i}]')
                if p.get('page') in used and used[p['page']] != (unit, slug) and p['page'] not in mine:
                    errs.append(f'{unit}/{slug}[{i}]: photo already used at {used[p["page"]]}')
            by[slug]['photos'] = photos
            changed += 1
        if not errs and not dry:
            ind = 1 if raw.startswith('{\n "') else 2
            ea = bool(re.search(r'\\u[0-9a-f]{4}', raw))
            f.write_text(json.dumps(d, indent=ind, ensure_ascii=ea) + ('\n' if raw.endswith('\n') else ''))
    if errs:
        print('\n'.join(errs)); sys.exit(1)
    print(f'{"checked" if dry else "merged"} {changed} lessons')

main()
