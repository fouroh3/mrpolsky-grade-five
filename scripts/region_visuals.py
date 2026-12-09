"""Code-drawn teaching visuals for the Regions of Canada lessons (one per Learn It idea).
Each returns inline SVG/HTML that goes in an idea's side-by-side picture slot. Real text, no baked-in labels in images.
Climate numbers are Environment and Climate Change Canada 1991-2020 climate normals (monthly average daily highs and lows, rounded) for one named city, on the same scale in every lesson so regions can be compared."""
import html
e = lambda s: html.escape(str(s), quote=True)

MONTHS = 'JFMAMJJASOND'
# (city, monthly average highs, monthly average lows) in degrees C, rounded; source review/data/ec-normals-1991-2020.json
CLIMATE = {
 'interior-plains': ('Regina, Saskatchewan', [-9,-7,0,11,18,22,26,25,20,11,0,-7], [-20,-18,-11,-3,3,9,12,10,5,-2,-10,-17]),
 'canadian-shield': ('Sudbury, Ontario',     [-8,-6,0,9,17,23,25,24,19,11,3,-4],    [-18,-16,-10,-2,5,11,13,12,8,2,-4,-12]),
 'great-lakes':('Toronto, Ontario',     [0,1,5,12,19,24,27,26,22,15,8,3],     [-7,-6,-2,4,10,15,18,18,14,8,2,-3]),
 'atlantic':   ('Halifax, Nova Scotia', [-1,-1,4,9,16,20,24,24,20,14,8,2],      [-10,-10,-5,0,5,10,14,14,10,5,0,-6]),
 'arctic':     ('Iqaluit, Nunavut',     [-22,-23,-18,-9,0,7,12,11,6,0,-8,-15], [-30,-31,-27,-18,-6,1,4,4,0,-6,-15,-23]),
}
CHIPS = {
 'cordillera': [('🌲','Forestry'),('⛏️','Copper and zinc'),('🐟','Salmon'),('🍒','Orchard fruit'),('⚡','Hydroelectricity')],
 'interior-plains': [('🌾','Wheat and canola'),('🐄','Cattle'),('🛢️','Oil and gas'),('🧪','Potash')],
 'canadian-shield': [('⛏️','Gold and nickel'),('🌲','Forests and paper'),('⚡','River power'),('🛶','Fishing and canoeing')],
 'great-lakes': [('🍎','Fruit and vegetables'),('🥛','Dairy'),('🚗','Cars and factories'),('🚢','Shipping'),('⚡','Niagara power')],
 'atlantic': [('🦞','Lobster and crab'),('🐟','Fish'),('🥔','Potatoes (P.E.I.)'),('🌲','Forestry'),('🛢️','Offshore oil')],
 'arctic': [('🦌','Caribou'),('🦭','Seals'),('🐟','Arctic char'),('⛏️','Iron ore'),('🎨','Carvings and prints')],
}
CHAIN = {
 'cordillera': ['Steep mountains and coastal valleys','Mild and wet by the sea, drier inland','Forests, minerals, salmon and fruit','Most people live in the south, near the coast and in valleys'],
 'interior-plains': ['Flat land with rich soil','Hot summers, cold winters, little rain','Wheat, canola, oil, gas and potash','Farms across the land and cities along the rivers'],
 'canadian-shield': ['Hard rock, thin soil, thousands of lakes','Long, cold winters','Minerals, forests and rivers for power','Few people, in mining and forest towns'],
 'great-lakes': ['Flat land, rich soil and big lakes','Warm summers and a long growing season','Farms, factories and shipping','Many people, in Canada\'s biggest cities'],
 'atlantic': ['Rounded hills and a rocky coast','The ocean keeps it cool, foggy and stormy','Fish, forests, farms and offshore oil','Towns and cities by the coast'],
 'arctic': ['Treeless tundra on frozen ground','Very cold, with the midnight sun','Hunting, fishing, minerals and art','Small Inuit communities, far apart'],
}

def _fig(svg, caption, label):
    return f'<figure class="rv"><svg viewBox="0 0 600 270" role="img" aria-label="{e(label)}">{svg}</svg><figcaption>{e(caption)}</figcaption></figure>'

def _t(x, y, s, cls='', anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="rv-t {cls}">{e(s)}</text>'

def profile_old(slug):
    sky = '<defs><linearGradient id="rvsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe0f5"/><stop offset="1" stop-color="#eef7fc"/></linearGradient></defs><rect width="600" height="270" fill="url(#rvsky)"/>'
    if slug == 'cordillera':
        s = (sky + '<rect y="205" width="110" height="65" fill="#3d86c6"/>'
             '<path d="M110 205 L170 70 L215 120 L262 38 L318 138 L330 270 L110 270Z" fill="#6f8aa3"/>'
             '<path d="M246 62 L262 38 L280 70 L262 64Z M158 92 L170 70 L186 96 L172 90Z" fill="#fff"/>'
             '<path d="M318 138 L330 270 L470 270 L470 215 Q400 200 318 138Z" fill="#d9b86b"/>'
             '<path d="M470 215 L510 120 L548 160 L585 92 L600 110 L600 270 L470 270Z" fill="#7d8fa3"/>'
             '<path d="M575 98 L585 92 L596 106 L586 102Z" fill="#fff"/>'
             '<g stroke="#2d6ea8" stroke-width="2.5" stroke-linecap="round">' + ''.join(f'<line x1="{x}" y1="{y}" x2="{x-5}" y2="{y+14}"/>' for x, y in [(135,60),(160,100),(190,50),(215,92),(240,30),(60,120),(85,100),(120,150)]) + '</g>'
             '<path d="M30 40 Q70 20 110 40" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>'
             + _t(55, 242, 'Pacific Ocean', 'on-dark') + _t(190, 190, 'Wet side', 'blue') + _t(385, 250, 'Dry valley', 'dark') + _t(535, 250, 'Rockies', 'on-dark') + _t(262, 22, 'Wet air is pushed up and drops its rain', 'dark'))
        return _fig(s, 'Wet ocean air climbs the mountains and drops its rain. The valley behind them stays dry.', 'Cross-section: wet Pacific air rises over the Coast Mountains, rains on the coast side, and leaves a dry valley before the Rockies')
    if slug == 'interior-plains':
        s = (sky + '<circle cx="520" cy="60" r="26" fill="#fff3b8"/>'
             '<path d="M0 190 Q150 178 300 188 T600 184 L600 270 L0 270Z" fill="#d9b24a"/>'
             '<path d="M0 214 Q150 204 300 212 T600 208 L600 270 L0 270Z" fill="#b98a35"/>'
             '<path d="M360 190 Q400 250 440 190Z" fill="#6fb2dd"/>'
             '<path d="M450 188 l14 -22 l12 20 l10 -26 l14 26 l16 -18 l16 18 L600 188 L600 270 L450 270Z" fill="#c4743f"/>'
             '<g fill="#d8a35b"><rect x="498" y="176" width="9" height="30"/><rect x="530" y="168" width="9" height="38"/><rect x="560" y="178" width="9" height="28"/></g>'
             '<rect x="66" y="128" width="22" height="62" fill="#e9e1d0"/><path d="M62 128 L77 108 L92 128Z" fill="#a33"/>'
             '<g stroke="#b3862a" stroke-width="2">' + ''.join(f'<line x1="{x}" y1="190" x2="{x+3}" y2="{176 - (x % 3) * 3}"/>' for x in range(110, 340, 12)) + '</g>'
             + _t(160, 252, 'Flat prairie', 'dark') + _t(400, 252, 'River valley', 'dark') + _t(525, 252, 'Badlands', 'on-dark') + _t(77, 100, 'Grain elevator', 'dark'))
        return _fig(s, 'Most of the south is flat. Rivers and wind carve valleys and badlands.', 'Cross-section: flat prairie with a grain elevator, a river valley, and the badlands')
    if slug == 'canadian-shield':
        s = (sky + '<path d="M0 170 Q60 120 130 150 T240 140 T360 150 T480 125 T600 160 L600 270 L0 270Z" fill="#8b8f94"/>'
             '<path d="M130 156 Q180 190 235 148 Q210 178 170 176Z" fill="#4a97cf"/><path d="M262 150 Q330 196 400 150 Q360 184 300 176Z" fill="#4a97cf"/><path d="M455 140 Q500 178 560 150 Q520 170 490 164Z" fill="#4a97cf"/>'
             '<g fill="#2c6b4a">' + ''.join(f'<path d="M{x} {y} l9 -28 l9 28z"/>' for x, y in [(30,168),(52,160),(80,150),(100,160),(250,146),(425,140),(440,138),(575,162),(560,160)]) + '</g>'
             '<path d="M0 218 L600 218" stroke="#fff" stroke-opacity=".35" stroke-dasharray="6 6"/>'
             + _t(185, 202, 'Lake', 'blue') + _t(330, 202, 'Lake', 'blue') + _t(515, 202, 'Lake', 'blue') + _t(300, 250, 'Hard, ancient rock with only a thin layer of soil', 'on-dark') + _t(300, 40, 'Glaciers scraped the soil away and left hollows that filled with water', 'dark'))
        return _fig(s, 'Bare rock, thin soil and hollows full of water: the work of glaciers.', 'Cross-section: rocky hills with thin soil, forest and several lakes in the hollows')
    if slug == 'great-lakes':
        s = (sky + '<rect y="190" width="210" height="80" fill="#3d86c6"/>'
             '<path d="M210 190 L330 190 L350 150 L600 148 L600 270 L210 270Z" fill="#79b34f"/>'
             '<path d="M210 190 L330 190 L350 150 L330 150Z" fill="#8c8576"/>'
             '<path d="M330 150 L330 190" stroke="#fff" stroke-width="6"/>'
             '<g fill="#d8b24a">' + ''.join(f'<rect x="{x}" y="204" width="34" height="6"/>' for x in (230, 280, 400, 460, 520)) + '</g>'
             '<g fill="#5b6b7d">' + ''.join(f'<rect x="{x}" y="{h}" width="12" height="{148-h}"/>' for x, h in ((520,100),(535,85),(551,110),(566,92))) + '</g>'
             '<path d="M30 180 h60 l-10 14 h-40z" fill="#b91c1c"/><rect x="48" y="166" width="26" height="14" fill="#f1f5f9"/>'
             + _t(100, 245, 'Great Lake', 'on-dark') + _t(300, 120, 'Niagara Escarpment and Falls', 'dark') + _t(450, 246, 'Flat, rich farmland', 'on-dark') + _t(545, 78, 'City', 'dark'))
        return _fig(s, 'Big lakes, flat farmland, and a long ridge that Niagara Falls pours over.', 'Cross-section: a Great Lake, the Niagara Escarpment with a waterfall, flat farmland and a city')
    if slug == 'atlantic':
        s = (sky + '<rect x="330" y="170" width="270" height="100" fill="#3d86c6"/>'
             '<path d="M0 190 Q70 90 150 130 Q220 90 290 160 L330 180 L330 270 L0 270Z" fill="#6b8f5a"/>'
             '<path d="M290 160 L330 180 L330 270 L270 270 Q285 210 290 160Z" fill="#8c8576"/>'
             '<rect x="296" y="128" width="12" height="34" fill="#f1f5f9"/><path d="M293 128 L302 114 L311 128Z" fill="#b91c1c"/>'
             '<path d="M420 176 h64 l-10 14 h-44z" fill="#1d4ed8"/><rect x="440" y="164" width="22" height="12" fill="#f1f5f9"/>'
             '<path d="M330 172 Q380 178 430 172 T600 172" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".7"/>'
             + _t(150, 230, 'Old, rounded hills', 'on-dark') + _t(300, 100, 'Rocky coast', 'dark') + _t(470, 240, 'Atlantic Ocean', 'on-dark'))
        return _fig(s, 'Very old mountains, worn into rounded hills that run down to a rocky coast.', 'Cross-section: rounded hills, a lighthouse on a rocky coast and a fishing boat at sea')
    if slug == 'arctic':
        s = ('<defs><linearGradient id="rvsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fc3de"/><stop offset="1" stop-color="#e6f1f8"/></linearGradient></defs><rect width="600" height="270" fill="url(#rvsky)"/>'
             '<path d="M0 110 Q150 100 300 108 T600 104 L600 130 L0 130Z" fill="#c9d4cf"/><path d="M0 130 L600 130 L600 150 L0 150Z" fill="#7d6f55"/>'
             '<path d="M0 150 L600 150 L600 270 L0 270Z" fill="#4b6b8c"/>'
             '<g fill="#8aa05a">' + ''.join(f'<circle cx="{x}" cy="{108 - (x % 5)}" r="{3 + x % 3}"/>' for x in range(20, 600, 34)) + '</g>'
             '<g stroke="#fff" stroke-opacity=".5" stroke-width="2">' + ''.join(f'<line x1="{x}" y1="160" x2="{x+22}" y2="170"/>' for x in range(30, 580, 60)) + '</g>'
             + _t(300, 92, 'Tundra: moss and tiny plants, no trees', 'dark') + _t(300, 144, 'Top layer thaws in summer', 'on-dark') + _t(300, 215, 'Permafrost: frozen all year, for thousands of years', 'on-dark'))
        return _fig(s, 'Only the top layer of ground thaws. Underneath, it stays frozen.', 'Cross-section of the ground in the Arctic: tundra plants, a thin layer that thaws, and permafrost below')
    return ''

def profile(slug):
    import region_profiles
    return region_profiles.profile(slug)

def climate(slug):
    if slug not in CLIMATE:
        return ''
    city, hi, lo = CLIMATE[slug]
    X0, X1, Y0, Y1, TMIN, TMAX = 52, 580, 24, 222, -35, 30
    X = lambda i: X0 + (X1 - X0) * i / 11
    Y = lambda t: Y1 - (Y1 - Y0) * (t - TMIN) / (TMAX - TMIN)
    line = lambda arr: ' '.join(f'{"M" if i == 0 else "L"}{X(i):.1f} {Y(t):.1f}' for i, t in enumerate(arr))
    band = line(hi) + ' ' + ' '.join(f'L{X(i):.1f} {Y(t):.1f}' for i, t in reversed(list(enumerate(lo)))) + 'Z'
    grid = ''.join(f'<line x1="{X0}" x2="{X1}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" class="rv-grid{" rv-zero" if t == 0 else ""}"/>' + _t(X0 - 8, Y(t) + 4, f'{t}°', 'axis', 'end') for t in (-30, -20, -10, 0, 10, 20, 30))
    months = ''.join(_t(X(i), 244, m, 'axis') for i, m in enumerate(MONTHS))
    jul = max(range(12), key=lambda i: hi[i]); jan = min(range(12), key=lambda i: lo[i])
    s = (f'<rect width="600" height="270" fill="none"/>{grid}<path d="{band}" class="rv-band"/><path d="{line(hi)}" class="rv-hi" fill="none"/><path d="{line(lo)}" class="rv-lo" fill="none"/>{months}'
         + f'<circle cx="{X(jul):.1f}" cy="{Y(hi[jul]):.1f}" r="5" class="rv-dot-hi"/>' + _t(X(jul), Y(hi[jul]) - 10, f'{hi[jul]}°', 'hi')
         + f'<circle cx="{X(jan):.1f}" cy="{Y(lo[jan]):.1f}" r="5" class="rv-dot-lo"/>' + _t(X(jan) + 14, Y(lo[jan]) + 22 if Y(lo[jan]) + 22 <= 232 else Y(lo[jan]) - 12, f'{lo[jan]}°', 'lo', 'start'))
    return _fig(s, f'Average daily high (red) and low (blue) by month for {city}. Rounded. Every region\'s chart uses the same scale, so you can compare.',
                f'Line chart of average monthly high and low temperatures for {city}: warmest in summer at about {hi[jul]} degrees, coldest in winter at about {lo[jan]} degrees')

def chips(slug):
    items = CHIPS.get(slug)
    if not items:
        return ''
    return ('<ul class="rv-chips">' + ''.join(f'<li><span aria-hidden="true">{ic}</span>{e(lb)}</li>' for ic, lb in items) + '</ul>')

def chain(slug):
    steps = CHAIN.get(slug)
    if not steps:
        return ''
    heads = ['The land', 'The weather', 'The work', 'The people']
    return ('<ol class="rv-chain" aria-label="How the land shapes life here">' + ''.join(
        f'<li><small>{h}</small><span>{e(t)}</span></li>' for h, t in zip(heads, steps)) + '</ol>')

# which visual goes with which Learn It idea (0-based); the scene is the lesson's own drawn card art
PLAN = {
 'cordillera':      ['scene', None, 'profile', 'chips', 'chain'],
 'interior-plains': ['scene', 'profile', 'climate', 'chips', 'chain'],
 'canadian-shield': ['scene', 'profile', 'climate', 'chips', 'chain'],
 'great-lakes':     ['scene', 'profile', 'climate', 'chips', 'chain'],
 'atlantic':        ['scene', 'profile', 'climate', 'chips', 'chain'],
 'arctic':          ['scene', 'profile', 'climate', 'chips', 'chain'],
}


# Real, open-licensed Wikimedia Commons photos for each region's opening picture (replace the flat drawn scene).
# (thumb path, file name, alt, caption, credit, licence, crop position)
SCENE_PHOTOS = {
 'cordillera': ('9/91', 'Peyto_Lake-Banff_NP-Canada.jpg', 'Turquoise Peyto Lake below steep rocky mountains and forest in Banff National Park', 'Peyto Lake in Banff National Park, Alberta. Tall, steep mountains like these are what the Cordillera is famous for.', 'Tobias Alt', 'CC BY-SA 4.0', '50% 40%'),
 'interior-plains': ('b/bb', 'Wide_open_prairie,_highway_-1_in_Saskatchewan_(577167088).jpg', 'A highway running straight across flat grassland under a huge sky in Saskatchewan', 'Wide open prairie in Saskatchewan. The land is so flat you can see the road for kilometres.', 'Jeff Sandquist', 'CC BY 2.0', '50% 0%'),
 'canadian-shield': ('f/fe', 'Killarney_George_Lake.jpg', 'Bare, ancient rock in the foreground above a lake and forested shore in Killarney Provincial Park', 'Bare rock, thin soil, forest and lakes in Killarney Provincial Park, Ontario, on the edge of the Canadian Shield.', 'Sergey Pesterev', 'CC BY-SA 4.0', '50% 50%'),
 'great-lakes': ('6/6b', 'Ship_passing_Welland_Canal_2.jpg', 'A red ship moving along the Welland Canal in Ontario between two raised bridges', 'A ship passes through the Welland Canal in Ontario while the bridges are raised. Canals like this let ships travel between the lakes.', 'Hannah Clover', 'CC BY 4.0', '50% 60%'),
 'atlantic': ('a/a1', 'Flowerpot_sea_stacks_and_the_Bay_of_Fundy_at_low_tide,_Hopewell_Rocks,_Hopewell_Cape,_New_Brunswick.jpg', 'Flowerpot-shaped sea stacks and a rocky, forested shore at low tide on the Bay of Fundy', 'Flowerpot-shaped sea stacks at low tide at Hopewell Rocks on the Bay of Fundy, New Brunswick. The ocean shapes this region.', 'Z3lvs', 'CC0', '50% 60%'),
 'arctic': ('9/9e', 'Iqaluit,_Nunavut.jpg', 'Colourful buildings in Iqaluit, Nunavut, on rocky tundra with no trees', 'Iqaluit, the capital of Nunavut. Notice there are no trees: the Arctic is tundra.', 'Quintin Soloviev', 'CC BY 4.0', '50% 60%'),
}

def scene_photo(slug):
    from urllib.parse import quote
    path, name, alt, cap, by, lic, pos = SCENE_PHOTOS[slug]
    src = 'https://upload.wikimedia.org/wikipedia/commons/thumb/%s/%s/960px-%s' % (path, quote(name, safe="(),-_."), quote(name, safe="(),-_."))
    page = 'https://commons.wikimedia.org/wiki/File:' + quote(name, safe="(),-_.")
    credit = '' if by == lic else e(by) + ' · '
    return (f'<figure class="rv rv-photo"><a class="rv-photo-img" href="{e(page)}" target="_blank" rel="noopener" aria-label="Open the photo and its licence on Wikimedia Commons">'
            f'<img src="{e(src)}" alt="{e(alt)}" loading="lazy" decoding="async" width="960" height="480" style="object-position:{pos}"></a>'
            f'<figcaption>{e(cap)}<small class="rv-credit">Photo: {credit}{e(lic)} · <a href="{e(page)}" target="_blank" rel="noopener">Wikimedia Commons</a></small></figcaption></figure>')

def for_idea(slug, n, card_src, scene_alt):
    kind = (PLAN.get(slug) or [])[n] if n < len(PLAN.get(slug, [])) else None
    if kind == 'scene' and slug in SCENE_PHOTOS:
        return scene_photo(slug)
    if kind == 'scene':
        return f'<figure class="rv rv-scene"><img src="{e(card_src)}" alt="" loading="lazy" width="760" height="340"><figcaption>{e(scene_alt)}</figcaption></figure>'
    if kind == 'profile': return profile(slug)
    if kind == 'climate': return climate(slug)
    if kind == 'chips':   return chips(slug)
    if kind == 'chain':   return chain(slug)
    return ''


# ---- "Follow a ship to the sea": a simplified route map (approximate lake shapes, hand-placed from lon/lat) ----------
def ship_route():
    import math
    W, H = 560, 360
    lon0, lon1, lat0, lat1 = -91.5, -57.0, 41.0, 50.4
    k = math.cos(math.radians(45.5))
    sx = W / ((lon1 - lon0) * k)
    sy = H / (lat1 - lat0)
    sc = min(sx, sy)
    ox = (W - (lon1 - lon0) * k * sc) / 2
    oy = (H - (lat1 - lat0) * sc) / 2
    def P(lon, lat):
        return (round(ox + (lon - lon0) * k * sc, 1), round(oy + (lat1 - lat) * sc, 1))
    def poly(pts, cls):
        return '<path class="%s" d="M%sZ"/>' % (cls, 'L'.join('%s %s' % P(*q) for q in pts))
    superior = [(-92.1,46.75),(-90.4,46.6),(-88.4,47.4),(-87.0,46.5),(-85.0,46.8),(-84.6,46.5),(-84.9,47.9),(-86.5,48.7),(-88.3,48.9),(-89.2,48.0),(-90.8,47.6)]
    michigan = [(-87.8,42.2),(-87.0,41.7),(-86.3,42.2),(-86.2,44.0),(-85.4,45.2),(-84.8,45.8),(-86.0,45.9),(-87.5,45.1),(-87.9,44.0)]
    huron = [(-84.6,46.0),(-83.2,46.2),(-81.8,45.9),(-80.3,45.2),(-80.0,44.6),(-81.7,44.6),(-82.5,43.6),(-82.4,43.0),(-83.5,43.8),(-83.4,45.1),(-84.2,45.6)]
    erie = [(-83.4,41.7),(-82.6,41.5),(-81.0,41.9),(-79.0,42.8),(-79.5,42.9),(-81.3,42.6),(-82.5,42.0),(-83.2,42.1)]
    ontario = [(-79.8,43.3),(-79.0,43.3),(-76.7,43.4),(-76.2,44.0),(-77.2,44.0),(-78.9,43.9)]
    gulf = [(-71.0,47.0),(-69.0,48.3),(-66.5,49.2),(-64.5,50.0),(-61.0,50.2),(-60.0,49.0),(-60.0,46.0),(-62.0,45.2),(-64.5,46.0),(-66.0,47.5),(-69.0,47.4)]
    river = [(-76.5,44.2),(-75.2,44.8),(-73.55,45.5),(-72.0,46.4),(-71.2,46.8),(-70.0,47.6),(-68.5,48.6),(-66.5,49.2),(-64.0,49.6),(-61.5,49.7)]
    stops = [(1,'Thunder Bay',-89.25,48.4,'start'),(2,'Sault Ste. Marie',-84.35,46.5,'end'),(3,'Welland Canal',-79.2,43.1,'end'),(4,'Montréal',-73.55,45.5,'start'),(5,'Québec City',-71.2,46.8,'start')]
    route = [(-89.25,48.4),(-87.5,47.6),(-85.5,47.0),(-84.35,46.5),(-83.0,45.8),(-82.0,44.9),(-81.9,43.6),(-82.5,43.0),(-82.4,42.2),(-81.0,42.2),(-79.8,42.8),(-79.2,43.1),(-78.0,43.6),(-76.8,43.7),(-76.5,44.2)] + river[1:]
    d = 'M' + 'L'.join('%s %s' % P(*q) for q in route)
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="shipmap-t" class="ship-map"><title id="shipmap-t">Simplified map of a ship route from Thunder Bay on Lake Superior through the Great Lakes and the Welland Canal, then down the St. Lawrence River past Montréal and Québec City to the Atlantic Ocean.</title>' % (W, H)]
    out.append('<rect class="sm-land" width="%d" height="%d" rx="14"/>' % (W, H))
    for pts in (superior, michigan, huron, erie, ontario, gulf):
        out.append(poly(pts, 'sm-water'))
    out.append('<path class="sm-water sm-river" d="M%s"/>' % 'L'.join('%s %s' % P(*q) for q in river))
    out.append('<path class="sm-route" d="%s"/>' % d)
    for n, name, lo, la, anchor in stops:
        x, y = P(lo, la)
        dx = 12 if anchor == 'start' else -12
        out.append('<circle class="sm-dot" cx="%s" cy="%s" r="11"/><text class="sm-n" x="%s" y="%s" text-anchor="middle">%d</text>' % (x, y, x, y + 4.5, n))
        out.append('<text class="sm-t" x="%s" y="%s" text-anchor="%s">%s</text>' % (x + dx, y - 14 if n in (2,3) else y + 5, 'middle' if n in (2,3) else anchor, name))
    ax, ay = P(-62.0, 47.6)
    out.append('<text class="sm-sea" x="%s" y="%s" text-anchor="middle">Atlantic</text><text class="sm-sea" x="%s" y="%s" text-anchor="middle">Ocean</text>' % (ax + 10, ay + 80, ax + 10, ay + 96))
    lx, ly = P(-88.2, 47.5)
    out.append('<text class="sm-lake" x="%s" y="%s" text-anchor="middle">Lake Superior</text>' % (lx - 6, ly + 36))
    out.append('<text class="sm-lake" x="%s" y="%s" text-anchor="start">Lake Huron</text>' % (P(-80.4,45.6)[0], P(-80.4,45.6)[1]))
    out.append('<text class="sm-lake" x="%s" y="%s" text-anchor="middle">Lake Erie</text>' % (P(-81.6,41.6)[0], P(-81.6,41.6)[1] + 14))
    out.append('<text class="sm-lake" x="%s" y="%s" text-anchor="middle">Lake Ontario</text>' % (P(-77.0,43.4)[0], P(-77.0,43.4)[1] + 28))
    out.append('</svg>')
    return '<figure class="ship-route">' + ''.join(out) + '<figcaption>Simplified map. Shapes are approximate. Lake Michigan is not part of the route.</figcaption></figure>'
