"""Real assessment for every unit: question banks, unit checkpoints, teacher answer keys and the "Keep it fresh" review card.

Everything here is generated from the questions the lessons already have (Practice, "Did it click?" and the unit's
Mixed review), so there is nothing extra to keep in step. Per unit it writes:

  assets/banks/<unit-id>.json   every question, tagged with its lesson (read by the checkpoint and the review card)
  <unit folder>/checkpoint.html   self-check, a scored one-attempt quiz that points to the lessons to revisit,
                                  a "show it" task with a rubric, and a printable paper copy
  <unit folder>/answer-key.html   every answer and explanation, the paper checkpoint, and the rubric (for teachers)

and the hub gets a "Check your learning" card. Non-Math lessons get a "Keep it fresh" card (spaced review).
Math lessons already have adaptive practice, so they only get the checkpoint.
"""
import hashlib, json, re
from posixpath import dirname

SCRIPTS = ('assessment.js',)
STYLES = ('assessment.css',)

CP_LEN = 10          # questions on a checkpoint (12 for units with many lessons)
CP_LEN_BIG = 12
SKIP_Q = re.compile(r'\b(this lesson|the video|the picture above|the diagram above)\b', re.I)

# ------------------------------------------------------------------ the bank

def qid(unit_id, q):
    return hashlib.sha1(f'{unit_id}|{q}'.encode()).hexdigest()[:8]

def _norm(unit_id, q, g, src):
    n = len(q['choices'])
    fb = q.get('feedback') or []
    if isinstance(fb, dict):
        fb = [fb.get(str(i)) or fb.get(i) or '' for i in range(n)]
    fb = list(fb) + [''] * (n - len(fb))
    fb[q['answer']] = ''
    return {'id': qid(unit_id, q['q']), 'q': q['q'], 'c': q['choices'], 'a': q['answer'], 'e': q.get('explain', ''), 'f': fb, 'g': g, 's': src}

def is_extra(l):
    """Character pages and author bonus pages: in the bank and the answer key, but not on the checkpoint."""
    return bool(l.get('person')) or l['path'].rsplit('/', 1)[-1].startswith('meet-') or l.get('slug', '').startswith('real-')

def bank(unit):
    """{unit, lessons:[{t,p,x}], items:[...]} for one unit. Lesson index -1 is the unit's Mixed review."""
    uid = unit['id']
    lessons, items, seen = [], [], set()
    def add(q, g, src):
        if SKIP_Q.search(q['q']) or q['q'] in seen:
            return
        seen.add(q['q'])
        items.append(_norm(uid, q, g, src))
    for i, l in enumerate(unit['lessons']):
        lessons.append({'t': l.get('nav_title') or l['title'], 'p': l['path'], 'x': is_extra(l)})
        for q in (l.get('practice') or l.get('check') or []):
            add(q, i, 'p')
        for q in l.get('quick_check') or []:
            add(q, i, 'c')
    for q in unit.get('hub_review') or []:
        add(q, -1, 'r')
    return {'unit': uid, 'title': unit['title'], 'lessons': lessons, 'items': items}

def paper_set(bk):
    """The fixed paper checkpoint (and the first online attempt): one question per lesson, spread across the unit."""
    n = CP_LEN_BIG if len([l for l in bk['lessons'] if not l['x']]) > 8 else CP_LEN
    core = [i for i, l in enumerate(bk['lessons']) if not l['x']] or list(range(len(bk['lessons'])))
    by = {g: sorted((it for it in bk['items'] if it['g'] == g), key=lambda it: (it['s'] != 'p', it['id'])) for g in core}
    by[-1] = sorted((it for it in bk['items'] if it['g'] == -1), key=lambda it: it['id'])
    groups = [g for g in core if by[g]]
    if len(groups) > n:   # more lessons than questions: spread evenly
        groups = [groups[int(k * len(groups) / n)] for k in range(n)]
    out, r = [], 0
    while len(out) < n and r < 6:
        for g in groups:
            if len(out) < n and r < len(by[g]):
                out.append(by[g][r])
        r += 1
    if len(out) < n and by[-1]:
        out += by[-1][:n - len(out)]
    return out[:n]

# ------------------------------------------------------------------ pages

def _unit_dir(unit):
    return dirname(unit['path'])

def paths(unit):
    d = _unit_dir(unit)
    return f'{d}/checkpoint.html', f'{d}/answer-key.html'

def bank_url(b, frm, uid):
    return b.link(frm, f'assets/banks/{uid}.json')

def hub_card(b, frm, unit):
    """The 'Check your learning' section on a unit hub."""
    e, link = b.e, b.link
    cp, ak = paths(unit)
    return (f'<section id="checkpoint" class="topic-section cp-hub" data-cp-hub="{e(unit["path"])}" data-cp-lessons="{len(unit["lessons"])}">'
            '<div class="section-kicker">Check your learning</div><h2>Unit checkpoint</h2>'
            '<p>Finished the lessons? Show what you know. The checkpoint asks one question from across the unit, tells you which lessons to look at again, and ends with a short task you can show off.</p>'
            f'<div class="cp-hub-row"><a class="primary" href="{link(frm, cp)}">Take the checkpoint <span aria-hidden="true">→</span></a>'
            f'<a class="text-button" href="{link(frm, ak)}">Answer key for teachers</a></div>'
            '<p class="cp-hub-status" aria-live="polite"></p></section>')

def retrieval_section(e, b, frm, unit, lesson):
    """'Keep it fresh': a short spaced-review set for lessons without adaptive practice (everything but Math)."""
    url = bank_url(b, frm, unit['id'])
    cfg = e(json.dumps({'bank': url, 'unit': unit['id'], 'lesson': lesson['path']}))
    return ('<section id="fresh" class="topic-section cp-fresh" data-retrieve="' + cfg + '"><div class="section-kicker">Remember it longer</div><h2>Keep it fresh</h2>'
            '<p>Five questions from this lesson and the ones before it. Questions you miss come back sooner. Questions you know come back later, so what you learn sticks.</p>'
            '<div class="cp-fresh-body"><p class="cp-fallback">Loading your questions…</p></div>'
            '<noscript><p class="cp-fallback">This review needs JavaScript. The practice questions above work without it.</p></noscript></section>')

def _page_shell(b, subj, unit, path, title, intro, crumbs, secs, parts, companion_tools, desc):
    e = b.e
    frm = path
    unit_h = unit
    body = (f'<div class="unit-system unit-lesson" style="--unit-accent:{unit.get("accent", "#2563c5")}"><div class="reference-unit">{b.unit_rail(frm, subj, unit["id"])}<div class="reference-unit-main">'
            f'{b.hero(frm, title, intro, crumbs, unit_h)}{b.ad(frm, "under-hero")}'
            f'<div class="reference-columns"><div class="reference-content">{b.section_nav(secs)}{"".join(parts)}'
            f'<nav class="lesson-pager" aria-label="Back to the unit"><a class="pager-prev" href="{b.link(frm, unit["path"])}"><small>← Back to</small><strong>{e(unit["title"])}</strong></a></nav></div>'
            f'{b.companion(frm, secs, companion_tools)}</div></div></div></div>')
    b.page(frm, title, desc, body, active=subj['id'], crumbs=crumbs, kind='WebPage', publish=unit.get('publish', True),
           scripts=SCRIPTS, styles=STYLES)

RUBRIC = [
    ('Ideas and facts', 'Mostly mixed up or missing', 'Some facts are right', 'Facts are right and fit the task', 'Facts are right, and you add a detail you found yourself'),
    ('Explaining', 'No reasons', 'One reason', 'Clear reasons that make sense', 'Reasons plus an example or a connection'),
    ('Clear and complete', 'Hard to follow or unfinished', 'Mostly finished', 'Finished and easy to follow', 'Finished, neat and a pleasure to read'),
]

def rubric_html(e):
    head = '<tr><th scope="col">What we look for</th><th scope="col">Getting started</th><th scope="col">Growing</th><th scope="col">Got it</th><th scope="col">Going further</th></tr>'
    rows = ''.join(f'<tr><th scope="row">{e(r[0])}</th>' + ''.join(f'<td>{e(c)}</td>' for c in r[1:]) + '</tr>' for r in RUBRIC)
    return f'<div class="cp-table-wrap"><table class="cp-rubric"><caption class="cp-sr">Rubric for the show-it task</caption><thead>{head}</thead><tbody>{rows}</tbody></table></div>'

def _paper(b, unit, bk, items, key=False):
    e = b.e
    out = ''
    for n, it in enumerate(items, 1):
        opts = ''.join(f'<li{" class=\"cp-key\"" if key and i == it["a"] else ""}><span class="cp-box" aria-hidden="true"></span>{e(c)}</li>' for i, c in enumerate(it['c']))
        out += f'<li class="cp-paper-q"><p>{e(it["q"])}</p><ol class="cp-opts" type="A">{opts}</ol>' + (f'<p class="cp-why"><b>Answer: {"ABCDEFGH"[it["a"]]}.</b> {e(it["e"])}</p>' if key else '') + '</li>'
    return f'<ol class="cp-paper-list">{out}</ol>'

def build_checkpoint(b, subj, unit):
    e, link = b.e, b.link
    cp, ak = paths(unit)
    frm = cp
    bk = bank(unit)
    items = paper_set(bk)
    crumbs = [(subj['title'], subj['path']), (unit['title'], unit['path']), ('Checkpoint', cp)]
    goals = ''.join(f'<li data-goal="{n}"><span class="cp-goal-text">{e(g)}</span><span class="cp-rate" role="group" aria-label="How sure are you?">'
                    '<button type="button" data-rate="1">Not yet</button><button type="button" data-rate="2">Getting there</button><button type="button" data-rate="3">I can!</button></span></li>'
                    for n, g in enumerate(unit['goals']))
    ch = unit.get('challenge')
    secs = [('self-check', 'What I can do'), ('quiz', 'Checkpoint'), ('show-it', 'Show it'), ('print', 'Print')]
    data = e(json.dumps({'bank': bank_url(b, frm, unit['id']), 'unit': unit['id'], 'path': unit['path'], 'paper': [it['id'] for it in items]}))
    quiz_static = ''.join(f'<li>{e(it["q"])}</li>' for it in items)
    parts = [
        f'<section id="self-check" class="topic-section" data-selfcheck="{e(unit["id"])}"><div class="section-kicker">Before you start</div><h2>What can you already do?</h2>'
        '<p>Read each goal and tap how sure you are. Nobody else sees this. Tap again after the checkpoint to see how far you have come.</p>'
        f'<ul class="cp-goals">{goals}</ul></section>',
        f'<section id="quiz" class="topic-section cp-quiz" data-checkpoint="{data}"><div class="section-kicker">One try each</div><h2>The {e(unit["title"])} checkpoint</h2>'
        f'<p>{len(items)} questions, one from across the unit. You get one try at each one, and the answer is explained as you go. At the end you will see which lessons to look at again.</p>'
        '<div class="cp-stage"><p class="cp-fallback">Loading the checkpoint…</p></div>'
        f'<noscript><p class="cp-fallback">The checkpoint needs JavaScript. You can print it instead:</p><ol>{quiz_static}</ol></noscript></section>',
    ]
    if ch:
        steps = ''.join(f'<li>{e(s)}</li>' for s in ch['steps'])
        parts.append(f'<section id="show-it" class="topic-section cp-show"><div class="section-kicker">Show what you know</div><h2>{e(ch["title"])}</h2><p>{e(ch["text"])}</p>'
                     f'<ol class="challenge-steps">{steps}</ol><h3>How your work is looked at</h3><p>Check your own work against this chart before you hand it in, or ask a partner to.</p>{rubric_html(e)}</section>')
    else:
        parts.append('<section id="show-it" class="topic-section cp-show"><h2>Show what you know</h2><p>Pick one lesson and teach it to someone at home.</p></section>')
    parts.append('<section id="print" class="topic-section"><div class="section-kicker">No screen? No problem</div><h2>Print a paper copy</h2>'
                 f'<p>This prints the same {len(items)} questions with space for a name and a score. Teachers: the matching answer key is on the <a href="{link(frm, ak)}">answer key page</a>.</p>'
                 '<button class="primary" type="button" data-print>Print the paper checkpoint</button></section>')
    paper = (f'<section class="cp-paper" aria-hidden="true"><h2>{e(unit["title"])}: checkpoint</h2>'
             '<p class="cp-line">Name: ______________________________ &nbsp; Date: ______________ &nbsp; Score: ______ / ' + str(len(items)) + '</p>'
             '<p>Circle the best answer for each question.</p>' + _paper(b, unit, bk, items) + '</section>')
    parts.append(paper)
    _page_shell(b, subj, unit, frm, f'{unit["title"]}: Unit Checkpoint',
                f'Show what you know about {unit["title"]}. One try at each question, then see which lessons to look at again.',
                crumbs, secs, parts, [('Unit overview', unit['path']), ('Answer key (teachers)', ak)],
                f'A Grade 5 checkpoint for {unit["title"]}: a self-check, {len(items)} questions with explanations, a show-it task and a printable copy.')

def build_answer_key(b, subj, unit):
    e, link = b.e, b.link
    cp, ak = paths(unit)
    frm = ak
    bk = bank(unit)
    crumbs = [(subj['title'], subj['path']), (unit['title'], unit['path']), ('Answer key', ak)]
    items = paper_set(bk)
    secs = [('paper-key', 'Checkpoint key'), ('lesson-keys', 'Every lesson'), ('rubric', 'Rubric')]
    by = {}
    for it in bk['items']:
        by.setdefault(it['g'], []).append(it)
    lessons = ''
    names = {'p': 'Practice', 'c': 'Did it click?', 'r': 'Mixed review'}
    for g in list(range(len(bk['lessons']))) + [-1]:
        its = by.get(g)
        if not its:
            continue
        head = bk['lessons'][g]['t'] if g >= 0 else 'Unit mixed review'
        href = link(frm, bk['lessons'][g]['p']) if g >= 0 else link(frm, unit['path'] + '#review')
        rows = ''.join(f'<li><p><span class="ak-tag">{names[it["s"]]}</span> {e(it["q"])}</p><p class="ak-ans"><b>{"ABCDEFGH"[it["a"]]}. {e(it["c"][it["a"]])}</b> {e(it["e"])}</p></li>' for it in its)
        lessons += f'<section class="ak-lesson"><h3><a href="{href}">{e(head)}</a></h3><ol>{rows}</ol></section>'
    desc = f'Answer key for the {unit["title"]} checkpoint, every practice question and the show-it rubric.'
    parts = [
        f'<section id="paper-key" class="topic-section ak-body"><div class="section-kicker">For teachers</div><h2>Checkpoint answer key</h2>'
        f'<p>These are the {len(items)} questions on the printable paper checkpoint (and the first time a student opens the online one). Online, later tries use different questions from the same bank, so check results there rather than here.</p>'
        f'{_paper(b, unit, bk, items, key=True)}<p><a class="text-button" href="{link(frm, cp)}">Open the checkpoint</a></p></section>',
        f'<section id="lesson-keys" class="topic-section ak-body"><div class="section-kicker">Everything in the unit</div><h2>Every question, lesson by lesson</h2>'
        f'<p>{len(bk["items"])} questions. Practice and "Did it click?" questions, and the unit mixed review. Each lesson page already explains its answers to students as they work.</p>{lessons}</section>',
        f'<section id="rubric" class="topic-section ak-body"><div class="section-kicker">Show-it task</div><h2>Rubric</h2><p>Use it with the task at the end of the checkpoint: <strong>{e((unit.get("challenge") or {}).get("title", "teach it to someone at home"))}</strong>. Students can check their own work against it first.</p>{rubric_html(e)}'
        '<button class="primary" type="button" data-print>Print this answer key</button></section>',
    ]
    _page_shell(b, subj, unit, frm, f'{unit["title"]}: Answer Key',
                f'Answers and explanations for every question in {unit["title"]}, for teachers and parents.',
                crumbs, secs, parts, [('Unit overview', unit['path']), ('Checkpoint', cp)], desc)

def build(b):
    """Called once, after every lesson page is written."""
    out = b.DIST / 'assets' / 'banks'
    out.mkdir(parents=True, exist_ok=True)
    n = 0
    for subj in b.SITE['subjects']:
        for u in subj['units']:
            unit = b.UNITS.get(u['id'])
            if not unit:
                continue
            bk = bank(unit)
            (out / f'{unit["id"]}.json').write_text(json.dumps(bk, ensure_ascii=False, separators=(',', ':')))
            build_checkpoint(b, subj, unit)
            build_answer_key(b, subj, unit)
            n += 1
    print(f'Assessment: {n} units (bank, checkpoint, answer key)')
