"""Code-drawn hero and lesson-card art for the new units (no text in pictures)."""
import os, math
SITE = os.path.join(os.path.dirname(__file__), '..', '..', 'site', 'assets', 'units')

def motif(name, cx, cy, s, c1, c2):
    """Small flat icons drawn around (cx,cy) at scale s (about 100px * s)."""
    t = f'<g transform="translate({cx} {cy}) scale({s})" fill="none" stroke-linecap="round" stroke-linejoin="round">'
    m = {
     'magnify': f'<circle cx="-8" cy="-8" r="34" stroke="{c1}" stroke-width="9"/><path d="M18 18l36 36" stroke="{c1}" stroke-width="12"/><path d="M-24 -10q10 -18 28 -12" stroke="{c2}" stroke-width="5"/>',
     'proof': f'<rect x="-44" y="-52" width="88" height="104" rx="8" fill="{c2}" opacity=".9"/><path d="M-28 -30h56M-28 -12h40M-28 6h56" stroke="#fff" stroke-width="6" opacity=".75"/><path d="M-26 30l12 12 34 -30" stroke="{c1}" stroke-width="10"/>',
     'eyes': f'<path d="M-56 0q28 -34 56 0q28 -34 56 0q-28 34 -56 0q-28 34 -56 0z" fill="{c2}" stroke="{c1}" stroke-width="5"/><circle cx="-28" cy="0" r="11" fill="{c1}"/><circle cx="28" cy="0" r="11" fill="{c1}"/>',
     'scale': f'<path d="M0 -50v90M-30 40h60M-52 -30h104" stroke="{c1}" stroke-width="7"/><path d="M-62 -30l-18 40q18 14 36 0zM62 -30l-18 40q18 14 36 0z" fill="{c2}" stroke="{c1}" stroke-width="4"/>',
     'tall': f'<rect x="-14" y="-60" width="28" height="100" rx="12" fill="{c2}"/><circle cx="0" cy="-70" r="18" fill="{c1}"/><path d="M-60 40h120M-40 40l-14 -30M40 40l14 -30" stroke="{c1}" stroke-width="8"/>',
     'rocket': f'<path d="M0 -60q26 30 18 70h-36q-8 -40 18 -70z" fill="{c2}" stroke="{c1}" stroke-width="5"/><circle cx="0" cy="-14" r="9" fill="{c1}"/><path d="M-18 10l-22 24 22 -4zM18 10l22 24 -22 -4z" fill="{c1}"/><path d="M-8 18q8 30 16 0" stroke="#fde047" stroke-width="7"/>',
     'script': f'<rect x="-40" y="-52" width="80" height="104" rx="6" fill="#fffdf5"/><path d="M-26 -32h28M-26 -16h52M-26 0h52M-26 16h36" stroke="{c2}" stroke-width="6"/><circle cx="40" cy="30" r="22" fill="{c1}"/><path d="M30 28q10 14 20 0" stroke="#fff" stroke-width="4"/>',
     'page': f'<rect x="-46" y="-54" width="92" height="108" rx="6" fill="#fffdf5"/><rect x="-34" y="-42" width="40" height="10" fill="{c1}"/><rect x="-34" y="-24" width="68" height="40" fill="{c2}" opacity=".85"/><path d="M-34 28h68M-34 40h50" stroke="{c1}" stroke-width="5"/>',
     'plate': f'<circle r="50" fill="#fff" stroke="{c1}" stroke-width="5"/><path d="M0 -40A40 40 0 0 1 0 40z" fill="#4ade80"/><path d="M0 -40A40 40 0 0 0 -40 0H0z" fill="#fbbf24"/><path d="M-40 0A40 40 0 0 0 0 40V0z" fill="#f87171"/>',
     'run': f'<circle cx="10" cy="-48" r="12" fill="{c1}"/><path d="M8 -34l-6 30 22 16M2 -4l-22 22M8 -30l-28 8M10 -28l24 -6" stroke="{c1}" stroke-width="9"/><path d="M-50 50h100" stroke="{c2}" stroke-width="5"/>',
     'ears': f'<path d="M-30 -10a34 34 0 1 1 52 28c-12 8 -18 18 -18 32" stroke="{c1}" stroke-width="10"/><path d="M-8 -6a12 12 0 1 1 20 8" stroke="{c2}" stroke-width="7"/><path d="M40 -30q14 14 0 28M52 -42q24 26 0 52" stroke="{c2}" stroke-width="6"/>',
     'hands': f'<path d="M-50 20l30 -40h20l16 18 30 -6" stroke="{c1}" stroke-width="9"/><path d="M50 30l-30 40h-20" stroke="{c2}" stroke-width="9" opacity=".9"/><circle cx="0" cy="-48" r="12" fill="{c2}"/>',
     'grow': f'<path d="M-40 50h80M0 50V-20" stroke="{c1}" stroke-width="8"/><path d="M0 -4q-40 -6 -40 -40q34 0 40 40zM0 10q40 -6 40 -40q-34 0 -40 40z" fill="{c2}"/>',
     'brush': f'<path d="M-40 40q-8 -26 18 -32l50 -52q10 -10 20 0t0 20l-52 50q-6 26 -36 14z" fill="{c2}" stroke="{c1}" stroke-width="5"/><circle cx="-30" cy="38" r="8" fill="{c1}"/>',
     'wave': f'<path d="M-60 -20q20 -30 40 0t40 0t40 0M-60 6q20 -30 40 0t40 0t40 0M-60 32q20 -30 40 0t40 0t40 0" stroke="{c1}" stroke-width="9"/><circle cx="40" cy="-50" r="10" fill="{c2}"/>',
     'drum': f'<ellipse cx="0" cy="-20" rx="48" ry="16" fill="{c2}" stroke="{c1}" stroke-width="5"/><path d="M-48 -20v50q0 16 48 16t48 -16v-50" fill="{c2}" stroke="{c1}" stroke-width="5"/><path d="M-34 -40l-18 -22M34 -40l18 -22" stroke="{c1}" stroke-width="8"/>',
     'mask': f'<path d="M-44 -30q44 -26 88 0v34q0 44 -44 54q-44 -10 -44 -54z" fill="{c2}" stroke="{c1}" stroke-width="5"/><path d="M-28 -6q10 -10 20 0M8 -6q10 -10 20 0M-18 26q18 14 36 0" stroke="{c1}" stroke-width="6"/>',
     'coin': f'<circle r="46" fill="#fbbf24" stroke="#b45309" stroke-width="6"/><circle r="32" stroke="#b45309" stroke-width="4"/><path d="M0 -20v40M-12 -10q12 -12 24 0q-12 10 -24 0M-12 10q12 12 24 0" stroke="#b45309" stroke-width="5"/>',
     'jar': f'<path d="M-34 -50h68M-30 -50v10q-14 10 -14 30v60q0 14 14 14h60q14 0 14 -14v-60q0 -20 -14 -30v-10" stroke="{c1}" stroke-width="7" fill="{c2}" fill-opacity=".25"/><circle cx="-12" cy="38" r="12" fill="#fbbf24"/><circle cx="14" cy="38" r="12" fill="#f59e0b"/><circle cx="2" cy="16" r="12" fill="#fbbf24"/>',
     'chart': f'<path d="M-52 52h104M-52 52V-52" stroke="{c1}" stroke-width="7"/><rect x="-38" y="10" width="20" height="40" fill="{c2}"/><rect x="-8" y="-20" width="20" height="70" fill="{c1}"/><rect x="22" y="-44" width="20" height="94" fill="{c2}"/>',
     'cart': f'<path d="M-56 -40h20l16 66h64l12 -46h-84" stroke="{c1}" stroke-width="8"/><circle cx="-8" cy="46" r="9" fill="{c2}"/><circle cx="50" cy="46" r="9" fill="{c2}"/>',
     'stars': f'<path d="M0 -50l12 28 30 4 -22 20 6 30 -26 -16 -26 16 6 -30 -22 -20 30 -4z" fill="{c2}" stroke="{c1}" stroke-width="4"/>',
    }
    return t + m.get(name, m['stars']) + '</g>'

def _svg(w, h, bg1, bg2, glow, body, vb=None, par='xMidYMid slice'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="{par}"><defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>'
            f'<radialGradient id="g" cx=".74" cy=".4" r=".6"><stop offset="0" stop-color="{glow}" stop-opacity=".5"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#b)"/><rect width="{w}" height="{h}" fill="url(#g)"/>{body}</svg>')

def unit_art(uid, bg1, bg2, glow, c1, c2, names):
    out = os.path.join(SITE, uid); os.makedirs(out, exist_ok=True)
    body = ''
    for i, n in enumerate(names[:5]):
        body += motif(n, 900 + (i % 3) * 190 + (i // 3) * 90, 150 + (i // 3) * 200 + (i % 2) * 40, 1.5 - (i // 3) * .3, c1, c2)
    body += f'<rect width="1600" height="520" fill="url(#f)" opacity="0"/>'
    open(os.path.join(out, 'hero.svg'), 'w').write(_svg(1600, 520, bg1, bg2, glow, body, par='xMaxYMid slice'))
    for i, n in enumerate(names, 1):
        b = ''.join(f'<circle cx="{40 + k * 90}" cy="{30 + (k * 53) % 160}" r="{3 + k % 3}" fill="{c1}" opacity=".25"/>' for k in range(6))
        b += motif(n, 240, 112, 1.35, c1, c2)
        open(os.path.join(out, f'lesson-{i}.svg'), 'w').write(_svg(480, 220, bg1, bg2, glow, b))
