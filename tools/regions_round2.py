"""One-off: add the Excellence-standard pieces to content/units/regions-of-canada.json
(per-choice feedback, extra practice, quick checks, video jobs, go-further, grown-ups, pronunciations).
Run once; it is idempotent (re-running overwrites the same keys)."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent.parent / 'content/units/regions-of-canada.json'
u = json.loads(P.read_text())

def q(text, choices, answer, explain, feedback):
    assert len(choices) == len(feedback) and feedback[answer] == ''
    return {'q': text, 'choices': choices, 'answer': answer, 'explain': explain, 'feedback': feedback}

# Feedback for the existing practice questions, aligned to choices ("" for the right answer).
FEEDBACK = {
 'cordillera': [
  ['', 'Being near the North Pole makes a place cold, not rainy. The BC coast is one of the mildest places in Canada.',
   'The Cordillera is the opposite of flat. Its mountains are what squeeze the rain out of the ocean air.',
   'The coast is covered in thick rainforest. The trees are there because of the rain.'],
  None,
  ['Alberta has tall Rocky Mountains, but Mount Logan is farther north and west.',
   'Close! BC has many tall peaks, but Mount Logan is just north of BC, in the Yukon.', '',
   'Nunavut is in the Arctic. Its mountains are not as tall as Mount Logan.'],
  ['', 'Snow doesn’t draw people in. Deep snow makes building and travel harder.',
   'There is no such law. People choose flatter land because homes, roads and farms are easier to build there.',
   'Valleys usually do have rivers, and that is one reason people settle in them.']],
 'interior-plains': [
  ['', 'Mountains make farming harder, and the Plains are mostly flat.',
   'That describes the Canadian Shield. The Plains have deep, rich soil.',
   'The Plains have hot summers but very cold winters, so crops only grow in summer.'],
  ['Wheat is a crop. A chinook is something you feel, not something you grow.', '',
   'Chinook is the name of a warm wind (and a kind of salmon), not a river.',
   'Oil comes from under the ground. A chinook blows through the air.'],
  ['Lobster comes from the Atlantic Ocean, far from Alberta.', '',
   'Canada’s diamond mines are in the Canadian Shield, in the Northwest Territories.',
   'Salmon live in rivers and oceans, mostly near the coasts.'],
  ['', 'The Plains are low and flat, not high in the mountains.',
   'The Plains are in the middle of the continent, not on an island.',
   'Canada is far from the equator. Being far from the ocean is what makes the seasons so extreme.']],
 'canadian-shield': [
  ['', 'Rain alone can’t dig lakes in hard rock. The glaciers scooped out the holes first.',
   'Some lakes are made by dams, but most of the Shield’s lakes were dug by glaciers.',
   'The ocean did not flood the Shield. These lakes are fresh water left behind by melting ice.'],
  ['The Shield is rocky and bumpy, not flat. Flat land would make farming easier.', '',
   'Sunshine helps crops grow. The real problem is thin, rocky soil and a short summer.',
   'The Shield gets plenty of rain and snow. Look at all those lakes!'],
  ['', 'Lobster comes from the Atlantic Ocean.',
   'Oranges need warm weather all year. The Shield has long, cold winters.',
   'Ships are built on the coasts, like in the Atlantic region.'],
  ['Look at the map again: the Shield curves around Hudson Bay.', '',
   'The Shield wraps around the outside of Hudson Bay, not inside it.',
   'It has curved edges, more like a horseshoe or a giant letter U.']],
 'great-lakes': [
  ['Almost the opposite! It’s the smallest region but has the most people.',
   'Far more than that. About half of all Canadians live here.', '',
   'Not everyone. People live in every region, but this one has the most.'],
  ['Rich soil really did bring farmers here. Look for the one that doesn’t belong.',
   'The lakes and river really did help people travel and ship goods. Find the one that doesn’t fit.',
   'Compared to most of Canada, the climate here is mild. Find the one that doesn’t fit.', ''],
  ['', 'The Mackenzie River flows north to the Arctic Ocean, not to the Atlantic.',
   'Hudson Bay is far to the north of the Great Lakes.', 'Mountains can’t carry ships! Look for a waterway.'],
  None],
 'atlantic': [
  ['', 'They are made of hard rock, not sand.', 'They are some of the oldest mountains in the world, not new ones.',
   'Nature wore them down over millions of years, not people.'],
  ['Canada’s diamond mines are in the North, in the Canadian Shield.', '',
   'Wheat grows mainly on the Prairies.', 'Most car factories are in the Great Lakes–St. Lawrence Lowlands.'],
  ['Hudson Bay has tides, but the world’s highest are in the Bay of Fundy.', 'Lakes have almost no tides.', '',
   'The Pacific coast has tides, but not the world’s highest.'],
  None],
 'arctic': [
  ['', 'Permafrost is in the ground, not in the water.',
   'Permafrost isn’t snow. It’s ground that stays frozen all year, even in summer.',
   'Trees can’t grow well where the ground is frozen. Permafrost is the frozen ground itself.'],
  ['', 'The Arctic gets very little rain or snow. Parts of it are a polar desert.',
   'Tundra soil is thin and frozen, not rich.', 'Trees never grew on the tundra. It’s too cold for them.'],
  ['', 'People have lived in the Arctic for thousands of years.',
   'Scientists visit, but the Inuit have lived here for thousands of years.',
   'European traders came much later. The Inuit were here first.'],
  ['The midnight sun is the real sun, not the moon.', '',
   'The northern lights are coloured lights in a dark sky. The midnight sun is daylight that lasts all night.',
   'It’s the opposite: in summer the sun doesn’t set at all.']],
}

EXTRA_PRACTICE = {
 'cordillera': [
  q('Which mountain ranges are part of the Cordillera?',
    ['The Rocky Mountains and the Coast Mountains', 'The Appalachian Mountains', 'The Innuitian Mountains', 'There are no mountains in the Cordillera'], 0,
    'The Rockies and the Coast Mountains are two of the long mountain chains that make up the Cordillera.',
    ['', 'The Appalachians are in the Atlantic region, on the other side of Canada.',
     'The Innuitian Mountains are on the Arctic islands.', 'Mountains are the main thing about the Cordillera!']),
  q('Think harder: Kamloops is in a valley on the dry side of the Coast Mountains. Why does it get much less rain than Vancouver?',
    ['The mountains catch the wet ocean air first, so Kamloops is in a rain shadow', 'Kamloops is closer to the ocean', 'Kamloops is in the Arctic', 'It never gets cloudy in BC'], 0,
    'Wet air from the Pacific rises over the Coast Mountains and drops its rain there. By the time it reaches Kamloops, it is dry.',
    ['', 'Vancouver is the one right on the ocean. Kamloops is inland, behind the mountains.',
     'Kamloops is in southern BC, nowhere near the Arctic.', 'BC has plenty of clouds. The question is where they drop their rain.'])],
 'interior-plains': [
  q('Which crops grow well on the Prairies?', ['Wheat and canola', 'Oranges and bananas', 'Rice and coffee', 'Nothing grows there'], 0,
    'Prairie farms are famous for wheat, canola and barley.',
    ['', 'Oranges and bananas need warm weather all year.', 'Rice and coffee need hot, wet places.',
     'The Prairies are one of the best farming areas in the world.']),
  q('Badlands near Drumheller, Alberta are in the Interior Plains. What are they famous for?',
    ['Dinosaur fossils in layers of worn-away rock', 'Rainforests', 'Glaciers', 'Lobster fishing'], 0,
    'Wind and water wore the land into strange shapes, uncovering layers of rock with dinosaur fossils.',
    ['', 'Badlands are dry. Rainforests grow on the wet BC coast.', 'There are no glaciers in the badlands today.',
     'Drumheller is far from any ocean.'])],
 'canadian-shield': [
  q('The Shield’s fast rivers are used to make which kind of electricity?',
    ['Hydroelectricity, from water flowing through dams', 'Electricity from burning coal', 'Electricity from oil wells', 'Electricity from ocean tides'], 0,
    'Rivers rushing over the hard rock spin turbines in dams. That is hydroelectricity.',
    ['', 'Burning coal doesn’t use rivers. The Shield’s rivers spin turbines in dams.',
     'Oil wells are mostly in the Interior Plains.', 'Tides happen in the ocean, not in Shield rivers.']),
  q('Think harder: the Shield covers almost half of Canada, but few people live there. Why?',
    ['Rocky land, thin soil and long winters make farming hard', 'People are not allowed to live there', 'There is no water', 'It is too hot'], 0,
    'Without good farmland, most people live in towns near mines, forests or rivers instead.',
    ['', 'Anyone can live there. Towns like Sudbury and Yellowknife are in the Shield.',
     'The Shield has more lakes than almost anywhere on Earth.', 'The Shield has long, cold winters.'])],
 'great-lakes': [
  q('Which of the five Great Lakes does NOT touch Canada?', ['Lake Michigan', 'Lake Ontario', 'Lake Erie', 'Lake Superior'], 0,
    'Lake Michigan is the only Great Lake that is completely inside the United States.',
    ['', 'Lake Ontario touches Ontario, and Toronto is on its shore.', 'Lake Erie touches southern Ontario.',
     'Lake Superior touches northern Ontario.']),
  q('Why is this region good for growing fruit like peaches and grapes?',
    ['It has a long growing season and fertile soil', 'It is the coldest region', 'It has permafrost', 'It has the tallest mountains'], 0,
    'It is the most southern part of Canada, with rich soil and a long, warm summer.',
    ['', 'It is actually one of the warmest parts of Canada.', 'Permafrost is in the Arctic.', 'The tallest mountains are in the Cordillera.'])],
 'atlantic': [
  q('Which island province is famous for potato farms and red soil?',
    ['Prince Edward Island', 'Newfoundland and Labrador', 'British Columbia', 'Nunavut'], 0,
    'Prince Edward Island’s red soil is great for growing potatoes.',
    ['', 'Newfoundland is rocky, so fishing has mattered more than farming there.',
     'British Columbia is in the west, not the Atlantic region.', 'Nunavut is in the Arctic.']),
  q('Why do most people in the Atlantic region live near the coast?',
    ['The ocean gives them food, work and a way to travel', 'The inland areas are a desert', 'It is warmer in the mountains', 'There are no roads inland'], 0,
    'Fishing, shipping and travel by sea have brought people to the coast for hundreds of years.',
    ['', 'The inland areas are forest and hills, not desert.', 'Mountains are usually colder than the coast.',
     'There are roads inland. The ocean is what draws people to the coast.'])],
 'arctic': [
  q('Why are many Arctic communities reached only by plane, or by ship in summer?',
    ['There are few roads across the frozen land, and towns are far apart', 'Cars are not allowed in the Arctic', 'Planes are cheaper than cars', 'Nobody lives there'], 0,
    'Building roads on permafrost over long distances is very hard, so planes and summer ships bring most supplies.',
    ['', 'Cars are allowed. There just aren’t many roads to drive on.',
     'Flying is actually very expensive. People fly because there is no road.', 'People live in many Arctic communities.']),
  q('What is the tree line?', ['The place where it gets too cold for trees, with tundra beyond it', 'A row of trees planted by people', 'The edge of a lake', 'A line on a ruler'], 0,
    'North of the tree line, summers are too short and cold for trees, so the land is tundra.',
    ['', 'Nobody planted it. It is where nature stops trees from growing.', 'It isn’t about lakes.', 'It’s a real place on the land, not a ruler line.'])],
}

QUICK = {
 'cordillera': [
  q('Which ocean is on the west side of the Cordillera?', ['Pacific Ocean', 'Atlantic Ocean', 'Indian Ocean'], 0,
    'The Cordillera runs along Canada’s west coast, beside the Pacific.',
    ['', 'The Atlantic is on Canada’s east coast.', 'The Indian Ocean doesn’t touch Canada.']),
  q('What is a rain shadow?', ['The dry side of a mountain range, where clouds have already dropped their rain', 'A dark storm cloud', 'A shady part of a forest'], 0,
    'Mountains catch the rain on one side, leaving the other side dry.',
    ['', 'Storm clouds bring rain. A rain shadow is where the rain doesn’t reach.', 'It’s about rain, not shade from trees.'])],
 'interior-plains': [
  q('Which regions are on either side of the Interior Plains?', ['The Cordillera to the west and the Canadian Shield to the east', 'The Atlantic to the west and the Arctic to the east', 'The Great Lakes on both sides'], 0,
    'The Plains sit between the mountains and the rocky Shield.',
    ['', 'The Atlantic region is on the east coast, far away.', 'The Great Lakes are east of the Shield.']),
  q('What is a prairie?', ['Flat grassland', 'A tall mountain', 'A rocky island'], 0,
    'The southern Plains are prairie: flat, grassy and perfect for farming.',
    ['', 'Mountains are in the Cordillera.', 'The Plains are in the middle of Canada, not on islands.'])],
 'canadian-shield': [
  q('Which is the biggest region in Canada?', ['The Canadian Shield', 'The Atlantic region', 'The Great Lakes–St. Lawrence Lowlands'], 0,
    'The Shield covers almost half of Canada.',
    ['', 'The Atlantic region is one of the smaller regions.', 'That is the smallest region.']),
  q('What gave the Shield its thin soil and many lakes?', ['Glaciers scraping across the rock', 'Volcanoes', 'Farmers ploughing'], 0,
    'Huge sheets of ice pushed the soil away and dug hollows that filled with water.',
    ['', 'The Shield isn’t volcanic today. Glaciers shaped it.', 'There is very little farming in the Shield.'])],
 'great-lakes': [
  q('Which river flows from the Great Lakes to the Atlantic Ocean?', ['The St. Lawrence River', 'The Mackenzie River', 'The Fraser River'], 0,
    'The St. Lawrence carries water, and ships, from Lake Ontario to the Atlantic.',
    ['', 'The Mackenzie flows north to the Arctic Ocean.', 'The Fraser flows west to the Pacific in BC.']),
  q('What does fertile soil mean?', ['Rich soil where plants grow well', 'Frozen soil', 'Soil that is mostly rock'], 0,
    'Fertile soil has lots of what plants need to grow.',
    ['', 'Frozen ground is permafrost, in the Arctic.', 'Rocky, thin soil is what the Shield has.'])],
 'atlantic': [
  q('Which ocean shapes the Atlantic region’s weather?', ['The Atlantic Ocean', 'The Pacific Ocean', 'The Arctic Ocean'], 0,
    'The Atlantic keeps summers cooler and winters milder, and brings fog and storms.',
    ['', 'The Pacific is on the other side of Canada.', 'The Arctic Ocean is far to the north.']),
  q('What is erosion?', ['Wind, water and ice slowly wearing away land', 'A kind of fish', 'A big wave'], 0,
    'Erosion wore the tall Appalachians down into rounded hills over millions of years.',
    ['', 'It isn’t a living thing.', 'Waves can cause erosion, but erosion is the wearing away itself.'])],
 'arctic': [
  q('What covers much of the Arctic?', ['Tundra: flat, treeless land with moss and small plants', 'Thick rainforest', 'Fields of wheat'], 0,
    'It is too cold for trees, so the land is tundra.',
    ['', 'Rainforests are on the BC coast.', 'Wheat grows on the Prairies.']),
  q('What is Canada’s biggest island?', ['Baffin Island', 'Prince Edward Island', 'Vancouver Island'], 0,
    'Baffin Island, in Nunavut, is the biggest island in Canada.',
    ['', 'Prince Edward Island is Canada’s smallest province.', 'Vancouver Island is big, but Baffin Island is much bigger.'])],
}

VIDEO = {
 'cordillera': (['Name two natural resources the video talks about.', 'Find out why the coast gets so much rain.'],
   q('After watching: why is the BC coast so much wetter than the valleys behind the Coast Mountains?',
     ['The mountains catch the rain from the Pacific air', 'The valleys are closer to the ocean', 'It is colder on the coast'], 0,
     'The mountains squeeze the rain out of the ocean air before it reaches the valleys.',
     ['', 'The coast is closer to the ocean, not the valleys.', 'The coast is actually milder than the valleys in winter.'])),
 'interior-plains': (['Name two things farmers grow.', 'Listen for one resource that comes from under the ground.'],
   q('After watching: which word best describes most of the southern Plains?', ['Flat', 'Mountainous', 'Rocky'], 0,
     'The southern Plains are flat prairie, which is great for big farms.',
     ['', 'The mountains are to the west, in the Cordillera.', 'Rocky land is the Shield, to the east.'])),
 'canadian-shield': (['Listen for what glaciers did to the land.', 'Name two minerals that are mined in the Shield.'],
   q('After watching: why is mining such a big industry in the Shield?', ['The very old rock holds valuable minerals', 'It has the best farmland', 'It is near the ocean'], 0,
     'Gold, nickel, copper, iron and diamonds are found in the Shield’s ancient rock.',
     ['', 'Farming is hard in the Shield because of thin soil.', 'Most of the Shield is far from the ocean.'])),
 'great-lakes': (['Listen for two reasons so many people live in this small region.', 'Count how many big cities are named.'],
   q('After watching: which is a reason so many people live here?', ['Rich soil, water for shipping and a milder climate', 'Permafrost', 'Tall mountains'], 0,
     'Good soil, easy travel by water and milder weather drew people here for hundreds of years.',
     ['', 'Permafrost is in the Arctic.', 'There are no tall mountains in the Lowlands.'])),
 'atlantic': (['Listen for why the mountains are rounded instead of sharp.', 'Name one kind of seafood people catch.'],
   q('After watching: why are the Appalachian Mountains rounded?', ['They are very old and have been worn down', 'They were never very tall', 'People flattened them'], 0,
     'Wind, rain and ice wore them down over hundreds of millions of years.',
     ['', 'Scientists think they were once as tall as the Rockies.', 'Nature did it, not people.'])),
 'arctic': (['Listen for what permafrost is.', 'Find one way people get food in the Arctic.'],
   q('After watching: what is permafrost?', ['Ground that stays frozen all year', 'A type of snow', 'An Arctic animal'], 0,
     'Even in summer, only the top layer of Arctic ground thaws.',
     ['', 'It is frozen ground, not snow.', 'It isn’t alive. It’s frozen ground.'])),
}

CHALLENGE = {
 'cordillera': {'title': 'Make a rain shadow', 'text': 'Build a model that shows why one side of the mountains is wet and the other is dry.',
   'steps': ['Fold a piece of paper into a tent shape. That is your mountain range.', 'Label one side “Pacific Ocean side” and the other side “Inland side”.',
             'Draw clouds moving up the ocean side, and rain falling there.', 'On the inland side, draw dry grass and sunshine.',
             'Explain to someone at home why Vancouver is rainy but Kamloops is dry.']},
 'interior-plains': {'title': 'Plan a Prairie farm', 'text': 'You just bought a farm in Saskatchewan. Plan it!',
   'steps': ['Choose what you will grow or raise: wheat, canola, barley, cattle, or a mix.', 'Draw a map of your farm with fields, a house, a barn and a grain bin.',
             'List two kinds of weather that could hurt your crops, like drought, hail or an early frost.', 'Write one sentence about how you would get your crop to market.']},
 'canadian-shield': {'title': 'Be a glacier', 'text': 'See how moving ice scraped the Shield and dug its lakes.',
   'steps': ['With a grown-up, freeze some water with sand and small pebbles in a paper cup.', 'Peel off the cup and press the ice block onto a flat piece of modelling clay.',
             'Push the ice slowly across the clay. Look at the scratches and hollows it leaves.', 'Drip water into the hollows. Those are your Shield lakes!']},
 'great-lakes': {'title': 'Follow a ship to the sea', 'text': 'Trace a ship carrying grain from Thunder Bay, Ontario, to the Atlantic Ocean.',
   'steps': ['Find Thunder Bay on Lake Superior on a map of Canada.', 'Trace the route through Lake Superior, Lake Huron, Lake Erie and Lake Ontario.',
             'Find the Welland Canal, which lets ships get around Niagara Falls.', 'Follow the St. Lawrence River past Montreal and Quebec City to the ocean.',
             'Count how many big cities your ship passes.']},
 'atlantic': {'title': 'How high is the tide?', 'text': 'Tides in the Bay of Fundy can rise up to about 16 metres. See how high that really is.',
   'steps': ['Use a measuring tape or long steps (about 1 metre each) to measure 16 metres along a hallway or playground.',
             'Mark the start and finish with chalk or sticky notes.', 'Now imagine that much water rising up the side of a building, twice a day.',
             'Draw a picture of a fishing boat at high tide and at low tide in the same harbour.']},
 'arctic': {'title': 'Daylight detective', 'text': 'Compare daylight in your town with Resolute, Nunavut, high in the Arctic.',
   'steps': ['With a grown-up, look up sunrise and sunset times for your town on June 21 and December 21.', 'Do the same for Resolute, Nunavut.',
             'Colour a 24-hour strip for each day: yellow for daylight, dark blue for night.', 'Write two sentences about what life might be like with that much light, or that much dark.']},
}

GROWNUPS = {
 'cordillera': 'This lesson covers Canada’s western mountain region: where it is, why the coast is so rainy, and how people use its forests, minerals and fish. Ask your child to explain why Vancouver is rainy but valleys behind the Coast Mountains are dry.',
 'interior-plains': 'This lesson covers the Prairies and northern Plains: flat land, hot summers and cold winters, farming, and oil and gas. Ask your child what a chinook is, and why the Plains have such big changes between summer and winter.',
 'canadian-shield': 'This lesson covers Canada’s biggest region: very old rock, thousands of lakes made by glaciers, and mining. Ask your child why few people live in the Shield even though it is so big.',
 'great-lakes': 'This lesson covers Canada’s smallest but busiest region, where about half of Canadians live. Ask your child to name three reasons people settled here.',
 'atlantic': 'This lesson covers Canada’s east coast: old rounded mountains, the ocean’s effect on weather, and fishing. Ask your child why the Appalachians are rounded and what makes the Bay of Fundy special.',
 'arctic': 'This lesson covers Canada’s far north: tundra, permafrost, the midnight sun and the Inuit homeland. Ask your child what permafrost is and why many communities can only be reached by plane.',
}

SAY = {'Cordillera': 'kor-dil-YAIR-uh', 'Chinook': 'shih-NOOK', 'Boreal forest': 'BOR-ee-ul forest',
       'Appalachian Mountains': 'ap-uh-LAY-chun mountains', 'Inuit': 'IN-oo-it'}

for l in u['lessons']:
    s = l['slug']
    for item, fb in zip(l['check'], FEEDBACK[s]):
        if fb:
            assert len(fb) == len(item['choices']) and fb[item['answer']] == '', (s, item['q'])
            item['feedback'] = fb
    l['check'] = [c for c in l['check'] if c['q'] not in {x['q'] for x in EXTRA_PRACTICE[s]}] + EXTRA_PRACTICE[s]
    l['quick_check'] = QUICK[s]
    l['video']['watch_for'], l['video']['after'] = VIDEO[s]
    l['challenge'] = CHALLENGE[s]
    l['grownups'] = GROWNUPS[s]
    l['vocab'] = [[v[0], v[1], SAY[v[0]]] if v[0] in SAY else v[:2] for v in l['vocab']]

HUB_FB = [
 None,
 ['The Plains are big, but the Shield covers almost half of Canada.', '',
  'The Cordillera is large, but the Shield is far bigger.', 'The Atlantic region is one of the smaller regions.'],
 None,
 ['', 'The Lowlands have farms, but wheat and canola fields stretch across the Prairies.',
  'The Arctic is too cold for wheat.', 'The Cordillera is mostly mountains, not flat fields.'],
 ['The Shield has long winters, but it has forests, and its ground isn’t frozen all year.', '',
  'The Cordillera has lots of trees, especially on the coast.', 'The Atlantic region has forests and a milder climate.'],
 ['', 'The Lowlands are beside lakes, not the ocean with the world’s highest tides.',
  'The Arctic has a coast, but the Bay of Fundy’s tides are in the Atlantic region.', 'The Plains are far from any ocean.'],
 ['The Plains have farms and oil, and fewer lakes and mines.', 'The Cordillera has mines, but it is mountains, not lakes on old rock.', '',
  'The Atlantic region is known for fishing.'],
 ['Flat land is easy to farm. Look for the answer about rock, soil and cold.', '',
  'Both regions have lots of water, from lakes to ice and sea.', 'Both are cold places, especially in winter.'],
]
for item, fb in zip(u['hub_review'], HUB_FB):
    if fb:
        assert len(fb) == len(item['choices']) and fb[item['answer']] == '', item['q']
        item['feedback'] = fb
u['hub_video']['watch_for'] = ['Pause after each region and point to it on the map above.', 'For each region, listen for one thing about its land and one thing about its climate.']
u['pronounce'] = {'Gaspé': 'gas-PAY', 'Nunavut': 'NOO-nuh-voot', 'Iqaluit': 'ih-KAL-oo-it', 'Inuit': 'IN-oo-it', 'Cordillera': 'kor-dil-YAIR-uh'}

P.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
print('Regions round 2 applied:', sum(len(l['check']) for l in u['lessons']), 'practice questions,',
      sum(len(l['quick_check']) for l in u['lessons']), 'quick-check questions')
