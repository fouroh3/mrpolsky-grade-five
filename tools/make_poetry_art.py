"""Code-drawn hero and lesson card art for the Poetry unit (no text in the pictures)."""
import os
out = os.path.join(os.path.dirname(__file__), '..', 'site', 'assets', 'units', 'poetry'); os.makedirs(out, exist_ok=True)
def hero():
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 520" preserveAspectRatio="xMaxYMid slice"><defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#2a0b22"/><stop offset="1" stop-color="#4a1236"/></linearGradient><radialGradient id="g" cx=".78" cy=".4" r=".55"><stop offset="0" stop-color="#f472b6" stop-opacity=".5"/><stop offset="1" stop-color="#f472b6" stop-opacity="0"/></radialGradient><linearGradient id="f" x1="0" x2="1"><stop offset=".25" stop-color="#2a0b22"/><stop offset=".6" stop-color="#2a0b22" stop-opacity="0"/></linearGradient></defs><rect width="1600" height="520" fill="url(#bg)"/><rect width="1600" height="520" fill="url(#g)"/>'
    for i in range(7):
        y = 150 + i * 42; s += f'<path d="M760 {y} q60 -34 120 0 t120 0 t120 0 t120 0 t120 0" fill="none" stroke="#f9a8d4" stroke-opacity="{.15+i*.07:.2f}" stroke-width="{3+i*.6:.1f}" stroke-linecap="round"/>'
    for x, y, r in [(1180, 110, 34), (1330, 200, 20), (980, 90, 14), (1450, 120, 10), (1250, 330, 12)]:
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fde68a" opacity=".9"/>'
    s += '<path d="M1190 330 q70 -150 210 -170 q-30 80 -120 150 q-20 10 -40 20 l-30 40 l-10 -30z" fill="#fbcfe8"/><path d="M1190 330 l-70 90" stroke="#fbcfe8" stroke-width="5" stroke-linecap="round"/><path d="M1400 160 q30 -20 60 -10 q-20 20 -60 10z" fill="#f9a8d4"/>'
    s += '<rect width="1600" height="520" fill="url(#f)"/></svg>'
    open(os.path.join(out, 'hero.svg'), 'w').write(s)
def card(n, body):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a0b22"/><stop offset="1" stop-color="#4a1236"/></linearGradient><radialGradient id="g" cx=".7" cy=".35" r=".6"><stop offset="0" stop-color="#f472b6" stop-opacity=".45"/><stop offset="1" stop-color="#f472b6" stop-opacity="0"/></radialGradient></defs><rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>{body}</svg>'
    open(os.path.join(out, f'lesson-{n}.svg'), 'w').write(s)
hero()
# 1 sound waves + notes
b1 = ''.join(f'<path d="M30 {80+i*28} q45 -30 90 0 t90 0 t90 0 t90 0" fill="none" stroke="#f9a8d4" stroke-opacity="{.3+i*.2:.1f}" stroke-width="{3+i}" stroke-linecap="round"/>' for i in range(4))
b1 += '<circle cx="410" cy="60" r="12" fill="#fde68a"/><path d="M422 60 v-40 l22 8" stroke="#fde68a" stroke-width="4" fill="none"/>'
# 2 acrostic: lines with big first letters (shapes only)
b2 = ''.join(f'<rect x="80" y="{40+i*30}" width="22" height="22" rx="5" fill="#fde68a"/><rect x="114" y="{46+i*30}" width="{150+((i*53)%120)}" height="10" rx="5" fill="#f9a8d4" opacity=".8"/>' for i in range(5))
# 3 shape: heart of dots
import math
dots = ''
for k in range(60):
    t = k / 60 * 2 * math.pi; x = 16 * math.sin(t) ** 3; y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    dots += f'<circle cx="{240+x*6:.1f}" cy="{100-y*6:.1f}" r="4.5" fill="#fbcfe8"/>'
b3 = dots + '<path d="M240 190 L240 120" stroke="#f9a8d4" stroke-width="0"/>'
# 4 couplet: two parallel lines with matching ends
b4 = '<rect x="90" y="75" width="230" height="12" rx="6" fill="#f9a8d4"/><rect x="90" y="115" width="215" height="12" rx="6" fill="#f9a8d4"/><circle cx="345" cy="81" r="14" fill="#fde68a"/><circle cx="345" cy="121" r="14" fill="#fde68a"/><path d="M345 95 v12" stroke="#fde68a" stroke-width="3"/>'
# 5 haiku: three short lines and a moon over water
b5 = '<circle cx="360" cy="70" r="30" fill="#fde68a"/><path d="M60 150 h360 M90 168 h300 M120 186 h240" stroke="#f9a8d4" stroke-opacity=".5" stroke-width="4" stroke-linecap="round"/><rect x="70" y="50" width="120" height="8" rx="4" fill="#fbcfe8"/><rect x="70" y="72" width="170" height="8" rx="4" fill="#fbcfe8"/><rect x="70" y="94" width="120" height="8" rx="4" fill="#fbcfe8"/>'
for n, b in enumerate([b1, b2, b3, b4, b5], 1): card(n, b)
print('poetry art written')
