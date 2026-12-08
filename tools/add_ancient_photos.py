"""Merge the credited photographs into the Ancient Civilizations lessons. Run: python3 tools/add_ancient_photos.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ancient_photos import PHOTOS
F = pathlib.Path(__file__).resolve().parent.parent / 'content/units/ancient-civilizations.json'
d = json.loads(F.read_text())
for l in d['lessons']:
    if l['slug'] in PHOTOS:
        l['photos'] = PHOTOS[l['slug']]
VIDEOS = {  # story video: one short, embeddable clip per story where a good one exists (all verified embeddable, Dec 8 2026)
    'what-is-a-civilization': dict(id='BV9t3Cp18Rc', title='The epic of Gilgamesh, the king who tried to conquer death', channel='TED-Ed', minutes=5, why='The poem from our story, told as an animated adventure about the king of Uruk.'),
    'history-detectives': dict(id='Z8dZSySRX_g', title='Why was the Rosetta Stone so important?', channel='TED-Ed', minutes=5, why='See how scholars used the Greek lines to crack the hieroglyphs.'),
    'latitude-and-longitude': dict(id='Mw30CgaXiQw', title="How Eratosthenes calculated the Earth's circumference", channel='Business Insider', minutes=2, why='A quick look at the stick-and-shadow trick, step by step.'),
    'rulers-and-power': dict(id='8bYRy_wZEJI', title="The pharaoh that wouldn't be forgotten", channel='TED-Ed', minutes=5, why="Hatshepsut's story, from the crown to the chiselled-out name."),
    'rise-and-fall-of-empires': dict(id='ylS_Uff2oMM', title='What happened to the lost Kingdom of Kush?', channel='TED-Ed', minutes=5, why='How Kush held off both Egypt and Rome, and what ended it.'),
    'ancient-ideas-we-still-use': dict(id='XNEHP6qFeCs', title='The machine that changed our understanding of human history', channel='TED-Ed', minutes=6, why='The Antikythera Mechanism, with an animation of how the gears worked.'),
}
for l in d['lessons']:
    if l['slug'] in VIDEOS and l.get('story'):
        l['story']['video'] = VIDEOS[l['slug']]
F.write_text(json.dumps(d, indent=1, ensure_ascii=False)); print(sum(len(v) for v in PHOTOS.values()), 'photos,', len(VIDEOS), 'story videos')
