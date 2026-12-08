"""Scenes for Frequency, Mode and Data Displays (800x450, code-drawn, no text or digits)."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'math3'))
from artlib import *
S = {}
def sc(name, *parts): S[name] = scene_(*parts)
# 1 a lecture board: block towers, tallest highlighted
heights = (2, 4, 7, 10, 6, 3, 1)
tow = ''.join(f'<rect x="{200 + i * 62}" y="{330 - h * 24}" width="52" height="{h * 24}" rx="4" fill="{"#fbbf24" if h == 10 else "#60a5fa"}" stroke="#1f2937" stroke-width="3"/>' for i, h in enumerate(heights))
sc('data-1', sky('#3a2a1c', '#5b4026', '#7a5a38'), '<rect x="0" y="330" width="800" height="120" fill="#4a3220"/><rect x="150" y="40" width="540" height="300" rx="10" fill="#2a3a30" stroke="#8a6038" stroke-width="12"/>', tow,
   '<path d="M226 330 q150 -420 354 0" stroke="#f8fafc" stroke-width="4" fill="none" stroke-dasharray="8 6" opacity=".7"/><path d="M386 76 l0 -20 M376 66 l10 -14 l10 14" stroke="#fde047" stroke-width="5" fill="none" stroke-linecap="round"/>',
   person(90, 400, 170, '#1f2937', robe=True, hat='cap'), '<path d="M130 290 l60 -50" stroke="#e5e7eb" stroke-width="5" stroke-linecap="round"/>')
# 2 typewriter with a stem and leaf sheet
rows = ''.join(f'<path d="M{330 + 4 * 14} {96 + r * 26} h{18 + (r * 37 % 5) * 14}" stroke="#334155" stroke-width="5" stroke-dasharray="4 8" stroke-linecap="round"/><rect x="{330 + 20}" y="{96 + r * 26 - 7}" width="18" height="12" rx="2" fill="#334155" opacity=".85"/>' for r in range(5))
keys = ''.join(f'<circle cx="{250 + c * 40}" cy="{330 + r * 30}" r="13" fill="#e2e8f0" stroke="#334155" stroke-width="3"/>' for r in range(2) for c in range(11 - r))
sc('data-2', sky('#e2e8f0', '#f1f5f9', '#ffffff'), '<rect x="0" y="390" width="800" height="60" fill="#94a3b8"/>',
   '<rect x="310" y="50" width="180" height="210" rx="6" fill="#fffef5" stroke="#94a3b8" stroke-width="4"/><path d="M370 70 V240" stroke="#1f2937" stroke-width="4"/>', rows,
   '<path d="M200 260 H600 l40 130 H160z" fill="#334155" stroke="#0f172a" stroke-width="5"/><rect x="180" y="300" width="440" height="100" rx="10" fill="#475569" stroke="#0f172a" stroke-width="5"/>', keys,
   '<rect x="300" y="244" width="200" height="22" rx="8" fill="#0f172a"/>')
# 3 hand-drawn dot plot on a desk
dots = ''.join(f'<circle cx="{250 + c * 52}" cy="{300 - j * 28}" r="11" fill="#1d4ed8" stroke="#0f172a" stroke-width="3"/>' for c, n in enumerate((1, 3, 4, 2, 1, 2)) for j in range(n))
sc('data-3', sky('#3a2a1c', '#5b4026', '#7a5a38'), '<rect x="0" y="330" width="800" height="120" fill="#4a3220"/>',
   '<path d="M170 340 L220 80 L640 80 L690 340z" fill="#f3e6c4" stroke="#6b4220" stroke-width="5"/>', '<path d="M230 316 H620" stroke="#1f2937" stroke-width="5"/>' + ''.join(f'<path d="M{250 + i * 52} 310 v12" stroke="#1f2937" stroke-width="4"/>' for i in range(6)), dots,
   '<rect x="700" y="330" width="46" height="40" rx="8" fill="#1f2937"/><path d="M728 330 l40 -100" stroke="#e5e7eb" stroke-width="6" stroke-linecap="round"/>', lantern(120, 200, 1.2))
