"""Merge missions into LA lessons by slug. Safe to re-run."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from la_missions_novels import HATCHET, WONDER, TUCK
from la_missions_grammar_writing import GRAMMAR, WRITING, BONUS
BY_UNIT = {'hatchet': HATCHET, 'wonder': WONDER, 'tuck-everlasting': TUCK}
ALL = {**GRAMMAR, **WRITING, **BONUS}
root = os.path.join(os.path.dirname(__file__), '..', 'content', 'units')
seen = set()
for uid in ['hatchet', 'wonder', 'tuck-everlasting', 'grammar', 'story-writing']:
    p = os.path.join(root, uid + '.json')
    raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    ind = 2 if raw.startswith('{\n  "') else 1
    for l in d['lessons']:
        src = BY_UNIT.get(uid, {}).get(l['slug']) or ALL.get(l['slug'])
        if src:
            l['missions'] = src; seen.add((uid, l['slug']))
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
need = {k for u, d in BY_UNIT.items() for k in d} | set(ALL)
assert need <= {k for _, k in seen}, need - {k for _, k in seen}
print(len(seen), 'lessons with missions')
