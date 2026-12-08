"""Write content/units/word-study.json and register it in site.json. Safe to re-run."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from word_unit import UNIT, LESSONS
import make_word_art  # noqa
root = os.path.join(os.path.dirname(__file__), '..', 'content')
u = dict(UNIT); ls = []
for i, l in enumerate(LESSONS, 1):
    l = dict(l); l['path'] = f"la/word-study/{l['slug']}.html"; l['card'] = f'assets/units/word-study/lesson-{i}.svg'; ls.append(l)
u['lessons'] = ls
open(os.path.join(root, 'units', 'word-study.json'), 'w', encoding='utf-8').write(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
p = os.path.join(root, 'site.json'); raw = open(p, encoding='utf-8').read(); ind = 2 if raw.startswith('{\n  "') else 1
d = json.loads(raw); la = [s for s in d['subjects'] if s['id'] == 'la'][0]
if not any(x['id'] == 'word-study' for x in la['units']):
    la['units'].append({"id": "word-study", "title": "Word Study", "symbol": "Aa", "mark": "green", "status": "building"})
open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
print('word unit:', len(ls), 'lessons')
