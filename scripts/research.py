"""'Research it': a slim, collapsible callout for teachers and students on unit hubs and lessons,
plus printable research tools (notes organizer, rubric, source check) and a teacher page.
Content lives in content/research/<unit-id>.json."""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = [
    ('note-organizer.html', '📝', 'Notes organizer', 'Print it. Fill in facts, sources and new words.'),
    ('rubric.html', '✅', 'Simple rubric', 'Four things a strong research project shows.'),
    ('source-check.html', '🔍', 'Can I trust it?', 'A quick checklist for any website or book.'),
]

KINDS = ('reference', 'website', 'explanation')

def lkey(l):
    """A lesson's research key: its slug, or the file name of its page."""
    return l.get('slug') or l['path'].rsplit('/', 1)[-1].rsplit('.', 1)[0]

def _auto_sources(unit, slug):
    """Sources for a lesson or unit, taken from the links already on the lesson (reference, website and explanation cards)."""
    lessons = [l for l in unit['lessons'] if (slug is None or lkey(l) == slug)]
    out, seen = [], set()
    for l in lessons:
        for a in l.get('activities', []):
            u = a.get('url', '')
            if a.get('type') in KINDS and u.startswith('http') and u not in seen and (a['title'], a.get('provider')) not in seen and 'Black Gold' not in a.get('provider', ''):
                seen.add(u); seen.add((a['title'], a.get('provider')))
                out.append({'title': a['title'], 'by': a.get('provider', ''), 'url': u, 'note': a.get('desc', '')})
    return out[:4 if slug else 3]

def load(unit_id, unit=None):
    p = ROOT / 'content' / 'research' / f'{unit_id}.json'
    if not p.exists():
        return None
    data = json.loads(p.read_text())
    if unit is not None:
        if 'sources' not in data['unit']:
            base = _auto_sources(unit, None)
            fill = GENERAL if unit.get('subject') in ('social', 'science') else []
            data['unit']['sources'] = base + [s for s in fill if s['url'] not in {x['url'] for x in base}][:2]
        for slug, d in data['lessons'].items():
            if 'sources' not in d:
                d['sources'] = _auto_sources(unit, slug) or data['unit']['sources'][:2]
    return data

GENERAL = [
    {'title': 'The Canadian Encyclopedia', 'by': 'Historica Canada', 'url': 'https://thecanadianencyclopedia.ca/en', 'note': 'Search any person, place or idea. Many articles have plain-language versions.'},
    {'title': 'Canadian Climate Normals', 'by': 'Environment and Climate Change Canada', 'url': 'https://climate.weather.gc.ca/climate_normals/index_e.html', 'note': 'Real temperature and rain numbers for towns across Canada.'},
]

def bar(b, frm, unit_id, slug=None):
    """The callout. On a lesson it shows that lesson's questions and sources; on a hub it shows the unit-wide ones."""
    data = load(unit_id, b.UNITS[unit_id])
    if not data or (slug and slug not in data['lessons']):
        return ''
    link = b.link
    d = data['lessons'][slug] if slug else data['unit']
    qs = ''.join(f'<li>{e(q)}</li>' for q in d['questions'])
    srcs = ''.join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener"><b>{e(s["title"])}</b><small>{e(s["by"])} ↗</small></a><span>{e(s["note"])}</span></li>' for s in d['sources'])
    if slug:
        have = {x['url'] for x in d['sources']}
        srcs += ''.join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener"><b>{e(s["title"])}</b><small>{e(s["by"])} ↗</small></a><span>{e(s["note"])}</span></li>' for s in data['unit']['sources'][:1] if s['url'] not in have)
    tools = ''.join(f'<a href="{link(frm, "research/" + p)}"><span aria-hidden="true">{ic}</span><b>{e(t)}</b><small>{e(sub)}</small></a>' for p, ic, t, sub in TOOLS)
    more = '' if not slug else f'<a class="rs-more" href="{link(frm, b.UNITS[unit_id]["path"])}#research">More questions for the whole unit →</a>'
    teach = f'<a class="rs-more" href="{link(frm, "research/index.html")}">All research tools for teachers →</a>'
    kicker = ('Research this region' if unit_id == 'regions-of-canada' else 'Research this lesson') if slug else 'Research it'
    return (f'<details class="research-bar" id="research"><summary><span class="rs-icon" aria-hidden="true">🔎</span>'
            f'<span class="rs-title"><b>{kicker}</b><small>Questions, trusted sources and printables for projects</small></span>'
            '<span class="rs-chev" aria-hidden="true"></span></summary>'
            f'<div class="rs-body{"" if srcs else " rs-nosrc"}"><section class="rs-col rs-q"><h3>Big questions</h3><p>Pick one, or let students choose.</p>'
            f'<ol>{qs}</ol></section>'
            + (f'<section class="rs-col rs-s"><h3>Trusted sources</h3><p>Chosen for Grade 5 readers. Opens in a new tab.</p><ul>{srcs}</ul></section>' if srcs else '') +
            f'<section class="rs-col rs-t"><h3>Print and use</h3><div class="rs-tools">{tools}</div></section>'
            f'<p class="rs-foot">{more}{teach}</p></div></details>')

def _print_page(b, path, title, desc, inner, crumb):
    frm = f'research/{path}'
    L = lambda p: b.link(frm, p)
    body = (f'<article class="rs-print"><nav class="breadcrumb rs-noprint"><a href="{L("index.html")}">Home</a><span>›</span><a href="{L("research/index.html")}">Research tools</a><span>›</span><span aria-current="page">{e(crumb)}</span></nav>'
            f'<header class="rs-print-head"><div><span class="section-kicker">Research it · Mr. Polsky, Grade 5</span><h1>{e(title)}</h1></div>'
            '<button type="button" class="primary rs-noprint" onclick="window.print()">Print this page</button></header>'
            f'{inner}</article>')
    b.page(frm, title, desc, body, 'social', crumbs=[('Research it', 'research/index.html'), (title, frm)])

def build(b):
    f = lambda n: f'<div class="rs-field"><label>{n}</label><div class="rs-lines"></div></div>'
    header = '<div class="rs-name"><span>Name: ______________________</span><span>Date: ____________</span><span>Topic: ______________________</span></div>'
    rows = ''.join('<tr><td></td><td></td><td></td><td class="rs-tick">☐ Yes ☐ Not sure</td></tr>' for _ in range(3))
    _print_page(b, 'note-organizer.html', 'Research notes organizer',
                'A printable Grade 5 research notes page: your question, facts from three sources in your own words, new words and a source list.',
                header + f('My research question') +
                '<table class="rs-table"><thead><tr><th>Source (title and who made it)</th><th>Date or year</th><th>Facts in my own words</th><th>Can I trust it?</th></tr></thead>'
                f'<tbody>{rows}</tbody></table>'
                '<div class="rs-two">' + f('My big idea (the answer to my question)') + f('New words and what they mean') + '</div>'
                + f('Still wondering…') +
                '<p class="rs-tip"><b>Remember:</b> write facts in your own words. If you copy a sentence, put quotation marks around it and write where it came from.</p>',
                'Notes organizer')
    cols = ['Just starting', 'Getting there', 'Strong', 'Wow']
    crit = [
        ('My question', ['I have a question, but it is hard to answer.', 'My question can be answered, but it is very big or very small.', 'My question is clear and I can answer it with facts.', 'My question is clear, and I found a surprising or deeper part of it.']),
        ('My sources', ['I used one source.', 'I used two sources. I am not sure they are trustworthy.', 'I used three sources and checked they are trustworthy.', 'I used three or more sources, and compared them when they disagreed.']),
        ('My own words', ['Most of my notes are copied.', 'Some notes are in my own words.', 'Almost all my notes are in my own words.', 'All my notes are in my own words, with a list of my sources.']),
        ('What I show', ['I share a few facts.', 'I share facts, but they do not answer my question.', 'I answer my question with clear facts and examples.', 'I answer my question and explain why it matters, with maps, pictures or numbers.']),
    ]
    th = ''.join(f'<th>{c}</th>' for c in cols)
    tr = ''.join(f'<tr><th scope="row">{n}</th>' + ''.join(f'<td>{t}</td>' for t in ts) + '</tr>' for n, ts in crit)
    _print_page(b, 'rubric.html', 'Research project rubric',
                'A simple four-part rubric for a Grade 5 research project: question, sources, own words and what you show.',
                '<p>Circle the box that fits best for each row. A teacher can use the same page to give feedback.</p>'
                f'<div class="rs-table-wrap"><table class="rs-table rs-rubric"><thead><tr><th></th>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
                '<div class="rs-two">' + f('One thing I did well') + f('One thing I will try next') + '</div>', 'Rubric')
    checks = [('Who made it?', 'Is there an author or group you can name? Government, museums, universities and encyclopedias are usually safe bets.'),
              ('When was it made?', 'Look for a date. For weather or population numbers, newer is better.'),
              ('Why was it made?', 'To teach you something, or to sell something or change your mind?'),
              ('Do other sources agree?', 'Find the same fact in two other places. If they disagree, dig deeper.'),
              ('Can I understand it?', 'If it is too hard, try a kid-friendly or plain-language version of the same topic.')]
    li = ''.join(f'<li><span class="rs-box" aria-hidden="true">☐</span><div><b>{q}</b><p>{a}</p></div></li>' for q, a in checks)
    _print_page(b, 'source-check.html', 'Can I trust this source?',
                'A five-question checklist Grade 5 students can use to decide if a website, book or video is trustworthy for research.',
                header + f'<ul class="rs-check">{li}</ul><div class="rs-field"><label>Source I am checking (title and web address)</label><div class="rs-lines"></div></div>'
                '<p class="rs-tip"><b>Rule of three:</b> check each important fact in three places before you use it.</p>', 'Source check')
    L = lambda p: b.link('research/index.html', p)
    def panel(d):
        qs = ''.join(f'<li>{e(q)}</li>' for q in d['questions'])
        ss = ''.join(f'<li><a href="{e(x["url"])}" target="_blank" rel="noopener"><b>{e(x["title"])}</b> <small>{e(x["by"])} ↗</small></a> <span>{e(x["note"])}</span></li>' for x in d['sources'])
        return f'<div class="rs-panel"><div class="rs-q"><h4>Big questions</h4><ol>{qs}</ol></div><div class="rs-s"><h4>Trusted sources</h4><ul>{ss}</ul></div></div>'
    groups = ''
    for subj in b.SITE['subjects']:
        cards = ''
        for u in subj['units']:
            unit = b.UNITS.get(u['id'])
            data = load(u['id'], unit) if unit else None
            if not data:
                continue
            inner = f'<h3>Whole unit</h3>{panel(data["unit"])}'
            for l in unit['lessons']:
                k = lkey(l)
                if k in data['lessons']:
                    inner += f'<h3><a href="{L(l["path"])}">{e(l.get("nav_title") or l["title"])}</a></h3>{panel(data["lessons"][k])}'
            nq = len(data['unit']['questions']) + sum(len(v['questions']) for v in data['lessons'].values())
            cards += (f'<details class="rs-unit"><summary><b>{e(unit["title"])}</b><small>{nq} questions · plus trusted sources</small></summary>'
                      f'<div class="rs-unit-body">{inner}<p><a class="rs-more" href="{L(unit["path"])}#research">Open the unit page →</a></p></div></details>')
        if cards:
            groups += f'<h2>{e(subj["title"])}</h2><div class="rs-unit-list">{cards}</div>'
    if not groups:
        groups = '<p>More units are on the way.</p>'
    tools = ''.join(f'<a class="rs-tool" href="{L("research/" + p)}"><span aria-hidden="true">{ic}</span><b>{e(t)}</b><small>{e(sub)}</small></a>' for p, ic, t, sub in TOOLS)
    steps = ['<b>Pick a unit.</b> Open it below to see big questions and trusted sources, ready to go.',
             '<b>Choose a question.</b> Assign one to the class, or let students choose. Each one needs facts, not just opinions.',
             '<b>Take notes.</b> Print the notes organizer. Students write facts in their own words and list each source.',
             '<b>Check the sources.</b> Use the “Can I trust it?” checklist before students rely on a website.',
             '<b>Share and mark.</b> Students show what they learned. Use the rubric for feedback.']
    sl = ''.join(f'<li>{s}</li>' for s in steps)
    body = (f'<article class="rs-print rs-index"><nav class="breadcrumb rs-noprint"><a href="{L("index.html")}">Home</a><span>›</span><span aria-current="page">Research tools for teachers</span></nav>'
            '<header class="rs-print-head"><div><span class="section-kicker">For teachers and families</span><h1>Research tools: build a project from any lesson</h1>'
            '<p>Big questions, trusted sources and printables for every unit listed here. Everything is free to print and assign as is. Share a link in Google Classroom and students can start.</p></div></header>'
            f'<h2>How to assign a research task</h2><ol class="rs-steps">{sl}</ol><h2>Printables</h2><div class="rs-tools rs-tools-wide">{tools}</div>{groups}</article>')
    b.page('research/index.html', 'Research tools for teachers: Grade 5 projects', 'Teacher guide to Grade 5 research projects: big questions and trusted sources by unit, plus a notes organizer, rubric and source check.', body, 'social',
           crumbs=[('Research tools', 'research/index.html')])
