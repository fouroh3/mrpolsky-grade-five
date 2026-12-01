"""Helpers for writing unit JSON compactly (Stories of Canada)."""
import html
e = html.escape

def mc(q, choices, ans, explain, fb):
    """fb: {wrong_index: feedback}. Returns question dict with feedback list aligned to choices."""
    return {'q': q, 'choices': choices, 'answer': ans, 'explain': explain,
            'feedback': [fb.get(i, '') if i != ans else '' for i in range(len(choices))]}

def steps_vis(label, items, col='#b45309'):
    li = ''.join(f'<li style="flex:1 1 130px;list-style:none;padding:.7rem .8rem;border-radius:12px;border:1.5px solid {col};background:var(--paper,#fff)">'
                 f'<b style="display:block;font-size:.74rem;letter-spacing:.06em;color:{col}">{e(a)}</b>{e(b)}</li>' for a, b in items)
    return f'<ol aria-label="{e(label)}" style="display:flex;flex-wrap:wrap;gap:.5rem;padding:0;margin:0;font-size:.92rem;line-height:1.35">{li}</ol>'

def cards_vis(label, items, col='#b45309'):
    li = ''.join(f'<li style="list-style:none;padding:.65rem .8rem;border-radius:12px;border:1.5px solid var(--line,#e3eaf4);border-top:5px solid {col};background:var(--paper,#fff)">'
                 f'<b style="display:block;margin-bottom:.15rem">{e(a)}</b><span style="color:var(--muted,#536481)">{e(b)}</span></li>' for a, b in items)
    return (f'<ul aria-label="{e(label)}" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,150px),1fr));gap:.5rem;padding:0;margin:0;font-size:.9rem;line-height:1.35">{li}</ul>')

def big_vis(label, number, caption, col='#b45309'):
    return (f'<div role="img" aria-label="{e(label)}" style="display:flex;align-items:center;gap:1rem;padding:.4rem 0">'
            f'<div style="font:800 clamp(2rem,9vw,3.2rem)/1 Manrope,sans-serif;color:{col}">{e(number)}</div>'
            f'<div style="font-size:.95rem;line-height:1.35;color:var(--muted,#536481)">{e(caption)}</div></div>')

def compare_vis(label, a, b, col1='#be123c', col2='#0f766e'):
    """Two-column then-and-now comparison. a, b = (heading, [lines])"""
    def col(h, lines, c):
        return (f'<div style="flex:1 1 200px;border-top:5px solid {c};padding:.5rem .1rem"><b style="color:{c}">{e(h)}</b>'
                '<ul style="margin:.3rem 0 0;padding-left:1.1rem;font-size:.92rem;line-height:1.4">' + ''.join(f'<li>{e(x)}</li>' for x in lines) + '</ul></div>')
    return f'<div role="group" aria-label="{e(label)}" style="display:flex;flex-wrap:wrap;gap:1rem">{col(*a, col1)}{col(*b, col2)}</div>'

def vid_note():
    return None
