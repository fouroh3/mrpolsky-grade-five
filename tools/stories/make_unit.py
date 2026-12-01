#!/usr/bin/env python3
"""Build content/units/stories-of-canada.json. Run: python3 tools/stories/make_unit.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content_lib import *
import r1_lessons as R1
import r2_lessons as R2
import r3_lessons as R3
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
U = 'social/stories-of-canada/'
A = 'assets/units/stories-of-canada/'
PDF = lambda f: f if f.startswith('/') else '/ewExternalFiles/' + f
def pdf(title, file, desc, who='Mr. Polsky'): return {'type': 'printable', 'provider': who, 'title': title, 'url': PDF(file), 'desc': desc}
def ref(provider, title, url, desc, t='reference'): return {'type': t, 'provider': provider, 'title': title, 'url': url, 'desc': desc}

L = []

# ---------------------------------------------------------------- 1 Confederation
L.append({
 'slug': 'canada-becomes-a-country', 'path': U + 'canada-becomes-a-country.html', 'card': A + 'cards/canada-becomes-a-country.svg',
 'title': 'How Canada Became a Country',
 'seo_title': 'How Canada Became a Country: Confederation, 1867 and the Provinces That Joined',
 'intro': 'In 1867, four colonies joined to make one new country. Then, one by one, more places joined. Watch Canada grow on the map.',
 'description': 'How did Canada become a country? Learn about Confederation in 1867 and when each province and territory joined, with an interactive map. Grade 5 Social Studies.',
 'teaches': 'Explain how Canada grew from four provinces in 1867 to ten provinces and three territories.',
 'learn_heading': 'One country from many colonies',
 'learn': [
  {'title': 'Before 1867, Canada was a set of separate colonies', 'body': 'Britain ruled several colonies in North America. First Nations, Métis and Inuit peoples had lived here for thousands of years. The colonies had separate governments and they worried about being weak on their own.',
   'visual': cards_vis('Four colonies', [('Province of Canada', 'Soon to be Ontario and Quebec'), ('Nova Scotia', 'On the Atlantic coast'), ('New Brunswick', 'Between the other colonies'), ('Not yet in', 'Most of today’s Canada')], '#1464ed')},
  {'title': 'On July 1, 1867, four colonies became one country', 'body': 'Leaders met in Charlottetown and Quebec City and then in London. Their plan was called Confederation. Ontario, Quebec, Nova Scotia and New Brunswick joined. Today, July 1 is Canada Day.'},
  {'title': 'More places joined, one at a time', 'body': 'Manitoba joined in 1870 and British Columbia in 1871. Prince Edward Island joined in 1873. Alberta and Saskatchewan joined in 1905, and Newfoundland in 1949.',
   'visual': steps_vis('Years places joined', [('1867', '4 provinces'), ('1905', 'Alberta, Saskatchewan'), ('1949', 'Newfoundland'), ('1999', 'Nunavut')], '#1464ed')},
  {'title': 'Joining brought promises, and not everyone was asked', 'body': 'British Columbia joined for a railway. Manitoba joined after Métis people made a list of rights. First Nations, Métis and Inuit peoples were not at the Confederation tables, though the land was their home.'}],
 'vocab': [['Confederation', 'The joining of colonies to make the country of Canada in 1867.', 'con-fed-er-AY-shun'], ['Colony', 'A place ruled by another country.'], ['Province', 'One of the ten big regions that make up most of Canada.'], ['Territory', 'A northern region of Canada: Yukon, Northwest Territories or Nunavut.'], ['Capital', 'The city where a government meets. Canada’s is Ottawa.'], ['Treaty', 'A written agreement between nations.']],
 'quick_check': [
  mc('In what year did Confederation happen?', ['1812', '1867', '1905'], 1, 'Canada became a country on July 1, 1867.', {0: '1812 was a war, not Confederation.', 2: '1905 is when Alberta and Saskatchewan joined.'}),
  mc('Which of these was one of the first four provinces?', ['Alberta', 'Nova Scotia', 'Manitoba'], 1, 'Ontario, Quebec, Nova Scotia and New Brunswick were first.', {0: 'Alberta joined in 1905.', 2: 'Manitoba joined in 1870.'})],
 'explore': {'heading': 'Watch Canada grow', 'text': 'Slide the year. Press Quiz me to guess when a glowing place joined.', 'type': 'interactive', 'name': 'canada-grows', 'title': 'Canada grows on the map', 'height': 600, 'description': 'The map uses real province shapes. Early borders were different, and every place was already home to First Nations, Métis and Inuit peoples.'},
 'examples': [{'title': 'Look closer: why would BC join?', 'steps': ['In 1871, British Columbia was far from Ontario and Quebec: 4,000 km, with mountains and prairie between.', 'Canada promised to build a railway to the coast within ten years.', 'A railway meant people, goods and mail could cross the whole country. That is why BC said yes.']}],
 'misconception': {'claim': '“Canada was the same size in 1867 as it is today.”', 'why': 'In 1867 Canada was only four provinces. It grew by adding places, mostly in the west and north, over more than 130 years.'},
 'practice': [
  mc('Which province joined because of a promise of a railway?', ['British Columbia', 'Prince Edward Island', 'Nunavut'], 0, 'Canada promised BC a railway to the Pacific.', {1: 'PEI joined in 1873, partly because of money troubles.', 2: 'Nunavut was created in 1999.'}),
  mc('Which two provinces joined together in 1905?', ['Manitoba and BC', 'Alberta and Saskatchewan', 'Ontario and Quebec'], 1, 'Alberta and Saskatchewan were created in 1905.', {0: 'Manitoba joined in 1870 and BC in 1871.', 2: 'Those two were original provinces in 1867.'}),
  mc('What does the word “Confederation” mean?', ['A big battle', 'Colonies joining to form one country', 'A railway'], 1, 'Confederation is the joining of colonies into a country.', {0: 'No battle created Canada in 1867.', 2: 'Confederation is not a railway.'}),
  mc('Which is the newest territory?', ['Yukon', 'Nunavut', 'Alberta'], 1, 'Nunavut was created in 1999 as the Inuit homeland.', {0: 'Yukon became a territory in 1898.', 2: 'Alberta is a province.'}),
  mc('Which group was NOT at the Confederation meetings?', ['Colonial politicians', 'First Nations, Métis and Inuit leaders', 'Business people'], 1, 'Indigenous peoples were not invited, even though it was their land.', {0: 'Politicians did most of the work.', 2: 'Business people took part too.'}),
  mc('Think harder: why did smaller colonies think joining was good?', ['They could share costs, build railways and be stronger together', 'They wanted to move to Britain', 'They had no leaders'], 0, 'Together they could share defence, trade and big projects like railways.', {1: 'They wanted a stronger home here.', 2: 'They had leaders; they wanted a stronger shared government.'})],
 'connections': {'real_world': 'You can see Confederation every July 1. Canada Day marks the day in 1867 when four colonies became one country. Look at a map of your province: when did it join?', 'think': 'Why might leaders want to ask everyone who lives on the land before they make a country? Who was not asked in 1867?'},
 'activities': [pdf('We Are a Country (Voices of Canada ch. 11)', 'CH%2011%20We%20are%20a%20Country.pdf', 'The textbook chapter on how Canada became a country. A scanned printable.'),
  ref('The Canadian Encyclopedia', 'Confederation in plain language', 'https://thecanadianencyclopedia.ca/en/article/confederation-plain-language-summary', 'A clear summary of how Confederation happened.'),
  ref('Canadian Museum of History', 'Stories of Confederation', 'https://historymuseum.ca/teachers-zone/stories-of-confederation', 'Short stories from the road to 1867.'),
  ref('National Film Board of Canada', '1867 and After', 'https://nfb.ca/film/1867_and_after/', 'A film about Confederation and what came after.', 'video')],
 'challenge': {'title': 'Your Confederation poster', 'text': 'Make a poster that shows when each province or territory joined. Use a different colour for each decade. Add one fact about your own province.'},
 'grownups': 'This lesson covers Confederation in 1867 and the order in which provinces and territories joined. Ask your child: which province joined last, and why do you think so many joined in the west?',
})

# ---------------------------------------------------------------- 2 CPR
L.append({
 'slug': 'building-the-railway', 'path': 'socialstudies-cpr.html', 'card': A + 'cards/building-the-railway.svg',
 'title': 'The Canadian Pacific Railway',
 'seo_title': 'The Canadian Pacific Railway: How Canada Built a Railway from Sea to Sea',
 'intro': 'Imagine building a railway 4,600 kilometres long through lakes, rock, prairie and the Rocky Mountains, using hand tools and dynamite. That is what happened from 1881 to 1885.',
 'description': 'The story of the Canadian Pacific Railway (CPR): why it was built, the hard parts, the last spike at Craigellachie in 1885, and the workers who built it. Interactive route map. Grade 5 Social Studies.',
 'teaches': 'Explain why the CPR was built and how it changed Canada, including the people who built it.',
 'learn_heading': 'A railway to join a country',
 'learn': [
  {'title': 'Canada needed a way to cross the country', 'body': 'In 1871, Canada promised British Columbia a railway. A railway could carry people, mail and goods from the Atlantic to the Pacific in days, not months.',
   'visual': big_vis('About 4,600 kilometres', '4,600 km', 'The length of the main line from Montreal to the Pacific coast.')},
  {'title': 'Building it was one of the hardest jobs ever tried', 'body': 'Crews blasted through the rock of the Canadian Shield, laid track across the prairie, and climbed the Rocky Mountains. In 1882, a crew laid about 670 km of track in one season. That was a record.'},
  {'title': 'Thousands of workers did the dangerous jobs', 'body': 'About 15,000 Chinese workers did some of the hardest and most dangerous work in the BC mountains. They were paid less than other workers. Hundreds died. Later, Canada made Chinese newcomers pay a head tax. The government apologized in 2006.',
   'visual': compare_vis('Who built it', ('The work', ['Blasting rock with dynamite', 'Building bridges over canyons', 'Hauling by hand and horse']), ('The workers', ['About 15,000 Chinese workers in BC', 'Many Irish, Italian and Canadian crews', 'Paid less if they were Chinese']))},
  {'title': 'The last spike was driven in 1885', 'body': 'On November 7, 1885, the two sides met at Craigellachie, BC. Donald Smith hammered in a plain iron spike. The first train from Montreal reached the coast in 1886.',
   'visual': steps_vis('CPR timeline', [('1871', 'Promise to BC'), ('1881', 'Building starts'), ('1885', 'Last spike'), ('1886', 'First train to the coast')])}],
 'vocab': [['Railway', 'Tracks and trains that carry people and goods.'], ['Transcontinental', 'Going all the way across a continent.', 'trans-con-tin-EN-tul'], ['Surveyor', 'A person who measures land and plans where a road or railway will go.'], ['Muskeg', 'Wet, spongy, swampy ground.'], ['Head tax', 'A fee Chinese newcomers had to pay to enter Canada, starting in 1885.'], ['Spike', 'A heavy nail used to hold railway track down.']],
 'quick_check': [
  mc('Why did Canada build the CPR?', ['To join the country from coast to coast', 'To find gold', 'To end a war'], 0, 'The railway tied Canada together and kept a promise to British Columbia.', {1: 'Gold was not the reason for the CPR.', 2: 'The CPR was about joining Canada, not a war.'}),
  mc('When was the last spike driven?', ['1867', '1885', '1905'], 1, 'On November 7, 1885 at Craigellachie.', {0: '1867 was Confederation.', 2: '1905 was when Alberta and Saskatchewan joined.'})],
 'explore': {'heading': 'Ride the CPR west', 'text': 'Slide the train from Montreal to the Pacific. Stop at each place to find out what made the work hard.', 'type': 'interactive', 'name': 'railway-lab', 'title': 'The CPR route, 1881 to 1885', 'height': 600, 'description': 'The route is drawn on a real map. The towns and dates are real.'},
 'meet': [{'name': 'A railway worker in the BC mountains', 'role': 'Imagined worker, based on real accounts of the 1880s', 'where': 'Fraser Canyon, British Columbia', 'when': '1883', 'accent': '#be123c',
   'intro': 'I came across the ocean for work. I blast rock and lay track.', 'mindset': 'The work is dangerous and the pay is unfair, but my family counts on the money.',
   'world': ['Drills holes in rock and sets dynamite', 'Camps in tents beside the river', 'Sends money home'],
   'qa': [{'q': 'Why is the work so dangerous?', 'a': 'We hang over cliffs and use dynamite. A mistake can bring down rock or a bridge.'}, {'q': 'Is the pay fair?', 'a': 'No. Chinese workers were paid less than other workers for the same dangerous jobs. Many people today think that was wrong.'}, {'q': 'What happens after the railway is finished?', 'a': 'Many of us stay in Canada, and then new laws make it hard for our families to join us. Later governments said sorry.'}],
   'source': 'Based on the Canadian Encyclopedia and the Canadian Museum of History. Imagined conversation; the facts are real.'}],
 'examples': [{'title': 'Look closer: why was the route hard?', 'steps': ['The railway crossed three kinds of land: rock and lakes, flat prairie, and mountains.', 'Each needed different skills. Prairie was fast. The Shield and the mountains were slow, dangerous and costly.', 'That is why the railway cost so much money and took four years.']}],
 'misconception': {'claim': '“Canadian workers built the whole railway.”', 'why': 'Many people did, including about 15,000 Chinese workers in BC. They did some of the hardest jobs for less pay, and their story belongs in Canada’s history.'},
 'practice': [
  mc('Which part of the CPR was the fastest to build?', ['The Rocky Mountains', 'The flat prairie', 'North of Lake Superior'], 1, 'The prairie was flat, so crews laid hundreds of kilometres in a season.', {0: 'The mountains were the slowest, steepest and most dangerous.', 2: 'The Lake Superior section was very hard and costly.'}),
  mc('What was driven at Craigellachie in 1885?', ['A gold spike', 'A plain iron spike', 'A flag pole'], 1, 'Donald Smith drove a plain iron spike.', {0: 'It was an ordinary spike, not gold.', 2: 'It was a spike, to hold track down.'}),
  mc('Which group of workers did very dangerous jobs for lower pay?', ['Chinese workers', 'Government leaders', 'Newspaper writers'], 0, 'About 15,000 Chinese workers built the BC section.', {1: 'Leaders did not do the building.', 2: 'Writers were not on the track crews.'}),
  mc('How did the railway change Canada?', ['It made it quicker to move people and goods across the country', 'It stopped immigration', 'It made the country smaller'], 0, 'The trip across Canada went from months to about a week.', {1: 'It helped bring settlers west.', 2: 'The railway tied the country together.'}),
  mc('Why did towns grow every 15 km or so along the tracks?', ['Steam engines needed water and fuel', 'Trains were too short', 'Farmers did not like trains'], 0, 'Steam trains had to stop to refill.', {1: 'Train length was not the reason.', 2: 'Farmers often liked the railway because it carried their grain.'}),
  mc('Think harder: a railway helped settlers move west. Who might it have hurt?', ['First Nations and Métis peoples, whose lands and ways of life were changed', 'Nobody', 'Only railway workers'], 0, 'Railways and settlers changed prairie life for the First Nations and Métis who already lived there.', {1: 'Big projects usually help some people and hurt others.', 2: 'Many more people were affected.'})],
 'connections': {'real_world': 'Trains still carry grain from Alberta farms to the coast, and passengers ride the Rocky Mountaineer through the same mountains. Calgary, Medicine Hat and Banff all grew because of the railway.', 'think': 'The railway made the country smaller in travel time and made some people’s lives harder. Is a big project worth it if it hurts some people?'},
 'activities': [pdf('Building Canada (Voices of Canada ch. 8)', 'Ch%208%20Building%20Canada.pdf', 'The textbook chapter on the CPR and building Canada. A scanned printable.'),
  pdf('Stories of Canada vocabulary 1', 'Vocabulary-1.pdf', 'A printable word list for this unit.'),
  pdf('Understanding a coat of arms', 'Understanding%20A%20Coat%20of%20Arms.jpg', 'Learn what the symbols on a coat of arms mean, including the Canadian motto “A Mari Usque Ad Mare” (from sea to sea).'),
  ref('Canadian Museum of History', 'The rail from sea to sea', 'https://www.historymuseum.ca/history-hall/the-rail-from-sea-to-sea/', 'Photos and stories about the railway and Canada.'),
  ref('The Canadian Encyclopedia', 'The last spike', 'https://thecanadianencyclopedia.ca/index.php/en/article/the-last-spike', 'What happened at Craigellachie in November 1885.'),
  ref('Historica Canada', 'Heritage Minute: Nitro', 'https://www.historicacanada.ca/productions/minutes/nitro', 'A one-minute film about Chinese railway workers and nitroglycerin.', 'video')],
 'challenge': {'title': 'Write a railway worker’s letter', 'text': 'Pick a job on the railway (surveyor, track layer, cook or blaster). Write a letter home that tells the truth about the work, the weather and the pay.'},
 'grownups': 'This lesson is about the CPR (1881–1885) and the people who built it, including the Chinese workers and the later head tax. Ask your child: if you could ride the train across Canada today, what would you look for out the window?',
})

# ---------------------------------------------------------------- 3 NWMP
L.append({
 'slug': 'the-march-west', 'path': 'socialstudies-nwmp-links.html', 'card': A + 'cards/the-march-west.svg',
 'title': 'The Mounties and the March West',
 'seo_title': 'The North-West Mounted Police and the March West of 1874',
 'intro': 'In 1874 about 275 men set out across the prairie with wagons, horses and cattle. Some got lost. Many nearly gave up. Make the choices they had to make.',
 'description': 'The story of the North-West Mounted Police (NWMP) and the 1874 March West: why they were created, the route to Fort Macleod, and what it meant for First Nations. Interactive route. Grade 5 Social Studies.',
 'teaches': 'Describe the creation of the NWMP, the March West and how it affected life in the west.',
 'learn_heading': 'Police on the prairie',
 'learn': [
  {'title': 'Canada created a police force for the West', 'body': 'In 1873 the government made the North-West Mounted Police. People worried about whisky traders and violence on the prairies. In 1873, at least 20 Nakoda (Assiniboine) people were killed in the Cypress Hills.',
   'visual': steps_vis('NWMP timeline', [('1873', 'NWMP created'), ('1874', 'March West'), ('1877', 'Treaty 7'), ('1920', 'Becomes the RCMP')], '#9a1b1b')},
  {'title': 'The March West was a very hard trip', 'body': 'In July 1874 about 275 men set out from Manitoba. They travelled about 1,300 km. They dealt with heat, thirst, grasshoppers, cold and poor maps.',
   'visual': big_vis('About 1,300 kilometres', '1,300 km', 'About the distance from Winnipeg to Fort Macleod by the route they took, mostly on foot, with horses, oxen and wagons.', '#9a1b1b')},
  {'title': 'Guides who knew the land mattered most', 'body': 'Jerry Potts, a Métis guide, knew the prairie and spoke Blackfoot. He led the force to Fort Whoop-Up, and to the Oldman River where they built Fort Macleod.'},
  {'title': 'The Mounties and First Nations made agreements', 'body': 'In 1877, Treaty 7 was signed in southern Alberta by the Blackfoot Confederacy, the Tsuut’ina and the Stoney Nakoda. Treaties are promises between nations, and they still matter today.'}],
 'vocab': [['NWMP', 'The North-West Mounted Police, a force created in 1873. Today it is the RCMP.'], ['March West', 'The 1874 trip from Manitoba to what is now southern Alberta.'], ['Treaty', 'An agreement between nations. Treaty 7 covers southern Alberta.'], ['Fort', 'A built place for defence, trade or police.'], ['Scout', 'A person who knows the land and leads others.'], ['Whisky trade', 'Traders who sold alcohol and caused harm in the 1870s.']],
 'quick_check': [
  mc('When did the March West start?', ['1874', '1905', '1867'], 0, 'The march began in July 1874.', {1: '1905 is when Alberta became a province.', 2: '1867 was Confederation.'}),
  mc('Who helped guide the Mounties to Fort Macleod?', ['Jerry Potts', 'Sir John A. Macdonald', 'Louis Riel'], 0, 'Jerry Potts was a Métis guide who knew the prairie.', {1: 'Macdonald was Prime Minister, not a guide.', 2: 'Riel was a Métis leader in Manitoba.'})],
 'explore': {'heading': 'Make the choices on the March West', 'text': 'Step along the trail. At three stops, decide what to do. Find out what really happened.', 'type': 'interactive', 'name': 'march-west-lab', 'title': 'The March West, 1874', 'height': 600, 'description': 'Real places and events. The choices are based on what the Mounties faced.'},
 'meet': [{'name': 'Jerry Potts', 'role': 'Guide and interpreter, c. 1840–1896', 'where': 'The Alberta prairie', 'when': '1874', 'accent': '#9a1b1b',
   'intro': 'I know these hills and rivers. I speak Blackfoot, and other languages too.', 'mindset': 'The land is a map in my head. I see every river, hill and trail.',
   'world': ['Guides the Mounties across the prairie', 'Translates between people', 'Knows the Blackfoot people and the land'],
   'qa': [{'q': 'Why did the Mounties need you?', 'a': 'They did not know the land. Good maps did not exist, and the prairie looks the same in every direction.'}, {'q': 'What did you do?', 'a': 'I led the force to the Oldman River, found water and told them where to build. Later I worked for the police for about twenty years.'}, {'q': 'How did you speak with so many people?', 'a': 'My mother was Piikani and my father was Scottish, so I grew up between two worlds and learned several languages.'}],
   'source': 'Based on the Canadian Encyclopedia article on Jerry Potts. Imagined conversation; the facts are real.'}],
 'examples': [{'title': 'Look closer: why was the march so hard?', 'steps': ['The route crossed dry prairie with little water. Poor maps made the force lose their way.', 'The animals were weak. Many horses and oxen died on the way.', 'A guide who knew the land saved them. People who know a place can solve problems outsiders cannot.']}],
 'misconception': {'claim': '“The Mounties arrived and everything was peaceful right away.”', 'why': 'The first winter was hard. The police helped end the whisky trade, but the buffalo were disappearing, and First Nations people faced hunger and big changes. Treaty 7 was signed in 1877.'},
 'practice': [
  mc('Why was the NWMP created in 1873?', ['To bring law and order to the West', 'To fight a war with the US', 'To build the railway'], 0, 'The government wanted order on the prairies and to stop the whisky trade.', {1: 'There was no war with the US.', 2: 'The CPR was built by a company, not the police.'}),
  mc('About how far was the March West?', ['About 130 km', 'About 1,300 km', 'About 13,000 km'], 1, 'About 1,300 km, mostly on foot and with wagons.', {0: 'That is far too short.', 2: 'That is far too long.'}),
  mc('Which of these was a hardship on the March West?', ['Grasshoppers, thirst and cold', 'Too many roads', 'Too much food'], 0, 'The force dealt with thirst, grasshoppers, cold and weak animals.', {1: 'There were no real roads.', 2: 'They ran short of food and water.'}),
  mc('What is Treaty 7?', ['An agreement signed in 1877 in southern Alberta', 'A railway map', 'A law about wheat'], 0, 'Treaty 7 was signed by the Blackfoot Confederacy, the Tsuut’ina and the Stoney Nakoda.', {1: 'A treaty is an agreement, not a map.', 2: 'It was about land and relationships, not wheat.'}),
  mc('Who is Jerry Potts?', ['A Métis guide and interpreter', 'The first Prime Minister', 'A railway builder'], 0, 'He guided the Mounties and spoke several languages.', {1: 'The first Prime Minister was Sir John A. Macdonald.', 2: 'He worked with the police, not the railway.'}),
  mc('Think harder: why do people keep talking about treaties today?', ['They are promises that still matter', 'They are decorations', 'They are only for the police'], 0, 'Treaties are agreements between nations, and Canada is still working to keep them.', {1: 'Treaties are legal promises.', 2: 'Treaties are between Indigenous nations and the Crown.'})],
 'connections': {'real_world': 'Fort Macleod, Alberta, still has a Mounted Police museum. Every RCMP officer wears the famous red serge on special days. The RCMP began as the NWMP.', 'think': 'Why would a guide who knew the land be more valuable than a bigger cannon?'},
 'activities': [pdf('NWMP: a brief history', 'NWMP%20Brief%20History.pdf', 'A printable history of the North-West Mounted Police.'),
  pdf('Stories of Canada vocabulary 2', 'Vocabulary-2.pdf', 'Words for the NWMP and Famous Five lessons.'),
  ref('The Canadian Encyclopedia', 'North-West Mounted Police', 'https://www.thecanadianencyclopedia.ca/en/article/north-west-mounted-police', 'A complete article about the force and its history.'),
  ref('Canada’s History (canadaehx)', 'The March West', 'https://canadaehx.com/2024/09/24/the-march-west', 'A short, readable story of the March West.'),
  ref('National Film Board of Canada', 'Days of Whiskey Gap', 'https://nfb.ca/film/days-of-whiskey-gap/', 'A film from the NFB about the whisky trade era.', 'video')],
 'challenge': {'title': 'Pack the wagon', 'text': 'You have room for 10 items for a 3-month trip across the prairie. List your 10. Explain why you chose each. Which would you leave behind?'},
 'grownups': 'This lesson covers the NWMP (1873), the March West (1874) and Treaty 7 (1877). Ask your child: if you had to cross an unknown place, who would you ask for help?',
})

# ---------------------------------------------------------------- 4 Newcomers
L.append({
 'slug': 'settling-the-west', 'path': 'socialstudies-newcomerslinks.html', 'card': A + 'cards/settling-the-west.svg',
 'title': 'Newcomers: Settling the West',
 'seo_title': 'Settling the West: Homesteaders, Newcomers and the Last Best West',
 'intro': 'Imagine being offered 160 acres of land for just $10. All you have to do is live on it, build a house and farm it for three years. Could you do it?',
 'description': 'Why did newcomers come to Alberta and the Prairies? Learn about homesteading, the Last Best West, and meet John Ware and Stephan G. Stephansson. Play the homestead game. Grade 5 Social Studies.',
 'teaches': 'Explain why newcomers settled the West and how settlement changed the lives of the people already there.',
 'learn_heading': 'A land offer that changed the West',
 'learn': [
  {'title': 'Canada wanted people to farm the prairies', 'body': 'After the railway, Canada advertised across Europe, the US and beyond. A free-land offer, called a homestead, gave 160 acres for a $10 fee. The slogan was “The Last Best West”.',
   'visual': big_vis('160 acres for $10', '160 acres', 'One quarter-section of land, for a $10 fee. About 65 hectares, or more than 60 soccer fields.', '#c2410c')},
  {'title': 'Homesteaders had to “prove up”', 'body': 'To earn the land, you had to live on it for three years, build a house and break (plough) about 30 acres. Many families lived in tents, then sod houses made of cut grass.',
   'visual': steps_vis('Prove up', [('Year 1', 'Build a shelter, start breaking the sod'), ('Year 2', 'Plant crops, dig a well'), ('Year 3', '30 acres broken and a real house')], '#c2410c')},
  {'title': 'People came from many places', 'body': 'Settlers came from Britain, the US, Ukraine, Poland, Germany, Iceland, China and many more places. Each group brought food, music, languages and farming ideas. Alberta’s communities are still shaped by these newcomers.'},
  {'title': 'Settlement changed life for people already here', 'body': 'First Nations and Métis peoples had lived on the prairies for thousands of years. As settlers arrived and the buffalo vanished, treaties were signed and many people were moved onto reserves. This part of the story matters too.'}],
 'vocab': [['Homestead', 'A farm claim, usually 160 acres, that a settler got for a small fee.'], ['Prove up', 'To meet the rules to earn the title (ownership) of a homestead.'], ['Sod house', 'A house built from blocks of earth and grass.'], ['Immigrant', 'A person who comes to live in a new country.'], ['Settler', 'A newcomer who moves to a place to farm or live.'], ['Pioneer', 'One of the first people to settle a place.']],
 'quick_check': [
  mc('How much did a homestead cost?', ['$10', '$1,000', 'It was free, with no fee'], 0, 'A homestead cost a $10 fee for 160 acres.', {1: 'That would be far too costly for most newcomers.', 2: 'There was a $10 fee.'}),
  mc('What did a settler need to do to “prove up”?', ['Live there, build a home and plough 30 acres', 'Mine for gold', 'Join the police'], 0, 'Three years of living there, a house and about 30 acres broken.', {1: 'That was a different dream.', 2: 'The police were a separate job.'})],
 'explore': {'heading': 'Prove up your homestead', 'text': 'You have three years. Pick what to do each season. Can you earn the land?', 'type': 'interactive', 'name': 'homestead-lab', 'title': 'Homestead game', 'height': 600, 'description': 'The rules are real. The weather events and amounts are pretend.'},
 'meet': [
  {'name': 'John Ware', 'role': 'Cowboy and rancher, c. 1845–1905', 'where': 'Southern Alberta', 'when': '1882–1905', 'accent': '#b45309',
   'intro': 'I came to Alberta with a herd of cattle and I stayed to ranch.', 'mindset': 'Horses and cattle are my life. Work hard, be fair, and let your skill speak.',
   'world': ['Rides and trains horses', 'Runs a ranch near the foothills', 'Known across the West as a great cowboy'],
   'qa': [{'q': 'How did you get to Alberta?', 'a': 'I was born into slavery in the United States, and later I worked as a cowboy. In 1882 I helped drive a herd of cattle from the US to Alberta.'}, {'q': 'Why were you famous?', 'a': 'For my skill with horses and cattle. People trusted me, and neighbours spoke of my kindness.'}, {'q': 'What happened to you?', 'a': 'I settled and raised a family. I died in 1905. A creek and a school in Alberta carry my name.'}],
   'source': 'Based on the Canadian Encyclopedia and Alberta Heritage sources. Imagined conversation; the facts are real.'},
  {'name': 'Stephan G. Stephansson', 'role': 'Farmer and poet, 1853–1927', 'where': 'Markerville, Alberta', 'when': '1889–1927', 'accent': '#0e7490',
   'intro': 'I farm all day, and I write poems at night.', 'mindset': 'A person can work the land and also write about the big ideas of life.',
   'world': ['Moved from Iceland, then the US, then Alberta', 'Wrote poetry in Icelandic', 'Farmed near Red Deer, Alberta'],
   'qa': [{'q': 'Why did you leave Iceland?', 'a': 'Many Icelanders left because farmland was scarce and life was hard. Canada offered land.'}, {'q': 'When do you write?', 'a': 'Often at night after the farm work is done, by lamplight.'}, {'q': 'Why does your poetry matter?', 'a': 'I wrote about nature, peace and fairness. Today, many people in Iceland know my poems.'}],
   'source': 'Based on the Canadian Encyclopedia. Imagined conversation; the facts are real.'}],
 'examples': [{'title': 'Look closer: why a sod house?', 'steps': ['The prairie has few trees, so wood was costly.', 'But the prairie has thick sod, full of grass roots. Settlers cut it into blocks and stacked them like bricks.', 'Sod houses were cheap, warm in winter and cool in summer, but leaky and dusty.']}],
 'misconception': {'claim': '“The prairies were empty before the settlers came.”', 'why': 'The prairies were home to First Nations and Métis peoples for thousands of years. Settlers moved onto land that was already someone’s home.'},
 'practice': [
  mc('What did Clifford Sifton’s advertising call the prairies?', ['The Last Best West', 'The Lost Land', 'The Northern Frontier'], 0, 'The slogan was “The Last Best West”.', {1: 'That would not attract settlers.', 2: 'It was not the slogan.'}),
  mc('Why were sod houses so common on the prairie?', ['Wood was scarce, but sod was everywhere', 'Sod was fashionable', 'The government made everyone live in them'], 0, 'Trees were scarce, and sod was free.', {1: 'Fashion had nothing to do with it.', 2: 'Settlers chose them to save money.'}),
  mc('How long did a homesteader have to live on the land?', ['Three years', 'One week', 'Twenty years'], 0, 'About three years of living on the claim.', {1: 'That would not be enough to build a farm.', 2: 'The rule was three years.'}),
  mc('Which place did Stephan G. Stephansson come from before Alberta?', ['Iceland', 'China', 'Italy'], 0, 'He was born in Iceland.', {1: 'Many Chinese newcomers came, but he did not.', 2: 'He was not Italian.'}),
  mc('Who already lived on the prairies when homesteaders arrived?', ['First Nations and Métis peoples', 'Nobody', 'Only the police'], 0, 'People had lived there for thousands of years.', {1: 'The land was never empty.', 2: 'The police arrived in 1874.'}),
  mc('Think harder: why did so many people from so many countries come?', ['They hoped for land, safety and a better life', 'They were forced to come by law', 'They had nothing else to do'], 0, 'Many people were looking for land, freedom or safety.', {1: 'Most chose to come.', 2: 'Moving was hard; they had real reasons.'})],
 'connections': {'real_world': 'Look at the names on a map of Alberta: Markerville, Ukrainian, Icelandic, Dutch and German communities are everywhere. Many Albertans today can trace a family story back to a homestead.', 'think': 'Ask a family member: where did your family come from, and why did they move? What did they bring with them?'},
 'activities': [pdf('Promoting settlement in the West', 'Promoting%20Settlement%20in%20the%20West.pdf', 'How Canada advertised for settlers. A printable with posters and questions.'),
  pdf('Newcomers diary', 'Newcomers%20Diary%202016.pdf', 'Write a diary as a newcomer to Alberta.'),
  pdf('Changing ways (Voices of Canada ch. 9)', 'Ch%209%20Changing%20Ways.pdf', 'The textbook chapter on how life changed. A scanned printable.'),
  pdf('Where in the world does my family come from?', '/News/ewExternalFiles/Where%20in%20the%20World%20does%20my%20Family%20come%20from.pdf', 'A family heritage activity.'),
  pdf('Alberta newcomer 1: Barons Josef and Endre Csavossy', '1%20Barons%20Josef%20&%20Endre%20Csavossy.pdf', 'Hungarian newcomers to Alberta.'),
  pdf('Alberta newcomer 2: Charles Ora Card', '2%20Charles%20Ora%20Card.pdf', 'The founder of Cardston.'),
  pdf('Alberta newcomer 3: George Pocaterra', '3%20George%20Pocaterra.pdf', 'An Italian rancher in the foothills.'),
  pdf('Alberta newcomer 4: Jimmie Condon', '4%20Jimmie%20Condon.pdf', 'A newcomer’s story.'),
  pdf('Alberta newcomer 5: John Ware', '5%20John%20Ware.pdf', 'A famous Alberta cowboy and rancher.'),
  pdf('Alberta newcomer 6: Stephan Stephansson', '6%20Stephan%20Stephansson.pdf', 'An Icelandic poet-farmer.'),
  pdf('Alberta newcomer 7: Wong Yet', '7%20Wong%20Yet.pdf', 'A Chinese Canadian pioneer in Alberta.')],
 'challenge': {'title': 'Your family’s journey', 'text': 'Interview a grown-up about your family’s story of coming to Canada or to Alberta. Make a map of the journey with dates, and add a photo or drawing.'},
 'grownups': 'This lesson covers homesteading, the Last Best West and the many peoples who came to Alberta, and notes that First Nations and Métis peoples were already there. Ask your child: what did your family bring with them when they came?',
})

# ---------------------------------------------------------------- 5 Famous Five
L.append({
 'slug': 'the-famous-five', 'path': 'social-studies-famousfive.html', 'card': A + 'cards/the-famous-five.svg',
 'title': 'The Famous Five and the Persons Case',
 'seo_title': 'The Famous Five and the Persons Case: Are Women Persons? (1929)',
 'intro': 'In the 1920s the law said a woman was not a “person” when it came to the Senate. Five Alberta women took on the law, and they won. This is their story.',
 'description': 'The Famous Five and the Persons Case: Emily Murphy, Nellie McClung, Louise McKinney, Henrietta Muir Edwards and Irene Parlby, and the 1929 ruling that women are persons. Interactive court timeline. Grade 5 Social Studies.',
 'teaches': 'Describe how the Famous Five worked for women’s rights, and explain the importance of the Persons Case.',
 'learn_heading': 'Five women and one big question',
 'learn': [
  {'title': 'Meet five Alberta women', 'body': 'Emily Murphy, Nellie McClung, Louise McKinney, Henrietta Muir Edwards and Irene Parlby. Each worked for fairness: for the vote, for families, for women’s legal rights.',
   'visual': cards_vis('The Famous Five', [('Emily Murphy', 'First woman judge in the British Empire'), ('Nellie McClung', 'Writer and speaker, Alberta MLA'), ('Louise McKinney', 'One of the first women elected to a legislature in the Empire'), ('Henrietta Muir Edwards', 'Wrote about women’s rights in law'), ('Irene Parlby', 'Alberta cabinet minister')], '#7c3aed')},
  {'title': 'The law said women were not “persons”', 'body': 'An old law said only “qualified persons” could join the Senate. For years, courts said that did not include women. Emily Murphy’s court was even challenged because she was a woman.'},
  {'title': 'They asked the court, and lost, then won', 'body': 'In 1928 the Supreme Court of Canada said no. The five women appealed to the highest court of the British Empire in London. On October 18, 1929, that court said yes: women are persons.',
   'visual': steps_vis('Persons Case timeline', [('1927', 'The five ask the court'), ('1928', 'Supreme Court: no'), ('1929', 'Privy Council: yes'), ('1930', 'First woman senator')], '#7c3aed')},
  {'title': 'The work was not finished', 'body': 'Women won more rights, but many people were still left out. Status First Nations people could not vote federally until 1960. And some of the Famous Five held ideas we now see as wrong, such as unfair beliefs about disability. We can learn from their courage and still be honest about their mistakes.'}],
 'vocab': [['Persons Case', 'The court case of 1927–1929 that decided women are “persons” under Canadian law.'], ['Senate', 'The part of Canada’s Parliament whose members are appointed.'], ['Suffrage', 'The right to vote.', 'SUF-rij'], ['Appeal', 'To ask a higher court to look at a decision again.'], ['Magistrate', 'A judge in a lower court.'], ['Equality', 'Being treated fairly, with the same rights.']],
 'quick_check': [
  mc('In what year did the highest court say women are persons?', ['1929', '1867', '1960'], 0, 'On October 18, 1929.', {1: '1867 was Confederation.', 2: '1960 is when status First Nations people got the federal vote.'}),
  mc('How many women were in the Famous Five?', ['Three', 'Five', 'Seven'], 1, 'Five Alberta women, as the name says.', {0: 'The name gives a clue.', 2: 'The name gives a clue.'})],
 'explore': {'heading': 'Walk through the Persons Case', 'text': 'Step from 1916 to 1930. Be the judge in 1928. Then switch to see when different groups of Canadians won the vote.', 'type': 'interactive', 'name': 'persons-case', 'title': 'The Persons Case', 'height': 600, 'description': 'Real dates from Canadian history. Rules differed by province, so the voting lines are simplified.'},
 'meet': [
  {'name': 'Emily Murphy', 'role': 'Magistrate and writer, 1868–1933', 'where': 'Edmonton, Alberta', 'when': '1916–1929', 'accent': '#be123c',
   'intro': 'I am a judge in Edmonton, and I am told I am not a “person”.', 'mindset': 'If the law is unfair, ask the law to change.',
   'world': ['Judge in a women’s court', 'Writes books and newspaper pieces', 'Leads the Persons Case'],
   'qa': [{'q': 'Why do you need the court?', 'a': 'Lawyers argue my decisions are not legal, because I am a woman. I want a clear ruling.'}, {'q': 'Why ask the Supreme Court?', 'a': 'It decides what the law means. I can ask a question, and the court has to answer.'}, {'q': 'What do people say about your ideas?', 'a': 'Not all of my ideas were fair. I supported some wrong beliefs about people with disabilities and about race. Today we see those as mistakes.'}],
   'source': 'Based on The Canadian Encyclopedia and Famous5.ca. Imagined conversation; the facts are real.'},
  {'name': 'Nellie McClung', 'role': 'Writer, speaker and MLA, 1873–1951', 'where': 'Manitoba and Alberta', 'when': '1914–1930', 'accent': '#1464ed',
   'intro': 'I use words and humour to change people’s minds.', 'mindset': 'Never retract, never explain, never apologize, get the thing done and let them howl.',
   'world': ['Writes best-selling books', 'Speaks at big meetings', 'Elected to the Alberta legislature in 1921'],
   'qa': [{'q': 'How did you help women get the vote?', 'a': 'In Manitoba in 1914 I acted in a play that pretended men were asking women for the vote. The audience laughed, and then they thought.'}, {'q': 'Why did you join the Persons Case?', 'a': 'Winning the vote was not enough. Women also needed to be allowed to hold public office.'}, {'q': 'Was everything you said fair?', 'a': 'No. Like others, I supported some ideas that harmed people. Honest history includes that.'}],
   'source': 'Based on The Canadian Encyclopedia. Imagined conversation; the facts are real. The quoted line about never retreating is one she is famous for.'}],
 'examples': [{'title': 'Look closer: what does “persons” mean?', 'steps': ['The law from 1867 said “qualified persons”. At that time, people usually meant men.', 'In 1928 the Supreme Court read the words the way people understood them in 1867.', 'In 1929 the final court said the Constitution is like a living tree. It can grow with the times. So “persons” includes women.']}],
 'misconception': {'claim': '“After 1929 every woman in Canada had equal rights.”', 'why': 'The ruling was a big step, but many women were still left out. For example, status First Nations women could not vote federally until 1960.'},
 'practice': [
  mc('Which group of five women made up the Famous Five?', ['Five Alberta women', 'Five Prime Ministers', 'Five senators'], 0, 'Emily Murphy, Nellie McClung, Louise McKinney, Henrietta Muir Edwards and Irene Parlby.', {1: 'Canada has not had five women Prime Ministers in a row.', 2: 'The five were not senators.'}),
  mc('What court made the final decision in 1929?', ['The Privy Council in London', 'Your local court', 'The Senate'], 0, 'The highest court of the British Empire at the time.', {1: 'It was a national question.', 2: 'The Senate is not a court.'}),
  mc('What did Lord Sankey compare the Constitution to?', ['A living tree', 'A stone wall', 'A river'], 0, 'He said it is a living tree that can grow.', {1: 'A wall does not grow.', 2: 'He used a tree, not a river.'}),
  mc('Who was Canada’s first woman senator?', ['Cairine Wilson', 'Nellie McClung', 'Emily Murphy'], 0, 'Cairine Wilson was named in 1930.', {1: 'McClung was never a senator.', 2: 'Murphy hoped to be named but was not.'}),
  mc('When did status First Nations people get the federal vote?', ['1960', '1918', '1929'], 0, 'It took until 1960.', {1: '1918 was when most women could vote.', 2: '1929 was the Persons Case.'}),
  mc('Think harder: why is it important to be honest about heroes’ mistakes?', ['Real people are not perfect, and we learn from the whole story', 'It makes heroes look worse', 'It is not important'], 0, 'Honest history helps us learn without pretending anyone was perfect.', {1: 'Honesty shows the complete picture.', 2: 'It is important for fairness.'})],
 'connections': {'real_world': 'Every October 18 is Persons Day in Canada. In Calgary and Ottawa, statues of the Famous Five stand on Parliament Hill and in Olympic Plaza.', 'think': 'Which rule today would you ask a court to look at again? Who should be asked about it?'},
 'activities': [pdf('Emily Murphy', 'Emily%20Murphy.pdf', 'A printable biography.'), pdf('Nellie McClung', 'Nellie%20McClung.pdf', 'A printable biography.'),
  pdf('Louise McKinney', 'Louise%20McKinney.pdf', 'A printable biography.'), pdf('Louise McKinney: more about her', 'LouiseMcKinneyAbout.pdf', 'More about Louise McKinney.'),
  pdf('Henrietta Muir Edwards', 'Henrietta%20Muir%20Edwards.pdf', 'A printable biography.'), pdf('Henrietta Edwards: more about her', 'HenriettaEdwardsAbout.pdf', 'More about Henrietta Muir Edwards.'),
  pdf('Irene Parlby', 'Irene%20Parlby.pdf', 'A printable biography.'), pdf('Milestones for Canadian women', 'Milestones%20For%20Canadian%20Women.pdf', 'A timeline of women’s firsts in Canada.'),
  ref('Famous 5 Foundation', 'The Famous 5', 'https://www.famous5.ca/achievements', 'Achievements of each of the five women.'),
  ref('Historica Canada', 'Heritage Minute: Emily Murphy', 'https://historicacanada.ca/productions/minutes/emily-murphy', 'A one-minute film about Emily Murphy.', 'video'),
  ref('LearnAlberta', 'The Famous Five (Grade 5 Social Studies)', 'https://www.learnalberta.ca/content/ssoc5/html/famousfive_cc_references.html', 'Alberta’s learning resource on the Famous Five.')],
 'challenge': {'title': 'Argue the case', 'text': 'Pretend you are one of the Famous Five’s lawyers. Write three reasons the word “persons” should include women. Then write one reason a judge in 1928 might say no.'},
 'grownups': 'This lesson tells the Persons Case (1927–1929) and who was still left out. It also names that some of the Famous Five held views now seen as wrong. Ask your child: how can we admire someone’s courage and still talk about their mistakes?',
})

# ---------------------------------------------------------------- 6 Votes
L.append({
 'slug': 'votes-for-everyone', 'path': U + 'votes-for-everyone.html', 'card': A + 'cards/votes-for-everyone.svg',
 'title': 'Who Could Vote? The Fight for the Vote',
 'seo_title': 'Who Could Vote in Canada? Women, Chinese and Indigenous Canadians and the Right to Vote',
 'intro': 'Voting seems simple today. But for a long time, many Canadians were not allowed to vote. Slide through time to see who could, and when.',
 'description': 'When could women, Chinese Canadians, Japanese Canadians, Inuit and First Nations people vote in Canada? An interactive timeline of voting rights. Grade 5 Social Studies.',
 'teaches': 'Explain how the right to vote in Canada expanded over time and who was left out for so long.',
 'learn_heading': 'The right to vote grew slowly',
 'learn': [
  {'title': 'In 1867 only some men could vote', 'body': 'Most people could not vote: women, many men without property, and people of some backgrounds. Voting was a privilege for a few.',
   'visual': big_vis('Voting was for a few in 1867', '1867', 'Only some men could vote in the first federal election. Today almost every adult Canadian citizen can vote.', '#1464ed')},
  {'title': 'Women won the vote in steps', 'body': 'Manitoba, Saskatchewan and Alberta gave women the vote in 1916. Most women could vote in federal elections by 1918. Quebec waited until 1940 for provincial elections.'},
  {'title': 'Other Canadians waited much longer', 'body': 'Chinese and Indian Canadians won the federal vote in 1947, Japanese Canadians in 1948, and Inuit in 1950. Status First Nations people could not vote federally until 1960.',
   'visual': steps_vis('Voting rights dates', [('1918', 'Most women'), ('1947', 'Chinese and Indian Canadians'), ('1948', 'Japanese Canadians'), ('1960', 'First Nations peoples')], '#0e7490')},
  {'title': 'Voting is a right, and a responsibility', 'body': 'Today, Canadian citizens 18 and older can vote. Children cannot vote yet, but they can learn, ask questions and speak up. That is how Canadians changed the rules before.'}],
 'vocab': [['Vote', 'To choose a leader or an idea in an election.'], ['Election', 'A time when people vote to choose leaders.'], ['Citizen', 'A person who belongs to a country and has its rights.'], ['Right', 'Something every person should be able to do.'], ['Suffrage', 'The right to vote.', 'SUF-rij'], ['Federal', 'About the whole country, not just one province.']],
 'quick_check': [
  mc('When could most women vote in federal elections?', ['1918', '1867', '1960'], 0, 'Most women won the federal vote in 1918.', {1: 'Not in 1867.', 2: '1960 is when status First Nations people could vote.'}),
  mc('Which group could not vote federally until 1960?', ['Status First Nations people', 'Japanese Canadians', 'Women'], 0, 'They were not allowed unless they gave up their status.', {1: 'Japanese Canadians won it in 1948.', 2: 'Women won in 1918.'})],
 'explore': {'heading': 'Slide through time', 'text': 'Move the year. See which groups can vote. Then try the Persons Case tab.', 'type': 'interactive', 'name': 'persons-case', 'title': 'Who could vote?', 'height': 600, 'query': 'mode=vote', 'description': 'Real dates. Voting rules differed by province, so this is simplified.'},
 'examples': [{'title': 'Look closer: why did it take so long?', 'steps': ['People in power wrote the voting rules, and they often kept the vote for people like themselves.', 'Groups left out organized, spoke, wrote and went to court until the rules changed.', 'Each change was a long fight. It was not given by itself.']}],
 'misconception': {'claim': '“Everyone in Canada has always been able to vote.”', 'why': 'For most of Canada’s history, many people could not vote. Women, Chinese and Japanese Canadians, Inuit and First Nations people each had to wait or fight for it.'},
 'practice': [
  mc('Which of these groups won the federal vote latest?', ['Status First Nations people', 'Women', 'Inuit'], 0, 'First Nations people got it in 1960.', {1: 'Women got it in 1918.', 2: 'Inuit got it in 1950.'}),
  mc('When did Japanese Canadians win the vote?', ['1948', '1918', '1867'], 0, 'In 1948.', {1: '1918 was for most women.', 2: '1867 was Confederation.'}),
  mc('What is an election?', ['A time when people vote for leaders', 'A kind of tax', 'A battle'], 0, 'People vote to choose their leaders.', {1: 'A tax is money for government.', 2: 'An election is peaceful.'}),
  mc('Who can vote in Canada today?', ['Citizens 18 and older', 'Only men', 'Only people who own land'], 0, 'Citizens 18 and older.', {1: 'That was never fair.', 2: 'Property rules ended a long time ago.'}),
  mc('Which province gave women the vote first, in 1916?', ['Manitoba', 'Nova Scotia', 'Quebec'], 0, 'Manitoba, then Saskatchewan and Alberta in 1916.', {1: 'Nova Scotia gave it in 1918.', 2: 'Quebec waited until 1940.'}),
  mc('Think harder: how can children help make their communities fairer?', ['Learn, ask questions and speak up', 'Wait until they are 18', 'Nothing can be done'], 0, 'People of any age can learn, share ideas and help others.', {1: 'You can start now.', 2: 'People have changed rules before.'})],
 'connections': {'real_world': 'Elections Canada runs federal elections. Even before you are 18, your school may hold a student vote or a class council election.', 'think': 'If you ran a class election, how would you make sure every student has a say?'},
 'activities': [pdf('Through bad and good (Voices of Canada ch. 10)', 'Ch%2010%20Through%20Bad%20&%20Good.pdf', 'The textbook chapter on Canadians through hard and good times. A scanned printable.'),
  pdf('Milestones for Canadian women', 'Milestones%20For%20Canadian%20Women.pdf', 'A timeline of women’s firsts in Canada.'),
  ref('Elections Canada', 'Elections Canada for youth', 'https://www.elections.ca/content.aspx?section=ed&document=index&lang=e', 'How Canadian elections work, for students.'),
  ref('The Canadian Encyclopedia', 'Women’s suffrage in Canada', 'https://www.thecanadianencyclopedia.ca/en/article/womens-suffrage', 'The story of how women won the vote.')],
 'challenge': {'title': 'Run a class election', 'text': 'With your class, plan an election: write the rules, make ballots and count the votes. Ask: does everyone get a say? Did anyone get left out?'},
 'grownups': 'This lesson looks at how voting rights grew in Canada and who was left out for so long. Ask your child: why is it important to vote, and who in our community might find voting hard?',
})

# ---------------------------------------------------------------- hub
# ---- round 1 splice
L[0]['learn'] = L[0]['learn'][:1] + R1.CONF_EXTRA + L[0]['learn'][1:]
L[0]['activities'] += R1.CONF_ACT
L[1]['learn'] = L[1]['learn'][:1] + R1.CPR_EXTRA[:2] + L[1]['learn'][1:3] + R1.CPR_EXTRA[2:4] + L[1]['learn'][3:] + R1.CPR_EXTRA[4:]
L[1]['activities'] += R1.CPR_ACT
L.insert(1, R1.ALMOST); L.insert(2, R1.PIG)
# ---- round 2 splice
def by(slug): return [l for l in L if l['slug'] == slug][0]
m = by('the-march-west')
m['title'] = 'The Great March West of the Mounties'
m['seo_title'] = 'The Great March West of 1874: Why the NWMP Marched, the Struggle and What It Meant'
m['intro'] = 'In 1874, about 300 police marched 1,300 km across the prairie with horses, cannons and cattle, and nobody had been there before. Why did they go, how hard was it, and what changed?'
m['learn'] = R2.MARCH_LEARN
m['explore'] = {'heading': 'Fix the plan', 'text': 'You are Commissioner French. Six problems, six choices. Then try the trail game.', 'type': 'interactive', 'name': 'march-fix', 'title': 'Fix the March West plan', 'height': 600, 'description': 'The problems are real. They come from the Galt Museum’s March West chapter.'}
m['activities'] = R2.MARCH_ACT + [a for a in m['activities'] if a['title'].startswith('NWMP') or a['title'].startswith('Stories of Canada vocab')]
m['activities'].insert(0, {'type': 'interactive', 'provider': 'Mr. Polsky', 'title': 'March West trail game', 'url': '/interactives/march-west-lab/index.html', 'desc': 'Follow the real route and make three decisions on the way.'})
i = L.index(m) + 1
L.insert(i, R2.THEN)
n = by('settling-the-west')
n['learn'] = n['learn'][:3] + R2.NEW_EXTRA[:3] + n['learn'][3:] + R2.NEW_EXTRA[3:]
n['activities'] += R2.NEW_ACT
n['challenge'] = {'title': 'What’s in a name? project', 'text': 'Pick your town, a nearby river or a street. Find out where its name comes from. Who named it, and what language is it from? Draw a map poster with five names and their stories.'}
# ---- round 3 splice
pc = by('the-famous-five')
pc['slug'] = 'the-persons-case'; pc['path'] = U + 'the-persons-case.html'; pc['card'] = A + 'cards/the-persons-case.svg'
pc['title'] = 'The Persons Case: Are Women Persons?'
pc['seo_title'] = 'The Persons Case of 1929: How Five Alberta Women Won the Right to Be Called Persons'
pc['learn'] = pc['learn'][:1] + R3.PERSONS_EXTRA + pc['learn'][1:]
keep = [a for a in pc['activities'] if a['title'] in ('Milestones for Canadian women', 'The Famous 5', 'Heritage Minute: Emily Murphy', 'The Famous Five (Grade 5 Social Studies)')]
pc['activities'] = R3.PERSONS_ACT + keep
i = L.index(pc)
L.insert(i, R3.F5)
j = L.index(by('mounties-then-and-now')) + 1
L.insert(j, R3.WARS); L.insert(j + 1, R3.REMEMBER)
hub_review = [
 mc('Which event came first?', ['The last spike of the CPR', 'Confederation', 'The Persons Case'], 1, 'Confederation was in 1867.', {0: 'The last spike was in 1885.', 2: 'The Persons Case was in 1929.'}),
 mc('Why did BC join Canada in 1871?', ['A promised railway', 'A gold rush', 'A war'], 0, 'Canada promised a railway to the coast.', {1: 'The gold rush was earlier.', 2: 'There was no war.'}),
 mc('Who guided the Mounties to Fort Macleod?', ['Jerry Potts', 'Emily Murphy', 'John Ware'], 0, 'Jerry Potts, a Métis guide.', {1: 'Murphy was a judge.', 2: 'Ware was a rancher.'}),
 mc('What did a homesteader get for $10?', ['160 acres', '10 acres', 'A train ticket'], 0, 'A quarter-section: 160 acres.', {1: 'That is too small.', 2: 'The fee was for land.'}),
 mc('What did the Persons Case decide?', ['Women are persons under the law', 'Only men can vote', 'The Senate is closed'], 0, 'On October 18, 1929.', {1: 'The opposite.', 2: 'The Senate stayed open; women could join.'}),
 mc('Which group did dangerous work on the CPR in BC for lower pay?', ['Chinese workers', 'Police officers', 'Senators'], 0, 'About 15,000 Chinese workers.', {1: 'Police were on the prairie.', 2: 'Senators are in Ottawa.'}),
 mc('Which province joined in 1905 with Alberta?', ['Saskatchewan', 'Manitoba', 'Ontario'], 0, 'Alberta and Saskatchewan joined together.', {1: 'Manitoba joined in 1870.', 2: 'Ontario was a founding province.'}),
 mc('Who was not asked when Canada was created in 1867?', ['First Nations, Métis and Inuit peoples', 'Colonial leaders', 'Newspaper writers'], 0, 'Indigenous peoples were not at the tables.', {1: 'They made the decisions.', 2: 'This does not name a group left out.'}),
 mc('When did status First Nations people get the federal vote?', ['1960', '1929', '1885'], 0, 'In 1960.', {1: '1929 was the Persons Case.', 2: '1885 was the last spike.'})]
unit = {
 'id': 'stories-of-canada', 'subject': 'social', 'title': 'hiStories of Canada', 'path': U + 'index.html', 'symbol': '⌛', 'mark': 'amber', 'accent': '#b45309',
 'art': A + 'hero.svg',
 'description': 'Grade 5 hiStories of Canada: Confederation and the close calls, the Pig War, the Canadian Pacific Railway, the North-West Mounted Police, newcomers to the West, the World Wars and Remembrance, the Famous Five and the fight for the vote. Maps, games and the voices of the people.',
 'intro': 'Canada’s history is full of big dreams, close calls and strange stories: provinces that nearly said no, a war over a pig, and a railway that should have been impossible. Build a railway, march across the prairie, try to prove up a homestead and take on the law with the Famous Five.',
 'goals': ['I can explain how Canada grew from four provinces to ten provinces and three territories, and how close it came to not happening.', 'I can describe why the Canadian Pacific Railway was built and who built it.', 'I can tell the story of the North-West Mounted Police and the March West.', 'I can explain why newcomers came to the West and what homesteading was like.', 'I can explain how the First and Second World Wars changed Canada, and why we remember.', 'I can describe how the Famous Five changed the law.', 'I can explain how the right to vote grew and who was left out.'],
 'keywords': ['Remembrance Day', 'World Wars', 'Famous Five', 'hiStories of Canada', 'Stories of Canada', 'Pig War', 'Confederation close calls', 'Canadian Pacific Railway', 'CPR', 'NWMP', 'March West', 'Famous Five', 'Persons Case', 'homesteading', 'Confederation', 'Grade 5 Social Studies'],
 'lesson_groups': [{'title': 'Building a country', 'text': 'How the country began, how close it came to not happening, a war over a pig, and a railway that tied it together.', 'lessons': ['canada-becomes-a-country', 'almost-not-canada', 'the-pig-war', 'building-the-railway']},
                   {'title': 'People of the West', 'text': 'Police, treaties, newcomers and the land they all shared.', 'lessons': ['the-march-west', 'mounties-then-and-now', 'settling-the-west']},
                   {'title': 'War and remembrance', 'text': 'How two world wars changed Canada, and why we pause every November 11.', 'lessons': ['canada-in-the-world-wars', 'remembrance']},
                   {'title': 'The fight for fairness', 'text': 'Five Alberta women, the Persons Case, and who could vote.', 'lessons': ['the-famous-five', 'the-persons-case', 'votes-for-everyone']}],
 'centrepiece': {'kicker': 'Watch it grow', 'nav': 'Map', 'heading': 'Watch Canada grow', 'text': 'Slide through the years from 1867 to 1999. See provinces and territories join, and watch the huge North-West Territories shrink as new places are carved out of it.', 'name': 'canada-grows', 'title': 'Canada grows on the map', 'height': 620},
 'hub_review': hub_review,
 'challenge': {'title': 'Make a Canada story museum', 'text': 'Your class is making a museum about the stories of Canada. Pick one story from this unit and make a table for it.', 'steps': ['Choose a story: the railway, the March West, homesteading, the Famous Five or the vote.', 'Draw a map or timeline for it with at least four dates.', 'Add one person’s voice. Write what they might say. Say that it is imagined.', 'Say who was left out of the story, and how it affected them.', 'Add a question visitors can answer.']},
 'activities': [pdf('Stories of Canada task', 'Stories%20of%20Canada%20Task.pdf', 'A project for the whole unit.'), pdf('Project rubric', 'Rubric.pdf', 'How the project is marked.'),
  pdf('Caring for Canada (Voices of Canada ch. 12)', 'Ch%2012%20Caring%20for%20Canada.pdf', 'The textbook chapter on caring for the country. A scanned printable.'),
  ref('Canadian Museum of History', 'History Hall', 'https://www.historymuseum.ca/history-hall/', 'Stories from the Museum of History.')],
 'helping': {'parents': 'Ask your child to teach you one story from each lesson. Look for these stories nearby: a railway line, a town that grew along it, a statue, or a family story of coming to Canada. Dinner-table question: whose voice is missing from this story?',
             'teachers': 'This unit keeps the old Social Studies 5 Stories of Canada topics (CPR, NWMP, newcomers, Famous Five) and adds Confederation and voting rights. It builds the skills of looking at multiple perspectives and noting who was left out. Classroom idea: have students choose a story and present it from two points of view.'},
 'curriculum_note': 'Built from Mr. Polsky’s long-time Stories of Canada unit. It supports Alberta’s Grade 5 Social Studies goals of understanding Canada’s past and multiple perspectives.',
 'lessons': L}
(ROOT / 'content/units/stories-of-canada.json').write_text(json.dumps(unit, ensure_ascii=False, indent=1))
print('lessons', len(L))
