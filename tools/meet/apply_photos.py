"""Give every hiStories and Regions 'Meet the people' card a real, credited Wikimedia Commons photo.
People photos only where an open licence is confirmed (all checked on the Commons file pages, Dec 9 2026).
Where no open photo of the person exists, the card shows a real photo of their place or work, and the credit says so.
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
 'A railway worker in the BC mountains': ph('Chinese at work on C.P.R. (Canadian Pacific Railway) in Mountains, 1884.jpg', 760, 'Chinese workers building the Canadian Pacific Railway through the mountains, 1884', 'Library and Archives Canada, CC BY 2.0', place=True),
 'Jerry Potts': ph('JerryPotts.jpg', 256, 'Jerry Potts, standing, wearing a buckskin jacket and holding a rifle', 'Published 1913, public domain', narrow=True),
 'Charles Ora Card': ph('Charles Ora Card.jpg', 412, 'Charles Ora Card, a man with a long white beard', 'Andrew Jenson, public domain', narrow=True),
 'George Pocaterra': ph('Highwood River AB.JPG', 4000, 'The Highwood River in the Alberta foothills, with mountains behind', 'Wheateater, public domain', place=True),
 'Jimmie Condon': ph('Looking east, at a streetcar, on 8th Avenue W, at Centre Street, Calgary, 1912.jpg', 1200, 'Eighth Avenue in Calgary in 1912, with a streetcar, shops and people in the street', 'Unknown photographer, public domain', place=True),
 'Josef and Endre Csavossy': ph('Cochrane Alberta The Bow river from the east bridge (11390682396).jpg', 5184, 'The Bow River at Cochrane, Alberta, in winter', 'Photo by "Thank you for visiting my page from Canada", CC BY 2.0', place=True),
 'Wong Yet': ph('Alberta mainstreet Olds 033.jpg', 1600, 'The main street of Olds, Alberta, today', 'Public domain', place=True),
 'Emily Murphy': ph('Emily Murphy c1917.jpeg', 2700, 'Emily Murphy in a portrait from the 1910s', 'Unknown photographer, public domain'),
 'Nellie McClung': ph('Nellie McClung, circa 1930.jpg', 842, 'Nellie McClung wearing a hat, in a portrait from the 1910s', 'Glenbow Museum Archives, public domain'),
 'Louise McKinney': ph('Louise McKinney 1917.jpeg', 2627, 'Louise McKinney in a portrait taken in Edmonton in 1917', 'Bridgman, Edmonton, 1917, public domain'),
 'Irene Parlby': ph('Portrait of Mrs. Irene Parlby, c.1928. Na-2204-12os.jpg', 831, 'Irene Parlby in a portrait from about 1928', 'Vaughan, Glenbow Museum Archives, public domain'),
 'Henrietta Muir Edwards': ph('Henrietta Edwards.jpg', 818, 'Henrietta Muir Edwards, an older woman smiling, in a portrait from about 1930', 'Library and Archives Canada, public domain'),
}
G = {
 'Dani': ph("Elk Banff National Park.jpg", 3504, 'An elk standing near a road at dusk in Banff National Park', 'Naturedata, CC0', place=True),
 'Sam': ph("Peter's Upick, Vernon (48167844271).jpg", 5760, 'Ripe red cherries hanging on a tree in an orchard in Vernon, British Columbia', 'GoToVan, CC BY 2.0', place=True),
 'Jordan': ph('Harvesting 2 (8032913111).jpg', 2552, 'Combines harvesting a crop on the Prairies, seen from a train', 'Tony Hisgett, CC BY 2.0', place=True),
 'Kiona': ph('Dinosaur preparation.jpg', 3128, 'Two fossil preparators fitting pieces of a dinosaur skull together in a lab', 'Brett Neilson, CC BY 2.0', place=True),
 'Marc': ph('Nickel Rim South mine.JPG', 1389, 'The Nickel Rim South mine buildings near Sudbury, Ontario', 'P199, CC BY-SA 3.0', place=True),
 'Ines': ph('Welland Canal Lock 7.jpg', 3072, 'Welland Canal Lock 7 at Thorold, Ontario', 'Gogerr, CC BY-SA 4.0', place=True),
 'Étienne': ph('Cows on a farm - by Eric Dufresne.jpg', 640, 'Dairy cows in a barn', 'Eric Dufresne, CC BY 2.0', place=True),
 'Mel': ph("Lobster Boat in Hackett's Cove, Nova Scotia, in 2014 (12121272074).jpg", 3872, "A lobster boat in Hackett's Cove, Nova Scotia", 'Paul from Hacketts Cove, CC BY 2.0', place=True),
 'Jules': ph('NB - Hopewell Rocks1.jpg', 2412, 'The Hopewell Rocks standing on the ocean floor at low tide in the Bay of Fundy', 'Wladyslaw, CC BY-SA 3.0', place=True),
 'Elisapee': ph('Iqaluit, Nunavut.jpg', 3228, 'The town of Iqaluit, Nunavut, seen from above', 'Quintin Soloviev, CC BY 4.0', place=True),
 'Mathew': ph('Cambridge Bay, Nunavut aerial view.jpg', 4808, 'Cambridge Bay, Nunavut, in winter, seen from the air', 'Quintin Soloviev, CC BY 4.0', place=True),
}
def run(fn, table, ind, nl):
    p = R / 'content/units' / fn; d = json.loads(p.read_text()); n = 0
    for l in d['lessons']:
        for c in l.get('meet') or []:
            if isinstance(c, dict) and c['name'] in table:
                c['photo'] = table[c['name']]; c.pop('portrait', None); n += 1
    p.write_text(json.dumps(d, indent=ind, ensure_ascii=False) + ('\n' if nl else '')); print(fn, n)
run('stories-of-canada.json', H, 1, False)
run('regions-of-canada.json', G, 2, True)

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
