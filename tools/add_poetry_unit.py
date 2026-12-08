"""Write content/units/poetry.json, register it in site.json, draw art. Safe to re-run."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from poetry_unit import UNIT, LESSONS
import make_poetry_art  # noqa: draws the art on import
root = os.path.join(os.path.dirname(__file__), '..', 'content')
u = dict(UNIT); lessons = []
for i, l in enumerate(LESSONS, 1):
    l = dict(l); l['path'] = f"la/poetry/{l['slug']}.html"; l['card'] = f'assets/units/poetry/lesson-{i}.svg'; lessons.append(l)
u['lessons'] = lessons
open(os.path.join(root, 'units', 'poetry.json'), 'w', encoding='utf-8').write(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
p = os.path.join(root, 'site.json'); raw = open(p, encoding='utf-8').read(); ind = 2 if raw.startswith('{\n  "') else 1
d = json.loads(raw)
la = [s for s in d['subjects'] if s['id'] == 'la'][0]
if not any(x['id'] == 'poetry' for x in la['units']):
    la['units'].append({"id": "poetry", "title": "Poetry", "symbol": "♪", "mark": "pink", "status": "building"})
open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
print('poetry unit:', len(lessons), 'lessons')
