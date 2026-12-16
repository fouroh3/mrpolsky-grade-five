"""Give the lessons that had no Practice quiz one (5 questions each).

Run from the repo root:  python3 tools/assessment/add_practice.py
Safe to run again: it only fills in lessons that still have no `practice`.
"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import ancient_people, la_bonus

ROOT = HERE.parent.parent
TARGETS = {
    'ancient-civilizations': ancient_people.PRACTICE,
    'hatchet': {'meet-gary-paulsen': la_bonus.PRACTICE['meet-gary-paulsen']},
    'wonder': {'meet-rj-palacio': la_bonus.PRACTICE['meet-rj-palacio']},
    'tuck-everlasting': {'meet-natalie-babbitt': la_bonus.PRACTICE['meet-natalie-babbitt']},
    'story-writing': {'real-winnie-the-bear': la_bonus.PRACTICE['real-winnie-the-bear']},
    'grammar': {'words-that-cost-money': la_bonus.PRACTICE['words-that-cost-money']},
}
n = 0
for unit, items in TARGETS.items():
    p = ROOT / 'content' / 'units' / f'{unit}.json'
    raw = p.read_text()
    u = json.loads(raw)
    for l in u['lessons']:
        if l['slug'] in items and not l.get('practice'):
            l['practice'] = items[l['slug']]; n += 1
    # keep each file's own indent so the diff is only the new questions
    ind = 2 if raw.startswith('{\n  "') else 1
    p.write_text(json.dumps(u, ensure_ascii=False, indent=ind) + '\n')
print('lessons given practice:', n)
