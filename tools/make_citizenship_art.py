"""Hero art and cards for Informed Citizenship (no text). Run: python3 tools/make_citizenship_art.py"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/informed-citizenship'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)
def bubble(x, y, w, h, c, tail=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/3:.0f}" fill="{c}"/><path d="M{x + w*.2:.0f} {y + h}l{-14*tail} 22l34 -22z" fill="{c}"/>' + ''.join(f'<rect x="{x + 16}" y="{y + 14 + i*14}" width="{w*(0.7 - i*0.12):.0f}" height="6" rx="3" fill="#fff" fill-opacity=".7"/>' for i in range(int(h // 30)))
def parliament(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="40" width="300" height="80" fill="#b59c73"/><rect x="110" y="0" width="80" height="120" fill="#a58c64"/><path d="M100 0L150 -50L200 0z" fill="#2f7d6d"/><path d="M150 -50V-80" stroke="#e5e7eb" stroke-width="4"/>'
            + ''.join(f'<rect x="{18 + i*38}" y="60" width="16" height="40" rx="8" fill="#1f2a3a"/>' for i in range(7) if i != 3) + '<rect x="140" y="70" width="20" height="50" fill="#3b2a15"/></g>')

def person(x, y, c, s=1.0, arm=False):
    a = f'<path d="M{x+14*s} {y+30*s}l{26*s} {-26*s}" stroke="{c}" stroke-width="{9*s}" stroke-linecap="round"/>' if arm else ''
    return f'<g><circle cx="{x}" cy="{y}" r="{16*s}" fill="#e2b48c"/><path d="M{x-26*s} {y+56*s}q{26*s} {-62*s} {52*s} 0z" fill="{c}"/>{a}</g>'
def moon(x, y, r):
    cr = ''.join(f'<circle cx="{x+dx*r}" cy="{y+dy*r}" r="{rr*r}" fill="#cbd5e1" fill-opacity=".55"/>' for dx, dy, rr in [(-.3, -.2, .22), (.28, .15, .16), (-.05, .4, .12), (.2, -.4, .1)])
    return f'<circle cx="{x}" cy="{y}" r="{r*1.35}" fill="#f8fafc" fill-opacity=".08"/><circle cx="{x}" cy="{y}" r="{r}" fill="#f1f5f9"/>{cr}'
def paper(x, y, w, h, rot=0, c='#f3ead2'):
    lines = ''.join(f'<rect x="{x+14}" y="{y+44+i*16}" width="{(w-28)*(1 - (i%3)*.18):.0f}" height="6" rx="3" fill="#8a7d5c" fill-opacity=".65"/>' for i in range(int((h-54)//16)))
    return f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"/><rect x="{x+14}" y="{y+12}" width="{w-28}" height="22" rx="3" fill="#2a2216" fill-opacity=".8"/>{lines}</g>'
def megaphone(x, y, c='#f59e0b'):
    return f'<g transform="translate({x} {y})"><path d="M0 20L70 -14V74L0 48z" fill="{c}"/><rect x="-18" y="18" width="22" height="32" rx="6" fill="#92400e"/><path d="M84 6q22 14 0 28M98 -8q36 28 0 56" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
def hero():
    p = [moon(1140, 150, 62), paper(900, 120, 190, 210, -6), bubble(1250, 70, 230, 110, '#3b82f6'), bubble(1280, 215, 200, 90, '#f59e0b', -1), bubble(1010, 60, 150, 70, '#14b8a6'),
         parliament(1190, 330, 1.1), '<rect x="860" y="470" width="640" height="90" fill="#1d4f8a"/>']
    p += [person(990, 440, '#be123c', 1.2, True), person(1070, 450, '#1464ed', 1.1), person(1530-80, 452, '#0f766e', 1.0)]
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#3b82f6'))
def card(name, inner, sky=('#14315c', '#3b82f6')):
    (OUT / 'cards' / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    # 1 the past matters today: columns + coin + calendar + a phone
    col = lambda x: f'<rect x="{x}" y="70" width="26" height="110" fill="#e7d9b5"/><rect x="{x-8}" y="60" width="42" height="14" fill="#cfbf95"/><rect x="{x-8}" y="178" width="42" height="12" fill="#cfbf95"/>'
    card('past-matters.svg', '<rect x="0" y="190" width="480" height="30" fill="#6b5b3a"/>' + col(70) + col(130) + col(190) + '<path d="M60 60L150 22L240 60z" fill="#d8c79c"/><circle cx="350" cy="110" r="46" fill="#fbbf24"/><circle cx="350" cy="110" r="34" fill="none" stroke="#b45309" stroke-width="6"/><rect x="396" y="90" width="44" height="86" rx="8" fill="#1e293b"/><rect x="402" y="100" width="32" height="62" rx="3" fill="#60a5fa"/>', sky=('#2f2a5c', '#e08a4a'))
    qm = '<path d="M338 98a30 30 0 1 1 46 26c-16 10 -22 16 -22 28" stroke="#c2410c" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="362" cy="172" r="9" fill="#c2410c"/>'
    card('facts-and-opinions.svg', '<rect x="60" y="40" width="150" height="150" rx="16" fill="#ecfeff"/><path d="M93 118l26 26l52 -60" stroke="#0f766e" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="270" y="40" width="150" height="150" rx="16" fill="#fff7ed"/>' + '<g transform="translate(-20 -6)">' + qm + '</g>')
    # 3 perspectives: one pyramid-ish scene seen by two eyes
    card('perspectives.svg', '<path d="M240 40L360 180H120z" fill="#e7c27a"/><path d="M240 40L360 180H240z" fill="#c99a4a"/><g transform="translate(60 150)"><ellipse cx="0" cy="0" rx="34" ry="20" fill="#f8fafc"/><circle cx="8" cy="0" r="12" fill="#1464ed"/><circle cx="10" cy="0" r="5" fill="#0b1a2e"/></g><g transform="translate(420 150)"><ellipse cx="0" cy="0" rx="34" ry="20" fill="#f8fafc"/><circle cx="-8" cy="0" r="12" fill="#0f766e"/><circle cx="-10" cy="0" r="5" fill="#0b1a2e"/></g><rect x="0" y="180" width="480" height="40" fill="#8a6a35"/>', sky=('#173a63', '#f0a35a'))
    card('current-events.svg', moon(380, 70, 38) + '<rect x="70" y="40" width="250" height="150" rx="8" fill="#f3ead2"/><rect x="86" y="54" width="218" height="24" rx="3" fill="#2a2216"/><rect x="86" y="90" width="100" height="84" rx="3" fill="#7c93b8"/>' + ''.join(f'<rect x="198" y="{94 + i*16}" width="{106 - i*14}" height="7" rx="3" fill="#8a7d5c"/>' for i in range(5)) + '<circle cx="330" cy="170" r="30" fill="#f59e0b"/><path d="M316 184l30 -28M346 160l-4 22" stroke="#fff" stroke-width="6" stroke-linecap="round"/>', sky=('#0f1b3a', '#2f6fb0'))
    card('who-is-in-charge.svg', parliament(90, 60, 1.0), sky=('#14315c', '#f59e0b'))
    # 6 empathy: two figures, one holds out a hand / shoes
    card('empathy.svg', '<rect y="180" width="480" height="40" fill="#14532d"/>' + person(150, 120, '#be123c', 1.5, True) + person(330, 130, '#1464ed', 1.3) + '<path d="M185 100q40 -30 80 10" stroke="#fbbf24" stroke-width="5" fill="none" stroke-dasharray="2 10" stroke-linecap="round"/><path d="M240 50c-8 -14 -30 -4 -20 12l20 20l20 -20c10 -16 -12 -26 -20 -12z" fill="#fb7185"/>', sky=('#3b1f4d', '#e0627a'))
    # 7 ways to help: hands / box / heart / megaphone
    card('ways-to-help.svg', '<rect x="60" y="110" width="110" height="80" rx="8" fill="#d6a45f"/><rect x="60" y="110" width="110" height="20" fill="#b98340"/><path d="M200 100c-12 -22 -44 -6 -30 18l30 30l30 -30c14 -24 -18 -40 -30 -18z" fill="#fb7185"/>' + person(330, 120, '#0f766e', 1.4, True) + '<rect x="372" y="116" width="60" height="64" rx="6" fill="#facc15"/><path d="M386 132h32M386 148h32M386 164h20" stroke="#92400e" stroke-width="5" stroke-linecap="round"/>', sky=('#0c3b3a', '#2bb29b'))
    # 8 young voices: small figure with a big speech bubble to a crowd/globe
    card('young-voices.svg', '<circle cx="360" cy="110" r="64" fill="#2563c5"/><path d="M310 90q30 -30 60 -10q20 20 -10 40q-30 10 -50 -30z" fill="#4ade80"/><path d="M380 130q20 -10 34 6q-6 24 -30 28z" fill="#4ade80"/>' + person(110, 150, '#f59e0b', 1.3, True) + bubble(150, 30, 120, 60, '#f8fafc'), sky=('#1b1b4d', '#6d4bd8'))
    card('speaking-up.svg', bubble(70, 40, 190, 90, '#f59e0b') + bubble(250, 100, 170, 80, '#14b8a6', -1) + '<circle cx="110" cy="180" r="18" fill="#e2b48c"/><path d="M80 220q30 -50 60 0z" fill="#be123c"/><circle cx="390" cy="190" r="16" fill="#e2b48c"/><path d="M364 220q26 -44 52 0z" fill="#1464ed"/>', sky=('#241a46', '#7a3d6b'))
hero(); cards(); print('ok')
