"""Adds the Dec 10 chat characters (people_more.py) with credited head-centred photos, 'why' text and voices.
Idempotent. Run from repo root: python3 tools/meet/add_people_more.py"""
import json, pathlib, sys, urllib.parse
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parents[1]
from people_more import P
def ph(stem, title, alt, credit):
    return {'src': f'assets/units/la/meet/sq/{stem}.jpg', 'alt': alt, 'credit': credit + ', via Wikimedia Commons',
            'href': 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(title.replace(' ', '_'), safe="(),'!")}
PH = {
 'Grace Hopper': ph('hopper', 'Commodore Grace M. Hopper, USN (covered) head and shoulders crop.jpg', 'Grace Hopper in her Navy uniform and cap, in a portrait from 1984', 'James S. Davis, U.S. Navy, public domain'),
 'Rachel Carson': ph('carson', 'Rachel-Carson.jpg', 'Rachel Carson smiling, in a portrait from the 1940s', 'U.S. Fish and Wildlife Service, public domain'),
 'Benjamin Franklin': ph('bfranklin', 'Joseph Siffrein Duplessis - Benjamin Franklin - Google Art Project.jpg', 'Benjamin Franklin, a painting from about 1778', 'Joseph-Siffred Duplessis, painting, public domain'),
 'Simon Stevin': ph('stevin', 'Simon-stevin.jpeg', 'Simon Stevin, in an old painted portrait with a ruffled collar', 'Unknown artist, Leiden University Library, public domain'),
 'Ahmes': ph('papyrus', 'Rhind Mathematical Papyrus.jpg', 'Part of the Rhind Mathematical Papyrus, a scroll of maths problems copied by the scribe Ahmes', 'Rhind Mathematical Papyrus, British Museum, public domain. A photo of his scroll, since no picture of Ahmes exists'),
 'Fibonacci': ph('fibonacci', 'Leonardo Fibonacci.JPG', 'A marble statue of Fibonacci in a hood, made in 1863', 'Taty2007, statue by Giovanni Paganucci in Pisa, CC BY-SA 4.0. A statue, since no portrait made in his lifetime survives'),
 'Katherine Johnson': ph('kjohnson', 'Katherine Johnson 1983.jpg', 'Katherine Johnson in big glasses, in a NASA portrait from 1983', 'NASA, public domain'),
 'Florence Nightingale': ph('nightingale', 'Florence Nightingale (H Hering NPG x82368).jpg', 'Florence Nightingale in a lace cap, in a photo from the 1850s', 'Henry Hering, National Portrait Gallery, London, public domain'),
 'Blaise Pascal': ph('pascal', 'Blaise Pascal Versailles, circa 1690.JPG', 'Blaise Pascal, in a painted portrait', 'Unknown artist, painting, public domain'),
 'Pauline Johnson': ph('pjohnson', 'Tekahionwake ca 1895.jpg', 'Pauline Johnson in a side view, wearing her performance costume, about 1895', 'Cochran, about 1895, public domain'),
 'L. M. Montgomery': ph('montgomery', 'LMM signed photo.jpg', 'L. M. Montgomery in a hat and glasses, in a signed photo', 'Unknown photographer, public domain'),
 'Noah Webster': ph('webster', 'James Herring - Noah Webster - NPG.67.31 - National Portrait Gallery.jpg', 'Noah Webster seated at his desk, in a painting from about 1833', 'James Herring, National Portrait Gallery, public domain'),
 'Frederick Douglass': ph('douglass', 'Frederick Douglass (circa 1879) (cropped).jpg', 'Frederick Douglass, in a photograph from about 1879', 'George Kendall Warren, public domain'),
}
LOOK = {'Grace Hopper': ('f','elder'), 'Rachel Carson': ('f','adult'), 'Benjamin Franklin': ('m','elder'), 'Luke Howard': ('m','adult'), 'Ahmes': ('m','adult'),
 'Simon Stevin': ('m','adult'), 'Fibonacci': ('m','adult'), 'Katherine Johnson': ('f','adult'), 'Florence Nightingale': ('f','adult'), 'Blaise Pascal': ('m','adult'),
 'Pauline Johnson': ('f','adult'), 'L. M. Montgomery': ('f','adult'), 'Noah Webster': ('m','elder'), 'Frederick Douglass': ('m','adult')}
WHY = {
 'Grace Hopper': "Grace Hopper worked on some of the first big computers. In 1947 her team at Harvard found a moth stuck inside a computer and taped it into the logbook as the first actual bug found. People already used the word bug for a machine fault, but her story made debugging famous. She also helped create programming languages that use words close to English.",
 'Rachel Carson': "Rachel was a scientist who loved the sea. Her 1962 book Silent Spring explained how a chemical sprayed to kill insects could move up food chains and harm birds. It helped lead to new rules to protect nature. Food chains and webs are one of the big ideas in a wetland.",
 'Benjamin Franklin': "In 1752 Benjamin Franklin suggested that lightning is electricity, and he invented the lightning rod to carry it safely to the ground. Static electricity, such as a spark from a doorknob, is a small cousin of lightning. Never try his kite experiment. It is very dangerous.",
 'Luke Howard': "Luke Howard was a London chemist who loved watching clouds. In 1802 he gave clouds the Latin names scientists still use: cumulus, stratus and cirrus, and then nimbus for rain clouds. The names help us describe clouds the same way all over the world.",
 'Ahmes': "The Rhind Mathematical Papyrus is a scroll of 84 maths problems that a scribe named Ahmes copied about 3,500 years ago. It is one of the oldest maths books we have. Ancient Egyptians mostly wrote fractions with 1 on top, and the scroll shows how they shared things like bread fairly.",
 'Simon Stevin': "Simon Stevin was a Flemish mathematician. In 1585 he published a small book, De Thiende (The Tenth), showing how to use decimals for everyday sums. He pointed out that decimals would help people who work with money, measuring and surveying. The decimals you use every day grew from ideas like his.",
 'Fibonacci': "Leonardo of Pisa, known today as Fibonacci, learned the Hindu-Arabic numbers 0 to 9 from traders in North Africa. In 1202 he wrote Liber Abaci to teach them to European merchants. Place value and zero make these numbers far easier to work with than Roman numerals.",
 'Katherine Johnson': "Katherine Johnson worked at NASA's Langley center. She calculated flight paths by hand, including for Alan Shepard's flight in 1961. In 1962 astronaut John Glenn asked for her to check the computer's numbers before his orbit of Earth. In 2015 she received the Presidential Medal of Freedom.",
 'Florence Nightingale': "Florence Nightingale is famous as a nurse in the Crimean War (1853–1856). She was also a skilled statistician who used charts to show that many more soldiers died of disease than of wounds. In 1858 she became the first woman member of the Royal Statistical Society. Her graphs helped change hospitals.",
 'Blaise Pascal': "In 1654 Blaise Pascal and Pierre de Fermat wrote letters about how to share a pot fairly in a game that stopped early. Their ideas are seen as the start of probability, the maths of chance. Pascal also built a calculating machine when he was nineteen.",
 'Pauline Johnson': "E. Pauline Johnson (Tekahionwake) was born in 1861 on the Six Nations reserve near Brantford, Ontario. Her father was Mohawk and her mother was English. She became one of Canada's best-known poets and performers. Her poem The Song My Paddle Sings has a rhythm like a canoe paddle.",
 'L. M. Montgomery': "Lucy Maud Montgomery grew up in Prince Edward Island. Her first novel, Anne of Green Gables, came out in 1908 after several publishers turned it down. It is one of the most famous Canadian books ever. She is a great example of how to build a character readers love.",
 'Noah Webster': "Noah Webster was a teacher who published a dictionary of the American language in 1828. It had about 70,000 words. He also changed some spellings, like color and center. Canadians use a mix of British and American spelling, and that is why a dictionary is handy.",
 'Frederick Douglass': "Frederick Douglass was born enslaved in Maryland and escaped to freedom in 1838. He became one of the most powerful speakers and writers of his time. He used true stories, facts and strong arguments to persuade people to end slavery.",
}
def key(name, table): return next((k for k in table if name.startswith(k)), None)
added = 0
for unit, lesson, p in P:
    f = ROOT / 'content/units' / f'{unit}.json'
    raw = f.read_text(); d = json.loads(raw)
    lines = raw.split('\n'); ind = len(lines[1]) - len(lines[1].lstrip()); asc = '\\u' in raw
    l = next(x for x in d['lessons'] if (x.get('slug') or pathlib.Path(x.get('path', '')).stem) == lesson)
    m = l.setdefault('meet', [])
    p = dict(p); k = key(p['name'], PH)
    if k: p['photo'] = PH[k]
    p['why'] = {'text': WHY[key(p['name'], WHY)]}
    p['voice'] = dict(zip(('sex', 'age'), LOOK[key(p['name'], LOOK)]))
    i = next((i for i, x in enumerate(m) if x['name'] == p['name']), None)
    if i is None: m.append(p); added += 1
    else: m[i] = p
    f.write_text(json.dumps(d, ensure_ascii=asc, indent=ind) + ('\n' if raw.endswith('\n') else ''))
print('added', added)
