"""Three code-drawn 480x220 card scenes (no text) for the Indigenous-perspectives lessons."""
import pathlib
OUT = pathlib.Path('site/assets/units/informed-citizenship/cards')
H = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'

def grad(a, b):
    return f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>'

# 1. Listening circle: overlapping speech bubbles over rolling prairie hills
voices = (grad('#16355c', '#e9a65f')
          + '<path d="M0 190q120 -40 240 -6t240 -10v46H0z" fill="#2f5d3a"/><path d="M0 205q140 -30 280 -4t200 -6v25H0z" fill="#234a2d"/>'
          + '<g opacity=".95"><rect x="60" y="48" width="130" height="62" rx="26" fill="#fff7e8"/><path d="M100 108l-12 24l34 -22z" fill="#fff7e8"/>'
          + '<rect x="170" y="86" width="140" height="62" rx="26" fill="#f4b94f"/><path d="M260 146l16 22l8 -24z" fill="#f4b94f"/>'
          + '<rect x="290" y="40" width="130" height="62" rx="26" fill="#7fb7e6"/><path d="M380 100l14 24l6 -26z" fill="#7fb7e6"/></g>'
          + '<g fill="#16355c"><circle cx="95" cy="79" r="5"/><circle cx="125" cy="79" r="5"/><circle cx="155" cy="79" r="5"/><circle cx="205" cy="117" r="5"/><circle cx="240" cy="117" r="5"/><circle cx="275" cy="117" r="5"/><circle cx="325" cy="71" r="5"/><circle cx="355" cy="71" r="5"/><circle cx="385" cy="71" r="5"/></g></svg>')

# 2. Métis: a blue flag with a white infinity symbol, and a woven sash with arrow-like pattern
metis = (grad('#1c3f8c', '#5a86d6')
         + '<rect x="70" y="44" width="190" height="124" rx="8" fill="#1d4fa8" stroke="#fff" stroke-width="4"/>'
         + '<path d="M115 106c0 -26 34 -26 52 0s52 26 52 0 -34 -26 -52 0 -52 26 -52 0z" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" transform="translate(-12 0)"/>'
         + '<rect x="62" y="40" width="10" height="170" rx="5" fill="#d9c9a0"/>'
         + '<g transform="translate(300 40)"><rect width="130" height="140" rx="10" fill="#c1272d"/>'
         + ''.join(f'<path d="M0 {y}l32 -12l32 12l32 -12l34 12v14l-34 -12l-32 12l-32 -12l-32 12z" fill="{c}"/>' for y, c in [(26, '#ffd23f'), (62, '#2f7d4a'), (98, '#fff')])
         + '</g><path d="M300 180h130" stroke="#8d1b20" stroke-width="10" stroke-dasharray="4 6"/></svg>')

# 3. Orange shirt on a soft dawn sky with a small heart
shirt = (grad('#34406e', '#f6a56b')
         + '<circle cx="240" cy="110" r="96" fill="#ffd9a8" opacity=".35"/>'
         + '<path d="M170 60l40 -16q30 24 60 0l40 16l36 38l-34 24l-16 -14v90H184v-90l-16 14l-34 -24z" fill="#f07b1a" stroke="#c75c00" stroke-width="4" stroke-linejoin="round"/>'
         + '<path d="M240 118c-8 -14 -28 -6 -22 10c4 10 22 20 22 20s18 -10 22 -20c6 -16 -14 -24 -22 -10z" fill="#fff4e0"/>'
         + '<path d="M0 205q120 -30 240 -4t240 -8v27H0z" fill="#26304f"/></svg>')

for name, svg in (('indigenous-voices', voices), ('metis-nation', metis), ('truth-and-reconciliation', shirt)):
    (OUT / f'{name}.svg').write_text(H + svg)
    print('wrote', name)
