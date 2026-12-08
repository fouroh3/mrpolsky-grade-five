import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'math3'))
from artlib import *
S = {}
def sc(name, *parts): S[name] = scene_(*parts)

def nymph(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="15" ry="8" fill="#e9d7a8" stroke="#8a6a3a" stroke-width="2"/>'
            '<path d="M-12 4l-8 7M-4 6l-6 9M5 6l-2 10M-12 -3l-9-5" stroke="#8a6a3a" stroke-width="2" stroke-linecap="round"/><circle cx="11" cy="-2" r="2" fill="#7a2a1a"/></g>')
def cicada(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="13" ry="6" fill="#1f2937"/><circle cx="12" cy="-1" r="5" fill="#1f2937"/><circle cx="14" cy="-2" r="2.2" fill="#ef4444"/>'
            '<ellipse cx="-2" cy="-6" rx="15" ry="5" fill="#fde68a" fill-opacity=".55" stroke="#d9a441" stroke-width="1" transform="rotate(-18 -2 -6)"/></g>')

# 1 underground
roots = ''.join(f'<path d="M{x} 70Q{x + dx} 160 {x + dx * 1.6} 250" stroke="#8a5a2d" stroke-width="{w}" fill="none" stroke-linecap="round"/>' for x, dx, w in ((120, -30, 6), (260, 25, 5), (400, -20, 7), (560, 30, 5), (690, -25, 6)))
sc('divisibility-1', sky('#9fd0ee', '#cfe8f3', '#f6ecc8', 0, 120), ground(100, '#6fae5a', 40),
   '<rect x="0" y="130" width="800" height="320" fill="#7a5230"/>', '<rect x="0" y="250" width="800" height="200" fill="#6a4426"/>', '<rect x="0" y="350" width="800" height="100" fill="#573619"/>',
   tree(400, 112, 190) if 'tree' in globals() else '', roots,
   *[nymph(x, y, s, r) for x, y, s, r in ((160, 280, 1.2, -10), (290, 330, 1, 12), (440, 300, 1.3, 0), (560, 360, 1.1, -14), (680, 290, 1.2, 8), (220, 400, 1, 4), (500, 410, 1.2, -6))])
# 2 emergence at dusk
trunks = ''.join(f'<rect x="{x}" y="60" width="{w}" height="390" fill="#3a2a1c"/><rect x="{x + 6}" y="60" width="{max(w - 22, 8)}" height="390" fill="#4a3624" fill-opacity=".7"/>' for x, w in ((90, 70), (300, 90), (520, 76), (700, 60)))
bugs = ''.join(cicada(x + (i * 17) % (w - 14) + 7, 90 + (i * 53) % 330, .8, -80 + (i * 29) % 160) for x, w in ((90, 70), (300, 90), (520, 76), (700, 60)) for i in range(14))
sc('divisibility-2', sky('#2a1f4a', '#a8527a', '#f2a65a'), glowdisc(620, 110, 60, '#fde68a', .25), sun(620, 110, 30, '#fff1c1'), ground(380, '#27301f'), trunks, bugs,
   ''.join(cicada(30 + i * 61, 395 + (i % 3) * 14, 1.1, (i * 41) % 60 - 30) for i in range(13)))
# 3 cycles that rarely meet
def track(y, k, col, n=36):
    x0, dx = 60, 19
    return f'<path d="M{x0 - 14} {y}H{x0 + dx * n}" stroke="#cbd5e1" stroke-width="3"/>' + ''.join(
        f'<circle cx="{x0 + dx * i}" cy="{y}" r="{9 if i % k == 0 else 3}" fill="{col if i % k == 0 else "#94a3b8"}"/>' for i in range(1, n + 1))
cols = ''.join(f'<rect x="{60 + 19 * i - 13}" y="80" width="26" height="290" rx="13" fill="#ef4444" fill-opacity=".14"/>' for i in (12, 24, 36))
cols2 = ''.join(f'<rect x="{60 + 19 * i - 13}" y="80" width="26" height="290" rx="13" fill="#f59e0b" fill-opacity=".16"/>' for i in (20,))
sc('divisibility-3', sky('#eef4fb', '#f6f9fd', '#ffffff'), '<rect x="30" y="50" width="740" height="350" rx="22" fill="#fff" stroke="#cbd5e1" stroke-width="3"/>', cols, cols2,
   track(130, 4, '#ef4444'), track(220, 6, '#3b82f6'), track(310, 5, '#16a34a'),
   cicada(60, 360, 1.1, 0))
