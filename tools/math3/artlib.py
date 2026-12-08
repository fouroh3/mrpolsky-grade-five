"""Extra scene motifs for the Math story panels (800x450, drawn in code, no text or digits).
Builds on tools/ancient_art_lib.py (sky, sun, hills, person, boat, ...)."""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ancient_art_lib import *

def scene_(*parts):
    return frame(''.join(parts))

def hexagon(cx, cy, r, fill, stroke='#7a4a10', sw=3, rot=0):
    pts = ' '.join(f'{cx + r * math.cos(math.radians(60 * i + rot)):.1f},{cy + r * math.sin(math.radians(60 * i + rot)):.1f}' for i in range(6))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'

def honeycomb(x0, y0, cols, rows, r, fills=('#fbbf24', '#f59e0b', '#fcd34d'), seed=3):
    rnd = random.Random(seed); out = ''
    w = r * math.sqrt(3)
    for j in range(rows):
        for i in range(cols):
            out += hexagon(x0 + i * w + (w / 2 if j % 2 else 0), y0 + j * r * 1.5, r * .96, rnd.choice(fills))
    return out

def bee(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-8" cy="-10" rx="12" ry="7" fill="#fff" fill-opacity=".7"/><ellipse cx="6" cy="-12" rx="12" ry="7" fill="#fff" fill-opacity=".7"/>'
            '<ellipse cx="0" cy="0" rx="14" ry="9" fill="#fbbf24"/><path d="M-4 -8v16M4 -8v16" stroke="#1f2937" stroke-width="4"/><circle cx="14" cy="-1" r="5" fill="#1f2937"/></g>')

def dice(x, y, s=60, n=5, rot=0, col='#fff', pip='#1f2937'):
    pos = {1: [(.5, .5)], 2: [(.25, .25), (.75, .75)], 3: [(.25, .25), (.5, .5), (.75, .75)], 4: [(.25, .25), (.75, .25), (.25, .75), (.75, .75)],
           5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)], 6: [(.25, .22), (.75, .22), (.25, .5), (.75, .5), (.25, .78), (.75, .78)]}[n]
    out = f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-s / 2}" y="{-s / 2}" width="{s}" height="{s}" rx="{s * .16}" fill="{col}" stroke="#94a3b8" stroke-width="2"/>'
    out += ''.join(f'<circle cx="{(px - .5) * s:.1f}" cy="{(py - .5) * s:.1f}" r="{s * .075:.1f}" fill="{pip}"/>' for px, py in pos)
    return out + '</g>'

def chessboard(x, y, s, n=8, c1='#f1e3c2', c2='#7a4a2a', persp=0.0):
    out = ''
    for i in range(n):
        for j in range(n):
            out += f'<rect x="{x + i * s}" y="{y + j * s}" width="{s}" height="{s}" fill="{c1 if (i + j) % 2 == 0 else c2}"/>'
    return out + f'<rect x="{x}" y="{y}" width="{n * s}" height="{n * s}" fill="none" stroke="#3b2a1a" stroke-width="4"/>'

def rice(x, y, n=40, spread=40, seed=2):
    r = random.Random(seed)
    return ''.join(f'<ellipse cx="{x + r.uniform(-spread, spread):.0f}" cy="{y + r.uniform(-spread * .4, spread * .4):.0f}" rx="3.2" ry="1.6" fill="#fffbe6" transform="rotate({r.uniform(0, 180):.0f} {x} {y})"/>' for _ in range(n))

def bars(x, y, w, h, vals, cols=('#22c55e', '#3b82f6', '#f59e0b', '#ef4444', '#a855f7'), base='#e5e7eb'):
    n = len(vals); bw = w / n * .62; gap = w / n
    out = f'<path d="M{x} {y - h}V{y}H{x + w}" stroke="{base}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    for i, v in enumerate(vals):
        bh = h * v
        out += f'<rect x="{x + gap * i + (gap - bw) / 2 + 6:.0f}" y="{y - bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="4" fill="{cols[i % len(cols)]}"/>'
    return out

def linegraph(x, y, w, h, vals, col='#38bdf8', base='#e5e7eb'):
    n = len(vals); pts = [(x + w * i / (n - 1), y - h * v) for i, v in enumerate(vals)]
    out = f'<path d="M{x} {y - h}V{y}H{x + w}" stroke="{base}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    out += '<polyline points="' + ' '.join(f'{a:.0f},{b:.0f}' for a, b in pts) + f'" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
    return out + ''.join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="7" fill="#fff" stroke="{col}" stroke-width="4"/>' for a, b in pts)

def rose(cx, cy, r, seed=4, cols=('#93c5fd', '#fca5a5', '#d1d5db')):
    out = ''; rnd = random.Random(seed)
    for k in range(12):
        a0 = math.radians(k * 30 - 90); a1 = math.radians((k + 1) * 30 - 90)
        for rad, c in ((r * rnd.uniform(.55, 1), cols[1]), (r * rnd.uniform(.25, .55), cols[0]), (r * rnd.uniform(.08, .25), cols[2])):
            out += f'<path d="M{cx} {cy}L{cx + rad * math.cos(a0):.0f} {cy + rad * math.sin(a0):.0f}A{rad:.0f} {rad:.0f} 0 0 1 {cx + rad * math.cos(a1):.0f} {cy + rad * math.sin(a1):.0f}z" fill="{c}" stroke="#fff" stroke-opacity=".6" stroke-width="1.5"/>'
    return out

def bracket(x, y, w, h, rounds=4, col='#e5e7eb', hi='#fbbf24', pick=None):
    out = ''; n = 2 ** (rounds - 1); step = w / rounds
    ys = [y + h * (i + .5) / n for i in range(n)]
    for r in range(rounds):
        x0 = x + r * step; x1 = x0 + step * .8
        nxt = []
        for k in range(0, len(ys), 2) if len(ys) > 1 else [0]:
            if len(ys) > 1:
                a, b = ys[k], ys[k + 1]; m = (a + b) / 2
                out += f'<path d="M{x0:.0f} {a:.0f}H{x1:.0f}V{b:.0f}H{x0:.0f}M{x1:.0f} {m:.0f}H{x1 + step * .2:.0f}" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>'
                nxt.append(m)
            else:
                out += f'<path d="M{x0:.0f} {ys[0]:.0f}H{x1:.0f}" stroke="{hi}" stroke-width="5" stroke-linecap="round"/>'
        if len(ys) > 1: ys = nxt
    return out

def calendar(x, y, w, h, hi=None, col='#f8fafc', head='#ef4444', cols=7, rows=5):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{col}"/><rect x="{x}" y="{y}" width="{w}" height="{h * .2:.0f}" rx="12" fill="{head}"/>'
    cw = (w - 24) / cols; ch = (h * .75 - 12) / rows
    for j in range(rows):
        for i in range(cols):
            c = '#fca5a5' if hi and (i, j) in hi else '#cbd5e1'
            out += f'<rect x="{x + 12 + i * cw + 3:.0f}" y="{y + h * .24 + j * ch:.0f}" width="{cw - 6:.0f}" height="{ch - 6:.0f}" rx="4" fill="{c}"/>'
    return out

def plane(x, y, s=1, col='#e5e7eb', acc='#dc2626', tilt=0):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate({tilt})"><path d="M-70 0Q-70 -14 -50 -14H60Q84 -14 90 0Q84 12 60 12H-50Q-70 12 -70 0z" fill="{col}"/>'
            f'<path d="M-10 -2L-40 -48H-20L26 -2z" fill="#cbd5e1"/><path d="M-10 6L-40 52H-20L26 6z" fill="#cbd5e1"/><path d="M-70 -2L-84 -30H-68L-52 -2z" fill="{acc}"/>'
            '<circle cx="50" cy="-3" r="4" fill="#38bdf8"/><circle cx="34" cy="-3" r="4" fill="#38bdf8"/><circle cx="18" cy="-3" r="4" fill="#38bdf8"/></g>')

def mountain(cx, y, w, h, rock='#6b7280', snow='#f8fafc', shade='#4b5563'):
    return (f'<polygon points="{cx - w / 2},{y} {cx},{y - h} {cx + w / 2},{y}" fill="{rock}"/><polygon points="{cx},{y - h} {cx + w / 2},{y} {cx + w * .08},{y}" fill="{shade}" fill-opacity=".55"/>'
            f'<polygon points="{cx},{y - h} {cx - w * .13},{y - h * .72} {cx - w * .05},{y - h * .78} {cx},{y - h * .68} {cx + w * .06},{y - h * .8} {cx + w * .13},{y - h * .72}" fill="{snow}"/>')

def flag(x, y, h=60, col='#ef4444'):
    return f'<path d="M{x} {y}V{y - h}" stroke="#e5e7eb" stroke-width="3"/><path d="M{x} {y - h}h{h * .6:.0f}l-8 {h * .17:.0f}l8 {h * .17:.0f}h-{h * .6:.0f}z" fill="{col}"/>'

def astronaut(x, y, h=90):
    s = h / 90
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-66" width="28" height="36" rx="8" fill="#cbd5e1"/><rect x="-16" y="-62" width="32" height="40" rx="10" fill="#f8fafc"/>'
            '<rect x="-12" y="-24" width="9" height="24" rx="4" fill="#f8fafc"/><rect x="3" y="-24" width="9" height="24" rx="4" fill="#f8fafc"/><rect x="-16" y="-3" width="13" height="6" rx="3" fill="#94a3b8"/><rect x="3" y="-3" width="13" height="6" rx="3" fill="#94a3b8"/>'
            '<circle cx="0" cy="-76" r="17" fill="#f8fafc"/><ellipse cx="3" cy="-76" rx="11" ry="9" fill="#1e3a8a"/><ellipse cx="0" cy="-79" rx="6" ry="3" fill="#93c5fd" fill-opacity=".7"/>'
            '<path d="M14 -56l22 -14" stroke="#f8fafc" stroke-width="9" stroke-linecap="round"/><path d="M-14 -56l-14 22" stroke="#f8fafc" stroke-width="9" stroke-linecap="round"/></g>')

def moonground(y, col='#9ca3af', seed=3):
    r = random.Random(seed)
    out = f'<rect y="{y}" width="{W}" height="{H - y}" fill="{col}"/>'
    for _ in range(9):
        cx = r.uniform(30, 770); cy = r.uniform(y + 18, H - 14); rx = r.uniform(18, 54)
        out += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.0f}" ry="{rx * .24:.0f}" fill="#6b7280" fill-opacity=".55"/><ellipse cx="{cx:.0f}" cy="{cy - 3:.0f}" rx="{rx * .8:.0f}" ry="{rx * .16:.0f}" fill="#d1d5db" fill-opacity=".35"/>'
    return out

def earth(x, y, r=36):
    return globe(x, y, r, '#2b6cb0', '#3f8f5a', False) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>'

def truss_bridge(x0, x1, y, h=70, n=10, col='#475569', deck='#1f2937'):
    out = f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="8" fill="{deck}"/><path d="M{x0} {y - h}H{x1}" stroke="{col}" stroke-width="6"/>'
    step = (x1 - x0) / n
    for i in range(n):
        a = x0 + i * step
        up = i % 2 == 0
        out += f'<path d="M{a:.0f} {y}L{a + step / 2:.0f} {y - h}L{a + step:.0f} {y}" stroke="{col}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    return out

def trestle(x0, x1, y_deck, y_ground, n=9, col='#3f4a5a'):
    out = f'<rect x="{x0}" y="{y_deck}" width="{x1 - x0}" height="10" fill="#1f2937"/>'
    step = (x1 - x0) / n
    for i in range(n):
        a = x0 + i * step + step * .2; b = a + step * .6
        out += f'<path d="M{a:.0f} {y_ground}L{a + 6:.0f} {y_deck + 10}M{b:.0f} {y_ground}L{b - 6:.0f} {y_deck + 10}M{a + 3:.0f} {y_deck + 10 + (y_ground - y_deck) * .5:.0f}L{b - 3:.0f} {y_deck + 10 + (y_ground - y_deck) * .5:.0f}M{a + 5:.0f} {y_deck + 14}L{b - 5:.0f} {y_deck + 10 + (y_ground - y_deck) * .5:.0f}M{b - 5:.0f} {y_deck + 14}L{a + 5:.0f} {y_deck + 10 + (y_ground - y_deck) * .5:.0f}" stroke="{col}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return out

def train(x, y, s=1, col='#dc2626'):
    out = f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-26" width="120" height="26" rx="4" fill="{col}"/><rect x="-60" y="-34" width="40" height="12" fill="#1f2937"/>'
    out += ''.join(f'<rect x="{-14 + i * 24}" y="-20" width="16" height="10" fill="#fde68a"/>' for i in range(3))
    return out + '<circle cx="-40" cy="2" r="6" fill="#111827"/><circle cx="-10" cy="2" r="6" fill="#111827"/><circle cx="30" cy="2" r="6" fill="#111827"/></g>'

def poolscene(y, h, lanes=5, c1='#38bdf8', c2='#0ea5e9'):
    out = f'<defs><linearGradient id="pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect y="{y}" width="{W}" height="{h}" fill="url(#pl)"/>'
    for i in range(1, lanes):
        yy = y + h * i / lanes
        out += f'<path d="M0 {yy:.0f}H{W}" stroke="#e0f2fe" stroke-width="3" stroke-dasharray="14 6" stroke-opacity=".9"/><path d="M0 {yy + 3:.0f}H{W}" stroke="#fff" stroke-opacity=".3" stroke-width="2"/>'
    return out

def swimmer(x, y, s=1, cap='#ef4444', skin='#7a5230', splash=True, dir=1):
    out = (f'<g transform="translate({x} {y}) scale({dir * s} {s})"><ellipse cx="0" cy="4" rx="26" ry="5" fill="#0369a1" fill-opacity=".35"/><path d="M-28 0Q0 -8 14 -2" stroke="{skin}" stroke-width="9" fill="none" stroke-linecap="round"/>'
           f'<circle cx="20" cy="-4" r="9" fill="{skin}"/><path d="M12 -8Q20 -16 28 -6z" fill="{cap}"/><path d="M6 -4L26 -22" stroke="{skin}" stroke-width="6" stroke-linecap="round"/>')
    if splash:
        out += '<circle cx="-34" cy="-4" r="4" fill="#fff" fill-opacity=".8"/><circle cx="-42" cy="0" r="3" fill="#fff" fill-opacity=".7"/><circle cx="-30" cy="-10" r="3" fill="#fff" fill-opacity=".7"/>'
    return out + '</g>'

def scoreboard(x, y, w, h, hi=(0, 1)):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#111827" stroke="#475569" stroke-width="4"/>'
    for i in range(3):
        for j, c in enumerate(('#fde047', '#e5e7eb', '#e5e7eb')):
            out += f'<rect x="{x + 16 + j * (w - 32) / 3:.0f}" y="{y + 14 + i * (h - 28) / 3:.0f}" width="{(w - 32) / 3 - 10:.0f}" height="{(h - 28) / 3 - 10:.0f}" rx="4" fill="{c if i in hi else "#374151"}" fill-opacity=".9"/>'
    return out

def runner(x, y, h=80, col='#ef4444', skin='#7a5230'):
    s = h / 80
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="6" cy="-70" r="8" fill="{skin}"/><path d="M4 -60L-2 -34" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-2 -34L-18 -6L-30 -2M-2 -34L12 -14L28 -8" stroke="#1f2937" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M2 -56L-14 -44L-24 -52M6 -56L22 -48" stroke="{skin}" stroke-width="6" fill="none" stroke-linecap="round"/></g>')

def road(y0, y1, col='#374151'):
    return f'<polygon points="340,{y0} 460,{y0} 800,{y1} 0,{y1}" fill="{col}"/><path d="M400 {y0}L400 {y1}" stroke="#fde68a" stroke-width="5" stroke-dasharray="14 18"/>'

def hospital_tent(x, y, w=260, h=130):
    out = f'<polygon points="{x - w / 2},{y} {x},{y - h} {x + w / 2},{y}" fill="#f1e6cc"/><polygon points="{x},{y - h} {x + w / 2},{y} {x + w * .1},{y}" fill="#d9c7a0"/><rect x="{x - 26}" y="{y - 70}" width="52" height="70" fill="#7c5a3a"/>'
    return out + f'<rect x="{x - 8}" y="{y - h * .72:.0f}" width="16" height="44" rx="3" fill="#dc2626"/><rect x="{x - 22}" y="{y - h * .72 + 14:.0f}" width="44" height="16" rx="3" fill="#dc2626"/>'

def lantern(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -40v-16" stroke="#e5e7eb" stroke-width="3"/><rect x="-12" y="-40" width="24" height="34" rx="5" fill="#fbbf24" fill-opacity=".9" stroke="#78350f" stroke-width="3"/>'
            '<circle cx="0" cy="-23" r="26" fill="#fde68a" fill-opacity=".22"/></g>')

def coinflip(x, y, r=40, tilt=0):
    return (f'<g transform="translate({x} {y}) rotate({tilt})"><ellipse cx="0" cy="0" rx="{r}" ry="{r * .5}" fill="#f2c14e" stroke="#c18f1a" stroke-width="5"/><ellipse cx="0" cy="-2" rx="{r * .66}" ry="{r * .3}" fill="none" stroke="#c18f1a" stroke-width="3"/></g>')

def papyrus(x, y, w=300, h=150, rot=-3):
    out = f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="8" fill="#e8d6a2"/><rect x="{-w / 2 - 10}" y="{-h / 2 - 4}" width="20" height="{h + 8}" rx="10" fill="#c9ad6b"/><rect x="{w / 2 - 10}" y="{-h / 2 - 4}" width="20" height="{h + 8}" rx="10" fill="#c9ad6b"/>'
    rr = random.Random(5)
    for i in range(6):
        yy = -h / 2 + 20 + i * (h - 36) / 5
        x = -w / 2 + 28
        while x < w / 2 - 44:
            ww = rr.choice([10, 16, 22]); out += f'<rect x="{x:.0f}" y="{yy:.0f}" width="{ww}" height="8" rx="3" fill="{rr.choice(["#7c2d12", "#1e3a8a", "#6b4a2b"])}" fill-opacity=".8"/>'; x += ww + 8
    return out + '</g>'

def loaf(x, y, s=1, col='#d9a35a'):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="12" fill="{col}"/><path d="M-10 -6l6 8M2 -8l6 8M12 -4l4 6" stroke="#a16b2a" stroke-width="3" stroke-linecap="round"/></g>'

def abacus(x, y, w=220, h=130):
    out = f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="8" fill="none" stroke="#7a4a2a" stroke-width="8"/>'
    rr = random.Random(2)
    for i in range(5):
        yy = y - h / 2 + 18 + i * (h - 36) / 4
        out += f'<path d="M{x - w / 2 + 6} {yy:.0f}H{x + w / 2 - 6}" stroke="#7a4a2a" stroke-width="3"/>'
        k = rr.randint(2, 6)
        for b in range(k):
            out += f'<circle cx="{x - w / 2 + 24 + b * 17:.0f}" cy="{yy:.0f}" r="8" fill="{rr.choice(["#ef4444", "#fbbf24", "#22c55e"])}"/>'
        out += f'<circle cx="{x + w / 2 - 26 - rr.randint(0, 2) * 17:.0f}" cy="{yy:.0f}" r="8" fill="#3b82f6"/>'
    return out

def arabesque(x0, y0, cols, rows, s, c1='#1d4ed8', c2='#f59e0b', c3='#0f766e', bg='#f5ecd6'):
    out = f'<rect x="{x0}" y="{y0}" width="{cols * s}" height="{rows * s}" fill="{bg}"/>'
    for j in range(rows):
        for i in range(cols):
            cx = x0 + i * s + s / 2; cy = y0 + j * s + s / 2
            out += f'<g transform="translate({cx} {cy})"><rect x="{-s * .3}" y="{-s * .3}" width="{s * .6}" height="{s * .6}" fill="{c1 if (i + j) % 2 == 0 else c3}"/><rect x="{-s * .3}" y="{-s * .3}" width="{s * .6}" height="{s * .6}" fill="{c2}" transform="rotate(45)" fill-opacity=".9"/><circle r="{s * .12}" fill="{bg}"/></g>'
    return out

def lizard_tile(x, y, s, col):
    return (f'<g transform="translate({x} {y}) scale({s / 100})"><path d="M-40 10Q-20 -40 20 -30Q50 -26 44 4Q30 20 12 8Q-6 30 -40 10z" fill="{col}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/>'
            '<circle cx="30" cy="-12" r="4" fill="#0f172a"/><path d="M-40 10L-56 22" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/></g>')

def cube_net(x, y, s, col='#f59e0b', fold=0):
    sq = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (1, 3)]
    return ''.join(f'<rect x="{x + a * s}" y="{y + b * s}" width="{s}" height="{s}" fill="{col}" fill-opacity="{.95 - .06 * i}" stroke="#7c2d12" stroke-width="3"/>' for i, (a, b) in enumerate(sq))

def cube3d(x, y, s, col='#f59e0b'):
    d = s * .5
    return (f'<polygon points="{x},{y} {x + s},{y} {x + s + d},{y - d} {x + d},{y - d}" fill="{col}" fill-opacity=".7"/><rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}"/>'
            f'<polygon points="{x + s},{y} {x + s + d},{y - d} {x + s + d},{y + s - d} {x + s},{y + s}" fill="{col}" fill-opacity=".5"/>')

def bathtub(x, y, w=240, h=90):
    return (f'<path d="M{x} {y}H{x + w}V{y + h * .6:.0f}Q{x + w} {y + h} {x + w * .8:.0f} {y + h}H{x + w * .2:.0f}Q{x} {y + h} {x} {y + h * .6:.0f}z" fill="#e5e7eb"/>'
            f'<path d="M{x + 10} {y + 10}H{x + w - 10}" stroke="#7dd3fc" stroke-width="14" stroke-linecap="round"/><rect x="{x + 8}" y="{y + h:.0f}" width="12" height="16" fill="#9ca3af"/><rect x="{x + w - 20}" y="{y + h:.0f}" width="12" height="16" fill="#9ca3af"/>')

def crown(x, y, s=1, col='#fbbf24'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0L-46 -40L-20 -20L0 -50L20 -20L46 -40L40 0z" fill="{col}" stroke="#b45309" stroke-width="3" stroke-linejoin="round"/>'
            '<circle cx="-46" cy="-42" r="5" fill="#ef4444"/><circle cx="0" cy="-52" r="5" fill="#3b82f6"/><circle cx="46" cy="-42" r="5" fill="#ef4444"/></g>')

def pizza(x, y, r=60, slices=8, take=0):
    out = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f4c26b" stroke="#b45309" stroke-width="5"/>'
    for i in range(slices):
        a = math.radians(i * 360 / slices); out += f'<path d="M{x} {y}L{x + r * math.cos(a):.0f} {y + r * math.sin(a):.0f}" stroke="#b45309" stroke-width="3"/>'
    for (dx, dy) in ((.35, -.2), (-.3, .3), (.1, .45), (-.4, -.25), (.45, .25)):
        out += f'<circle cx="{x + r * dx:.0f}" cy="{y + r * dy:.0f}" r="{r * .1:.0f}" fill="#dc2626"/>'
    return out

def burger(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-44 -10Q-44 -42 0 -42Q44 -42 44 -10z" fill="#d9a35a"/><rect x="-48" y="-10" width="96" height="9" rx="4" fill="#65a30d"/><rect x="-48" y="-2" width="96" height="14" rx="6" fill="#7c2d12"/>'
            '<path d="M-44 12H44Q44 28 0 28Q-44 28 -44 12z" fill="#d9a35a"/></g>')

def tuning(x, y, w=200):
    out = ''
    for i, c in enumerate(('#1f2937',) * 5):
        yy = y + i * 16; out += f'<path d="M{x} {yy}H{x + w}" stroke="#334155" stroke-width="2.5"/>'
    return out

def note(x, y, s=1, col='#111827'):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="12" ry="9" fill="{col}" transform="rotate(-20)"/><path d="M11 -3V-46" stroke="{col}" stroke-width="4"/><path d="M11 -46q16 6 14 24" stroke="{col}" stroke-width="4" fill="none"/></g>'

def ruler(x, y, w=300, h=40, col='#fde68a'):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}" stroke="#a16207" stroke-width="3"/>'
    for i in range(0, int(w) - 10, 10):
        out += f'<path d="M{x + 8 + i} {y}v{h * (.55 if i % 50 == 0 else .3):.0f}" stroke="#a16207" stroke-width="2"/>'
    return out

def coastline(y, amp, col, seed=2):
    r = random.Random(seed); pts = [f'0,{H}', f'0,{y}']
    x = 0
    while x < W:
        x += r.uniform(8, 26); pts.append(f'{x:.0f},{y + r.uniform(-amp, amp):.0f}')
    pts += [f'{W},{y}', f'{W},{H}']
    return f'<polygon points="{" ".join(pts)}" fill="{col}"/>'

def hexpattern(x0, y0, w, h, r, c1='#14b8a6', c2='#0d9488'):
    out = ''; ww = r * math.sqrt(3); j = 0; y = y0
    while y < y0 + h:
        i = 0; x = x0 + (ww / 2 if j % 2 else 0)
        while x < x0 + w:
            out += hexagon(x, y, r * .94, c1 if (i + j) % 2 else c2, '#0f172a', 2)
            x += ww; i += 1
        y += r * 1.5; j += 1
    return out

def building_pentagon(cx, y, r=120, col='#cbd5e1'):
    pts = ' '.join(f'{cx + r * math.cos(math.radians(-90 + 72 * i)):.0f},{y - r + r * math.sin(math.radians(-90 + 72 * i)) + r * .6:.0f}' for i in range(5))
    return f'<polygon points="{pts}" fill="{col}" stroke="#64748b" stroke-width="6" stroke-linejoin="round"/>'

def tower_lean(x, y, h=200, lean=14, col='#f1ead6'):
    out = f'<g transform="translate({x} {y}) rotate({lean})">'
    out += f'<rect x="-30" y="{-h}" width="60" height="{h}" rx="6" fill="{col}"/>'
    for i in range(1, 7):
        out += f'<rect x="-30" y="{-h + i * h / 7:.0f}" width="60" height="6" fill="#cfc4a4"/>' + ''.join(f'<rect x="{-24 + k * 14}" y="{-h + i * h / 7 + 12:.0f}" width="8" height="14" rx="4" fill="#8a7b5a"/>' for k in range(4))
    return out + '</g>'

def scale_pan(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0V-80M-60 -70H60" stroke="#475569" stroke-width="6" stroke-linecap="round"/><path d="M-60 -70L-80 -30M-60 -70L-40 -30M60 -70L40 -30M60 -70L80 -30" stroke="#475569" stroke-width="3"/>'
            '<path d="M-90 -30H-30Q-34 -10 -60 -8Q-86 -10 -90 -30z" fill="#fbbf24"/><path d="M30 -30H90Q86 -10 60 -8Q34 -10 30 -30z" fill="#fbbf24"/><path d="M-20 0H20" stroke="#475569" stroke-width="8" stroke-linecap="round"/></g>')

def sheet_notes(x, y, n=3, seed=3):
    r = random.Random(seed); out = ''
    for i in range(n):
        out += sheet(x + i * 90 + r.uniform(-10, 10), y + r.uniform(-14, 14), 150, 100, '#f8f1dc')
    return out

def thermometer(x, y, h=120, level=.6):
    return (f'<rect x="{x - 10}" y="{y - h}" width="20" height="{h}" rx="10" fill="#f8fafc" stroke="#94a3b8" stroke-width="3"/><rect x="{x - 5}" y="{y - h * level:.0f}" width="10" height="{h * level:.0f}" rx="5" fill="#ef4444"/><circle cx="{x}" cy="{y + 6}" r="16" fill="#ef4444" stroke="#94a3b8" stroke-width="3"/>')

def spinner(cx, cy, r, cols=('#ef4444', '#3b82f6', '#3b82f6', '#3b82f6')):
    out = ''; n = len(cols)
    for i, c in enumerate(cols):
        a0 = math.radians(i * 360 / n - 90); a1 = math.radians((i + 1) * 360 / n - 90)
        out += f'<path d="M{cx} {cy}L{cx + r * math.cos(a0):.0f} {cy + r * math.sin(a0):.0f}A{r} {r} 0 0 1 {cx + r * math.cos(a1):.0f} {cy + r * math.sin(a1):.0f}z" fill="{c}" stroke="#fff" stroke-width="4"/>'
    return out + f'<path d="M{cx} {cy}L{cx + r * .8:.0f} {cy - r * .3:.0f}" stroke="#111827" stroke-width="6" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="8" fill="#111827"/>'

def marbles(x, y, n=10, seed=4, spread=60):
    r = random.Random(seed)
    return ''.join(f'<circle cx="{x + r.uniform(-spread, spread):.0f}" cy="{y + r.uniform(-spread * .3, spread * .3):.0f}" r="9" fill="{r.choice(["#ef4444", "#3b82f6", "#22c55e", "#fbbf24"])}"/><circle cx="{x + r.uniform(-spread, spread) - 2:.0f}" cy="{y - 2:.0f}" r="0"/>' for _ in range(n))
