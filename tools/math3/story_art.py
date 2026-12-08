"""Write the 114 math story scenes to site/assets and turn each lesson's true_story into illustrated story panels. Idempotent."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scenes_a, scenes_b, scenes_c, scenes_d
ROOT = pathlib.Path(__file__).resolve().parents[2]
S = {}
for m in (scenes_a, scenes_b, scenes_c, scenes_d): S.update(m.S)
UNITS = ['place-value','whole-number-operations','decimal-operations','fractions','geometry-measurement','data-probability']
used = set()
for uid in UNITS:
    p = ROOT / f'content/units/{uid}.json'
    u = json.loads(p.read_text())
    out = ROOT / f'site/assets/units/{uid}/story'; out.mkdir(parents=True, exist_ok=True)
    for l in u['lessons']:
        key = pathlib.PurePosixPath(l['path']).stem
        ts = l.get('true_story')
        if not ts: continue
        beats = ts['beats']
        panels = []
        for i, b in enumerate(beats, 1):
            name = f'{key}-{i}'
            assert name in S, name
            used.add(name)
            (out / f'{name}.svg').write_text(S[name])
            head = (b.get('when', '') + ': ') if b.get('when') else ''
            panels.append({'img': f'assets/units/{uid}/story/{name}.svg',
                           'alt': f'Drawing for this part of the story: {b["title"]}.',
                           'title': b['title'], 'text': b['text']})
        st = {'kicker': 'A true story', 'title': ts['title'], 'label': ts.get('dek', ''), 'panels': panels}
        if ts.get('whatif'): st['wonder'] = ts['whatif']
        if ts.get('sources'): st['source'] = '; '.join(ts['sources'])
        l['story'] = st
    p.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
print('scenes used', len(used), 'of', len(S))
