"""Real, credited Wikimedia Commons photos for 'Meet the people'.
- Famous Five cards: public-domain archive portraits (replace the famous5.ca images, licence unconfirmed).
- Ancient Civilizations explorer: museum photos of each person's bust, relief, statue or object.
Daniel's own choices from PR #184 (AI illustrations, Booster Club, Glenbow, Commons Card photo) are left untouched.
Every file was opened on Commons, licence and author read, and the picture looked at (Dec 9 2026).
Run: python3 tools/meet/apply_photos.py"""
import json, pathlib, urllib.parse
R = pathlib.Path(__file__).resolve().parents[2]
def ph(title, w, alt, credit, narrow=False, place=False):
    f = title.replace(' ', '_')
    src = 'https://commons.wikimedia.org/wiki/Special:FilePath/' + urllib.parse.quote(f, safe="(),'!") + ('' if narrow else '?width=500')
    d = {'src': src, 'alt': alt, 'credit': credit + ('. Photo of the place, not the person' if place else '') + ', via Wikimedia Commons',
            'href': 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(f, safe="(),'!")}
    if place: d['place'] = True
    return d
PD = 'Public domain'
H = {
 'Emily Murphy': ph('Emily Murphy c1917.jpeg', 2700, 'Emily Murphy in a portrait from the 1910s', 'Unknown photographer, public domain'),
 'Nellie McClung': ph('Nellie McClung, circa 1930.jpg', 842, 'Nellie McClung wearing a hat, in a portrait from the 1910s', 'Glenbow Museum Archives, public domain'),
 'Louise McKinney': ph('Louise McKinney 1917.jpeg', 2627, 'Louise McKinney in a portrait taken in Edmonton in 1917', 'Bridgman, Edmonton, 1917, public domain'),
 'Irene Parlby': ph('Portrait of Mrs. Irene Parlby, c.1928. Na-2204-12os.jpg', 831, 'Irene Parlby in a portrait from about 1928', 'Vaughan, Glenbow Museum Archives, public domain'),
 'Henrietta Muir Edwards': ph('Henrietta Edwards.jpg', 818, 'Henrietta Muir Edwards, an older woman smiling, in a portrait from about 1930', 'Library and Archives Canada, public domain'),
}
def run(fn, table, ind, nl):
    p = R / 'content/units' / fn; d = json.loads(p.read_text()); n = 0
    for l in d['lessons']:
        for c in l.get('meet') or []:
            if isinstance(c, dict) and c['name'] in table:
                c['photo'] = table[c['name']]; n += 1
    p.write_text(json.dumps(d, indent=ind, ensure_ascii=False) + ('\n' if nl else '')); print(fn, n)
run('stories-of-canada.json', H, 1, False)

# ---- Ancient Civilizations explorer (site/assets/units/ancient-civilizations/people) ----
import sys
sys.path.insert(0, str(R / 'tools/photos/picks'))
import ac_meet
PEOPLE = R / 'site/assets/units/ancient-civilizations/people'
OVERRIDE = {  # better picture of the person than the earlier lesson photo
 'hatshepsut': dict(file='Large Kneeling Statue of Hatshepsut MET DP117949.jpg', credit='The Metropolitan Museum of Art', license='CC0',
   alt='A granite statue of Hatshepsut kneeling, with the royal head cloth and a calm face', caption='A statue of Hatshepsut from her temple, now in the Metropolitan Museum of Art in New York.', pos='50% 25%'),
}
def apply_ancient():
    n = 0
    idx = json.loads((PEOPLE / 'people.json').read_text())
    for slug in [p['slug'] for p in idx]:
        k = ac_meet.P.get('meet-' + slug, [None])[0]
        k = OVERRIDE.get(slug, k)
        if not k: print('no photo for', slug); continue
        f = k['file'].replace(' ', '_')
        q = urllib.parse.quote(f, safe="(),'!")
        photo = {'src': 'https://commons.wikimedia.org/wiki/Special:FilePath/' + q + '?width=960', 'alt': k['alt'], 'caption': k['caption'],
                 'credit': f"{k['credit']}, {k['license']}, via Wikimedia Commons", 'href': 'https://commons.wikimedia.org/wiki/File:' + q, 'pos': k.get('pos', '50% 40%')}
        for fp in (PEOPLE / f'{slug}.json',):
            d = json.loads(fp.read_text()); d['photo'] = photo; fp.write_text(json.dumps(d, indent=1, ensure_ascii=False))
        for e in idx:
            if e['slug'] == slug: e['photo'] = photo
        n += 1
    (PEOPLE / 'people.json').write_text(json.dumps(idx, indent=1, ensure_ascii=False)); print('ancient', n)
apply_ancient()
