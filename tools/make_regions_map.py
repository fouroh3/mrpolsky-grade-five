#!/usr/bin/env python3
"""Build the simplified 'Physical Regions of Canada' SVG map.

Data: Natural Earth 1:50m admin-1 provinces and geography region polygons
(public domain, https://www.naturalearthdata.com). Download the two GeoJSON
files into a folder and pass it as the first argument:

  ne_50m_admin_1_states_provinces.geojson
  ne_50m_geography_regions_polys.geojson

Region borders on school maps are always simplified. This script assigns
each small grid cell of Canada to a region with clear, documented rules,
then smooths the result. The page says the borders are approximate.
Requires: shapely.
"""
import json, math, sys
from pathlib import Path
from shapely.geometry import shape, box, Point, mapping
from shapely.ops import unary_union
from shapely.prepared import prep

SRC = Path(sys.argv[1]); OUT = Path(sys.argv[2])
prov = json.loads((SRC/'ne_50m_admin_1_states_provinces.geojson').read_text())
geo = json.loads((SRC/'ne_50m_geography_regions_polys.geojson').read_text())

P = {f['properties']['postal']: shape(f['geometry']).buffer(0)
     for f in prov['features'] if f['properties'].get('admin') == 'Canada'}
canada = unary_union(list(P.values()))

def ne(name):
    return unary_union([shape(f['geometry']).buffer(0) for f in geo['features']
                        if (f['properties'].get('NAME') or '').strip().upper() == name])

shield = prep(ne('CANADIAN SHIELD'))
cordillera_extra = prep(unary_union([ne('ROCKY MOUNTAINS'), ne('MACKENZIE MTS.'), ne('COAST MOUNTAINS'), ne('YUKON PLATEAU')]))

# The mainland is the largest polygon of the union; everything else in NU/NT is an island.
mainland = max(canada.geoms, key=lambda g: g.area)
mainland_p = prep(mainland)
nfld_island = prep(max(P['NL'].geoms, key=lambda g: g.area if g.centroid.x > -60 and g.centroid.y < 52 else 0))
PP = {k: prep(v) for k, v in P.items()}

def region(lon, lat):
    pt = Point(lon, lat)
    prov_code = next((k for k, v in PP.items() if v.contains(pt)), None)
    if prov_code is None:
        return None
    if prov_code in ('NS', 'PE', 'NB'):
        return 'atlantic'
    if prov_code == 'NL':
        return 'atlantic' if nfld_island.contains(pt) else 'shield'
    if prov_code in ('NU', 'NT') and not mainland_p.contains(pt):
        return 'arctic'                      # Arctic islands
    if prov_code == 'NT' and lat >= 68.0:
        return 'arctic'                      # northern mainland coast (tundra)
    if prov_code == 'NU' and (lat >= 65.0 or (lon > -98.0 and lat >= 62.0)):
        return 'arctic'                      # Nunavut mainland tundra
    if prov_code in ('BC', 'YT'):
        return 'cordillera'
    if prov_code in ('AB', 'NT') and cordillera_extra.contains(pt):
        return 'cordillera'
    if prov_code == 'QC' and -74.6 < lon < -70.8 and lat < 46.2 + (lon + 74.6) * 0.3:
        return 'greatlakes'                  # St. Lawrence Lowlands: Montreal to Quebec City
    if prov_code == 'QC' and -64.7 < lon < -61.5 and 49.0 < lat < 50.0:
        return 'greatlakes'                  # Anticosti Island (St. Lawrence Lowlands)
    if prov_code == 'MB' and lat > 55.5:
        return 'shield'                      # Hudson Bay lowlands shown with the Shield
    if prov_code == 'QC' and lon > -71.3 and lat < 49.3 and not shield.contains(pt):
        return 'atlantic'                    # Appalachian Quebec (Gaspé, Eastern Townships)
    if prov_code in ('ON', 'QC') and not shield.contains(pt) and lat < 47.5:
        return 'greatlakes'
    if shield.contains(pt):
        return 'shield'
    if prov_code in ('ON', 'QC', 'NU'):
        return 'shield'                      # Hudson Bay lowlands shown with the Shield
    if prov_code in ('AB', 'SK', 'MB', 'NT'):
        return 'plains'
    return 'shield'

STEP = 0.2
cells = {}
minx, miny, maxx, maxy = canada.bounds
y = miny
while y < maxy:
    x = minx
    while x < maxx:
        r = region(x + STEP/2, y + STEP/2)
        if r:
            cells.setdefault(r, []).append(box(x, y, x+STEP, y+STEP))
        x += STEP
    y += STEP

regions = {}
for r, bs in cells.items():
    g = unary_union(bs).buffer(0.12).buffer(-0.12)
    regions[r] = g
# Clip to the real coastline and remove overlaps in a fixed order.
order = ['atlantic', 'greatlakes', 'cordillera', 'arctic', 'plains', 'shield']
taken = None
final = {}
for r in order:
    g = regions[r].intersection(canada)
    if taken is not None:
        g = g.difference(taken)
    final[r] = g
    taken = g if taken is None else taken.union(g)
# Give any coastline slivers the nearest region.
rest = canada.difference(taken)
if not rest.is_empty:
    split = [g for v in P.values() for g in getattr(rest.intersection(v), 'geoms', [rest.intersection(v)])]
    for piece in split:
        if piece.is_empty or piece.geom_type not in ('Polygon', 'MultiPolygon'):
            continue
        c = piece.representative_point()
        best = region(c.x, c.y) or min(final, key=lambda r: final[r].distance(c))
        final[best] = final[best].union(piece)

# Lambert conformal conic (Statistics Canada style), simple sphere.
def lcc(lon, lat, lon0=-96.0, lat0=62.0, p1=49.0, p2=77.0):
    r = math.radians
    n = math.log(math.cos(r(p1))/math.cos(r(p2))) / math.log(math.tan(math.pi/4+r(p2)/2)/math.tan(math.pi/4+r(p1)/2))
    F = math.cos(r(p1))*math.tan(math.pi/4+r(p1)/2)**n/n
    rho = F/math.tan(math.pi/4+r(lat)/2)**n
    rho0 = F/math.tan(math.pi/4+r(lat0)/2)**n
    return rho*math.sin(n*r(lon-lon0)), rho0-rho*math.cos(n*r(lon-lon0))

def rings(g):
    for poly in getattr(g, 'geoms', [g]):
        if poly.is_empty: continue
        poly = poly.simplify(0.03)
        for ring in [poly.exterior, *poly.interiors]:
            yield [lcc(x, yv) for x, yv in ring.coords]

allpts = [p for g in final.values() for ring in rings(g) for p in ring]
X0 = min(p[0] for p in allpts); X1 = max(p[0] for p in allpts)
Y0 = min(p[1] for p in allpts); Y1 = max(p[1] for p in allpts)
W = 1000; S = W/(X1-X0); H = round((Y1-Y0)*S)
def path(g):
    out = []
    for ring in rings(g):
        out.append('M' + 'L'.join(f'{(x-X0)*S:.1f},{(Y1-yv)*S:.1f}' for x, yv in ring) + 'Z')
    return ''.join(out)

def proj(lon, lat):
    x, yv = lcc(lon, lat); return round((x-X0)*S), round((Y1-yv)*S)

data = {'width': W, 'height': H,
        'regions': {r: path(g) for r, g in final.items()},
        'provinces': path(unary_union([b.boundary for b in P.values()])) if False else '',
        'borders': ''}
# Province borders as thin lines.
lines = []
for code, g in P.items():
    for ring in rings(g):
        lines.append('M' + 'L'.join(f'{(x-X0)*S:.1f},{(Y1-yv)*S:.1f}' for x, yv in ring) + 'Z')
data['borders'] = ''.join(lines)
data['label_points'] = {
    'cordillera': proj(-127, 57), 'plains': proj(-111, 56), 'shield': proj(-88, 54),
    'arctic': proj(-95, 75), 'greatlakes': proj(-77.5, 44.2), 'atlantic': proj(-63, 47.5)}
OUT.write_text(json.dumps(data))
print('wrote', OUT, W, H, {r: round(g.area, 1) for r, g in final.items()})
