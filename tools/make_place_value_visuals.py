"""Draws the Place Value & Decimals lesson diagrams as SVG files.

Every diagram is drawn from exact numbers in code (no AI images), so the maths is always right.
Run:  python3 tools/make_place_value_visuals.py   ->  site/assets/units/place-value/*.svg
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'site/assets/units/place-value'
INK, MUTED, LINE, BG = '#102345', '#536481', '#c9d5e6', '#f4f7fc'
MIL, TH, ONE, DEC = '#7c3aed', '#0f8a6a', '#1464ed', '#c2410c'
MIL_S, TH_S, ONE_S, DEC_S = '#f1eaff', '#e3f7f0', '#e7f0ff', '#fff0e6'
T_C, H_C, TH_C = '#1464ed', '#0f9a73', '#e0661d'
FONT = "font-family=\"'DM Sans',Arial,Helvetica,sans-serif\""


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="#ffffff" stroke="#dbe4f0"/>{body}</svg>')


def text(x, y, s, size=16, fill=INK, weight=600, anchor='middle', extra=''):
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


def rect(x, y, w, h, fill, stroke='none', rx=0, sw=1, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def line(x1, y1, x2, y2, stroke=INK, sw=2, extra=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def arrow_defs(col='#f4a72d', id_='ar'):
    return (f'<defs><marker id="{id_}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker></defs>')


# ------------------------------------------------------------------ 1. place value chart with periods
def periods():
    num = '4075235'
    cols = [('Hundred', 'thousands', TH, TH_S), ('Ten', 'thousands', TH, TH_S), ('', 'Thousands', TH, TH_S),
            ('', 'Hundreds', ONE, ONE_S), ('', 'Tens', ONE, ONE_S), ('', 'Ones', ONE, ONE_S)]
    cols = [('', 'Millions', MIL, MIL_S)] + cols
    W, cw, x0 = 760, 96, 44
    b = [text(W / 2, 40, 'Read big numbers one group (period) at a time', 19, weight=800)]
    groups = [(0, 1, 'MILLIONS', MIL, MIL_S), (1, 3, 'THOUSANDS', TH, TH_S), (4, 3, 'ONES', ONE, ONE_S)]
    for start, n, name, c, s in groups:
        x = x0 + start * cw
        b.append(rect(x + 3, 60, n * cw - 6, 30, s, rx=8))
        b.append(text(x + n * cw / 2, 81, name, 13, c, 800, extra='letter-spacing="1.5"'))
    for i, (a, bb, c, s) in enumerate(cols):
        x = x0 + i * cw
        b.append(rect(x + 3, 98, cw - 6, 150, s, rx=10))
        b.append(text(x + cw / 2, 122, a, 13, MUTED, 700))
        b.append(text(x + cw / 2, 139, bb, 13, MUTED, 700))
        b.append(text(x + cw / 2, 215, num[i], 54, c, 800))
    b.append(text(W / 2, 290, '4 075 235  →  four <tspan fill="#7c3aed">million</tspan>, seventy-five <tspan fill="#0f8a6a">thousand</tspan>, two hundred thirty-five', 17, INK, 700))
    b.append(text(W / 2, 318, 'Say the number in each group, then the group’s name. You never say “ones”.', 14, MUTED, 500))
    return svg(W, 340, ''.join(b), 'Place value chart showing 4 075 235 split into the millions, thousands and ones groups')


# ------------------------------------------------------------------ 2. three forms
def three_forms():
    W = 760
    b = [text(W / 2, 40, 'One number, three ways to write it', 19, weight=800)]
    boxes = [('STANDARD FORM', '75 235', 'the number in digits', ONE, ONE_S),
             ('EXPANDED FORM', '70 000 + 5 000 + 200 + 30 + 5', 'the value of each digit, added up', TH, TH_S),
             ('WORD FORM', 'seventy-five thousand two hundred thirty-five', 'the number in words', MIL, MIL_S)]
    y = 62
    for lab, val, note, c, s in boxes:
        b.append(rect(30, y, W - 60, 76, s, rx=12))
        b.append(text(50, y + 26, lab, 12.5, c, 800, 'start', 'letter-spacing="1.4"'))
        b.append(text(50, y + 58, val, 25 if len(val) < 32 else 20, INK, 800, 'start'))
        b.append(text(W - 50, y + 26, note, 13, MUTED, 600, 'end'))
        y += 90
    b.append(text(W / 2, y + 14, 'All three show the same amount. Changing the form never changes the number.', 14.5, MUTED, 600))
    return svg(W, y + 36, ''.join(b), 'Standard form 75 235, expanded form 70 000 + 5 000 + 200 + 30 + 5, and word form seventy-five thousand two hundred thirty-five')


# ------------------------------------------------------------------ 3. zero as a placeholder
def zeros():
    W = 760
    names = ['Ten thousands', 'Thousands', 'Hundreds', 'Tens', 'Ones']
    b = [text(W / 2, 38, 'Zero holds a place', 19, weight=800)]
    cw, x0 = 104, 70
    for i, n in enumerate(names):
        b.append(text(x0 + i * cw + cw / 2, 70, n, 13, MUTED, 700))
    rows = [('40 060', '40060', True), ('46', '00046', False)]
    for r, (label, digits, ok) in enumerate(rows):
        y = 84 + r * 92
        for i, d in enumerate(digits):
            show = not (not ok and d == '0')
            b.append(rect(x0 + i * cw + 4, y, cw - 8, 70, ONE_S if show else '#f7f9fc', rx=10))
            if show:
                b.append(text(x0 + i * cw + cw / 2, y + 50, d, 40, ONE if d != '0' else MUTED, 800))
        b.append(text(x0 + 5 * cw + 20, y + 32, label, 22, INK, 800, 'start'))
        b.append(text(x0 + 5 * cw + 20, y + 54, 'forty thousand sixty' if ok else 'forty-six', 13, MUTED, 600, 'start'))
    b.append(text(W / 2, 290, 'Take the zeros out of 40 060 and the 4 and 6 slide over to make 46: a very different number!', 14.5, MUTED, 600))
    return svg(W, 312, ''.join(b), 'Chart comparing 40 060 with 46: the zeros keep the 4 in the ten thousands place and the 6 in the tens place')


# ------------------------------------------------------------------ 4. ten times: base-ten blocks
def cube(x, y, s, top, left, right):
    h = s * .5
    return (f'<path d="M{x},{y} l{s},{-h} l{s},{h} l{-s},{h}z" fill="{top}"/>'
            f'<path d="M{x},{y} l{s},{h} v{s} l{-s},{-h}z" fill="{left}"/>'
            f'<path d="M{x + s},{y + h} l{s},{-h} v{s} l{-s},{h}z" fill="{right}"/>')


def ten_times():
    W, H = 760, 330
    b = [arrow_defs(), text(W / 2, 38, 'Each place is worth 10 times the place to its right', 19, weight=800)]
    s = 9
    green, yellow, blue, violet = ('#bbf7d0', '#22c55e', '#16a34a'), ('#fde68a', '#f59e0b', '#d97706'), ('#bfdbfe', '#3b82f6', '#2563eb'), ('#ddd6fe', '#8b5cf6', '#7c3aed')
    # one: a single unit cube
    b.append(cube(70, 200, s * 2, *green))
    # ten: a rod of 10
    for k in range(10):
        b.append(cube(210, 230 - k * s * 1.6, s * 1.6, *yellow))
    # hundred: a flat 10 x 10
    for i in range(9, -1, -1):
        for j in range(10):
            b.append(cube(330 + (j - i) * s, 170 + (i + j) * s * .5, s, *blue))
    # thousand: a big cube drawn as a 10 x 10 x 10 block outline with faces
    S = 66
    x, y = 590, 176
    b.append(f'<path d="M{x},{y} l{S},{-S / 2} l{S},{S / 2} l{-S},{S / 2}z" fill="{violet[0]}"/>')
    b.append(f'<path d="M{x},{y} l{S},{S / 2} v{S} l{-S},{-S / 2}z" fill="{violet[1]}"/>')
    b.append(f'<path d="M{x + S},{y + S / 2} l{S},{-S / 2} v{S} l{-S},{S / 2}z" fill="{violet[2]}"/>')
    for k in range(1, 10):  # grid lines on the faces
        f = k / 10
        b.append(line(x + S * f, y + S * f / 2, x + S * f, y + S * f / 2 + S, '#ffffff', .6, 'opacity=".55"'))
        b.append(line(x, y + S * f, x + S, y + S / 2 + S * f, '#ffffff', .6, 'opacity=".55"'))
        b.append(line(x + S + S * f, y + S / 2 - S * f / 2, x + S + S * f, y + S / 2 - S * f / 2 + S, '#ffffff', .6, 'opacity=".45"'))
        b.append(line(x + S, y + S / 2 + S * f, x + 2 * S, y + S * f, '#ffffff', .6, 'opacity=".45"'))
    labels = [(88, '1', 'one'), (225, '10', 'ten'), (339, '100', 'one hundred'), (656, '1 000', 'one thousand')]
    for lx, n, w in labels:
        b.append(text(lx, 296, n, 24, INK, 800))
        b.append(text(lx, 316, w, 13, MUTED, 600))
    for x1, x2 in [(100, 200), (245, 315), (440, 590)]:
        b.append(f'<path d="M{x1},96 Q{(x1 + x2) / 2},66 {x2},96" fill="none" stroke="#f4a72d" stroke-width="3" marker-end="url(#ar)"/>')
        b.append(text((x1 + x2) / 2, 64, '× 10', 15, '#a05a00', 800))
    return svg(W, H, ''.join(b), 'Base-ten blocks: 1 unit cube, a rod of 10, a flat of 100 and a cube of 1 000. Each is ten times the one before.')


# ------------------------------------------------------------------ 5. shifting digits
def shift():
    W, H = 760, 300
    names = ['Ten thousands', 'Thousands', 'Hundreds', 'Tens', 'Ones', 'Tenths']
    cw, x0 = 100, 80
    b = [arrow_defs(), text(W / 2, 36, '× 10 moves every digit one place to the left', 19, weight=800)]
    for i, n in enumerate(names):
        b.append(text(x0 + i * cw + cw / 2, 66, n, 12.5, DEC if i == 5 else MUTED, 700))
    rows = [('3.4', {4: '3', 5: '4'}), ('34', {3: '3', 4: '4'}), ('340', {2: '3', 3: '4', 4: '0'}), ('3 400', {1: '3', 2: '4', 3: '0', 4: '0'})]
    for r, (label, digs) in enumerate(rows):
        y = 78 + r * 52
        for i in range(6):
            b.append(rect(x0 + i * cw + 4, y, cw - 8, 42, DEC_S if i == 5 else ONE_S, rx=8))
            if i in digs:
                b.append(text(x0 + i * cw + cw / 2, y + 32, digs[i], 28, DEC if i == 5 else (MUTED if digs[i] == '0' else ONE), 800))
        if r < 3:
            b.append(text(44, y + 52, '× 10 ↓', 13, '#a05a00', 800))
        b.append(text(x0 + 6 * cw + 16, y + 29, label, 20, INK, 800, 'start'))
    b.append(line(x0 + 5 * cw, 74, x0 + 5 * cw, 278, DEC, 2, 'stroke-dasharray="4 4"'))
    return svg(W, H, ''.join(b), 'Place value chart: 3.4 times 10 is 34, times 10 is 340, times 10 is 3 400. The digits move one place left each time.')


# ------------------------------------------------------------------ 6. tenths, hundredths, thousandths
def decimal_parts():
    W, H = 760, 330
    b = [text(W / 2, 36, 'Split one whole into 10, 100 or 1 000 equal parts', 19, weight=800)]
    S = 180
    panels = [(40, 'one tenth', '0.1 = 1/10', 10, 'col'), (290, 'one hundredth', '0.01 = 1/100', 100, 'sq'), (540, 'one thousandth', '0.001 = 1/1000', 1000, 'th')]
    for x, name, eq, parts, kind in panels:
        y = 62
        b.append(rect(x, y, S, S, '#ffffff', LINE, 0, 1.5))
        if kind == 'col':
            b.append(rect(x, y, S / 10, S, T_C, extra='opacity=".85"'))
        if kind == 'sq':
            b.append(rect(x, y, S / 10, S / 10, H_C, extra='opacity=".85"'))
        if kind == 'th':
            b.append(rect(x, y, S / 100, S / 10, TH_C))
        for k in range(1, 10):
            b.append(line(x + S * k / 10, y, x + S * k / 10, y + S, '#9fb0c8', 1))
            if kind != 'col':
                b.append(line(x, y + S * k / 10, x + S, y + S * k / 10, '#9fb0c8', .7))
        if kind == 'th':  # magnifier on the first hundredth
            mx, my, M = x + 70, y + 40, 96
            b.append(f'<line x1="{x + S / 10}" y1="{y}" x2="{mx}" y2="{my}" stroke="#f4a72d" stroke-width="1.5" stroke-dasharray="4 3"/>')
            b.append(f'<line x1="{x + S / 10}" y1="{y + S / 10}" x2="{mx}" y2="{my + M}" stroke="#f4a72d" stroke-width="1.5" stroke-dasharray="4 3"/>')
            b.append(rect(mx, my, M, M, '#ffffff', '#f4a72d', 4, 2.5))
            b.append(rect(mx, my, M / 10, M, TH_C))
            for k in range(1, 10):
                b.append(line(mx + M * k / 10, my, mx + M * k / 10, my + M, '#9fb0c8', 1))
            b.append(rect(x, y, S / 10, S / 10, 'none', '#f4a72d', 0, 2))
        b.append(text(x + S / 2, y + S + 32, name, 17, INK, 800))
        b.append(text(x + S / 2, y + S + 56, eq, 16, [T_C, H_C, TH_C][panels.index((x, name, eq, parts, kind))], 800))
    return svg(W, H, ''.join(b), 'Three squares, each one whole: one tenth is 1 of 10 columns, one hundredth is 1 of 100 small squares, one thousandth is 1 of 1 000 slivers')


# ------------------------------------------------------------------ 7. place value symmetry
def symmetry():
    W, H = 760, 250
    names = ['Thousands', 'Hundreds', 'Tens', 'Ones', 'Tenths', 'Hundredths', 'Thousandths']
    cw, x0 = 100, 30
    b = [text(W / 2, 36, 'The ones place is the middle of the mirror', 19, weight=800)]
    for i, n in enumerate(names):
        c, s = (DEC, DEC_S) if i > 3 else (ONE, ONE_S)
        if i == 3:
            c, s = '#a05a00', '#fff6df'
        b.append(rect(x0 + i * cw + 4, 60, cw - 8, 58, s, rx=10))
        b.append(text(x0 + i * cw + cw / 2, 95, n, 13.5, c, 800))
    b.append(f'<circle cx="{x0 + 4 * cw}" cy="110" r="5" fill="{DEC}"/>')
    b.append(text(x0 + 4 * cw, 54, 'decimal point ↓', 11.5, DEC, 700))
    for k, col in [(1, '#f4a72d'), (2, '#e0a53a'), (3, '#c99540')]:
        a = x0 + (3 - k) * cw + cw / 2
        z = x0 + (3 + k) * cw + cw / 2
        mid = x0 + 3 * cw + cw / 2
        b.append(f'<path d="M{a},124 Q{mid},{150 + k * 26} {z},124" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="6 4"/>')
    b.append(text(W / 2, 236, 'Tens ↔ tenths   ·   hundreds ↔ hundredths   ·   thousands ↔ thousandths', 15, INK, 700))
    return svg(W, H, ''.join(b), 'Place value names mirror around the ones place: tens and tenths, hundreds and hundredths, thousands and thousandths')


# ------------------------------------------------------------------ 8. money
def money():
    W, H = 760, 260
    b = [text(W / 2, 36, '345 cents = $3.45', 21, weight=800)]
    cols = [('Dollars (ones)', '3', ONE, ONE_S, '3 loonies'), ('Dimes (tenths)', '4', T_C, '#e7f0ff', '4 dimes = 40¢'), ('Pennies (hundredths)', '5', H_C, TH_S, '5 cents')]
    x = 90
    for i, (n, d, c, s, note) in enumerate(cols):
        b.append(rect(x + i * 200, 58, 180, 130, s, rx=12))
        b.append(text(x + i * 200 + 90, 84, n, 14, c, 800))
        b.append(text(x + i * 200 + 90, 148, d, 54, c, 800))
        b.append(text(x + i * 200 + 90, 178, note, 13, MUTED, 600))
    b.append(f'<circle cx="{x + 190}" cy="150" r="7" fill="{DEC}"/>')
    b.append(text(W / 2, 222, '100 cents make 1 dollar, so 1 cent is one hundredth of a dollar: $0.01.', 15, INK, 600))
    b.append(text(W / 2, 246, 'Canada stopped making pennies in 2013, but the hundredths place still counts cents.', 13, MUTED, 500))
    return svg(W, H, ''.join(b), '345 cents written as $3.45: 3 dollars, 4 dimes (tenths) and 5 cents (hundredths)')


# ------------------------------------------------------------------ 9. decimals on a number line
def numberline():
    W, H = 760, 280
    b = [text(W / 2, 34, 'Zoom in: between any two numbers there are more numbers', 19, weight=800)]
    def nl(y, lo, hi, step_lbl, labels, mark=None, hl=None):
        x0, x1 = 60, 700
        out = []
        if hl:
            a = x0 + (hl[0] - lo) / (hi - lo) * (x1 - x0)
            z = x0 + (hl[1] - lo) / (hi - lo) * (x1 - x0)
            out.append(rect(a, y - 22, z - a, 44, '#f4a72d', rx=6, extra='opacity=".18"'))
        out.append(line(x0 - 20, y, x1 + 20, y, INK, 2.5))
        for k in range(11):
            x = x0 + k * (x1 - x0) / 10
            out.append(line(x, y - (14 if k in (0, 10) else 9), x, y + (14 if k in (0, 10) else 9), INK, 2 if k in (0, 10) else 1.4))
            out.append(text(x, y + 34, labels[k], 14 if k in (0, 10) else 12.5, INK if k in (0, 10) else MUTED, 800 if k in (0, 10) else 600))
        if mark is not None:
            x = x0 + (mark[0] - lo) / (hi - lo) * (x1 - x0)
            out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{TH_C}"/>')
            out.append(text(x, y - 18, mark[1], 15, TH_C, 800))
        return ''.join(out)
    b.append(nl(92, 2, 3, 'tenths', ['2'] + [f'2.{k}' for k in range(1, 10)] + ['3'], (2.3, '2.3'), (2.3, 2.4)))
    b.append(f'<path d="M{60 + 3 * 64},118 L60,170 M{60 + 4 * 64},118 L700,170" stroke="#f4a72d" stroke-width="1.5" stroke-dasharray="5 4" fill="none"/>')
    b.append(nl(200, 2.3, 2.4, 'hundredths', ['2.3'] + [f'2.3{k}' for k in range(1, 10)] + ['2.4'], (2.35, '2.35')))
    b.append(text(W / 2, 266, 'The gap from 2.3 to 2.4 splits into 10 hundredths. Each of those splits into 10 thousandths…', 13.5, MUTED, 600))
    return svg(W, H, ''.join(b), 'A number line from 2 to 3 in tenths, then a zoom into 2.3 to 2.4 in hundredths, showing 2.35 halfway')


# ------------------------------------------------------------------ 10. compare by lining up
def compare():
    W, H = 760, 250
    names = ['Ones', 'Tenths', 'Hundredths']
    b = [text(W / 2, 36, 'Line up the decimal points, then compare from the left', 19, weight=800)]
    cw, x0 = 120, 200
    for i, n in enumerate(names):
        b.append(text(x0 + i * cw + cw / 2 + (14 if i else 0), 70, n, 13.5, MUTED, 700))
    rows = [('4.7', ['4', '7', '0'], T_C), ('4.56', ['4', '5', '6'], DEC)]
    for r, (lab, ds, c) in enumerate(rows):
        y = 84 + r * 66
        b.append(text(x0 - 40, y + 40, lab, 22, c, 800, 'end'))
        for i, dgt in enumerate(ds):
            xx = x0 + i * cw + (14 if i else 0)
            fill = '#fff6df' if i == 1 else ('#e3f7f0' if i == 0 else '#f7f9fc')
            stroke = '#f4a72d' if i == 1 else 'none'
            b.append(rect(xx + 6, y, cw - 12, 54, fill, stroke, 10, 2.5))
            ghost = (r == 0 and i == 2)
            b.append(text(xx + cw / 2, y + 40, dgt, 32, MUTED if ghost else c, 800, extra='opacity=".45"' if ghost else ''))
        b.append(f'<circle cx="{x0 + cw + 7}" cy="{y + 44}" r="5" fill="{INK}"/>')
    b.append(text(W / 2, 236, 'Ones match (4 = 4). Tenths: 7 > 5, so 4.7 > 4.56. The extra digit in 4.56 does not make it bigger.', 14, INK, 600))
    return svg(W, H, ''.join(b), 'Comparing 4.7 and 4.56 lined up by place value: ones are equal, 7 tenths is more than 5 tenths, so 4.7 is greater')


# ------------------------------------------------------------------ 11. rounding on a number line
def rounding():
    W, H = 760, 230
    b = [arrow_defs(TH_C, 'ar2'), text(W / 2, 36, 'Round 347.89 to the nearest whole number', 19, weight=800)]
    x0, x1, y = 80, 680, 120
    b.append(line(x0 - 30, y, x1 + 30, y, INK, 2.5))
    for k in range(11):
        x = x0 + k * (x1 - x0) / 10
        big = k in (0, 10)
        b.append(line(x, y - (16 if big else 8), x, y + (16 if big else 8), INK if big else '#9fb0c8', 2.2 if big else 1.4))
        if k == 5:
            b.append(line(x, y - 30, x, y + 30, '#a05a00', 2, 'stroke-dasharray="5 4"'))
            b.append(text(x, y - 38, 'halfway: 347.5', 13.5, '#a05a00', 800))
    b.append(text(x0, y + 42, '347', 22, INK, 800))
    b.append(text(x1, y + 42, '348', 22, INK, 800))
    xm = x0 + 0.89 * (x1 - x0)
    b.append(f'<circle cx="{xm}" cy="{y}" r="8" fill="{TH_C}"/>')
    b.append(text(xm - 6, y + 40, '347.89', 16, TH_C, 800))
    b.append(f'<path d="M{xm + 4},{y - 12} Q{(xm + x1) / 2},{y - 44} {x1 - 3},{y - 20}" fill="none" stroke="{TH_C}" stroke-width="2.5" marker-end="url(#ar2)"/>')
    b.append(text(W / 2, 202, '347.89 is past the halfway mark, so it is closer to 348. It rounds up to 348.', 15, INK, 600))
    return svg(W, H, ''.join(b), 'Number line from 347 to 348. 347.89 is past the halfway point 347.5, so it rounds up to 348.')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {'periods': periods, 'three-forms': three_forms, 'zero-placeholder': zeros, 'ten-times-blocks': ten_times,
             'shift-digits': shift, 'decimal-parts': decimal_parts, 'place-value-mirror': symmetry, 'money-decimals': money,
             'zoom-number-line': numberline, 'compare-decimals': compare, 'rounding-line': rounding}
    for name, fn in files.items():
        (OUT / f'{name}.svg').write_text(fn())
    print(f'Wrote {len(files)} diagrams to {OUT}')


if __name__ == '__main__':
    main()
