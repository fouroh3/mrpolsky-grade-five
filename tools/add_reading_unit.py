"""Write content/units/reading-responses.json and register it. Safe to re-run."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from reading_unit import UNIT, LESSONS
import make_reading_art  # noqa
root = os.path.join(os.path.dirname(__file__), '..', 'content')
u = dict(UNIT); ls = []
for i, l in enumerate(LESSONS, 1):
    l = dict(l); l['path'] = f"la/reading-responses/{l['slug']}.html"; l['card'] = f'assets/units/reading-responses/lesson-{i}.svg'; ls.append(l)
u['lessons'] = ls
open(os.path.join(root, 'units', 'reading-responses.json'), 'w', encoding='utf-8').write(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
p = os.path.join(root, 'site.json'); raw = open(p, encoding='utf-8').read(); ind = 2 if raw.startswith('{\n  "') else 1
d = json.loads(raw); la = [s for s in d['subjects'] if s['id'] == 'la'][0]
if not any(x['id'] == 'reading-responses' for x in la['units']):
    la['units'].append({"id": "reading-responses", "title": "Reading Responses and Book Clubs", "symbol": "★", "mark": "blue", "status": "building"})
open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
print('reading unit:', len(ls), 'lessons')
