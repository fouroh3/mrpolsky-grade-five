"""Merge missions into LA lessons by slug. Safe to re-run."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from la_missions_novels import HATCHET, WONDER, TUCK
from la_missions_grammar_writing import GRAMMAR, WRITING, BONUS
ALL = {}
for src in (HATCHET, WONDER, TUCK, GRAMMAR, WRITING, BONUS): ALL.update(src)
root = os.path.join(os.path.dirname(__file__), '..', 'content', 'units')
seen = set()
for uid in ['hatchet', 'wonder', 'tuck-everlasting', 'grammar', 'story-writing']:
    p = os.path.join(root, uid + '.json')
    raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    ind = 2 if raw.startswith('{\n  "') else 1
    for l in d['lessons']:
        if l['slug'] in ALL:
            l['missions'] = ALL[l['slug']]; seen.add(l['slug'])
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
miss = set(ALL) - seen
assert not miss, miss
print(len(seen), 'lessons with missions')
