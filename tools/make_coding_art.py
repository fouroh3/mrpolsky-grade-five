"""Hero and cards for Coding & Design (no text). Run: python3 tools/make_coding_art.py"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/coding-design'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)
def robot(x, y, s, c='#1464ed'):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-40" width="80" height="80" rx="16" fill="{c}"/><rect x="-28" y="-24" width="56" height="30" rx="8" fill="#e0f2fe"/><circle cx="-12" cy="-9" r="6" fill="#0b2a55"/><circle cx="12" cy="-9" r="6" fill="#0b2a55"/><rect x="-18" y="16" width="36" height="8" rx="4" fill="#e0f2fe"/><path d="M0 -40v-18" stroke="{c}" stroke-width="6"/><circle cx="0" cy="-62" r="8" fill="#fbbf24"/></g>'
def blocks(x, y, cols):
    return ''.join(f'<rect x="{x}" y="{y + i*46}" width="{150 - (i%2)*20}" height="38" rx="9" fill="{c}"/><rect x="{x + 14}" y="{y + i*46 + 14}" width="{70}" height="10" rx="5" fill="#fff" fill-opacity=".7"/>' for i, c in enumerate(cols))
def hero():
    p = [robot(1330, 300, 2.2), blocks(900, 130, ['#1464ed', '#7c3aed', '#0f766e', '#b45309'])]
    p.append(''.join(f'<rect x="{1000 + i*60}" y="440" width="44" height="44" rx="8" fill="#e0f2fe" fill-opacity=".14"/>' for i in range(8)))
    p.append('<text x="1490" y="150" font-size="90" fill="#fbbf24">★</text>')
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#7c3aed'))
def card(n, inner, sky=('#14315c', '#7c3aed')):
    (OUT / 'cards' / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    card('algorithms.svg', blocks(70, 30, ['#1464ed', '#0f766e', '#b45309']) + robot(360, 120, 1.0))
    card('loops.svg', '<path d="M140 110a70 70 0 1 1 30 58" stroke="#fbbf24" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M170 168l-30 4l12 -28z" fill="#fbbf24"/>' + robot(330, 110, .8, '#0f766e'))
    card('debugging.svg', '<ellipse cx="240" cy="120" rx="52" ry="64" fill="#be123c"/><circle cx="240" cy="48" r="26" fill="#7f1d1d"/><path d="M190 100l-50 -20M190 130l-56 6M192 156l-44 36M290 100l50 -20M290 130l56 6M288 156l44 36" stroke="#7f1d1d" stroke-width="8" stroke-linecap="round"/><circle cx="224" cy="104" r="9" fill="#fff" fill-opacity=".6"/><circle cx="256" cy="136" r="9" fill="#fff" fill-opacity=".6"/>', sky=('#241a46', '#4c1d95'))
    card('design-cycle.svg', '<g fill="none" stroke="#fbbf24" stroke-width="12" stroke-linecap="round"><path d="M160 110a80 80 0 0 1 130 -62"/><path d="M320 110a80 80 0 0 1 -130 62"/></g><path d="M298 36l8 38l-36 -12z" fill="#fbbf24"/><path d="M182 184l-8 -38l36 12z" fill="#fbbf24"/><rect x="215" y="85" width="50" height="50" rx="10" fill="#e0f2fe"/>', sky=('#0f2a44', '#1d6fb0'))
hero(); cards(); print('ok')
