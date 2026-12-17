"""Shared lesson and hub extras from EXCELLENCE.md. Every key is optional:
a page renders the same as before until its unit JSON adds the key.

Lesson keys: quick_check[], challenge{title,text,steps?}, grownups, vocab [term, meaning, say?]
Video keys:  watch_for[], after{q, choices[], answer, explain, feedback[]?}
Unit keys:   pronounce{word: say}  (plus every vocab 'say' in the unit) -> read-aloud lexicon
Hubs:        word_wall(unit) gathers every lesson's vocab automatically.
"""
import re
import json, html

e = lambda s: html.escape(str(s), quote=True)

def pill(term, meaning, say=None, src=None):
    """One word pill. The meaning lives in data-def; grade5.js shows it in the shared panel when the pill is tapped."""
    sa = f' data-say="{e(say)}"' if say else ''
    fr = f' data-from="{e(src[0])}" data-from-href="{e(src[1])}"' if src else ''
    return f'<li><button type="button" class="word-pill" aria-expanded="false" data-term="{e(term)}" data-def="{e(meaning)}"{sa}{fr}>{e(term)}</button></li>'

def pills(items, nojs):
    return ('<div class="pill-box" data-pills><ul class="word-pills">' + ''.join(items) + '</ul>'
            '<div class="word-panel" role="region" aria-label="Word meaning" aria-live="polite" hidden></div>'
            f'<noscript><dl class="word-nojs">{nojs}</dl></noscript></div>')

def vocab_list(vocab):
    """Lesson vocab as word pills: tap a word to open its meaning (enhanced by grade5.js)."""
    if not vocab:
        return ''
    items = [pill(v[0], v[1], v[2] if len(v) > 2 else None) for v in vocab]
    nojs = ''.join(f'<dt>{e(v[0])}</dt><dd>{e(v[1])}</dd>' for v in vocab)
    return f'<div class="vocab"><h3>Words worth knowing</h3><p class="vocab-tip">Tap a word to see what it means.</p>{pills(items, nojs)}</div>'

def goals_box(goals, note='', n_label='I can…'):
    """Learning goals, tucked into a small dropdown: important, but not worth the space on every visit."""
    lis = ''.join(f'<li>{e(g)}</li>' for g in goals)
    cn = f'<p class="curriculum-note">{e(note)}</p>' if note else ''
    return (f'<details id="goals" class="hub-goals"><summary><span>Learning goals</span><small>{len(goals)} things you will be able to do</small></summary>'
            f'<ul class="goal-list">{lis}</ul>{cn}</details>')

def lexicon(unit):
    """Pronunciation help for the read-aloud voice, from unit 'pronounce' and every vocab 'say'."""
    lex = dict(unit.get('pronounce', {}))
    for l in unit.get('lessons', []):
        for v in l.get('vocab', []):
            if len(v) > 2 and v[2]:
                lex.setdefault(v[0], v[2])
    if not lex:
        return ''
    return f'<script type="application/json" id="g5-lexicon">{json.dumps(lex, ensure_ascii=False).replace("</", "<\\/")}</script>'

def quiz_card(questions):
    data = json.dumps(questions, ensure_ascii=False).replace('</', '<\\/')
    return ('<div class="quiz-card"><div class="quiz-top"><span class="quiz-count"></span><span class="quiz-score" aria-live="polite"></span></div>'
            '<h3 class="quiz-question"></h3><div class="quiz-choices" role="group"></div>'
            '<div class="quiz-feedback" role="status" aria-live="polite"></div>'
            '<div class="quiz-actions"><button class="primary quiz-next" type="button" hidden>Next question →</button><button class="text-button quiz-restart" type="button" hidden>Start again</button></div></div>'
            f'<script type="application/json" class="quiz-data">{data}</script>'
            '<noscript><ol class="quiz-static">' + ''.join(f'<li>{e(q["q"])} <em>Answer: {e(q["choices"][q["answer"]])}.</em> {e(q["explain"])}</li>' for q in questions) + '</ol></noscript>')

def quick_check(l):
    qs = l.get('quick_check')
    if not qs:
        return ''
    return ('<section id="check" class="topic-section quiz-section quick-check" data-quiz data-quiz-kind="check"><div class="section-kicker">Quick check</div>'
            '<h2>Did it click?</h2><p>Two or three quick questions before you move on. Every answer explains itself.</p>' + quiz_card(qs) + '</section>')

def video_extras(v):
    out = ''
    if v.get('watch_for'):
        items = ''.join(f'<li><label><input type="checkbox"> <span>{e(w)}</span></label></li>' for w in v['watch_for'])
        out += f'<div class="watch-for"><strong>Your jobs while you watch</strong><ul>{items}</ul></div>'
    return out

def video_after(v):
    a = v.get('after')
    if not a:
        return ''
    return ('<div class="video-after" data-quiz data-quiz-kind="video"><div class="section-kicker">After the video</div>' + quiz_card([a]) + '</div>')

def challenge(l):
    c = l.get('challenge')
    if not c:
        return ''
    steps = ''.join(f'<li>{e(s)}</li>' for s in c.get('steps', []))
    if c.get('map') == 'ship-route':
        import region_visuals
        return (f'<section id="challenge" class="topic-section go-further has-map"><div class="section-kicker">Go further</div><h2>{e(c["title"])}</h2><p>{e(c["text"])}</p>'
                f'<div class="go-map"><ol class="challenge-steps">{steps}</ol>{region_visuals.ship_route()}</div></section>')
    return (f'<section id="challenge" class="topic-section go-further"><div class="section-kicker">Go further</div><h2>{e(c["title"])}</h2><p>{e(c["text"])}</p>'
            + (f'<ol class="challenge-steps">{steps}</ol>' if steps else '') + '</section>')

def grownups(l):
    g = l.get('grownups')
    if not g:
        return ''
    return f'<details class="grownups"><summary>For grown-ups: how to help with this lesson</summary><p>{e(g)}</p></details>'

def lesson_sections(l):
    """Extra entries for the section nav, in page order, to splice in after the base ones."""
    return {'check': 'Quick check' if l.get('quick_check') else None,
            'challenge': 'Go further' if l.get('challenge') else None}

def word_wall(unit, link_to):
    """Every vocab term in the unit as word pills, each knowing the lesson it comes from. link_to(path) -> relative href."""
    seen, items, nojs = set(), [], []
    for l in unit.get('lessons', []):
        for v in l.get('vocab', []):
            key = v[0].strip().lower()
            if key in seen:
                continue
            seen.add(key)
            items.append((key, pill(v[0], v[1], v[2] if len(v) > 2 else None, (l.get('nav_title', l['title']), link_to(l['path']))),
                          f'<dt>{e(v[0])}</dt><dd>{e(v[1])}</dd>'))
    if len(items) < 4:
        return ''
    items.sort()
    return ('<section id="words" class="topic-section word-wall" data-word-wall><div class="section-kicker">Word wall</div>'
            f'<h2>{len(items)} words to know</h2><p>Tap a word to see what it means and hear it.</p>'
            '<div class="word-wall-tools"><label class="word-filter"><input type="search" placeholder="Find a word…" aria-label="Find a word" data-word-filter></label></div>'
            + pills([i[1] for i in items], ''.join(i[2] for i in items)) + '<p class="muted word-empty" hidden>No word matches. Try fewer letters.</p></section>')

def say_attr(x):
    """Learn It idea: optional 'say' (what the read-aloud voice reads) and 'audio' (a recorded MP3)."""
    out = f' data-say="{e(x["say"])}"' if x.get('say') else ''
    return out + (f' data-audio="{e(x["audio"])}"' if x.get('audio') else '')

def meet(l, L=None):
    """Meet real people (EXCELLENCE.md 'Meet the people'). l['meet'] = list of
    {name, role, where, when, accent?, portrait? (inline SVG or path), intro, mindset, world[str], qa[{q, a}], source}.
    Always shown as an imagined conversation built from evidence, never as real quotes."""
    people = l.get('meet')
    if not people:
        return ''
    cards = ''
    picks = ''
    for i, p in enumerate(people):
        qa = p.get('qa', [])
        data = e(json.dumps(qa, ensure_ascii=False))
        ph = p.get('photo')  # {src, alt, credit, href?}
        if ph and L and not ph['src'].startswith(('http://', 'https://')):
            ph = dict(ph, src=L(ph['src']))  # site-local image: make it relative to this page: a real photograph; shown large, credited in the card footer
        port = (f'<img src="{e(ph["src"])}" alt="" loading="lazy" referrerpolicy="no-referrer"{' class="meet-tone"' if ph.get("tone") else (' class="meet-place"' if ph.get("place") else '')} {f' style="position:absolute;max-width:none;object-fit:cover;left:{ph["box"][0]}%;top:{ph["box"][1]}%;width:{ph["box"][2]}%;height:{ph["box"][3]}%"' if ph.get("box") else (f' style="object-position:{e(ph["pos"])}"' if ph.get("pos") else '')} onerror="g5ImgFail(this)" data-i="{e(p["name"][:1])}">' if ph
                else p.get('portrait') or f'<span class="meet-initial">{e(p["name"][:1])}</span>')
        first = e(p["name"].split(" (")[0])
        scene = f'<div class="meet-sys">{e(p["scene"])}</div>' if p.get('scene') else ''
        credit = (f' Image: <a href="{e(ph["href"])}" target="_blank" rel="noopener">{e(ph["credit"])}</a>.' if ph.get('href') else f' Image: {e(ph["credit"])}.') if ph else ''
        world = ''.join(f'<li>{e(w)}</li>' for w in p.get('world', []))
        fallback = ''.join(f'<p><b>{e(x["q"])}</b> {e(x["a"])}</p>' for x in qa)
        zoom = (f' role="button" tabindex="0" aria-label="Enlarge the picture of {e(p["name"])}" data-big="{e(ph["src"])}" data-cap="{e(ph.get("alt", p["name"]))}. Image: {e(ph.get("credit", ""))}"' if ph else ' aria-hidden="true"')
        picks += (f'<button type="button" class="meet-pick" data-pick="{i}" aria-pressed="{"true" if i == 0 else "false"}"><span class="meet-pick-av">{port}</span>'
                  f'<span class="meet-pick-t"><b>{first}</b><small>{e(p["role"].split(" (")[0])}</small></span></button>')
        cards += (f'<article class="meet-card mp{" has-photo" if ph else ""}" data-meet="{data}" data-meet-id="{e(l.get("slug", "x"))}-{i}" style="--meet-accent:{e(p.get("accent", "#2563c5"))}"{(" data-voice=" + chr(34) + e(json.dumps(p["voice"])) + chr(34)) if p.get("voice") else ""}>'
                  '<div class="meet-pcell"><div class="meet-phone"><span class="meet-notch" aria-hidden="true"></span><div class="meet-screen">'
                  '<div class="meet-status" aria-hidden="true"><span>9:41</span><span>5G ▮▮▮</span></div>'
                  f'<header><div class="meet-portrait"{zoom}>{port}</div><h3>{e(p["name"])}</h3>'
                  f'<p class="meet-role">{e(p["role"])}</p><p class="meet-where">{e(p.get("where", ""))}{" · " if p.get("where") and p.get("when") else ""}{e(p.get("when", ""))}</p></header>'
                  f'<div class="meet-chat" role="log" aria-live="polite">{scene}<div class="meet-row is-them"><span class="meet-avatar">{port}</span><div class="meet-bubble is-them"><b>{first}</b><p>{e(p["intro"])}</p></div></div></div>'
                  '<div class="meet-asks" role="group" aria-label="Questions you can ask"></div>'
                  f'<details class="meet-note"><summary>ⓘ Imagined chat · details</summary><p>An imagined conversation, built from what historians and sources tell us.{(" Source: " + e(p["source"])) if p.get("source") else ""}{credit}</p></details>'
                  '<span class="meet-home" aria-hidden="true"></span></div></div></div>'
                  '<div class="meet-side">'
                  f'<p class="meet-side-kicker">Meet {first}</p>'
                  + (f'<div class="meet-why"><strong>{e(p["why"].get("title") or "Why " + p["name"].split(" (")[0] + " matters here")}</strong><p>{e(p["why"]["text"])}</p></div>' if p.get('why') else '')
                  + (f'<div class="meet-mindset"><strong>How they saw the world</strong><p>{e(p["mindset"])}</p></div>' if p.get('mindset') else '')
                  + (f'<ul class="meet-world">{world}</ul>' if world else '')
                  + f'<p class="meet-tip"><strong>Try it</strong> Tap a question on the phone and read the answer. Ask every question, then write one of your own.</p>'
                  f'<noscript>{fallback}</noscript></div></article>')
    return ('<section id="meet" class="topic-section meet-section"><div class="section-kicker">Meet the people</div>'
            '<h2>Talk to someone who was there</h2>'
            '<p>Tap a question and listen to the answer. Notice how they think, what they care about, and what their day is like.</p>'
            + (f'<div class="meet-grid is-picker"><div class="meet-picker" role="group" aria-label="Who do you want to talk to?"><p class="meet-picker-title">Who do you want to talk to?</p>{picks}</div><div class="meet-stage">{cards}</div></div></section>' if len(people) > 1
               else f'<div class="meet-grid{" is-many" if len(people) > 1 else ""}">{cards}</div></section>'))


# ---- Lesson design: big picture, path, extension (EXCELLENCE.md 1a) -------------------------------------------------

def big_picture(l, secs=(), aside=''):
    """Lesson opener. l['big_picture'] = {hook, question, outcome, know[], fits}. All keys optional.
    secs = [(id, label)] of the page's sections, shown as 'Your path' so the progression is visible."""
    b = l.get('big_picture')
    if not b:
        return ''
    out = '<section id="big-picture" class="big-picture' + (' has-aside' if aside else '') + '" aria-label="The big picture">'
    if aside and 'snapshot-map' in aside:
        out += '<div class="bp-top"><div class="section-kicker">The big picture</div>' + (f'<p class="bp-hook">{e(b["hook"])}</p>' if b.get('hook') else '') + '</div><div class="bp-main">'
    else:
        out += '<div class="bp-main"><div class="section-kicker">The big picture</div>'
        if b.get('hook'):
            out += f'<p class="bp-hook">{e(b["hook"])}</p>'
    if b.get('question'):
        out += f'<p class="bp-question"><span>Today\'s question</span><strong>{e(b["question"])}</strong></p>'
    rows = ''
    if b.get('outcome'):
        rows += f'<div><dt>By the end you can</dt><dd>{e(b["outcome"])}</dd></div>'
    if b.get('know'):
        rows += '<div><dt>Good to know first</dt><dd><ul>' + ''.join(f'<li>{e(k)}</li>' for k in b['know']) + '</ul></dd></div>'
    if b.get('fits'):
        rows += f'<div><dt>Where it fits</dt><dd>{e(b["fits"])}</dd></div>'
    if rows:
        out += f'<dl class="bp-rows">{rows}</dl>'
    out += '</div>'
    if aside:
        out += f'<div class="bp-aside">{aside}</div>'
    return out + '</section>'

def dig_deeper(l):
    """Optional 'If you're curious' extensions at the end of Learn It. l['dig_deeper'] = [{title, text, href?, link_text?}]."""
    items = l.get('dig_deeper')
    if not items:
        return ''
    cards = ''
    for d in items:
        a = f' <a href="{e(d["href"])}" target="_blank" rel="noopener">{e(d.get("link_text", "Take a look"))} ↗</a>' if d.get('href') else ''
        if d.get('links'):  # several links on one card: [[text, url], ...]; local PDFs and images are flagged on preview builds
            a = ' ' + ' · '.join(f'<a href="{e(u)}" target="_blank" rel="noopener"{" data-preview-only=\"1\"" if u.startswith("/ewExternalFiles") else ""}>{e(t)} ↗</a>' for t, u in d['links'])
        cards += f'<details class="dig-card"><summary>{e(d["title"])}</summary><p>{e(d["text"])}{a}</p></details>'
    return f'<div class="dig-deeper"><h3>If you\'re curious</h3><p class="dig-tip">Optional. Open one if you want to go further.</p>{cards}</div>'

def unit_big_picture(unit, link_to, journey=True):
    """Hub opener. unit['big_picture'] = {hook, question}; the 'Your journey' list is built from the lessons in order,
    using each lesson's 'builds' line (falling back to tagline, then intro)."""
    b = unit.get('big_picture')
    if not b:
        return ''
    out = '<section id="big-picture" class="big-picture unit-bp" aria-label="The big picture"><div class="section-kicker">The big picture</div>'
    if b.get('hook'):
        out += f'<p class="bp-hook">{e(b["hook"])}</p>'
    if b.get('question'):
        out += f'<p class="bp-question"><span>The big question</span><strong>{e(b["question"])}</strong></p>'
    steps = ''
    for n, l in enumerate(unit.get('lessons', []) if journey else [], 1):
        text = l.get('builds') or l.get('tagline') or l.get('intro', '')
        steps += (f'<li><a href="{e(link_to(l["path"]))}"><b>{n}</b><span><strong>{e(l.get("nav_title", l["title"]))}</strong>'
                  f'<small>{e(text)}</small></span></a></li>')
    if steps:
        out += f'<h3 class="bp-journey-h">Your journey</h3><ol class="bp-journey">{steps}</ol>'
    return out + '</section>'


def stories(l):
    """True stories for the lesson. l['stories'] = {heading?, lead?, items:[{big, big_label, kicker, title, text, ask?, source?:{name,url}}]}.
    Open, unboxed editorial rows: a big number or fact on one side, the story on the other. Every fact must have a source."""
    st = l.get('stories')
    if not st:
        return ''
    rows = ''
    for n, it in enumerate(st['items'], 1):
        src = it.get('source')
        cite = (f'<p class="story-source">Source: <a href="{e(src["url"])}" target="_blank" rel="noopener">{e(src["name"])} ↗</a></p>' if src else '')
        ask = f'<p class="story-ask"><b>Think about it:</b> {e(it["ask"])}</p>' if it.get('ask') else ''
        rows += (f'<article class="story-item"><div class="story-fact" aria-hidden="false"><strong>{e(it["big"])}</strong><span>{e(it["big_label"])}</span></div>'
                 f'<div class="story-body"><p class="story-kicker">{e(it["kicker"])}</p><h3>{e(it["title"])}</h3><p>{e(it["text"])}</p>{ask}{cite}</div></article>')
    return ('<section id="stories" class="topic-section stories-section"><div class="section-kicker">True stories</div>'
            f'<h2>{e(st.get("heading", "Stories you will want to tell someone"))}</h2>'
            + (f'<p>{e(st["lead"])}</p>' if st.get('lead') else '') + f'<div class="story-list">{rows}</div></section>')

# ---- Story-first lessons (hiStories of Canada) ------------------------------------------------------------------------

def true_story(l):
    """A true story told in beats, at the top of Learn It. l['true_story'] = {title, dek?, beats[{when, title, text, where?}],
    whatif?{title?, text}, sources?[str]}. Beats are read aloud with the rest of Learn It. Opt-in."""
    s = l.get('true_story')
    if not s:
        return ''
    beats = ''
    for b in s['beats']:
        beats += (f'<li class="idea beat"><div class="beat-when"><b>{e(b["when"])}</b>' + (f'<small>{e(b["where"])}</small>' if b.get('where') else '') + '</div>'
                  f'<div class="beat-body"><h3>{e(b["title"])}</h3><p>{e(b["text"])}</p></div></li>')
    wi = s.get('whatif')
    out = ('<div class="story" id="true-story"><div class="story-head"><div class="section-kicker">The true story</div>'
           f'<h3 class="story-title">{e(s["title"])}</h3>' + (f'<p class="story-dek">{e(s["dek"])}</p>' if s.get('dek') else '') + '</div>')
    ph = s.get('photo')
    fig = ''
    if ph:
        cr = f'<small>Photo: {e(ph["credit"])}' + (f' · <a href="{e(ph["href"])}" rel="noopener">{e(ph["license"])}</a>' if ph.get('href') else f' · {e(ph["license"])}') + '</small>'
        fig = (f'<figure class="story-photo{" story-photo-portrait" if ph.get("portrait") else ""}"><img src="{e(ph["src"])}" alt="{e(ph["alt"])}" loading="lazy" decoding="async">'
               f'<figcaption>{e(ph["caption"])} {cr}</figcaption></figure>')
    # With a photo, the timeline and the picture sit side by side (photo beside the beats, stacking on narrow screens)
    out += (f'<div class="story-main{" has-photo" if fig else ""}"><ol class="story-beats">{beats}</ol>{fig}</div>')
    if wi:
        out += f'<aside class="story-whatif"><strong>{e(wi.get("title", "What if it had gone the other way?"))}</strong><p>{e(wi["text"])}</p></aside>'
    if s.get('sources'):
        out += '<p class="story-src">Sources: ' + '; '.join(e(x) for x in s['sources']) + '</p>'
    return out + '</div>'

def wow_facts(l):
    """'Wait, really?' strip of 3-4 true, surprising facts, each a big number or word plus one line. l['wow_facts'] = {title?, items[[big, text]]}."""
    w = l.get('wow_facts')
    if not w:
        return ''
    items = ''.join(f'<li><strong>{e(b)}</strong><span>{e(t)}</span></li>' for b, t in w['items'])
    long = any(max(len(x) for x in str(b).split() or ['']) >= 10 for b, _ in w['items'])  # one long word: every big word in the strip shrinks together so they stay matched
    return f'<section class="wow" aria-label="{e(w.get("title", "Wait, really?"))}"><h3>{e(w.get("title", "Wait, really?"))}</h3><ul{" class=\"has-long\"" if long else ""}>{items}</ul></section>'
def story(l, link_to):
    """Story-first opener (Daniel, Dec 2026): a short, true, illustrated story that hooks the lesson.
    l['story'] = {kicker?, title, label?, panels[{img, alt, title, text, say?}], wonder?{title,text}, source?}.
    img is a path relative to the site root. Panels slide sideways (scroll-snap, works without JS); grade5.js adds buttons and dots."""
    st = l.get('story')
    if not st or 'panels' not in st:
        return ''
    n = len(st['panels'])
    panels = ''
    for i, p in enumerate(st['panels'], 1):
        say = f' data-say="{e(p["say"])}"' if p.get('say') else ''
        panels += (f'<article class="story-panel" id="story-{i}" aria-label="Part {i} of {n}"{say}><figure><img src="{e(link_to(p["img"]))}" alt="{e(p.get("alt", ""))}" loading="lazy" width="800" height="450"></figure>'
                   f'<div class="story-text"><span class="story-step">Part {i} of {n}</span><h3>{e(p["title"])}</h3><p>{e(p["text"])}</p></div></article>')
    if st.get('wonder'):
        panels += (f'<article class="story-panel story-wonder" id="story-{n + 1}" aria-label="Your turn"><div class="story-text"><span class="story-step">Your turn</span>'
                   f'<h3>{e(st["wonder"]["title"])}</h3><p>{e(st["wonder"]["text"])}</p></div></article>')
        n += 1
    src = f'<p class="story-source"><b>Where this comes from:</b> {e(st["source"])}</p>' if st.get('source') else ''
    v = st.get('video')
    vid = ''
    if v:
        vid = (f'<div class="story-video"><div class="video-frame" data-youtube="{e(v["id"])}" data-title="{e(v["title"])}"><button class="video-play" type="button" aria-label="Play video: {e(v["title"])}">'
               f'<img src="https://i.ytimg.com/vi/{e(v["id"])}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="video-play-icon" aria-hidden="true">▶</span></button></div>'
               f'<div class="story-video-text"><span class="story-video-kicker">Want to see more?</span><strong>{e(v["title"])}</strong><span>{e(v["why"])}</span>'
               f'<small>Video: {e(v["channel"])} on YouTube · about {v["minutes"]} minutes · <a href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener">Watch on YouTube ↗</a></small></div></div>')
    return (f'<section id="story" class="topic-section story-section" aria-label="The story"><div class="section-kicker">{e(st.get("kicker", "A true story"))}</div>'
            f'<h2>{e(st["title"])}</h2>' + (f'<p class="story-label">{e(st["label"])}</p>' if st.get('label') else '')
            + f'<div class="storybook" data-story data-count="{n}"><div class="story-track" tabindex="0" role="group" aria-label="Story. Swipe or use the arrow keys.">{panels}</div></div>{vid}{src}</section>')

def wow(l):
    """'Did you know?' cards: l['wow'] = [{q, a}], each tap-to-reveal. Optional extension inside Learn It."""
    items = l.get('wow')
    if not items or not isinstance(items, list):
        return ''
    cards = ''.join(f'<details class="wow-card"><summary><span aria-hidden="true">?</span>{e(w["q"])}</summary><p>{e(w["a"])}</p></details>' for w in items)
    return f'<div class="wow-box"><h3>Did you know?</h3><p class="dig-tip">Tap a question to find out. Each one is true.</p><div class="wow-grid">{cards}</div></div>'


# ---- Missions: apply / extend / investigate / explore / create (Language Arts, Dec 2026) ------------------------------
MISSION_KINDS = {'apply': 'Apply it', 'extend': 'Extend it', 'investigate': 'Investigate', 'explore': 'Explore', 'create': 'Create'}
MISSION_LEVELS = {1: 'Quick', 2: 'Medium', 3: 'Big project'}

def missions(l):
    """'Choose your mission': 3-5 optional tasks that apply, extend, investigate, explore or create. l['missions'] = [{kind, level 1-3, title, text, steps[]}]."""
    items = l.get('missions')
    if not items:
        return ''
    cards = ''
    for m in items:
        steps = ''.join(f'<li>{e(x)}</li>' for x in m.get('steps', []))
        cards += (f'<article class="mission" data-kind="{e(m["kind"])}"><div class="mission-top"><span class="mission-kind k-{e(m["kind"])}">{e(MISSION_KINDS[m["kind"]])}</span>'
                  f'<span class="mission-level" title="How big is it?">{e(MISSION_LEVELS[m.get("level", 2)])}</span></div>'
                  f'<h3>{e(m["title"])}</h3><p>{e(m["text"])}</p>'
                  + (f'<details><summary>Show the steps</summary><ol>{steps}</ol></details>' if steps else '') + '</article>')
    return ('<section id="missions" class="topic-section missions-section"><div class="section-kicker">Choose your mission</div><h2>Apply it. Stretch it. Investigate it.</h2>'
            '<p class="mission-lead">Pick one that sounds fun. Do not do them all. Each mission uses what you learned in this lesson.</p>'
            f'<div class="mission-grid">{cards}</div></section>')

def mission_board(unit, link_to):
    """Hub: every lesson's missions in one place with filter chips. Built automatically from the lessons."""
    rows = ''; kinds = set()
    for l in unit.get('lessons', []):
        for m in l.get('missions', []) or []:
            kinds.add(m['kind'])
            rows += (f'<a class="mission-tile" data-kind="{e(m["kind"])}" href="{e(link_to(l["path"]))}#missions"><span class="mission-kind k-{e(m["kind"])}">{e(MISSION_KINDS[m["kind"]])}</span>'
                     f'<strong>{e(m["title"])}</strong><small>{e(l.get("nav_title") or l["title"])}</small></a>')
    if not rows:
        return ''
    chips = '<button type="button" class="chip is-on" data-filter="all">All</button>' + ''.join(
        f'<button type="button" class="chip" data-filter="{k}">{e(v)}</button>' for k, v in MISSION_KINDS.items() if k in kinds)
    return ('<section id="missions" class="topic-section mission-board"><div class="section-kicker">Missions</div><h2>Things to do, build and investigate</h2>'
            '<p>Short tasks and big projects for every lesson. Filter by the kind you feel like, then tap one to open its lesson.</p>'
            f'<div class="chip-row" role="group" aria-label="Filter missions" data-mission-filter>{chips}</div><div class="mission-tiles">{rows}</div></section>')

def story_strip(unit, link_to):
    """Hub: one picture tile per lesson that opens with a story (storybook or true_story), linking straight to it."""
    tiles = ''
    for l in unit.get('lessons', []):
        st = l.get('story')
        if st and 'panels' in st:
            img, kicker, title, anchor = st['panels'][st.get('hero', 0)]['img'], st.get('kicker', 'A true story'), st['title'], '#story'
        elif l.get('true_story') and l.get('card'):
            ts = l['true_story']; img, kicker, title, anchor = l['card'], 'A true story', ts['title'], '#true-story'
        else:
            continue
        tiles += (f'<a class="story-tile" href="{e(link_to(l["path"]))}{anchor}"><img src="{e(link_to(img))}" alt="" loading="lazy" width="800" height="450">'
                  f'<span><small>{e(kicker)}</small>{e(title)}</span></a>')
    if not tiles:
        return ''
    return (f'<section id="stories" class="topic-section story-strip"><div class="section-kicker">Start with a story</div><h2>{e(unit.get("stories_heading", "True stories to start with"))}</h2>'
            f'<p>Every lesson opens with a real story: a mystery, a mission, a near-disaster. Pick one that sounds amazing.</p><div class="story-strip-grid">{tiles}</div></section>')

def civ_files(unit, link_to):
    """Hub reference: 'Civilization files'. unit['files'] = [{name, tag, accent, when, where, ideas[], wow, legacy, meet[slugs], lessons[slugs]}].
    Cards open one at a time; each links to the lessons and 'Meet' pages that use it."""
    files = unit.get('files')
    if not files:
        return ''
    by = {l['slug']: l for l in unit.get('lessons', [])}
    cards = ''
    for f in files:
        ideas = ''.join(f'<li>{e(i)}</li>' for i in f['ideas'])
        links = ''.join(f'<a href="{e(link_to(by[s]["path"]))}">{e(by[s]["title"])}</a>' for s in f.get('lessons', []) if s in by)
        meets = ''.join(f'<a class="civ-meet" href="{e(link_to(by[s]["path"]))}">Meet: {e(by[s]["title"].replace("Meet ", ""))}</a>' for s in f.get('meet', []) if s in by)
        cards += (f'<details class="civ-card" style="--civ:{e(f["accent"])}" name="civ-file"><summary><span class="civ-name">{e(f["name"])}</span><span class="civ-tag">{e(f["tag"])}</span>'
                  f'<span class="civ-when">{e(f["when"])}</span></summary><div class="civ-body"><p class="civ-where"><b>Where:</b> {e(f["where"])}</p>'
                  f'<ul class="civ-ideas">{ideas}</ul><p class="civ-wow"><b>Wow:</b> {e(f["wow"])}</p><p class="civ-legacy"><b>Still with us:</b> {e(f["legacy"])}</p>'
                  f'<div class="civ-links">{meets}{links}</div></div></details>')
    return ('<section id="files" class="topic-section civ-files"><div class="section-kicker">Reference</div><h2>Civilization files</h2>'
            f'<p>Who were they, when and where did they live, and what did they leave behind? Open a file for the quick facts, then jump to the lessons that use it.</p><div class="civ-grid">{cards}</div></section>')

def photo_side(l):
    """First photo as an editorial figure beside the Learn It text (Editorial Image Placement Guide): natural proportions, never cropped,
    caption attached. Width is about 38% of the rail for landscape and 30% for portrait photos."""
    items = l.get('photos')
    if not items or items[0].get('big'):
        return ''
    p = items[0]
    credit = p['credit'] if p['credit'] != p['license'] else ''
    by = (e(credit) + ' · ') if credit else ''
    return (f'<figure class="lwp-photo" id="see-the-real-thing"><a class="lwp-img" href="{e(p["page"])}" target="_blank" rel="noopener" aria-label="Open the photo and its licence on Wikimedia Commons">'
            f'<img src="{e(p["src"])}" alt="{e(p["alt"])}" loading="lazy" decoding="async" width="{p["w"]}" height="{p["h"]}"></a>'
            f'<figcaption><span class="lwp-cap">{e(p["caption"])}</span>'
            f'<small class="real-photo-credit">Photo: {by}{e(p["license"])} · <a href="{e(p["page"])}" target="_blank" rel="noopener">Wikimedia Commons</a></small></figcaption></figure>')

def _est_height(idea_html):
    """Rough rendered height (px) of one Learn It idea in a ~500px column: title + wrapped lines + gap."""
    txt = len(re.sub(r'<[^>]+>', '', idea_html))
    return 40 + 25 * max(1, -(-txt // 54)) + 20 + (170 if 'idea-visual' in idea_html else 0)

def learn_with_photo(l, idea_items):
    """Learn It ideas as one grid. With a photo, the figure sits beside the first plain-text idea(s) and spans as many ideas as it takes to
    match the figure's height (image + caption), on the left or right. Later ideas run the full rail. Narrow screens reflow to one column,
    with the figure after the first idea."""
    if not l.get('photos') or not idea_items or l['photos'][0].get('big'):
        return f'<div class="idea-list">{"".join(idea_items)}</div>'
    p = l['photos'][0]
    ratio = p['h'] / p['w']
    i = 0
    note_h = 50 if p.get('notice') else 0
    # Try 1-3 ideas beside the figure and figure widths from a supporting inset (22%) to balanced editorial (38-45%); keep the pair whose heights
    # (picture + caption vs text) are closest. Portrait photos stay narrower.
    widths = (0.22, 0.26, 0.30) if ratio > 1.15 else (0.22, 0.26, 0.30, 0.34, 0.38, 0.42)
    best = None
    for jj in (1, 2, 3):
        if jj > len(idea_items):
            break
        h = note_h + sum(_est_height(x) for x in idea_items[:jj])
        for w in widths:
            fh = 880 * w * min(ratio, 1.4) + 110
            gap = abs(h - fh) / max(h, fh) + (0.05 if w < 0.3 else 0) + (0.02 * (jj - 1))
            if best is None or gap < best[0]:
                best = (gap, jj, w)
    _, j, wide = best
    side = l.get('photo_side') or ('left' if sum(map(ord, l.get('slug', l.get('title', '')))) % 3 == 0 else 'right')
    cells = ''.join(x.replace('class="idea"', 'class="idea lwp-in"', 1) for x in idea_items[i:j])
    before = ''.join(idea_items[:i])
    rest = ''.join(idea_items[j:])
    notice = (f'<p class="lwp-notice lwp-in"><b>Notice:</b> {e(p["notice"])}</p>' if p.get('notice') else '')
    return ((f'<div class="idea-list">{before}</div>' if before else '')
            + f'<div class="idea-list learn-with-photo" data-side="{side}" style="--lwp-w:{int(wide * 100)}%;--lwp-rows:{j - i + (1 if notice else 0)}"><div class="lwp-text">{cells}{notice}</div>{photo_side(l)}</div>'
            + (f'<div class="idea-list">{rest}</div>' if rest else ''))

def photos_force(l):
    return ''

def photos(l):
    """'See the real thing': one or two real photographs (open licences, credited), placed right after the Learn It ideas.
    l['photos'] = [{src, w, h, alt, caption, notice?, credit, license, page, pos?}]."""
    items = (l.get('photos') or [])[(0 if (l.get('photos') or [{}])[0].get('big') else 1):]   # the first photo sits beside the Learn It text (learn_with_photo)
    if not items:
        return ''
    figs = ''
    for p in items:
        credit = p['credit'] if p['credit'] != p['license'] else ''
        by = (e(credit) + ' · ') if credit else ''
        ratio = p['w'] / p['h']
        box = f' style="aspect-ratio:{ratio:.3f}"' if ratio > 1.6 else ''
        figs += (f'<figure class="real-photo"><div class="real-photo-media"><a class="real-photo-img"{box} href="{e(p["page"])}" target="_blank" rel="noopener" aria-label="Open the photo and its licence on Wikimedia Commons">'
                 f'<img src="{e(p["src"])}" alt="{e(p["alt"])}" loading="lazy" decoding="async" width="{p["w"]}" height="{p["h"]}" style="object-position:{e(p.get("pos", "50% 50%"))}"></a>'
                 f'<small class="real-photo-credit">Photo: {by}{e(p["license"])} · <a href="{e(p["page"])}" target="_blank" rel="noopener">Wikimedia Commons</a></small></div>'
                 f'<figcaption><span class="real-photo-cap">{e(p["caption"])}</span>'
                 + (f'<span class="real-photo-notice"><b>Notice:</b> {e(p["notice"])}</span>' if p.get('notice') else '')
                 + '</figcaption></figure>')
    return f'<div class="real-photos"><h3>See the real thing</h3><div class="photo-row" data-n="{len(items)}">{figs}</div></div>'
