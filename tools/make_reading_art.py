"""Code-drawn art for the Reading Responses unit."""
import os
out = os.path.join(os.path.dirname(__file__), '..', 'site', 'assets', 'units', 'reading-responses'); os.makedirs(out, exist_ok=True)
G = '<defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#042f2e"/><stop offset="1" stop-color="#0f4c4a"/></linearGradient><radialGradient id="g" cx=".75" cy=".4" r=".6"><stop offset="0" stop-color="#2dd4bf" stop-opacity=".45"/><stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/></radialGradient><linearGradient id="f" x1="0" x2="1"><stop offset=".25" stop-color="#042f2e"/><stop offset=".6" stop-color="#042f2e" stop-opacity="0"/></linearGradient></defs>'
def book(x, y, s=1, c='#99f6e4'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 40 q80 -30 160 0 v160 q-80 -30 -160 0z" fill="{c}" opacity=".95"/><path d="M160 40 q80 -30 160 0 v160 q-80 -30 -160 0z" fill="{c}" opacity=".8"/><path d="M160 40 v160" stroke="#0f766e" stroke-width="4"/>' + ''.join(f'<path d="M20 {75+i*24} q60 -18 120 0 M180 {75+i*24} q60 -18 120 0" stroke="#0f766e" stroke-width="4" fill="none" stroke-linecap="round" opacity=".5"/>' for i in range(4)) + '</g>'
hero = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 520" preserveAspectRatio="xMaxYMid slice">{G}<rect width="1600" height="520" fill="url(#bg)"/><rect width="1600" height="520" fill="url(#g)"/>{book(1000,170,1.2)}'
for x, y, c in [(1090, 90, '#fde68a'), (1260, 60, '#f9a8d4'), (1400, 120, '#93c5fd'), (1180, 40, '#fde68a')]:
    hero += f'<g transform="translate({x} {y})"><rect width="110" height="64" rx="18" fill="{c}"/><path d="M26 64 l-10 22 l34 -22z" fill="{c}"/><circle cx="30" cy="32" r="6" fill="#0f766e"/><circle cx="55" cy="32" r="6" fill="#0f766e"/><circle cx="80" cy="32" r="6" fill="#0f766e"/></g>'
hero += '<rect width="1600" height="520" fill="url(#f)"/></svg>'
open(os.path.join(out, 'hero.svg'), 'w').write(hero)
def card(n, body):
    open(os.path.join(out, f'lesson-{n}.svg'), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">{G.replace("cx=\".75\" cy=\".4\"", "cx=\".7\" cy=\".35\"")}<rect width="480" height="220" fill="url(#bg)"/><rect width="480" height="220" fill="url(#g)"/>{body}</svg>')
heart = '<path d="M130 120 c-40 -40 -10 -80 20 -50 c30 -30 60 10 20 50 l-20 20z" fill="#f9a8d4"/>'
b1 = heart + '<path d="M230 110 h120 l-22 -22 m22 22 l-22 22" stroke="#fde68a" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="390" cy="110" r="22" fill="#99f6e4"/>'
b2 = '<text x="120" y="150" font-size="120" fill="#fde68a" font-family="Georgia,serif">?</text><circle cx="300" cy="100" r="40" fill="none" stroke="#99f6e4" stroke-width="8"/><circle cx="380" cy="100" r="40" fill="none" stroke="#99f6e4" stroke-width="8"/><path d="M340 100 h0" stroke="#99f6e4" stroke-width="8"/>'
b3 = book(80, 30, .45) + '<path d="M300 150 q30 -90 80 -100 q-10 60 -70 100z" fill="#fbcfe8"/><path d="M300 150 l-30 40" stroke="#fbcfe8" stroke-width="5" stroke-linecap="round"/>'
b4 = ''.join(f'<g transform="translate({60+i*105} {50+(i%2)*50})"><rect width="90" height="56" rx="16" fill="{c}"/><path d="M22 56 l-8 18 l28 -18z" fill="{c}"/></g>' for i, c in enumerate(['#fde68a', '#f9a8d4', '#93c5fd', '#99f6e4']))
b5 = ''.join(f'<rect x="90" y="{40+i*28}" width="{300-i*30}" height="12" rx="6" fill="#99f6e4" opacity="{1-i*.12:.2f}"/>' for i in range(5)) + '<circle cx="410" cy="60" r="16" fill="#fde68a"/>'
for n, b in enumerate([b1, b2, b3, b4, b5], 1): card(n, b)
print('reading art written')
