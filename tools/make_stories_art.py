"""Hero art and lesson cards for Stories of Canada. Drawn in code (no text, no digits).
Run: python3 tools/make_stories_art.py"""
import math, random, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/stories-of-canada'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)

def mountains(y, h, col, seed, n=7, x0=0, x1=1600, snow=True):
    r = random.Random(seed); pts = [f'{x0},{y + h}']; caps = ''
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    for i, x in enumerate(xs):
        px = x + r.uniform(-40, 40); py = y + r.uniform(0, h * .5)
        pts += [f'{x - (x1 - x0) / n * .5:.0f},{y + h * .75:.0f}', f'{px:.0f},{py:.0f}']
        if snow: caps += f'<path d="M{px - 26:.0f} {py + 30:.0f}L{px:.0f} {py:.0f}L{px + 26:.0f} {py + 30:.0f}l-12 -7l-8 9l-6 -9z" fill="#fff" fill-opacity=".85"/>'
    pts.append(f'{x1},{y + h}')
    return f'<polygon points="{" ".join(pts)}" fill="{col}"/>{caps}'

def sun(x, y, r, c='#fde68a'):
    return f'<circle cx="{x}" cy="{y}" r="{r * 2.6}" fill="{c}" fill-opacity=".16"/><circle cx="{x}" cy="{y}" r="{r * 1.6}" fill="{c}" fill-opacity=".28"/><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'

def train(x, y, s=1.0, car=3):
    p = f'<g transform="translate({x} {y}) scale({s})">'
    p += '<rect x="0" y="-22" width="64" height="26" rx="4" fill="#1f2937"/><rect x="40" y="-38" width="22" height="16" fill="#111827"/><rect x="6" y="-34" width="10" height="14" fill="#111827"/><circle cx="14" cy="-38" r="6" fill="#9ca3af" fill-opacity=".6"/><circle cx="10" cy="-50" r="8" fill="#e5e7eb" fill-opacity=".5"/>'
    p += '<path d="M64 -8l14 12h-14z" fill="#991b1b"/>'
    for cx in (12, 32, 52): p += f'<circle cx="{cx}" cy="6" r="7" fill="#374151" stroke="#9ca3af" stroke-width="1.5"/>'
    for i in range(car):
        ox = -74 * (i + 1)
        p += f'<rect x="{ox}" y="-24" width="68" height="28" rx="3" fill="#b91c1c"/><rect x="{ox + 6}" y="-18" width="12" height="9" fill="#fde68a"/><rect x="{ox + 24}" y="-18" width="12" height="9" fill="#fde68a"/><rect x="{ox + 42}" y="-18" width="12" height="9" fill="#fde68a"/><circle cx="{ox + 14}" cy="6" r="6" fill="#374151"/><circle cx="{ox + 54}" cy="6" r="6" fill="#374151"/>'
    return p + '</g>'

def rails(y, x0=0, x1=1600, tilt=0):
    p = f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="10" fill="#3f2f1f"/>'
    for x in range(x0, x1, 26): p += f'<rect x="{x}" y="{y - 2}" width="9" height="14" fill="#5b4527"/>'
    return p + f'<rect x="{x0}" y="{y - 4}" width="{x1 - x0}" height="3" fill="#9ca3af"/>'

def wheat(x0, x1, y, seed, col='#d4a537'):
    r = random.Random(seed)
    return ''.join(f'<path d="M{x:.0f} {y + 20}q{r.uniform(-4, 4):.0f} -{r.uniform(18, 34):.0f} {r.uniform(-6, 6):.0f} -{r.uniform(34, 52):.0f}" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>' for x in (x0 + (x1 - x0) * i / 60 for i in range(60)))

def hero():
    p = [sun(1180, 190, 44, '#fbbf24'), mountains(190, 210, '#1e3a5f', 1, 8, 400, 1600), mountains(250, 190, '#2b4f7e', 2, 9, 300, 1600),
         '<rect x="0" y="400" width="1600" height="130" fill="#6b4b22"/><rect x="0" y="382" width="1600" height="30" fill="#8c6a2b" fill-opacity=".7"/>',
         wheat(300, 1600, 420, 3, '#d9a93a'), rails(452, 0, 1600), train(1180, 456, 1.35, 4)]
    for i in range(8):
        x = 360 + i * 150
        p.append(f'<path d="M{x} 456V360M{x - 18} 372h36" stroke="#1f1a14" stroke-width="5"/>')
    p.append('<path d="M342 372Q435 396 510 372T660 372T810 372T960 372" stroke="#1f1a14" stroke-width="1.5" fill="none" opacity=".7"/>')
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#f59e0b'))

def card(name, inner, sky=('#14315c', '#f59e0b')):
    (OUT / 'cards' / name).write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'
        f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')

def cards():
    # Canada becomes a country: a flag-less map of joining shapes: sun over a river and a parliament-like hill
    card('canada-becomes-a-country.svg', sun(380, 60, 20) + '<path d="M0 170Q120 130 240 160T480 150V220H0z" fill="#1d4f8a"/><path d="M0 190Q150 160 300 185T480 175V220H0z" fill="#2b6cb0"/>'
         '<rect x="150" y="80" width="14" height="80" fill="#8a7556"/><rect x="190" y="80" width="14" height="80" fill="#8a7556"/><rect x="170" y="70" width="14" height="90" fill="#a58c64"/><rect x="140" y="104" width="76" height="56" fill="#b59c73"/><path d="M134 104L178 62L222 104z" fill="#2f7d6d"/><path d="M178 62V40" stroke="#e5e7eb" stroke-width="3"/>')
    # railway
    card('building-the-railway.svg', sun(90, 66, 18, '#fde68a') + mountains(80, 90, '#2b4f7e', 4, 5, 0, 480) + '<rect y="150" width="480" height="70" fill="#6b4b22"/>' + rails(168, 0, 480) + train(330, 170, .8, 1))
    # mounties: horse rider silhouettes on prairie
    rid = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="26" ry="12" fill="#3b2a1a"/><rect x="-22" y="6" width="5" height="22" fill="#3b2a1a"/><rect x="14" y="6" width="5" height="22" fill="#3b2a1a"/>'
        '<path d="M22 -4l16 -16l6 6l-12 18z" fill="#3b2a1a"/><rect x="-6" y="-30" width="12" height="22" rx="4" fill="#b91c1c"/><circle cx="0" cy="-36" r="6" fill="#e2b48c"/><rect x="-9" y="-44" width="18" height="4" fill="#5b3a1a"/><rect x="-5" y="-50" width="10" height="6" fill="#5b3a1a"/></g>')
    card('the-march-west.svg', sun(380, 82, 22, '#fcd34d') + '<rect y="130" width="480" height="90" fill="#b08d3c"/><path d="M0 130Q120 112 240 126T480 120V140H0z" fill="#c9a24a"/>' + rid(120, 170, 1.1) + rid(230, 182, .9) + rid(330, 166, .8), sky=('#3a5a8c', '#f5c47a'))
    # settlers: sod house, plough field, sun
    card('settling-the-west.svg', sun(100, 56, 20, '#fde68a') + '<rect y="140" width="480" height="80" fill="#8fae52"/>' + wheat(0, 480, 140, 7, '#d9a93a') + '<path d="M290 150q50 -64 100 0z" fill="#7a5c34"/><rect x="326" y="124" width="22" height="26" fill="#3b2a15"/><path d="M0 190h480" stroke="#6b4b2a" stroke-width="12" opacity=".5"/>' + '<path d="M60 200h110M50 188h110" stroke="#6b4b2a" stroke-width="6" stroke-linecap="round"/>', sky=('#5aa9e0', '#fcefc0'))
    # famous five: five circles on a stage with a gavel/scales
    card('the-famous-five.svg', ''.join(f'<circle cx="{110 + i * 65}" cy="104" r="26" fill="{c}"/><path d="M{84 + i * 65} 170q26 -50 52 0z" fill="{c}"/>' for i, c in enumerate(['#be123c', '#1464ed', '#0f766e', '#b45309', '#7c3aed']))
         + '<rect x="0" y="170" width="480" height="50" fill="#3b2a50"/><rect x="190" y="30" width="100" height="6" rx="3" fill="#fde68a"/><path d="M240 36v-18M200 36l-14 24h28zM280 36l-14 24h28z" stroke="#fde68a" stroke-width="3" fill="#fde68a" fill-opacity=".4"/>', sky=('#241a46', '#7a3d6b'))
    # votes: ballot box with a rising set of hands/steps
    card('votes-for-everyone.svg', '<rect x="150" y="100" width="180" height="90" rx="8" fill="#1d4f8a"/><rect x="150" y="100" width="180" height="16" fill="#163e6e"/><rect x="215" y="106" width="50" height="6" rx="3" fill="#0b1a2e"/><path d="M240 20v70M214 64l26 26l26 -26" stroke="#fde68a" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         + ''.join(f'<rect x="{40 + i * 14}" y="{190 - (i + 1) * 18}" width="12" height="{(i + 1) * 18}" fill="{c}"/>' for i, c in enumerate(['#1464ed', '#be123c', '#b45309', '#0f766e', '#7c3aed', '#0e7490'])), sky=('#0f2a44', '#2f6fb0'))
    # almost not Canada: a ballot box tipping on a narrow ridge, two dials
    card('almost-not-canada.svg', sun(400, 56, 18, '#fde68a') + '<path d="M0 190Q120 150 240 176T480 160V220H0z" fill="#1d4f8a"/><path d="M180 176L240 120L300 176z" fill="#475569"/>'
         '<g transform="rotate(-12 240 108)"><rect x="196" y="64" width="88" height="48" rx="6" fill="#be123c"/><rect x="196" y="64" width="88" height="10" fill="#9f1239"/><rect x="226" y="68" width="28" height="4" rx="2" fill="#0b1a2e"/></g>'
         '<path d="M104 70l18 18M122 70l-18 18" stroke="#fde68a" stroke-width="7" stroke-linecap="round"/><path d="M356 80l10 10l20 -22" stroke="#86efac" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>', sky=('#241a46', '#c2410c'))
    # pig war: a pig on a small island between two ships
    ship = lambda x, y, c: (f'<g transform="translate({x} {y})"><path d="M-46 0h92l-14 20h-64z" fill="#3b2a1a"/><path d="M0 -4V-62" stroke="#3b2a1a" stroke-width="4"/><path d="M4 -58l34 40h-34z" fill="{c}"/><path d="M-4 -52l-26 34h26z" fill="{c}" fill-opacity=".85"/></g>')
    card('the-pig-war.svg', sun(240, 50, 16, '#fde68a') + '<rect y="150" width="480" height="70" fill="#1d6fa8"/><path d="M0 160q60 -6 120 0t120 0t120 0t120 0" stroke="#ffffff" stroke-opacity=".4" stroke-width="3" fill="none"/>'
         + ship(90, 150, '#f8fafc') + ship(390, 150, '#fee2e2') + '<path d="M170 166Q240 120 310 166z" fill="#4d7c3a"/>'
         '<g transform="translate(240 136)"><ellipse cx="0" cy="0" rx="22" ry="13" fill="#f4a8b8"/><circle cx="22" cy="-4" r="9" fill="#f4a8b8"/><ellipse cx="30" cy="-2" rx="4" ry="3.5" fill="#e07a93"/><path d="M18 -12l4 -9l7 6z" fill="#e07a93"/><rect x="-14" y="8" width="5" height="10" fill="#e07a93"/><rect x="10" y="8" width="5" height="10" fill="#e07a93"/><circle cx="23" cy="-7" r="1.6" fill="#1f2937"/></g>', sky=('#4b8bd6', '#fde7c3'))
    # mounties then and now: red-coated rider in front of a fort and a modern town skyline
    card('mounties-then-and-now.svg', sun(90, 60, 18, '#fcd34d') + '<rect y="150" width="480" height="70" fill="#b08d3c"/><rect x="250" y="96" width="120" height="54" fill="#7a5a34"/><path d="M250 96h12v-14h12v14h12v-14h12v14h12v-14h12v14h12v-14h12v14h12v-14h12v14" fill="#7a5a34"/>'
         + ''.join(f'<rect x="{390 + i * 18}" y="{110 - h}" width="14" height="{40 + h}" fill="#334155"/>' for i, h in enumerate([10, 38, 22, 50])) + rid(150, 176, 1.3) + rid(70, 190, .9), sky=('#3a5a8c', '#f5c47a'))
    poppy = lambda x, y, r: f'<g transform="translate({x} {y})"><path d="M0 {r}V{r * 4}" stroke="#14532d" stroke-width="3"/>' + ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="{r * .85}" ry="{r * .7}" fill="#dc2626"/>' for dx, dy in [(-r * .7, 0), (r * .7, 0), (0, -r * .7), (0, r * .6)]) + f'<circle r="{r * .35}" fill="#111827"/></g>'
    # persons case: a big scale of justice with a gavel and five coloured pillars
    card('the-persons-case.svg', '<rect x="0" y="176" width="480" height="44" fill="#2b2147"/>' + ''.join(f'<rect x="{60 + i * 82}" y="70" width="22" height="106" fill="{c}"/><rect x="{52 + i * 82}" y="62" width="38" height="10" fill="{c}"/>' for i, c in enumerate(['#be123c', '#1464ed', '#0f766e', '#b45309', '#7c3aed'])) + '<path d="M240 38v-12M200 38h80M200 38l-16 28h32zM280 38l-16 28h32z" stroke="#fde68a" stroke-width="3" fill="#fde68a" fill-opacity=".45"/>', sky=('#241a46', '#7a3d6b'))
    # world wars: poppies in a field with a cenotaph silhouette
    card('canada-in-the-world-wars.svg', sun(380, 56, 16, '#fca5a5') + '<rect y="150" width="480" height="70" fill="#3f4a2c"/><rect x="200" y="70" width="40" height="80" fill="#9ca3af"/><rect x="190" y="146" width="60" height="8" fill="#6b7280"/><path d="M200 70h40l-20 -26z" fill="#d1d5db"/>' + ''.join(poppy(40 + i * 62, 140 + (i % 3) * 14, 9) for i in range(8)), sky=('#1f2937', '#9a3412'))
    # remembrance: a big poppy and a bugle
    card('remembrance.svg', poppy(150, 80, 40).replace('stroke-width="3"', 'stroke-width="6"') + '<path d="M300 110h70l50 -26v76l-50 -26h-70z" fill="#fbbf24"/><circle cx="296" cy="124" r="14" fill="#f59e0b"/><rect y="176" width="480" height="44" fill="#1f2a1c"/>', sky=('#111827', '#7f1d1d'))
hero(); cards(); print('ok')
