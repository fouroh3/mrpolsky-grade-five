"""One real, openly licensed photo per selected science story (hotlinked from Wikimedia Commons; licences checked via the Commons API Dec 8 2026)."""
import json, os
T = 'https://upload.wikimedia.org/wikipedia/commons/'
C = 'https://commons.wikimedia.org/wiki/File:'
def th(path, f): return T + 'thumb/' + path + '/960px-' + f
P = {
 ('flight-floating','four-forces'): (th('9/95/Wrightflyer.jpg','Wrightflyer.jpg'), 'The Wright Flyer in the air at Kitty Hawk, December 17, 1903, with Wilbur running alongside.', 'The first flight, 1903.', 'John T. Daniels', 'Public domain', C+'Wrightflyer.jpg'),
 ('flight-floating','lift-and-weight'): (T+'5/5c/Otto_Lilienthal%2C_Internet_Archive_01.jpg', 'Otto Lilienthal gliding in one of his curved-wing gliders.', 'Otto Lilienthal in flight.', 'Unknown, from the Internet Archive', 'Public domain', C+'Otto_Lilienthal,_Internet_Archive_01.jpg'),
 ('matter','density-sink-or-float'): (th('7/7a/Dead_sea_newspaper.jpg','Dead_sea_newspaper.jpg'), 'A person floating on the Dead Sea while reading a newspaper.', 'Floating in the very dense Dead Sea.', 'Pete', 'CC BY-SA 3.0', C+'Dead_sea_newspaper.jpg'),
 ('matter','mixtures'): (T+'4/4e/Man%2C_identified_as_Gorst%2C_with_gold_pan%2C_sluicing_for_gold_near_Dawson_City%2C_Yukon_Territory%2C_ca_1898_%28CURTIS_1826%29.jpeg', 'A man holding a gold pan beside a sluice near Dawson City, Yukon, around 1898.', 'Panning and sluicing for gold near Dawson City, about 1898.', 'Asahel Curtis', 'Public domain', C+'Man,_identified_as_Gorst,_with_gold_pan,_sluicing_for_gold_near_Dawson_City,_Yukon_Territory,_ca_1898_(CURTIS_1826).jpeg'),
 ('sun-moon-sky','day-and-night'): (th('5/51/Foucault_pendulum_pantheon_paris_2006.jpg','Foucault_pendulum_pantheon_paris_2006.jpg'), 'A Foucault pendulum hanging in the Panthéon in Paris.', 'A Foucault pendulum in the Panthéon today.', 'Rsk6400', 'CC BY-SA 3.0', C+'Foucault_pendulum_pantheon_paris_2006.jpg'),
 ('sun-moon-sky','moon-phases'): (th('0/08/Apollo_11_Lunar_Laser_Ranging_Experiment.jpg','Apollo_11_Lunar_Laser_Ranging_Experiment.jpg'), 'The Apollo 11 laser reflector panel sitting on the Moon’s dusty surface.', 'The Apollo 11 laser reflector on the Moon.', 'NASA', 'Public domain', C+'Apollo_11_Lunar_Laser_Ranging_Experiment.jpg'),
 ('weather-climate','wind-and-fronts'): (th('8/8f/Chinook19.11.05.jpg','Chinook19.11.05.jpg'), 'A Chinook arch: a long band of cloud with clear blue sky showing beneath it.', 'A Chinook arch in the sky.', 'Wikimedia Commons contributor', 'Public domain', C+'Chinook19.11.05.jpg'),
 ('body-systems','body-systems'): (th('f/fd/Photograph_of_F.G._Banting_and_C.H._Best_with_a_dog_on_the_roof_of_the_Medical_Building_%2812309019434%29.jpg','Photograph_of_F.G._Banting_and_C.H._Best_with_a_dog_on_the_roof_of_the_Medical_Building_%2812309019434%29.jpg'), 'Frederick Banting and Charles Best standing with a dog on a rooftop in Toronto.', 'Banting and Best with a research dog, Toronto, 1921.', 'Thomas Fisher Rare Book Library, University of Toronto', 'CC BY 2.0', C+'Photograph_of_F.G._Banting_and_C.H._Best_with_a_dog_on_the_roof_of_the_Medical_Building_(12309019434).jpg'),
 ('body-systems','bones-muscles-nerves'): (th('0/0b/2017-10-07_02_Terry_Fox_Statue_at_Mile_0%2C_St._John%27s_NL_Canada.jpg','2017-10-07_02_Terry_Fox_Statue_at_Mile_0%2C_St._John%27s_NL_Canada.jpg'), 'The statue of Terry Fox at Mile 0 in St. John’s, Newfoundland.', 'The Terry Fox statue at Mile 0, St. John’s.', 'Gordon Leggett', 'CC BY-SA 4.0', C+'2017-10-07_02_Terry_Fox_Statue_at_Mile_0,_St._John%27s_NL_Canada.jpg'),
 ('body-systems','plant-parts'): (th('e/ed/Aerial_View_of_the_Pando_Tree.jpg','Aerial_View_of_the_Pando_Tree.jpg'), 'An aerial view of Pando, a grove of quaking aspens that is one living tree.', 'Pando from above.', 'Lance Oditt, Friends of Pando', 'CC BY-SA 4.0', C+'Aerial_View_of_the_Pando_Tree.jpg'),
 ('coding-design','algorithms'): (T+'0/0f/Ada_lovelace.jpg', 'Portrait painting of Ada Lovelace.', 'Ada Lovelace, painted by Alfred Edward Chalon.', 'Alfred Edward Chalon', 'Public domain', C+'Ada_lovelace.jpg'),
 ('wetland-ecosystems','adaptations'): (th('b/b9/Lithobates_sylvaticus_-_Wood_Frog_01.jpg','Lithobates_sylvaticus_-_Wood_Frog_01.jpg'), 'A wood frog sitting on leaves.', 'A wood frog.', 'Jasper Shide', 'CC0', C+'Lithobates_sylvaticus_-_Wood_Frog_01.jpg'),
 ('wetland-ecosystems','save-the-wetlands'): (th('e/e4/Grus_americana_%28Whooping_Crane%29_01.jpg','Grus_americana_%28Whooping_Crane%29_01.jpg'), 'A tall white whooping crane standing in shallow water.', 'A whooping crane.', 'gary_leavens', 'CC BY-SA 2.0', C+'Grus_americana_(Whooping_Crane)_01.jpg'),
}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
by = {}
for (u, s), v in P.items(): by.setdefault(u, {})[s] = v
for u, m in by.items():
    p = os.path.join(root, 'content', 'units', u + '.json'); d = json.load(open(p, encoding='utf-8'))
    for l in d['lessons']:
        if l['slug'] in m:
            src, alt, cap, cr, lic, href = m[l['slug']]
            l['true_story']['photo'] = dict(src=src, alt=alt, caption=cap, credit=cr, license=lic, href=href)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=True, indent=1); open(p, 'a').write('\n')
print('photos', len(P))
