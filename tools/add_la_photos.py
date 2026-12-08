"""Add credited real photos (Wikimedia Commons, hotlinked) to a few LA lessons. Licences/credits read from the Commons API, Dec 2026. Safe to re-run."""
import json, os
def U(path): return 'https://upload.wikimedia.org/wikipedia/commons/' + path
def ph(src, w, h, alt, caption, credit, lic, fname, notice=None, pos='50% 50%'):
    d = {"src": src, "w": w, "h": h, "alt": alt, "caption": caption, "credit": credit, "license": lic, "page": 'https://commons.wikimedia.org/wiki/File:' + fname, "pos": pos}
    if notice: d["notice"] = notice
    return d
PHOTOS = {
 ('hatchet', 'chapters-6-10'): [ph(U('thumb/5/5d/North_American_porcupine_%28Erethizon_dorsatum_nigrescens%29_Yoho.jpg/960px-North_American_porcupine_%28Erethizon_dorsatum_nigrescens%29_Yoho.jpg'), 960, 640, 'A porcupine with long quills sitting in the grass', 'A North American porcupine in Yoho National Park, British Columbia.', 'Charles J. Sharp', 'CC BY-SA 4.0', 'North_American_porcupine_(Erethizon_dorsatum_nigrescens)_Yoho.jpg', 'About 30,000 quills cover its back. Look at how they lie flat until it is scared.')],
 ('hatchet', 'chapters-16-19'): [ph(U('thumb/f/f9/Edmonton_Tornado.jpg/960px-Edmonton_Tornado.jpg'), 960, 646, 'A dark funnel cloud touching down over an industrial area', 'The Edmonton tornado on July 31, 1987, at about 3 p.m. over east Edmonton.', 'Stevesimon1', 'CC BY-SA 4.0', 'Edmonton_Tornado.jpg', 'It was a real F4 tornado. Which part of the picture shows the funnel?')],
 ('hatchet', 'themes-and-final-project'): [ph(U('c/c1/Sled_dogs_-_2013_Iditarod_Ceremonial_Start.jpg'), 960, 669, 'Sled dogs in harnesses waiting to run', 'Sled dogs at the start of the Iditarod in Alaska, the race Gary Paulsen entered in 1983.', 'Frank Kovalchek', 'CC BY 2.0', 'Sled_dogs_-_2013_Iditarod_Ceremonial_Start.jpg')],
 ('wonder', 'parts-6-7-august-miranda'): [
   ph(U('0/08/Astronaut-chris-hadfield-space-station-command.jpg'), 800, 530, 'Two astronauts shaking hands on the International Space Station', 'Chris Hadfield (left) takes command of the International Space Station in 2013.', 'NASA-TV', 'Public domain', 'Astronaut-chris-hadfield-space-station-command.jpg')],
 ('tuck-everlasting', 'prologue-ch-1-3'): [ph(U('thumb/2/2b/The_great_Ferris_Wheel%2C_Midway_Plaisance%2C_Columbian_Exposition%2C_by_Kilburn%2C_B._W._%28Benjamin_West%29%2C_1827-1909.jpg/960px-The_great_Ferris_Wheel%2C_Midway_Plaisance%2C_Columbian_Exposition%2C_by_Kilburn%2C_B._W._%28Benjamin_West%29%2C_1827-1909.jpg'), 960, 490, 'An old black and white photo of the giant Ferris Wheel at the 1893 world’s fair', 'The great Ferris Wheel at the 1893 World’s Columbian Exposition in Chicago.', 'B. W. Kilburn', 'Public domain', 'The_great_Ferris_Wheel,_Midway_Plaisance,_Columbian_Exposition,_by_Kilburn,_B._W._(Benjamin_West),_1827-1909.jpg', 'Compare its size to the people and buildings around it.')],
 ('tuck-everlasting', 'ch-9-11-the-tuck-house'): [ph(U('thumb/d/d8/Papaver_Rhoeas_Far-gh_01.jpg/960px-Papaver_Rhoeas_Far-gh_01.jpg'), 960, 540, 'Bright red poppies in a field', 'Red corn poppies, the kind of flower that became the Canadian symbol of remembrance.', 'Far-gh', 'CC BY-SA 4.0', 'Papaver_Rhoeas_Far-gh_01.jpg')],
}
EXTRA_STORIES = {'real-winnie-the-bear': {"title": "How we know it is true", "dek": "This is not a legend. A soldier kept diaries, and a zoo kept a plaque.", "beats": [
  {"when": "1914\u201318", "title": "Six war diaries", "text": "Harry Colebourn wrote about Winnie in the diaries he kept during the war. For example, he wrote that on October 3, 1914, he and Winnie left Gasp\u00e9 Bay for England.", "where": "Quebec to England"},
  {"when": "1919", "title": "A plaque at the zoo", "text": "The London Zoo held a ceremony and put up a plaque saying that Colebourn had donated Winnie.", "where": "London, England"},
  {"when": "1934", "title": "Winnie\u2019s long life", "text": "Winnie lived at the London Zoo until she died in 1934. Many children, including Christopher Robin Milne, visited her."},
  {"when": "1992", "title": "A statue at home", "text": "A statue honouring Winnipeg the bear was unveiled at the Assiniboine Park Zoo in Winnipeg, the city she was named for.", "where": "Winnipeg, Manitoba"}],
  "sources": ["Wikipedia: Winnipeg (bear), Assiniboine Park Zoo, checked Dec 2026"]}}
# Portrait photos go inside the true story (portrait option from PR #81).
def sp(src, alt, caption, credit, lic, fname): return {"src": src, "alt": alt, "caption": caption, "credit": credit, "license": lic, "href": 'https://commons.wikimedia.org/wiki/File:' + fname, "portrait": True}
STORY_PHOTOS = {
 ('wonder', 'parts-6-7-august-miranda'): sp(U('thumb/0/02/Roberta_Bondar2.jpg/960px-Roberta_Bondar2.jpg'), 'Roberta Bondar in an orange space suit with a Canadian flag behind her', 'Dr. Roberta Bondar, Canada\u2019s first woman in space, before her 1992 flight.', 'JSC/NASA', 'Public domain', 'Roberta_Bondar2.jpg'),
 ('story-writing', 'real-winnie-the-bear'): sp(U('a/ac/Harry_Colebourne_and_Winnie.jpg'), 'An old photo of a soldier crouching beside a bear cub', 'Lieutenant Harry Colebourn with Winnie, the bear cub who inspired Winnie-the-Pooh.', 'Photographer unknown', 'Public domain', 'Harry_Colebourne_and_Winnie.jpg'),
 ('tuck-everlasting', 'ch-4-8-the-tucks'): sp(U('thumb/5/58/Big_bristlecone_pine_Pinus_longaeva.jpg/960px-Big_bristlecone_pine_Pinus_longaeva.jpg'), 'A twisted, ancient bristlecone pine with live and dead wood', 'A Great Basin bristlecone pine in California\u2019s White Mountains, near the Methuselah Trail. Some of these trees are almost 5,000 years old.', 'Dcrjsr', 'CC BY-SA 3.0', 'Big_bristlecone_pine_Pinus_longaeva.jpg'),
}
root = os.path.join(os.path.dirname(__file__), '..', 'content', 'units')
for uid in sorted({u for u, _ in list(PHOTOS) + list(STORY_PHOTOS)}):
    p = os.path.join(root, uid + '.json'); raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    ind = 2 if raw.startswith('{\n  "') else 1
    for (u, slug), items in PHOTOS.items():
        if u != uid: continue
        l = next(x for x in d['lessons'] if x['slug'] == slug); l['photos'] = items
    for (u, slug), photo in STORY_PHOTOS.items():
        if u == uid:
            l = next(x for x in d['lessons'] if x['slug'] == slug)
            if 'true_story' not in l: l['true_story'] = EXTRA_STORIES[slug]
            l['true_story']['photo'] = photo
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')
    print(uid, 'ok')
