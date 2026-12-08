"""Regions of Canada round 6: true stories, Look closer mysteries (with Environment Canada 1991-2020 numbers),
spot-the-mistake, write-it-up prompts and more extension. Every fact has a source (see 'source' on each story).
Run: python3 tools/regions_round6.py  (idempotent: overwrites these keys)."""
import json, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / 'content/units/regions-of-canada.json'
u = json.loads(P.read_text())
L = {l['slug']: l for l in u['lessons']}
CE = lambda s: f'https://www.thecanadianencyclopedia.ca/en/article/{s}'
ACT = lambda t, prov, title, url, desc: {'type': t, 'provider': prov, 'title': title, 'url': url, 'desc': desc}

def st(big, label, kicker, title, text, ask, name, url):
    return {'big': big, 'big_label': label, 'kicker': kicker, 'title': title, 'text': text, 'ask': ask, 'source': {'name': name, 'url': url}}

# ---------------- Cordillera ----------------
c = L['cordillera']
c['stories'] = {'heading': 'A mountain moves, a sea on a summit, a breath that turns to powder', 'lead': 'Three true stories from the mountains. Each one is real, and each one shows how the land shapes life here.', 'items': [
 st('90 seconds', 'for part of a mountain to fall', 'Frank, Alberta · April 29, 1903 · 4:10 a.m.', 'The mountain that moved',
    'Before sunrise, about 82 million tonnes of limestone broke off Turtle Mountain and roared down into the Crowsnest Pass. It buried a coal mine entrance, two kilometres of railway, two ranches and part of the town of Frank. An estimated 70 people died. The miners trapped inside the mountain dug their own way out. The Blackfoot and Kutenai peoples had a name for this mountain: “the mountain that moves.”',
    'The Blackfoot and Kutenai already knew this mountain was dangerous. Why is it important to listen to the people who know a place best?', 'The Canadian Encyclopedia: Frank Slide', CE('frank-slide-feature')),
 st('505–510 million', 'years old: sea animals found high in the Rockies', 'Yoho National Park, B.C. · found August 30, 1909', 'The sea that used to be a mountain',
    'American geologist Charles Walcott found a layer of rock packed with the preserved bodies of ancient sea animals. When they lived, a sea covered the place where the Rocky Mountains now stand. Mud buried the animals and kept their shapes. About 150 kinds of animal have been found in the main quarry, including Anomalocaris, a hunter up to 100 cm long and the biggest predator of its time.',
    'Sea animals are found on a mountain top. What does that tell you about how mountains are made?', 'The Canadian Encyclopedia: Burgess Shale fossils', CE('burgess-shale-fossils')),
 st('−63 °C', 'the coldest temperature ever officially recorded in North America', 'Snag, Yukon · February 3, 1947 · 7:20 a.m.', 'The morning breath turned to powder',
    'Weather observer Gordon Toole read the thermometer at Snag airport: −63 °C. His breath fell to the ground as white powder with a faint tinkling sound. Dogs barking in the village six kilometres away could be heard clearly. Water tossed in the air froze into tiny pellets before it landed. Thin ice broke like glass, and river ice cracked like gunfire.',
    'Snag is in the Cordillera too, but it is far colder than Vancouver. What two things about its location could explain that?', 'Canada’s History: Canada’s coldest day', 'https://www.canadashistory.ca/explore/environment/canada-s-coldest-day')]}
c['examples'] = [{'title': 'The case of the rainy city and the dry prairie', 'steps': [
 'Vancouver gets about 1,160 mm of rain and snow (melted) in a year. Regina, on the Prairies, gets about 390 mm. Same country, very different skies. (Environment Canada, 1991 to 2020.)',
 'Vancouver’s year is lopsided: about 174 mm in January but only about 34 mm in July. The wet season is winter, when storms roll in from the Pacific.',
 'Wind in southern Canada mostly blows from west to east. So storms from the Pacific meet something big right away: mountains.',
 'Air that is pushed up a mountain gets cold. Cold air cannot hold much water, so it drops its rain and snow on the wet side.',
 'Verdict. By the time the air crosses the mountains it has lost most of its water. The mountains work like a giant sponge squeezer, and the dry land behind them is in the rain shadow.']}]
c['misconception'] = {'claim': 'All of British Columbia is rainy.', 'why': 'Only parts of it are. The coast is wet, but valleys behind the Coast Mountains, like the Okanagan, are dry enough for cactus. Where you are in the mountains decides how much rain you get.'}
c['write_prompt'] = {'q': 'Why can a rainforest and a dry valley sit only a few hours’ drive apart in British Columbia? Explain it in your own words.', 'strong': 'wet air from the Pacific Ocean, the air being pushed up the mountains, cooling and dropping its rain on the coast side, and dry air reaching the valley behind (a rain shadow).'}
c['dig_deeper'] = c['dig_deeper'][:2] + [
 {'title': 'Cannons against avalanches', 'text': 'Rogers Pass gets about 10 metres of snow at treeline in a winter. To keep the highway safe, Parks Canada and the Canadian Armed Forces fire 105 mm howitzers at snow slopes on purpose, so small avalanches fall before big ones can. Parks Canada watches 135 avalanche paths here.', 'href': 'https://parks.canada.ca/pn-np/bc/glacier/nature/controle-avalanche-control/fact', 'link_text': 'See the avalanche control program'},
 {'title': 'The rockslide that blocked the salmon', 'text': 'In 1913 and 1914, blasting for a railway sent rock into the Fraser River canyon at Hells Gate. Salmon could not get past, and the catch fell. The first fishways were built in 1944 so fish could swim up the rapids again.', 'href': CE('hells-gate'), 'link_text': 'Read about Hells Gate'}]
c['activities'] += [ACT('reference', 'Frank Slide Interpretive Centre', 'Frank Slide: learn the story', 'https://frankslide.ca/learn', 'Photos, maps and facts about Canada’s deadliest rockslide.'),
 ACT('reference', 'Parks Canada', 'Avalanche control at Rogers Pass', 'https://parks.canada.ca/pn-np/bc/glacier/nature/controle-avalanche-control/fact', 'How artillery, forecasters and snow science keep a highway open.')]

# ---------------- Interior Plains ----------------
p = L['interior-plains']
p['stories'] = {'heading': 'Warm winds, buffalo cliffs and a well that changed a province', 'lead': 'Wide open land, big stories. These three are true, and the Plains made each one possible.', 'items': [
 st('41 °C', 'the biggest temperature jump ever recorded in Canada', 'Pincher Creek, Alberta · January 10, 1962', 'The day winter vanished',
    'On January 10, 1962, the temperature at Pincher Creek climbed from −19 °C to 22 °C. That is a rise of 41 degrees, and it is still Canada’s record. The cause was a chinook, a warm, dry wind that rushes down the eastern slopes of the Rocky Mountains. Chinook winds blow at 16 to 60 km/h, with gusts up to 100, and they melt snow and dry out the ground fast.',
    'Imagine you are a rancher in January. Is a chinook only good news? Think about snow, grass and mud.', 'Global News: Pincher Creek’s record swing', 'https://globalnews.ca/news/4835093/temperature-change-swing-canada-january-10-pincher-creek'),
 st('5,000+ years', 'of buffalo hunting at one cliff', 'Porcupine Hills, Alberta · World Heritage Site since 1981', 'The buffalo jump',
    'For thousands of years, Blackfoot hunters worked together to guide herds of bison toward a cliff. More than 500 stone piles, called cairns, started 10 kilometres away and steered the herd along drive lanes. The cliffs are 10 to 18 metres high. At the bottom, bones are up to 11 metres deep in places. The Blackfoot name for the site is Estipah-skikikini-kots, and Parks Canada tells its story.',
    'This took teamwork, planning and a deep knowledge of the land and the herd. Which of those would be hardest? Why?', 'Parks Canada: Head-Smashed-In Buffalo Jump', 'https://www.parks.canada.ca/culture/spm-whs/sites-canada/sec02e'),
 st('1947', 'the year oil came pouring out', 'Leduc, Alberta · February 13, 1947', 'The well that blew in',
    'After years of drilling and no luck, Imperial Oil’s Leduc No. 1 well came in on February 13, 1947. At first only mud came up, and the crew looked disappointed. Then gas and oil rose like a mushroom cloud and the gas was lit as a flare. The discovery started Alberta’s modern oil industry and changed the province’s economy.',
    'A discovery can change a whole province. Name one good thing and one challenge that could come from an oil boom.', 'Alberta Energy Heritage: Leduc No. 1', 'https://history.alberta.ca/energyheritage/oil/the-leduc-era-1947-to-1970s/preparation-for-the-leduc-discovery/leduc-discovery-day.aspx')]}
p['examples'] = [{'title': 'The case of the roller-coaster year', 'steps': [
 'Regina’s average temperature is about −15 °C in January and about 19 °C in July. That is a swing of about 33 degrees. Vancouver’s is about 4 °C and 18 °C, a swing of only about 14. (Environment Canada, 1991 to 2020.)',
 'Regina is far from any ocean. Land heats up fast in summer and cools down fast in winter. Oceans change slowly.',
 'The Plains are wide open and flat. In winter, cold Arctic air can sweep south with nothing to stop it. In summer, the long days heat the land.',
 'Regina gets only about 390 mm of rain and snow (melted) a year. Dry air heats and cools quickly too.',
 'Verdict. A place far from an ocean has big swings between hot and cold. Scientists call this a continental climate, and it is why Prairie farmers plan around the weather.']}]
p['misconception'] = {'claim': 'The Prairies are totally flat, like a table.', 'why': 'The Plains are mostly open and level, but they also have rolling hills, deep river valleys and the dry, carved badlands near Drumheller. “Flat” is a good first picture, but not the whole story.'}
p['write_prompt'] = {'q': 'Prairie farmers say they “farm the weather.” Explain two ways weather decides how a farm year goes.', 'strong': 'at least two weather facts, such as cold winters and spring snowmelt, short hot summers, low rainfall (around 400 mm a year), chinook winds, or frost.'}
p['dig_deeper'] = p['dig_deeper'] + [
 {'title': 'Walk through the buffalo jump', 'text': 'Parks Canada’s page explains the drive lanes, the cliff and the camp below, and why the site is a UNESCO World Heritage Site. Look for the Blackfoot name.', 'href': 'https://www.parks.canada.ca/culture/spm-whs/sites-canada/sec02e', 'link_text': 'Open the Parks Canada page'}]
p['activities'] += [ACT('reference', 'UNESCO', 'Head-Smashed-In Buffalo Jump: World Heritage', 'https://whc.unesco.org/en/list/158', 'Why this Alberta site matters to the whole world.'),
 ACT('reference', 'The Canadian Encyclopedia', 'Chinook winds', CE('chinook'), 'How a chinook forms, and what it does to snow, soil and people.')]

# ---------------- Canadian Shield ----------------
s = L['canadian-shield']
s['stories'] = {'heading': 'The oldest rock and a crash from space', 'lead': 'Under all those lakes and forests, the Shield is Earth’s memory. These two stories go back billions of years.', 'items': [
 st('4.03 billion', 'years old: the oldest known rock on Earth', 'Acasta River, Northwest Territories', 'The rock from the dawn of Earth',
    'Earth is about 4.56 billion years old. This brownish-grey rock, called Acasta gneiss, formed when the planet was still young. To the eye it looks plain. Its age is found by measuring tiny zircon crystals inside it. Uranium in the crystals slowly turns into lead at a steady rate, like a clock that has been ticking for billions of years.',
    'The rock looks ordinary. How can scientists know how old it is without being there when it formed?', 'Natural Resources Canada: old rock stars of Canada', 'https://natural-resources.canada.ca/simply-science/where-do-you-find-old-iconic-rock-stars-canada-course/24979'),
 st('1.8 billion', 'years ago something from space hit Ontario', 'Sudbury, Ontario', 'The crash behind the nickel',
    'A huge object from space struck Earth and left a crater at least 200 kilometres across. Scientists first thought it was an asteroid and now think it may have been a comet. The rock around the crater is rich in nickel and copper, and mining began in the late 1800s, long before anyone knew a crash had made the basin. Apollo 16 astronauts later trained in Sudbury before their trip to the Moon.',
    'People mined Sudbury for nickel for years before they knew about the crash. What does that say about how scientists learn new things?', 'NASA Earth Observatory: Sudbury Impact Structure', 'https://science.nasa.gov/earth/earth-observatory/sudbury-impact-structure-148844/')]}
s['examples'] = [{'title': 'The case of the wet land with no farms', 'steps': [
 'Sudbury gets about 912 mm of rain and snow (melted) a year. Regina, where wheat grows, gets about 390. So water is not the problem. (Environment Canada, 1991 to 2020.)',
 'Farming needs soil, and the Shield has very little. Long ago, ice sheets scraped much of the soil away and left bare, hard rock.',
 'The ice also gouged out hollows in the rock. Rain and melting ice filled them, and they became lakes.',
 'Sudbury’s January average is about −13 °C, so winters are long and cold too.',
 'Verdict. Plenty of water, not enough soil, long winters: that is why the Shield is a land of lakes, rock and forest instead of farms.']}]
s['misconception'] = {'claim': 'Nothing grows on the Canadian Shield because it is rock.', 'why': 'Forests of spruce and pine grow in cracks and pockets of thin soil, and forestry is a big industry here. What the Shield does not have is deep soil for farms.'}
s['write_prompt'] = {'q': 'Far fewer people live on the Shield than in the Great Lakes lowlands next door. Explain why, using at least two facts.', 'strong': 'thin soil so farming is hard, very hard rock that is difficult to build on, long cold winters, and people mostly living in mining and forest towns where there are jobs.'}
s['dig_deeper'] = s['dig_deeper'][1:] + [
 {'title': 'See Sudbury from space', 'text': 'NASA’s satellite pictures show the Sudbury basin as a huge oval, even though it has been worn and squeezed for 1.8 billion years. Can you spot the lakes and mines around its rim?', 'href': 'https://science.nasa.gov/earth/earth-observatory/sudbury-impact-structure-148844/', 'link_text': 'Open the NASA page'},
 {'title': 'How do you tell a rock’s age?', 'text': 'Scientists at the Geological Survey of Canada use radioactive decay: uranium inside zircon crystals slowly changes into lead. Because the change happens at a steady speed, the amount of lead tells them the age.', 'href': 'https://natural-resources.canada.ca/simply-science/where-do-you-find-old-iconic-rock-stars-canada-course/24979', 'link_text': 'Read the Natural Resources Canada story'}]
s['activities'] += [ACT('reference', 'Natural Resources Canada', 'Canada’s old iconic rock stars', 'https://natural-resources.canada.ca/simply-science/where-do-you-find-old-iconic-rock-stars-canada-course/24979', 'A tour of the oldest rocks in the country.'),
 ACT('reference', 'NASA Earth Observatory', 'Sudbury Impact Structure', 'https://science.nasa.gov/earth/earth-observatory/sudbury-impact-structure-148844/', 'Satellite view of the crater and why it is full of nickel.')]

# ---------------- Great Lakes ----------------
g = L['great-lakes']
g['stories'] = {'heading': 'A waterfall that stopped, lakes that hold a fifth of the world’s fresh water, and a skating canal', 'lead': 'This is the busiest corner of Canada. These three true stories show why.', 'items': [
 st('30 hours', 'when Niagara Falls stopped', 'Niagara Falls · March 30, 1848', 'The day the Falls ran dry',
    'After a very cold winter, Lake Erie was covered in thick ice. A warm spell broke it up, and strong winds on March 28 and 29 pushed huge chunks into the mouth of the Niagara River. The ice piled up into a dam, and for about 30 hours the Falls were “fall-less.” In 1969, engineers did it on purpose: they shut off the American Falls from June to November to study the rock.',
    'What would you see and hear if you stood at the edge of the Falls and the water just stopped?', 'The Weather Network: the day Niagara Falls stopped', 'https://www.theweathernetwork.com/en/news/weather/forecasts/this-day-in-weather-history-march-30-1848-the-day-niagara-falls-stopped-falling'),
 st('21%', 'of the world’s surface fresh water is in the Great Lakes', 'Superior, Michigan, Huron, Erie and Ontario', 'Five lakes, one giant water supply',
    'The Great Lakes hold about 21% of the world’s surface fresh water and 84% of North America’s. Together they stretch more than 1,200 kilometres from west to east. More than 30 million people live around them, which is more than 30% of Canada’s population.',
    'Why do you think so many people chose to settle beside these lakes?', 'U.S. EPA: Great Lakes facts and figures', 'https://www.epa.gov/greatlakes/great-lakes-facts-and-figures'),
 st('1832', 'the year a canal opened that you can skate on', 'Ottawa to Kingston, Ontario', 'The canal that became a rink',
    'The Rideau Canal was built from 1826 to 1832 as a military route between Montréal and Kingston, planned as the War of 1812 was ending. Lieutenant-Colonel John By ran the work. His headquarters grew into a town called Bytown, which was renamed Ottawa in 1855. The canal became a World Heritage Site in 2007, and in winter it turns into one of the world’s most famous skating rinks.',
    'A canal built for soldiers now carries skaters. How does the same place get a new job over time?', 'The Canadian Encyclopedia: Rideau Canal', CE('rideau-canal'))]}
g['examples'] = [{'title': 'The case of the warm winter city', 'steps': [
 'Toronto’s average January temperature is about −3.5 °C. Sudbury’s is about −13 °C and Regina’s about −15 °C. Toronto’s winter is much milder. (Environment Canada, 1991 to 2020.)',
 'Toronto sits on the shore of Lake Ontario. Sudbury is farther north, and Regina is far from any big water.',
 'Water warms up slowly in summer and cools down slowly in winter. In winter the big lakes hold on to heat, like a giant warm blanket.',
 'Milder winters mean a longer growing season, so farmers can grow fruit and vegetables here that would not survive on the Prairies. Toronto also gets about 823 mm of rain and snow a year, plenty for crops.',
 'Verdict. Big lakes soften the climate, which is one reason farms, towns and factories filled up this corner of Canada.']}]
g['misconception'] = {'claim': 'The Great Lakes are just big lakes, like a giant pond.', 'why': 'They are so big that they have waves, storms and their own weather. Ocean-going ships sail into the middle of the continent through the St. Lawrence River and a system of locks.'}
g['write_prompt'] = {'q': 'Explain two reasons why so many Canadians live in the Great Lakes–St. Lawrence Lowlands.', 'strong': 'two reasons from: flat land with rich soil, a milder climate and long growing season, water for shipping and trade, and jobs in cities and factories.'}
g['activities'] += [ACT('reference', 'The Canadian Encyclopedia', 'Rideau Canal', CE('rideau-canal'), 'The story of a canal built for defence that became a skating rink.'),
 ACT('reference', 'U.S. EPA', 'Great Lakes facts and figures', 'https://www.epa.gov/greatlakes/great-lakes-facts-and-figures', 'Numbers on the five lakes and the people who live around them.')]

# ---------------- Atlantic ----------------
a = L['atlantic']
a['stories'] = {'heading': 'Giant tides, a wave from the sea floor and a town with a big heart', 'lead': 'The ocean gives the Atlantic region its work and its stories. Sometimes it takes, too. These three are true.', 'items': [
 st('16.1 m', 'the highest tide ever recorded, at Burntcoat Head, Nova Scotia', 'Bay of Fundy · twice a day', 'The swing that keeps getting pushed',
    'In the Minas Basin of the Bay of Fundy, tides rise more than 16 metres. The Bay and the Gulf of Maine slosh back and forth about every 13 hours. The Atlantic Ocean pushes them every 12.4 hours, almost the same timing. It is like pushing a swing at just the right moment: the water swings higher and higher.',
    'You have pushed a swing before. Why does well-timed pushing make it go higher than random pushing?', 'The Canadian Encyclopedia: Bay of Fundy and Gulf of Maine', CE('bay-of-fundy-and-gulf-of-maine')),
 st('13 m', 'tsunami water at the head of some narrow bays', 'Burin Peninsula, Newfoundland · November 18, 1929', 'The wave from the sea floor',
    'At 5:02 p.m., a magnitude 7.2 earthquake struck about 250 kilometres south of Newfoundland. It set off an underwater landslide and a tsunami. Water rose about 2 to 7 metres along the Burin Peninsula, and about 13 metres in some narrow bays. Twenty-eight people died, and more than 40 villages were affected. The slide also broke 12 undersea cables across the Atlantic, which helped scientists learn how underwater landslides move.',
    'Tsunamis are rare in Canada. Why might people in 1929 have been surprised by one?', 'Earthquakes Canada: the 1929 Grand Banks earthquake', 'https://earthquakescanada.nrcan.gc.ca/historic-historique/events/19291118-en.php'),
 st('6,600', 'stranded passengers looked after by one small town', 'Gander, Newfoundland · September 11, 2001', 'The town that opened its doors',
    'On September 11, 2001, the skies over North America were closed after terrible attacks in the United States. Thirty-eight planes landed at Gander airport, bringing about 6,600 passengers. Residents offered meals, baked goods, beds and their own homes. The Red Cross, the hospital, the RCMP and the Salvation Army worked together to look after everyone.',
    'What kinds of things would thousands of strangers need in the first 24 hours? Make a list.', 'CBC News: 9/11, 20 years later', 'https://www.cbc.ca/1.6164287')]}
a['examples'] = [{'title': 'The case of the mild, wet coast', 'steps': [
 'Halifax gets about 1,393 mm of rain and snow (melted) a year. That is more than Vancouver’s 1,160 and more than three times Regina’s 390. (Environment Canada, 1991 to 2020.)',
 'Halifax’s January average is about −5.7 °C. Regina’s is about −14.7 °C. The coast has a much milder winter.',
 'But Halifax’s July average is about 19 °C, about the same as Regina’s 19 °C. The ocean keeps winters milder and summers cooler.',
 'Water holds heat longer than land does. It warms slowly and cools slowly, so the sea evens out the temperature.',
 'Verdict. The ocean is in charge here. It brings the moisture, softens the winter and shapes the work people do.']}]
a['misconception'] = {'claim': 'Old mountains must be taller than young mountains.', 'why': 'It is the other way around. Wind, water and ice wear mountains down over millions of years. The Appalachians in the Atlantic region are very old, so they are low and rounded. The Rockies are younger, so they are taller and sharper.'}
a['write_prompt'] = {'q': 'People in the Atlantic region have lived beside the ocean for thousands of years. Explain how the ocean gives and how it takes.', 'strong': 'at least two gifts (fish, shellfish, ports and trade, milder winters) and at least one danger (storms, high tides, fog, or tsunamis).'}
a['dig_deeper'] = a['dig_deeper'][1:] + [
 {'title': 'The Halifax Explosion', 'text': 'On December 6, 1917, two ships collided in Halifax Harbour. One, the Mont-Blanc, was loaded with explosives. About 2,000 people died and about 9,000 were wounded, and it was the largest human-made explosion until 1945. A railway dispatcher named Vince Coleman tried to warn the trains to stop, and he died in the blast. Help poured in from across Nova Scotia, Canada and New England.', 'href': CE('halifax-explosion-plain-language-summary'), 'link_text': 'Read the plain-language story'}]
a['activities'] += [ACT('reference', 'Earthquakes Canada', 'The 1929 Grand Banks earthquake', 'https://earthquakescanada.nrcan.gc.ca/historic-historique/events/19291118-en.php', 'The science of the earthquake, the landslide and the tsunami.'),
 ACT('reference', 'The Canadian Encyclopedia', 'Bay of Fundy and Gulf of Maine', CE('bay-of-fundy-and-gulf-of-maine'), 'Why these tides are the highest in the world.')]

# ---------------- Arctic ----------------
r = L['arctic']
r['stories'] = {'heading': 'Lost ships, the top of the world, and a territory called “Our Land”', 'lead': 'The Arctic is Inuit homeland. These three true stories show what it takes to know it.', 'items': [
 st('2014 and 2016', 'the years two lost ships were found', 'King William Island, Nunavut', 'The ships Inuit never lost track of',
    'In 1846, ice trapped Sir John Franklin’s ships in the Arctic. Franklin died in 1847, and in April 1848 the 105 surviving crew left the ships behind. Searchers looked for more than 160 years. All that time, Inuit families had passed down stories about the ships. Knowledge-holders like Louie Kamookak of Gjoa Haven shared them. Artefacts found by a Government of Nunavut team made Parks Canada shift its search. Erebus was found in 2014, and Terror in 2016 in Terror Bay, in about 24 metres of water.',
    'For so long, people with maps and sonar searched in the wrong places. Why was Inuit knowledge such an important clue?', 'Parks Canada: Inuit traditional knowledge', 'https://www.parks.canada.ca/lhn-nhs/nu/epaveswrecks/culture/inuit/qaujimajatuqangit'),
 st('817 km', 'from the North Pole', 'Alert, Nunavut', 'The northernmost place where people live all year',
    'Alert is the northernmost place in the world with a year-round population. About 55 people live and work there: members of the military, weather and science staff, and contract workers. Canada set up a weather station at Alert in 1950.',
    'What jobs would need people to live this far north? What would you pack for a year?', 'The Canadian Encyclopedia: Alert', CE('alert')),
 st('21%', 'of Canada is Nunavut', 'Created April 1, 1999', 'A whole territory named “Our Land”',
    'Nunavut means “Our Land” in Inuktitut. It covers about 2 million square kilometres, about one-fifth of Canada, but only 36,858 people lived there at the 2021 census, and about 84% of them are Inuit. The capital is Iqaluit, home to 7,429 people.',
    'Why do you think the name “Our Land” mattered to the people who chose it?', 'The Canadian Encyclopedia: Nunavut', CE('nunavut'))]}
r['examples'] = [{'title': 'The case of the treeless land', 'steps': [
 'Iqaluit’s coldest month, February, averages about −27 °C. Its warmest month, July, averages only about 8 °C. (Environment Canada, 1991 to 2020.)',
 'Trees need a warm enough summer to grow. In Iqaluit even the summer is cool, so there are no trees, only low plants. This treeless land is called tundra.',
 'Iqaluit gets only about 361 mm of rain and snow (melted) a year, less than Calgary’s 445. Cold air cannot hold much water.',
 'Under the surface the ground stays frozen all year. Summer meltwater cannot soak down through it, so the tundra is dotted with ponds and wet ground.',
 'Verdict. A short, cool summer and frozen ground mean low plants and no trees. That is why the tundra looks the way it does.']}]
r['misconception'] = {'claim': 'The Arctic is just empty ice and snow, and nobody lives there.', 'why': 'Inuit have lived in the Arctic for thousands of years, and today there are communities, schools, airports and stores. In summer the tundra is also covered in low plants and flowers, not only ice.'}
r['write_prompt'] = {'q': 'Whose homeland is the Arctic, and how do people there get what they need today?', 'strong': 'that the Arctic is Inuit homeland, that Nunavut (“Our Land”) is a territory where most people are Inuit, and at least two ways people get what they need, such as hunting and fishing and also goods flown or shipped in.'}
r['dig_deeper'] = r['dig_deeper'][:0] + [
 {'title': 'A town named for rocks', 'text': 'Tuktoyaktuk, on the Beaufort Sea, is called “Tuk” for short. Its Inuktitut name is said to mean “looks like caribou,” after nearby rocks. The Hudson’s Bay Company opened a trading post there in 1934, and 937 people lived there in 2021.', 'href': CE('tuktoyaktuk'), 'link_text': 'Read about Tuktoyaktuk'},
 {'title': 'Listen to the people who know', 'text': 'Parks Canada explains how Inuit traditional knowledge, called Inuit Qaujimajatuqangit, helped find Erebus and Terror. Read how Inukpujijuk, Taqulittuq, Ipiivik and Louie Kamookak shared what they knew.', 'href': 'https://www.parks.canada.ca/lhn-nhs/nu/epaveswrecks/culture/inuit/qaujimajatuqangit', 'link_text': 'Open the Parks Canada page'}]
r['activities'] += [ACT('reference', 'Parks Canada', 'Inuit traditional knowledge and the Franklin ships', 'https://www.parks.canada.ca/lhn-nhs/nu/epaveswrecks/culture/inuit/qaujimajatuqangit', 'How Inuit knowledge helped solve a 170-year-old mystery.'),
 ACT('reference', 'The Canadian Encyclopedia', 'Nunavut', CE('nunavut'), 'Facts on Canada’s newest territory.')]

V2 = {
 'cordillera': ('f2fBp0qxrl4', 'Explore the Burgess Shale with a Paleontologist', 'Parks Canada', 4, 'A paleontologist takes you to the fossil beds you read about in the Burgess Shale story.', ['Listen for one thing the paleontologist says about the fossils.', 'Notice where the fossils are found. Why is that surprising?']),
 'interior-plains': ('yBs54VXKfsQ', 'Head-Smashed-In Buffalo Jump: the story behind the site', 'APTN News', 4, 'APTN News visits the site you read about in the buffalo jump story.', ['Listen for who tells the story of this place.', 'Notice how the land itself helped the hunters.']),
 'canadian-shield': ('6XhoOe_5pcY', 'Discover Sudbury: Meteorite Impact', 'Science North', 4, 'Science North explains the crash behind Sudbury’s nickel.', ['Listen for what happened when the object hit.', 'Find one way the crash still matters to Sudbury today.']),
 'great-lakes': ('dyGR8lNm10w', 'How the Great Lakes Were Formed', 'Mr Cognito', 3, 'A short look at how the lakes were made.', ['Listen for what carved out the lake basins.', 'Which part of the story connects to the ice sheets in the Shield lesson?']),
 'atlantic': ('wC6m2KNpcto', 'This Bay Moves 100 Billion Tons of Water Every Day', 'PBS Terra', 9, 'PBS Terra explains the Bay of Fundy tides. It is a little longer, so pause when you need to.', ['Listen for why the water here swings so high.', 'Compare what you hear with the swing story above.']),
 'arctic': ('oBpHC4ZQ3Ok', 'Meet the Inuit historian who helped find the Franklin shipwreck', 'The Canadian Press', 3, 'The Canadian Press meets the Inuit historian whose knowledge helped searchers.', ['Listen for how Inuit knowledge helped the search.', 'Why do you think it took so long for others to listen?'])}
for slug, (vid, title, ch, mins, notice, jobs) in V2.items():
    L[slug]['video2'] = {'provider': 'youtube', 'id': vid, 'title': title, 'channel': ch, 'minutes': mins, 'notice': notice, 'watch_for': jobs}
P.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
print('ok')
