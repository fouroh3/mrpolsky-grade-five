"""Write the new units, register them in site.json, draw art, write the interactives. Safe to re-run."""
import json, os, sys, importlib
sys.path.insert(0, os.path.dirname(__file__))
import art
from extras_data import VIDEOS, PHOTOS, ACTS
ROOT = os.path.join(os.path.dirname(__file__), '..', '..', 'content')
for f in ['i_inference', 'i_genre', 'i_wellness', 'i_art', 'i_budget']:
    importlib.import_module(f)

# (module, subject id, art spec)
UNITS = [
 ('u_reading_lines', 'la', ('#1e1b4b', '#3730a3', '#818cf8', '#c7d2fe', '#6366f1', ['magnify', 'proof', 'eyes', 'scale'])),
 ('u_genres', 'la', ('#3b0764', '#6d28d9', '#c084fc', '#e9d5ff', '#a855f7', ['tall', 'rocket', 'script', 'page'])),
 ('u_health', 'life', ('#052e2b', '#047857', '#34d399', '#a7f3d0', '#10b981', ['plate', 'run', 'ears', 'hands', 'grow'])),
 ('u_arts', 'life', ('#500724', '#9d174d', '#f472b6', '#fbcfe8', '#ec4899', ['brush', 'wave', 'drum', 'mask'])),
 ('u_money', 'life', ('#451a03', '#92400e', '#fbbf24', '#fde68a', '#f59e0b', ['coin', 'jar', 'chart', 'cart'])),
]
LIFE = {'id': 'life', 'title': 'Life Skills', 'path': 'health-arts-money.html', 'eyebrow': 'Grade 5 Health, Arts and Money', 'icon': 'target',
        'description': 'Grade 5 wellness, fine arts and financial literacy: eat well, move, listen and show respect, make art, music and drama, and plan with money.',
        'intro': 'Take care of your body and your friendships, make art, music and drama, and learn to handle money wisely. Short lessons with hands-on tools for the whole student.',
        'units': 3, 'publish': False}
sp = os.path.join(ROOT, 'site.json'); raw = open(sp, encoding='utf-8').read(); ind = 2 if raw.startswith('{\n  "') else 1
site = json.loads(raw)
for mod, subj, spec in UNITS:
    if not os.path.exists(os.path.join(os.path.dirname(__file__), mod + '.py')): continue
    m = importlib.import_module(mod)
    u = dict(m.UNIT)
    art.unit_art(u['id'], *spec)
    ls = []
    for i, l in enumerate(m.LESSONS, 1):
        l = dict(l); l['path'] = f"{u['path'].rsplit('/', 1)[0]}/{l['slug']}.html"; l['card'] = f"assets/units/{u['id']}/lesson-{i}.svg"
        if l['slug'] in VIDEOS: l['video'] = VIDEOS[l['slug']]
        if l['slug'] in PHOTOS: l['photos'] = PHOTOS[l['slug']]
        if l['slug'] in ACTS: l['activities'] = ACTS[l['slug']]
        ls.append(l)
    u['lessons'] = ls
    u['art'] = f"assets/units/{u['id']}/hero.svg"
    open(os.path.join(ROOT, 'units', u['id'] + '.json'), 'w', encoding='utf-8').write(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
    s = next((x for x in site['subjects'] if x['id'] == subj), None)
    if not s:
        s = dict(LIFE, units=[]); site['subjects'].append(s)
    if not any(x['id'] == u['id'] for x in s['units']):
        s['units'].append({'id': u['id'], 'title': u['title'], 'symbol': u['symbol'], 'mark': u['mark'], 'status': 'building'})
    print(u['id'], len(ls), 'lessons')
open(sp, 'w', encoding='utf-8').write(json.dumps(site, ensure_ascii=False, indent=ind) + '\n')
