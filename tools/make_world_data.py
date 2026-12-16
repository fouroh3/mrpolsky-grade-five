"""Write site/worlds/ancient-world/civdata.js for the Crossroads world.

It gathers what the unit already teaches so the world never drifts from the lessons:
  - the twelve Civilization files (content/units/ancient-civilizations.json -> files)
  - the people students can talk with (site/assets/units/ancient-civilizations/people/<slug>.json)
  - each lesson's video and Explore tool (shown inside the world)
  - each person's real photo, copied from content/photos/ into the world's img/ folder
Artifacts and the three guides below are written here. Every fact in them comes from the Civilization files.

Run:  python3 tools/make_world_data.py     (then python3 scripts/build.py)
"""
import hashlib, html, io, json, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'site/worlds/ancient-world'
PEOPLE = ROOT / 'site/assets/units/ancient-civilizations/people'
unit = json.loads((ROOT / 'content/units/ancient-civilizations.json').read_text())

# id, index of the Civilization file, short name, people (meet slugs without "meet-")
CIVS = [
    ('sumer', 0, 'Sumer', ['enheduanna', 'hammurabi']), ('egypt', 1, 'Egypt', ['hatshepsut']), ('indus', 2, 'Indus and India', ['bead-maker', 'ashoka']),
    ('china', 3, 'China', ['qin-shi-huang']), ('greece', 4, 'Greece', ['pericles']), ('rome', 5, 'Rome', ['terentius-neo', 'claudia-severa']),
    ('persia', 6, 'Persia', ['cyrus']), ('arabia', 7, 'Arabia', []), ('kush', 8, 'Kush', ['amanirenas']), ('axum', 9, 'Axum', []),
    ('mali', 10, 'Mali', ['mansa-musa']), ('benin', 11, 'Ife and Benin', []),
]

# A(id, name, model, colour, about, use label, what happens, effect)
def A(i, name, model, color, about, use, result, fx): return dict(id=i, name=name, model=model, color=color, about=about, use=use, result=result, fx=fx)
ARTIFACTS = {
 'sumer': [A('tablet', 'Clay tablet and reed', 'tablet', '#b98a5a', 'Scribes pressed a cut reed into wet clay. The wedge-shaped marks are called cuneiform.', 'Press the reed', 'You press rows of wedges into the clay. When it dries, your record can last for thousands of years.', 'marks'),
           A('sixty', 'Counting stones', 'tokens', '#d8c7a0', 'Sumerians counted in 60s.', 'Count to 60', '60 seconds in a minute. 60 minutes in an hour. You still count time the Sumerian way.', 'glow'),
           A('wheel', 'Solid wooden wheel', 'wheel', '#8a5a34', 'Some of the earliest known wheels come from Mesopotamia.', 'Roll it', 'It turns. Carts, potters and later chariots all began with this idea.', 'spin')],
 'egypt': [A('papyrus', 'Papyrus scroll', 'scroll', '#e6d6a4', 'Egyptians wrote in hieroglyphs on papyrus, a paper-like sheet made from river reeds.', 'Unroll it', 'Rows of picture signs appear. Papyrus was light and easy to carry, unlike stone.', 'marks'),
           A('calendar', 'Calendar stone', 'slab', '#cdb98a', "Egyptians made a 365-day calendar from the Nile's seasons.", 'Count the days', '365 days, built around the flood, the growing time and the harvest. Our year still has 365 days.', 'glow'),
           A('crown', "Pharaoh's crown", 'crown', '#e0a83c', 'Egypt was ruled by pharaohs, who were believed to be gods on Earth.', 'Lift it up', 'People bow. A pharaoh was seen as more than a king.', 'rise')],
 'indus': [A('seal', 'Carved stone seal', 'seal', '#d9d2c0', 'Indus traders used carved stone seals. Seals like these have been found as far away as Mesopotamia.', 'Stamp the clay', 'An animal and a row of signs appear. Nobody today can read the signs: the writing has never been decoded.', 'marks'),
           A('weights', 'Stone weights', 'weights', '#b9a98a', 'Indus cities used standard weights to trade.', 'Balance them', 'The pans sit level. The same weights in every city made trading fair.', 'glow'),
           A('brick', 'Standard brick', 'brick', '#b56f45', 'Cities like Mohenjo-daro had straight streets, covered drains and standard bricks.', 'Stack it', 'It fits perfectly. Every brick was made in the same proportions.', 'rise')],
 'china': [A('lodestone', 'Lodestone spoon', 'spoon', '#4a4038', 'People in ancient China used lodestone, a natural magnet, to find direction.', 'Spin it', 'It turns, slows and settles pointing the same way every time. That idea became the compass.', 'spin'),
           A('silk', 'Bolt of silk', 'cloth', '#c8323c', 'China invented silk cloth. Han China started the Silk Road trade.', 'Unfold it', 'Light, smooth and strong. Traders carried silk thousands of kilometres west.', 'rise'),
           A('soldier', 'Clay soldier', 'figure', '#a08268', 'The first emperor was buried with a whole army of life-size clay soldiers, thousands of them.', 'Look closely', 'Every face is different. The army stood hidden underground for more than 2,000 years.', 'glow')],
 'greece': [A('vote', 'Voting token', 'tokens', '#c9a45a', 'Athens invented democracy. Citizens voted, though only free men could be citizens.', 'Cast your vote', 'Your token drops in with the others. "Democracy" means "power of the people" in Greek.', 'glow'),
            A('mask', 'Theatre mask', 'mask', '#c8643c', 'Theatre is one of the legacies of ancient Greece.', 'Hold it up', 'Now the whole audience can see who you are playing. We still tell stories on a stage.', 'rise'),
            A('discus', 'Discus', 'disc', '#8d8a80', 'The Olympic Games began in ancient Greece.', 'Spin and throw', 'It sails away. The Games still bring people together today.', 'spin')],
 'rome': [A('road', 'Paving stone', 'slab', '#8d8a80', 'Rome built more than 80,000 km of stone roads.', 'Lay the stone', 'It locks in beside the others. Armies, traders and messages all moved along roads like this.', 'rise'),
          A('arch', 'Concrete arch', 'arch', '#cfc2a3', 'Romans used concrete to build arches and domes.', 'Test the arch', 'It holds. Arches let Romans build bridges, aqueducts and huge buildings.', 'glow'),
          A('water', 'Aqueduct channel', 'basin', '#a39c8d', 'Romans built long aqueducts.', 'Open the channel', 'Water runs in from far away. A city needs fresh water every day.', 'water')],
 'persia': [A('message', 'Royal Road message', 'scroll', '#e8dcc0', 'Persia built the Royal Road, with relay riders carrying messages.', 'Send the message', 'Rider after rider carries it on. About 2,500 km in roughly a week. Walking took about three months.', 'spin'),
            A('satrap', "Governor's seal", 'seal', '#6d28d9', 'The empire was split into provinces with governors, called satraps.', 'Seal the order', 'The order is official. One king could not be everywhere, so governors ruled each province for him.', 'marks'),
            A('map', 'Map of the empire', 'slab', '#d6c08a', 'The Persian Empire stretched from Egypt to India. Cyrus the Great let conquered peoples keep their customs.', 'Trace the edges', 'It was the biggest empire the world had seen yet. Alexander the Great conquered it in 330 BCE.', 'glow')],
 'arabia': [A('incense', 'Incense burner', 'bowl', '#a0522d', 'The Nabataeans grew rich guiding camel caravans carrying incense and spices.', 'Light it', 'Sweet smoke curls up. People far away paid a great deal for this.', 'smoke'),
            A('channel', 'Rain channel', 'basin', '#c96f5a', 'The people of Petra collected rainwater in hidden channels cut into the rock.', 'Pour in water', 'The water runs down the channel to a storage tank. That is how a city lived in the desert.', 'water'),
            A('algebra', 'Book of algebra', 'book', '#047857', 'Scholars in Baghdad translated and built on Greek, Persian and Indian ideas.', 'Open the book', 'The word "algebra" comes from the title of an Arabic book by al-Khwarizmi.', 'glow')],
 'kush': [A('bow', "Archer's bow", 'bow', '#7b4a2a', 'Kush was famous for its archers.', 'Draw the bow', 'The string hums. Kushite archers were known far beyond the Nile.', 'rise'),
          A('iron', 'Lump of iron', 'ingot', '#5a5a60', 'Kush was famous for gold and iron-making.', 'Strike it', 'Sparks fly. Iron made strong tools and weapons.', 'glow'),
          A('treaty', 'Treaty with Rome', 'scroll', '#e6d6a4', 'Powerful queens, called Kandake, led armies. Amanirenas was one of them.', 'Read it', 'Kush held off the Roman Empire and won a treaty with no tribute.', 'marks')],
 'axum': [A('coin', 'Gold coin', 'disc', '#e0a83c', 'Axum minted its own gold and silver coins.', 'Flip it', 'It rings on the stone. Having your own coins showed you were a real power in world trade.', 'spin'),
          A('stela', 'Model of a stela', 'stela', '#9a938a', 'Axum carved giant stone towers called stelae.', 'Raise it', 'Up it goes. The real ones were cut from single pieces of stone.', 'rise'),
          A('geez', "Ge'ez writing", 'tablet', '#cdb98a', "Ge'ez is one of Africa's oldest written languages.", 'Trace the letters', 'King Ezana made Axum an early Christian kingdom, around 330 CE.', 'marks')],
 'mali': [A('gold', 'Gold and salt', 'ingot', '#e0a83c', 'Ghana, Mali and Songhai grew rich by taxing the gold-and-salt trade across the Sahara.', 'Trade them', 'Gold goes north, salt comes south, and the ruler takes a tax each way.', 'glow'),
          A('book', 'Timbuktu manuscript', 'book', '#7b4a2a', 'Timbuktu became a centre of learning with libraries and universities.', 'Open it', 'Pages of careful handwriting. Manuscripts from Timbuktu survive today.', 'marks'),
          A('camel', 'Caravan bell', 'bell', '#c9a45a', "Mali's Mansa Musa made a famous trip to Mecca in 1324.", 'Ring it', 'He gave away so much gold on the way that it affected prices in Cairo.', 'spin')],
 'benin': [A('head', 'Brass head', 'head', '#b8862e', "Ife's artists made lifelike heads of copper and brass.", 'Turn it to the light', 'The face looks like a real person. This is some of the finest metal art in the world.', 'spin'),
           A('wax', 'Wax model', 'figure', '#e8d08a', 'Benin artists used the lost-wax method to cast detailed brass plaques.', 'Melt the wax', 'The wax runs out of the clay mould and hot brass is poured in to take its shape.', 'smoke'),
           A('wall', 'Basket of earth', 'bowl', '#8a5a34', 'Benin City was surrounded by huge earthen walls.', 'Add it to the wall', 'One basket at a time, people raised walls around the whole city.', 'rise')],
}

# Guides for the three districts with no Meet page. They are imagined and only say what the Civilization file says.
# Real objects: open-licensed 3D scans from the Smithsonian (Open Access, CC0). The files are in site/worlds/ancient-world/scans/
# (<part>.thumb.glb, 20,000 triangles, and <part>.glb, 150,000 triangles). Facts come from the museum records, checked Dec 16 2026.
def S(i, name, about, use, result, parts, size, turn, credit, source):
    return dict(id=i, name=name, model='scan', color='#ece6d8', about=about, use=use, result=result, fx='glow',
                scan=dict(id=i, parts=parts, size=size, turn=turn, credit=credit, licence='CC0', source=source))
SCANS = {
 'greece': S('kylix', 'Greek drinking cup (kylix)', 'This is a real cup from ancient Greece, scanned in 3D. It is about 2,800 years old. It is made of painted clay and is 22 cm wide.',
             'Hold it by the handles', 'A kylix has a wide, shallow bowl and two handles. Greeks usually drank wine mixed with water, and a cup like this was passed around at dinner parties.', ['kylix'], 0.62, 0.6,
             'Real object: kylix, Greece, about 800 BCE, gift of Ruth Vollmer. Cooper Hewitt, Smithsonian Design Museum. 3D scan from Smithsonian Open Access, public domain (CC0). Smaller copy for this site.',
             'https://collection.cooperhewitt.org/view/objects/asitem/id/147728'),
 'china': S('fangyi', 'Bronze wine vessel (fangyi)', 'This is a real bronze vessel from ancient China, scanned in 3D. It is about 3,100 years old and 35 cm tall. It held wine for ceremonies. Its sides show animal masks called taotie, snakes and birds.',
            'Read the inscription', 'Inside the vessel and inside its lid, 187 characters are cast into the bronze. They tell about three days of meetings and ceremonies held by the early Zhou rulers. It is one of the longest writings of its time.', ['fangyi-body', 'fangyi-lid'], 0.74, 0.4,
            'Real object: fangyi, China, about 1100 BCE (Western Zhou). Freer Gallery of Art, National Museum of Asian Art, Smithsonian. 3D scan from Smithsonian Open Access, public domain (CC0). Smaller copy for this site.',
            'https://asia.si.edu/object/F1930.54a-b/'),
}
for _cid, _s in SCANS.items(): ARTIFACTS[_cid].append(_s)

def G(slug, name, role, intro, qa): return dict(slug=slug, name=name, role=role, tagline=role, when='', place='', intro=intro, imagined=True, guide=True, ask=[dict(q=q, a=a, fact=f) for q, a, f in qa])
GUIDES = {
 'arabia': G('guide-arabia', 'A caravan guide of Petra', 'Imagined guide', 'This guide is imagined. Everything they say comes from what historians know about Petra and the caliphates.', [
    ('How did your people get rich in a desert?', 'We know the wells and the safe paths. We guide the camel caravans that carry incense and spices, and we are paid well for it.', 'The Nabataeans grew rich guiding camel caravans carrying incense and spices.'),
    ('Where does your water come from?', 'From the sky, when it comes. We cut channels in the rock to catch every drop of rain and lead it to our tanks.', 'They carved the city of Petra out of rose-red cliffs and collected rainwater in hidden channels.'),
    ('What came after Petra?', 'Long after my time, Arab-led caliphates built a huge empire that joined Africa, Asia and Europe. In Baghdad, scholars gathered the best ideas of many peoples.', 'Scholars in Baghdad translated and built on Greek, Persian and Indian ideas.')]),
 'axum': G('guide-axum', 'A harbour trader of Adulis', 'Imagined guide', 'This trader is imagined. Everything they say comes from what historians know about Axum.', [
    ('Who trades in your port?', 'Everyone. Ships come from Arabia and India, and goods go on to Rome. Axum sits in the middle and controls the trade.', 'Axum controlled trade between Africa, Arabia, India and Rome through the port of Adulis.'),
    ('Why do you make your own coins?', 'Gold and silver coins with our own king on them. Traders everywhere trust them, and they show that Axum is a great power.', 'Axum minted its own gold and silver coins.'),
    ('What are the tall stones for?', 'We call them stelae. Our carvers shape giant towers of stone to honour the great.', 'Axum carved giant stone towers called stelae.')]),
 'benin': G('guide-benin', 'A brass caster of Benin', 'Imagined guide', 'This artist is imagined. Everything they say comes from what historians know about Ife and Benin.', [
    ('How do you make a brass plaque?', 'First I shape it in wax and cover it in clay. When I heat it, the wax runs out. Then I pour hot brass into the space it left.', 'Artists used the lost-wax method to cast detailed brass plaques.'),
    ('Who rules here?', 'The Oba, our king. My work shows the story of his court.', 'Benin was ruled by a king called the Oba.'),
    ('What protects the city?', 'Great walls of earth, raised by many hands, all around Benin City.', 'Benin City was surrounded by huge earthen walls.')]),
}

def photo_for(slug):
    """Copy the person's real photo out of the repo's photo store (content/photos), if it is there."""
    lesson = next((l for l in unit['lessons'] if l['slug'] == 'meet-' + slug), None)
    ph = (lesson or {}).get('photos') or []
    if not ph: return None
    src = ph[0]['src']
    for u in (src, html.escape(src), html.escape(src, quote=True).replace('&#x27;', '&#x27;')):
        ext = Path(u.split('?')[0]).suffix.lower() or '.jpg'
        f = ROOT / 'content/photos' / (hashlib.sha1(u.encode()).hexdigest()[:12] + ext)
        if f.exists() and f.stat().st_size > 1000:
            from PIL import Image
            im = Image.open(f).convert('RGB'); im.thumbnail((720, 720))
            (OUT / 'img').mkdir(exist_ok=True); im.save(OUT / 'img' / f'{slug}.jpg', quality=80)
            return dict(src=f'img/{slug}.jpg', alt=ph[0].get('alt', ''), caption=ph[0].get('caption', ''), credit=ph[0].get('credit', ''), pos=(json.loads((PEOPLE / f'{slug}.json').read_text()).get('photo') or {}).get('pos', '50% 30%'))
    return None

def person(slug):
    p = json.loads((PEOPLE / f'{slug}.json').read_text())
    d = {k: p.get(k, '') for k in ('slug', 'name', 'role', 'tagline', 'when', 'place', 'intro', 'say')}
    d['imagined'] = bool(p.get('imagined')); d['ask'] = [dict(q=a['q'], a=a['a'], fact=a.get('fact', '')) for a in p['ask']]
    if p.get('dilemma'): d['dilemma'] = dict(q=p['dilemma']['q'], choices=[dict(text=c['text'], result=c['result']) for c in p['dilemma']['choices']], real=p['dilemma'].get('real', ''))
    d['photo'] = photo_for(slug)
    return d

by_slug = {l['slug']: l for l in unit['lessons']}
civs = []
for cid, i, short, people in CIVS:
    f = unit['files'][i]
    civs.append(dict(id=cid, short=short, name=f['name'], tag=f['tag'], accent=f['accent'], when=f['when'], where=f['where'], ideas=f['ideas'], wow=f['wow'], legacy=f['legacy'],
                     lessons=[dict(slug=s, title=by_slug[s]['title']) for s in f['lessons']], people=[person(s) for s in people] + ([GUIDES[cid]] if cid in GUIDES else []), artifacts=ARTIFACTS[cid]))
media = {}
for l in unit['lessons']:
    if l.get('person'): continue
    v, x = l.get('video') or {}, l.get('explore') or {}
    media[l['slug']] = dict(video=dict(id=v['id'], title=v['title'], channel=v.get('channel', ''), minutes=v.get('minutes')) if v.get('provider') == 'youtube' else None,
                            tool=dict(name=x['name'], query=x.get('query', ''), title=x.get('title', ''), height=x.get('height', 600)) if x.get('type') == 'interactive' else None)
js = ('// Made by tools/make_world_data.py from the unit content. Do not edit by hand.\n'
      f'export const CIVS = {json.dumps(civs, ensure_ascii=False, indent=1)};\n'
      f'export const MEDIA = {json.dumps(media, ensure_ascii=False, indent=1)};\n')
(OUT / 'civdata.js').write_text(js)
print(f'civdata.js: {len(civs)} civilizations, {sum(len(c["people"]) for c in civs)} people, {sum(len(c["artifacts"]) for c in civs)} artifacts, '
      f'{sum(1 for c in civs for p in c["people"] if p.get("photo"))} photos, {len(media)} lessons with media')
