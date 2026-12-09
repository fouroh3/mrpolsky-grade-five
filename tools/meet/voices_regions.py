"""Voice rewrite for the Regions of Canada 'Meet the people' locals (imagined people based on real jobs).
Each speaks the way people in that part of Canada really talk, at Grade 5 reading level.
Run: python3 tools/meet/voices_regions.py"""
import json, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'content/units/regions-of-canada.json'
def qa(*pairs): return [{'q': q, 'a': a} for q, a in pairs]
V = {}
V['Dani'] = dict(intro="Hey there! I'm a park warden in Banff. My job is keeping visitors safe and keeping the wildlife wild.",
 qa=qa(
  ("Why are the Rockies so sharp and tall?", "They're young, for mountains! Wind, rain and ice haven't worn them down the way they have the old Appalachians. And glaciers carved the peaks into those sharp, jagged shapes."),
  ("Is it dangerous to live near bears?", "Bears want food, not trouble. If everyone locks up their food and keeps their distance, bears stay wild. I tell visitors to give wildlife lots of space. A bear that learns to like human food is in danger, and so are people."),
  ("What should I do if I see a bear?", "Stay calm. Don't run. Speak in a calm voice, and back away slowly. In the backcountry, carry bear spray and know how to use it."),
  ("What is winter like?", "Cold and snowy, and beautiful! The danger I watch most is avalanches. That's when a big slab of snow slides down a slope."),
  ("Why do people come here?", "To hike, ski, see glaciers and spot wildlife. National parks protect the land so it stays wild for everyone, including people who aren't born yet.")))
V['Sam'] = dict(intro="Hi! I grow cherries, apples and peaches on a hillside above a lake. Come by in July and I'll hand you a bag of cherries.",
 qa=qa(
  ("Why is it so dry here when the coast is so rainy?", "It's the mountains. The Coast Mountains catch the rain before it gets to us, so we live in their rain shadow. Lots of farms here depend on water from lakes and rivers."),
  ("Why do fruit trees grow here?", "Warm, sunny summers and a long growing season. The big lakes help too. They keep the temperature steadier."),
  ("What worries you most?", "A late spring frost. If it hits the blossoms, there's no fruit. Wildfire smoke in summer is a worry too."),
  ("How do you protect the blossoms from frost?", "Some orchards use big wind machines that look like giant fans. They stir up the air so the cold doesn't settle on the trees."),
  ("When is harvest?", "Cherries in July, then peaches, and apples in the fall. It's a busy, sticky, happy time.")))
V['Jordan'] = dict(intro="Hey. I farm wheat, canola and lentils on land that's flat as a tabletop. You can watch the weather come for an hour before it gets here.",
 qa=qa(
  ("What does a farm year look like?", "Seeding in spring. Watching the crops all summer, and hoping. Harvest in late summer and fall. Winter's for fixing machines and planning."),
  ("What is the weather like?", "Hot summers, cold winters, and wind pretty much all the time. A hailstorm can flatten a crop in ten minutes. You learn not to take a good crop for granted."),
  ("Why do you see so few trees?", "This is grassland. In the south, there's not enough rain for forests. So farmers plant rows of trees called shelterbelts to slow the wind."),
  ("What are grain elevators for?", "They store grain until it ships out by train. The old wooden ones are disappearing, replaced by big steel and concrete ones. Some towns miss them. They were the first thing you saw coming down the highway."),
  ("What do you do at harvest?", "Run the combine, a big machine that cuts and threshes the crop in one pass. On a good day we work until dark, and sometimes after.")))
V['Kiona'] = dict(intro="Hi! I clean and repair dinosaur bones from the Alberta badlands. Yes, this really is my job, and yes, it is as cool as it sounds.",
 qa=qa(
  ("How old are the fossils?", "Many near Drumheller are about 70 million years old. Imagine that. A bone that was alive before there were any people at all."),
  ("Why are fossils found in the badlands?", "Wind and water wear away the soft rock and uncover bones that have been buried for millions of years. The dry climate keeps the land open and bare, so the bones show up."),
  ("How do you clean a fossil?", "Slowly! I use tiny tools, a bit like a dentist, to remove the rock grain by grain. One rushed move can break a piece that's been safe for millions of years."),
  ("Was Alberta always dry?", "Not at all. About 70 million years ago it was warmer and wetter, with rivers and swamps near a shallow sea. That's where the dinosaurs lived."),
  ("Where can I see them?", "The Royal Tyrrell Museum in Drumheller. It's full of dinosaur skeletons, and the badlands around it are amazing too.")))
V['Marc'] = dict(intro="Bonjour! I work more than a kilometre underground in Sudbury, taking out rock that holds nickel and copper. It's dark, loud and I love it.",
 qa=qa(
  ("Why is there so much mining in the Shield?", "It's one of the oldest rock regions on Earth. Over billions of years, hot rock and pressure made rich veins of metal."),
  ("What is nickel used for?", "Stainless steel, and batteries. It's in a lot of things around your home."),
  ("Is it dark down there?", "Our headlamps and the tunnel lights help. And it can be warm, because the deeper you go, the hotter the rock gets."),
  ("What is the Sudbury Basin?", "Scientists think a huge meteorite hit Earth about 1.8 billion years ago and made it. The ore here is linked to that crash. Not many people can say their workplace came from space!"),
  ("What is the Big Nickel?", "It's a giant nickel you can see in Sudbury. Kids love getting their picture beside it.")))
V['Ines'] = dict(intro="Ahoy! I'm a deckhand on a lake freighter, what we call a “laker”. We carry cargo across the Great Lakes.",
 qa=qa(
  ("How can a ship go uphill?", "With locks! The ship slides into a chamber, the gates close behind us, and water fills the chamber so the ship rises. Then the gates ahead open, and we go on up to the next level."),
  ("What do you carry?", "Grain, iron ore, salt, sand and gravel. One lake freighter can carry as much as hundreds of trucks."),
  ("Why do ships need the Welland Canal?", "Niagara Falls is in the way! The Welland Canal has eight locks that lift ships almost a hundred metres around the falls."),
  ("Is the lake ever rough?", "Sometimes! Big storms can throw up waves taller than a house. Great Lakes storms are famous. We watch the forecast like hawks."),
  ("What happens in winter?", "Ice closes parts of the shipping system for a few weeks, and the ships take a break. Then it's back to work in spring.")))
V['Étienne'] = dict(intro="Salut! I milk cows on a long, narrow farm beside the St. Lawrence River. My family has been here for generations, ben oui.",
 qa=qa(
  ("Why are farms here long and thin?", "Long ago, French settlers divided the land into narrow strips, so every family could reach the river. The river was the main road, c'est ça."),
  ("What do cows eat?", "Grass in summer, and hay and corn that we grow and store for winter."),
  ("Why is dairy farming good here?", "Mild summers, lots of rain and rich soil. Perfect for growing hay and corn."),
  ("What is winter like?", "Cold and snowy! The cows stay inside the barn, and we keep them warm and fed. Winter chores start early."),
  ("Do you make maple syrup too?", "Many families do. Quebec makes most of the world's maple syrup. In late winter, when days are warm and nights are cold, the sap runs. It's the sweetest time of the year.")))
V['Mel'] = dict(intro="Mornin'! I'm a lobster fisher out of Nova Scotia. I'm on the water before the sun's up most days. Bring a warm coat.",
 qa=qa(
  ("When do you go out?", "Very early. I'm often on the water before sunrise. The season depends on the area, so in some places it runs through winter and spring."),
  ("How do the traps work?", "A trap is a baited cage. Lobsters crawl in but can't easily get out. I measure every lobster, and throw back any that are too small or carrying eggs. That way there'll be lobster for years to come."),
  ("What is the weather like?", "Foggy, windy, and it can change fast. We always check the forecast before we go. The sea doesn't care how good a plan you had."),
  ("What do you use for bait?", "Fish, like herring or mackerel. The lobsters can't resist it. Smells awful, mind you."),
  ("Why does the ocean matter so much here?", "It feeds us, gives us work, and connects us to the rest of the world. We take care of it, and it takes care of us.")))
V['Jules'] = dict(intro="Bienvenue, and welcome! I'm a tour guide on the Bay of Fundy. I take visitors walking on the ocean floor at low tide, and then I show them where it's gonna be deep in a few hours.",
 qa=qa(
  ("Do the tides really come in and out twice a day?", "They do! The water rises for about six hours, then falls for about six hours, and then it does it all again."),
  ("How high can the tide get?", "In the Bay of Fundy, up to about 16 metres. That's about as tall as a five-storey building."),
  ("Why are the tides so big here?", "The bay is shaped like a funnel. Water from the ocean squeezes in and piles up."),
  ("Is it safe to walk on the ocean floor?", "At low tide, with a guide, yes. But the tide comes back faster than you'd think, so you always watch the clock."),
  ("Why are there rocks shaped like flowerpots?", "The tides, waves and frost wear the cliffs away. What's left looks like giant flowerpots, with trees growing on top.")))
V['Elisapee'] = dict(intro="Ai! Hello, everyone. I teach Grade 5 in Iqaluit, in Inuktitut and English. Qujannamiik for visiting, which means thank you.",
 qa=qa(
  ("What language do you teach in?", "Inuktitut and English. Keeping Inuktitut strong is important, because language holds our stories, our knowledge and our culture."),
  ("What does Nunavut mean?", "It means “our land” in Inuktitut. Nunavut became its own territory in 1999, and I'm proud of that."),
  ("How do you get groceries?", "Most food arrives by plane, which is expensive. Some comes by ship once a year in summer, called the sealift. Many families also hunt and fish."),
  ("What is winter like?", "Very cold, with short days. We dress warmly and still go outside. The sky can be amazing."),
  ("What do kids do for fun?", "Hockey, snowmobiling, games, and katajjaq. That's Inuit throat singing, usually done by two people face to face.")))
V['Mathew'] = dict(intro="Ai, hello. I hunt and fish near Cambridge Bay, and I guide visitors safely across the land. Out here, you listen to the land first.",
 qa=qa(
  ("Why is sea ice so important?", "Siku, the sea ice, is a road to hunting places. We check it carefully every time. Warmer weather makes the ice thinner, so it's getting more dangerous."),
  ("What do you hunt?", "Caribou, seals and Arctic char. We share the food with family and community. Sharing is how we take care of each other."),
  ("How do you find your way?", "Elders pass down knowledge of the land: the snow drifts, the stars, and landmarks like inuksuit. Many people use GPS today too, but you never stop reading the land."),
  ("How do you stay warm?", "Layers. We wear warm caribou or sealskin clothing and modern gear. Staying dry matters as much as staying warm."),
  ("What is an inuksuk?", "A stack of stones that people made to guide, to mark a good place, or to warn. It's a message from someone who was here before you.")))
d = json.loads(P.read_text()); n = 0
for l in d['lessons']:
    for p in l.get('meet') or []:
        if isinstance(p, dict) and p['name'] in V:
            p.update(V[p['name']]); n += 1
P.write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n'); print('updated', n)
