"""Merge stories, 'Did you know?' cards and extra extensions into content/units/ancient-civilizations.json (idempotent).
Run: python3 tools/add_ancient_stories.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ancient_stories import STORIES, WOW

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / 'content/units/ancient-civilizations.json'
d = json.loads(F.read_text())

DIG = {  # extra optional "If you're curious" paths, by lesson slug (title, text)
    'what-is-a-civilization': [
        ('Is "civilization" a fair word?', 'Historians use it for societies with cities, writing and rulers. But people without big cities, like many First Nations in what is now Canada, had rich laws, art and science too. What other word could you use?'),
        ('Plan your own city', 'You are the first mayor of a new city. List the seven jobs you would need filled first. Which could you skip? Which would you never skip?'),
    ],
    'history-detectives': [
        ('Be a source detective', 'Find an object at home that is 20 or more years old. What can it tell you about the person who made it or used it? What can it NOT tell you?'),
        ('Why would anyone lie in a source?', 'Rulers carved victories into stone, and sometimes made them bigger than they were. How could a historian check? (Hint: find a second source from the other side.)'),
    ],
    'rivers-and-coasts': [
        ('What if the river changes course?', 'Rivers move. The Indus and the Yellow River shifted their paths over time, and cities that depended on them had to move or fail. Why might a changing river be worse than a flood?'),
        ('Rivers close to home', 'Alberta\'s cities, like Edmonton and Calgary, also sit on rivers. Find the river for your town. What did it give the first people there?'),
    ],
    'latitude-and-longitude': [
        ('Try the shadow trick', 'On a sunny day, push a stick straight into the ground. Mark the end of its shadow every hour. When is the shadow shortest? That is solar noon, the same moment Eratosthenes used.'),
        ('Why do days get longer in summer?', 'The farther from the equator you are, the bigger the difference between summer and winter daylight. Edmonton has about 17 hours of daylight in June. Why would Egypt, nearer the equator, have fewer?'),
    ],
    'environment-and-change': [
        ('Read the eyewitness', 'Pliny the Younger described the eruption in a letter he wrote years later. He was about 17. What details would a teenager notice that an adult might not?'),
        ('Nature and people together', 'Draw a cause-and-effect chain: a drought hits, crops fail, then what? Add three more links. How could a government make it better or worse?'),
    ],
    'farms-to-cities': [
        ('Specialist or jack-of-all-trades?', 'List every job you did today (cooking, cleaning, learning...). Which would a specialist do for you in a city? What do you gain, and what do you lose?'),
        ('Why count in 60s?', 'Sumerians counted in groups of 60, which is why a clock has 60 minutes and a circle has 360 degrees. Why is 60 handy? (Hint: it divides by 2, 3, 4, 5, 6, 10, 12, 15, 20 and 30.)'),
    ],
    'markets-money-and-taxes': [
        ('What makes good money?', 'Think of the traits: easy to carry, hard to fake, lasts a long time, everyone wants it. Why were shells, silver and coins all used? What about a cow?'),
        ('Follow the tax', 'Look at a receipt from a store. Find the tax. Where do you think it goes? List three public things in your town that taxes pay for.'),
    ],
    'trade-routes': [
        ('Pack a camel', 'You are a trader going from China to Rome. What would you pack to sell, and what would you want to bring back? What might go wrong on the way?'),
        ('Trade and disease', 'Along with silk and ideas, diseases travelled the long routes too. Why did connected places share germs more easily? What can we do today to slow that down?'),
    ],
    'rulers-and-power': [
        ('Compare: ruler by gods or by laws?', 'Hammurabi had laws carved on a stone so people could see them. Why might a ruler want everyone to know the rules? Why might he not?'),
        ('Statues and propaganda', 'Rulers used statues, temples and carvings to look powerful. What does a leader do today to show they are strong? Who decides what we see?'),
    ],
    'social-classes': [
        ('Walk in their sandals', 'Pick one person in the pyramid: a farmer, a scribe, a priest, a servant. Write three sentences about their morning. What do they worry about? Who do they depend on?'),
        ('Fair or unfair?', 'Many ancient societies had enslaved people. Why do we call that unfair today? How could a historian learn about enslaved people\'s lives if they left few words themselves?'),
    ],
    'rise-and-fall-of-empires': [
        ('Pick a cause', 'Rome faced bad money, civil wars, invasions and huge costs. Rank them: which was the biggest problem, and why? Compare with a friend: did you pick the same?'),
        ('A fall is not the end', 'When an empire falls, people do not vanish. Rome\'s language became French, Spanish and Italian. What other things outlive an empire?'),
    ],
    'ancient-ideas-we-still-use': [
        ('Count the legacies', 'Spend a day spotting ancient ideas: letters, clocks, arches, laws, sports, a vote at school. Keep a tally. Which civilization gave you the most?'),
        ('Whose ideas are missing?', 'Many ideas, like zero, paper and algebra, travelled from India, China and the Arab world to Europe. Why might they be missed in some books?'),
    ],
}

by = {l['slug']: l for l in d['lessons']}
for slug, st in STORIES.items():
    l = by[slug]
    l['story'] = st
    l['wow'] = [{'q': q, 'a': a} for q, a in WOW[slug]]
    have = {x['title'] for x in l.get('dig_deeper', [])}
    for t, txt in DIG[slug]:
        if t not in have:
            l.setdefault('dig_deeper', []).append({'title': t, 'text': txt})

F.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print('stories:', len(STORIES), 'lessons with wow:', sum(1 for l in d['lessons'] if l.get('wow')))
