import os
out = os.path.join(os.path.dirname(__file__), '..', 'site', 'assets', 'units', 'grammar-toolbox'); os.makedirs(out, exist_ok=True)
G = '<defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#1e1038"/><stop offset="1" stop-color="#6d28d9"/></linearGradient><linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="#1e1038" stop-opacity=".85"/><stop offset=".55" stop-color="#1e1038" stop-opacity="0"/></linearGradient></defs>'
COL = ['#fde68a', '#99f6e4', '#fbcfe8', '#bfdbfe', '#fed7aa']
def tile(x, y, ch, c, s=1, r=0):
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><rect width="84" height="84" rx="14" fill="{c}"/><text x="42" y="60" font-family="Georgia,serif" font-size="52" font-weight="700" text-anchor="middle" fill="#1e1038">{ch}</text></g>'
def row(x, y, word, s=1, off=0):
    return ''.join(tile(x + i * 92 * s, y + (i % 2) * 8, ch, COL[(i + off) % 5], s, (i % 3 - 1) * 3) for i, ch in enumerate(word))
hero = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 520" preserveAspectRatio="xMaxYMid slice">{G}<rect width="1600" height="520" fill="url(#bg)"/>' + row(820, 60, 'HE', 1.3) + row(1080, 60, 'AND', 1.3, 1) + row(1000, 250, 'BUT', 1.3, 2) + row(1350, 250, '( )', 1, 3) + '<rect width="1600" height="520" fill="url(#f)"/></svg>'
open(os.path.join(out, 'hero.svg'), 'w').write(hero)
def card(n, body):
    open(os.path.join(out, f'lesson-{n}.svg'), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">{G}<rect width="480" height="220" fill="url(#bg)"/>{body}</svg>')
card(1, row(60, 60, 'I', .9) + row(190, 60, 'ME', .9, 1) + row(330, 120, 'WE', .7, 2))
card(2, '<g fill="none" stroke="#99f6e4" stroke-width="5" stroke-dasharray="10 10"><path d="M70 160 C 160 40 300 40 400 150"/></g><circle cx="70" cy="160" r="14" fill="#fde68a"/><circle cx="400" cy="150" r="14" fill="#fbcfe8"/>' + tile(190, 30, 'A', '#bfdbfe', .8))
card(3, ''.join(f'<rect x="90" y="{150-i*28}" width="{80+i*45}" height="20" rx="10" fill="{COL[i]}"/>' for i in range(5)))
card(4, '<circle cx="190" cy="105" r="52" fill="none" stroke="#fde68a" stroke-width="12"/><path d="M228 143 L290 205" stroke="#fde68a" stroke-width="14" stroke-linecap="round"/>' + tile(160, 70, '?', '#99f6e4', .6))
card(5, '<path d="M60 150 q80 -120 160 0 t160 0" fill="none" stroke="#fbcfe8" stroke-width="10" stroke-linecap="round"/><circle cx="380" cy="60" r="26" fill="#fde68a"/>')
print('toolbox art written')
