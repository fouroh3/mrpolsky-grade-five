"""Adds the three Indigenous-perspectives lessons to content/units/informed-citizenship.json (idempotent) and the
Ancient Civilizations bridge. Run from the repo root: python3 tools/add_ic_indigenous.py"""
import json, re, sys
sys.path.insert(0, 'tools')
from ic_indigenous_lessons import LESSONS, q

IC = 'content/units/informed-citizenship.json'
AC = 'content/units/ancient-civilizations.json'
d = json.load(open(IC))

have = {l['slug'] for l in d['lessons']}
old = [l for l in d['lessons'] if l['slug'] not in {n['slug'] for n in LESSONS}]
new = [dict(l) for l in LESSONS]
i = next(k for k, l in enumerate(old) if l['slug'] == 'empathy') + 1
lessons = old[:i] + new + old[i:]
d['lessons'] = lessons

# "Lesson N of 12" for the old lessons
total = len(lessons)
for n, l in enumerate(lessons, 1):
    bp = l.get('big_picture') or {}
    if bp.get('fits'):
        bp['fits'] = re.sub(r'^Lesson \d+ of \d+\.', f'Lesson {n} of {total}.', bp['fits'])

# groups: a fourth group between "Understand your community" and "Take action"
groups = [g for g in d['lesson_groups'] if g['title'] != 'Many voices, many stories']
g = {'title': 'Many voices, many stories', 'text': 'Listen to Indigenous voices: who they are, the Métis, and the truth about residential schools.',
     'lessons': [l['slug'] for l in LESSONS]}
at = next(k for k, x in enumerate(groups) if x['title'] == 'Take action')
d['lesson_groups'] = groups[:at] + [g] + groups[at:]

goal = 'I can explain why listening to Indigenous voices helps me understand Canada, and name one respectful way to learn and act.'
if goal not in d['goals']:
    d['goals'].insert(6, goal)

rev = [
    q('Which treaties cover Alberta?', ['Treaties 6, 7 and 8', 'Treaties 1, 2 and 3', 'None'], 0, 'Alberta is covered by Treaties 6, 7 and 8.',
      {1: 'Those treaties are mostly in Manitoba and Ontario.', 2: 'Alberta is covered by three treaties.'}),
    q('What is special about Alberta’s Métis Settlements?', ['Alberta is the only province with a recognized Métis land base', 'They are Alberta’s biggest cities', 'They are in the Arctic'], 0,
      'Alberta has eight Métis Settlements.', {1: 'They are communities, not big cities.', 2: 'They are in the north and centre of Alberta.'}),
    q('Why do people wear orange on September 30?', ['To honour residential school survivors and remember the children', 'It is a team colour', 'It is a fall colour'], 0,
      'Orange Shirt Day honours survivors and remembers the children.', {1: 'It is not a team colour.', 2: 'It is not about the season.'}),
]
qs = {x['q'] for x in d['hub_review']}
d['hub_review'] += [x for x in rev if x['q'] not in qs]

d['description'] = d['description'].replace('empathy and taking action.', 'empathy, Indigenous voices and taking action.') if 'Indigenous voices' not in d['description'] else d['description']
json.dump(d, open(IC, 'w'), indent=1, ensure_ascii=False)

# Ancient Civilizations bridge: one curious card in two lessons
a = json.load(open(AC))
card = {'title': 'Civilizations without big cities',
        'text': 'This unit looks at civilizations with big cities and written records. But Indigenous peoples in what is now Canada also had laws, governments, science and trade, and they kept their history by telling it. Whose stories did the ancient world write down, and whose did it not?',
        'href': '../informed-citizenship/indigenous-voices.html', 'link_text': 'Listen to Indigenous voices'}
for l in a['lessons']:
    if l['slug'] in ('what-is-a-civilization', 'ancient-ideas-we-still-use'):
        dd = [x for x in l.get('dig_deeper', []) if x['title'] != card['title']]
        l['dig_deeper'] = dd + [card]
json.dump(a, open(AC, 'w'), indent=1, ensure_ascii=False)
print('IC lessons:', len(d['lessons']), 'groups:', [x['title'] for x in d['lesson_groups']])
