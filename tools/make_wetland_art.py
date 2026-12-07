"""Hero art and lesson cards for the Wetland Ecosystems unit. Drawn in code (no text, no digits).

Run: python3 tools/make_wetland_art.py
"""
import math, random, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame

OUT = ROOT / 'site/assets/units/wetland-ecosystems'
OUT.mkdir(parents=True, exist_ok=True)

DEFS = ('<defs>'
        '<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3b0"/><stop offset=".35" stop-color="#fbbf24"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a2236"/><stop offset=".55" stop-color="#14566a"/><stop offset="1" stop-color="#e9a94a"/></linearGradient>'
        '<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b6a73"/><stop offset=".25" stop-color="#0e3d4a"/><stop offset="1" stop-color="#071a26"/></linearGradient>'
        '<linearGradient id="mud" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a3d22"/><stop offset="1" stop-color="#2a1a0e"/></linearGradient>'
        '<linearGradient id="grs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4d8a3a"/><stop offset="1" stop-color="#1f4a22"/></linearGradient>'
        '<linearGradient id="stem" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb05a"/><stop offset="1" stop-color="#2f6a38"/></linearGradient>'
        '</defs>')


def write(name, svg):
    (OUT / name).write_text(svg)


def dots(n, x0, x1, y0, y1, seed, c='#fff'):
    rnd = random.Random(seed)
    return ''.join(f'<circle cx="{rnd.uniform(x0, x1):.1f}" cy="{rnd.uniform(y0, y1):.1f}" r="{rnd.uniform(.6, 1.6):.2f}" fill="{c}" fill-opacity="{rnd.uniform(.2, .6):.2f}"/>' for _ in range(n))


def cattail(x, y, h, lean=0, s=1.0, head=True):
    """One cattail: stem, brown sausage head, two leaf blades."""
    tx, ty = x + lean, y - h
    out = f'<path d="M{x} {y}Q{x + lean * .2:.1f} {y - h * .55:.1f} {tx:.1f} {ty:.1f}" stroke="url(#stem)" stroke-width="{3.2 * s:.1f}" fill="none" stroke-linecap="round"/>'
    for d in (-1, 1):
        out += (f'<path d="M{x} {y}Q{x + d * 26 * s + lean * .3:.1f} {y - h * .5:.1f} {x + d * 38 * s + lean * .5:.1f} {y - h * .8:.1f}'
                f'Q{x + d * 20 * s + lean * .2:.1f} {y - h * .45:.1f} {x + d * 3 * s} {y}Z" fill="#4f8f45" fill-opacity=".85"/>')
    if head:
        ang = math.degrees(math.atan2(lean, h)) * .8
        out += (f'<g transform="translate({tx:.1f} {ty:.1f}) rotate({ang:.0f})"><rect x="{-5 * s:.1f}" y="{-6 * s:.1f}" width="{10 * s:.1f}" height="{44 * s:.1f}" rx="{5 * s:.1f}" fill="#6b4226"/>'
                f'<rect x="{-3.5 * s:.1f}" y="{-5 * s:.1f}" width="{3 * s:.1f}" height="{42 * s:.1f}" rx="{1.5 * s:.1f}" fill="#9a6a3c" fill-opacity=".7"/>'
                f'<path d="M0 {-6 * s:.1f}V{-22 * s:.1f}" stroke="#a37b45" stroke-width="{1.6 * s:.1f}" stroke-linecap="round"/></g>')
    return out


def reed_clump(x, y, n, hmin, hmax, spread, seed, s=1.0, heads=.7):
    rnd = random.Random(seed)
    out = ''
    for _ in range(n):
        out += cattail(x + rnd.uniform(-spread, spread), y + rnd.uniform(-4, 4), rnd.uniform(hmin, hmax), rnd.uniform(-22, 22), s, rnd.random() < heads)
    return out


def blades(x, y, n, h, spread, seed, c='#2f6b3a', w=1.0):
    rnd = random.Random(seed)
    out = ''
    for _ in range(n):
        bx = x + rnd.uniform(-spread, spread); hh = h * rnd.uniform(.5, 1); l = rnd.uniform(-14, 14)
        out += f'<path d="M{bx - 2 * w:.1f} {y}Q{bx + l * .3:.1f} {y - hh * .6:.1f} {bx + l:.1f} {y - hh:.1f}Q{bx + 2 * w + l * .3:.1f} {y - hh * .5:.1f} {bx + 2 * w:.1f} {y}Z" fill="{c}" fill-opacity=".9"/>'
    return out


def ripples(x, y, n, r0, dr, ry=.28, c='#bfeeea', op=.5, w=1.8):
    return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r0 + i * dr:.0f}" ry="{(r0 + i * dr) * ry:.0f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{op * (1 - i / (n + .5)):.2f}"/>' for i in range(n))


def reflect(inner, wy, x0=0, x1=1600, depth=160, op=.22, uid='r'):
    return (f'<clipPath id="{uid}"><rect x="{x0}" y="{wy}" width="{x1 - x0}" height="{depth}"/></clipPath>'
            f'<g clip-path="url(#{uid})" opacity="{op}"><g transform="translate(0 {2 * wy}) scale(1 -1)">{inner}</g></g>')


def glint(cx, wy, n, w, seed, c='#fde68a', spread=120, depth=90):
    rnd = random.Random(seed)
    out = ''
    for i in range(n):
        y = wy + 6 + i * depth / n
        ww = rnd.uniform(.4, 1) * w * (1 - i / (n * 1.3))
        x = cx + rnd.uniform(-spread, spread) * (i / n + .2)
        out += f'<rect x="{x - ww / 2:.1f}" y="{y:.1f}" width="{ww:.1f}" height="2.4" rx="1.2" fill="{c}" fill-opacity="{.7 - i * .5 / n:.2f}"/>'
    return out


def mallard(x, y, s=1.0, flip=1, hen=False):
    """Mallard floating, facing right (flip=-1 faces left). x,y is the waterline centre."""
    if hen:
        body, head, chest = '#8a6a48', '#a9835a', '#7a5a3c'
    else:
        body, head, chest = '#9aa0a6', '#1f8a62', '#7a3f27'
    g = (f'<g transform="translate({x} {y}) scale({s * flip} {s})">'
         f'<path d="M-34 -2C-30 -14 -8 -16 6 -13C16 -11 22 -9 26 -6C26 4 12 8 -4 8C-22 8 -34 4 -34 -2Z" fill="{body}"/>'
         f'<path d="M-34 -2C-38 -8 -42 -14 -44 -17C-36 -16 -30 -13 -26 -10Z" fill="#2d2f36"/>'
         f'<path d="M12 -10C20 -10 26 -8 27 -3C24 3 14 6 6 6C10 0 12 -5 12 -10Z" fill="{chest}"/>'
         f'<path d="M-20 -6C-10 -12 4 -10 12 -6C2 -2 -10 -2 -20 -6Z" fill="#fff" fill-opacity=".18"/>'
         f'<path d="M22 -8C26 -14 28 -20 28 -24" stroke="{head}" stroke-width="9" stroke-linecap="round" fill="none"/>'
         f'<circle cx="30" cy="-26" r="9" fill="{head}"/>'
         + ('' if hen else '<rect x="24" y="-14" width="9" height="2.6" rx="1.3" fill="#f5f5f4"/>')
         + f'<path d="M37 -28C46 -28 50 -25 49 -22C44 -21 38 -22 36 -23Z" fill="{"#d98a3a" if hen else "#f4c430"}"/>'
         '<circle cx="32" cy="-28" r="1.5" fill="#0b1a2e"/></g>')
    return g


def mallard_flying(x, y, s=1.0, flip=1, up=0):
    """Duck taking off, wings raised."""
    return (f'<g transform="translate({x} {y}) rotate({up}) scale({s * flip} {s})">'
            '<path d="M-30 4C-26 -6 -6 -10 10 -8C22 -6 28 -2 30 2C22 8 0 10 -14 9C-24 8 -30 7 -30 4Z" fill="#8b9096"/>'
            '<path d="M-30 4L-44 -2L-34 8Z" fill="#2d2f36"/>'
            '<path d="M22 0C28 -6 32 -10 34 -14" stroke="#1f8a62" stroke-width="8" stroke-linecap="round" fill="none"/>'
            '<circle cx="36" cy="-17" r="8" fill="#1f8a62"/><path d="M42 -19C51 -19 54 -16 53 -13C48 -12 43 -13 41 -14Z" fill="#f4c430"/>'
            '<circle cx="38" cy="-19" r="1.4" fill="#0b1a2e"/>'
            '<path d="M-6 -6C-14 -22 -22 -40 -20 -58C-8 -50 4 -32 8 -8Z" fill="#6d747b"/>'
            '<path d="M-6 -6C-12 -20 -18 -34 -16 -48C-10 -36 -2 -22 2 -8Z" fill="#fff" fill-opacity=".12"/>'
            '<path d="M-2 -6C14 -22 30 -34 44 -40C40 -22 24 -6 8 -4Z" fill="#7b8289"/>'
            '<path d="M18 -20C26 -26 34 -32 40 -37" stroke="#2b6aa8" stroke-width="3" stroke-linecap="round" fill="none"/></g>')


def heron(x, y, s=1.0, flip=1, fill='#0a1c2a'):
    """Great blue heron silhouette standing in water, facing right. x,y = feet."""
    return (f'<g transform="translate({x} {y}) scale({s * flip} {s})" fill="{fill}" stroke="{fill}" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M-6 0L-8 -62M8 0L10 -58" stroke-width="2.6" fill="none"/>'
            '<path d="M-26 -84C-22 -112 6 -118 24 -104C30 -96 28 -80 14 -72C0 -64 -18 -66 -26 -84Z" stroke="none"/>'
            '<path d="M-26 -84C-38 -88 -52 -86 -60 -80C-48 -80 -38 -76 -28 -72Z" stroke="none"/>'
            '<path d="M18 -102C34 -108 36 -126 24 -136C14 -144 20 -156 30 -158" stroke-width="6" fill="none"/>'
            '<ellipse cx="33" cy="-160" rx="8" ry="6" stroke="none"/>'
            '<path d="M38 -161L74 -157L40 -155Z" stroke="none"/>'
            '<path d="M22 -150C14 -162 8 -168 0 -170" stroke-width="2" fill="none"/>'
            '<circle cx="36" cy="-161" r="1.4" fill="#f4c430" stroke="none"/></g>')


def dragonfly(x, y, s=1.0, rot=0, body='#2dd4bf', wing='#cffafe'):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<g fill="{wing}" fill-opacity=".35" stroke="{wing}" stroke-opacity=".8" stroke-width="1">'
            '<ellipse cx="-4" cy="-17" rx="6" ry="22" transform="rotate(-70 -4 -17)"/><ellipse cx="10" cy="-17" rx="6" ry="22" transform="rotate(-100 10 -17)"/>'
            '<ellipse cx="-4" cy="17" rx="6" ry="22" transform="rotate(70 -4 17)"/><ellipse cx="10" cy="17" rx="6" ry="22" transform="rotate(100 10 17)"/></g>'
            f'<path d="M-46 0L12 0" stroke="{body}" stroke-width="3.6" stroke-linecap="round"/>'
            f'<path d="M-46 0L-14 0" stroke="#0f766e" stroke-width="3.6" stroke-dasharray="4 4"/>'
            f'<ellipse cx="9" cy="0" rx="6" ry="4.6" fill="{body}"/><circle cx="19" cy="0" r="5.4" fill="#0f766e"/>'
            '<circle cx="22" cy="-2.6" r="2" fill="#fde68a"/><circle cx="22" cy="2.6" r="2" fill="#fde68a"/></g>')


def sun_glow(cx, cy, r, c='#fbbf24'):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r * 3.2}" fill="url(#sun)" fill-opacity=".45"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 1.7}" fill="url(#sun)" fill-opacity=".8"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff0b3"/>')


def far_hills(y, x0, x1, seed, c='#0d3a45', h=26):
    rnd = random.Random(seed)
    pts = [f'M{x0} {y}']
    x = x0
    while x < x1:
        x += rnd.uniform(60, 120)
        pts.append(f'L{x:.0f} {y - rnd.uniform(4, h):.0f}')
    pts.append(f'L{x1} {y}Z')
    return f'<path d="{" ".join(pts)}" fill="{c}" fill-opacity=".8" stroke-linejoin="round"/>'


def hero():
    WY = 340
    sky = f'<rect x="400" y="0" width="1200" height="{WY}" fill="url(#sky)"/>'
    sunx = 1200
    water = f'<rect x="400" y="{WY}" width="1200" height="{520 - WY}" fill="url(#wat)"/>'
    bg_reeds = reed_clump(1470, WY + 6, 9, 150, 230, 90, 3, 1.1, .8) + reed_clump(780, WY + 4, 6, 110, 170, 50, 8, .9, .8)
    front_l = reed_clump(740, 470, 9, 190, 290, 56, 11, 1.5, .9)
    front_r = reed_clump(1540, 480, 8, 170, 270, 50, 21, 1.4, .9)
    p = [DEFS, dots(60, 700, 1600, 20, 260, 4), sky,
         sun_glow(sunx, WY - 4, 42),
         far_hills(WY, 400, 1600, 5, '#0a2f3d', 20),
         '<path d="M400 {0}H1600V{1}H400Z" fill="#f0b350" fill-opacity=".18"/>'.format(WY - 16, WY),
         water, glint(sunx, WY, 16, 150, 2),
         '<ellipse cx="1200" cy="{0}" rx="150" ry="10" fill="#fbbf24" fill-opacity=".25"/>'.format(WY + 4)]
    # heron on the far bank, standing in the shallows
    heron_g = heron(1010, WY + 30, 1.0)
    p.append(bg_reeds)
    p.append(heron_g)
    # mallard pair in the middle of the pond
    ducks = mallard(1190, 404, 1.7, 1) + mallard(1330, 428, 1.45, -1, hen=True)
    p.append(ripples(1190, 410, 4, 66, 34, .26))
    p.append(ripples(1330, 434, 3, 58, 30, .26))
    p.append(reflect(bg_reeds + heron_g, WY, 400, 1600, 150, .28, 'rf1'))
    p.append(ducks)
    p.append(ripples(960, 452, 4, 50, 30, .22, op=.35))
    p.append(front_l + front_r)
    p.append(dragonfly(1120, 120, 1.6, -12))
    p.append(dragonfly(1420, 120, .9, 18, '#a5f3fc', '#e0f2fe'))
    p.append('<g fill="#04121c" fill-opacity=".55"><path d="M0 520Q300 480 700 505Q1200 530 1600 505V520Z"/></g>')
    write('hero.svg', _frame(''.join(p), glow='#f59e0b'))


def card(name, inner, sky=('#0a2236', '#1d6070', '#e9a94a'), glow='#fbbf24', gx=.5, gy=.6):
    n = sum(map(ord, name))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'
           f'{DEFS}<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset=".6" stop-color="{sky[1]}"/><stop offset="1" stop-color="{sky[2]}"/></linearGradient>'
           f'<radialGradient id="g" cx="{gx}" cy="{gy}" r=".6"><stop offset="0" stop-color="{glow}" stop-opacity=".4"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
           f'<rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>{dots(24, 0, 480, 0, 90, n)}{inner}</svg>')
    write(name, svg)


def water_band(y, h=220):
    return f'<rect x="0" y="{y}" width="480" height="{h - y + 10}" fill="url(#wat)"/>'


def cards():
    # 1 what is a wetland: cross-section, upland grass | cattails | water | mud
    WY = 118
    reeds = reed_clump(150, WY + 8, 5, 62, 100, 34, 5, .75, .9) + reed_clump(240, WY + 6, 4, 55, 88, 26, 9, .7, .9)
    inner = (sun_glow(400, 92, 14) + far_hills(100, 0, 480, 3, '#0a3340', 14)
             + f'<rect x="0" y="{WY}" width="480" height="102" fill="url(#wat)"/>'
             + glint(400, WY, 8, 70, 6, spread=50, depth=40)
             # mud cross section below
             + '<path d="M0 168C80 156 160 170 250 164C340 158 400 150 480 156V220H0Z" fill="url(#mud)"/>'
             + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.1f}" fill="#8a6338" fill-opacity=".45"/>' for x, y, r in ((50, 196, 7), (120, 205, 5), (210, 192, 8), (300, 200, 6), (380, 188, 7), (440, 206, 5)))
             + ''.join(f'<path d="M{x} 168Q{x + dx * .4:.0f} {184 + abs(dx) * .1:.0f} {x + dx} {204}" stroke="#d6b27a" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-opacity=".7"/>' for x in (150, 240) for dx in (-26, -9, 10, 28))
             # upland grass bank on the left and right
             + f'<path d="M0 {WY - 6}C40 {WY - 8} 70 {WY + 6} 96 {WY + 30}C110 {WY + 42} 110 {WY + 46} 100 {WY + 50}L0 {WY + 52}Z" fill="url(#grs)"/>'
             + f'<path d="M480 {WY - 12}C440 {WY - 10} 420 {WY + 6} 400 {WY + 30}L396 {WY + 50}L480 {WY + 52}Z" fill="url(#grs)"/>'
             + blades(30, WY - 2, 12, 26, 28, 1, '#5aa34a', .9) + blades(450, WY - 6, 10, 24, 24, 2, '#5aa34a', .9)
             + reeds + reflect(reeds, WY + 6, 0, 480, 40, .2, 'rc1')
             + '<path d="M0 168C80 156 160 170 250 164C340 158 400 150 480 156" stroke="#f0c987" stroke-opacity=".35" stroke-width="2" fill="none"/>'
             + dragonfly(330, 52, .7, 8)
             + ripples(320, 142, 3, 20, 14, .25, op=.4, w=1.4))
    card('lesson-1.svg', inner)

    # 2 food web chain
    WY = 150
    algae = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.1f}" fill="#5fcf6f" fill-opacity=".85"/>' for x, y, r in ((46, 128, 14), (66, 138, 12), (36, 144, 11), (82, 126, 8), (58, 118, 7)))
    algae += '<path d="M24 160Q40 150 52 160T82 160" stroke="#34d399" stroke-width="3" fill="none"/>'
    tad = ('<g fill="#7fae6a" stroke="#c9e8b0" stroke-width="1.5"><ellipse cx="164" cy="136" rx="14" ry="10"/><path d="M152 136Q130 126 122 140Q132 148 152 141Z"/></g><circle cx="171" cy="132" r="2" fill="#fbbf24"/>')
    df = dragonfly(276, 96, 1.25, 0)
    hr = heron(414, 180, .75)
    arrows = ''.join(f'<path d="M{x} {y}H{x + 26}" stroke="#fde68a" stroke-width="3.5" stroke-linecap="round"/><path d="M{x + 34} {y}L{x + 22} {y - 8}V{y + 8}Z" fill="#fde68a"/>' for x, y in ((92, 142), (190, 128), (322, 110)))
    inner = (sun_glow(240, 70, 12) + far_hills(WY - 6, 0, 480, 7, '#0a3340', 12) + water_band(WY) + glint(240, WY, 8, 80, 3, spread=100, depth=50)
             + blades(10, 190, 8, 40, 14, 3) + blades(470, 200, 8, 46, 14, 4)
             + algae + tad + ripples(164, 150, 2, 18, 12, .3, op=.35) + df + hr + arrows
             + '<ellipse cx="410" cy="182" rx="26" ry="5" fill="none" stroke="#bfeeea" stroke-opacity=".4" stroke-width="1.6"/>')
    card('lesson-2.svg', inner, gx=.5, gy=.4)

    # 3 adaptations: webbed foot, cattail air tubes, frog
    WY = 140
    foot = ('<g transform="translate(86 104)"><path d="M0 -52V-6" stroke="#e8923a" stroke-width="6" stroke-linecap="round" fill="none"/>'
            '<path d="M0 -6L-46 34Q-34 40 -24 36Q-14 46 0 48Q14 46 24 36Q34 40 46 34Z" fill="#f2a54a" stroke="#e8923a" stroke-width="3" stroke-linejoin="round"/>'
            '<path d="M0 -6L-46 34M0 -6L0 48M0 -6L46 34" stroke="#b8651c" stroke-width="4" stroke-linecap="round" fill="none"/>'
            '<path d="M-24 16L-18 30M24 16L18 30M-8 20V38M8 20V38" stroke="#fde4b5" stroke-opacity=".45" stroke-width="2" stroke-linecap="round"/></g>')
    tubes = ('<g transform="translate(240 112)"><rect x="-22" y="-82" width="44" height="130" rx="20" fill="#2f6a38" stroke="#7fc77a" stroke-width="2.5"/>'
             '<ellipse cx="0" cy="-12" rx="22" ry="11" fill="#14331f"/>'
             + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="5" fill="#cffafe" fill-opacity=".85"/>' for x, y in ((-10, -14), (0, -10), (10, -14), (-5, -6), (6, -5)))
             + '</g>')
    bub = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0f7ff" fill-opacity=".8"/>' for x, y, r in ((240, 60, 4), (250, 44, 3), (232, 34, 5), (244, 22, 3)))
    roots = ''.join(f'<path d="M240 160Q{240 + d * .5:.0f} {180 + abs(d) * .1:.0f} {240 + d} 208" stroke="#d6b27a" stroke-width="2.4" fill="none" stroke-linecap="round"/>' for d in (-40, -18, 14, 38))
    frog = ('<g transform="translate(386 142)"><path d="M-44 20Q-40 -10 -4 -14Q30 -16 40 6Q44 18 30 20Q18 12 0 14Q-20 14 -26 22Z" fill="#3f9a4c"/>'
            '<path d="M-44 20Q-60 8 -54 -6Q-42 -8 -30 8Z" fill="#2f7a3c"/>'
            '<path d="M-40 22L-70 30L-40 30Z" fill="#2f7a3c"/>'
            '<path d="M28 4Q50 -2 56 12Q58 22 38 20Z" fill="#3f9a4c"/>'
            '<circle cx="40" cy="-4" r="9" fill="#3f9a4c"/><circle cx="40" cy="-8" r="5" fill="#fde68a"/><circle cx="41" cy="-8" r="2.2" fill="#0b1a2e"/>'
            '<path d="M20 20Q30 28 44 30" stroke="#2f7a3c" stroke-width="5" stroke-linecap="round" fill="none"/>'
            '<ellipse cx="-8" cy="6" rx="14" ry="4" fill="#fff" fill-opacity=".14"/></g>')
    inner = (sun_glow(60, 60, 10, ) + far_hills(WY - 6, 0, 480, 9, '#0a3340', 12) + water_band(WY)
             + '<path d="M0 160C100 150 200 168 300 160C380 154 440 158 480 156V220H0Z" fill="url(#mud)"/>'
             + roots + foot + tubes + bub + frog + blades(300, 142, 8, 40, 30, 5) + blades(450, 142, 6, 38, 20, 6)
             + ripples(84, 160, 2, 30, 18, .22, op=.35, w=1.4) + ripples(386, 176, 2, 44, 18, .2, op=.3, w=1.4))
    card('lesson-3.svg', inner, gx=.12, gy=.3)

    # 4 sponge and filter: rain into basin, clear water out
    rain = ''.join(f'<path d="M{x} {y}l-5 14" stroke="#cfe9ff" stroke-opacity=".7" stroke-width="2" stroke-linecap="round"/>' for x, y in [(random.Random(5).uniform(30, 300), 0)] and [(30 + i * 24 + (i % 3) * 7, 14 + (i * 37) % 70) for i in range(14)])
    clouds = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#2a4a63" fill-opacity=".9"/>' for x, y, rx, ry in ((80, 14, 70, 18), (160, 8, 60, 16), (230, 16, 60, 16), (40, 22, 40, 12), (300, 12, 40, 12)))
    basin_x0, basin_x1 = 60, 330
    mud = ('<path d="M0 118C40 118 56 150 90 176C130 198 260 198 300 176C330 160 346 124 380 124H480V220H0Z" fill="url(#mud)"/>'
           + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.1f}" fill="#120a04" fill-opacity=".7"/>' for x, y, r in ((100, 196, 6), (140, 206, 7), (190, 200, 6), (240, 206, 7), (280, 194, 5), (120, 182, 4), (170, 188, 5), (260, 186, 4), (60, 160, 4), (330, 160, 4))))
    water = '<path d="M72 144C90 150 110 168 130 172C180 178 220 178 262 172C284 166 300 152 316 142C250 148 140 148 72 144Z" fill="#2a8c98" fill-opacity=".8"/>'
    stream = ('<path d="M330 150C360 152 380 140 400 152C430 168 450 150 480 160V176C450 166 430 184 400 170C380 160 360 170 330 164Z" fill="#8ee6e8" fill-opacity=".85"/>'
              '<path d="M345 156C370 156 390 150 410 160C430 170 450 160 470 166" stroke="#ffffff" stroke-opacity=".6" stroke-width="2" fill="none"/>')
    reeds = reed_clump(130, 168, 4, 60, 92, 30, 4, .7, .9) + reed_clump(240, 170, 3, 55, 80, 24, 6, .65, .9)
    drops = ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#cfe9ff" fill-opacity=".7"/>' for x, y in ((420, 176), (440, 182), (405, 186)))
    inner = (f'<rect width="480" height="130" fill="#0b1c2b" fill-opacity=".35"/>' + clouds + rain + '<g transform="translate(100 -4)">' + rain + '</g><g transform="translate(200 14)">' + rain + '</g>'
             + mud + water + reeds + stream + drops
             + '<g stroke="#fff" stroke-opacity=".5" fill="none" stroke-width="1.4">' + ripples(190, 168, 3, 14, 12, .25, '#fff', .6, 1.4) + '</g>'
             + '<path d="M0 118H60M380 124H480" stroke="#4d8a3a" stroke-width="6"/>' + blades(30, 118, 8, 22, 26, 2, '#4d8a3a') + blades(440, 124, 8, 22, 26, 3, '#4d8a3a'))
    card('lesson-4.svg', inner, sky=('#0b1c2b', '#16384d', '#2c6377'), glow='#7dd3fc', gx=.4, gy=.2)

    # 5 save the wetlands: small sun, duck taking off, hand-planted cattail, field edge
    WY = 134
    field = (f'<path d="M300 {WY - 4}C360 {WY - 10} 420 {WY - 12} 480 {WY - 12}V220H430C380 214 330 190 300 {WY + 16}Z" fill="url(#mud)"/>'
             f'<path d="M300 {WY - 4}C360 {WY - 10} 420 {WY - 12} 480 {WY - 12}V{WY + 30}C420 {WY + 30} 340 {WY + 28} 308 {WY + 18}Z" fill="#c9962f"/>'
             + ''.join(f'<path d="M{310 + i * 20} {WY + 26}L{330 + i * 26} {WY - 10}" stroke="#a6761d" stroke-width="2" stroke-opacity=".7"/>' for i in range(7))
             + ''.join(f'<path d="M{x} {WY - 8}V{WY - 34}" stroke="#4a3320" stroke-width="3"/>' for x in (340, 410, 470)) + f'<path d="M340 {WY - 30}H470M340 {WY - 22}H470" stroke="#4a3320" stroke-width="1.6"/>')
    planted = ('<g transform="translate(120 170)"><path d="M-30 14Q-14 -2 0 -4Q14 -2 30 14Z" fill="#4a2f18"/><path d="M-16 12Q0 0 16 12" stroke="#7a5532" stroke-width="2" fill="none"/>'
               + cattail(0, -2, 60, 4, .55) + '</g>')
    inner = (sun_glow(170, 92, 16) + far_hills(WY - 4, 0, 300, 12, '#0a3340', 10) + water_band(WY) + glint(170, WY, 12, 100, 8, spread=70, depth=60)
             + field + reed_clump(40, WY + 28, 5, 70, 110, 30, 12, .8, .9) + blades(280, WY + 24, 6, 30, 16, 5)
             + ripples(230, 168, 4, 24, 22, .24, op=.5)
             + mallard_flying(250, 84, .95, 1, -10)
             + '<path d="M180 150l-30 8M190 158l-36 14" stroke="#bfeeea" stroke-opacity=".5" stroke-width="1.6" stroke-linecap="round"/>'
             + planted + dragonfly(60, 70, .6, -8))
    card('lesson-5.svg', inner, sky=('#0a2236', '#1f6b7a', '#f0b350'), gx=.5, gy=.5)


hero()
cards()
print('wrote', sorted(p.name for p in OUT.iterdir()))
