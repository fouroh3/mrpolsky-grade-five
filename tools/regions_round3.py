"""Regions of Canada, round 3: text-light Learn It, a visitable scene per region (site/interactives/region-place),
and imagined-but-evidence-based people to meet. Run once; idempotent (overwrites the same keys)."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent.parent / 'content/units/regions-of-canada.json'
u = json.loads(P.read_text())

def portrait(bg, skin, hair, shirt, hat=None):
    h = ''
    if hat == 'toque':
        h = f'<path d="M20 22c0-9 5-13 12-13s12 4 12 13z" fill="{hat and "#c2410c"}"/><rect x="19" y="21" width="26" height="4" rx="2" fill="#7c2d12"/>'
    elif hat == 'hardhat':
        h = '<path d="M19 24c0-10 5-14 13-14s13 4 13 14z" fill="#f2c10d"/><rect x="17" y="23" width="30" height="4" rx="2" fill="#d6a400"/><rect x="29" y="8" width="6" height="6" rx="2" fill="#d6a400"/>'
    elif hat == 'cap':
        h = '<path d="M20 22c0-9 5-12 12-12s12 3 12 12z" fill="#1d4ed8"/><path d="M38 22h12l-2 3H38z" fill="#1d4ed8"/>'
    elif hat == 'ranger':
        h = '<path d="M16 24h32l-4-4c-2-8-8-10-12-10s-10 2-12 10z" fill="#6b4f2a"/><rect x="16" y="23" width="32" height="3" rx="1.5" fill="#4a3519"/>'
    elif hat == 'parka':
        h = f'<path d="M17 36c-3-14 3-26 15-26s18 12 15 26c-4-8-8-9-15-9s-11 1-15 9z" fill="{shirt}"/><path d="M19 34c-2-9 3-18 13-18s15 9 13 18c-4-6-8-7-13-7s-9 1-13 7z" fill="#f3e3c7"/>'
    else:
        h = f'<path d="M20 25c-1-11 5-15 12-15s13 4 12 15c-3-5-7-7-12-7s-9 2-12 7z" fill="{hair}"/>'
    return (f'<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg"><rect width="64" height="64" fill="{bg}"/>'
            f'<path d="M6 64c2-15 13-20 26-20s24 5 26 20z" fill="{shirt}"/>'
            f'<circle cx="32" cy="28" r="12" fill="{skin}"/>{h}'
            f'<circle cx="27.5" cy="29" r="1.4" fill="#2b1d12"/><circle cx="36.5" cy="29" r="1.4" fill="#2b1d12"/>'
            f'<path d="M28 34q4 3 8 0" stroke="#2b1d12" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>')

IMAGINED = ' (an imagined person based on real jobs)'

def person(name, role, where, accent, port, intro, mindset, world, qa, source):
    return {'name': name, 'role': role + IMAGINED, 'where': where, 'when': 'Today', 'accent': accent, 'portrait': port,
            'intro': intro, 'mindset': mindset, 'world': world, 'qa': [{'q': q, 'a': a} for q, a in qa], 'source': source}

MEET = {
 'cordillera': [
  person('Dani', 'Park warden', 'Banff National Park, Alberta', '#c2410c', portrait('#cfe3f4', '#e2b48c', '#3b2a1c', '#2f6b3a', 'ranger'),
         'I help keep visitors and wildlife safe in the Rocky Mountains.',
         'Mountains are not scenery. They are home to elk, bears and sheep, and we are the visitors.',
         ['Checks trails for bear activity and dangers', 'Talks with visitors about giving wildlife space', 'Watches the snow for avalanche danger in winter'],
         [('Why are the Rockies so sharp and tall?', 'They are younger than the Appalachians, so wind, rain and ice have not worn them down as much. Glaciers also carved the peaks into sharp shapes.'),
          ('Is it dangerous to live near bears?', 'Bears want food, not trouble. If people lock food away and keep a safe distance, bears can stay wild. I tell visitors to give wildlife lots of space.'),
          ('What is winter like?', 'Cold and snowy! The danger I watch most is avalanches, when a big slab of snow slides down a slope.'),
          ('Why do people come here?', 'To hike, ski, see glaciers and spot wildlife. National parks protect the land so it stays wild for everyone.')],
         'General public information from Parks Canada and the Atlas of Canada.'),
  person('Sam', 'Orchard grower', 'Okanagan Valley, British Columbia', '#b45309', portrait('#fde6c8', '#8d5a3a', '#17110c', '#b45309', 'cap'),
         'I grow cherries, apples and peaches on a hillside above a lake.',
         'I cannot control the weather, so I watch it all year. A spring frost or a dry summer can change everything.',
         ['Waters trees from lakes and rivers', 'Watches for late frost when trees are in blossom', 'Picks cherries in July and apples in fall'],
         [('Why is it so dry here when the coast is so rainy?', 'The Coast Mountains catch the rain before it reaches us. We live in their rain shadow, so we get very little. Many farms use water from lakes and rivers.'),
          ('Why do fruit trees grow here?', 'We have warm, sunny summers and a long growing season. The big lakes help keep the temperature steadier.'),
          ('What worries you most?', 'A late spring frost can kill the blossoms, and then there is no fruit. Wildfire smoke in summer is a worry too.'),
          ('When is harvest?', 'Cherries in July, then peaches, and apples in fall.')],
         'General public information about the Okanagan Valley and the Atlas of Canada.')],
 'interior-plains': [
  person('Jordan', 'Grain farmer', 'Southern Saskatchewan', '#b88207', portrait('#fbeec2', '#d9a679', '#5a3a1e', '#2563c5', 'cap'),
         'I grow wheat, canola and lentils on a farm that is as flat as a tabletop.',
         'Everything depends on rain at the right time. Too little and crops dry out. Too much at harvest and the machines cannot get in the field.',
         ['Seeds in spring and harvests in late summer and fall', 'Stores grain in bins until it is trucked to the elevator', 'Fixes machines and plans the next year in winter'],
         [('What does a farm year look like?', 'Seeding in spring, watching the crops all summer, and harvest in late summer and fall. Winter is for fixing machines and planning.'),
          ('What is the weather like?', 'Hot summers, cold winters, and wind almost all the time. A hailstorm can flatten a crop in ten minutes.'),
          ('Why do you see so few trees?', 'This is grassland. Rain is too light for forests in the south, so farmers plant rows of trees called shelterbelts to slow the wind.'),
          ('What are grain elevators for?', 'Storing grain until it ships out by train. The old wooden ones are disappearing, replaced by big steel and concrete ones.')],
         'General public information about Prairie farming and the Atlas of Canada.'),
  person('Kiona', 'Fossil preparator', 'Drumheller, Alberta', '#9a3412', portrait('#e8dcc2', '#b07a50', '#10100f', '#7c2d12'),
         'I clean and repair dinosaur bones found in the Alberta badlands.',
         'A bone is a message from millions of years ago. My job is to uncover it without breaking it.',
         ['Chips rock away with tiny tools', 'Glues cracked bones back together', 'Records exactly where each fossil was found'],
         [('How old are the fossils?', 'Many near Drumheller are about 70 million years old.'),
          ('Why are fossils found in the badlands?', 'Wind and water wear away soft rock and uncover bones that were buried for millions of years. The dry climate keeps the land open and bare.'),
          ('How do you clean a fossil?', 'Slowly! We use tiny tools, a bit like a dentist, to remove rock grain by grain.'),
          ('Was Alberta always dry?', 'No. About 70 million years ago it was warmer and wetter, with rivers and swamps near a shallow sea.')],
         'General public information from the Royal Tyrrell Museum.')],
 'canadian-shield': [
  person('Marc', 'Underground miner', 'Sudbury, Ontario', '#be123c', portrait('#d8dde3', '#d9a679', '#3b2a1c', '#374151', 'hardhat'),
         'I work more than a kilometre underground, taking out rock that holds nickel and copper.',
         'Every phone and car battery starts somewhere like this. Rock is not just rock.',
         ['Rides a cage elevator down a shaft', 'Wears a hard hat, a lamp and safety gear', 'Helps move rock to the surface'],
         [('Why is there so much mining in the Shield?', 'Over billions of years, hot rock and pressure made rich veins of metal in this very old rock.'),
          ('What is nickel used for?', 'Stainless steel and batteries, and it is used in many things around your home.'),
          ('Is it dark down there?', 'Our lamps and the tunnel lights help. It can be warm, because the deeper you go, the hotter the rock gets.'),
          ('What is the Sudbury Basin?', 'Scientists think a huge meteorite hit Earth about 1.8 billion years ago and made it. The ore here is linked to that crash.')],
         'General public information from Natural Resources Canada and the Atlas of Canada.')],
 'great-lakes': [
  person('Ines', 'Ship deckhand', 'Welland Canal, Ontario', '#15803d', portrait('#cfe8d6', '#c68b63', '#1a1210', '#1d4ed8', 'cap'),
         'I work on a long lake freighter that carries cargo across the Great Lakes.',
         'Ships look slow, but the whole country depends on them to move heavy things cheaply.',
         ['Ties up the ship at locks and docks', 'Keeps watch for other ships and weather', 'Helps load and unload cargo'],
         [('How can a ship go uphill?', 'With locks! The ship enters a chamber, the gates close, water fills it and the ship rises. Then the gates open to the next level.'),
          ('What do you carry?', 'Grain, iron ore, salt, sand and gravel. One lake freighter can carry as much as hundreds of trucks.'),
          ('Is the lake ever rough?', 'Sometimes! Big storms can make waves taller than a house. Great Lakes storms are famous for being dangerous.'),
          ('What happens in winter?', 'Ice closes parts of the shipping system for a few weeks, and the ships take a break.')],
         'General public information about the St. Lawrence Seaway and the Atlas of Canada.'),
  person('Étienne', 'Dairy farmer', 'Along the St. Lawrence River, Quebec', '#0f766e', portrait('#e5f0ea', '#e0b48d', '#4a3524', '#166534'),
         'I milk cows on a long, narrow farm beside the river.',
         'My family has farmed this land for many generations. The river was the highway, so everyone wanted a piece of it.',
         ['Milks the cows morning and evening', 'Grows hay and corn to feed them', 'Keeps the barn warm in the cold winter'],
         [('Why are farms here long and thin?', 'Long ago, French settlers divided the land into narrow strips so every family could reach the river, which was the main road.'),
          ('What do cows eat?', 'Grass in summer, and hay and corn that we grow and store for winter.'),
          ('Why is dairy farming good here?', 'We have mild summers, lots of rain and rich soil, which are good for growing hay and corn.'),
          ('What is winter like?', 'Cold and snowy! The cows stay inside the barn, and we keep them warm and fed.')],
         'General public information about Quebec farming and the Atlas of Canada.')],
 'atlantic': [
  person('Mel', 'Lobster fisher', 'Nova Scotia', '#6d28d9', portrait('#dcd6f2', '#d9a679', '#3b2a1c', '#facc15', 'toque'),
         'I set lobster traps from a small boat, early every fishing day.',
         'The ocean gives us a living, so we take care of it. We only keep what we are allowed to keep.',
         ['Heads out on the water before sunrise', 'Hauls up traps and checks each lobster', 'Checks the forecast, because the weather changes fast'],
         [('When do you go out?', 'Very early. I am often on the water before sunrise. The season depends on the area, so in some places it runs through winter and spring.'),
          ('How do the traps work?', 'A trap is a baited cage. Lobsters crawl in but cannot easily get out. I measure each one and throw back any that are too small or carrying eggs.'),
          ('What is the weather like?', 'Foggy, windy and it can change fast. We always check the forecast before we go.'),
          ('Why does the ocean matter so much here?', 'It feeds us, gives us work and connects us to the rest of the world.')],
         'General public information from Fisheries and Oceans Canada and the Atlas of Canada.'),
  person('Jules', 'Tour guide', 'Bay of Fundy, New Brunswick', '#7c3aed', portrait('#e3dcf7', '#c68b63', '#17110c', '#0e7490'),
         'I take visitors to walk on the ocean floor at low tide.',
         'Here, the sea comes and goes like breathing. You can walk where, a few hours later, the water is over your head.',
         ['Checks the tide table every day', 'Explains how the rocks were shaped', 'Keeps visitors safe from the rising water'],
         [('Do the tides really come in and out twice a day?', 'Yes! The water rises for about six hours, then falls for about six hours, and then it all happens again.'),
          ('How high can the tide get?', 'In the Bay of Fundy, up to about 16 metres. That is about as tall as a five-storey building.'),
          ('Why are the tides so big here?', 'The bay is shaped like a funnel. Water from the ocean squeezes in and piles up.'),
          ('Why are there rocks shaped like flowerpots?', 'The tides, waves and frost wear the cliffs away. The rocks that are left look like giant flowerpots.')],
         'General public information about the Bay of Fundy and the Atlas of Canada.')],
 'arctic': [
  person('Elisapee', 'Teacher', 'Iqaluit, Nunavut', '#0284c7', portrait('#d6ecf8', '#c08a62', '#17110c', '#dc2626', 'parka'),
         'I teach Grade 5 in Inuktitut and English.',
         'Our language and our land are connected. Keeping Inuktitut strong helps keep Inuit culture strong.',
         ['Teaches in Inuktitut and English', 'Takes the class outside with warm clothing', 'Shares stories and skills from Elders'],
         [('What language do you teach in?', 'Inuktitut and English. Keeping the language strong is important to Inuit.'),
          ('How do you get groceries?', 'Most food arrives by plane, which is expensive. Some comes by ship once a year in summer, called the sealift. Many families also hunt and fish.'),
          ('What is winter like?', 'Very cold, with short days. We dress warmly and still go outside.'),
          ('What do kids do for fun?', 'Hockey, snowmobiling, games, and katajjaq, which is Inuit throat singing.')],
         'General public information from the Government of Nunavut and the Atlas of Canada.'),
  person('Mathew', 'Hunter and guide', 'Near Cambridge Bay, Nunavut', '#0369a1', portrait('#d0e6f2', '#b5835a', '#17110c', '#0f766e', 'parka'),
         'I hunt and fish, and I guide visitors safely across the land.',
         'The land and sea are our grocery store, our school and our road. We learn to read the ice, the snow and the weather.',
         ['Checks the ice before travelling on it', 'Hunts caribou, seals and Arctic char', 'Shares food with family and community'],
         [('Why is sea ice so important?', 'It is a road to hunting places. We check it carefully. Warmer weather makes the ice thinner, so it is more dangerous.'),
          ('What do you hunt?', 'Caribou, seals and Arctic char. We share the food with family and community.'),
          ('How do you find your way?', 'Elders pass down knowledge of the land, the snow drifts, the stars and landmarks like inuksuit. Many people also use GPS today.'),
          ('How do you stay warm?', 'We wear layers, with warm caribou or sealskin clothing and modern gear.')],
         'General public information from the Government of Nunavut and the Atlas of Canada.')],
}

PLACE = {
 'cordillera': ('Visit the Cordillera: from the ocean to the Rockies', 'Cordillera cross-section: from the Pacific Ocean to the Rockies',
   'Tap the numbered spots to walk from the Pacific coast to the Rocky Mountains. Try the “Show wet air” button.',
   'A drawn cross-section of the Cordillera with six places to tap. A button shows wet ocean air rising over the Coast Mountains.'),
 'interior-plains': ('Visit the Prairies', 'A Prairie scene with a grain elevator, fields, a pumpjack, cattle, a chinook arch and badlands',
   'Tap the numbered spots to explore a Prairie scene. Look under the ground too.',
   'A drawn scene of the Interior Plains with six places to tap, and a look at the oil underground.'),
 'canadian-shield': ('Visit the Shield', 'A Canadian Shield scene with bare rock, lakes, boreal forest, a mine and a dam',
   'Tap the numbered spots to explore the Shield. Look underground to see the mine.',
   'A drawn scene of the Canadian Shield with six places to tap, and a mine under the ground.'),
 'great-lakes': ('Visit the Lowlands', 'A Great Lakes scene with a freighter, locks, Niagara Falls, orchards and a city',
   'Tap the numbered spots to explore the Great Lakes–St. Lawrence Lowlands.',
   'A drawn scene of the Great Lakes–St. Lawrence Lowlands with six places to tap.'),
 'atlantic': ('Visit the Atlantic coast', 'An Atlantic coast scene with old mountains, a lighthouse, a lobster boat and the tide',
   'Tap the numbered spots to explore the coast. Use the tide buttons to see how much the water rises and falls.',
   'A drawn Atlantic coast scene with six places to tap and a tide control.'),
 'arctic': ('Visit the Arctic', 'An Arctic scene with caribou, an inuksuk, houses on stilts, sea ice and permafrost',
   'Tap the numbered spots to explore the Arctic. Use the season buttons to see what happens to the ground.',
   'A drawn Arctic scene with six places to tap and a summer and winter switch.'),
}
SCENE = {'cordillera': 'cordillera', 'interior-plains': 'plains', 'canadian-shield': 'shield', 'great-lakes': 'greatlakes', 'atlantic': 'atlantic', 'arctic': 'arctic'}

# Text-light Learn It: about 40 words each. Titles read like real sentences or questions.
LEARN = {
 'cordillera': [
  ('Where is it?', "The Cordillera runs along Canada's west coast, beside the Pacific Ocean. It covers British Columbia and the Yukon, plus the mountain edges of Alberta and the Northwest Territories.", None),
  ('Tall, sharp mountains in long rows', "The Rocky Mountains and the Coast Mountains rise in long chains, with deep valleys and high flat plateaus between them. Canada's highest mountain, Mount Logan, is in the Yukon.", ['5,959 m', 'Mount Logan, Canada’s highest']),
  ('Wet on one side, dry on the other', "Pacific air keeps the coast mild and rainy. The mountains block that wet air, so valleys behind them, like the Okanagan, are drier. Inland winters are colder and snowier.", None),
  ('What do people do here?', "Forestry is the biggest industry. People also mine copper and zinc, catch salmon, grow fruit in warm valleys, and use fast rivers to make electricity.", None),
  ('Where do people live?', "Steep mountains are hard to build on, so most people live in the south, near the coast and in valleys. Vancouver is the biggest city.", None)],
 'interior-plains': [
  ('Where is it?', "The Interior Plains sit between the Cordillera and the Canadian Shield. They stretch from the U.S. border north to the Arctic Ocean along the Mackenzie River.", None),
  ('Flat prairie, then rolling hills', "The south is flat grassland called prairie. Farther north it turns into hills and forest. Near Drumheller, Alberta, wind and water carved strange badlands and hoodoos.", None),
  ('Hot summers, very cold winters', "The Plains are far from any ocean, so temperatures swing a lot and rain is light. In southern Alberta, a warm chinook wind can melt snow in a few hours.", None),
  ('Farms, oil and potash', "Rich soil grows wheat, canola and barley, and feeds cattle. Alberta has oil and natural gas underground. Saskatchewan mines potash, which helps crops grow.", None),
  ('Where do people live?', "Many people live in cities like Calgary, Edmonton, Saskatoon, Regina and Winnipeg. Farm families spread across the countryside, often far from their neighbours.", None)],
 'canadian-shield': [
  ('Where is it?', "The Canadian Shield is shaped like a giant horseshoe around Hudson Bay. It covers almost half of Canada, so it is the biggest region.", ['Almost half', 'of Canada is Shield']),
  ('Why so many lakes and so little soil?', "The Shield is some of the oldest rock on Earth. Glaciers scraped across it, pushing the soil away and digging hollows that filled with water. That left rocky hills and thousands of lakes.", None),
  ('Long, cold winters', "Winters are long and cold, and summers are short and warm. The farther north you go, the colder it gets.", None),
  ('Minerals, forests and rivers', "The old rock holds gold, nickel, copper, iron and diamonds, so mining is big. Forests make lumber and paper, and fast rivers make hydroelectricity. Lakes bring visitors to fish and canoe.", None),
  ('Where do people live?', "Rocky land and thin soil make farming hard, so few people live here. Most live in towns near mines, forests or rivers, like Sudbury, Ontario, and Yellowknife.", None)],
 'great-lakes': [
  ('Where is it?', "This region is in southern Ontario and along the St. Lawrence River in Quebec. It is the smallest region, but about half of all Canadians live here.", ['About half', 'of Canadians live here']),
  ('Low, flat and fertile', "The land is low, with very rich soil, beside four of the five Great Lakes and the St. Lawrence River. The Niagara Escarpment, a long ridge of rock, runs through it, and Niagara Falls pours over it.", None),
  ('The most southern part of Canada', "Summers are hot and humid and winters are cold and snowy. The growing season is longer than in most regions, and the big lakes keep nearby areas a bit milder.", None),
  ('Farms, factories and ships', "Farms grow fruit, vegetables and corn, and raise dairy cows. Factories make cars and other goods. Ships carry cargo through the Seaway to the Atlantic, and Niagara Falls helps make electricity.", None),
  ('Why do so many people live here?', "Flat land, good soil, a mild climate and travel by water drew people here for hundreds of years. Today it has Canada's biggest cities, including Toronto, Montreal and Ottawa, our capital.", None)],
 'atlantic': [
  ('Where is it?', "The Atlantic region is on Canada's east coast. It has New Brunswick, Nova Scotia, Prince Edward Island, the island of Newfoundland and Quebec's Gaspé Peninsula. (Labrador is in the Canadian Shield.)", None),
  ('Old, rounded mountains and rocky coasts', "These are the Appalachian Mountains. They are so old that wind, rain and ice have worn them into rounded hills. The coast has cliffs, beaches and bays. Prince Edward Island is famous for its red soil.", None),
  ('The ocean is in charge', "The Atlantic keeps summers cooler and winters milder than inland. The weather changes quickly, with lots of fog, rain, snow and strong storms. The Bay of Fundy has the highest tides in the world.", ['16 m', 'tides in the Bay of Fundy']),
  ('Fishing and more', "Fishing has been the most important work for hundreds of years: lobster, crab, scallops and fish. People also cut forests, farm potatoes on Prince Edward Island and drill for oil offshore from Newfoundland.", None),
  ('Where do people live?', "Most people live near the coast, because the ocean gives them food, work and a way to travel. Halifax and St. John's are the biggest cities.", None)],
 'arctic': [
  ('Where is it?', "The Arctic is Canada's most northern region. It has the Arctic Ocean islands, like Baffin Island and Ellesmere Island, and the far northern mainland of Nunavut and the Northwest Territories.", None),
  ('Tundra and frozen ground', "Much of the Arctic is tundra: flat, treeless land with moss, small plants and rocks. The ground stays frozen all year (permafrost), so only the top layer thaws in summer.", None),
  ('The coldest region', "Winters are long and very cold, summers short and cool. Very little rain or snow falls, so parts are a polar desert. In summer the sun stays up all night (the midnight sun). In winter it can stay dark all day.", None),
  ('Resources and food', "Iron ore, oil and natural gas lie under the land and sea, but the cold makes them hard to reach. Many people hunt and fish for caribou, seals and Arctic char. Artists are famous for carvings and prints.", None),
  ('Where do people live?', "The Arctic is the homeland of the Inuit, who have lived here for thousands of years. Communities are small and far apart, and many can only be reached by plane or by boat in summer. Iqaluit, on Baffin Island, is the capital of Nunavut.", None)],
}

for l in u['lessons']:
    s = l['slug']
    new = []
    for (t, b, big), old in zip(LEARN[s], l['learn']):
        x = {k: v for k, v in old.items() if k not in ('title', 'body', 'big')}
        x['title'], x['body'] = t, b
        if big:
            x['big'] = big
        new.append(x)
    l['learn'] = new
    h, ttl, lead, desc = PLACE[s]
    l['place'] = {'scene': SCENE[s], 'heading': h, 'title': ttl, 'lead': lead, 'description': desc}
    l['meet'] = MEET[s]

P.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
print('words per idea (max):', max(len(x['body'].split()) for l in u['lessons'] for x in l['learn']),
      '| people:', sum(len(l['meet']) for l in u['lessons']))
