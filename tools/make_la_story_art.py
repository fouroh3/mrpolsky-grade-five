"""Story panel art for the Language Arts 'Meet the author' lessons (4 scenes each). Drawn in code, no text or digits.
Run: python3 tools/make_la_story_art.py   (also writes /tmp/la-sheet.html)"""
import pathlib, sys, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ancient_art_lib import *

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'site/assets/units/la/story'; OUT.mkdir(parents=True, exist_ok=True)
S = {}
def scene(name, *parts): S[name] = frame(''.join(parts))

def pine(x, y, h=120, col='#1f4d3a', dark='#153629'):
    w = h * .42
    return (f'<g><rect x="{x - 3}" y="{y - 8}" width="6" height="12" fill="#3b2a1a"/>' + ''.join(
        f'<path d="M{x - w * (1 - i * .2) / 2:.0f} {y - h * i * .24:.0f}L{x:.0f} {y - h * (i * .24 + .42):.0f}L{x + w * (1 - i * .2) / 2:.0f} {y - h * i * .24:.0f}z" fill="{col if i % 2 else dark}"/>' for i in range(4)) + '</g>')
def pines(x0, x1, y, n, seed=1, h=(80, 150), col='#1f4d3a', dark='#153629'):
    r = random.Random(seed); return ''.join(pine(r.uniform(x0, x1), y + r.uniform(-6, 10), r.uniform(*h), col, dark) for _ in range(n))
def aurora(seed=2, cols=('#34d399', '#60a5fa', '#a78bfa')):
    r = random.Random(seed); out = ''
    for i, c in enumerate(cols):
        y0 = 70 + i * 38
        d = f'M0 {y0}' + ''.join(f' Q{x + 50} {y0 + r.uniform(-60, 60):.0f} {x + 100} {y0 + r.uniform(-25, 25):.0f}' for x in range(0, 800, 100)) + ' V300 H0z'
        out += f'<path d="{d}" fill="{c}" fill-opacity=".18"/>'
    return out
def dog(x, y, s=1, col='#e5e7eb', dark='#374151'):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-14" rx="20" ry="10" fill="{col}"/><circle cx="20" cy="-22" r="8" fill="{col}"/><path d="M24 -30l4 -8l3 8z" fill="{dark}"/>'
            f'<path d="M-18 -18q-14 -12 -8 -26" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-10 -6v10M10 -6v10M-2 -6v10M16 -6v10" stroke="{dark}" stroke-width="4" stroke-linecap="round"/></g>')
def sled(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 4Q-60 4 -56 -6H50" stroke="#5a3d22" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="-44" y="-30" width="80" height="24" rx="4" fill="#9a3412"/><path d="M-44 -30L-60 -64" stroke="#5a3d22" stroke-width="4"/></g>')
def plane(x, y, s=1, col='#e5e7eb', acc='#dc2626'):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-8)"><path d="M-70 0Q-70 -14 -40 -14H40Q80 -14 90 0Q80 12 40 12H-40Q-70 12 -70 0z" fill="{col}"/><path d="M-70 -2L-90 -30L-72 -30L-48 -8z" fill="{acc}"/>'
            f'<path d="M-10 -12L-26 -44L-6 -44L16 -12z" fill="#cbd5e1"/><path d="M-6 8L-30 30L-10 30L16 8z" fill="#b6c2d1"/><path d="M40 -12h26l8 10H40z" fill="#7dd3fc"/></g>')
def sailboat(x, y, s=1): return boat(x, y, s, '#3b2a1a', '#f5f5f4')
def ferris(cx, cy, r, col='#cbd5e1', cars='#f59e0b', n=24, spokes=True):
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r * .72:.0f}" fill="none" stroke="{col}" stroke-opacity=".6" stroke-width="2"/>'
    for i in range(n):
        a = i * 2 * math.pi / n
        if spokes: out += f'<path d="M{cx} {cy}L{cx + r * math.cos(a):.0f} {cy + r * math.sin(a):.0f}" stroke="{col}" stroke-opacity=".7" stroke-width="2"/>'
        out += f'<rect x="{cx + r * math.cos(a) - 6:.0f}" y="{cy + r * math.sin(a) - 4:.0f}" width="12" height="11" rx="2" fill="{cars}"/>'
    return out + f'<path d="M{cx - r * .6:.0f} {cy + r + 30}L{cx} {cy}L{cx + r * .6:.0f} {cy + r + 30}" stroke="{col}" stroke-width="5" fill="none"/><circle cx="{cx}" cy="{cy}" r="7" fill="{col}"/>'
def bear(x, y, s=1, col='#2b2118'):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-22" rx="30" ry="20" fill="{col}"/><circle cx="30" cy="-30" r="14" fill="{col}"/><circle cx="36" cy="-42" r="5" fill="{col}"/><circle cx="24" cy="-43" r="5" fill="{col}"/>'
            f'<ellipse cx="41" cy="-27" rx="6" ry="5" fill="#a67c52"/><path d="M-18 -6v14M-4 -6v14M14 -6v14M26 -6v14" stroke="{col}" stroke-width="7" stroke-linecap="round"/></g>')
def teddy(x, y, s=1, col='#c98f4e'):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-16" rx="14" ry="16" fill="{col}"/><circle cx="0" cy="-40" r="12" fill="{col}"/><circle cx="-9" cy="-50" r="5" fill="{col}"/><circle cx="9" cy="-50" r="5" fill="{col}"/>'
            f'<circle cx="-4" cy="-42" r="1.6" fill="#2a1a0a"/><circle cx="4" cy="-42" r="1.6" fill="#2a1a0a"/><ellipse cx="0" cy="-37" rx="4" ry="3" fill="#e8c28a"/><path d="M-14 -24l-10 10M14 -24l10 10M-8 0v6M8 0v6" stroke="{col}" stroke-width="6" stroke-linecap="round"/></g>')
def cone(x, y, s=1, scoop='#f9a8d4'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 -60L0 0L22 -60z" fill="#d6a45a"/><circle cx="0" cy="-70" r="26" fill="{scoop}"/><circle cx="-12" cy="-92" r="14" fill="#fde68a"/><circle cx="-6" cy="-100" r="5" fill="#dc2626"/></g>')
def helmet(x, y, r=60):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e5e7eb"/><circle cx="{x}" cy="{y}" r="{r * .72:.0f}" fill="#1e3a5f"/><ellipse cx="{x - r * .2:.0f}" cy="{y - r * .25:.0f}" rx="{r * .22:.0f}" ry="{r * .12:.0f}" fill="#fff" fill-opacity=".55"/><rect x="{x - r * .5:.0f}" y="{y + r * .85:.0f}" width="{r:.0f}" height="{r * .25:.0f}" rx="6" fill="#9ca3af"/>'
def car(x, y, s=1, col='#2563eb'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0V-22Q-70 -30 -60 -30H-40L-24 -52H30L50 -30H66Q72 -30 72 -22V0z" fill="{col}"/><path d="M-20 -48L-34 -30H0V-48zM6 -48V-30H44L28 -48z" fill="#bae6fd"/>'
            '<circle cx="-40" cy="2" r="14" fill="#111827"/><circle cx="42" cy="2" r="14" fill="#111827"/><circle cx="-40" cy="2" r="6" fill="#9ca3af"/><circle cx="42" cy="2" r="6" fill="#9ca3af"/></g>')
def note(x, y, s=1, col='#fde68a'):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{col}"><ellipse cx="0" cy="0" rx="9" ry="7" transform="rotate(-20)"/><rect x="6" y="-30" width="3" height="30"/><path d="M9 -30q14 6 12 18q-4 -8 -12 -8z"/></g>'
def lockers(x0, x1, y0, y1, cols=('#2563eb', '#0ea5e9', '#3b82f6')):
    out = ''; n = int((x1 - x0) / 54)
    for i in range(n):
        out += f'<rect x="{x0 + i * 54}" y="{y0}" width="50" height="{y1 - y0}" rx="3" fill="{cols[i % len(cols)]}"/><path d="M{x0 + i * 54 + 8} {y0 + 24}h34M{x0 + i * 54 + 8} {y0 + 32}h34" stroke="#0b2447" stroke-opacity=".5" stroke-width="2"/>'
    return out
def pole(x, y, h=150):
    return f'<path d="M{x} {y}V{y - h}M{x - 24} {y - h + 14}h48M{x - 18} {y - h + 34}h36" stroke="#3b2a1a" stroke-width="5" stroke-linecap="round"/>'
def train(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-56" width="150" height="46" rx="4" fill="#7c2d12"/><rect x="-108" y="-46" width="22" height="20" fill="#fde68a"/><rect x="-76" y="-46" width="22" height="20" fill="#fde68a"/><rect x="-44" y="-46" width="22" height="20" fill="#fde68a"/>'
            '<rect x="34" y="-76" width="80" height="66" rx="6" fill="#1f2937"/><rect x="82" y="-110" width="16" height="40" fill="#111827"/><circle cx="-90" cy="-2" r="10" fill="#111827"/><circle cx="-40" cy="-2" r="10" fill="#111827"/><circle cx="56" cy="-2" r="14" fill="#111827"/><circle cx="96" cy="-2" r="14" fill="#111827"/></g>')
def paper(x, y, w, h, rot=-3, lines=6):
    ls = ''.join(f'<path d="M{-w / 2 + 16:.0f} {-h / 2 + 24 + i * (h - 48) / max(1, lines - 1):.0f}h{w - 32 - (i % 3) * 30:.0f}" stroke="#6b7280" stroke-width="3" stroke-linecap="round"/>' for i in range(lines))
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="#fbf3dc"/>{ls}</g>'

# ---- Gary Paulsen -------------------------------------------------------------------------------------------------
scene('paulsen-1', sky('#fbbf77', '#f59e6b', '#7c3a5a'), sun(560, 250, 40, '#fde7a8'), hills(300, 14, '#3b4a63', 2, .01, a=.9), water(330, 120, '#e8905f', '#3a3a63', '#ffe0b3', 4), pines(0, 800, 330, 22, 3, (90, 170)), person(120, 400, 54, '#1f2937', robe=False))
scene('paulsen-2', sky('#050b24', '#0b1b45', '#26406b'), stars(110, 5, 240), aurora(3), ground(330, '#dbe7f3'), hills(325, 8, '#c4d3e6', 4), pines(0, 800, 330, 12, 4, (70, 120), '#1b3b36', '#10281f'), ''.join(dog(150 + i * 62, 395 - (i % 2) * 6, 1.1) for i in range(5)), sled(520, 400, 1.2), person(545, 372, 62, '#b91c1c', robe=False), '<path d="M0 410Q400 392 800 412" stroke="#9fb4cd" stroke-opacity=".5" stroke-width="5" fill="none"/>')
scene('paulsen-3', sky('#7dd3fc', '#fcd9a6', '#f9a56b'), sun(220, 270, 46, '#fff3c4'), clouds([(560, 90, 1.2), (160, 70, 1)], '#fff', .6), water(280, 170, '#f6a063', '#264a6e', '#ffe9c2', 6), sailboat(480, 330, 1.9), person(470, 302, 34, '#1f2937', robe=False))
scene('paulsen-4', sky('#9bd0f0', '#cfe8f7', '#fbe7c6'), clouds([(200, 80, 1.3), (600, 110, 1)], '#fff', .8), hills(290, 10, '#2b5d46', 6, .012), pines(0, 800, 300, 28, 7, (90, 160)), water(310, 140, '#3b8fc0', '#1d5a86', '#d0eeff', 5), pines(0, 800, 312, 18, 8, (40, 70), '#2b6a4f', '#1d4f3a'), plane(430, 130, 1.5), '<path d="M300 150Q200 190 80 230" stroke="#fff" stroke-opacity=".5" stroke-width="4" fill="none" stroke-dasharray="3 12"/>')
# ---- R.J. Palacio -------------------------------------------------------------------------------------------------
scene('palacio-1', sky('#bfe3f7', '#e8f4fb', '#fbf2d9'), ground(330, '#d9cdb4'), '<rect x="120" y="120" width="560" height="220" rx="8" fill="#f1e2c8"/><rect x="150" y="150" width="500" height="150" rx="6" fill="#fef9ec"/><rect x="120" y="100" width="560" height="38" rx="8" fill="#ec4899"/>', ''.join(f'<path d="M{130 + i * 56} 138l28 -14l28 14z" fill="#fff" fill-opacity=".5"/>' for i in range(10)),
      cone(250, 292, 1.1), cone(400, 292, 1.1, '#a7f3d0'), cone(550, 292, 1.1, '#fed7aa'), person(180, 420, 82, '#7c3aed'), person(250, 425, 58, '#0ea5e9', robe=False), person(620, 420, 76, '#059669'))
scene('palacio-2', sky('#1b1b4b', '#4b2a6b', '#e0775a'), stars(40, 5, 160), moon(640, 90, 26), ground(360, '#1f2937'), '<path d="M0 360H800" stroke="#fbbf24" stroke-width="4" stroke-dasharray="26 22"/>', hills(330, 18, '#2d1e44', 9, .01), car(380, 372, 1.8, '#2563eb'),
      ''.join(note(520 + i * 70, 190 - (i % 2) * 40 + i * 6, 1.4 - i * .12, '#fde68a') for i in range(4)), '<path d="M470 280q40 -30 80 -30M470 300q50 -50 120 -50" stroke="#fde68a" stroke-opacity=".5" stroke-width="3" fill="none"/>')
scene('palacio-3', sky('#fef3c7', '#fde8b0', '#f6c978'), '<rect x="0" y="300" width="800" height="150" fill="#9a6b3e"/><rect x="0" y="296" width="800" height="12" fill="#7a5230"/>', '<rect x="90" y="60" width="230" height="170" rx="6" fill="#fff"/><path d="M110 90h190M110 120h150M110 150h170M110 180h120" stroke="#9ca3af" stroke-width="5" stroke-linecap="round"/>',
      helmet(470, 230, 70), '<rect x="610" y="250" width="110" height="52" rx="4" fill="#dc2626"/><rect x="610" y="270" width="110" height="10" fill="#fca5a5"/>', '<path d="M620 250q40 -60 80 0" stroke="#78350f" stroke-width="6" fill="none"/>', '<circle cx="680" cy="140" r="30" fill="#fde047"/><path d="M670 130l8 12l12 -4" stroke="#78350f" stroke-width="3" fill="none"/>')
scene('palacio-4', sky('#e0f2fe', '#f0f9ff', '#fffbeb'), '<rect x="0" y="260" width="800" height="190" fill="#cbd5e1"/>', lockers(0, 800, 40, 300), '<rect x="0" y="300" width="800" height="150" fill="#e8dcc0"/>',
      ''.join(person(90 + i * 110, 420 + (i % 2) * 8, 76 + (i % 3) * 6, ('#ec4899', '#3b82f6', '#f59e0b', '#10b981')[i % 4], robe=False, skin=('#7a5230', '#c68642', '#e0ac69', '#a0673a')[i % 4]) for i in range(7)))
# ---- Natalie Babbitt ----------------------------------------------------------------------------------------------
scene('babbitt-1', sky('#243b6b', '#7a5a8a', '#f4a55e'), stars(50, 4, 150), moon(120, 90, 22), hills(360, 8, '#2a2f4a', 3), ground(375, '#2a2f4a'), ferris(400, 190, 150, '#e5e7eb', '#fbbf24', 24), '<rect x="60" y="388" width="680" height="14" fill="#44403c"/>', ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#fde68a"/>' for x in range(70, 740, 46) for y in (384,)), crowd(80, 720, 420, 18, 3, 40))
scene('babbitt-2', sky('#fde68a', '#f9d27a', '#e8a96a'), sun(620, 120, 44, '#fff3c4'), rays(620, 120, 12, 70, 900, '#fff3c4', .08), hills(300, 12, '#7aa05a', 3), ground(340, '#8ab55e'),
      '<path d="M400 360Q380 250 400 150" stroke="#5a3d22" stroke-width="40" fill="none" stroke-linecap="round"/>' + f'<g fill="#3f7a3b"><circle cx="360" cy="130" r="80"/><circle cx="440" cy="120" r="90"/><circle cx="400" cy="70" r="70"/></g><g fill="#4d9647" fill-opacity=".7"><circle cx="340" cy="110" r="50"/><circle cx="460" cy="100" r="55"/></g>', '<ellipse cx="400" cy="385" rx="70" ry="16" fill="#38bdf8"/><ellipse cx="400" cy="382" rx="50" ry="8" fill="#bae6fd" fill-opacity=".7"/>', person(560, 400, 62, '#1d4ed8', robe=True), person(220, 410, 52, '#9a3412'))
scene('babbitt-3', sky('#9bd0f0', '#cfe8f3', '#f2f0d0'), clouds([(220, 90, 1.2), (620, 70, 1)], '#fff', .85), hills(250, 10, '#6a9a52', 5), water(260, 190, '#4aa3c7', '#1f6b8f', '#d8f3ff', 7), '<ellipse cx="400" cy="350" rx="150" ry="22" fill="none" stroke="#d8f3ff" stroke-opacity=".6" stroke-width="3"/><ellipse cx="400" cy="350" rx="90" ry="12" fill="none" stroke="#d8f3ff" stroke-opacity=".6" stroke-width="3"/>',
      boat(400, 340, 1.4, '#7a4a28', '#fff'), reeds(0, 800, 255, 4, '#3b7d3a', 40), ''.join(f'<path d="M{x} {y}l12 -5m-12 5l12 5m-12 -5h-18" stroke="#2563eb" stroke-width="2.4"/>' for x, y in ((140, 170), (620, 150), (700, 210))))
scene('babbitt-4', sky('#2a1a4a', '#6a3a6a', '#f2a65e'), stars(60, 6, 150), moon(660, 80, 24), ground(360, '#1f2a1f'), hills(345, 10, '#243424', 5), ferris(400, 230, 130, '#e8dcc0', '#fbbf24', 20, True), ''.join(f'<rect x="{200 + i * 70}" y="372" width="40" height="14" fill="#44403c"/>' for i in range(6)), '<circle cx="400" cy="100" r="9" fill="#fff3c4"/>')
# ---- The real Winnie ----------------------------------------------------------------------------------------------
scene('winnie-1', sky('#9bd0f0', '#cfe8f3', '#f2ead0'), clouds([(200, 80, 1.2), (580, 100, 1)], '#fff', .8), hills(250, 12, '#3f7a4a', 4), pines(0, 800, 280, 20, 3, (80, 150)), ground(330, '#8b7355'), '<rect x="0" y="372" width="800" height="12" fill="#3f3f46"/><rect x="0" y="384" width="800" height="66" fill="#52525b"/>', '<rect x="470" y="300" width="250" height="72" fill="#a16207"/><rect x="460" y="286" width="270" height="18" fill="#7c2d12"/>',
      train(260, 372, 1.0), person(540, 372, 74, '#3f6212', hat='soldier'), bear(600, 372, .8))
scene('winnie-2', sky('#1e3a5f', '#4a6a8f', '#d9a066'), sun(150, 200, 30, '#fde7a8'), water(250, 200, '#385a80', '#14263f', '#a5c8ee', 5), ship(450, 290, 1.7, '#3a2a1c', '#f1e6c9', '#7f1d1d'), '<path d="M0 300Q200 280 420 300" stroke="#fff" stroke-opacity=".3" stroke-width="3" fill="none"/>', person(560, 235, 40, '#3f6212', hat='soldier'), bear(595, 252, .55))
scene('winnie-3', sky('#fde68a', '#fcd9a6', '#d1e8b0'), sun(660, 100, 34, '#fff7d6'), hills(260, 12, '#6b9a4e', 3), ground(330, '#8ab55e'), '<g stroke="#44403c" stroke-width="5"><path d="M40 190V400M100 190V400M160 190V400M220 190V400M280 190V400M340 190V400"/><path d="M30 200H350M30 380H350"/></g>', bear(190, 395, 1.1), teddy(520, 405, 1.4), person(450, 405, 70, '#2563eb', robe=False, skin='#e0b080'), '<path d="M0 400H800" stroke="#6b8f45" stroke-width="4" stroke-opacity=".5"/>')
scene('winnie-4', sky('#fef3c7', '#fde8b0', '#d9eab0'), sun(130, 110, 36, '#fff7d6'), hills(250, 14, '#8bbd6a', 6), hills(300, 12, '#5e9a4c', 7), pines(380, 780, 330, 9, 8, (80, 130), '#2f6a3b', '#245230'), ground(340, '#79ab55'),
      teddy(330, 410, 2.0), '<path d="M520 402q-18 -20 0 -40h46q18 20 0 40z" fill="#c2410c"/><ellipse cx="543" cy="362" rx="26" ry="6" fill="#7c2d12"/><path d="M530 396h26" stroke="#fde68a" stroke-width="6" stroke-linecap="round"/>', ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#fde047"/>' for x, y in ((560, 340), (580, 320), (610, 300), (640, 270))))
# ---- Telegram words (grammar) -------------------------------------------------------------------------------------
scene('telegram-1', sky('#f9c784', '#f2a56a', '#7a4a5a'), sun(640, 260, 40, '#fde7a8'), ground(340, '#6b7a4a'), hills(335, 10, '#586a3e', 3), ''.join(pole(60 + i * 150, 400 - i * 6, 170 - i * 12) for i in range(6)), '<path d="M36 252Q130 276 210 255T360 258T510 262T660 266T800 272" stroke="#1f2937" stroke-width="2" fill="none"/><path d="M36 270Q130 296 210 272T360 276T510 280T660 284T800 290" stroke="#1f2937" stroke-width="2" fill="none"/>', bird(300, 220, 1.1), bird(340, 200, 1))
scene('telegram-2', sky('#2a2a3a', '#3a3a52', '#4a3a3a'), '<rect x="0" y="330" width="800" height="120" fill="#5a3d22"/>', '<rect x="260" y="230" width="280" height="100" rx="8" fill="#92400e"/><rect x="300" y="200" width="200" height="30" rx="6" fill="#b45309"/><circle cx="400" cy="190" r="14" fill="#fbbf24"/><path d="M400 196v-40" stroke="#fbbf24" stroke-width="8" stroke-linecap="round"/>',
      fire_glow(400, 200, 230, '#fbbf24', .25), person(180, 330, 130, '#475569', robe=False, skin='#d6a77a'), paper(620, 300, 130, 90, 6, 4))
scene('telegram-3', sky('#fef3c7', '#fde8b0', '#e8d4a0'), '<rect x="0" y="330" width="800" height="120" fill="#a07a4a"/>', paper(400, 220, 440, 250, -2, 6), '<g fill="#111827" fill-opacity=".85">' + ''.join(f'<rect x="{200 + i * 38}" y="{130 + (i % 3) * 56}" width="{[24, 12, 30, 8, 20][i % 5]}" height="10" rx="3"/>' for i in range(8)) + '</g>', '<circle cx="640" cy="360" r="20" fill="#fbbf24"/><circle cx="640" cy="360" r="14" fill="#f59e0b"/>', '<circle cx="560" cy="372" r="16" fill="#d1d5db"/>')
scene('telegram-4', sky('#c7e2f8', '#e8f2fb', '#fff7e0'), clouds([(200, 80, 1.1), (600, 60, .9)], '#fff', .8), '<rect x="0" y="320" width="800" height="130" fill="#d4c5a0"/>', '<rect x="300" y="100" width="200" height="320" rx="26" fill="#1f2937"/><rect x="314" y="124" width="172" height="270" rx="10" fill="#e0f2fe"/>',
      '<rect x="330" y="150" width="130" height="34" rx="14" fill="#38bdf8"/><rect x="340" y="200" width="140" height="34" rx="14" fill="#e5e7eb"/><rect x="330" y="250" width="100" height="34" rx="14" fill="#38bdf8"/><rect x="340" y="300" width="120" height="34" rx="14" fill="#e5e7eb"/>', pole(100, 330, 150), pole(700, 330, 150))

if __name__ == '__main__':
    for name, svg in S.items():
        (OUT / f'{name}.svg').write_text(svg)
    html = '<body style="background:#222;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:6px;padding:6px">' + ''.join(f'<div><img src="file://{OUT}/{n}.svg" style="width:100%;display:block"><small style="color:#fff">{n}</small></div>' for n in S) + '</body>'
    pathlib.Path('/tmp/la-sheet.html').write_text(html)
    print(len(S), 'scenes')
