"""Sets 'why' on every meet character whose name starts with a key in why.py. Idempotent. Run: python3 tools/meet/add_why.py"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from why import WHY
ROOT = HERE.parents[1]
n = 0
for f in sorted((ROOT / 'content/units').glob('*.json')):
    raw = f.read_text(); d = json.loads(raw); changed = False
    for l in d.get('lessons', []):
        for p in l.get('meet', []):
            key = next((k for k in WHY if p['name'].startswith(k)), None)
            if not key: continue
            v = WHY[key]; head, text = v if isinstance(v, tuple) else (None, v)
            new = {'text': text, **({'title': head} if head else {})}
            if p.get('why') != new: p['why'] = new; changed = True; n += 1
    if changed:
        lines = raw.split('\n'); ind = len(lines[1]) - len(lines[1].lstrip()); asc = '\\u' in raw
        f.write_text(json.dumps(d, ensure_ascii=asc, indent=ind) + ('\n' if raw.endswith('\n') else ''))
print('why set on', n)
