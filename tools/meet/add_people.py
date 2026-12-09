"""Adds the 'Meet the people' chat characters from people_*.py to content/units/<unit>.json (idempotent: skips a name already in that lesson).
Run: python3 tools/meet/add_people.py"""
import json, pathlib, sys, importlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parents[1]
added = 0
for mod in ('people_science_math', 'people_social', 'people_la_ancient'):
    for unit, lesson, p in importlib.import_module(mod).P:
        f = ROOT / 'content/units' / f'{unit}.json'
        raw = f.read_text(); d = json.loads(raw)
        lines = raw.split('\n'); ind = len(lines[1]) - len(lines[1].lstrip()); asc = '\\u' in raw
        l = next(x for x in d['lessons'] if x.get('slug') == lesson)
        m = l.setdefault('meet', [])
        if any(x['name'] == p['name'] for x in m):
            continue
        m.append(p); added += 1
        f.write_text(json.dumps(d, ensure_ascii=asc, indent=ind) + ('\n' if raw.endswith('\n') else ''))
print('added', added)
