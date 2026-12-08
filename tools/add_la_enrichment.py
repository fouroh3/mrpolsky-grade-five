"""Merge LA enrichment (true_story, wow_facts, wow) into content/units/<unit>.json. Safe to re-run."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from la_enrichment_hatchet_wonder import HATCHET, WONDER
from la_enrichment_tuck_grammar_writing import TUCK, GRAMMAR, WRITING
WEAK = {'1', 'Symbol', 'Mood', 'Most', 'Many', 'Silent', 'Symbol'}  # filler labels, dropped
UNITS = {'hatchet': HATCHET, 'wonder': WONDER, 'tuck-everlasting': TUCK, 'grammar': GRAMMAR, 'story-writing': WRITING}
root = os.path.join(os.path.dirname(__file__), '..', 'content', 'units')
for uid, data in UNITS.items():
    p = os.path.join(root, uid + '.json')
    raw = open(p, encoding='utf-8').read()
    d = json.loads(raw)
    ind = 2 if raw.startswith('{\n  "') else 1
    seen = set()
    for l in d['lessons']:
        slug = l['slug']
        if slug in data:
            for k, v in data[slug].items():
                if k == 'wow_facts':
                    v = dict(v, items=[i for i in v['items'] if i[0] not in WEAK])
                    assert len(v['items']) >= 3, slug
                l[k] = v
            seen.add(slug)
    miss = set(data) - seen
    assert not miss, (uid, miss)
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
    print(uid, len(seen), 'lessons enriched')
