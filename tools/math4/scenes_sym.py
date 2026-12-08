"""Scenes for Symmetry (800x450, code-drawn, no text or digits)."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'math3'))
from artlib import *
S = {}
def sc(name, *parts): S[name] = scene_(*parts)
def flake(cx, cy, r, col='#e0f2fe', sw=5):
    o = ''
    for k in range(6):
        a = k * 60
        o += f'<g transform="translate({cx} {cy}) rotate({a})"><path d="M0 0 V{-r}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
        for f in (.35, .6, .82):
            L = r * (.34 if f < .7 else .22)
            o += f'<path d="M0 {-r*f} l{L*.7} {-L*.7} M0 {-r*f} l{-L*.7} {-L*.7}" stroke="{col}" stroke-width="{sw*.8}" stroke-linecap="round"/>'
        o += '</g>'
    return o
# 1 snowflake photographer: big flake, tripod camera at an angle
stars = ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff"/>' for x, y in ((60, 60), (140, 120), (300, 40), (700, 70), (760, 150), (620, 30), (40, 200), (740, 260)))
sc('sym-1', sky('#0f172a', '#1e3a5f', '#334e7a'), '<rect x="0" y="360" width="800" height="90" fill="#e2e8f0"/>', stars,
   '<circle cx="470" cy="190" r="140" fill="#0b1220" stroke="#64748b" stroke-width="8"/>', flake(470, 190, 118), flake(120, 110, 30, '#bae6fd', 3), flake(700, 330, 24, '#bae6fd', 3),
   '<rect x="130" y="250" width="150" height="80" rx="8" fill="#7c4a1d" stroke="#3b2208" stroke-width="5"/><path d="M280 270 l60 -14 v60 l-60 -14z" fill="#334155"/><circle cx="345" cy="286" r="26" fill="#0b1220" stroke="#94a3b8" stroke-width="6"/><path d="M160 330 l-30 50 M250 330 l30 50" stroke="#3b2208" stroke-width="8"/>',
   person(90, 400, 150, '#1f2937', robe=False, hat='cap'))
# 2 tide pool: sea stars in five arms
def star5(cx, cy, R, r, col, rot=-90):
    pts = []
    for i in range(10):
        a = math.radians(rot + i * 36); rr = R if i % 2 == 0 else r
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="#7c2d12" stroke-width="4" stroke-linejoin="round"/>' + ''.join(f'<circle cx="{cx + (R * .55) * math.cos(math.radians(rot + i * 72)):.1f}" cy="{cy + (R * .55) * math.sin(math.radians(rot + i * 72)):.1f}" r="{R*.05+2}" fill="#fde68a"/>' for i in range(5))
sc('sym-2', sky('#7dd3fc', '#38bdf8', '#0ea5e9'), '<rect x="0" y="250" width="800" height="200" fill="#0369a1"/><path d="M0 330q200 -40 400 0t400 0V450H0z" fill="#075985"/>',
   '<path d="M0 450 V370 q80 -60 180 -20 t170 30 v70z M450 450 V380 q100 -60 200 -10 t150 20 v60z" fill="#64748b"/><path d="M0 450 V400 q120 -30 240 0 t200 10 v40z" fill="#475569"/>',
   star5(260, 340, 100, 42, '#f97316'), star5(570, 360, 70, 30, '#ef4444', -70), star5(700, 280, 36, 16, '#fb923c', -100),
   '<path d="M60 360 q10 -40 20 0 M100 360 q10 -50 20 0" stroke="#4ade80" stroke-width="6" fill="none" stroke-linecap="round"/>')
# 3 face with mirror line
sc('sym-3', sky('#fde68a', '#fbcfe8', '#ddd6fe'), '<rect x="0" y="380" width="800" height="70" fill="#a78bfa"/>',
   '<ellipse cx="400" cy="215" rx="130" ry="165" fill="#f1c9a5" stroke="#7c4a1d" stroke-width="6"/>',
   '<path d="M400 50 V380" stroke="#dc2626" stroke-width="6" stroke-dasharray="14 10"/>',
   '<ellipse cx="350" cy="190" rx="26" ry="16" fill="#fff" stroke="#3b2208" stroke-width="4"/><circle cx="350" cy="190" r="9" fill="#3b2208"/><ellipse cx="450" cy="190" rx="26" ry="16" fill="#fff" stroke="#3b2208" stroke-width="4"/><circle cx="450" cy="190" r="9" fill="#3b2208"/>',
   '<path d="M330 150 q20 -16 42 -4 M470 150 q-20 -16 -42 -4" stroke="#3b2208" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M400 200 v50 q-14 10 -22 0 M400 250 q14 10 22 0" stroke="#7c4a1d" stroke-width="5" fill="none"/>',
   '<path d="M350 300 q50 40 100 0" stroke="#b91c1c" stroke-width="8" fill="none" stroke-linecap="round"/>',
   '<path d="M260 120 q140 -110 280 0 q-20 -60 -140 -70 q-120 10 -140 70z" fill="#3b2208"/>',
   '<rect x="610" y="120" width="120" height="250" rx="60" fill="#e0f2fe" stroke="#7c4a1d" stroke-width="8"/><path d="M640 160 q20 -20 40 0" stroke="#fff" stroke-width="6" fill="none"/>')
