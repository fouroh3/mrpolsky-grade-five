from artlib import *
S = {}
def sc(name, *parts): S[name] = scene_(*parts)
DAY = lambda: sky('#8ec5e8', '#cfe8f3', '#f6ecc8')
WARM = lambda: sky('#fcd9a1', '#f7b267', '#e08a5b')
NIGHT = lambda: sky('#0b1226', '#16264a', '#2a3a66')
def stairs_blocks(x, y, n, s, col, flip=False):
    out = ''
    for i in range(n):
        h = (i + 1) * s
        xx = x + (n - 1 - i) * s if flip else x + i * s
        out += f'<rect x="{xx}" y="{y - (h if not flip else h)}" width="{s - 3}" height="{h}" fill="{col}" fill-opacity=".92" rx="3"/>'
    return out

# ---- Whole Number Operations -------------------------------------------------------------------------------------
n = 'add-and-subtract'
sc(f'{n}-1', WARM(), sun(620, 120, 36, '#ffe9b0'), hills(300, 8, '#c98d4e', 3), ground(330, '#d9a86a'), water(380, 70, '#3a86a8', '#1f5f7e'), palm(100, 340, 120), palm(700, 340, 100), reeds(0, 800, 372, 3, '#4d7c3a', 30),
   f'<rect x="270" y="318" width="260" height="22" rx="4" fill="#8a5a2d"/>', papyrus(400, 290, 220, 100, -2), person(300, 322, 90, '#f1e6cc', robe=True, hat='cap', accent='#c9a96e'))
sc(f'{n}-2', sky('#fde7b8', '#f6c982', '#e7a45e'), sun(160, 100, 32, '#fff4d1'), ground(330, '#d9b878'), temple_front(560, 335, 330, 210), tent(150, 350, 150, 90, '#a9382f'), crowd(250, 480, 360, 6, 4, 54, ('#e8dcc0', '#c9a96e', '#7c2d12')),
   person(210, 375, 80, '#1e3a5f', robe=False, hat='cap'), person(290, 378, 78, '#e8dcc0', robe=True, arm_up=True), papyrus(250, 300, 100, 50, -8), palm(730, 345, 120))
sc(f'{n}-3', sky('#2a2f45', '#3a3f58', '#575b73'), ground(360, '#4a4338'), column(100, 360, 34, 260, '#cfc6b0', '#a8a08a'), column(700, 360, 34, 260, '#cfc6b0', '#a8a08a'), fire_glow(400, 250, 260, '#fde68a', .22),
   f'<rect x="250" y="270" width="300" height="130" rx="10" fill="#6b4a2b"/><rect x="262" y="282" width="276" height="106" rx="6" fill="#1f2937" fill-opacity=".7"/>', papyrus(400, 335, 240, 80, 0), person(190, 400, 90, '#9a3412', robe=True), person(620, 402, 86, '#1e3a8a', robe=False))

n = 'multiply'
sc(f'{n}-1', sky('#2a1f4a', '#5a3a6a', '#c97a5a'), glowdisc(400, 160, 40, '#fde68a', .25), temple(400, 410, 560, 250, '#c9b48a', '#9a8660', 6), f'<rect x="355" y="260" width="90" height="150" rx="6" fill="#7c2d12"/><rect x="345" y="250" width="110" height="20" rx="6" fill="#fbbf24"/>',
   person(400, 262, 78, '#7c2d12', robe=True, hat='crown'), person(210, 412, 80, '#1e3a8a', robe=True, arm_up=True), person(600, 414, 76, '#c8b08a', robe=True), torch(130, 412, 80), torch(670, 412, 80))
sc(f'{n}-2', sky('#fcd9a1', '#f7b267', '#c98a5a'), ground(320, '#8a6a4a'), f'<g transform="translate(150 150)">{chessboard(0, 0, 62, 8, "#f1e3c2", "#7a4a2a")}</g>',
   rice(165, 165, 2, 0), ''.join(f'<ellipse cx="{150 + 31 + c * 62}" cy="{150 + 31 + r * 62}" rx="{4 + c * 1.5 + r * .3:.0f}" ry="{2.5 + c * .8:.0f}" fill="#fffbe6" fill-opacity=".95"/>' for r, c in ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (0, 3))), person(110, 440, 90, '#1e3a8a', robe=True, hat='cap', arm_up=True), person(700, 445, 100, '#7c2d12', robe=True, hat='crown'))
sc(f'{n}-3', sky('#1b2540', '#2f3a62', '#6a5a7a'), stars(60, 5, 200), mountain(400, 440, 760, 400, '#e5d8b0', '#fffbe6', '#c9b27a'), rice(400, 250, 300, 220, 3), rice(300, 330, 200, 160, 5), person(640, 440, 40, '#7c2d12', robe=True, hat='crown'), person(580, 442, 36, '#1e3a8a', robe=True), sack(140, 440, 1.2), sack(200, 444, 1))

n = 'long-division'
sc(f'{n}-1', DAY(), sun(120, 110, 30, '#fff7d6'), clouds([(560, 90, 1), (300, 70, .8)]), hills(300, 8, '#7a9a6a', 2), ground(330, '#d9c38a'), water(350, 100, '#2c7da0', '#1b4965'), tower_lean(640, 340, 230, 4), ship(250, 380, 1.1, '#4a3320', '#f1e6cc'), person(480, 345, 70, '#7c2d12', robe=True, hat='cap'))
sc(f'{n}-2', sky('#f4d9a3', '#e9b878', '#b98a5a'), ground(330, '#a8793f'), f'<rect x="120" y="200" width="560" height="220" rx="10" fill="#6b4a2b"/>', sheet(400, 300, 480, 180, '#f4ead0'), ship(400, 300, 1.15, '#4a3320', '#e7d9b8', '#9b2c2c'), f'<path d="M180 330h440M180 350h330" stroke="#7a5a3a" stroke-opacity=".5" stroke-width="3"/>', person(90, 440, 100, '#1e3a8a', robe=True, hat='cap', arm_up=True))
sc(f'{n}-3', sky('#e8f1f8', '#f4f7fb', '#fff'), f'<rect x="80" y="60" width="640" height="330" rx="16" fill="#fff" stroke="#cbd5e1" stroke-width="4"/>',
   ''.join(f'<path d="M110 {110 + i * 40}H690" stroke="#bfdbfe" stroke-width="2.5"/>' for i in range(7)), f'<path d="M300 150V330M300 150H520" stroke="#334155" stroke-width="7" stroke-linecap="round"/>',
   ''.join(f'<circle cx="{340 + i * 46}" cy="125" r="13" fill="#1d4ed8" fill-opacity=".85"/>' for i in range(4)), ''.join(f'<rect x="{200 + i * 34}" y="{210 + (i % 2) * 52}" width="20" height="20" rx="4" fill="#f97316" fill-opacity=".85"/>' for i in range(2)), f'<g transform="translate(600 330) rotate(-35)"><rect width="150" height="16" rx="6" fill="#fbbf24"/><polygon points="150,0 172,8 150,16" fill="#f1d7a0"/><rect x="-14" width="14" height="16" rx="4" fill="#ef4444"/></g>')

n = 'long-division-2-digit'
sc(f'{n}-1', WARM(), sun(650, 110, 34, '#fff3c4'), ground(330, '#d9b878'), water(350, 100, '#2c88b0', '#1b5e7c', '#c7ecff'), temple(300, 345, 420, 190, '#f1e6cc', '#cdbb90', 6), '<rect x="270" y="90" width="60" height="44" rx="6" fill="#fff6d1" fill-opacity=".9"/>', person(560, 345, 80, '#e8dcc0', robe=True, hat='cap', arm_up=True), palm(720, 345, 120))
sc(f'{n}-2', sky('#fff1b8', '#ffe08a', '#f2b85a'), sun(400, 20, 44, '#ffffff'), rays(400, 20, 18, 40, 700, '#fff', .12), ground(330, '#d9b878'),
   '<rect x="352" y="300" width="96" height="150" fill="#000" fill-opacity=".35"/><ellipse cx="400" cy="300" rx="48" ry="10" fill="#1b5e7c"/><rect x="346" y="296" width="108" height="10" rx="4" fill="#cdbb90"/><rect x="394" y="40" width="12" height="262" fill="#fffbe0" fill-opacity=".5"/>', person(180, 410, 70, '#e8dcc0', robe=True, arm_up=True), person(620, 412, 70, '#374151', robe=True))
sc(f'{n}-3', sky('#06122a', '#0b1f45', '#16345f'), stars(120, 7, 450), globe(400, 235, 150, '#2b6cb0', '#3f8f5a', True), '<path d="M250 235h300M400 85v300" stroke="#fde68a" stroke-width="2" stroke-opacity=".6"/>',
   '<path d="M400 235L560 150" stroke="#fde68a" stroke-width="3" stroke-dasharray="6 6"/><path d="M400 235L520 160A150 150 0 0 1 560 235z" fill="#fde68a" fill-opacity=".25"/>', person(120, 430, 66, '#e8dcc0', robe=True, arm_up=True), person(690, 432, 60, '#c8b08a', robe=True, staff=True))

n = 'division-danger-zones'
sc(f'{n}-1', sky('#06122a', '#0b1f45', '#16345f'), stars(90, 3, 440), sun(400, 225, 34, '#fde68a'), '<ellipse cx="400" cy="225" rx="250" ry="130" fill="none" stroke="#7dd3fc" stroke-opacity=".5" stroke-width="3" stroke-dasharray="8 8"/>', earth(650, 225, 22), '<circle cx="400" cy="225" r="2" fill="#fff"/>', person(140, 440, 70, '#e8dcc0', robe=True, arm_up=True))
sc(f'{n}-2', sky('#e9dfc4', '#f2ead2', '#f8f3e4'), ground(340, '#b89a6a'), column(90, 380, 32, 250, '#e0d4b4', '#bfae88'), column(710, 380, 32, 250, '#e0d4b4', '#bfae88'), calendar(250, 80, 300, 250, None, '#fff', '#b91c1c'), person(160, 400, 96, '#fff', robe=True, hat='crown', accent='#fbbf24'), person(640, 400, 86, '#7c2d12', robe=True, arm_up=True), fire_glow(400, 200, 260, '#fde68a', .15))
sc(f'{n}-3', sky('#101b3a', '#1f2a56', '#3a3f72'), stars(60, 8, 200), calendar(110, 70, 580, 310, {(i, 2) for i in range(3, 7)} | {(i, 3) for i in range(0, 3)}, '#f1f5f9', '#ef4444'), '<path d="M330 215l-18 -26M380 215l18 -26" stroke="#7f1d1d" stroke-width="0"/>', f'<path d="M280 170L520 250" stroke="#991b1b" stroke-width="6" stroke-linecap="round" stroke-opacity=".7"/>', moon(710, 60, 22))

n = 'fact-fluency'
sc(f'{n}-1', sky('#f4e7c8', '#f2dcb0', '#d9bf8f'), ground(300, '#9a7a52'), f'<rect x="60" y="60" width="680" height="150" rx="10" fill="#1f3b2f" stroke="#7a5a3a" stroke-width="8"/>', ''.join(f'<path d="M{100 + i * 70} {110 + (i % 3) * 22}h40" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>' for i in range(8)),
   person(120, 380, 130, '#334155', robe=False, hat='cap', staff=True), ''.join(f'<rect x="{240 + i * 110}" y="330" width="80" height="14" fill="#7a5a3a"/><rect x="{250 + i * 110}" y="344" width="8" height="40" fill="#5a3d22"/><rect x="{302 + i * 110}" y="344" width="8" height="40" fill="#5a3d22"/>' for i in range(4)), crowd(260, 640, 328, 5, 6, 50, ('#7c2d12', '#1e3a5f', '#4b5563')))
sc(f'{n}-2', sky('#1b2a4a', '#243a66', '#3a4a82'), stars(50, 2, 200), stairs_blocks(120, 390, 10, 28, '#38bdf8'), stairs_blocks(400, 390, 10, 28, '#f472b6', True), '<rect x="120" y="110" width="560" height="4" fill="#fde68a" fill-opacity=".0"/>')
sc(f'{n}-3', sky('#141f3a', '#22305a', '#394a88'), stars(80, 4, 230), ''.join(f'<rect x="{100 + i * 60}" y="{390 - 28 * 10}" width="56" height="{28 * 10}" fill="{"#38bdf8" if i < 5 else "#f472b6"}" fill-opacity=".9" rx="4"/>' for i in range(10)), ''.join(f'<path d="M{100 + i * 60} {390 - 28 * 10}h56" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>' for i in range(10)), glowdisc(400, 250, 140, '#fde68a', .08), '<path d="M100 390H700" stroke="#e5e7eb" stroke-width="5"/>')
