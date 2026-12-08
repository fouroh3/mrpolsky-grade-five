import os
out = os.path.join(os.path.dirname(__file__), '..', 'site', 'assets', 'units', 'inform-persuade-present'); os.makedirs(out, exist_ok=True)
G = '<defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#0b1a3a"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient><radialGradient id="g" cx=".75" cy=".4" r=".6"><stop offset="0" stop-color="#60a5fa" stop-opacity=".5"/><stop offset="1" stop-color="#60a5fa" stop-opacity="0"/></radialGradient><linearGradient id="f" x1="0" x2="1"><stop offset=".25" stop-color="#0b1a3a"/><stop offset=".6" stop-color="#0b1a3a" stop-opacity="0"/></linearGradient></defs>'
def mega(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 40 L120 0 V120 L0 80Z" fill="#fde68a"/><rect x="-30" y="38" width="40" height="44" rx="8" fill="#fbbf24"/><path d="M130 20 q40 40 0 80" fill="none" stroke="#93c5fd" stroke-width="8" stroke-linecap="round"/><path d="M150 0 q70 80 0 120" fill="none" stroke="#93c5fd" stroke-width="6" stroke-linecap="round" opacity=".7"/></g>'
def lens(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="60" cy="60" r="48" fill="#bfdbfe" opacity=".35" stroke="#e0f2fe" stroke-width="10"/><path d="M96 96 L140 140" stroke="#e0f2fe" stroke-width="14" stroke-linecap="round"/></g>'
hero = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 520" preserveAspectRatio="xMaxYMid slice">{G}<rect width="1600" height="520" fill="url(#bg)"/><rect width="1600" height="520" fill="url(#g)"/>{mega(1060,150,1.3)}{lens(1330,260,1.1)}'
for x, y, c in [(1250, 70, '#93c5fd'), (1400, 130, '#fde68a'), (1130, 60, '#fbcfe8')]:
    hero += f'<g transform="translate({x} {y})"><rect width="100" height="58" rx="16" fill="{c}"/><path d="M22 58 l-10 20 l32 -20z" fill="{c}"/><rect x="18" y="16" width="64" height="7" rx="3" fill="#1e3a8a" opacity=".5"/><rect x="18" y="32" width="44" height="7" rx="3" fill="#1e3a8a" opacity=".5"/></g>'
hero += '<rect width="1600" height="520" fill="url(#f)"/></svg>'
open(os.path.join(out, 'hero.svg'), 'w').write(hero)
def card(n, body):
    open(os.path.join(out, f'lesson-{n}.svg'), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">{G}<rect width="480" height="220" fill="url(#bg)"/><rect width="480" height="220" fill="url(#g)"/>{body}</svg>')
b1 = ''.join(f'<g transform="translate({50+i*135} 60)"><rect width="115" height="95" rx="16" fill="{c}"/><circle cx="57" cy="38" r="16" fill="#0b1a3a" opacity=".35"/><rect x="20" y="66" width="75" height="9" rx="4" fill="#0b1a3a" opacity=".35"/></g>' for i, c in enumerate(['#fde68a', '#93c5fd', '#fbcfe8']))
b2 = lens(150, 40, 1.1) + '<g transform="translate(300 70)"><rect width="110" height="14" rx="7" fill="#bfdbfe"/><rect y="30" width="90" height="14" rx="7" fill="#bfdbfe" opacity=".8"/><rect y="60" width="100" height="14" rx="7" fill="#bfdbfe" opacity=".6"/></g>'
b3 = ''.join(f'<rect x="90" y="{40+i*30}" width="{300-(i%2)*60}" height="14" rx="7" fill="#bfdbfe" opacity="{1-i*.12:.2f}"/>' for i in range(5)) + '<rect x="90" y="190" width="120" height="10" rx="5" fill="#fde68a"/>'
b4 = mega(120, 50, .9) + '<g transform="translate(330 60)"><rect width="90" height="100" rx="10" fill="#f8fafc"/><path d="M20 30 l15 15 l30 -30" fill="none" stroke="#22c55e" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><rect x="18" y="70" width="54" height="8" rx="4" fill="#94a3b8"/></g>'
b5 = '<circle cx="240" cy="100" r="40" fill="#fde68a"/><path d="M200 130 q40 70 80 0" fill="#fde68a"/>' + ''.join(f'<path d="M{300+i*28} 100 q18 -34 0 -68" fill="none" stroke="#93c5fd" stroke-width="{7-i}" stroke-linecap="round"/>' for i in range(3)) + ''.join(f'<path d="M{180-i*28} 100 q-18 -34 0 -68" fill="none" stroke="#93c5fd" stroke-width="{7-i}" stroke-linecap="round"/>' for i in range(3))
b6 = ''.join(f'<g transform="translate({60+i*100} {50+(i%2)*55})"><rect width="95" height="58" rx="16" fill="{c}"/><path d="M20 58 l-8 18 l28 -18z" fill="{c}"/></g>' for i, c in enumerate(['#fde68a', '#93c5fd', '#fbcfe8', '#a7f3d0']))
for n, b in enumerate([b1, b2, b3, b4, b5, b6], 1): card(n, b)
print('inform art written')
