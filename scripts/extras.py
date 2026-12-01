"""Shared lesson and hub extras from EXCELLENCE.md. Every key is optional:
a page renders the same as before until its unit JSON adds the key.

Lesson keys: quick_check[], challenge{title,text,steps?}, grownups, vocab [term, meaning, say?]
Video keys:  watch_for[], after{q, choices[], answer, explain, feedback[]?}
Unit keys:   pronounce{word: say}  (plus every vocab 'say' in the unit) -> read-aloud lexicon
Hubs:        word_wall(unit) gathers every lesson's vocab automatically.
"""
import json, html

e = lambda s: html.escape(str(s), quote=True)

def vocab_list(vocab):
    """Lesson vocab as tap-to-hear word cards (enhanced by grade5.js)."""
    if not vocab:
        return ''
    cards = ''
    for v in vocab:
        term, meaning = v[0], v[1]
        say = f' data-say="{e(v[2])}"' if len(v) > 2 and v[2] else ''
        cards += f'<div class="word-card"{say}><dt>{e(term)}</dt><dd>{e(meaning)}</dd></div>'
    return f'<details class="vocab" open><summary>Words worth knowing</summary><dl class="word-cards">{cards}</dl></details>'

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
    """Every vocab term in the unit, with the lesson it comes from. link_to(path) -> relative href."""
    seen, cards = set(), []
    for l in unit.get('lessons', []):
        for v in l.get('vocab', []):
            key = v[0].strip().lower()
            if key in seen:
                continue
            seen.add(key)
            say = f' data-say="{e(v[2])}"' if len(v) > 2 and v[2] else ''
            cards.append((v[0].lower(), f'<div class="word-card"{say}><dt>{e(v[0])}</dt><dd>{e(v[1])}</dd>'
                          f'<a class="word-from" href="{e(link_to(l["path"]))}">{e(l.get("nav_title", l["title"]))}</a></div>'))
    if len(cards) < 4:
        return ''
    cards.sort()
    return ('<section id="words" class="topic-section word-wall" data-word-wall><div class="section-kicker">Word wall</div>'
            f'<h2>{len(cards)} words to know</h2><p>Tap 🔊 to hear any word. Turn on Quiz me to hide the meanings and test yourself.</p>'
            '<div class="word-wall-tools"><label class="word-filter"><input type="search" placeholder="Find a word…" aria-label="Find a word" data-word-filter></label>'
            '<button type="button" class="secondary" data-word-quiz aria-pressed="false">Quiz me</button></div>'
            f'<dl class="word-cards">{"".join(c for _, c in cards)}</dl></section>')

def say_attr(x):
    """Learn It idea: optional 'say' (what the read-aloud voice reads) and 'audio' (a recorded MP3)."""
    out = f' data-say="{e(x["say"])}"' if x.get('say') else ''
    return out + (f' data-audio="{e(x["audio"])}"' if x.get('audio') else '')
