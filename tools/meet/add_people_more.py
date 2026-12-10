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
 'Beatrice Worsley': {'src': 'assets/units/la/meet/sq/worsley.jpg', 'alt': 'An illustration of Beatrice Worsley in round glasses, in purple and pink', 'credit': 'Illustration by Mia Yaguchi-Chow for the Museum of Toronto, The 52', 'href': 'https://museumoftoronto.com/digital-content/the-52_beatrice-worsley/'},
 'Gary Paulsen': {'src': 'assets/units/la/meet/sq/paulsen.jpg', 'alt': 'An imagined picture of Gary Paulsen, a white-bearded man in a cap and rain jacket on a forest road', 'credit': 'Illustration supplied by Mr. Polsky, an imagined likeness'},
 'Harry Colebourn': {'src': 'assets/units/la/meet/sq/colebourn.jpg', 'alt': 'Harry Colebourn in a Canadian army officer cap and uniform, in a colourised portrait', 'credit': 'Colourised portrait of Harry Colebourn supplied by Mr. Polsky (photogra-fix.com)', 'href': 'https://www.photogra-fix.com/post/2017/11/19/the-soldier-who-gave-the-world-winnie-the-pooh'},
 'Summer Dawson': {'src': 'assets/units/la/meet/sq/summer.jpg', 'alt': 'An imagined picture of Summer Dawson, a smiling girl with a purple headband and a pink cardigan', 'credit': 'Illustration made with AI for this site by Mr. Polsky'},
 'Julian Albans': {'src': 'assets/units/la/meet/sq/julian.jpg', 'alt': 'An imagined picture of Julian Albans, a boy with swept hair and a navy sweater over a white collar', 'credit': 'Illustration made with AI for this site by Mr. Polsky'},
 'Via Pullman': {'src': 'assets/units/la/meet/sq/via.jpg', 'alt': 'An imagined picture of Via Pullman, a girl with long dark hair and a green hoodie', 'credit': 'Illustration made with AI for this site by Mr. Polsky'},
 'Nellie McClung': {'src': 'assets/units/la/meet/sq/mcclung.jpg', 'alt': 'Nellie McClung seated in a dark lace dress and pearls, around 1910', 'credit': 'Photograph supplied by Mr. Polsky (original photograph, about 1910s; licence to be confirmed)'},
 'Emily Murphy': {'src': 'assets/units/la/meet/sq/murphy.jpg', 'alt': 'Emily Murphy in a lace dress with a medal and a feathered shoulder, around 1910s', 'credit': 'Photograph supplied by Mr. Polsky (historical photograph; licence to be confirmed)'},
 'Tommy Douglas': {'src': 'assets/units/la/meet/sq/tdouglas.jpg', 'alt': 'Tommy Douglas in round glasses and a suit, in a black and white studio portrait', 'credit': 'Photograph supplied by Mr. Polsky (historical photograph; licence to be confirmed)'},
 'Anne Shirley': {'src': 'assets/units/la/meet/sq/anne.jpg', 'alt': 'An imagined picture of Anne Shirley, a smiling girl with freckles and two long red braids', 'credit': 'Illustration made with AI for this site by Mr. Polsky'},
 'Mae Tuck': {'src': 'assets/units/la/meet/sq/maetuck.jpg', 'alt': 'An imagined picture of Mae Tuck, a kind woman in a worn straw hat and a patched dress', 'credit': 'Illustration made with AI for this site by Mr. Polsky'},
 'The Man in the Yellow Suit': {'src': 'assets/units/la/meet/sq/yellowsuit.jpg', 'alt': 'An imagined picture of the Man in the Yellow Suit, a thin man with a moustache, a yellow suit and a dark bow tie', 'credit': 'Illustration made with AI for this site by Mr. Polsky'},
 'Elsie MacGill': ph('macgill', 'Elsie macgill.jpg', 'Elsie MacGill with round glasses, in a portrait from the 1940s', 'Elsie Gregory MacGill, Library and Archives Canada, public domain'),
 'Farley Mowat': ph('mowat', 'Farley Mowat 1993.jpg', 'Farley Mowat smiling, with a white beard, in 1993', 'Belleville Intelligencer, CC0'),
 'Ernest Thompson Seton': ph('seton', 'Ernest Thompson Seton, head-and-shoulders portrait, facing slightly left LCCN91784656 (cropped).jpg', 'Ernest Thompson Seton, a young man with dark curly hair and a moustache', 'Library of Congress, public domain'),
 'Alexander Graham Bell': ph('bell', 'Alexander Graham Bell 1895 NPG 77 363.jpg', 'Alexander Graham Bell with a full beard, in a portrait from 1895', 'National Portrait Gallery, Smithsonian, CC0'),
 'Reginald Fessenden': ph('fessenden', 'Fessenden.JPG', 'Reginald Fessenden in round glasses, with a beard', 'Unknown photographer, public domain'),
 'Thomas': ph('willson', 'Thomas Leopold Willson.jpg', 'Thomas Willson in a dark suit, in a portrait from about 1900', 'Unknown photographer, public domain'),
}
LOOK = { 'Tommy Douglas': ('m','adult'), 'Emily Murphy': ('f','adult'), 'Nellie McClung': ('f','adult'), 'Anne Shirley': ('f','child'), 'The Man in the Yellow Suit': ('m','adult'), 'Mae Tuck': ('f','adult'), 'Via Pullman': ('f','adult'), 'Julian Albans': ('m','child'), 'Summer Dawson': ('f','child'), 'Harry Colebourn': ('m','adult'), 'Gary Paulsen': ('m','elder'), 'Beatrice Worsley': ('f','adult'), 'Elsie MacGill': ('f','adult'), 'Farley Mowat': ('m','adult'), 'Ernest Thompson Seton': ('m','adult'), 'Alexander Graham Bell': ('m','elder'), 'Reginald Fessenden': ('m','adult'), 'Thomas': ('m','adult'),
 'Grace Hopper': ('f','elder'), 'Rachel Carson': ('f','adult'), 'Benjamin Franklin': ('m','elder'), 'Luke Howard': ('m','adult'), 'Ahmes': ('m','adult'),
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
 'Elsie MacGill': 'Elsie MacGill was the first woman in Canada to earn an electrical engineering degree (1927). In World War II she was chief aeronautical engineer at a factory in Fort William, Ontario, that built Hawker Hurricane fighter planes, and people called her the Queen of the Hurricanes. Her work is a great example of the design cycle: plan, build, test and improve.',
 'Farley Mowat': 'Farley Mowat was a Canadian author who wrote about the North and its wildlife. In 1947 he worked for the Canadian Wildlife Service studying wolves, and he wrote about it in Never Cry Wolf. His books are told as stories, so scientists check some of the details. His work helped many people think of wolves as part of a food web, not just as villains.',
 'Ernest Thompson Seton': 'Ernest Thompson Seton was a naturalist, artist and writer who grew up in Ontario and lived for years in Manitoba. His 1898 book Wild Animals I Have Known told true-to-life animal stories and made many readers care about wildlife. He believed in learning by watching animals closely, and he helped start the Boy Scouts of America.',
 'Alexander Graham Bell': 'Alexander Graham Bell was born in Scotland and moved to Brantford, Ontario, with his family in 1870. He taught deaf students, and in 1876 he received a patent for the telephone. The telephone uses electric current that changes with the sound of a voice, so it needs a complete circuit. Bell spent many summers at Baddeck, Nova Scotia.',
 'Reginald Fessenden': 'Reginald Fessenden was born in Quebec in 1866. On December 23, 1900, he sent a human voice by radio waves over about a mile, a first in history. Radio waves carry energy through the air with no wire. Radio changes electrical energy into waves and back again, so it is a great example of energy changing form.',
 'Thomas': 'Thomas Willson was a Canadian inventor. In 1892 he discovered how to make calcium carbide in an electric furnace. Carbide plus water makes acetylene gas, which gave bright light and later fuelled welding torches. His plants used electricity made from waterfalls, a renewable energy source.',
 'Beatrice Worsley': "Beatrice Worsley is recognized as Canada's first female computer scientist. In 1952 she operated FERUT, the first electronic computer in Canada, at the University of Toronto. She helped teach people how to use it, and her team wrote a programming language called Transcode. In 2014 she received a Lifetime Achievement Award from the Canadian Association of Computer Science.",
 'Gary Paulsen': "Gary Paulsen (1939 to 2021) wrote Hatchet in 1987. It is a story about a boy who survives alone in the wilderness after a plane crash. Paulsen spent much of his life outdoors, ran the Iditarod sled-dog race and wrote close to 200 books. He often said that a librarian who gave him a library card changed his life.",
 'Harry Colebourn': "Harry Colebourn was a Canadian army veterinarian from Winnipeg. On August 24, 1914, he bought a black bear cub at White River, Ontario, and named her Winnipeg. He left her at the London Zoo when he went to the war in France. A boy named Christopher Robin Milne loved her, and his father A. A. Milne wrote the Winnie-the-Pooh stories.",
 'Summer Dawson': ("Why this story matters here", "Summer is a character in Wonder, a novel by R. J. Palacio. She sits with August Pullman at lunch when he is alone, and over time she becomes a true friend. Her chapters show that kindness is a choice that anyone can make."),
 'Julian Albans': ("Why this story matters here", "Julian is a character in Wonder, a novel by R. J. Palacio. He is one of the classmates chosen to welcome August, and he treats August unkindly. The novel is told by several narrators, and readers can think about why people hurt others and what it takes to choose kindness instead."),
 'Via Pullman': ("Why this story matters here", "Via is a character in Wonder, a novel by R. J. Palacio. She is August's older sister, and she has her own chapters. Through her, readers see what it is like to love someone very much while also wanting to be noticed yourself."),
 'Nellie McClung': ("Why she is here", "Nellie McClung used speeches, books and a funny play to help win women the vote. She is a great example of an informed citizen who spoke up, and who showed that a clear, brave voice can change the rules."),
 'Emily Murphy': ("Why she is here", "Emily Murphy was a judge in Alberta and one of the Famous Five. Her fight to have women counted as persons shows how courts and governments work, and how a citizen can use them to make a fairer rule."),
 'Tommy Douglas': ("Why he is here", "Tommy Douglas helped build public health care because he believed neighbours should look after each other. His story shows a citizen and leader using shared effort to help everyone, which is what this lesson is about."),
 'Anne Shirley': ("Why this story matters here", "Anne is the heart of Anne of Green Gables, a Canadian novel by L. M. Montgomery. Book clubs love her because she feels everything strongly and says so. Readers can practise spotting a character's feelings, and then explain why they think so."),
 'Mae Tuck': ("Why this story matters here", "Mae is a character in Tuck Everlasting, a novel by Natalie Babbitt. She and her family drank from a magical spring, and they never grow older. Through her, readers ask a big question: would living forever be a gift, or a burden?"),
 'The Man in the Yellow Suit': ("Why this story matters here", "The Man in the Yellow Suit is a character in Tuck Everlasting, a novel by Natalie Babbitt. He wants to use the Tucks' secret to make money. Readers can think about how a person can be charming and still be selfish, and how to tell the difference."),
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
    v = WHY[key(p['name'], WHY)]; p['why'] = {'text': v[1], 'title': v[0]} if isinstance(v, tuple) else {'text': v}
    p['voice'] = dict(zip(('sex', 'age'), LOOK[key(p['name'], LOOK)]))
    i = next((i for i, x in enumerate(m) if x['name'] == p['name']), None)
    if i is None: m.append(p); added += 1
    else: m[i] = p
    f.write_text(json.dumps(d, ensure_ascii=asc, indent=ind) + ('\n' if raw.endswith('\n') else ''))
print('added', added)
