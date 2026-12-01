#!/usr/bin/env python3
"""Real Canada map data (Natural Earth, public domain) for the Stories of Canada interactives.

Usage: python3 tools/stories/make_map.py <folder with ne_50m_admin_1_states_provinces.geojson, ne_50m_lakes.geojson>
Writes tools/stories/map.json with per-province paths, lakes and a projection function matching the Regions map
(Lambert conformal conic, 1000 wide; px = 1194.5*X+426.35, py = 451.38-1194.5*Y).
"""
import json, math, sys
from pathlib import Path
from shapely.geometry import shape, box
SRC = Path(sys.argv[1]); OUT = Path(__file__).with_name('map.json')

def lcc(lon, lat, lon0=-96.0, lat0=62.0, p1=49.0, p2=77.0):
    r = math.radians
    n = math.log(math.cos(r(p1))/math.cos(r(p2))) / math.log(math.tan(math.pi/4+r(p2)/2)/math.tan(math.pi/4+r(p1)/2))
    F = math.cos(r(p1))*math.tan(math.pi/4+r(p1)/2)**n/n
    rho = F/math.tan(math.pi/4+r(lat)/2)**n
    rho0 = F/math.tan(math.pi/4+r(lat0)/2)**n
    return rho*math.sin(n*r(lon-lon0)), rho0-rho*math.cos(n*r(lon-lon0))
K = 1194.5
def px(lon, lat):
    x, y = lcc(lon, lat); return K*x+426.35, 451.38-K*y

def path(g, tol):
    out = []
    for poly in getattr(g, 'geoms', [g]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        poly = poly.simplify(tol)
        for ring in [poly.exterior, *poly.interiors]:
            pts = [px(x, y) for x, y in ring.coords]
            if len(pts) < 4: continue
            out.append('M' + 'L'.join(f'{a:.0f},{b:.0f}' for a, b in pts) + 'Z')
    return ''.join(out)

prov = json.loads((SRC/'ne_50m_admin_1_states_provinces.geojson').read_text())
data = {'provinces': {}, 'lakes': ''}
for f in prov['features']:
    p = f['properties']
    if p.get('admin') != 'Canada': continue
    g = shape(f['geometry']).buffer(0)
    data['provinces'][p['postal']] = path(g, 0.04 if p['postal'] not in ('NU', 'NT', 'YT') else 0.09)
lk = json.loads((SRC/'ne_50m_lakes.geojson').read_text())
canada_box = box(-142, 41, -52, 84)
parts = []
for f in lk['features']:
    g = shape(f['geometry']).buffer(0)
    if g.intersects(canada_box) and g.area > 0.6:
        parts.append(path(g.intersection(canada_box), 0.04))
data['lakes'] = ''.join(parts)
OUT.write_text(json.dumps(data))
print({k: (len(v) if isinstance(v, str) else {a: len(b) for a, b in v.items()}) for k, v in data.items()})
