"""Games: question banks from every lesson's quick_check, plus the Games hub page.

Banks are written to dist/assets/games/<unit>.json and index.json. Nothing here invents content:
every question is a lesson's own quiz question, plus the few in content/games-extra.json for short units. Games live in site/interactives/game-*."""
import json, re
from pathlib import Path
from html import escape as e

# Questions that only make sense beside their lesson (a clip, a picture, a named class activity).
SKIP_Q = re.compile(r"\b(above|below|picture|image|diagram|chart|table|graph shown|passage|photo|video|this (lesson|unit|clip|region)|the (map|song|rubric|tree show|real bars|admiral|explanation|young worker)|"
                    r"these tools|rubric|pictured|shown|after watching|live here|settled here|Story Painter|soccer rule case|Kadesh|Hittites|Pickle|which starter|voice recipe|thermostat|where does the comma go\?$)", re.I)
# Wrong choices no student would pick, and choices that depend on the order.
SKIP_C = re.compile(r"\b(all of (the above|these)|none of (the above|these three|them)|both a|both of|a and b|b and c|is wrong|not allowed|no reason|a coincidence|look (pretty|busy)|only for red|make it (harder|slower))\b|^They do not$|^You (do|should) not$|^It cannot$|^It does not matter$", re.I)
# Residential schools are taught with care in their own lesson. They do not belong in a race.
SKIP_CARE = re.compile(r"residential school|reconciliation|orange shirt|survivor|wear orange|forced to attend|forced from", re.I)

GAMES = [
    dict(id='game-coast-to-coast', kind='solo', name='Coast to Coast', tag='Play solo',
         blurb='Fly a bush plane across five regions of Canada. Steer through the ring with the right answer.',
         facts='1 player · about 6 minutes · phone, iPad or laptop', short=True),
    dict(id='game-river-race', kind='class', name='River Race', tag='Whole class',
         blurb='Every team answers every question. Get it right and your canoe surges ahead.',
         facts='2 to 8 teams · one big screen · 10 to 15 minutes'),
    dict(id='game-badlands-dig', kind='both', name='Badlands Dig', tag='Solo or class',
         blurb='A dinosaur is buried under twenty rocks. Choose where to dig, and uncover it bone by bone.',
         facts='1 player · about 15 minutes · phone, iPad or laptop',
         classBlurb='Crews take turns choosing a rock, but everyone answers. Together, the class uncovers a dinosaur.',
         classFacts='2 to 6 crews · one big screen · 20 to 25 minutes'),
]
# One game for each subject, built around that subject's own ideas. They do not use the question banks.
SUBJECT_GAMES = [
    dict(id='game-lighthouse', subject='Math', name='Lighthouse Keeper', tag='Solo or class',
         blurb='Ships are lost in a storm. Use angles, ordered pairs, slides and flips to guide them home.'),
    dict(id='game-bridge-crew', subject='Math', name='Bridge Crew', tag='Solo or class',
         blurb='Cut fraction and decimal beams to fit the gap exactly. Then see if the train makes it across.'),
    dict(id='game-blackout', subject='Science', name='Blackout', tag='Solo or class',
         blurb='A storm knocked out the power. Wire the town so every building lights up, and watch out for squirrels.'),
    dict(id='game-sky-fleet', subject='Science', name='Sky Fleet', tag='Solo or class',
         blurb='Design planes and boats, load the crates and find out if they fly, float or sink.'),
    dict(id='game-wetland-keeper', subject='Science', name='Wetland Keeper', tag='Solo or class',
         blurb='Look after a prairie marsh. Bring in living things, set the water level and predict what happens next.'),
    dict(id='game-rescue-robot', subject='Coding', name='Rescue Robot', tag='Solo or class',
         blurb='Write programs with blocks and loops to steer a robot through a cave and bring everyone out.'),
    dict(id='game-confederation', subject='Social Studies', name='Confederation Table', tag='Solo or class',
         blurb='Canada was a deal, and almost nobody agreed. Listen, bargain and get everyone to sign.'),
    dict(id='game-silk-road-caravan', subject='Social Studies', name='Silk Road Caravan', tag='Solo or class',
         blurb='Lead camels between China and Rome. Pack goods, plan your water and trade in each town.'),
    dict(id='game-word-forge', subject='Language Arts', name='Word Forge', tag='Solo or class',
         blurb='Heat up prefixes, bases and suffixes, then hammer them into the word each customer needs.'),
    dict(id='game-stop-the-press', subject='Language Arts', name='Stop the Press', tag='Solo or class',
         blurb='Tomorrow’s front page is full of mistakes. Fix the story and write the headline before the presses roll.'),
    dict(id='game-party-planner', subject='Life Skills', name='Party Planner', tag='Solo or class',
         blurb='You have a guest list, a gym and a tight budget. Shop well and send everyone home happy.'),
]
HOME = ('game-wetland-keeper', 'game-coast-to-coast', 'game-party-planner', 'game-river-race')


def usable(q):
    if not isinstance(q, dict) or not q.get('q') or len(q.get('choices', [])) < 3:
        return False
    if SKIP_CARE.search(q['q']) or any(SKIP_CARE.search(c) for c in q['choices']):
        return False
    if SKIP_Q.search(q['q']) or any(SKIP_C.search(c) for c in q['choices']):
        return False
    if len(q['q']) > 190 or any(len(c) > 90 for c in q['choices']):
        return False
    return isinstance(q.get('answer'), int) and 0 <= q['answer'] < len(q['choices'])


def quiz_items(o):
    """Every multiple-choice item nested anywhere in a lesson (quick check, practice quiz, video question)."""
    if isinstance(o, dict):
        if 'q' in o and 'choices' in o and 'answer' in o:
            yield o
        for v in o.values():
            yield from quiz_items(v)
    elif isinstance(o, list):
        for v in o:
            yield from quiz_items(v)


def collect(b):
    EXTRA = json.loads((b.ROOT / 'content/games-extra.json').read_text())
    banks, index = {}, []
    for subj in b.SITE['subjects']:
        for u in subj['units']:
            data = b.UNITS.get(u['id'])
            if not data:
                continue
            rows, seen, extra = [], set(), EXTRA.get(u['id'], {})   # the same question can sit in two lessons
            for l in data.get('lessons', []):
                if SKIP_CARE.search(l['title']):
                    continue
                for q in [*quiz_items(l), *extra.get(l['title'], [])]:
                    key = isinstance(q, dict) and re.sub(r'\W+', ' ', str(q.get('q'))).strip().lower()
                    if usable(q):
                        key += '|' + q['choices'][q['answer']].strip().lower()
                    if usable(q) and key not in seen:
                        seen.add(key)
                        text, hard = q['q'], 0
                        if text.startswith('Think harder:'):   # the lessons' own harder tier
                            text, hard = text[13:].strip(), 1
                            text = text[:1].upper() + text[1:]
                        gap = re.fullmatch(r'([\d /.]+) \? ([\d /.]+)', text)   # "3/5 ? 3/8"
                        if gap:
                            text = f'Which symbol goes in the gap? {gap[1]} __ {gap[2]}'
                        rows.append([l['title'], text, q['choices'], q['answer'], q.get('explain', ''), hard])
            if len(rows) < 12:
                continue
            banks[u['id']] = {'id': u['id'], 'title': u['title'], 'subject': subj['id'], 'accent': data.get('accent', '#1464ed'), 'q': rows}
            index.append({'id': u['id'], 'title': u['title'], 'subject': subj['id'], 'subjectTitle': subj['title'], 'n': len(rows)})
    return banks, index


LESSON_GAMES = json.loads((Path(__file__).resolve().parents[1] / 'content/lesson-games.json').read_text())


def lesson_callout(b, path):
    """One picture link at the end of Practice, only on lessons whose skill the game really uses (content/lesson-games.json)."""
    c = LESSON_GAMES.get(path)
    if not c:
        return ''
    g = next(x for x in SUBJECT_GAMES if x['id'] == c['game'])
    L = lambda p: b.link(path, p)
    return (f'<aside class="game-call" aria-label="Game for this lesson"><a class="game-play" href="{L("interactives/" + g["id"] + "/index.html")}{"?u=" + c["u"] if c.get("u") else ""}">'
            f'<img src="{L("assets/games/img/" + g["id"] + ".jpg")}?v={b.asset_version("games/img/" + g["id"] + ".jpg")}" width="1200" height="675" alt="" loading="lazy">'
            f'<span class="game-body"><span class="game-facts">Practise this in a game</span><strong class="game-name">{e(g["name"])}</strong><span class="game-blurb">{e(c["text"])}</span>'
            '<span class="game-go"><span class="primary">Play</span><span class="game-facts">On your own or in teams</span></span></span></a></aside>')


def unit_callout(b, unit):
    """After a hub's Mixed review: the three games that take questions from this unit."""
    L = lambda p: b.link(unit['path'], p)
    say = {'game-coast-to-coast': 'On your own', 'game-badlands-dig': 'On your own or in teams', 'game-river-race': 'In teams'}
    cards = ''.join(f'<a class="game-play" href="{L("interactives/" + g["id"] + "/index.html")}?u={unit["id"]}"><img src="{L("assets/games/img/" + g["id"] + ".jpg")}?v={b.asset_version("games/img/" + g["id"] + ".jpg")}" width="1200" height="675" alt="" loading="lazy">'
                    f'<span class="game-body"><strong class="game-name">{e(g["name"])}</strong><span class="game-facts">{say[g["id"]]}</span></span></a>' for g in GAMES)
    return f'<aside class="game-unit" aria-labelledby="unit-games"><h3 id="unit-games">Review this unit in a game</h3><div class="game-unit-row">{cards}</div></aside>'


def home_strip(L, ver):
    """Four picture links for the home page."""
    pick = {g["id"]: g for g in GAMES + SUBJECT_GAMES}
    cards = ''.join(f'<a class="game-play" href="{L("games/index.html")}"><img src="{L("assets/games/img/" + g["id"] + ".jpg")}?v={ver("games/img/" + g["id"] + ".jpg")}" width="1200" height="675" alt="" loading="lazy">'
                    f'<span class="game-body"><strong class="game-name">{e(g["name"])}</strong><span class="game-facts">{e(g["tag"])}</span></span></a>' for g in (pick[i] for i in HOME))
    return f'<section class="hp-sec"><h2>Games</h2><div class="games-home">{cards}</div><p class="games-all"><a href="{L("games/index.html")}">See all {len(pick)} games</a></p></section>'


def build(b):
    banks, index = collect(b)
    out = b.DIST / 'assets/games'
    out.mkdir(parents=True, exist_ok=True)
    for k, v in banks.items():
        (out / f'{k}.json').write_text(json.dumps(v, ensure_ascii=False, separators=(',', ':')))
    (out / 'index.json').write_text(json.dumps(index, ensure_ascii=False, separators=(',', ':')))
    subjects = {}
    for i in index:
        subjects.setdefault(i['subject'], (i['subjectTitle'], []))[1].append(i)
    opts = ''
    for sid, (st, us) in subjects.items():
        opts += f'<optgroup label="{e(st)}"><option value="{",".join(u["id"] for u in us)}">All of {e(st)} ({sum(u["n"] for u in us)} questions)</option>'
        opts += ''.join(f'<option value="{u["id"]}">{e(u["title"])} ({u["n"]})</option>' for u in us) + '</optgroup>'
    allv = ','.join(i['id'] for i in index)
    opts = f'<option value="{allv}">Everything: all subjects ({sum(i["n"] for i in index)} questions)</option>' + opts
    L = lambda p: b.link('games/index.html', p)
    ver = b.asset_version
    def card(g, cls=False):
        img = f'{L("assets/games/img/" + g["id"] + ".jpg")}?v={ver("games/img/" + g["id"] + ".jpg")}'
        return (f'<article class="game-card"><a class="game-play" href="{L("interactives/" + g["id"] + "/index.html")}?{'crews=4&amp;' if cls and g['kind'] == 'both' else ''}u={allv}"><img src="{img}" width="1200" height="675" alt="" loading="lazy">'
                f'<span class="game-body"><strong class="game-name">{e(g["name"])}</strong><span class="game-blurb">{e(g["classBlurb"] if cls and "classBlurb" in g else g["blurb"])}</span><span class="game-facts">{e(g["classFacts"] if cls and "classFacts" in g else g["facts"])}</span><span class="primary">Play</span></span></a></article>')
    solo = ''.join(card(g) for g in GAMES if g['kind'] in ('solo', 'both'))
    cls = ''.join(card(g, True) for g in GAMES if g['kind'] in ('class', 'both'))
    def subject_card(g):
        img = f'{L("assets/games/img/" + g["id"] + ".jpg")}?v={ver("games/img/" + g["id"] + ".jpg")}'
        return (f'<article class="game-card"><a class="game-play game-own" href="{L("interactives/" + g["id"] + "/index.html")}"><img src="{img}" width="1200" height="675" alt="" loading="lazy">'
                f'<span class="game-body"><span class="game-subject">{e(g["subject"])}</span><strong class="game-name">{e(g["name"])}</strong><span class="game-blurb">{e(g["blurb"])}</span><span class="primary">Play</span></span></a></article>')
    own = ''.join(subject_card(g) for g in SUBJECT_GAMES)
    body = f'''<article class="games-page"><header class="games-head"><h1>Games</h1><p>Play on your own when you finish early, or play as a class on the big screen. No accounts or sign-in.</p></header>
<section aria-labelledby="g-own"><h2 id="g-own">Games for every subject</h2><p class="games-note">Each one works for one player or for 2 to 6 teams. Choose when the game opens.</p><div class="games-own">{own}</div></section>
<section class="games-review" aria-labelledby="g-rev"><h2 id="g-rev">Review games for any unit</h2><p class="games-note">Choose a subject or unit, then pick a game. The questions come from the lessons.</p>
<div class="games-pick"><label for="gp-unit">Questions about</label><select id="gp-unit">{opts}</select></div>
<h3 id="g-solo">Play on your own</h3><div class="games-class">{solo}</div>
<h3 id="g-class">Play as a class</h3><p class="games-note">One big screen runs the whole game. Students need no devices, accounts or sign-in.</p><div class="games-class">{cls}</div></section></article>
<script>(function(){{var s=document.getElementById('gp-unit'),q=new URLSearchParams(location.search).get('u');function go(){{document.querySelectorAll('.game-play:not(.game-own)').forEach(function(a){{var x=new URL(a.href);x.searchParams.set('u',s.value);a.href=x}})}}
if(q){{for(var i=0;i<s.options.length;i++)if(s.options[i].value===q)s.selectedIndex=i}}s.addEventListener('change',go);addEventListener('pageshow',go);go()}})()</script>'''
    b.page('games/index.html', 'Games', 'Free Grade 5 games for Math, Science, Social Studies, Language Arts and Life Skills. Play on your own or in teams as a whole class.',
           body, 'games', crumbs=[('Games', 'games/')], styles=('games.css',))
    print(f'Games: {sum(len(v["q"]) for v in banks.values())} questions in {len(banks)} banks')
