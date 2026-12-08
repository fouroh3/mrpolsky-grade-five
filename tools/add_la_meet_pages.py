"""Add the 'meet the story behind it' lessons to their LA units. Safe to re-run (replaces by slug)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from la_meet_pages import LESSONS
root = os.path.join(os.path.dirname(__file__), '..', 'content', 'units')
for uid, les in LESSONS.items():
    p = os.path.join(root, uid + '.json')
    raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    ind = 2 if raw.startswith('{\n  "') else 1
    d['lessons'] = [l for l in d['lessons'] if l['slug'] != les['slug']] + [les]
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
    print(uid, len(d['lessons']), 'lessons')
