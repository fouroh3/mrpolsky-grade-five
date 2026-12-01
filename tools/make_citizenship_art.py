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
def hero():
    p = [bubble(960, 70, 260, 120, '#3b82f6'), bubble(1250, 150, 220, 100, '#f59e0b', -1), bubble(1100, 280, 240, 90, '#14b8a6'), parliament(880, 340, 1.3)]
    p.append('<rect x="860" y="460" width="560" height="60" fill="#1d4f8a"/>')
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#3b82f6'))
def card(name, inner, sky=('#14315c', '#3b82f6')):
    (OUT / 'cards' / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    card('facts-and-opinions.svg', '<rect x="60" y="60" width="150" height="110" rx="14" fill="#ecfeff"/><path d="M95 118l22 22l46 -50" stroke="#0f766e" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="270" y="60" width="150" height="110" rx="14" fill="#fff7ed"/><path d="M310 100q30 -40 60 0q-30 50 0 50" stroke="#c2410c" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="342" cy="164" r="7" fill="#c2410c"/>')
    card('current-events.svg', '<rect x="90" y="30" width="300" height="160" rx="10" fill="#f8fafc"/><rect x="108" y="48" width="264" height="26" rx="4" fill="#1d4f8a"/><rect x="108" y="86" width="120" height="82" rx="4" fill="#93c5fd"/>' + ''.join(f'<rect x="240" y="{90 + i*18}" width="{120 - i*14}" height="8" rx="4" fill="#94a3b8"/>' for i in range(4)) + '<circle cx="400" cy="170" r="30" fill="#f59e0b" fill-opacity=".9"/><path d="M386 184l30 -28M416 160l-4 22" stroke="#fff" stroke-width="6" stroke-linecap="round"/>', sky=('#0f2a44', '#2f6fb0'))
    card('who-is-in-charge.svg', parliament(90, 60, 1.0) + '<circle cx="60" cy="40" r="0" fill="none"/>', sky=('#14315c', '#f59e0b'))
    card('speaking-up.svg', bubble(70, 40, 190, 90, '#f59e0b') + bubble(250, 100, 170, 80, '#14b8a6', -1) + '<circle cx="110" cy="180" r="18" fill="#e2b48c"/><path d="M80 220q30 -50 60 0z" fill="#be123c"/><circle cx="390" cy="190" r="16" fill="#e2b48c"/><path d="M364 220q26 -44 52 0z" fill="#1464ed"/>', sky=('#241a46', '#7a3d6b'))
hero(); cards(); print('ok')
