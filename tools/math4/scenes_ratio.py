"""Scenes for Ratios and Percents (800x450, code-drawn, no text or digits)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'math3'))
from artlib import *
S = {}
def sc(name, *parts): S[name] = scene_(*parts)
# 1 Roman market: a hundred coins in a 10x10 pile, one gold
coins = ''.join(f'<circle cx="{300 + c * 24}" cy="{110 + r * 24}" r="10" fill="{"#fde047" if (r, c) == (4, 4) else "#cbd5e1"}" stroke="#64748b" stroke-width="2"/>' for r in range(10) for c in range(10))
cols = ''.join(f'<rect x="{x}" y="120" width="40" height="230" fill="#e7dcc3"/><rect x="{x-8}" y="110" width="56" height="16" fill="#d5c8a6"/>' for x in (50, 190, 600, 720))
sc('ratio-1', sky('#e9b565', '#f7d79b', '#fbe9c4'), '<rect x="0" y="350" width="800" height="100" fill="#c9954a"/>', cols,
   '<rect x="270" y="90" width="270" height="270" rx="14" fill="#7c4a1d" fill-opacity=".85"/>', coins,
   person(130, 390, 130, '#7f1d1d', robe=True), person(660, 390, 130, '#1e40af', robe=True, hat='cap'))
# 2 Merchant's desk: ledger with a big percent-like mark made of two circles and a slash
sc('ratio-2', sky('#3a2a1c', '#5b4026', '#7a5a38'), '<rect x="0" y="340" width="800" height="110" fill="#4a3220"/>',
   '<path d="M120 340 L400 320 L400 120 L120 140z" fill="#f3e6c4" stroke="#6b4220" stroke-width="5"/><path d="M680 340 L400 320 L400 120 L680 140z" fill="#efe0b8" stroke="#6b4220" stroke-width="5"/>',
   '<circle cx="250" cy="210" r="26" fill="none" stroke="#7c2d12" stroke-width="10"/><circle cx="340" cy="270" r="26" fill="none" stroke="#7c2d12" stroke-width="10"/><path d="M345 190 L245 290" stroke="#7c2d12" stroke-width="10" stroke-linecap="round"/>'
   + ''.join(f'<path d="M{450} {170+i*26} L{640} {178+i*26}" stroke="#a89260" stroke-width="3"/>' for i in range(6)),
   lantern(700, 190, 1.2), person(70, 400, 140, '#1e3a8a', robe=True, hat='cap'))
# 3 Greek scholars compare two lengths drawn in the sand
sc('ratio-3', sky('#7dd3fc', '#bae6fd', '#e0f2fe'), '<rect x="0" y="330" width="800" height="120" fill="#e5cfa0"/>',
   '<rect x="120" y="150" width="30" height="190" fill="#f1f5f9"/><rect x="170" y="150" width="30" height="190" fill="#f1f5f9"/><rect x="100" y="130" width="120" height="22" fill="#e2e8f0"/>',
   '<path d="M280 380 h120" stroke="#92400e" stroke-width="10" stroke-linecap="round"/><path d="M280 420 h240" stroke="#92400e" stroke-width="10" stroke-linecap="round"/><path d="M280 370v20M400 370v20M280 410v20M520 410v20" stroke="#78350f" stroke-width="4"/>',
   person(600, 380, 140, '#f8fafc', robe=True, staff=True), person(690, 385, 130, '#fde68a', robe=True), '<circle cx="680" cy="70" r="40" fill="#fde047" fill-opacity=".9"/>')
