"""Small scene library for the Ancient Civilizations story panels. Everything is drawn in code (no text, no digits).
Canvas is 800x450. Each function returns an SVG fragment."""
import math, random

W, H = 800, 450

def frame(body, defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice"><defs>{defs}'
            '<radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>'
            f'</defs>{body}<rect width="{W}" height="{H}" fill="url(#vg)"/></svg>')

def sky(top, mid, bot, y=0, h=H):
    return (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".6" stop-color="{mid}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'
            f'<rect y="{y}" width="{W}" height="{h}" fill="url(#sk)"/>')

def stars(n=60, seed=1, ymax=230):
    r = random.Random(seed)
    return ''.join(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, ymax):.0f}" r="{r.choice([.7, 1, 1.4, 1.8]):.1f}" fill="#fff" fill-opacity="{r.uniform(.4, 1):.2f}"/>' for _ in range(n))

def glowdisc(x, y, r, c, a=.22):
    return (f'<circle cx="{x}" cy="{y}" r="{r * 3.2:.0f}" fill="{c}" fill-opacity="{a * .5:.2f}"/><circle cx="{x}" cy="{y}" r="{r * 1.9:.0f}" fill="{c}" fill-opacity="{a:.2f}"/>')

def sun(x, y, r=34, c='#fde68a'):
    return glowdisc(x, y, r, c) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'

def moon(x, y, r=26, c='#fef3c7'):
    return glowdisc(x, y, r, c, .15) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x + r * .38:.0f}" cy="{y - r * .12:.0f}" r="{r * .92:.0f}" fill="#0b1226" fill-opacity=".0"/>'

def clouds(items, col='#fff', a=.85):
    out = ''
    for x, y, s in items:
        out += (f'<g transform="translate({x} {y}) scale({s})" fill="{col}" fill-opacity="{a}"><ellipse cx="0" cy="0" rx="46" ry="14"/><ellipse cx="-22" cy="-9" rx="24" ry="14"/>'
                '<ellipse cx="8" cy="-14" rx="26" ry="16"/><ellipse cx="30" cy="-4" rx="20" ry="11"/></g>')
    return out

def hills(y, amp, col, seed=1, freq=.012, base=H, a=1):
    r = random.Random(seed); p1, p2, p3 = r.uniform(0, 6), r.uniform(0, 6), r.uniform(0, 6)
    pts = [f'0,{base}']
    for x in range(0, W + 16, 16):
        yy = y + amp * (math.sin(x * freq + p1) * .6 + math.sin(x * freq * 2.3 + p2) * .3 + math.sin(x * freq * .5 + p3) * .4)
        pts.append(f'{x},{yy:.1f}')
    pts.append(f'{W},{base}')
    return f'<polygon points="{" ".join(pts)}" fill="{col}" fill-opacity="{a}"/>'

def ground(y, col, h=None):
    return f'<rect y="{y}" width="{W}" height="{(h or H - y)}" fill="{col}"/>'

def water(y, h, c1='#2c7da0', c2='#1b4965', glint='#bae6fd', seed=3):
    r = random.Random(seed)
    out = (f'<defs><linearGradient id="wt{y}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
           f'<rect y="{y}" width="{W}" height="{h}" fill="url(#wt{y})"/>')
    for _ in range(26):
        x = r.uniform(0, W); yy = y + r.uniform(6, h - 4); w = r.uniform(14, 46)
        out += f'<path d="M{x:.0f} {yy:.0f}h{w:.0f}" stroke="{glint}" stroke-opacity="{r.uniform(.15, .45):.2f}" stroke-width="1.6" stroke-linecap="round"/>'
    return out

def pyramid(cx, y, w, h, light='#e9b872', dark='#b9833f'):
    return (f'<polygon points="{cx - w / 2},{y} {cx},{y - h} {cx + w * .12},{y}" fill="{light}"/>'
            f'<polygon points="{cx + w * .12},{y} {cx},{y - h} {cx + w / 2 + w * .12},{y}" fill="{dark}"/>')

def ziggurat(cx, y, w, h, tiers=4, cols=('#c08a4e', '#a9733c', '#8a5a2d')):
    out = ''; th = h / tiers
    for i in range(tiers):
        tw = w * (1 - i * .2); ty = y - th * (i + 1)
        out += f'<rect x="{cx - tw / 2:.0f}" y="{ty:.0f}" width="{tw:.0f}" height="{th + .5:.0f}" fill="{cols[i % 3]}"/><rect x="{cx - tw / 2:.0f}" y="{ty:.0f}" width="{tw:.0f}" height="4" fill="#fff" fill-opacity=".14"/>'
    # stairway
    out += f'<polygon points="{cx - 14},{y} {cx + 14},{y} {cx + 8},{y - h * .86:.0f} {cx - 8},{y - h * .86:.0f}" fill="#e0b074" fill-opacity=".8"/>'
    out += f'<rect x="{cx - 14}" y="{y - h - 20:.0f}" width="28" height="20" fill="#2563a8"/><rect x="{cx - 18}" y="{y - h - 24:.0f}" width="36" height="6" fill="#fbbf24"/>'
    return out

def palm(x, y, h=90, col='#1f6f43', trunk='#6b4a2b'):
    out = f'<path d="M{x} {y}q{h * .12:.0f} -{h * .5:.0f} {h * .06:.0f} -{h:.0f}" stroke="{trunk}" stroke-width="{max(3, h * .06):.0f}" fill="none" stroke-linecap="round"/>'
    tx, ty = x + h * .06, y - h
    for a in (-160, -130, -100, -70, -40, -15):
        ang = math.radians(a); ex = tx + math.cos(ang) * h * .5; ey = ty + math.sin(ang) * h * .35 + h * .12
        out += f'<path d="M{tx:.0f} {ty:.0f}Q{(tx + ex) / 2:.0f} {ty - h * .22:.0f} {ex:.0f} {ey:.0f}" stroke="{col}" stroke-width="{max(2.2, h * .045):.1f}" fill="none" stroke-linecap="round"/>'
    return out

def reeds(x0, x1, y, seed=2, col='#3b7d3a', h=40):
    r = random.Random(seed); out = ''
    for _ in range(int((x1 - x0) / 7)):
        x = r.uniform(x0, x1); hh = r.uniform(h * .6, h * 1.3)
        out += f'<path d="M{x:.0f} {y}q{r.uniform(-6, 6):.0f} -{hh * .6:.0f} {r.uniform(-8, 8):.0f} -{hh:.0f}" stroke="{col}" stroke-width="2" fill="none"/>'
    return out

def person(x, y, h=60, col='#1f2937', robe=True, hat=None, staff=False, arm_up=False, skin='#7a5230', accent=None):
    """Silhouette person standing with feet at (x, y)."""
    hr = h * .1; head_y = y - h + hr
    out = ''
    if staff:
        out += f'<path d="M{x + h * .22:.0f} {y}V{y - h * 1.05:.0f}" stroke="#5a3d22" stroke-width="{max(2, h * .035):.1f}" stroke-linecap="round"/>'
    if robe:
        out += f'<path d="M{x - h * .17:.0f} {y}L{x - h * .1:.0f} {y - h * .72:.0f}Q{x} {y - h * .8:.0f} {x + h * .1:.0f} {y - h * .72:.0f}L{x + h * .17:.0f} {y}z" fill="{col}"/>'
    else:
        out += (f'<path d="M{x - h * .1:.0f} {y - h * .42:.0f}L{x - h * .11:.0f} {y - h * .72:.0f}Q{x} {y - h * .8:.0f} {x + h * .11:.0f} {y - h * .72:.0f}L{x + h * .1:.0f} {y - h * .42:.0f}z" fill="{col}"/>'
                f'<rect x="{x - h * .09:.0f}" y="{y - h * .44:.0f}" width="{h * .07:.1f}" height="{h * .44:.0f}" fill="{col}"/><rect x="{x + h * .02:.0f}" y="{y - h * .44:.0f}" width="{h * .07:.1f}" height="{h * .44:.0f}" fill="{col}"/>')
    if accent:
        out += f'<rect x="{x - h * .1:.0f}" y="{y - h * .56:.0f}" width="{h * .2:.0f}" height="{h * .05:.0f}" fill="{accent}"/>'
    if arm_up:
        out += f'<path d="M{x + h * .08:.0f} {y - h * .68:.0f}L{x + h * .24:.0f} {y - h * .92:.0f}" stroke="{col}" stroke-width="{h * .07:.1f}" stroke-linecap="round"/>'
    else:
        out += f'<path d="M{x + h * .09:.0f} {y - h * .66:.0f}L{x + h * .14:.0f} {y - h * .42:.0f}" stroke="{col}" stroke-width="{h * .06:.1f}" stroke-linecap="round"/>'
    out += f'<circle cx="{x}" cy="{head_y:.0f}" r="{hr:.1f}" fill="{skin}"/>'
    if hat == 'crown':
        out += f'<path d="M{x - hr:.0f} {head_y - hr * .6:.0f}l{hr * .3:.1f} -{hr * 1.3:.1f}l{hr * .7:.1f} {hr * .8:.1f}l{hr * .7:.1f} -{hr * .8:.1f}l{hr * .3:.1f} {hr * 1.3:.1f}z" fill="#fbbf24"/>'
    elif hat == 'nemes':
        out += f'<path d="M{x - hr * 1.2:.0f} {head_y:.0f}Q{x} {head_y - hr * 1.9:.0f} {x + hr * 1.2:.0f} {head_y:.0f}L{x + hr * 1.5:.0f} {head_y + hr * 2.2:.0f}L{x - hr * 1.5:.0f} {head_y + hr * 2.2:.0f}z" fill="#2563a8"/><rect x="{x - hr * 1.2:.0f}" y="{head_y - hr * .5:.0f}" width="{hr * 2.4:.0f}" height="{hr * .3:.1f}" fill="#fbbf24"/>'
    elif hat == 'cap':
        out += f'<path d="M{x - hr:.0f} {head_y:.0f}Q{x} {head_y - hr * 1.6:.0f} {x + hr:.0f} {head_y:.0f}z" fill="{col}"/>'
    elif hat == 'soldier':
        out += f'<path d="M{x - hr * 1.1:.0f} {head_y:.0f}Q{x} {head_y - hr * 1.8:.0f} {x + hr * 1.1:.0f} {head_y:.0f}z" fill="#9aa3b2"/><rect x="{x - hr * 1.1:.0f}" y="{head_y - hr * .1:.0f}" width="{hr * 2.2:.0f}" height="{hr * .35:.1f}" fill="#6b7280"/>'
    return out

def crowd(x0, x1, y, n, seed=4, h=40, cols=('#1f2937', '#3b2a1a', '#4b5563', '#7c2d12', '#1e3a5f')):
    r = random.Random(seed)
    return ''.join(person(r.uniform(x0, x1), y + r.uniform(-8, 8), h * r.uniform(.85, 1.15), r.choice(cols)) for _ in range(n))

def boat(x, y, s=1, hull='#5a3d22', sail='#f5e6c8'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 0Q0 18 50 -4L44 -10L-40 -8z" fill="{hull}"/><path d="M0 -8V-70" stroke="#3b2a1a" stroke-width="3"/>'
            f'<path d="M2 -66Q38 -44 36 -14L2 -14z" fill="{sail}"/><path d="M-2 -60L-30 -14L-2 -14z" fill="{sail}" fill-opacity=".85"/></g>')

def ship(x, y, s=1, hull='#4a3320', sail='#e7d9b8', stripe='#9b2c2c'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -6Q0 24 80 -10L74 -20L-64 -18z" fill="{hull}"/><path d="M80 -10Q92 -22 86 -34" stroke="{hull}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<path d="M4 -18V-96" stroke="#2d2013" stroke-width="4"/><path d="M-30 -90H40L34 -26H-24z" fill="{sail}"/><path d="M-27 -66H37" stroke="{stripe}" stroke-width="10"/></g>')

def column(x, y, w=18, h=120, col='#e8dcc2', shade='#c9b994'):
    out = f'<rect x="{x - w / 2:.0f}" y="{y - h:.0f}" width="{w}" height="{h}" fill="{col}"/><rect x="{x + w * .12:.0f}" y="{y - h:.0f}" width="{w * .38:.0f}" height="{h}" fill="{shade}"/>'
    out += f'<rect x="{x - w * .7:.0f}" y="{y - h - 8:.0f}" width="{w * 1.4:.0f}" height="8" fill="{col}"/><rect x="{x - w * .7:.0f}" y="{y - 6:.0f}" width="{w * 1.4:.0f}" height="6" fill="{shade}"/>'
    return out

def temple(cx, y, w=300, h=150, col='#eadfc6', shade='#c9b994', n=6):
    cols_h = h * .68; out = f'<rect x="{cx - w / 2 - 12:.0f}" y="{y - 10:.0f}" width="{w + 24:.0f}" height="10" fill="{shade}"/><rect x="{cx - w / 2 - 6:.0f}" y="{y - 18:.0f}" width="{w + 12:.0f}" height="8" fill="{col}"/>'
    for i in range(n):
        out += column(cx - w / 2 + 12 + i * (w - 24) / (n - 1), y - 18, 16, cols_h, col, shade)
    out += f'<rect x="{cx - w / 2 - 6:.0f}" y="{y - 18 - cols_h - 22:.0f}" width="{w + 12:.0f}" height="14" fill="{col}"/>'
    out += f'<polygon points="{cx - w / 2 - 12:.0f},{y - 18 - cols_h - 22:.0f} {cx:.0f},{y - h - 18:.0f} {cx + w / 2 + 12:.0f},{y - 18 - cols_h - 22:.0f}" fill="{col}"/><polygon points="{cx - w / 2 + 18:.0f},{y - 18 - cols_h - 26:.0f} {cx:.0f},{y - h + 2:.0f} {cx + w / 2 - 18:.0f},{y - 18 - cols_h - 26:.0f}" fill="{shade}" fill-opacity=".6"/>'
    return out

def aqueduct(x0, y, n=6, h=110, w=72, col='#b88a5a'):
    out = ''
    for i in range(n):
        x = x0 + i * w
        out += f'<path d="M{x} {y}V{y - h * .55:.0f}A{w / 2 - 6} {w / 2 - 6} 0 0 1 {x + w - 12} {y - h * .55:.0f}V{y}z" fill="none"/>'
    body = f'<rect x="{x0}" y="{y - h}" width="{n * w}" height="{h}" fill="{col}"/>'
    arches = ''.join(f'<path d="M{x0 + i * w + 10} {y}V{y - h * .45:.0f}A{w / 2 - 10} {w / 2 - 10} 0 0 1 {x0 + i * w + w - 10} {y - h * .45:.0f}V{y}z" fill="#000" fill-opacity=".35"/>' for i in range(n))
    return body + f'<rect x="{x0}" y="{y - h - 10}" width="{n * w}" height="12" fill="#d3a875"/>' + arches

def volcano(cx, y, w, h, col='#5b4636', erupt=True, lava='#f97316'):
    out = f'<polygon points="{cx - w / 2},{y} {cx - w * .07},{y - h} {cx + w * .07},{y - h} {cx + w / 2},{y}" fill="{col}"/>'
    out += f'<polygon points="{cx + w * .05},{y - h} {cx + w * .07},{y - h} {cx + w / 2},{y} {cx + w * .1},{y}" fill="#000" fill-opacity=".25"/>'
    if erupt:
        out += f'<path d="M{cx - w * .05:.0f} {y - h}q{w * .03:.0f} {h * .35:.0f} -{w * .05:.0f} {h * .6:.0f}" stroke="{lava}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M{cx + w * .04:.0f} {y - h}q-{w * .04:.0f} {h * .3:.0f} {w * .06:.0f} {h * .55:.0f}" stroke="{lava}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        out += f'<ellipse cx="{cx}" cy="{y - h}" rx="{w * .07:.0f}" ry="6" fill="{lava}"/>'
    return out

def plume(cx, y, h, col='#6b7280', seed=5, spread=1.0):
    """Eruption column that fans out like an umbrella pine."""
    r = random.Random(seed); out = f'<path d="M{cx - 14} {y}L{cx - 9} {y - h:.0f}H{cx + 9}L{cx + 14} {y}z" fill="{col}" fill-opacity=".9"/>'
    for i in range(26):
        t = i / 25; px = cx + r.uniform(-1, 1) * (30 + 150 * spread * t) ; py = y - h * (.55 + .5 * t) + r.uniform(-18, 18)
        out += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r.uniform(18, 40) * (.6 + t * .7):.0f}" fill="{col}" fill-opacity="{r.uniform(.55, .9):.2f}"/>'
    return out

def ash(n=120, seed=6, col='#d1d5db', ymax=H):
    r = random.Random(seed)
    return ''.join(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, ymax):.0f}" r="{r.choice([1, 1.5, 2.2, 3]):.1f}" fill="{col}" fill-opacity="{r.uniform(.3, .85):.2f}"/>' for _ in range(n))

def house(x, y, w=70, h=50, col='#d6b98a', roof=None, door=True, shade='#b99668'):
    out = f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{col}"/><rect x="{x + w * .7:.0f}" y="{y - h}" width="{w * .3:.0f}" height="{h}" fill="{shade}"/>'
    if roof:
        out += f'<polygon points="{x - 5},{y - h} {x + w / 2},{y - h - h * .35:.0f} {x + w + 5},{y - h}" fill="{roof}"/>'
    else:
        out += f'<rect x="{x - 3}" y="{y - h - 5}" width="{w + 6}" height="6" fill="{shade}"/>'
    if door:
        out += f'<path d="M{x + w * .3:.0f} {y}V{y - h * .48:.0f}a{w * .1:.0f} {w * .1:.0f} 0 0 1 {w * .2:.0f} 0V{y}z" fill="#2b1d10"/>'
    return out

def window_glow(x, y, w=10, h=14, col='#fde68a'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{col}"/><rect x="{x - 3}" y="{y - 3}" width="{w + 6}" height="{h + 6}" rx="4" fill="{col}" fill-opacity=".25"/>'

def mudbrick_city(x0, x1, y, seed=7, col='#cfa56f', n=14, hmax=70):
    r = random.Random(seed); out = ''
    for i in range(n):
        w = r.uniform(34, 70); x = x0 + (x1 - x0) * i / n; h = r.uniform(28, hmax)
        out += house(x, y, w, h, r.choice([col, '#c49a62', '#dcb882']), None, r.random() < .6)
    return out

def wall(x0, x1, y, h=70, col='#b98c58', shade='#8f6a3e', merl=18):
    out = f'<rect x="{x0}" y="{y - h}" width="{x1 - x0}" height="{h}" fill="{col}"/><rect x="{x0}" y="{y - h}" width="{x1 - x0}" height="{h * .12:.0f}" fill="#fff" fill-opacity=".12"/>'
    x = x0
    while x < x1 - merl:
        out += f'<rect x="{x}" y="{y - h - 14}" width="{merl * .62:.0f}" height="15" fill="{col}"/>'
        x += merl * 1.25
    for yy in range(int(y - h + 14), int(y), 14):
        out += f'<path d="M{x0} {yy}H{x1}" stroke="{shade}" stroke-opacity=".35" stroke-width="1"/>'
    return out

def tower(x, y, w=60, h=130, col='#b98c58', shade='#8f6a3e'):
    out = f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{col}"/><rect x="{x + w * .65:.0f}" y="{y - h}" width="{w * .35:.0f}" height="{h}" fill="{shade}"/>'
    for i in range(4):
        out += f'<rect x="{x + i * w / 3.4 - 2:.0f}" y="{y - h - 14}" width="{w / 5:.0f}" height="15" fill="{col}"/>'
    out += f'<path d="M{x + w * .4:.0f} {y - h * .55:.0f}v-16" stroke="#2b1d10" stroke-width="6"/>'
    return out

def tablet(x, y, w=150, h=100, rot=-6, col='#c6975c', mark='#6b4423', rows=7, cols=9, seed=8):
    r = random.Random(seed)
    out = f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="{col}"/><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>'
    for i in range(rows):
        for j in range(cols):
            if r.random() < .75:
                px = -w / 2 + 14 + j * (w - 28) / (cols - 1); py = -h / 2 + 14 + i * (h - 28) / (rows - 1)
                out += f'<path d="M{px:.0f} {py - 4:.0f}l{r.choice([6, 8, 10])} {r.choice([2, 4])}l-{r.choice([6, 8])} {r.choice([2, 4])}z" fill="{mark}"/>'
    return out + '</g>'

def rosetta(x, y, w=190, h=250, col='#3b3f45', seed=9):
    r = random.Random(seed)
    out = (f'<path d="M{x - w / 2} {y}L{x - w / 2 + 10} {y - h * .88:.0f}Q{x - w * .2:.0f} {y - h * 1.02:.0f} {x + w * .1:.0f} {y - h:.0f}L{x + w / 2 - 6} {y - h * .9:.0f}L{x + w / 2} {y}z" fill="{col}"/>'
           f'<path d="M{x - w / 2} {y}L{x - w / 2 + 10} {y - h * .88:.0f}Q{x - w * .2:.0f} {y - h * 1.02:.0f} {x + w * .1:.0f} {y - h:.0f}L{x + w / 2 - 6} {y - h * .9:.0f}L{x + w / 2} {y}z" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>')
    # three bands of "writing" (glyph-like marks, then curly marks, then Greek-like letters)
    for band, (y0, y1, kind) in enumerate(((.72, .9, 'g'), (.5, .68, 'c'), (.12, .46, 'l'))):
        yy = y - h * y1; rows = 4 if kind == 'g' else (3 if kind == 'c' else 6)
        for i in range(rows):
            ly = y - h * y1 + i * (h * (y1 - y0)) / rows + 8
            xx = x - w / 2 + 22
            while xx < x + w / 2 - 24:
                gw = r.uniform(5, 11)
                if kind == 'g':
                    out += f'<rect x="{xx:.0f}" y="{ly - 4:.0f}" width="{gw:.0f}" height="{r.uniform(6, 11):.0f}" rx="2" fill="none" stroke="#e5e7eb" stroke-opacity=".7" stroke-width="1.4"/>'
                elif kind == 'c':
                    out += f'<path d="M{xx:.0f} {ly:.0f}q{gw / 2:.0f} -9 {gw:.0f} 0" stroke="#e5e7eb" stroke-opacity=".7" stroke-width="1.5" fill="none"/>'
                else:
                    out += f'<path d="M{xx:.0f} {ly:.0f}l{gw / 2:.0f} -8l{gw / 2:.0f} 8m-{gw * .8:.0f} -3h{gw * .6:.0f}" stroke="#e5e7eb" stroke-opacity=".7" stroke-width="1.4" fill="none"/>'
                xx += gw + r.uniform(3, 6)
    return out

def camel(x, y, s=1, col='#8a6234'):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}"><path d="M-26 -34Q-18 -52 -6 -36Q4 -52 14 -36L24 -36Q30 -60 38 -66Q44 -70 46 -62L44 -56Q40 -52 36 -40L32 -34L30 0H24L22 -22H4L2 0H-4L-6 -22H-18L-20 0H-26L-28 -22Q-34 -30 -26 -34z"/><circle cx="42" cy="-62" r="2" fill="#000" fill-opacity=".5"/></g>')

def horse(x, y, s=1, col='#6b4423'):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}"><path d="M-30 -40Q-10 -52 14 -44L28 -64L36 -66L40 -58L34 -48L30 -40L28 0H22L20 -22H0L-2 0H-8L-10 -22H-22L-24 0H-30L-34 -24Q-36 -34 -30 -40z"/><path d="M-30 -40Q-44 -34 -42 -22" stroke="{col}" stroke-width="3" fill="none"/></g>')

def gear(cx, cy, r, teeth=18, col='#b8863a', hole=None, rot=0):
    pts = []
    for i in range(teeth * 2):
        a = rot + i * math.pi / teeth; rr = r if i % 2 == 0 else r * .84
        pts.append(f'{cx + math.cos(a) * rr:.1f},{cy + math.sin(a) * rr:.1f}')
        a2 = a + math.pi / teeth * .5
    out = f'<polygon points="{" ".join(pts)}" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="{r * .66:.0f}" fill="#fff" fill-opacity=".1"/>'
    for k in range(4):
        a = rot + k * math.pi / 2 + .3
        out += f'<path d="M{cx + math.cos(a) * r * .2:.0f} {cy + math.sin(a) * r * .2:.0f}L{cx + math.cos(a) * r * .62:.0f} {cy + math.sin(a) * r * .62:.0f}" stroke="#000" stroke-opacity=".3" stroke-width="{max(2, r * .07):.0f}"/>'
    return out + f'<circle cx="{cx}" cy="{cy}" r="{hole or r * .14:.0f}" fill="#000" fill-opacity=".45"/>'

def coin(x, y, r=14, col='#f2c14e', edge='#c18f1a'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{edge}"/><circle cx="{x}" cy="{y}" r="{r * .82:.0f}" fill="{col}"/><circle cx="{x - r * .2:.0f}" cy="{y - r * .2:.0f}" r="{r * .3:.0f}" fill="#fff" fill-opacity=".35"/>'

def amphora(x, y, h=60, col='#b4552d'):
    w = h * .55
    return (f'<path d="M{x - w * .2:.0f} {y - h}h{w * .4:.0f}v{h * .1:.0f}Q{x + w * .55:.0f} {y - h * .75:.0f} {x + w * .5:.0f} {y - h * .4:.0f}Q{x + w * .4:.0f} {y - h * .08:.0f} {x + w * .12:.0f} {y}h-{w * .24:.0f}Q{x - w * .4:.0f} {y - h * .08:.0f} {x - w * .5:.0f} {y - h * .4:.0f}Q{x - w * .55:.0f} {y - h * .75:.0f} {x - w * .2:.0f} {y - h * .9:.0f}z" fill="{col}"/>'
            f'<path d="M{x - w * .45:.0f} {y - h * .5:.0f}h{w * .9:.0f}" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>')

def stairs_down(x, y, w=200, steps=9, sh=16, col='#d6c49d'):
    out = ''
    for i in range(steps):
        out += f'<rect x="{x - w / 2 + i * 8:.0f}" y="{y + i * sh:.0f}" width="{w - i * 16:.0f}" height="{sh + 1}" fill="{col if i % 2 == 0 else "#c4b186"}"/>'
    return out

def pillar_marked(x, y, h=160, w=34, col='#d8c9a2', marks=14):
    out = f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{col}"/><rect x="{x + w * .15:.0f}" y="{y - h}" width="{w * .35:.0f}" height="{h}" fill="#000" fill-opacity=".14"/>'
    for i in range(marks):
        yy = y - h + 10 + i * (h - 14) / marks
        out += f'<path d="M{x - w / 2} {yy:.0f}h{(w * .55) if i % 4 == 0 else (w * .35):.0f}" stroke="#4a3b20" stroke-width="2"/>'
    return out

def stick_shadow(x, y, h=60, len_=40, col='#4a3320', sh='#000', a=.35):
    return f'<polygon points="{x},{y} {x + len_},{y} {x},{y - 4}" fill="{sh}" fill-opacity="{a}"/><path d="M{x} {y}V{y - h}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'

def bust_head(x, y, s=1, col='#a47a45', dark='#6f4d27'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 0Q-30 -28 -22 -52Q-14 -78 4 -78Q26 -76 28 -50Q30 -28 22 -8L26 0z" fill="{col}"/>'
            f'<path d="M-20 -62Q-6 -86 22 -66L18 -58Q4 -70 -16 -52z" fill="{dark}"/><path d="M-8 -40q6 -4 12 0M6 -42q6 -4 10 0" stroke="#2b1d10" stroke-width="2.4" fill="none"/>'
            f'<path d="M-6 -20q8 6 16 0" stroke="#2b1d10" stroke-width="2.2" fill="none"/><path d="M-30 4H34L30 14H-26z" fill="{dark}"/></g>')

def statue_pharaoh(x, y, s=1, col='#c9a66b', dark='#8d6e3f', beard=True):
    out = f'<g transform="translate({x} {y}) scale({s})"><rect x="-36" y="-18" width="72" height="18" fill="{dark}"/>'
    out += f'<path d="M-24 -18V-84H24V-18z" fill="{col}"/><path d="M-30 -84Q-34 -150 0 -154Q34 -150 30 -84z" fill="{col}"/>'
    out += f'<path d="M-30 -132Q0 -176 30 -132L38 -84H-38z" fill="#2563a8" fill-opacity=".9"/><path d="M-30 -132Q0 -176 30 -132" stroke="#fbbf24" stroke-width="5" fill="none"/>'
    out += '<circle cx="-8" cy="-118" r="2.4" fill="#2b1d10"/><circle cx="8" cy="-118" r="2.4" fill="#2b1d10"/><path d="M-6 -104q6 4 12 0" stroke="#2b1d10" stroke-width="2.4" fill="none"/>'
    if beard:
        out += '<path d="M-4 -98h8l2 26h-12z" fill="#2563a8"/>'
    return out + '</g>'

def torch(x, y, h=50):
    return (f'<rect x="{x - 3}" y="{y - h}" width="6" height="{h}" fill="#5a3d22"/><path d="M{x} {y - h - 28:.0f}Q{x + 12} {y - h - 12:.0f} {x} {y - h}Q{x - 12} {y - h - 12:.0f} {x} {y - h - 28:.0f}z" fill="#fb923c"/>'
            f'<path d="M{x} {y - h - 18:.0f}Q{x + 6} {y - h - 8:.0f} {x} {y - h}Q{x - 6} {y - h - 8:.0f} {x} {y - h - 18:.0f}z" fill="#fde68a"/><circle cx="{x}" cy="{y - h - 10}" r="38" fill="#fb923c" fill-opacity=".18"/>')

def globe(cx, cy, r, ocean='#2b6cb0', land='#3f8f5a', lines=True):
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ocean}"/>'
    out += (f'<path d="M{cx - r * .6:.0f} {cy - r * .3:.0f}q{r * .3:.0f} -{r * .4:.0f} {r * .6:.0f} -{r * .1:.0f}q{r * .1:.0f} {r * .5:.0f} -{r * .3:.0f} {r * .8:.0f}q-{r * .3:.0f} -{r * .1:.0f} -{r * .3:.0f} -{r * .7:.0f}z" fill="{land}"/>'
            f'<path d="M{cx + r * .2:.0f} {cy + r * .1:.0f}q{r * .35:.0f} -{r * .2:.0f} {r * .55:.0f} {r * .15:.0f}q-{r * .1:.0f} {r * .45:.0f} -{r * .45:.0f} {r * .5:.0f}z" fill="{land}"/>')
    if lines:
        for k in (-.5, 0, .5):
            out += f'<ellipse cx="{cx}" cy="{cy + k * r:.0f}" rx="{r * math.sqrt(1 - k * k):.0f}" ry="{r * .08:.0f}" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="1.4"/>'
        out += f'<ellipse cx="{cx}" cy="{cy}" rx="{r * .45:.0f}" ry="{r}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.4"/><path d="M{cx} {cy - r}V{cy + r}" stroke="#fff" stroke-opacity=".35" stroke-width="1.4"/>'
    return out + f'<circle cx="{cx - r * .3:.0f}" cy="{cy - r * .35:.0f}" r="{r * .5:.0f}" fill="#fff" fill-opacity=".08"/>'

def bird(x, y, s=1, col='#1f2937'):
    return f'<path d="M{x - 8 * s:.0f} {y}q{4 * s:.0f} -{6 * s:.0f} {8 * s:.0f} 0q{4 * s:.0f} -{6 * s:.0f} {8 * s:.0f} 0" stroke="{col}" stroke-width="{1.6 * s:.1f}" fill="none" stroke-linecap="round"/>'

def tent(x, y, w=90, h=60, col='#a9382f', stripe='#f5e6c8'):
    return f'<polygon points="{x - w / 2},{y} {x},{y - h} {x + w / 2},{y}" fill="{col}"/><polygon points="{x - w * .1:.0f},{y} {x},{y - h} {x + w * .1:.0f},{y}" fill="#2b1d10"/><path d="M{x - w * .3:.0f} {y - h * .4:.0f}L{x + w * .3:.0f} {y - h * .4:.0f}" stroke="{stripe}" stroke-width="4"/>'

def spear_line(x0, x1, y, n, h=70, seed=11, col='#3b2a1a'):
    r = random.Random(seed); out = ''
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1)
        out += f'<path d="M{x:.0f} {y}V{y - h - r.uniform(0, 12):.0f}" stroke="{col}" stroke-width="2.4"/><path d="M{x - 3:.0f} {y - h:.0f}l3 -10l3 10z" fill="#cbd5e1"/>'
    return out

def sack(x, y, s=1, col='#c9a96e'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-18 0Q-26 -22 -12 -36L-8 -44H8L12 -36Q26 -22 18 0z" fill="{col}"/><path d="M-9 -40h18" stroke="#5a3d22" stroke-width="3"/></g>'

def grain_pile(x, y, w=120, h=50, col='#e0b64e'):
    return f'<path d="M{x - w / 2} {y}Q{x - w * .2:.0f} {y - h * 1.2:.0f} {x} {y - h}Q{x + w * .2:.0f} {y - h * 1.2:.0f} {x + w / 2} {y}z" fill="{col}"/>'

def rays(cx, cy, n=14, r0=60, r1=700, col='#fde68a', a=.08, seed=2):
    out = ''
    for i in range(n):
        a0 = i * 2 * math.pi / n; a1 = a0 + math.pi / n * .55
        out += f'<polygon points="{cx},{cy} {cx + math.cos(a0) * r1:.0f},{cy + math.sin(a0) * r1:.0f} {cx + math.cos(a1) * r1:.0f},{cy + math.sin(a1) * r1:.0f}" fill="{col}" fill-opacity="{a}"/>'
    return out

def fire_glow(x, y, r=140, col='#fb923c', a=.35):
    return f'<defs><radialGradient id="fg{x}{y}"><stop offset="0" stop-color="{col}" stop-opacity="{a}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs><circle cx="{x}" cy="{y}" r="{r}" fill="url(#fg{x}{y})"/>'

def night_overlay(a=.5, col='#0b1226'):
    return f'<rect width="{W}" height="{H}" fill="{col}" fill-opacity="{a}"/>'

def ripple(cx, cy, n=3, r0=18, col='#fff', a=.4):
    return ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r0 + i * 18}" ry="{(r0 + i * 18) * .28:.0f}" fill="none" stroke="{col}" stroke-opacity="{a / (i + 1):.2f}" stroke-width="1.6"/>' for i in range(n))

def sheet(x, y, w=170, h=120, col='#e7d9b4'):
    """Papyrus or paper sheet with lines."""
    out = f'<g transform="translate({x} {y}) rotate(-4)"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="{col}"/>'
    for i in range(7):
        out += f'<path d="M{-w / 2 + 14} {-h / 2 + 16 + i * (h - 28) / 6:.0f}h{w - 28 - (i * 7) % 30:.0f}" stroke="#6b4a2b" stroke-opacity=".55" stroke-width="2.4" stroke-linecap="round"/>'
    return out + '</g>'

def temple_front(cx, y, w=260, h=170, col='#d9c7a0', shade='#b8a278'):
    """Egyptian temple pylon: two sloped towers with a doorway."""
    out = ''
    for side in (-1, 1):
        x0 = cx + side * w * .3
        out += f'<polygon points="{x0 - w * .22:.0f},{y} {x0 - w * .19:.0f},{y - h} {x0 + w * .19:.0f},{y - h} {x0 + w * .22:.0f},{y}" fill="{col}"/>'
        out += f'<polygon points="{x0 + w * .02:.0f},{y} {x0 + w * .02:.0f},{y - h} {x0 + w * .19:.0f},{y - h} {x0 + w * .22:.0f},{y}" fill="{shade}"/>'
    out += f'<rect x="{cx - w * .12:.0f}" y="{y - h * .92:.0f}" width="{w * .24:.0f}" height="{h * .92:.0f}" fill="#1a1208"/><rect x="{cx - w * .12:.0f}" y="{y - h * .98:.0f}" width="{w * .24:.0f}" height="{h * .08:.0f}" fill="{col}"/>'
    return out
