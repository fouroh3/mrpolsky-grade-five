"""Hero art and lesson cards for the Energy Resources unit. Drawn in code (no text, no digits).

Run: python3 tools/make_energy_art.py
"""
import math, random, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame

OUT = ROOT / 'site/assets/units/energy-resources'
OUT.mkdir(parents=True, exist_ok=True)

DEFS = ('<defs>'
        '<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7c2"/><stop offset=".45" stop-color="#fbbf24"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fef08a" stop-opacity=".95"/><stop offset="1" stop-color="#facc15" stop-opacity="0"/></radialGradient>'
        '</defs>')


def stars(n, x0, x1, y0, y1, seed):
    rnd = random.Random(seed)
    return ''.join(f'<circle cx="{rnd.uniform(x0, x1):.1f}" cy="{rnd.uniform(y0, y1):.1f}" r="{rnd.uniform(.5, 1.6):.2f}" fill="#fff" fill-opacity="{rnd.uniform(.3, .9):.2f}"/>' for _ in range(n))


def write(name, svg):
    (OUT / name).write_text(svg)


def sun(x, y, r):
    rays = ''.join(f'<path d="M{x + math.cos(a) * r * 1.3:.1f} {y + math.sin(a) * r * 1.3:.1f}L{x + math.cos(a) * r * 1.75:.1f} {y + math.sin(a) * r * 1.75:.1f}" stroke="#fbbf24" stroke-width="{max(3, r / 8):.1f}" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    return f'<circle cx="{x}" cy="{y}" r="{r * 2.4:.0f}" fill="url(#sun)"/>{rays}<circle cx="{x}" cy="{y}" r="{r}" fill="#fde68a"/>'


def turbine(x, y, h, rot=0, c='#e2e8f0'):
    s = f'<path d="M{x} {y}L{x - h * .03:.1f} {y + h}H{x + h * .03:.1f}Z" fill="{c}"/>'
    for k in range(3):
        a = math.radians(rot + k * 120 - 90)
        s += f'<path d="M{x} {y}L{x + math.cos(a - .09) * h * .5:.1f} {y + math.sin(a - .09) * h * .5:.1f}L{x + math.cos(a + .05) * h * .52:.1f} {y + math.sin(a + .05) * h * .52:.1f}Z" fill="{c}"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="{h * .035:.1f}" fill="{c}"/>'


def pylon(x, y, h, c='#94a3b8'):
    return (f'<path d="M{x - h * .22:.1f} {y + h}L{x} {y}L{x + h * .22:.1f} {y + h}M{x - h * .15:.1f} {y + h * .55:.1f}H{x + h * .15:.1f}M{x - h * .3:.1f} {y + h * .18:.1f}H{x + h * .3:.1f}'
            f'M{x - h * .1:.1f} {y + h * .78:.1f}L{x + h * .13:.1f} {y + h * .55:.1f}M{x + h * .1:.1f} {y + h * .78:.1f}L{x - h * .13:.1f} {y + h * .55:.1f}" stroke="{c}" stroke-width="3" fill="none" stroke-linejoin="round"/>')


def bolt(x, y, s=1.0, c='#fde047'):
    return f'<path d="M{x} {y}l{-16 * s:.0f} {34 * s:.0f}h{13 * s:.0f}l{-10 * s:.0f} {32 * s:.0f}l{34 * s:.0f} {-44 * s:.0f}h{-16 * s:.0f}l{14 * s:.0f} {-22 * s:.0f}z" fill="{c}" stroke="#f59e0b" stroke-width="2" stroke-linejoin="round"/>'


def panel(x, y, w, h):
    s = f'<path d="M{x} {y + h}l{w * .12:.1f} {-h}h{w * .88:.1f}l{-w * .12:.1f} {h}z" fill="#1e3a8a" stroke="#93c5fd" stroke-width="2"/>'
    for i in range(1, 4):
        s += f'<path d="M{x + w * .12 * (1 - i / 4) + w * .88 * 0:.1f} {y + h - h * i / 4 * 0:.1f}" />'
    s += ''.join(f'<path d="M{x + w * .12 * (1 - i / 4):.1f} {y + h * (1 - i / 4) * 0 + h * (i / 4) * 0:.1f}" />' for i in range(0))
    s += ''.join(f'<path d="M{x + w * .12 + w * .88 * i / 4:.1f} {y}L{x + w * .88 * i / 4:.1f} {y + h}" stroke="#93c5fd" stroke-width="1.5" stroke-opacity=".7"/>' for i in range(1, 4))
    s += ''.join(f'<path d="M{x + w * .12 * (1 - i / 3):.1f} {y + h * i / 3:.1f}h{w * .88:.1f}" stroke="#93c5fd" stroke-width="1.5" stroke-opacity=".7"/>' for i in range(1, 3))
    return s


def hero():
    p = [DEFS, stars(70, 700, 1600, 60, 260, 6)]
    p.append(sun(1480, 150, 46))
    # hills
    p.append('<path d="M640 430Q900 340 1150 400T1600 380V470H640Z" fill="#0f2a44"/><path d="M700 450Q1000 380 1300 430T1600 420V480H700Z" fill="#0b1f36"/>')
    # wind turbines
    for x, h, r in ((900, 200, 10), (1010, 250, 55), (1130, 170, 100), (1230, 220, 30)):
        p.append(turbine(x, 400 - h, h, r))
    # solar farm
    for i in range(4):
        p.append(panel(1290 + i * 70, 395, 60, 38))
    # pylons with wires
    for x in (760, 860):
        p.append(pylon(x, 270, 160))
    p.append('<path d="M760 288Q810 310 860 288T960 288" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    # glowing bolt and light bulb halo
    p.append('<circle cx="810" cy="130" r="90" fill="url(#glow)"/>')
    p.append(bolt(822, 84, 1.5))
    write('hero.svg', _frame(''.join(p), glow='#f59e0b'))


def card(name, inner, glow='#f59e0b', sky=('#07162b', '#16335c')):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'
           f'{DEFS}<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient>'
           f'<radialGradient id="g" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="{glow}" stop-opacity=".35"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
           f'<rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>{stars(30, 0, 480, 0, 100, hash(name) % 99)}{inner}</svg>')
    write(name, svg)


def bulb(x, y, r, lit=True):
    g = f'<circle cx="{x}" cy="{y}" r="{r * 2.2:.0f}" fill="url(#glow)"/>' if lit else ''
    return (g + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#fde047" if lit else "#cbd5e1"}" stroke="#f59e0b" stroke-width="3"/>'
            f'<path d="M{x - r * .45:.1f} {y + r * .9:.1f}h{r * .9:.1f}v{r * .6:.1f}h{-r * .9:.1f}z" fill="#94a3b8"/>'
            f'<path d="M{x - r * .3:.1f} {y + r * .5:.1f}l{r * .15:.1f} {-r * .5:.1f}l{r * .15:.1f} {r * .5:.1f}l{r * .15:.1f} {-r * .5:.1f}l{r * .15:.1f} {r * .5:.1f}" stroke="#92400e" stroke-width="2" fill="none"/>')


def cards():
    # 1 transformation: fire -> bulb with arrows (chemical -> heat/light -> ...)
    flame = '<path d="M90 160c-30 -20 -18 -50 0 -76c6 22 28 30 24 56c-2 12 -10 18 -24 20z" fill="#f97316"/><path d="M90 160c-14 -10 -8 -26 2 -38c4 12 14 16 12 28c-2 8 -6 10 -14 10z" fill="#fde047"/>'
    arrows = ''.join(f'<path d="M{150 + i * 120} 120h70" stroke="#fde047" stroke-width="5" stroke-linecap="round"/><path d="M{228 + i * 120} 120l-14 -10v20z" fill="#fde047"/>' for i in range(2))
    gen = '<circle cx="270" cy="120" r="36" fill="#3b82f6" stroke="#bfdbfe" stroke-width="3"/>' + bolt(272, 94, .7)
    card('lesson-1.svg', flame + arrows + gen + bulb(400, 110, 28), '#f59e0b')
    # 2 circuit: battery, wire loop, bulb, switch
    loop = '<path d="M90 70H390V170H90Z" stroke="#e2e8f0" stroke-width="6" fill="none" stroke-linejoin="round"/>'
    batt = '<rect x="60" y="100" width="60" height="40" rx="4" fill="#0b1226"/><path d="M82 88v64M98 96v48" stroke="#e2e8f0" stroke-width="6"/><path d="M82 120h-10M98 120h10" stroke="#e2e8f0" stroke-width="4"/>'
    sw = '<circle cx="190" cy="170" r="6" fill="#e2e8f0"/><circle cx="250" cy="170" r="6" fill="#e2e8f0"/><path d="M190 170L246 150" stroke="#fbbf24" stroke-width="5" stroke-linecap="round"/>'
    dots = ''.join(f'<circle cx="{x}" cy="70" r="5" fill="#a78bfa"/>' for x in range(130, 360, 36))
    card('lesson-2.svg', loop + batt + sw + dots + bulb(390, 120, 26), '#6366f1')
    # 3 magnet with field lines and nail with paperclips
    mag = '<path d="M120 60v90a40 40 0 0 0 80 0v-90h-30v90a10 10 0 0 1 -20 0v-90z" fill="#dc2626"/><path d="M120 60h30v30h-30z" fill="#dc2626"/><path d="M170 60h30v30h-30z" fill="#2563eb"/><path d="M120 60h30v24h-30zM170 60h30v24h-30z" fill="#e2e8f0"/>'
    mag = '<path d="M120 70v76a40 40 0 0 0 80 0v-76h-30v76a10 10 0 0 1 -20 0v-76z" fill="#cbd5e1"/><path d="M120 50h30v50h-30z" fill="#dc2626"/><path d="M170 50h30v50h-30z" fill="#2563eb"/>'
    field = ''.join(f'<path d="M{135} 48C{135 - 14 * i - 4} {16 - i * 6} {185 + 14 * i + 4} {16 - i * 6} 185 48" stroke="#bae6fd" stroke-opacity=".55" stroke-width="2.5" fill="none" stroke-linecap="round"/>' for i in range(1, 4))
    nail = '<rect x="290" y="122" width="150" height="14" rx="4" fill="#94a3b8"/><path d="M280 129h14" stroke="#94a3b8" stroke-width="3"/>'
    coil = ''.join(f'<path d="M{310 + i * 14} 112q8 17 0 34" stroke="#f59e0b" stroke-width="5" fill="none" stroke-linecap="round"/>' for i in range(8))
    clips = ''.join(f'<path d="M{286 - j * 6} {150 + j * 13}h14a5 5 0 0 0 0 -10h-18" stroke="#e2e8f0" stroke-width="2.5" fill="none"/>' for j in range(3))
    card('lesson-3.svg', mag + field + nail + coil + clips, '#ef4444')
    # 4 resources: turbines, solar, oil pumpjack
    inner = '<path d="M0 170Q120 150 240 168T480 160V220H0Z" fill="#14532d"/>' + sun(60, 50, 20)
    inner += ''.join(turbine(150 + i * 60, 150 - h, h, 20 + i * 35) for i, h in enumerate((90, 110, 80)))
    inner += panel(330, 148, 56, 30) + panel(396, 148, 56, 30)
    inner += '<path d="M410 90l16 -6l-5 -14l-14 6z" fill="#94a3b8"/>' if False else ''
    card('lesson-4.svg', inner, '#22c55e', ('#0b2a55', '#3b82c4'))
    # 5 saving energy: house with leak arrows and LED bulb
    house = '<path d="M130 100L240 40L350 100V190H130Z" fill="#334155" stroke="#94a3b8" stroke-width="3"/><path d="M110 104L240 32L370 104" stroke="#e2e8f0" stroke-width="7" fill="none" stroke-linecap="round"/>'
    win = '<rect x="170" y="120" width="44" height="40" fill="#fde68a"/><rect x="266" y="120" width="44" height="40" fill="#fde68a"/><rect x="228" y="140" width="24" height="50" fill="#92400e"/>'
    leaks = ''.join(f'<path d="M{x} {y}q10 -10 0 -20t0 -20" stroke="#f87171" stroke-width="4" fill="none" stroke-linecap="round" stroke-opacity=".8"/>' for x, y in ((150, 112), (330, 112), (240, 30)))
    card('lesson-5.svg', house + win + leaks + bulb(420, 60, 20) + '<path d="M60 170q20 -40 40 -10q-10 20 -40 10z" fill="#22c55e"/>', '#22c55e')


hero()
cards()
print('wrote', sorted(p.name for p in OUT.iterdir()))
