"""Sets `photo` on each of the 20 new Meet-the-people entries from tools/meet/photos.json (Commons, licences checked on the file pages).
Run: python3 tools/meet/add_photos.py"""
import json, pathlib, glob
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = json.loads((ROOT / 'tools/meet/photos.json').read_text())
n = 0
for f in glob.glob(str(ROOT / 'content/units/*.json')):
    raw = open(f).read(); d = json.loads(raw); changed = False
    for l in d.get('lessons', []):
        for m in l.get('meet', []) or []:
            key = next((k for k in P if m['name'].startswith(k)), None)
            if key and m['name'] != 'Emily Murphy' and not m.get('photo'):
                m['photo'] = P[key]; changed = True; n += 1
    if changed:
        lines = raw.split('\n'); ind = len(lines[1]) - len(lines[1].lstrip())
        open(f, 'w').write(json.dumps(d, ensure_ascii='\\u' in raw, indent=ind) + ('\n' if raw.endswith('\n') else ''))
print('photos set', n)
