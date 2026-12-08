"""Story panel art for the Ancient Civilizations lessons (4 scenes per lesson). Drawn in code, no text or digits.
Run: python3 tools/make_ancient_story_art.py   (also writes a contact sheet to /tmp/story-sheet.html)"""
import pathlib, sys, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ancient_art_lib import *

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'site/assets/units/ancient-civilizations/story'; OUT.mkdir(parents=True, exist_ok=True)
S = {}

def scene(name, *parts):
    S[name] = frame(''.join(parts))

# 1. What makes a civilization: Uruk and its wall ----------------------------------------------------------------
scene('what-is-a-civilization-1', sky('#f7b267', '#f4845f', '#6d3b4a'), sun(560, 250, 46, '#ffe3a3'), hills(330, 10, '#7a4a3a', 2, .01, a=.8), ground(350, '#8c5a3c'),
      mudbrick_city(40, 760, 360, 3, '#d9aa72', 16, 60), ground(360, '#a8693f'), reeds(0, 800, 410, 4, '#4d7c3a', 30), person(180, 420, 50, '#3b2a1a'), person(620, 425, 54, '#7c2d12'))
scene('what-is-a-civilization-2', sky('#fcd9a1', '#f7b267', '#e08a5b'), sun(130, 120, 36, '#fff1c4'), wall(-10, 810, 360, 120, '#c68e57', '#8f5f35', 22), tower(40, 360, 70, 190, '#c68e57'), tower(690, 360, 70, 190, '#c68e57'),
      ground(360, '#9a6a40'), person(300, 360, 70, '#1f2937', hat='cap', staff=True), person(500, 360, 66, '#7c2d12', hat='crown', arm_up=True), bird(430, 80, 1.3), bird(480, 110, 1))
scene('what-is-a-civilization-3', sky('#fde7b8', '#f9c97a', '#e6a05a'), sun(660, 90, 30, '#fff4d1'), hills(300, 8, '#b47a47', 5, .014), ground(330, '#c58a54'),
      ziggurat(580, 340, 250, 140, 4), mudbrick_city(20, 400, 345, 12, '#dcb27a', 8, 64), crowd(60, 520, 392, 16, 5, 44), amphora(120, 425, 46), amphora(150, 428, 38), sack(690, 420, 1.1), sack(725, 426, .9))
scene('what-is-a-civilization-4', sky('#101b3a', '#2a2a5a', '#7a4a6a'), stars(80, 2, 260), moon(660, 80, 24), ground(340, '#2b2230'), wall(-10, 810, 345, 100, '#6b4a3c', '#4a3128', 22),
      tablet(400, 210, 220, 140, -3, '#d4a56a', '#6b4423', 8, 12), fire_glow(400, 210, 220, '#fbbf24', .2), person(160, 345, 74, '#c8b08a', hat='cap', staff=True), person(650, 345, 70, '#c8b08a', staff=True))

# 2. History detectives: the Rosetta Stone -----------------------------------------------------------------------
scene('history-detectives-1', sky('#8ec5e8', '#cfe8f3', '#f2e2b8'), sun(120, 110, 30, '#fff7d6'), clouds([(560, 90, 1), (300, 60, .8)]), ground(330, '#e0c58f'), hills(325, 6, '#d2b378', 3),
      wall(380, 760, 340, 80, '#b79b6d', '#8a7449', 20), tower(700, 340, 60, 130, '#b79b6d'), palm(90, 345, 130), palm(160, 345, 100), tent(260, 345, 80, 50), person(330, 345, 50, '#1e3a8a', hat='soldier'), person(420, 350, 48, '#1e3a8a', hat='soldier', arm_up=True))
scene('history-detectives-2', sky('#f4d9a3', '#eec07a', '#c98e4e'), sun(640, 130, 34, '#fff1c4'), ground(310, '#d6a967'), hills(300, 8, '#c4954f', 8), rosetta(400, 400, 190, 250, '#3b3f45'),
      fire_glow(400, 280, 230, '#fde68a', .25), person(180, 410, 66, '#1e3a8a', hat='soldier', arm_up=True), person(630, 410, 66, '#1e3a8a', hat='soldier'), person(115, 415, 60, '#1e3a8a', hat='soldier'))
scene('history-detectives-3', sky('#1a1f3a', '#2c2a4a', '#5a3a4a'), stars(60, 4, 200), ground(380, '#2a2330'), rosetta(400, 420, 260, 330, '#40454d'), fire_glow(400, 250, 300, '#fb923c', .22),
      torch(150, 420, 90), torch(650, 420, 90), person(240, 420, 70, '#e5e7eb', robe=True, hat='cap'), person(560, 422, 72, '#7c2d12', robe=True))
scene('history-detectives-4', sky('#f2d49b', '#f6e0b0', '#fff5dc'), sun(700, 90, 28, '#fff'), ground(330, '#e8d6ac'), column(110, 400, 30, 230, '#e0cfa4', '#bfa874'), column(690, 400, 30, 230, '#e0cfa4', '#bfa874'),
      sheet(400, 220, 300, 200, '#f6ecd2'), person(220, 410, 82, '#374151', robe=True), person(590, 412, 76, '#9a3412', robe=True, arm_up=True), pyramid(110, 330, 160, 90, '#e9b872', '#b9833f'))

# 3. Rivers: the Nile's report card -----------------------------------------------------------------------------
scene('rivers-and-coasts-1', sky('#0e1a3a', '#1e3a5f', '#e08a4a'), stars(70, 6, 230), glowdisc(560, 262, 22, '#e0f2fe', .35), '<circle cx="560" cy="262" r="5" fill="#fff"/>', ground(300, '#2a3b2b'), water(318, 132, '#2a5a8a', '#12294a', '#bfe3ff'),
      pyramid(150, 318, 200, 120, '#c99a5c', '#8e6a3a'), palm(660, 318, 110), palm(720, 320, 90), boat(380, 392, 1.2, '#4a3320', '#e8dcc0'))
scene('rivers-and-coasts-2', sky('#9bd0ee', '#cfe8f3', '#f8f0d2'), sun(600, 100, 34, '#fff3c4'), clouds([(220, 100, 1)]), ground(285, '#c9a96e'), hills(285, 5, '#b98f55', 3),
      water(300, 150, '#2c88b0', '#1b5e7c', '#c7ecff'), '<rect x="0" y="300" width="800" height="150" fill="#2c88b0" fill-opacity=".15"/>', palm(70, 300, 100), palm(740, 300, 120), reeds(0, 800, 300, 9, '#3b7d3a', 30), boat(260, 400, 1.3), boat(560, 370, 1), person(130, 300, 50, '#e8dcc0', robe=True))
scene('rivers-and-coasts-3', sky('#fde7b8', '#f6c982', '#e7a45e'), sun(150, 120, 30, '#fff4d1'), ground(220, '#c9a96e'), water(240, 80, '#2c88b0', '#1b5e7c'),
      stairs_down(560, 230, 280, 11, 17, '#d9c9a2'), pillar_marked(250, 400, 250, 40, '#d8c9a2', 18), water(350, 100, '#2c88b0', '#1b5e7c', '#c7ecff', 5), person(430, 270, 66, '#e8dcc0', robe=True, staff=True), person(140, 330, 58, '#c8b08a'))
scene('rivers-and-coasts-4', sky('#fbd38d', '#f6ad55', '#c05621'), sun(400, 210, 50, '#fff0c0'), hills(270, 5, '#8a5a2d', 4), ground(290, '#6b8f3a'), ground(320, '#4f7a2d'),
      ''.join(f'<path d="M{x} 340q4 -24 0 -48M{x + 6} 340q6 -20 2 -44" stroke="#e6c34a" stroke-width="3" fill="none"/>' for x in range(20, 780, 18)), sack(130, 420, 1.4), sack(190, 428, 1.2), grain_pile(560, 430, 200, 70), person(340, 410, 80, '#e8dcc0', robe=True), person(450, 415, 74, '#7c2d12', robe=True, hat='cap', arm_up=True))

# 4. Latitude and longitude: Eratosthenes -----------------------------------------------------------------------
scene('latitude-and-longitude-1', sky('#bfe3f5', '#e8f4ee', '#f8ecc9'), sun(400, 40, 38, '#fff6c8'), rays(400, 40, 16, 40, 600, '#fff6c8', .06), ground(340, '#e3cd98'), water(360, 90, '#2b8fb5', '#1b5e7c', '#d0f0ff'),
      temple(210, 360, 250, 130, '#f1e6cc', '#cdbb90', 5), palm(650, 345, 120), palm(710, 350, 100), person(500, 345, 62, '#e8dcc0', robe=True, hat='cap', arm_up=True))
scene('latitude-and-longitude-2', sky('#fff1b8', '#ffe08a', '#f2b85a'), sun(400, 20, 44, '#ffffff'), rays(400, 20, 18, 40, 700, '#fff', .12), ground(330, '#d9b878'),
      f'<rect x="352" y="300" width="96" height="150" fill="#000" fill-opacity=".35"/><ellipse cx="400" cy="300" rx="48" ry="10" fill="#1b5e7c"/><rect x="346" y="296" width="108" height="10" rx="4" fill="#cdbb90"/><rect x="394" y="40" width="12" height="262" fill="#fffbe0" fill-opacity=".5"/>',
      person(180, 410, 70, '#e8dcc0', robe=True, arm_up=True), person(620, 412, 70, '#374151', robe=True))
scene('latitude-and-longitude-3', sky('#9bd0ee', '#cfe8f3', '#f8f0d2'), sun(560, 40, 30, '#fff6c8'), rays(560, 40, 14, 30, 700, '#fff6c8', .08), ground(320, '#e0c58f'),
      stick_shadow(260, 390, 130, 62), stick_shadow(540, 395, 130, 0, '#4a3320', '#000', 0), f'<path d="M260 260L560 20" stroke="#fde68a" stroke-opacity=".55" stroke-width="2" stroke-dasharray="6 6"/>',
      f'<path d="M260 390L320 390" stroke="#000" stroke-opacity=".3" stroke-width="6" stroke-linecap="round"/>', temple(120, 330, 200, 100, '#f1e6cc', '#cdbb90', 4), palm(700, 400, 100), person(380, 420, 54, '#e8dcc0', robe=True))
scene('latitude-and-longitude-4', sky('#06122a', '#0b1f45', '#16345f'), stars(120, 7, 450), globe(400, 235, 150, '#2b6cb0', '#3f8f5a', True), f'<path d="M250 235h300M400 85v300" stroke="#fde68a" stroke-width="2" stroke-opacity=".6"/>',
      f'<circle cx="438" cy="168" r="7" fill="#fde68a"/><circle cx="438" cy="168" r="18" fill="#fde68a" fill-opacity=".25"/>', person(120, 430, 66, '#e8dcc0', robe=True, arm_up=True), person(690, 432, 60, '#c8b08a', robe=True, staff=True))

# 5. Environment: Pompeii ----------------------------------------------------------------------------------------
scene('environment-and-change-1', sky('#7cc4ee', '#bfe6f5', '#f5f0d5'), sun(650, 90, 28, '#fff7d6'), clouds([(200, 80, 1), (440, 60, .7)]), hills(260, 10, '#6a8f5a', 2, .01), volcano(210, 330, 380, 190, '#6b5a4a', False), ground(330, '#c9a56a'),
      mudbrick_city(330, 780, 350, 5, '#e8c9a0', 9, 60), '<path d="M0 350H800" stroke="#a88a58" stroke-width="3"/>', ground(350, '#bf9a60'), crowd(380, 760, 410, 14, 3, 44, ('#c8b08a', '#9a3412', '#e8dcc0', '#1e3a5f')), amphora(350, 425, 40))
scene('environment-and-change-2', sky('#5a4a5a', '#8a6a5a', '#d68a4a'), glowdisc(210, 230, 60, '#fb923c', .35), plume(210, 230, 240, '#59534f', 6, 1.7), volcano(210, 400, 380, 190, '#4a3b30', True), ground(400, '#6a5a44'),
      ash(160, 3, '#e5e7eb', 400), mudbrick_city(430, 790, 410, 6, '#b8946a', 8, 50), ship(600, 330, .7, '#3a2a1a', '#cdbb90'), water(405, 45, '#3a4a5a', '#1a222c', '#9aa5b5'))
scene('environment-and-change-3', sky('#2a1f2a', '#4a2f2a', '#a8452a'), glowdisc(400, 130, 80, '#fb923c', .35), plume(400, 260, 220, '#2f2b2b', 9, 2), ground(360, '#2a2326'),
      mudbrick_city(40, 780, 380, 9, '#6a5442', 12, 56), ash(220, 5, '#e5e7eb', 450), ship(180, 430, .9, '#3a2a1a', '#cdbb90'), person(500, 420, 70, '#cdbb90', robe=True, arm_up=True), person(560, 422, 62, '#9a3412', robe=True))
scene('environment-and-change-4', sky('#9aa0a8', '#c8c8c8', '#e3e0d6'), ash(160, 8, '#fff', 450), ground(340, '#9a9588'), hills(335, 6, '#8d887c', 3),
      f'<g opacity=".95">{house(70, 350, 120, 80, "#d8b88a", None, True)}{house(300, 350, 150, 100, "#cfae7e", None, True)}{house(560, 350, 120, 70, "#d8b88a", None, True)}</g>',
      ground(350, '#a8a396'), '<path d="M240 392q40 -44 96 -8q30 -4 44 10q-12 24 -60 22q-50 8 -80 -24z" fill="#e8e4d6"/><circle cx="352" cy="372" r="12" fill="#e8e4d6"/>', person(640, 420, 70, '#374151', robe=True, arm_up=True))

# 6. Farms to cities: Kushim and the first writing -------------------------------------------------------------
scene('farms-to-cities-1', sky('#fbd38d', '#f6ad55', '#d98a3a'), sun(620, 150, 40, '#fff0c0'), hills(260, 6, '#b9803f', 3), ground(300, '#7aa03d'), ground(330, '#5f8a2e'),
      ''.join(f'<path d="M{x} 348q5 -26 0 -54M{x + 6} 348q7 -22 2 -48" stroke="#e8c44a" stroke-width="3" fill="none"/>' for x in range(10, 790, 16)), ''.join(person(120 + i * 150, 420 - (i % 2) * 8, 56 + i % 3 * 4, '#7c5a2e', robe=False) for i in range(5)), grain_pile(700, 440, 180, 60))
scene('farms-to-cities-2', sky('#fde7b8', '#f6c982', '#e0a050'), ground(300, '#c9a96e'), mudbrick_city(0, 800, 330, 2, '#d6a96c', 10, 80), f'<rect x="0" y="330" width="800" height="120" fill="#a9733c"/>',
      f'<rect x="250" y="190" width="300" height="140" rx="6" fill="#c68e57"/><rect x="250" y="190" width="300" height="14" fill="#fff" fill-opacity=".14"/><path d="M360 330V250a40 40 0 0 1 80 0V330z" fill="#2b1d10"/>', grain_pile(400, 330, 100, 40, '#e8c44a'),
      sack(180, 428, 1.5), sack(240, 430, 1.3), sack(560, 428, 1.5), sack(620, 430, 1.3), person(400, 440, 80, '#e8dcc0', robe=True, hat='cap', arm_up=True))
scene('farms-to-cities-3', sky('#1b2a41', '#2a3a5a', '#6a4a3a'), fire_glow(400, 270, 300, '#fb923c', .35), ground(350, '#4a3a2a'), tablet(400, 230, 280, 190, -2, '#d9a66a', '#6b4423', 10, 14, 3),
      person(130, 400, 90, '#3b2a1a', robe=True, hat='cap'), person(700, 410, 80, '#7c2d12', robe=True), torch(70, 430, 80), torch(740, 430, 80), amphora(230, 430, 50), amphora(570, 430, 50))
scene('farms-to-cities-4', sky('#101b3a', '#2a3a5a', '#e0a050'), stars(50, 5, 160), ziggurat(580, 350, 280, 160, 4), mudbrick_city(20, 420, 360, 4, '#b9926a', 9, 60), ground(350, '#5a4128'),
      '<path d="M0 350H800" stroke="#fde68a" stroke-opacity=".25" stroke-width="2"/>', tablet(200, 410, 160, 100, 6, '#c6975c', '#6b4423', 6, 9, 7), person(430, 430, 66, '#c8b08a', robe=True, hat='cap'), fire_glow(200, 410, 120, '#fbbf24', .18))

# 7. Markets, money and taxes: Vespasian ------------------------------------------------------------------------
scene('markets-money-and-taxes-1', sky('#8ec5e8', '#cfe8f3', '#f3e7c5'), sun(700, 80, 30, '#fff7d6'), clouds([(250, 70, 1)]), temple(570, 270, 280, 150, '#efe4cb', '#cdbb90', 6), ground(270, '#cdb88a'), ground(300, '#b9a275'),
      aqueduct(-20, 330, 5, 90, 80, '#c2946a'), crowd(40, 780, 420, 18, 11, 48, ('#c8b08a', '#7c2d12', '#e8dcc0', '#1e3a5f', '#6b21a8')), amphora(60, 440, 44), amphora(740, 440, 44))
scene('markets-money-and-taxes-2', sky('#e8dcc0', '#d9c9a2', '#b8a278'), ground(300, '#9b8a64'), f'<rect x="150" y="150" width="500" height="150" fill="#cdb88a"/><rect x="150" y="150" width="500" height="12" fill="#fff" fill-opacity=".18"/>',
      ''.join(f'<path d="M{x} 300V230a22 22 0 0 1 44 0V300z" fill="#2b1d10"/>' for x in (200, 280, 360, 440, 520, 590)), '<path d="M0 300H800" stroke="#6b5a3a" stroke-width="3"/>',
      amphora(120, 410, 70), amphora(680, 412, 70), person(300, 420, 80, '#7c2d12', robe=True, hat='crown'), person(500, 420, 80, '#e8dcc0', robe=True), ground(400, '#8a7a56'), person(300, 440, 80, '#7c2d12', robe=True), person(500, 440, 80, '#e8dcc0', robe=True))
scene('markets-money-and-taxes-3', sky('#5a4a6a', '#8a6a7a', '#d9a06a'), ground(360, '#8a7a5a'), f'<rect x="0" y="230" width="800" height="130" fill="#c8b48a"/><rect x="0" y="230" width="800" height="12" fill="#fff" fill-opacity=".2"/>',
      ''.join(f'<path d="M{x} 360V300a30 30 0 0 1 60 0V360z" fill="#3a2a1a"/>' for x in (80, 220, 360, 500, 640)), person(250, 440, 86, '#6b21a8', robe=True, hat='crown'), person(520, 440, 80, '#e8dcc0', robe=True, arm_up=True),
      coin(360, 280, 26), f'<circle cx="360" cy="280" r="70" fill="#fde68a" fill-opacity=".12"/>', person(160, 440, 64, '#7c5a2e', robe=False), amphora(700, 440, 80))
scene('markets-money-and-taxes-4', sky('#101b3a', '#2a2a5a', '#6a4a5a'), stars(60, 3, 180), moon(660, 80, 24), ground(380, '#3a3226'), coin(200, 250, 70, '#f2c14e', '#c18f1a'), coin(400, 250, 70, '#e8e0cf', '#9aa3b2'), coin(600, 250, 70, '#f2c14e', '#c18f1a'),
      f'<path d="M200 330V380M400 330V380M600 330V380" stroke="#fde68a" stroke-opacity=".3" stroke-width="3"/>', aqueduct(-10, 440, 11, 70, 76, '#6a5a4a'))

# 8. Trade routes: Zhang Qian -----------------------------------------------------------------------------------
scene('trade-routes-1', sky('#fbd38d', '#f6ad55', '#c05621'), sun(620, 120, 36, '#fff0c0'), hills(260, 14, '#8a4a3a', 3, .01), ground(310, '#a8693f'), wall(0, 800, 370, 80, '#b9734a', '#8a4a30', 22), tower(30, 370, 70, 170, '#b9734a'), tower(700, 370, 70, 170, '#b9734a'),
      ''.join(person(230 + i * 70, 432, 62, '#b91c1c', robe=True, hat='soldier') for i in range(5)), horse(560, 435, 1.1, '#5a3a22'), person(420, 432, 76, '#7c2d12', robe=True, hat='crown', staff=True))
scene('trade-routes-2', sky('#e8b97a', '#d9a066', '#b87a48'), ground(300, '#d6a96c'), hills(300, 10, '#c4955a', 2), '<path d="M0 360Q200 330 400 350T800 340V450H0z" fill="#c59858"/>',
      ''.join(spear_line(480, 760, 385, 7, 70, 4)), tent(130, 400, 130, 80, '#8a3a2a'), tent(300, 410, 110, 66, '#7a3a28'), person(560, 420, 70, '#3b2a1a', robe=True, hat='cap'), person(620, 430, 66, '#3b2a1a', robe=True), horse(700, 438, 1.2, '#3a2a1a'), person(220, 435, 76, '#7c2d12', robe=True, staff=True, hat='crown'))
scene('trade-routes-3', sky('#fde7b8', '#f9c97a', '#e6a05a'), sun(120, 90, 30, '#fff4d1'), ground(330, '#d9b878'), hills(330, 18, '#c9a363', 4), camel(220, 430, 1.4), camel(430, 425, 1.2), camel(600, 420, 1),
      person(150, 436, 70, '#7c2d12', robe=True, hat='crown', staff=True), '<path d="M0 400q200 -20 400 0t400 -10" stroke="#fff" stroke-opacity=".2" stroke-width="2" fill="none"/>', f'<path d="M-10 250l60 -90l60 90zM140 250l50 -60l50 60z" fill="#b8905a" fill-opacity=".6"/>')
scene('trade-routes-4', sky('#fde7b8', '#f8cfa0', '#e8a76a'), sun(400, 110, 30, '#fff4d1'), ground(300, '#c9a56a'), f'<rect x="0" y="300" width="800" height="150" fill="#b88a55"/>',
      f'<rect x="60" y="180" width="680" height="12" fill="#6b4a2b"/>' + ''.join(f'<rect x="{x}" y="192" width="6" height="108" fill="#6b4a2b"/>' for x in (70, 730)), tent(160, 330, 150, 130, '#8a3a2a'), tent(640, 330, 150, 130, '#2a6a8a'),
      ''.join(f'<path d="M{150 + i * 72} 200q8 40 -2 80q-10 40 4 60" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round" stroke-opacity=".9"/>' for i, c in enumerate(['#b91c1c', '#f59e0b', '#2563eb', '#16a34a', '#a855f7', '#e11d48'][:6])),
      grain_pile(250, 440, 120, 40, '#d6a043'), amphora(520, 440, 60), person(400, 440, 90, '#e8dcc0', robe=True, hat='cap', arm_up=True))

# 9. Rulers and power: Hatshepsut ------------------------------------------------------------------------------
scene('rulers-and-power-1', sky('#f7c987', '#f0a95a', '#c9703a'), sun(640, 140, 40, '#fff0c0'), pyramid(120, 330, 220, 130, '#e9b872', '#b9833f'), ground(330, '#d9a96e'), hills(330, 6, '#c8914f', 5),
      temple_front(450, 360, 300, 190), ground(360, '#c99a5c'), statue_pharaoh(450, 360, 1.2) if False else '', person(450, 430, 90, '#f5f5f4', robe=True, hat='nemes'), crowd(80, 780, 435, 12, 7, 54, ('#f5f5f4', '#e8dcc0')))
scene('rulers-and-power-2', sky('#9bd0ee', '#cfe8f3', '#f8f0d2'), sun(130, 110, 30, '#fff7d6'), water(270, 180, '#2c88b0', '#1b5e7c', '#c7ecff', 6), ground(262, '#e0c58f'),
      ship(220, 370, 1.2, '#6b4a2b', '#f5ecd0'), ship(560, 360, 1, '#6b4a2b', '#f5ecd0'), palm(720, 280, 120), palm(60, 285, 100), amphora(400, 430, 50))
scene('rulers-and-power-3', sky('#7a4a5a', '#a0654f', '#e0a060'), sun(300, 120, 28, '#ffe3a3'), ground(320, '#c9a96e'), f'<rect x="120" y="130" width="560" height="190" fill="#d9c9a2"/><rect x="120" y="130" width="560" height="14" fill="#fff" fill-opacity=".2"/>',
      ''.join(f'<rect x="{x}" y="130" width="22" height="190" fill="#c4b186"/>' for x in range(150, 680, 70)), statue_pharaoh(250, 320, 1.3), f'<g transform="translate(560 330) rotate(18)"><path d="M-30 0Q-40 -60 -20 -110Q0 -140 24 -112Q34 -70 24 0z" fill="#8a7a5a"/></g>',
      f'<path d="M500 330l90 -4l12 30l-100 10z" fill="#a8977a"/>', person(450, 440, 78, '#1f2937', robe=True, arm_up=True), ash(30, 4, '#e5e7eb', 300))
scene('rulers-and-power-4', sky('#101b3a', '#1e2a4a', '#4a3a4a'), stars(70, 8, 260), ground(360, '#1d1a22'), f'<rect x="300" y="300" width="200" height="60" rx="6" fill="#7a5a30"/><rect x="310" y="290" width="180" height="16" rx="6" fill="#a8803f"/>',
      f'<path d="M330 330h140" stroke="#fde68a" stroke-opacity=".7" stroke-width="3"/>', fire_glow(400, 300, 260, '#fbbf24', .22), '<path d="M392 262q8 -14 16 0q4 14 -8 22q-12 -8 -8 -22z" fill="#e5e7eb" fill-opacity=".9"/>',
      person(180, 430, 80, '#f5f5f4', robe=True, hat='cap'), person(620, 432, 82, '#6b21a8', robe=True, arm_up=True), torch(70, 440, 90), torch(730, 440, 90))

# 10. Social classes: Deir el-Medina strike ----------------------------------------------------------------------
scene('social-classes-1', sky('#f7b267', '#e98c4c', '#8a4a3a'), sun(150, 150, 36, '#ffe3a3'), hills(260, 20, '#a8693f', 2, .008), hills(300, 14, '#8a4a30', 5, .012), ground(350, '#7a4a30'),
      house(120, 390, 70, 50, '#e0c9a0'), house(210, 392, 80, 58, '#d9bf92'), house(320, 390, 70, 50, '#e0c9a0'), house(420, 392, 80, 58, '#d9bf92'), ground(392, '#9a6a40'), crowd(100, 700, 436, 6, 10, 46, ('#e8dcc0', '#c8b08a')))
scene('social-classes-2', sky('#101b3a', '#2a2a4a', '#6a4a3a'), stars(50, 9, 200), ground(330, '#3a2d26'), f'<rect x="250" y="250" width="320" height="80" fill="#2a2018"/>',
      '<path d="M0 330Q200 300 400 320T800 310V450H0z" fill="#3b2a1e"/>', f'<rect x="340" y="270" width="140" height="70" fill="#000" fill-opacity=".5"/>', torch(300, 380, 70), fire_glow(300, 330, 140, '#fb923c', .3), person(450, 380, 70, '#e8dcc0', robe=False), person(520, 382, 70, '#e8dcc0', robe=False), tablet(400, 420, 90, 50, 0, '#c6975c', '#6b4423', 4, 5, 3))
scene('social-classes-3', sky('#f4d9a3', '#eec07a', '#c98e4e'), sun(660, 120, 34, '#fff1c4'), ground(300, '#d6b078'), temple_front(560, 340, 280, 190), ground(340, '#cfa96b'),
      crowd(60, 480, 428, 16, 12, 62, ('#e8dcc0', '#d9c9a2', '#c8b08a')), ''.join(person(120 + i * 72, 440, 66, '#e8dcc0', robe=False) for i in range(5)), person(640, 435, 80, '#f5f5f4', robe=True, hat='nemes'))
scene('social-classes-4', sky('#fde7b8', '#f6c982', '#e0a050'), sun(400, 100, 36, '#fff4d1'), ground(320, '#d9b878'), grain_pile(190, 430, 220, 90), grain_pile(480, 432, 210, 80), sack(640, 430, 1.5), sack(700, 436, 1.3), sack(110, 440, 1.2),
      ''.join(person(250 + i * 62, 440, 68, '#e8dcc0', robe=False) for i in range(4)), person(580, 436, 80, '#2563a8', robe=True, hat='cap', arm_up=True), pyramid(700, 320, 160, 90, '#e9b872', '#b9833f'))

# 11. Rise and fall: Kush, Rome and the buried head ----------------------------------------------------------------
scene('rise-and-fall-of-empires-1', sky('#f7c987', '#f0a95a', '#c9703a'), sun(620, 120, 38, '#fff0c0'), hills(300, 12, '#c28a4a', 4), ground(330, '#d6a65e'),
      pyramid(120, 340, 100, 130, '#d9a56a', '#a8733a'), pyramid(230, 345, 90, 110, '#d9a56a', '#a8733a'), pyramid(330, 340, 70, 90, '#d9a56a', '#a8733a'), palm(520, 350, 100), person(470, 430, 86, '#7c2d12', robe=True, hat='crown', arm_up=True), person(660, 440, 62, '#374151', robe=False))
scene('rise-and-fall-of-empires-2', sky('#b8a07a', '#d9b878', '#e8c88a'), sun(130, 90, 28, '#fff6d1'), ground(330, '#d9b878'), wall(380, 800, 360, 110, '#cdb88a', '#a8977a', 22), tower(700, 360, 70, 180, '#cdb88a'),
      ''.join(person(80 + i * 48, 430 - (i % 2) * 10, 56, '#2f2a24', robe=False) for i in range(7)), spear_line(60, 380, 380, 8, 78), person(560, 360, 60, '#b91c1c', robe=False, hat='soldier'), '<path d="M400 330q-30 -90 10 -130" stroke="#6b7280" stroke-width="22" stroke-opacity=".5" fill="none"/>')
scene('rise-and-fall-of-empires-3', sky('#6a8aa8', '#a8bcc8', '#e8e0c8'), ground(340, '#d9c9a2'), hills(340, 6, '#c9b88f', 8), person(250, 430, 86, '#1f2937', robe=True, hat='crown', arm_up=True), person(560, 430, 82, '#b91c1c', robe=False, hat='soldier', staff=True),
      '<path d="M300 400H500" stroke="#fde68a" stroke-width="4" stroke-dasharray="4 8"/>', tent(660, 350, 120, 80, '#a9382f'), palm(100, 345, 100))
scene('rise-and-fall-of-empires-4', sky('#241a2e', '#3a2a3a', '#6a4a4a'), stars(40, 4, 150), fire_glow(400, 330, 240, '#fb923c', .2), ground(300, '#3b2a22'), ''.join(f'<rect x="{x}" y="{360 - h}" width="40" height="{h}" fill="#7a6a58"/>' for x, h in ((140, 60), (210, 90), (280, 40))),
      '<path d="M0 360H800V450H0z" fill="#2a2018"/>' + '<path d="M360 360v-8h-20v-4h20v-6h20v6h8v12z" fill="#2a2018"/>', ''.join(f'<rect x="{x}" y="360" width="46" height="14" fill="#6b5a46"/>' for x in (300, 360, 420, 480)), bust_head(400, 360, 2.2, '#b08a4f', '#6f4d27'), ash(60, 4, '#9ca3af', 300))

# 12. Ancient ideas: the Antikythera mechanism -----------------------------------------------------------------------
scene('ancient-ideas-we-still-use-1', sky('#2a3a4a', '#4a6a8a', '#8ab0c8'), clouds([(150, 90, 1.2), (560, 70, 1)], '#fff', .5), '<defs></defs>', water(250, 200, '#2a6a8a', '#0f2a40', '#9ad0ee', 4),
      boat(260, 270, 1.4, '#5a3d22', '#e8dcc0'), person(240, 255, 40, '#a8704a', robe=False), person(290, 255, 40, '#a8704a', robe=False), '<path d="M520 300q60 -50 120 0" stroke="#fff" stroke-opacity=".5" stroke-width="3" fill="none"/>', f'<path d="M0 250Q150 230 300 252" stroke="#fff" stroke-opacity=".4" stroke-width="3" fill="none"/>',
      f'<path d="M560 258q60 -40 140 0l40 -10V250z" fill="#6b8a5a"/>')
scene('ancient-ideas-we-still-use-2', sky('#052a4a', '#08405e', '#0f5a7a'), f'<rect width="800" height="450" fill="#052a4a" fill-opacity=".4"/>', rays(300, -20, 10, 40, 900, '#9ad0ee', .12), ground(400, '#2a3a3a'), hills(405, 10, '#1f3a3a', 5),
      statue_pharaoh(300, 410, .9, '#9a7a4a', '#6a5230', False) if False else '', f'<g transform="translate(250 420)"><path d="M-40 0Q-60 -70 -20 -90Q0 -100 20 -90Q60 -70 40 0z" fill="#7a5a30"/><path d="M-6 -70h12" stroke="#c9a96e" stroke-width="3"/></g>',
      amphora(470, 430, 70, '#6a4a30'), amphora(560, 436, 60, '#5a3a28'), person(640, 220, 80, '#e8dcc0', robe=False), ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#bae6fd" fill-opacity=".5"/>' for x, y, r in ((620, 150, 6), (640, 120, 4), (610, 100, 5), (630, 70, 3))))
scene('ancient-ideas-we-still-use-3', sky('#1b2130', '#262e42', '#3a3f55'), f'<rect x="150" y="60" width="500" height="340" rx="14" fill="#8a6a36"/><rect x="150" y="60" width="500" height="340" rx="14" fill="none" stroke="#e8c97a" stroke-opacity=".5" stroke-width="3"/>',
      gear(330, 200, 110, 28, '#c9a14e', 14), gear(520, 170, 70, 20, '#d6b05e', 10, .2), gear(470, 300, 52, 16, '#b8903f', 8, .1), gear(240, 330, 46, 14, '#a8803a', 8), fire_glow(400, 200, 360, '#fbbf24', .12))
scene('ancient-ideas-we-still-use-4', sky('#06122a', '#0b1f45', '#16345f'), stars(140, 10, 330), moon(600, 90, 30), glowdisc(160, 100, 12, '#fde68a', .4), '<circle cx="160" cy="100" r="7" fill="#fde68a"/>', f'<circle cx="400" cy="250" r="150" fill="none" stroke="#e8c97a" stroke-opacity=".35" stroke-width="2"/><circle cx="400" cy="250" r="105" fill="none" stroke="#e8c97a" stroke-opacity=".3" stroke-width="2"/><circle cx="400" cy="250" r="60" fill="none" stroke="#e8c97a" stroke-opacity=".3" stroke-width="2"/>',
      sun(400, 250, 18, '#fde68a'), '<circle cx="470" cy="250" r="8" fill="#9ad0ee"/><circle cx="260" cy="330" r="10" fill="#d98a5a"/><circle cx="470" cy="130" r="12" fill="#e8d7a0"/>', ground(400, '#0f1a2e'), temple(150, 420, 220, 110, '#c9bda0', '#9a8d70', 4), person(660, 420, 80, '#e8dcc0', robe=True, arm_up=True))

if __name__ == '__main__':
    for name, svg in S.items():
        (OUT / f'{name}.svg').write_text(svg)
    html = '<body style="background:#222;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:6px;padding:6px">' + ''.join(f'<div><img src="file://{OUT}/{n}.svg" style="width:100%;display:block"><small style="color:#fff">{n}</small></div>' for n in S) + '</body>'
    pathlib.Path('/tmp/story-sheet.html').write_text(html)
    print(len(S), 'scenes')
