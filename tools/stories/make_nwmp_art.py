"""Draws the NWMP banner (no text) for the March West and Mounties lessons. Run from repo root. Re-runnable."""
import random
random.seed(7)
W, H = 1600, 520
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMid slice">',
 '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1730"/><stop offset=".55" stop-color="#2a2f5e"/><stop offset=".8" stop-color="#b3202a"/><stop offset="1" stop-color="#e9a23b"/></linearGradient>'
 '<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe9a8"/><stop offset=".45" stop-color="#f3b94c" stop-opacity=".85"/><stop offset="1" stop-color="#f3b94c" stop-opacity="0"/></radialGradient></defs>',
 f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
for _ in range(60):
    o.append(f'<circle cx="{random.randint(0,W)}" cy="{random.randint(0,230)}" r="{random.choice([1,1,1.5,2])}" fill="#fff" opacity="{random.uniform(.3,.8):.2f}"/>')
o.append('<circle cx="1180" cy="355" r="150" fill="url(#sun)"/><circle cx="1180" cy="365" r="52" fill="#ffe29a"/>')
# hills
o.append('<path d="M0 395 C220 350 380 372 560 385 C800 402 980 350 1200 380 C1400 405 1500 372 1600 380 L1600 520 L0 520Z" fill="#3a2a3f"/>')
o.append('<path d="M0 430 C260 405 480 440 720 428 C980 415 1240 445 1600 420 L1600 520 L0 520Z" fill="#241a2a"/>')
def rider(x, y, s=1.0, flag=False):
    g = f'<g transform="translate({x} {y}) scale({s})" fill="#120d16">'
    g += '<ellipse cx="0" cy="0" rx="34" ry="15"/><rect x="-30" y="6" width="7" height="34" rx="3"/><rect x="-12" y="8" width="7" height="34" rx="3"/><rect x="12" y="8" width="7" height="34" rx="3"/><rect x="26" y="6" width="7" height="34" rx="3"/>'
    g += '<path d="M28 -6 L52 -26 L58 -20 L36 6Z"/><path d="M-34 -4 L-52 6 L-50 14Z"/>'
    g += '<rect x="-7" y="-46" width="15" height="36" rx="5" fill="#b3202a"/><circle cx="0" cy="-54" r="8" fill="#e2b896"/><rect x="-10" y="-64" width="21" height="6" rx="2" fill="#2a1d12"/><rect x="-14" y="-59" width="29" height="3" fill="#2a1d12"/>'
    if flag:
        g += '<rect x="14" y="-110" width="3" height="100" fill="#8a6a12"/><path d="M17 -110 h44 v26 h-44z" fill="#b3202a"/><path d="M39 -104 l3 7 7 .5-5 5 2 7-7-4-7 4 2-7-5-5 7-.5z" fill="#fbf6e6" transform="translate(-2 3) scale(.9)"/>'
    return g + '</g>'
def cart(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#120d16"><rect x="-38" y="-30" width="76" height="26" rx="3" fill="#2a1d12"/><path d="M-40 -30 q40 -34 80 0z" fill="#e8d7b0"/>'
            '<circle cx="-24" cy="2" r="20" fill="none" stroke="#120d16" stroke-width="5"/><circle cx="24" cy="2" r="20" fill="none" stroke="#120d16" stroke-width="5"/>'
            '<path d="M-24 -18v40M-44 2h40M24 -18v40M4 2h40" stroke="#120d16" stroke-width="3"/></g>')
o.append(cart(210, 452, .9)); o.append(rider(330, 440, 1.0)); o.append(rider(470, 450, .95)); o.append(cart(610, 458, .85))
o.append(rider(740, 448, 1.0, True)); o.append(rider(880, 455, .9)); o.append(cart(1010, 462, .8)); o.append(rider(1120, 458, .85))
# faint crest watermark
o.append('<g transform="translate(1440 140)" opacity=".9"><circle r="62" fill="#b3202a" stroke="#d9b04a" stroke-width="6"/><circle r="48" fill="none" stroke="#d9b04a" stroke-width="2.5" stroke-dasharray="4 4"/>'
         '<path d="M0 -34l10 22 24 2-18 16 6 24-22-13-22 13 6-24-18-16 24-2z" fill="#fbf6e6"/><path d="M-30 -78l9 12 12-9 9 12 9-12 12 9 9-12v18h-60z" fill="#d9b04a" stroke="#8a6a12" stroke-width="2"/></g>')
o.append('</svg>')
open('site/assets/units/stories-of-canada/nwmp-hero.svg', 'w').write(''.join(o))
