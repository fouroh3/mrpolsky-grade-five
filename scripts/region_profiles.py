"""Richer, layered cross-section drawings for the Regions of Canada lessons (replace the flat first-draft profiles).
Each is inline SVG on a 600x270 canvas with real text labels (pills) so it stays crisp and readable."""
import html
e = lambda s: html.escape(str(s), quote=True)

DEFS = ('<defs>'
 '<linearGradient id="pf-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb8e6"/><stop offset=".65" stop-color="#cfe7f7"/><stop offset="1" stop-color="#eef7fc"/></linearGradient>'
 '<linearGradient id="pf-sky-n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f93bd"/><stop offset=".7" stop-color="#b9d6ea"/><stop offset="1" stop-color="#e9f2f8"/></linearGradient>'
 '<linearGradient id="pf-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5aa7dd"/><stop offset="1" stop-color="#2c6fae"/></linearGradient>'
 '<linearGradient id="pf-grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8cc25a"/><stop offset="1" stop-color="#5e9a3e"/></linearGradient>'
 '<linearGradient id="pf-soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6a4a"/><stop offset="1" stop-color="#5d4631"/></linearGradient>'
 '<linearGradient id="pf-rock" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7adb3"/><stop offset="1" stop-color="#7d858d"/></linearGradient>'
 '<linearGradient id="pf-shale" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b47a63"/><stop offset="1" stop-color="#8e5a48"/></linearGradient>'
 '<linearGradient id="pf-snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dbe7f1"/></linearGradient>'
 '</defs>')

def _label(x, y, text, anchor='middle'):
    w = len(text) * 6.7 + 18
    rx = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
    return (f'<g class="pf-label"><rect x="{rx:.1f}" y="{y-15}" width="{w:.1f}" height="22" rx="11" fill="#fff" fill-opacity=".92" stroke="#0f2a47" stroke-opacity=".15"/>'
            f'<text x="{rx + w/2:.1f}" y="{y}" text-anchor="middle" class="rv-t dark">{e(text)}</text></g>')

def _tree(x, y, h=30, fill='#2f6b46'):
    w = h * .55
    return (f'<path d="M{x} {y-h} L{x+w*.5:.1f} {y-h*.45:.1f} L{x+w*.25:.1f} {y-h*.45:.1f} L{x+w*.62:.1f} {y-h*.1:.1f} L{x-w*.62:.1f} {y-h*.1:.1f} L{x-w*.25:.1f} {y-h*.45:.1f} L{x-w*.5:.1f} {y-h*.45:.1f}Z" fill="{fill}"/>'
            f'<rect x="{x-1.5}" y="{y-h*.12:.1f}" width="3" height="{h*.12:.1f}" fill="#5b3b22"/>')

def _cloud(x, y, s=1):
    return (f'<g fill="#fff" fill-opacity=".9" transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="26" ry="9"/><ellipse cx="-14" cy="-6" rx="14" ry="9"/><ellipse cx="8" cy="-9" rx="16" ry="11"/></g>')

def _sun(x, y, r=18):
    return f'<circle cx="{x}" cy="{y}" r="{r+8}" fill="#fff6c9" fill-opacity=".55"/><circle cx="{x}" cy="{y}" r="{r}" fill="#ffe27a"/>'

def _waves(x0, x1, y, n=4, dy=14):
    return '<g stroke="#fff" stroke-opacity=".45" stroke-width="2" fill="none" stroke-linecap="round">' + ''.join(
        f'<path d="M{x0+8+(i*37)%max(1,(x1-x0-30))} {y+dy*(i%3)+6} q6 -5 12 0 t12 0"/>' for i in range(n)) + '</g>'

def _wrap(inner, sky='pf-sky'):
    return f'{DEFS}<rect width="600" height="270" fill="url(#{sky})"/>{inner}'

def great_lakes():
    s = _sun(540, 44) + _cloud(120, 40) + _cloud(330, 26, .8)
    # underground layers (south to the right): hard cap rock over softer shale
    s += '<rect x="0" y="214" width="600" height="56" fill="url(#pf-soil)"/>'
    s += '<path d="M0 232 L318 232 L318 236 L600 236 L600 270 L0 270Z" fill="url(#pf-shale)"/>'
    s += '<path d="M0 214 L300 214 L346 126 L600 126 L600 150 L352 150 L312 214Z" fill="url(#pf-rock)"/>'
    s += '<path d="M300 214 L346 126 L352 150 L312 214Z" fill="#8a929a"/>'
    # strata lines in the cap rock and shale
    s += '<g stroke="#fff" stroke-opacity=".35" stroke-width="1.4">' + ''.join(f'<line x1="{x}" y1="{y}" x2="{x+60}" y2="{y}"/>' for x, y in [(370,134),(450,140),(520,132),(60,222),(200,220)]) + '</g>'
    s += '<g stroke="#5a3526" stroke-opacity=".35" stroke-width="1.4">' + ''.join(f'<line x1="{x}" y1="{y}" x2="{x+70}" y2="{y}"/>' for x, y in [(30,246),(150,252),(380,222),(480,230),(300,254)]) + '</g>'
    # lowland (north, left) and plateau (south, right) grass; lake on the far left
    s += '<path d="M120 214 L300 214 L346 126 L600 126 L600 112 L346 112 L330 150 L300 200 L120 200Z" fill="url(#pf-grass)"/>'
    s += '<rect x="0" y="196" width="130" height="18" fill="url(#pf-water)"/><path d="M0 196 Q60 188 130 196 L130 214 L0 214Z" fill="url(#pf-water)"/>'
    s += _waves(0, 130, 198, 4, 6)
    # farm rows on the lowland and plateau
    s += '<g stroke="#4f8a33" stroke-width="2" stroke-opacity=".6">' + ''.join(f'<line x1="{x}" y1="205" x2="{x+34}" y2="{200}"/>' for x in range(140, 280, 26)) + ''.join(f'<line x1="{x}" y1="120" x2="{x+30}" y2="116"/>' for x in range(380, 470, 26)) + '</g>'
    # river on the plateau, waterfall over the edge, plunge pool
    s += '<path d="M600 118 L350 118 L346 124 L600 124Z" fill="#6fb6e6"/>'
    s += '<path d="M343 118 L351 118 L331 206 L323 206Z" fill="#fff"/><path d="M345 124 L349 124 L335 200 L330 200Z" fill="#cfe9fb"/>'
    s += '<ellipse cx="318" cy="208" rx="22" ry="6" fill="#bfe1f7"/>'
    # city on the lowland, orchard, ship
    s += ''.join(f'<rect x="{x}" y="{196-h}" width="10" height="{h}" fill="#52667a"/>' for x, h in [(210,34),(222,48),(234,28),(246,40)])
    s += ''.join(f'<rect x="{x+2}" y="{196-h+5}" width="2" height="3" fill="#ffe27a"/><rect x="{x+6}" y="{196-h+12}" width="2" height="3" fill="#ffe27a"/>' for x, h in [(210,34),(222,48),(234,28),(246,40)])
    s += ''.join(_tree(x, 112, 24, '#3f7d46') for x in (400, 430, 520, 552))
    s += '<path d="M32 192 h52 l-9 11 h-34z" fill="#b91c1c"/><rect x="46" y="181" width="22" height="11" fill="#f1f5f9"/><rect x="62" y="176" width="4" height="8" fill="#334155"/>'
    s += _label(62, 152, 'Lake Ontario') + _label(190, 128, 'Flat, rich farmland') + _label(262, 244, 'Hard cap rock', 'middle')
    s = s.replace(_label(262, 244, 'Hard cap rock', 'middle'), '')
    s += _label(470, 100, 'Higher plateau') + _label(303, 78, 'Niagara Escarpment', 'middle') + _label(366, 176, 'Falls', 'start')
    s += _label(470, 178, 'Hard cap rock') + _label(155, 244, 'Softer shale wears away faster')
    return _wrap(s)

def cordillera():
    s = _sun(70, 40, 16) + _cloud(300, 34) + _cloud(470, 28, .7)
    s += '<rect x="0" y="212" width="600" height="58" fill="url(#pf-soil)"/>'
    # coastal range (wet side), Pacific, interior valley, Rockies
    s += '<path d="M90 212 L140 120 L175 150 L225 60 L275 136 L300 110 L338 212Z" fill="#6f8aa3"/>'
    s += '<path d="M225 60 L245 96 L232 90 L222 104 L206 92Z M140 120 L152 138 L142 134 L132 140Z" fill="url(#pf-snow)"/>'
    s += '<path d="M338 212 L360 190 L430 196 L470 212Z" fill="#d1b774"/>'
    s += '<path d="M440 212 L492 112 L520 140 L552 70 L600 130 L600 212Z" fill="#7c8da1"/>'
    s += '<path d="M552 70 L570 100 L558 96 L548 106 L534 94Z" fill="url(#pf-snow)"/>'
    s += '<rect x="0" y="196" width="104" height="18" fill="url(#pf-water)"/><path d="M0 196 Q50 190 104 198 L104 214 L0 214Z" fill="url(#pf-water)"/>' + _waves(0, 100, 198, 3, 6)
    s += ''.join(_tree(x, y, h, '#2a6244') for x, y, h in [(112,196,24),(126,184,22),(140,170,24),(158,158,20),(182,170,22),(196,152,20),(252,160,18),(266,176,22),(284,190,22),(300,196,24)])
    s += ''.join(_tree(x, 205, 14, '#6a8c4a') for x in (372, 396, 412))
    # rain streaks on the wet side
    s += '<g stroke="#2d6ea8" stroke-width="2.2" stroke-linecap="round" stroke-opacity=".75">' + ''.join(f'<line x1="{x}" y1="{y}" x2="{x-5}" y2="{y+13}"/>' for x, y in [(150,70),(176,92),(200,40),(230,102),(130,100),(110,130),(188,118),(166,56)]) + '</g>'
    s += '<path d="M24 120 Q70 84 130 100" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/><path d="M126 96 l-9 -3 m9 3 l-4 8" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>'
    s += '<path d="M268 112 Q300 90 330 110 Q380 96 440 120" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>'
    s += _label(52, 180, 'Pacific Ocean') + _label(186, 34, 'Wet side: rain and snow', 'middle') + _label(398, 176, 'Dry valley') + _label(525, 190, 'Rocky Mountains') + _label(80, 112, 'Wet air', 'middle')
    return _wrap(s)

def interior_plains():
    s = _sun(530, 44, 20) + _cloud(110, 38) + _cloud(290, 26, .8) + _cloud(420, 60, .6)
    s += '<rect x="0" y="206" width="600" height="64" fill="url(#pf-soil)"/>'
    s += '<path d="M0 150 Q150 142 300 148 T600 146 L600 210 L0 210Z" fill="#d9b24a"/>'
    # wheat rows
    s += '<g stroke="#b3862a" stroke-width="2" stroke-linecap="round">' + ''.join(f'<line x1="{x}" y1="152" x2="{x+2}" y2="{139 - (x % 4) * 2}"/>' for x in range(18, 330, 10)) + '</g>'
    s += '<g stroke="#e6c25e" stroke-width="1.6">' + ''.join(f'<line x1="{x}" y1="152" x2="{x+3}" y2="{140 - (x % 5)}"/>' for x in range(14, 330, 10)) + '</g>'
    # river valley
    s += '<path d="M330 148 Q380 214 440 148Z" fill="#6fb2dd"/><path d="M330 148 Q360 172 380 176 Q405 172 440 148 L430 148 Q405 166 380 168 Q355 164 340 148Z" fill="#9b7a46"/>'
    # badlands
    s += '<path d="M450 146 l14 -22 l12 20 l10 -26 l14 26 l16 -18 l16 18 l14 -16 l14 16 L600 146 L600 210 L450 210Z" fill="#c4743f"/>'
    s += '<g stroke="#a85a2a" stroke-width="2" stroke-opacity=".6">' + ''.join(f'<line x1="450" y1="{y}" x2="600" y2="{y}"/>' for y in (160, 174, 188, 200)) + '</g>'
    # grain elevator
    s += '<rect x="60" y="82" width="22" height="64" fill="#efe6d2"/><rect x="82" y="96" width="16" height="50" fill="#e3d6b8"/><path d="M56 82 L71 62 L86 82Z" fill="#a33"/><rect x="70" y="52" width="3" height="14" fill="#a33"/>'
    s += '<path d="M60 146 h50" stroke="#6b5a3b" stroke-width="3"/>'
    # layers underground
    s += '<g stroke="#fff" stroke-opacity=".18" stroke-width="1.5">' + ''.join(f'<line x1="0" y1="{y}" x2="600" y2="{y}"/>' for y in (226, 244, 258)) + '</g>'
    s += _label(190, 120, 'Flat prairie') + _label(385, 120, 'River valley') + _label(526, 118, 'Badlands') + _label(78, 36, 'Grain elevator', 'middle') + _label(300, 242, 'Deep, dark, rich soil')
    return _wrap(s)

def canadian_shield():
    s = _cloud(100, 36) + _cloud(330, 28, .8) + _cloud(500, 50, .7)
    s += '<rect x="0" y="200" width="600" height="70" fill="url(#pf-rock)"/>'
    s += '<path d="M0 150 Q40 108 100 128 Q160 110 210 134 Q260 96 330 124 Q400 100 460 124 Q520 104 600 140 L600 212 L0 212Z" fill="#8b9096"/>'
    s += '<path d="M0 170 Q60 140 120 156 Q190 136 250 158 Q330 136 400 156 Q480 138 600 166 L600 212 L0 212Z" fill="#9aa0a6"/>'
    # lakes in the hollows
    s += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#pf-water)"/>' for x, y, rx, ry in [(150,170,50,10),(320,166,60,11),(500,168,52,10)])
    s += ''.join(f'<ellipse cx="{x}" cy="{y-3}" rx="{rx-14}" ry="3" fill="#fff" fill-opacity=".35"/>' for x, y, rx, ry in [(150,170,50,10),(320,166,60,11),(500,168,52,10)])
    s += ''.join(_tree(x, y, h) for x, y, h in [(24,160,30),(46,156,34),(74,146,32),(98,150,28),(210,150,30),(236,146,34),(262,144,30),(400,150,34),(426,144,30),(442,148,32),(566,152,34),(584,150,28),(214,160,20)])
    # thin soil / bedrock label lines and strata
    s += '<g stroke="#fff" stroke-opacity=".22" stroke-width="1.6" fill="none">' + ''.join(f'<path d="M{x} {y} q30 -10 60 0 t60 0"/>' for x, y in [(30,226),(180,236),(330,224),(470,240),(90,252),(380,254)]) + '</g>'
    s += '<path d="M0 200 L600 200" stroke="#5d4631" stroke-width="3" stroke-opacity=".7" stroke-dasharray="1 8" stroke-linecap="round"/>'
    s += _label(150, 196, 'Lake') + _label(320, 192, 'Lake') + _label(500, 194, 'Lake') + _label(300, 242, 'Hard, ancient rock under a thin layer of soil') + _label(300, 40, 'Glaciers scraped the soil away', 'middle')
    return _wrap(s)

def atlantic():
    s = _sun(80, 42, 16) + _cloud(260, 36) + _cloud(470, 30, .8)
    s += '<rect x="0" y="212" width="600" height="58" fill="url(#pf-soil)"/>'
    s += '<rect x="318" y="160" width="282" height="110" fill="url(#pf-water)"/>' + _waves(318, 600, 170, 7, 9)
    s += '<path d="M0 190 Q60 96 150 126 Q220 92 292 150 L318 172 L318 270 L0 270Z" fill="url(#pf-grass)"/>'
    s += '<path d="M292 150 L318 172 L318 270 L262 270 Q280 214 292 150Z" fill="#8c8576"/><path d="M262 270 Q290 230 300 190 L318 200 L318 270Z" fill="#6b655a"/>'
    s += '<path d="M318 172 Q380 178 440 170 T600 172" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".7"/>'
    s += ''.join(_tree(x, y, h, '#2b6a4a') for x, y, h in [(30,170,24),(52,150,26),(84,124,24),(108,126,22),(188,126,24),(210,136,22),(240,150,22)])
    # lighthouse
    s += '<rect x="296" y="126" width="12" height="36" fill="#f6f2ea"/><rect x="296" y="140" width="12" height="6" fill="#b91c1c"/><path d="M293 126 L302 112 L311 126Z" fill="#b91c1c"/><rect x="298" y="118" width="8" height="8" fill="#ffe27a"/>'
    # fishing boat and a gull
    s += '<path d="M420 176 h66 l-11 15 h-44z" fill="#1d4ed8"/><rect x="442" y="162" width="24" height="14" fill="#f1f5f9"/><rect x="460" y="152" width="3" height="12" fill="#334155"/>'
    s += '<path d="M500 90 q8 -8 16 0 q8 -8 16 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
    s += _label(110, 196, 'Old, rounded hills') + _label(300, 96, 'Rocky coast') + _label(466, 232, 'Atlantic Ocean') + _label(462, 130, 'Fishing boat')
    return _wrap(s)

def arctic():
    s = ('<defs><linearGradient id="pf-arc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#20386a"/><stop offset=".55" stop-color="#6f8fc2"/><stop offset="1" stop-color="#f3dcb8"/></linearGradient></defs>')
    s += '<rect width="600" height="270" fill="url(#pf-arc)"/>'
    s += _sun(300, 104, 14) + '<g stroke="#fff3c4" stroke-opacity=".6" stroke-width="2" stroke-linecap="round">' + ''.join(f'<line x1="{300+int(34*c)}" y1="{104+int(34*sn)}" x2="{300+int(46*c)}" y2="{104+int(46*sn)}"/>' for c, sn in [(1,0),(.7,-.7),(0,-1),(-.7,-.7),(-1,0),(.7,.7),(-.7,.7)]) + '</g>'
    s += '<g stroke="#8be0b0" stroke-opacity=".5" stroke-width="6" fill="none" stroke-linecap="round"><path d="M40 52 q60 -34 130 -6"/><path d="M430 38 q60 -24 120 8"/></g>'
    s += '<rect x="0" y="130" width="600" height="140" fill="#c9d4cf"/>'
    s += '<path d="M0 130 Q150 118 300 128 T600 124 L600 150 L0 150Z" fill="#d7e0dc"/>'
    s += '<rect x="0" y="150" width="600" height="26" fill="#7d6f55"/><rect x="0" y="176" width="600" height="94" fill="#4b6b8c"/>'
    s += '<g fill="#8aa05a">' + ''.join(f'<circle cx="{x}" cy="{136 - (x % 5)}" r="{3 + x % 3}"/>' for x in range(14, 600, 30)) + '</g>'
    s += '<g fill="#b7c77c">' + ''.join(f'<circle cx="{x}" cy="{140 - (x % 4)}" r="2.2"/>' for x in range(28, 600, 44)) + '</g>'
    # frozen ground: ice wedges and crystals
    s += '<g stroke="#e8f3fb" stroke-opacity=".7" stroke-width="2" stroke-linecap="round">' + ''.join(f'<line x1="{x}" y1="186" x2="{x+16}" y2="{196 + (x % 3) * 8}"/>' for x in range(20, 590, 46)) + '</g>'
    s += '<g stroke="#9cc3e6" stroke-opacity=".55" stroke-width="3">' + ''.join(f'<path d="M{x} 176 l8 40 l8 -20 l8 44"/>' for x in (120, 300, 470)) + '</g>'
    # small caribou
    s += '<g fill="#6b5844" transform="translate(470 119)"><ellipse cx="0" cy="0" rx="12" ry="6"/><rect x="-9" y="3" width="2" height="9"/><rect x="5" y="3" width="2" height="9"/><circle cx="14" cy="-5" r="3.4"/><path d="M14 -8 l-3 -7 m3 7 l5 -7" stroke="#6b5844" stroke-width="1.6" fill="none"/></g>'
    s += _label(150, 104, 'No trees: tundra') + _label(300, 168, 'Active layer thaws in summer') + _label(300, 232, 'Permafrost: frozen for thousands of years') + _label(470, 100, 'Caribou', 'middle') + _label(90, 34, 'Midnight sun in summer', 'middle')
    return s

CAPTIONS = {
 'great-lakes': ('Cross-section: a Great Lake, flat lowland with a city and farms, and the Niagara Escarpment, where a river tumbles over hard rock', 'Low, flat land by the lakes. Then a long ridge, the Niagara Escarpment, where a river drops over hard rock at Niagara Falls.'),
 'cordillera': ('Cross-section: wet Pacific air rises over the coastal mountains, rains on the coast side, and leaves a dry valley before the Rockies', 'Wet ocean air climbs the mountains and drops its rain and snow. The valley behind them stays dry.'),
 'interior-plains': ('Cross-section: flat prairie with a grain elevator, a river valley and the badlands, on deep soil', 'Most of the south is flat with rich soil. Rivers and wind carve valleys and badlands.'),
 'canadian-shield': ('Cross-section: rocky hills with thin soil, forest and lakes in the hollows', 'Bare rock, thin soil and hollows full of water: the work of glaciers.'),
 'atlantic': ('Cross-section: rounded hills, a lighthouse on a rocky coast and a fishing boat at sea', 'Very old mountains, worn into rounded hills that run down to a rocky coast.'),
 'arctic': ('Cross-section of the ground in the Arctic: tundra plants, a thin layer that thaws, and permafrost below', 'Only the top layer of ground thaws. Underneath, it stays frozen.'),
}
BUILD = {'great-lakes': great_lakes, 'cordillera': cordillera, 'interior-plains': interior_plains, 'canadian-shield': canadian_shield, 'atlantic': atlantic, 'arctic': arctic}

def profile(slug):
    f = BUILD.get(slug)
    if not f:
        return ''
    label, cap = CAPTIONS[slug]
    body = f()
    if slug == 'arctic':
        body = DEFS + body
    return f'<figure class="rv rv-profile"><svg viewBox="0 0 600 270" role="img" aria-label="{e(label)}">{body}</svg><figcaption>{e(cap)}</figcaption></figure>'
