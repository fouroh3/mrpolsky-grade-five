"""Unit hubs and lessons for every subject (Regions of Canada has its own builder in build.py), using the shared lesson structure:
Learn It, Video, Explore, Examples, Guided Practice, Practice, Connections,
Activities & extra help (only sections with real content are shown)."""
import json
import extras
import backbone
import viz
import research
import adaptive
import os, hashlib
_SITE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')

def _ver(name):
    """Short content hash of an interactive's page, so browsers re-fetch it when it changes (no stale cached copy)."""
    try:
        return hashlib.md5(open(os.path.join(_SITE_DIR, 'interactives', name, 'index.html'), 'rb').read()).hexdigest()[:8]
    except OSError:
        return ''

def build(b):
    e, link = b.e, b.link
    for subj in b.SITE['subjects']:
        for u in subj['units']:
            unit = b.UNITS.get(u['id'])
            if not unit or u['id'] in b.CUSTOM_UNITS:
                continue
            build_hub(b, subj, unit)
            for i, lesson in enumerate(unit['lessons']):
                build_lesson(b, subj, unit, i, lesson)

def explore_block(b, frm, x):
    e, link = b.e, b.link
    if x['type'] == 'place-value-chart':
        cfg = json.dumps(x.get('config', {}))
        return (f'<div class="pv-explorer" data-pv-explorer=\'{e(cfg)}\'>'
                '<div class="pv-number" aria-live="polite"></div>'
                '<div class="pv-chart" role="group" aria-label="Place value chart"></div>'
                '<div class="pv-readouts"><p><strong>Expanded form:</strong> <span class="pv-expanded"></span></p>'
                '<p><strong>Word form:</strong> <span class="pv-words"></span></p></div>'
                '<div class="pv-controls"><button type="button" class="secondary" data-pv-random>New number</button>'
                '<button type="button" class="text-button" data-pv-clear>Clear</button></div>'
                '<noscript><p>This model needs JavaScript. Use the place value chart in the Learn It section instead.</p></noscript></div>')
    if x['type'] == 'interactive':
        # A self-contained interactive at site/interactives/<name>/index.html, shown in a lazy frame.
        src = link(frm, f"interactives/{x['name']}/index.html") + ('?' + '&'.join(filter(None, [x.get('query'), 'v=' + _ver(x['name'])])))
        return (f'<article class="cells-live-model flagship-model"><div class="flagship-frame" style="--frame-h:{int(x.get("height", 560))}px">'
                f'<iframe src="{e(src)}" title="{e(x["title"])}" loading="lazy"{" data-fixed" if x.get("fixed") else ""}></iframe></div>'
                f'<p class="flagship-description">{e(x["description"])}</p>'
                f'<a class="secondary flagship-open" href="{e(src)}" target="_blank" rel="noopener">Open full-screen workspace ↗</a></article>')
    return ''

def chapter_question(e, key, n, j, q, guide):
    """One chapter question: a writing box saved on this device, plus a 'compare with a strong answer' reveal."""
    if guide is None:
        return f'<li>{e(q)}</li>'
    qid = f'{key}-ch{n}-q{j + 1}'
    return (f'<li class="write-q"><label for="{qid}">{e(q)}</label>'
            f'<textarea id="{qid}" class="write-box" data-save="answer:{qid}" rows="3" placeholder="Type your answer in full sentences…"></textarea>'
            '<span class="write-saved" aria-live="polite"></span>'
            f'<details class="strong-answer"><summary>Compare with a strong answer</summary><p><b>{"Tip:" if guide.startswith("Look back") else "A strong answer mentions:"}</b> {e(guide)}</p></details></li>')

def chapter_guide(b, frm, chapters, key='novel'):
    """Chapter-by-chapter reading guide (novel studies): hidden recap, vocabulary with meanings, the teacher's questions as writing boxes."""
    e = b.e
    cards = ''
    for i, c in enumerate(chapters):
        words = ''.join(f'<div class="word-card"><dt>{e(v[0])}</dt><dd>{e(v[1])}</dd></div>' for v in c['vocab'])
        ans = c.get('answers') or [None] * len(c['questions'])
        qs = ''.join(chapter_question(e, key, c['n'], j, q, ans[j]) for j, q in enumerate(c['questions']))
        cards += (f'<details class="chapter-card" id="chapter-{c["n"]}"{" open" if i == 0 else ""}>'
                  f'<summary><b>{e(c.get("label") or "Chapter " + str(c["n"]))}</b><span>{e(c["title"])}</span><small>{len(c["vocab"])} words · {len(c["questions"])} questions</small></summary>'
                  '<div class="chapter-body">'
                  f'<details class="chapter-recap"><summary>Read the chapter first? Then show a short recap</summary><p>{e(c["recap"])}</p></details>'
                  f'<h4>Words to know</h4><dl class="chapter-vocab word-cards">{words}</dl>'
                  '<h4>Chapter questions</h4><p class="chapter-tip">Answer in full sentences. Restate the question, answer it, and back it up with details from the chapter in your own words. '
                  + ('Your answers save on this device only, and nothing is sent anywhere. Try first, then compare with a strong answer.' if c.get('answers') else '')
                  + f'</p><ol class="chapter-questions">{qs}</ol></div></details>')
    def _jl(i, c):
        lab = c.get('label') or ''
        if '·' in lab:                      # "Part One · pp. 3–23" -> "pp. 3–23"
            return lab.split('·', 1)[1].strip()
        if lab.startswith('Chapter '):
            return 'Ch. ' + lab[8:]
        return lab or f'Ch. {c["n"]}'
    jump_label = 'Jump to'
    jump = ''
    if len(chapters) > 1:                   # one section needs no jump bar
        links = ''.join(f'<a href="#chapter-{c["n"]}" title="{e(c.get("label") or "Chapter " + str(c["n"]))}: {e(c["title"])}">{e(_jl(i, c))}</a>' for i, c in enumerate(chapters))
        jump = f'<div class="chapter-jump" aria-label="Jump to a chapter or section"><span>{jump_label}</span>{links}</div>'
    return (f'<div class="chapter-guide">{jump}{cards}</div>')

def world_feature(b, frm, w):
    """Optional hub feature: a walkable 3D world on its own full-screen page (site/worlds/<name>/), shown as one big picture link."""
    if not w:
        return ''
    e = b.e
    href = b.link(frm, f"worlds/{w['name']}/index.html")
    facts = ''.join(f'<li>{e(x)}</li>' for x in w.get('facts', []))
    return (f'<section id="world" class="hub-world"><a class="hub-world-shot" href="{e(href)}" aria-label="{e(w["cta"])}">'
            f'<img src="{e(b.link(frm, w["image"]))}" alt="{e(w["alt"])}" loading="lazy" width="1280" height="720"></a>'
            f'<div class="hub-world-body"><div class="section-kicker">{e(w["kicker"])}</div><h2>{e(w["heading"])}</h2><p>{e(w["text"])}</p>'
            f'{"<ul>" + facts + "</ul>" if facts else ""}<a class="hub-world-go" href="{e(href)}">{e(w["cta"])} →</a></div></section>')

def world_stop(b, frm, x):
    """Optional lesson link into one stop of a walkable world (lesson key world_stop)."""
    if not x:
        return ''
    e = b.e
    href = b.link(frm, f"worlds/{x['name']}/index.html") + f"?stop={x['stop']}"
    return (f'<a class="world-stop" href="{e(href)}"><span class="world-stop-n" aria-hidden="true">{int(x["n"])}</span>'
            f'<span class="world-stop-body"><b>Walk there in 3D</b><strong>{e(x["title"])}</strong><small>{e(x["text"])}</small></span><span class="world-stop-go" aria-hidden="true">→</span></a>')

def centrepiece(b, frm, c):
    """Optional big, dark hub feature: the unit's flagship interactive, shown before the lesson list."""
    if not c:
        return ''
    e = b.e
    src = b.link(frm, f"interactives/{c['name']}/index.html") + ('?' + '&'.join(q for q in [c.get('query', ''), 'dark=1' if c.get('dark') else ''] if q) if (c.get('query') or c.get('dark')) else '')
    return (f'<section id="centrepiece" class="hub-centrepiece"><div class="section-kicker">{e(c["kicker"])}</div><h2>{e(c["heading"])}</h2><p>{e(c["text"])}</p>'
            f'<div class="flagship-frame" style="--frame-h:{int(c.get("height", 600))}px"><iframe src="{e(src)}" title="{e(c["title"])}" loading="lazy"></iframe></div>'
            f'<a class="hub-centrepiece-open" href="{e(src)}" target="_blank" rel="noopener">Open full-screen ↗</a></section>')

def worked(examples, e, clue=False):
    cards = ''
    for n, ex in enumerate(examples, 1):
        steps = ''.join(f'<li>{e(s)}</li>' for s in ex['steps'])
        cards += (f'<article class="worked-card"><span class="eyebrow">{"Look closer" if clue else "Example"} {n}</span><h3>{e(ex["title"])}</h3>'
                  f'<ol class="worked-steps" data-steps>{steps}</ol><div class="worked-actions">'
                  f'<button class="secondary" type="button" data-next-step>Show next {"clue" if clue else "step"}</button><button class="text-button" type="button" data-all-steps>Show all</button></div></article>')
    return f'<div class="worked-grid">{cards}</div>'

def _gw(g):
    """Answer-box width in ch from the longest accepted answer, so a one-word answer never gets a full-width box."""
    return max(10, min(34, max(len(a) for st in g['steps'] for a in st['answers']) + 7))

def guided(g, e):
    steps = ''
    for n, s in enumerate(g['steps']):
        data = e(json.dumps({'answers': s['answers'], 'hint': s['hint'], 'explain': s['explain']}, ensure_ascii=False))
        steps += (f'<form class="guided-step" data-guided="{data}"><label for="g-{n}"><span>Step {n + 1}</span>{e(s["q"])}</label>'
                  f'<div><input id="g-{n}" class="g-sized" style="--w:{_gw(g)}ch" type="text" autocomplete="off" required>'
                  '<button class="primary">Check this step</button><button type="button" class="text-button" data-guided-hint>Hint</button></div>'
                  '<p class="guided-feedback" role="status" aria-live="polite"></p></form>')
    return steps

def build_lesson(b, subj, unit, i, l):
    e, link = b.e, b.link
    frm = l['path']
    L = lambda p: link(frm, p)
    crumbs = [(subj['title'], subj['path']), (unit['title'], unit['path']), (l['title'], l['path'])]
    humanities = subj['id'] in ('social', 'la')
    ideas = ''.join(f'<article class="idea"{extras.say_attr(x)}><span>{n + 1:02d}</span><div><h3>{e(x["title"])}</h3><p>{e(x["body"])}</p>' + b.inline_links(frm, l.get('activities', []), n + 1)
                    + (f'<div class="idea-visual">{x.get("visual") or viz.render(x.get("viz"))}</div>' if (x.get('visual') or x.get('viz')) else '') + '</div></article>'
                    for n, x in enumerate(l['learn']))
    aside = (f'<figure class="bp-scene"><img src="{L(l["card"])}" alt="" loading="lazy" width="760" height="340"></figure>' if l.get('card') else '')
    blocks = [('story', 'story', extras.story(l, L)), ('learn', 'learn', f'<section id="learn" class="topic-section"><div class="section-kicker">Learn it</div><h2>{e(l["learn_heading"])}</h2>' + ('' if l.get('story') else extras.true_story(l)) + f'<div class="idea-list">{ideas}</div>' + extras.wow_facts(l)
             + extras.photos(l) + extras.vocab_list(l.get('vocab')) + extras.wow(l) + extras.dig_deeper(l)
             + (f'<h3 class="chapter-guide-heading">Chapter by chapter</h3>{chapter_guide(b, frm, l["chapters"], unit["id"])}' if l.get('chapters') else '') + '</section>')]
    # Backbone (scripts/backbone.py): every block says which step it belongs to; assemble() orders them the same way on every page.
    if l.get('video'):
        blocks.append(('video', 'video', b.video_section(l['video'])))
    blocks.append(('check', 'check', extras.quick_check(l)))
    blocks.append(('stories', 'stories', extras.stories(l)))
    blocks.append(('meet', 'meet', extras.meet(l, L)))
    blocks.append(('ad_early', '', b.ad(frm, 'early')))
    if l.get('geo'):
        x = l['geo']
        blocks.append(('geo', 'explore', f'<section id="explore" class="topic-section"><div class="section-kicker">Explore the map</div><h2>{e(x["heading"])}</h2><p>{e(x["text"])}</p>{explore_block(b, frm, x)}</section>'))
    if l.get('explore'):
        x = l['explore']
        blocks.append(('explore', '' if l.get('geo') else 'explore', f'<section id="{'explore2' if l.get('geo') else 'explore'}" class="topic-section"><div class="section-kicker">Explore</div><h2>{e(x["heading"])}</h2><p>{e(x["text"])}</p>{explore_block(b, frm, x)}{world_stop(b, frm, l.get('world_stop'))}</section>'))
    if l.get('examples'):
        head, kick, tip = (('Look closer', 'Think like a detective', 'Reveal one clue at a time. Guess what comes next before you tap.') if humanities
                           else ('Worked examples', 'See the thinking', 'Try to predict each step before you reveal it.'))
        blocks.append(('examples', 'examples', f'<section id="examples" class="topic-section example-section"><div class="section-kicker">{kick}</div><h2>{head}</h2>'
                     f'<p>{tip}</p>{worked(l["examples"], e, humanities)}</section>'))
    if l.get('misconception'):
        m = l['misconception']
        blocks.append(('misconception', '', f'<aside class="misconception"><div class="section-kicker">Spot the mistake</div><h2>{e(m["claim"])}</h2><details><summary>Why doesn’t that work?</summary><p>{e(m["why"])}</p></details></aside>'))
    if l.get('guided'):
        g = l['guided']
        blocks.append(('guided', 'guided', f'<section id="guided" class="guided-section"><div class="section-kicker">Try together</div><h2>Guided practice</h2>'
                     f'<p class="guided-problem">{e(g["problem"])}</p>{guided(g, e)}</section>'))
    blocks.append(('ad_break', '', b.ad(frm, 'reading-break')))
    if l.get('practice'):
        blocks.append(('practice', 'practice', b.quiz_section(l['practice'], 'practice', 'Your turn', 'Practice', 'Choose an answer. If you miss one, the feedback explains the thinking.')))
    blocks.append(('adaptive', 'adaptive', adaptive.section(b.e, unit['id'], l['path'])))
    if l.get('connections'):
        c = l['connections']
        blocks.append(('connections', 'connections', f'<section id="connections" class="topic-section"><div class="section-kicker">Connections</div><h2>In the real world</h2>'
                     f'<div class="context-callout"><strong>Where you see it</strong><p>{e(c["real_world"])}</p></div>'
                     + (f'<div class="context-callout think-callout"><strong>Think about it</strong><p>{e(c["think"])}</p></div>' if c.get('think') else '') + '</section>'))
    if l.get('write_prompt'):
        wp = l['write_prompt']
        wid = f'{unit["id"]}-{l["slug"]}-write'
        blocks.append(('write', 'write', f'<section id="write" class="topic-section"><div class="section-kicker">In your own words</div><h2>{e(wp["q"])}</h2>'
                     f'<div class="write-q"><textarea id="{wid}" class="write-box" data-save="answer:{wid}" rows="4" placeholder="Type your answer in full sentences…" aria-label="{e(wp["q"])}"></textarea>'
                     '<span class="write-saved" aria-live="polite"></span>'
                     f'<details class="strong-answer"><summary>Compare with a strong answer</summary><p><b>A strong answer mentions:</b> {e(wp["strong"])}</p></details></div></section>'))
    blocks.append(('challenge', 'challenge', extras.challenge(l)))
    blocks.append(('missions', 'missions', extras.missions(l)))
    blocks.append(('research', '', research.bar(b, frm, unit['id'], research.lkey(l))))
    if l.get('activities'):
        blocks.append(('activities', 'activities', b.activities_section(frm, l['activities'])))
    blocks.append(('grownups', '', extras.grownups(l) + extras.lexicon(unit)))
    # The big picture shows "Your path" from the sections that exist, so assemble once without it, then again with it.
    _, secs = backbone.assemble(blocks + ([('big_picture', 'big-picture', '<i></i>')] if l.get('big_picture') else []), humanities)
    blocks.append(('big_picture', 'big-picture', extras.big_picture(l, secs, aside=aside)))
    page_html, secs = backbone.assemble(blocks, humanities)
    prev_l = unit['lessons'][i - 1] if i > 0 else None
    next_l = unit['lessons'][i + 1] if i + 1 < len(unit['lessons']) else None
    pager = '<nav class="lesson-pager" aria-label="Previous and next lesson">'
    pager += (f'<a class="pager-prev" href="{L(prev_l["path"])}"><small>← Previous lesson</small><strong>{e(prev_l["title"])}</strong></a>' if prev_l
              else f'<a class="pager-prev" href="{L(unit["path"])}"><small>← Back to</small><strong>Unit overview</strong></a>')
    pager += (f'<a class="pager-next" href="{L(next_l["path"])}"><small>Next lesson →</small><strong>{e(next_l["title"])}</strong></a>' if next_l
              else f'<a class="pager-next" href="{L(unit["path"])}#review"><small>Finished? →</small><strong>Unit review</strong></a>')
    pager += '</nav>'
    theme = l.get('theme')  # optional per-lesson theme, e.g. "nwmp": adds a class so CSS can be scoped to those pages only
    unit_h = dict(unit, art=l['hero_art'] if l.get('hero_art') else unit.get('art'), accent=l.get('accent', unit.get('accent', '#2563c5'))) if (l.get('hero_art') or l.get('accent')) else unit
    body = (f'<div class="unit-system unit-lesson{" theme-" + theme if theme else ""}" style="--unit-accent:{unit_h.get('accent', '#2563c5')}"><div class="reference-unit">{b.unit_rail(frm, subj, unit["id"])}<div class="reference-unit-main">'
            f'{b.lesson_picker(frm, unit, l["path"])}{b.hero(frm, l["title"], l["intro"], crumbs, dict(unit, art=l["story"]["panels"][l["story"].get("hero", 0)]["img"]) if (l.get("story") or {}).get("panels") and not l["story"].get("no_hero") else unit_h)}{b.ad(frm, "under-hero")}'
            f'<div class="reference-columns"><div class="reference-content">{b.section_nav(secs)}{page_html}{b.lesson_steps(frm, unit, i)}{pager}</div>'
            f'{b.companion(frm, secs, [("Unit overview", unit["path"]), ("Learning goals", unit["path"] + "#goals"), ("Unit review", unit["path"] + "#review")])}'
            '</div></div></div></div>')
    b.page(frm, l.get('seo_title', l['title']), l['description'], body, active=subj['id'], crumbs=crumbs, kind='LearningResource', teaches=l['teaches'],
           publish=unit.get('publish', True), scripts=adaptive.SCRIPTS if adaptive.has(l['path']) else (), styles=adaptive.STYLES if adaptive.has(l['path']) else ())

def build_hub(b, subj, unit):
    e, link = b.e, b.link
    frm = unit['path']
    L = lambda p: link(frm, p)
    crumbs = [(subj['title'], subj['path']), (unit['title'], unit['path'])]
    secs = [('lessons', 'Lessons')] + ([('world', unit['world']['nav'])] if unit.get('world') else []) + ([('stories', 'True stories')] if extras.story_strip(unit, L) else []) + ([('files', 'Civilization files')] if unit.get('files') else []) + [('goals', 'Learning goals')]
    if unit.get('centrepiece'): secs.append(('centrepiece', unit['centrepiece']['nav'] if unit.get('hub_explore') else 'Try it'))
    if unit.get('hub_explore'): secs.append(('explore', 'Try it'))
    if extras.word_wall(unit, L): secs.append(('words', 'Word wall'))
    if unit.get('hub_video'): secs.append(('video', 'Video'))
    secs += [('review', 'Mixed review')]
    if unit.get('challenge'): secs.append(('challenge', 'Challenge'))
    if extras.mission_board(unit, L): secs.append(('missions', 'Missions'))
    if unit.get('activities'): secs.append(('activities', 'Activities & extra help'))
    secs.append(('helping', 'For grown-ups'))
    if all(l.get('card') for l in unit['lessons']):
        # optional visual lesson cards: each lesson gives a picture ('card') drawn in code
        cards = ''.join(f'<a class="lesson-card" href="{L(l["path"])}"><span class="lesson-card-art"><img src="{L(l["card"])}" alt="" loading="lazy" width="760" height="340"></span>'
                        f'<span class="lesson-card-body"><b>{"Meet" if l.get("person") else f"Lesson {n}"}</b><strong>{e(l["title"])}</strong><small>{e(l["intro"])}</small></span></a>'
                        for n, l in enumerate(unit['lessons'], 1))
        lesson_list = f'<div class="lesson-card-grid">{cards}</div>'
    else:
        rows = ''.join(f'<a href="{L(l["path"])}"><b>{n:02d}</b><span><strong>{e(l["title"])}</strong><small>{e(l["intro"])}</small></span>{b.icon("arrow")}</a>'
                       for n, l in enumerate(unit['lessons'], 1))
        lesson_list = f'<div class="linear-lesson-list">{rows}</div>'
    if unit.get('lesson_groups') and all(l.get('card') for l in unit['lessons']):
        # optional: the same picture cards, grouped by theme with a heading for each group
        num = {l['path']: n for n, l in enumerate(unit['lessons'], 1)}
        by = {l['slug']: l for l in unit['lessons']}
        card = lambda l: (f'<a class="lesson-card" href="{L(l["path"])}"><span class="lesson-card-art"><img src="{L(l["card"])}" alt="" loading="lazy" width="480" height="270"></span>'
                          f'<span class="lesson-card-body"><b>{"Meet" if l.get("person") else "Lesson " + str(num[l["path"]])}</b><strong>{e(l["title"])}</strong><small>{e(l["intro"])}</small></span></a>')
        lesson_list = ''.join(f'<div class="lesson-group"><h3>{e(g["title"])}</h3><p>{e(g["text"])}</p>'
                              f'<div class="lesson-card-grid">{"".join(card(by[x]) for x in g["lessons"])}</div></div>' for g in unit['lesson_groups'])
    notes = ''
    if unit.get('class_notes'):
        notes = '<nav class="class-notes" aria-label="Class notes"><strong>Class notes</strong>' + ''.join(
            f'<a href="{L(n["url"])}" target="_blank" rel="noopener">{e(n["title"])} <span aria-hidden="true">↗</span></a>' for n in unit['class_notes']) + '</nav>'
    parts = [extras.unit_big_picture(unit, L, journey=False), f'<section id="lessons" class="topic-section" data-progress-list><div class="section-kicker">Start where you need help</div><h2>Lessons</h2>{lesson_list}</section>', world_feature(b, frm, unit.get('world')), extras.story_strip(unit, L),
             extras.civ_files(unit, L),
             extras.goals_box(unit['goals'], unit.get('curriculum_note', '')) + notes,
             centrepiece(b, frm, unit.get('centrepiece')),
             extras.word_wall(unit, L)]
    if unit.get('hub_explore'):
        x = unit['hub_explore']
        parts.append(f'<section id="explore" class="topic-section"><div class="section-kicker">Try it</div><h2>{e(x["heading"])}</h2><p>{e(x["text"])}</p>{explore_block(b, frm, x)}</section>')
    if unit.get('hub_video'):
        parts.append(b.video_section(unit['hub_video']))
    parts.append(b.ad(frm, 'early'))
    parts.append(extras.lexicon(unit))
    parts.append(b.quiz_section(unit['hub_review'], 'review', 'Mixed review', 'Put the ideas together', 'These questions mix ideas from every lesson in the unit.'))
    if unit.get('challenge'):
        ch = unit['challenge']
        parts.append(f'<section id="challenge" class="topic-section challenge-section"><div class="section-kicker">Unit challenge</div><h2>{e(ch["title"])}</h2><p>{e(ch["text"])}</p>'
                     f'<ol class="challenge-steps">{"".join(f"<li>{e(s)}</li>" for s in ch["steps"])}</ol></section>')
    parts.append(extras.mission_board(unit, L))
    parts.append(b.ad(frm, 'reading-break'))
    parts.append(research.bar(b, frm, unit['id']))
    if unit.get('activities'):
        parts.append(b.activities_section(frm, unit['activities']))
    parts.append(f'<section id="helping" class="topic-section helping-section helping-slim"><div class="helping-head"><span class="section-kicker">For parents and teachers</span><h2>Helping with this unit?</h2></div><div class="helping-cols">'
                 f'<div><h3><span aria-hidden="true">\U0001F3E0</span> At home</h3><p>{e(unit["helping"]["parents"])}</p></div><div><h3><span aria-hidden="true">\U0001F3EB</span> In class</h3><p>{e(unit["helping"]["teachers"])}</p></div></div></section>')
    body = (f'<div class="unit-system unit-hub" style="--unit-accent:{unit.get('accent', '#2563c5')}"><div class="reference-unit">{b.unit_rail(frm, subj, unit["id"])}<div class="reference-unit-main">'
            f'{b.lesson_picker(frm, unit, unit["path"])}{b.hero(frm, unit["title"], unit["intro"], crumbs, unit, b.hub_actions(frm, unit))}{b.ad(frm, "under-hero")}'
            f'<div class="reference-columns"><div class="reference-content">{b.section_nav(secs)}{backbone.sync_kickers("".join(parts), secs)}</div>'
            f'{b.companion(frm, secs, [(f'{subj["title"]} home', subj["path"]), ("Lessons", "#lessons"), ("Mixed review", "#review")])}'
            '</div></div></div></div>')
    b.page(frm, unit.get('seo_title', unit['title']), unit['description'], body, active=subj['id'], crumbs=crumbs, kind='CollectionPage', publish=unit.get('publish', True))
