"""Scenes for Ordered Pairs on a Coordinate Grid (800x450, code-drawn, no text or digits)."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'math3'))
from artlib import *
S = {}
def sc(name, *parts): S[name] = scene_(*parts)
# 1 Library of Alexandria: map on a table with a grid of lines
cols = ''.join(f'<rect x="{x}" y="90" width="34" height="260" fill="#f1ead6"/><rect x="{x-8}" y="78" width="50" height="16" fill="#e2d8b8"/>' for x in (40, 130, 640, 730))
mapgrid = ''.join(f'<path d="M{250 + i * 50} 130 V330" stroke="#92400e" stroke-width="2"/><path d="M230 {150 + i * 40} H570" stroke="#92400e" stroke-width="2"/>' for i in range(7))
sc('grid-1', sky('#7dd3fc', '#e0f2fe', '#fef3c7'), '<rect x="0" y="350" width="800" height="100" fill="#d9bd82"/>', cols,
   '<rect x="220" y="120" width="360" height="220" rx="8" fill="#f3e3b4" stroke="#7c4a1d" stroke-width="6"/>', mapgrid,
   '<path d="M300 240 q40 -70 110 -30 t120 -10 l-40 70 q-60 20 -120 0 t-70 -30z" fill="#86a86b" stroke="#4d6b3c" stroke-width="3"/><circle cx="450" cy="220" r="9" fill="#dc2626"/>',
   person(180, 395, 140, '#7f1d1d', robe=True), person(630, 395, 130, '#1e40af', robe=True, hat='cap'))
# 2 Descartes' study: desk, paper with dots on a grid, window onto canals
dots = ''.join(f'<circle cx="{330 + c * 34}" cy="{260 + r * 22}" r="3" fill="#7c4a1d"/>' for r in range(4) for c in range(8))
sc('grid-2', sky('#334155', '#64748b', '#94a3b8'), '<rect x="0" y="330" width="800" height="120" fill="#4a3220"/>',
   '<rect x="60" y="70" width="170" height="190" rx="6" fill="#bae6fd" stroke="#6b4220" stroke-width="8"/><path d="M145 70V260M60 165H230" stroke="#6b4220" stroke-width="6"/><path d="M60 230q40 -20 85 0t85 0" stroke="#38bdf8" stroke-width="4" fill="none"/><path d="M100 160l20 -40 20 40zM160 160l30 -50 30 50z" fill="#b45309"/>',
   '<path d="M300 340 L330 230 L650 230 L680 340z" fill="#f3e6c4" stroke="#6b4220" stroke-width="5"/>', dots,
   '<path d="M330 330 V240 M330 330 H650" stroke="#7c2d12" stroke-width="5"/><circle cx="432" cy="282" r="9" fill="#dc2626"/><circle cx="534" cy="304" r="9" fill="#2563eb"/>',
   '<rect x="270" y="330" width="440" height="22" rx="6" fill="#6b4220"/>', person(250, 340, 160, '#1f2937', robe=True, hat='cap'), lantern(740, 180, 1.1))
# 3 Greenwich: observatory dome, globe with lines of latitude and longitude, delegates
globe = ''.join(f'<ellipse cx="560" cy="250" rx="{rx}" ry="110" fill="none" stroke="#fde68a" stroke-width="3"/>' for rx in (30, 70, 105)) + ''.join(f'<path d="M{460 + 0} {250 + dy} H660" stroke="#fde68a" stroke-width="3" opacity=".85"/>' for dy in (-70, -35, 0, 35, 70))
sc('grid-3', sky('#0f172a', '#1e3a5f', '#3b6ea5'), '<rect x="0" y="380" width="800" height="70" fill="#14532d"/>',
   '<path d="M110 380 V250 a90 90 0 0 1 180 0 V380z" fill="#e2e8f0" stroke="#475569" stroke-width="5"/><path d="M200 160 v90" stroke="#475569" stroke-width="12"/><rect x="170" y="290" width="60" height="90" rx="4" fill="#475569"/>',
   '<circle cx="560" cy="250" r="110" fill="#1d4ed8" stroke="#fde68a" stroke-width="4"/>', '<path d="M520 190q30 -25 55 0t20 45q-30 30 -60 10t-15 -55z" fill="#4ade80" opacity=".9"/><path d="M590 270q25 -10 35 20t-25 40q-25 -10 -10 -60z" fill="#4ade80" opacity=".9"/>', globe,
   '<path d="M560 130 V370" stroke="#fb7185" stroke-width="5"/>', '<g fill="#fff" fill-opacity=".8">' + ''.join(f'<circle cx="{x}" cy="{y}" r="2"/>' for x, y in ((60, 40), (330, 70), (700, 50), (420, 30), (760, 120), (30, 130))) + '</g>',
   person(330, 400, 100, '#e5e7eb', robe=True), person(380, 402, 108, '#f59e0b', robe=True, hat='cap'))
