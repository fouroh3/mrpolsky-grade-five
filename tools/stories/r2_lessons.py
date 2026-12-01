"""Round 2: March West and Mounties lessons, Newcomers enrichment."""
from content_lib import *
U = 'social/stories-of-canada/'
A = 'assets/units/stories-of-canada/'
def ref(provider, title, url, desc, t='reference'): return {'type': t, 'provider': provider, 'title': title, 'url': url, 'desc': desc}
G = 'https://nwmp.galtmuseum.com/'
VM = 'http://www.virtualmuseum.ca/sgc-cms/expositions-exhibitions/gendarmes-mounties/en/'

MARCH_LEARN = [
 {'title': 'Why did Canada need a police force in the West?', 'body': 'In 1870 Canada bought the huge lands of the Hudson’s Bay Company, called Rupert’s Land and the North-West Territories. Canada had no police there. American whisky traders were selling strong liquor, and the Red River conflict had shown that trouble could start. Then, in 1873, American wolf hunters attacked an Assiniboine (Nakoda) camp in the Cypress Hills. At least 20 people were killed. Canada created the North-West Mounted Police on May 23, 1873.',
  'visual': steps_vis('Why 1873?', [('1870', 'Canada buys the West'), ('1870', 'Red River'), ('1873', 'Cypress Hills'), ('1873', 'NWMP created')], '#9a1b1b')},
 {'title': 'Who joined, and how hard was it to be a Mountie?', 'body': 'Recruits were mostly young men who signed up for three years. They trained in Ontario and Manitoba, with a lot of drilling and riding. The first group was about 150 men in 1873. Many dropped out in the first year. The pay was less than they hoped.',
  'visual': big_vis('The force in 1874', '302', 'Police on the Great March, with 338 horses, 114 Red River carts, 73 wagons, 142 oxen, 93 cattle and 2 field guns.', '#9a1b1b')},
 {'title': 'The Great March West, July 1874', 'body': 'On July 8, 1874, the column left Fort Dufferin in Manitoba. It stretched about 8 km long. The goal: Fort Whoop-Up and the whisky traders, 1,300 km away across land few of them had seen. The map was poor, the horses were from Ontario, and nobody had checked the route.',
  'visual': big_vis('A column 8 km long', '8 km', 'The line of men, horses and carts, from front to rear, when the force was on the move.', '#9a1b1b')},
 {'title': 'The struggle: thirst, mosquitoes and mistakes', 'body': 'The men had no water barrels or canteens and drank from fouled sloughs. Dysentery spread. Mosquitoes tormented men and horses. The tall Ontario horses weakened on prairie grass and many died. The slow ox wagons were hours behind, and riders sometimes had cold biscuits or nothing. Their boots were made for riding, not walking, and wore out. Winter was coming. Of the 275 or so who left Dufferin, some turned back, 31 recruits quit at the start, and others deserted.'},
 {'title': 'Guides who knew the land', 'body': 'The prairie looked the same in every direction. The force depended on guides, including the Métis guide Jerry Potts, who knew the land and spoke Blackfoot. He led the force to the Oldman River, where the Mounties built Fort Macleod in October 1874. Métis carts and drivers carried the freight, too. The Mounties could not have done it without local knowledge.'},
 {'title': 'What the Mounties did next', 'body': 'Fort Whoop-Up was empty by the time they arrived: the traders had heard they were coming. The whisky trade ended in a few years. The Mounties built forts at Macleod, Walsh, Calgary and Battleford, travelled on patrols, and helped bring about Treaty 7 in 1877. Their small numbers meant they depended on being fair and on working with First Nations leaders, such as Crowfoot.'},
 {'title': 'Then and now: what the Mounties meant', 'body': 'For Canada, the Mounties helped make the West safe for settlers and railway workers, and helped keep the peace in 1885. For First Nations and Métis peoples, the arrival meant both a stop to the whisky trade and big changes: settlement, treaties, reserves and the end of the buffalo. Both are true. Today the RCMP is a national symbol, and also asks hard questions about its past.'}]
MARCH_ACT = [
 ref('Mr. Polsky’s old page', 'History & Highlights: the RCMP', 'https://www.rcmp-grc.gc.ca/en/history-rcmp', 'The RCMP’s own history.'),
 ref('RCMP', 'Uniform and equipment', 'https://www.rcmp-grc.gc.ca/en/uniforms-and-equipment', 'What the Mounties wore and carried.'),
 ref('RCMP', 'Important dates in NWMP and RCMP history', 'https://www.rcmp-grc.gc.ca/en/historically-relevant-dates-rcmp', 'A timeline from 1873.'),
 ref('RCMP', 'Commanding officers and commissioners', 'https://www.rcmp-grc.gc.ca/en/former-rcmp-commissioners', 'The leaders from 1873 to today.'),
 ref('Galt Museum', 'A Tradition in Scarlet: the NWMP', G, 'A whole online exhibit on the force, chapter by chapter.', 'interactive'),
 ref('Galt Museum', 'The March West', G + 'the-march-west', 'The march chapter by chapter.'),
 ref('Galt Museum', 'Introduction: the March West', G + 'chapters/introduction-the-march-west', 'The struggle: water, horses, carts, cannons, mistakes.'),
 ref('Galt Museum', 'Canadian West prior to 1873', G + 'chapters/canadian-west-prior-to-1873', 'The fur trade, Red River and the Cypress Hills.'),
 ref('Galt Museum', 'Recruitment and training', G + 'chapters/recruitment-and-training', 'How the first Mounties were chosen.'),
 ref('Galt Museum', 'Biographies of NWMP officers', G + 'biographies', 'Stories of the men and women of the force.'),
 ref('Virtual Museum of Canada', 'The Force in the North (interactive)', VM + 'home', 'Introduction to the exhibit.', 'interactive'),
 ref('Virtual Museum of Canada', 'Protecting the law', VM + 'sovereignty/', 'Why Canada wanted the police.'),
 ref('Virtual Museum of Canada', 'Life as a Mountie', VM + 'reality/', 'Daily life of the force.'),
 ref('Virtual Museum of Canada', 'Myths and truth', VM + 'myths/', 'Facts versus the movies.'),
 ref('Virtual Museum of Canada', 'NWMP forts and posts', VM + 'detachments/', 'Where the force was posted.'),
 ref('Virtual Museum of Canada', 'Stories of the NWMP', VM + 'adventures/', 'True stories from the force.'),
 ref('Virtual Museum of Canada', 'Modern Mounties', VM + 'modern/', 'The RCMP today.'),
 ref('University of Lethbridge', 'Interactive map of the March West', 'https://www.uleth.ca/lib/digitized_collections/ourheritage/index_page_stuff/Following_Trails/NWMP_Background/MapofMarchWest.html', 'Follow the trail on a map.', 'interactive'),
 ref('British Empire', 'Map of the March West', 'https://i0.wp.com/www.britishempire.co.uk/images3/rcmpmap.jpg', 'A route map of the march.'),
 ref('Library and Archives Canada', 'James Finlayson’s diary of the March West', 'https://www.collectionscanada.gc.ca/canadian-west/052920/05292023_e.html', 'A real diary from the march.'),
 ref('YouTube', 'NWMP: the Great March (documentary)', 'https://www.youtube.com/watch?v=lVREgUE5Dis', 'A documentary about the march.', 'video'),
 ref('YouTube', 'History of the RCMP (History Channel)', 'https://www.youtube.com/watch?v=-iV7H3NTyCw', 'A short history of the Mounties.', 'video'),
 ref('YouTube', 'How the Mounties’ uniform is made', 'https://www.youtube.com/watch?v=0FfJGRImIg0', 'Making the red serge.', 'video'),
 ref('YouTube', 'NWMP patrol camp: the bell tent', 'https://www.youtube.com/watch?v=m4VeluuHkic', 'What camp life was like.', 'video'),
 ref('YouTube', 'Sam Benfield Steele: video biography', 'https://www.youtube.com/watch?v=bu_16wpoegI', 'The life of Sam Steele.', 'video'),
 ref('Historica Canada', 'Heritage Minute: Sam Steele', 'https://www.historicacanada.ca/productions/minutes', 'Find the Sam Steele minute in this list.', 'video'),
 ref('The Canadian Encyclopedia', 'North-West Mounted Police', 'https://www.thecanadianencyclopedia.ca/en/article/north-west-mounted-police', 'A full article.'),
 ref('Horse Journals', 'The March West: birth of the RCMP', 'https://www.horsejournals.com/popular/history-heritage/march-west-birth-rcmp-150-years-ago', 'The march from the horses’ point of view.')]

THEN = {
 'slug': 'mounties-then-and-now', 'path': U + 'mounties-then-and-now.html', 'card': A + 'cards/mounties-then-and-now.svg',
 'title': 'The Mounties: Then and Now',
 'seo_title': 'The North-West Mounted Police: Treaties, the 1885 Rebellion, the Klondike and the RCMP Today',
 'intro': 'The Mounties did more than march. They stood between traders and the people of the prairie, helped bring treaties, policed a railway, kept order in a gold rush, and became a symbol of Canada. What did that mean then, and what does it mean now?',
 'description': 'How the North-West Mounted Police changed the Canadian West: Treaty 7, the 1885 Rebellion, the Klondike Gold Rush, Sam Steele, and the RCMP today. Then-and-now timeline. Grade 5 Social Studies.',
 'teaches': 'Explain how the NWMP changed the Canadian West, from Treaty 7 to the Klondike, and describe different points of view.',
 'learn_heading': 'How a small police force changed the West',
 'learn': [
  {'title': 'A small force and a huge land', 'body': 'In 1874 there were fewer than 300 Mounties for a land larger than many countries. They could not force anyone. They needed to be fair and keep their word. The Mounties treated everyone by the same rules, and many Indigenous leaders respected that. That was one reason the West stayed more peaceful than the American West.'},
  {'title': 'Treaties: Treaty 6, 7 and 8', 'body': 'The government wanted to open the West to farmers and the railway. The buffalo were disappearing, smallpox had killed many, and First Nations leaders knew life was about to change. They bargained for reserves, farming tools, schools, medicine and food in hard years. Treaty 6 (1876), Treaty 7 (1877) and Treaty 8 (1899) covered what is now Alberta. Not all promises were kept, and the treaties still matter today.',
   'visual': steps_vis('Treaties in Alberta', [('1876', 'Treaty 6'), ('1877', 'Treaty 7'), ('1899', 'Treaty 8')], '#9a1b1b')},
  {'title': 'The railway and the 1885 rebellion', 'body': 'Mounties kept order along the CPR line, where thousands of workers lived in tent camps. In 1885 the Métis, led by Louis Riel and Gabriel Dumont, and some First Nations resisted the government, which had ignored their land claims. The conflict began at Duck Lake. Troops travelled west on the CPR. It ended in defeat for the Métis. Riel was hanged, and many Métis and First Nations people lost land and rights.'},
  {'title': 'The Klondike Gold Rush', 'body': 'In 1898 tens of thousands rushed to the Yukon for gold. The Mounties, led by Sam Steele, stopped people at the mountain passes. Each person had to bring about a year of food and supplies, so nobody starved. Dawson City stayed far calmer than many gold-rush towns. The Yukon became a territory in 1898.',
   'visual': big_vis('A ton of supplies', '1 ton', 'About how much food and gear each gold seeker had to carry over the mountains, according to Mountie rules.', '#9a1b1b')},
  {'title': 'From NWMP to RCMP', 'body': 'In 1904 the force got the “Royal” in its name. In 1920 it joined with the Dominion Police and became the Royal Canadian Mounted Police (RCMP), policing the whole country. Mounties also served in the South African War and both World Wars.'},
  {'title': 'A hero in the movies, a force still learning', 'body': 'Radio shows like Sergeant Preston of the Yukon, comic books and Hollywood films made the Mountie a hero. The RCMP’s Musical Ride and red serge are known around the world. But today many people also talk about hard parts of the story: how the police helped carry out government plans that hurt Indigenous families, such as sending children to residential schools. A good student of history can be proud of courage and honest about harm.'}],
 'vocab': [['Treaty', 'An agreement between nations. The numbered treaties of the West are agreements between First Nations and the Crown.'], ['Reserve', 'Land set aside for a First Nation under a treaty.'], ['Rebellion', 'A fight against a government.'], ['Gold rush', 'A fast rush of people to a place where gold was found.'], ['Serge', 'A kind of strong woollen cloth. The red serge is the Mountie’s dress uniform.'], ['Legacy', 'What is left behind for people later.', 'LEG-uh-see']],
 'quick_check': [
  mc('When did the Mounties become the RCMP?', ['1920', '1873', '1898'], 0, 'In 1920 the NWMP joined the Dominion Police.', {1: '1873 is when the NWMP began.', 2: '1898 was the Klondike.'}),
  mc('Who led the Mounties in the Yukon gold rush?', ['Sam Steele', 'Jerry Potts', 'Louis Riel'], 0, 'Sam Steele kept order in the Yukon.', {1: 'Potts was a guide in 1874.', 2: 'Riel led the Métis.'})],
 'explore': {'heading': 'Then and now', 'text': 'Pick a year from 1873 to today. Read what happened then. Then switch to see what it means today.', 'type': 'interactive', 'name': 'mountie-eras', 'title': 'The Mounties, then and now', 'height': 600, 'description': 'Real events. Each step has a “then” and a “now” view.'},
 'examples': [{'title': 'Look closer: why did the Mounties need to be fair?', 'steps': ['There were fewer than 300 Mounties and thousands of people across a huge land.', 'They could not rule by force. They needed people to trust them.', 'Being fair, and keeping your word, was the Mounties’ greatest tool. It is still true for leaders today.']}],
 'misconception': {'claim': '“The Mounties were heroes in every story.”', 'why': 'Many Mounties were brave and fair. But the force also followed government plans that hurt Indigenous families. History has many sides, and we can say both things.'},
 'practice': [
  mc('What did the three numbered treaties in Alberta, 6, 7 and 8, mostly do?', ['Set out agreements between First Nations and the Crown', 'Ended the railway', 'Created the Mounties'], 0, 'They were agreements about land, reserves and promises.', {1: 'The railway was not ended.', 2: 'The NWMP was made in 1873.'}),
  mc('Why did Sam Steele make gold-seekers bring a year of supplies?', ['So nobody would starve', 'To slow down the railway', 'To raise money'], 0, 'It kept people safe in a land with little food.', {1: 'No railway was involved there.', 2: 'The rule was for safety.'}),
  mc('Where did fighting begin in 1885?', ['Duck Lake', 'Fort Macleod', 'Dawson City'], 0, 'It began at Duck Lake in what is now Saskatchewan.', {1: 'Macleod was the first fort in 1874.', 2: 'Dawson was in the Yukon.'}),
  mc('What does RCMP stand for?', ['Royal Canadian Mounted Police', 'Red Coat Mountie Patrol', 'Royal Canada Military Police'], 0, 'It became the RCMP in 1920.', {1: 'Check the letters.', 2: 'The RCMP is a police force.'}),
  mc('Which TV or radio hero made the Mountie famous around the world?', ['Sergeant Preston of the Yukon', 'Captain Canada', 'The Lone Ranger'], 0, 'Sergeant Preston ran on radio from 1939 and on TV later.', {1: 'Not a real show.', 2: 'The Lone Ranger was an American cowboy.'}),
  mc('Think harder: what is one thing that can be both good and hard for people at the same time?', ['The arrival of the police stopped the whisky trade, and also brought huge changes for First Nations', 'Nothing, history is simple', 'The Mounties were always wrong'], 0, 'History usually has more than one side.', {1: 'History is rarely simple.', 2: 'That is also too simple.'})],
 'connections': {'real_world': 'You can see the red serge on Canada Day and Remembrance Day. Fort Macleod, Fort Calgary and Fort Walsh are now museums. The RCMP Musical Ride visits communities every summer.', 'think': 'The Mounties were fair when they had little power. What does a fair leader do when they have a lot of power?'},
 'activities': [
  ref('Galt Museum', 'First Nations people and the signing of the treaties', G + 'chapters/first-nations-people-and-the-signing-of-the-treaties', 'How treaties 6, 7 and 8 were made.'),
  ref('Galt Museum', 'The legacy of the NWMP today', G + 'chapters/the-legacy-of-the-nwmp-today', 'The Mountie in books, movies, radio and the Musical Ride.'),
  ref('Galt Museum', 'The railroad and the rebellion', G + 'the-railroad-and-the-rebellion', 'The Mounties and 1885.'),
  ref('Galt Museum', 'The growth of the force', G + 'the-growth-of-the-force', 'The Yukon, the South African War and the First World War.'),
  ref('Galt Museum', 'Establishment of a national police force', G + 'establishment-of-a-national-police-force', 'How the NWMP became the RCMP.'),
  ref('The Canadian Encyclopedia', 'The North-West Rebellion', 'http://www.thecanadianencyclopedia.ca/en/article/north-west-rebellion/', 'The 1885 events.'),
  ref('The Canadian Encyclopedia', 'The Red Coat Trail', 'http://www.thecanadianencyclopedia.ca/en/article/red-coat-trail/', 'A trail of the NWMP’s first posts.'),
  ref('The Canadian Encyclopedia', 'Bill Miner', 'http://www.thecanadianencyclopedia.ca/en/article/william-miner/', 'A famous train robber.'),
  ref('The Canadian Encyclopedia', 'Fort Edmonton', 'http://www.thecanadianencyclopedia.ca/en/article/fort-edmonton', 'A fur-trade fort.'),
  ref('Explore North', 'The Lost Patrol', 'http://www.explorenorth.com/library/history/lost_patrol.html', 'A true story of a patrol in the North.'),
  ref('CBC', 'The Mad Trapper (radio story)', 'https://www.cbc.ca/player/play/1661747298', 'A famous Arctic manhunt.', 'video'),
  ref('YouTube', 'The Mad Trapper (video)', 'https://www.youtube.com/watch?v=ArdK0XFy_-0', 'The story on film.', 'video'),
  ref('Sergeant Preston', 'Challenge of the Yukon: episodes', 'http://sergeantpreston.com/radio/challenge_of_the_yukon_1', 'The radio drama.', 'video'),
  ref('YouTube', 'Sergeant Preston of the Yukon (playlist)', 'https://www.youtube.com/playlist?list=PLeagipoZmyflV19I-HkrESjQ1Q2SNm-FH', 'The TV show.', 'video'),
  ref('Mr. Polsky', 'How Preston became a Mountie (comic)', '/ewExternalFiles/how-sergeant-preston-became-a-mountie.jpg', 'A comic page.', 'printable'),
  ref('Mr. Polsky', 'The case that made him a sergeant (comic)', '/ewExternalFiles/the-case-that-made-him-a-sergeant.jpg', 'A comic page.', 'printable'),
  ref('Glenbow Museum', 'Mavericks: an incorrigible history of Alberta', 'https://www.glenbow.org/mavericks/index.html', 'A student site about Alberta’s past.'),
  ref('Glenbow Museum', 'Mavericks: the Mounties', 'https://www.glenbow.org/mavericks/student/english/thm_moun/index.html', 'The Mounties in Alberta’s story.')]}
for nm in [('Forts', 'Fort Macleod', 'fort-macleod'), ('Forts', 'Fort Whoop-Up', 'fort-whoop-up'), ('Forts', 'Fort Saskatchewan', 'fort-saskatchewan'), ('Forts', 'Fort Walsh', 'fort-walsh'), ('Forts', 'Fort Carlton', 'fort-carlton'), ('Forts', 'Lethbridge', 'lethbridge'), ('Forts', 'Lower Fort Garry', 'lower-fort-garry'), ('Forts', 'Fort Dufferin', 'fort-dufferin'), ('Forts', 'Fort Pelly and Swan River Barracks', 'fort-pellyswan-river-barracks'), ('Forts', 'Fort Calgary', 'fort-calgary'), ('Forts', 'Fort Battleford', 'fort-battleford'), ('Forts', 'Fort Steele', 'fort-steele')]:
    THEN['activities'].append(ref('Galt Museum', nm[1], G + 'major-posts/' + nm[2], 'An NWMP post.'))
THEN['challenge'] = {'title': 'Two points of view', 'text': 'Pick one event from the timeline, such as Treaty 7 or 1885. Write a short paragraph from a Mountie’s point of view and another from a First Nations or Métis person’s point of view. How are they the same? How are they different?'}
THEN['grownups'] = 'This lesson follows the Mounties from 1873 to today, including Treaty 7, the 1885 Rebellion and the Klondike, and asks students to see more than one point of view. Ask your child: what is one thing the Mounties did well, and one thing that was hard for others?'

NEW_EXTRA = [
 {'title': 'Selling the West: “The Last Best West”', 'body': 'Canada paid for ads, posters and agents in Europe, the US and Britain. They showed golden wheat and happy families. They said the land was free and easy. The truth was much harder: winters were -40°C, summers brought hail and drought, and there were few neighbours.',
  'visual': compare_vis('The ad and the truth', ('What the posters said', ['Free land, rich soil', 'Mild weather', 'Quick riches']), ('What it was like', ['A lot of work to break the sod', 'Harsh winters, hail, drought', 'Lonely, far from town']), '#0f766e', '#be123c')},
 {'title': 'The railway brought people', 'body': 'The CPR sold land and ran “colonist cars”, cheap trains for settlers, along with their cows and furniture. Whole villages came together. In Alberta’s towns you can still find the railway station, the grain elevator and a main street laid out beside the track.'},
 {'title': 'Who came?', 'body': 'Ukrainians, Poles, Germans, Scandinavians, Icelanders, Americans, British, Doukhobors, Mennonites, Chinese and Japanese Canadians, and many more. Each group brought their food, music, churches and farming ideas. Some were invited, but some were not welcomed: Canada made laws that made it harder for Chinese and other newcomers to come or to farm.'},
 {'title': 'What’s in a name?', 'body': 'Place names tell stories. Alberta is named for Princess Louise Caroline Alberta, a daughter of Queen Victoria. Saskatchewan comes from a Cree name for a swift-flowing river. Calgary was named by Mountie Colonel James Macleod after a bay on the Isle of Mull in Scotland. Each name shows who was here, who came, and who got to choose.'}]
NEW_ACT = [
 ref('Canadian Museum of History', 'Advertising the West', 'http://www.historymuseum.ca/cmc/exhibitions/hist/advertis/ads1-01e.shtml', 'Real posters that sold the prairies.'),
 ref('Statistics Canada', '150 Years of Immigration (video)', 'https://www.statcan.gc.ca/en/sc/video/2016census-immigration', 'A short film on immigration since 1867.', 'video'),
 ref('Alberta Teachers’ Association', 'Letters from Settlers (interactive)', 'http://www.ataoc.ca/', 'Real letters written by settlers.', 'interactive'),
 ref('Canadian Railway History', 'Railways and immigration in Canada', 'https://histoiredurailhistory.ca/immigration_en.html', 'How trains carried newcomers.'),
 ref('YouTube', 'Settlement of the Western Plains (video)', 'https://www.youtube.com/watch?v=4H0Uzb5lCrE', 'A video about settling the plains.', 'video'),
 ref('Pier 21', 'Culture trunks', 'https://pier21.ca/discoveries-everyone/culture-trunks', 'What newcomers brought in their trunks.'),
 ref('Glenbow Museum', 'Mavericks: newcomers', 'https://www.glenbow.org/mavericks/student/english/thm_newc/index.html', 'Newcomers in Alberta’s story.'),
 ref('Glenbow Museum', 'Mavericks: railways', 'https://www.glenbow.org/mavericks/student/english/thm_rail/index.html', 'The railway in Alberta’s story.'),
 ref('Glenbow Museum', 'Mavericks: ranching', 'https://www.glenbow.org/mavericks/student/english/thm_rnch/index.html', 'Ranching in Alberta’s story.'),
 ref('Glenbow Museum', 'Mavericks: oil and gas', 'https://www.glenbow.org/mavericks/student/english/thm_oilg/index.html', 'Oil and gas in Alberta’s story.'),
 ref('Glenbow Museum', 'Mavericks: politics', 'https://www.glenbow.org/mavericks/student/english/thm_poli/index.html', 'Politics in Alberta’s story.'),
 ref('Glenbow Museum', 'Mavericks: the Mounties', 'https://www.glenbow.org/mavericks/student/english/thm_moun/index.html', 'The Mounties in Alberta’s story.'),
 ref('Glenbow Museum', 'Mavericks: the Union movement', 'https://www.glenbow.org/mavericks/student/english/thm_unin/index.html', 'Unions in Alberta’s story.'),
 ref('Glenbow Museum', 'Mavericks: post-war Alberta', 'https://www.glenbow.org/mavericks/student/english/thm_post/index.html', 'Alberta after the wars.'),
 ref('Glenbow Museum', 'Mavericks: wars', 'https://www.glenbow.org/mavericks/student/english/thm_war/index.html', 'Alberta in the wars.'),
 ref('Glenbow Museum', 'Mavericks: web links, knowledge hunts and glossaries', 'https://www.glenbow.org/mavericks/student/english/indxlink.html', 'More links and games.'),
 ref('Wikipedia', 'What is this Canadian city named after?', 'https://en.wikipedia.org/wiki/List_of_Canada_city_name_etymologies', 'A list of where city names come from.'),
 ref('The Canadian Encyclopedia', 'Cities, towns and populated places', 'https://www.thecanadianencyclopedia.ca/en/browse/places/cities-populated-places', 'Look up your community.'),
 ref('Knights Info', 'How provinces, territories and cities got their names', 'http://www.knightsinfo.ca/cities.html', 'A list of name stories.'),
 ref('Wikipedia', 'Place names in Canada of Indigenous origin', 'http://en.wikipedia.org/wiki/List_of_place_names_in_Canada_of_Aboriginal_origin', 'Names from First Nations, Métis and Inuit languages.')]
