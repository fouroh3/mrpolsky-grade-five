"""Shared lesson and hub extras from EXCELLENCE.md. Every key is optional:
a page renders the same as before until its unit JSON adds the key.

Lesson keys: quick_check[], challenge{title,text,steps?}, grownups, vocab [term, meaning, say?]
Video keys:  watch_for[], after{q, choices[], answer, explain, feedback[]?}
Unit keys:   pronounce{word: say}  (plus every vocab 'say' in the unit) -> read-aloud lexicon
Hubs:        word_wall(unit) gathers every lesson's vocab automatically.
"""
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

def meet(l):
    """Meet real people (EXCELLENCE.md 'Meet the people'). l['meet'] = list of
    {name, role, where, when, accent?, portrait? (inline SVG or path), intro, mindset, world[str], qa[{q, a}], source}.
    Always shown as an imagined conversation built from evidence, never as real quotes."""
    people = l.get('meet')
    if not people:
        return ''
    cards = ''
    for i, p in enumerate(people):
        qa = p.get('qa', [])
        data = e(json.dumps(qa, ensure_ascii=False))
        port = p.get('portrait') or f'<span class="meet-initial">{e(p["name"][:1])}</span>'
        world = ''.join(f'<li>{e(w)}</li>' for w in p.get('world', []))
        fallback = ''.join(f'<p><b>{e(x["q"])}</b> {e(x["a"])}</p>' for x in qa)
        cards += (f'<article class="meet-card" data-meet="{data}" style="--meet-accent:{e(p.get("accent", "#2563c5"))}">'
                  f'<header><div class="meet-portrait" aria-hidden="true">{port}</div><div><h3>{e(p["name"])}</h3>'
                  f'<p class="meet-role">{e(p["role"])}</p><p class="meet-where">{e(p.get("where", ""))}{" · " if p.get("where") and p.get("when") else ""}{e(p.get("when", ""))}</p></div></header>'
                  f'<p class="meet-intro">{e(p["intro"])}</p>'
                  + (f'<div class="meet-mindset"><strong>How they saw the world</strong><p>{e(p["mindset"])}</p></div>' if p.get('mindset') else '')
                  + (f'<ul class="meet-world">{world}</ul>' if world else '')
                  + '<div class="meet-chat" role="log" aria-live="polite"></div><div class="meet-asks" role="group" aria-label="Questions you can ask"></div>'
                  f'<p class="meet-note">An imagined conversation, built from what historians and sources tell us.{(" Source: " + e(p["source"])) if p.get("source") else ""}</p>'
                  f'<noscript>{fallback}</noscript></article>')
    return ('<section id="meet" class="topic-section meet-section"><div class="section-kicker">Meet the people</div>'
            '<h2>Talk to someone who was there</h2>'
            '<p>Tap a question and listen to the answer. Notice how they think, what they care about, and what their day is like.</p>'
            f'<div class="meet-grid">{cards}</div></section>')


# ---- Lesson design: big picture, path, extension (EXCELLENCE.md 1a) -------------------------------------------------

def big_picture(l, secs=(), aside=''):
    """Lesson opener. l['big_picture'] = {hook, question, outcome, know[], fits}. All keys optional.
    secs = [(id, label)] of the page's sections, shown as 'Your path' so the progression is visible."""
    b = l.get('big_picture')
    if not b:
        return ''
    out = '<section id="big-picture" class="big-picture' + (' has-aside' if aside else '') + '" aria-label="The big picture"><div class="bp-main"><div class="section-kicker">The big picture</div>'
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


# ---- Story-first lessons (hiStories of Canada) ------------------------------------------------------------------------

def story(l):
    """A true story told in beats, at the top of Learn It. l['story'] = {title, dek?, beats[{when, title, text, where?}],
    whatif?{title?, text}, sources?[str]}. Beats are read aloud with the rest of Learn It. Opt-in."""
    s = l.get('story')
    if not s:
        return ''
    beats = ''
    for b in s['beats']:
        beats += (f'<li class="idea beat"><div class="beat-when"><b>{e(b["when"])}</b>' + (f'<small>{e(b["where"])}</small>' if b.get('where') else '') + '</div>'
                  f'<div class="beat-body"><h3>{e(b["title"])}</h3><p>{e(b["text"])}</p></div></li>')
    wi = s.get('whatif')
    out = ('<div class="story" id="story"><div class="story-head"><div class="section-kicker">The true story</div>'
           f'<h3 class="story-title">{e(s["title"])}</h3>' + (f'<p class="story-dek">{e(s["dek"])}</p>' if s.get('dek') else '') + '</div>'
           f'<ol class="story-beats">{beats}</ol>')
    if wi:
        out += f'<aside class="story-whatif"><strong>{e(wi.get("title", "What if it had gone the other way?"))}</strong><p>{e(wi["text"])}</p></aside>'
    if s.get('sources'):
        out += '<p class="story-src">Sources: ' + '; '.join(e(x) for x in s['sources']) + '</p>'
    return out + '</div>'

def wow(l):
    """'Wait, really?' strip of 3-4 true, surprising facts, each a big number or word plus one line. l['wow'] = {title?, items[[big, text]]}."""
    w = l.get('wow')
    if not w:
        return ''
    items = ''.join(f'<li><strong>{e(b)}</strong><span>{e(t)}</span></li>' for b, t in w['items'])
    return f'<section class="wow" aria-label="{e(w.get("title", "Wait, really?"))}"><h3>{e(w.get("title", "Wait, really?"))}</h3><ul>{items}</ul></section>'
