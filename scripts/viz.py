"""Generic teaching visuals for Learn It ideas, chosen in JSON with  "viz": {"type": ..., ...}.
Types: timeline {items[[year, label]]}, chain {heads?, items[]}, compare {left{title, items[]}, right{title, items[]}}, person {name, role, facts[[k,v]]},
       prompt {title, text}, chips {items[[icon, label]]}, stat {big, label}.
Real text, no baked-in labels. Used by any unit through scripts/unit_pages.py."""
import html
e = lambda s: html.escape(str(s), quote=True)

def chain(v):
    heads = v.get('heads') or [''] * len(v['items'])
    return ('<ol class="rv-chain" aria-label="' + e(v.get('label', 'Steps')) + '">' + ''.join(
        f'<li>{"<small>" + e(h) + "</small>" if h else ""}<span>{e(t)}</span></li>' for h, t in zip(heads, v['items'])) + '</ol>')

def compare(v):
    def col(c, cls):
        return f'<div class="rv-col {cls}"><h4>{e(c["title"])}</h4><ul>' + ''.join(f'<li>{e(i)}</li>' for i in c['items']) + '</ul></div>'
    mid = f'<span class="rv-arrow" aria-hidden="true">{e(v.get("arrow", "→"))}</span>'
    return f'<div class="rv-compare">{col(v["left"], "rv-l")}{mid}{col(v["right"], "rv-r")}</div>'

def person(v):
    facts = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(val)}</dd></div>' for k, val in v['facts'])
    return (f'<div class="rv-person"><div class="rv-badge" aria-hidden="true">{e(v["name"][:1])}</div><div><h4>{e(v["name"])}</h4>'
            f'<p>{e(v.get("role", ""))}</p></div><dl>{facts}</dl></div>')

def prompt(v):
    return f'<div class="rv-prompt"><strong>{e(v["title"])}</strong><p>{e(v["text"])}</p></div>'

def chips(v):
    return '<ul class="rv-chips">' + ''.join(f'<li><span aria-hidden="true">{e(i)}</span>{e(l)}</li>' for i, l in v['items']) + '</ul>'

def stat(v):
    return f'<div class="rv-stat"><strong>{e(v["big"])}</strong><span>{e(v["label"])}</span></div>'

def timeline(v):
    return ('<ol class="rv-timeline" aria-label="' + e(v.get('label', 'Timeline')) + '">' + ''.join(
        f'<li><b>{e(y)}</b><span>{e(t)}</span></li>' for y, t in v['items']) + '</ol>')

TYPES = {'timeline': timeline, 'chain': chain, 'compare': compare, 'person': person, 'prompt': prompt, 'chips': chips, 'stat': stat}

def render(v):
    return TYPES[v['type']](v) if v and v.get('type') in TYPES else ''
