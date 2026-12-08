from common import B, merge
S = {}
S['day-and-night'] = (
 {'title': 'The pendulum that showed the Earth turn',
  'dek': 'In 1851 a Paris scientist hung a heavy ball from a dome and showed the Earth spins.',
  'beats': [
   B('1851', 'A show in Paris', 'Léon Foucault showed the public his experiment inside a huge building in Paris called the Panthéon.', 'Paris'),
   B('The pendulum', 'A giant swing', 'He hung a heavy brass-coated ball, about 28 kg, from a wire 67 m long under the huge dome. He started it swinging in one direction.'),
   B('Hours later', 'It slowly turned', 'Slowly the line of swing seemed to rotate on the floor. The pendulum was swinging in the same direction. It was the floor, and the Earth beneath it, that was turning.'),
   B('Proof', 'No telescope needed', 'People had known the Earth spun for a long time from the sky. Foucault showed it with a simple swing, in a room, that anyone could watch.'),
   B('Today', 'Pendulums around the world', 'Science centres and universities have Foucault pendulums. At a spot in Paris, the swing takes about 32 hours to go all the way around.')],
  'whatif': {'title': 'Test it', 'text': 'Spin slowly on a stool while holding a ball on a string. The string stays steady while you turn. Now imagine you are Earth. What would a person standing on you notice?'},
  'sources': ['Encyclopaedia Britannica, “Foucault pendulum”', 'Musée des Arts et Métiers']},
 [['1,670 km/h', 'is how fast the ground at the equator spins.'],
  ['24 h', 'about one full turn, giving one day and one night.'],
  ['67 m', 'the length of Foucault’s wire in 1851.'],
  ['The Sun', 'does not move across the sky. We do.']])
S['seasons'] = (
 {'title': 'A winter with the Sun closest',
  'dek': 'It is closest to the Sun in January, and Canada is freezing. Why?',
  'beats': [
   B('Myth', 'Hotter when closer?', 'Many people think summer happens because Earth is nearer the Sun. It sounds right. But the facts say otherwise.'),
   B('Fact', 'January surprise', 'Earth is closest to the Sun in early January, about 147 million km away. In early July, it is farthest at about 152 million km. Canada’s coldest month comes when Earth is closest.'),
   B('Real cause', 'The tilt', 'Earth’s axis is tilted about 23.5°. In July, the north end tips toward the Sun. Sunlight comes in steeper and days are long. In January it leans away and the light is weak and low.'),
   B('Far north', 'Sun that won’t set', 'In Inuvik, Northwest Territories, the Sun stays up for weeks in summer. In winter, it does not rise for about a month. Then comes a celebration when it finally returns.', 'Inuvik, NWT'),
   B('South', 'Flip it', 'In Australia, January is summer. The tilt tips their half toward the Sun when ours leans away.')],
  'whatif': {'title': 'Try it', 'text': 'Shine a flashlight straight down on a table, then at a slant. Which spot is brighter and smaller? Which spreads thinner? Why is summer sunlight stronger?'},
  'sources': ['NASA, “What causes the seasons?”', 'Government of the Northwest Territories, Inuvik']},
 [['23.5°', 'is the tilt of Earth’s axis.'],
  ['Early January', 'Earth is closest to the Sun.'],
  ['50+ days', 'of midnight Sun in summer in Inuvik.'],
  ['Opposite', 'Australia’s summer is our winter.']])
S['moon-phases'] = (
 {'title': 'A mirror left on the Moon',
  'dek': 'Apollo 11 left a special mirror. Scientists still bounce lasers off it.',
  'beats': [
   B('July 20, 1969', 'First steps', 'Neil Armstrong and Buzz Aldrin landed in a flat region called the Sea of Tranquility. They walked on the Moon while Michael Collins circled above.', 'The Moon'),
   B('The gift', 'A laser mirror', 'They placed a panel of special mirrors. Back on Earth, scientists aim a laser beam at it. The light hits the mirror and bounces back to the same spot.'),
   B('Timing', 'Measuring the distance', 'The light takes about 2.5 seconds for the round trip. By timing it precisely, scientists can measure the distance to the Moon to within a few centimetres.'),
   B('Discovery', 'The Moon is drifting', 'The measurements show the Moon moves about 3.8 cm farther away every year, about as fast as your fingernails grow.'),
   B('Phases', 'Same Moon, new shape', 'The Moon makes no light of its own. We see the sunlit half. As it orbits Earth in about 29.5 days, we see more or less of that lit half, from new moon to full moon and back.')],
  'whatif': {'title': 'Moon diary', 'text': 'Draw the Moon at the same time each night for two weeks. What shape do you see? Is it growing or shrinking? Which side is lit? Where is the Sun?'},
  'sources': ['NASA, Apollo 11', 'NASA, Lunar Laser Ranging']},
 [['384,400 km', 'average distance to the Moon.'],
  ['3.8 cm', 'how much farther away it gets each year.'],
  ['29.5 days', 'from one new moon to the next.'],
  ['1969', 'the year people first walked on the Moon.']])
S['eclipses'] = (
 {'title': 'Columbus and the vanishing Moon',
  'dek': 'A stranded crew used a sky prediction to get help.',
  'beats': [
   B('1503', 'Shipwrecked', 'Christopher Columbus’s ships were damaged and stuck on the island of Jamaica. About 100 people were stranded for months. The Taíno people who lived there gave them food.', 'Jamaica'),
   B('Soon', 'The food slows', 'After a while, the Taíno stopped bringing food. The crew was in trouble.'),
   B('The plan', 'An almanac', 'Columbus owned an almanac that listed when sky events would happen. It predicted a lunar eclipse for the night of February 29, 1504.'),
   B('Feb 29, 1504', 'The Moon turns red', 'He warned that the Moon would disappear. That night Earth’s shadow slid over the Moon, which turned dark red. The Taíno were frightened and begged for his help. Food returned.'),
   B('Later', 'Remember', 'This was a clever use of knowledge. But Columbus’s voyages also brought great suffering to Indigenous peoples. Knowing the sky helped, but kindness would have been better.')],
  'whatif': {'title': 'Model it', 'text': 'Use a lamp, a ball (Earth) and a smaller ball (Moon). Where must the Moon be for a lunar eclipse? For a solar eclipse? Why do they not happen every month?'},
  'sources': ['Encyclopaedia Britannica, “Christopher Columbus”', 'NASA, Eclipses']},
 [['About 400×', 'the Sun is 400 times wider than the Moon, and also 400 times farther away.'],
  ['Red Moon', 'in a lunar eclipse, because sunlight bends through our air.'],
  ['7 min', 'is the longest a total solar eclipse can last.'],
  ['April 8, 2024', 'a total solar eclipse crossed parts of Ontario, Quebec and the Maritimes.']])
S['stars-and-constellations'] = (
 {'title': 'Sailing by the stars',
  'dek': 'In 1976 a canoe crossed the Pacific with no maps and no compass.',
  'beats': [
   B('Long ago', 'Star paths', 'Polynesian navigators sailed thousands of kilometres across the Pacific. They memorized where stars rise and set, and used them like a compass.', 'The Pacific'),
   B('1976', 'Hōkūle‘a', 'A new double-hulled canoe named Hōkūle‘a set out from Hawai‘i for Tahiti. Its navigator, Mau Piailug from Satawal, used only stars, waves and birds.', 'Hawai‘i to Tahiti'),
   B('The trip', 'About a month at sea', 'The trip was about 4,000 km and took around a month. When the stars were hidden, Mau felt the swell of the waves. They reached Tahiti.'),
   B('Idea', 'Constellations are guides', 'Constellations are patterns people see. Different cultures see different pictures. They all use them to tell time, seasons and direction.'),
   B('Here', 'Polaris', 'In Canada, Polaris, the North Star, stays nearly still. Its height above the horizon matches your latitude: about 51° from Calgary.')],
  'whatif': {'title': 'Make your own', 'text': 'Pick 5 bright stars and join them into your own constellation. What is it? What story does it tell? Which way would it point a sailor?'},
  'sources': ['Polynesian Voyaging Society, Hōkūle‘a', 'Parks Canada, Jasper Dark Sky Preserve']},
 [['400+ years', 'Polaris’ light left the star long ago.'],
  ['2011', 'Jasper became a Dark Sky Preserve, one of the largest in the world.'],
  ['Stars', 'are suns that are very far away.'],
  ['4,000 km', 'the 1976 star-guided canoe trip.']])
merge('sun-moon-sky', S)

Bd = {}
Bd['body-systems'] = (
 {'title': 'The boy who got insulin',
  'dek': 'Canadian scientists learned how two body systems work together, and saved lives.',
  'beats': [
   B('Before 1921', 'A terrible diagnosis', 'Some children’s bodies could not use the sugar in their food. This is diabetes. At the time, there was no treatment, and they became very sick.', 'Toronto'),
   B('1921', 'A big idea', 'Dr. Frederick Banting, a young surgeon, suspected that a chemical made by the pancreas controlled sugar. Charles Best, a student, helped him test it in the lab.'),
   B('Jan 1922', 'First patient', 'Leonard Thompson, 14, was very sick in a Toronto hospital. He was given the first insulin. After an improved version, his blood sugar dropped to normal and he got better.'),
   B('1923', 'World news', 'Banting and his professor J.J.R. Macleod won the Nobel Prize. Banting shared his prize money with Best.'),
   B('Idea', 'Systems cooperate', 'The pancreas (digestive system) sends a chemical in blood (circulatory system) to cells everywhere. Body systems depend on each other.')],
  'whatif': {'title': 'Connect the systems', 'text': 'You eat lunch and run outside. Name three body systems that work together. What does each one do?'},
  'sources': ['The Canadian Encyclopedia, “Insulin”', 'Nobel Prize, Banting and Macleod (1923)']},
 [['About 37 trillion', 'cells make up an adult’s body.'],
  ['100,000', 'times your heart beats in a day.'],
  ['206', 'bones in an adult; babies have more.'],
  ['1922', 'the year insulin was first used in Toronto.']])
Bd['heart-blood-breathing'] = (
 {'title': 'A doctor, a paper tube and a pacemaker',
  'dek': 'Listening to the heart began with rolled-up paper.',
  'beats': [
   B('1816', 'An awkward moment', 'René Laennec, a French doctor, had to examine a young woman. Pressing his ear to her chest felt improper. He rolled a sheet of paper into a tube and listened through it.', 'Paris'),
   B('Surprise', 'Louder and clearer', 'He heard the heartbeat more clearly than ever. He made a wooden tube, the first stethoscope.'),
   B('Your heart', 'A tireless pump', 'Your heart is a muscle about the size of your fist. It beats around 100,000 times a day to push blood to your lungs and body.'),
   B('Early 1950s', 'A Canadian pacemaker', 'In Toronto, doctors Wilfred Bigelow and John Callaghan worked with engineer John Hopps. In 1951 they built the world’s first external artificial pacemaker, which sent tiny electric pulses to a heart.', 'Toronto'),
   B('Today', 'Tiny and long-lasting', 'Modern pacemakers fit under the skin and run for years.')],
  'whatif': {'title': 'Take your pulse', 'text': 'Count your pulse at rest for 30 seconds, then do 30 jumping jacks and count again. What changed? Why does your body need more blood when you exercise?'},
  'sources': ['Encyclopaedia Britannica, “Stethoscope”', 'The Canadian Encyclopedia, “Pacemaker”']},
 [['100,000', 'heartbeats a day.'],
  ['About 20,000', 'breaths a day.'],
  ['1816', 'the paper-tube stethoscope.'],
  ['About 120 days', 'a red blood cell lives, then is replaced.']])
Bd['digestion'] = (
 {'title': 'The man with a window in his stomach',
  'dek': 'A fur trader’s accident taught the world how digestion works.',
  'beats': [
   B('1822', 'An accident', 'Alexis St. Martin, a young Canadian fur trader, was accidentally shot in the stomach at a trading post on Mackinac Island. Army doctor William Beaumont was nearby.', 'Michigan'),
   B('Healing', 'A hole that stayed', 'St. Martin survived, but the wound did not close fully. A small opening stayed, letting someone see inside his stomach.'),
   B('The tests', 'Food on a string', 'Beaumont tied bits of food to a string and lowered them in. He pulled them out to see what changed. He saw stomach juices breaking food down.'),
   B('Findings', 'Chemistry, not just squeezing', 'Beaumont showed that digestion is mostly chemical. Juices in the stomach turn food into a thick liquid.'),
   B('After', 'St. Martin lived long', 'St. Martin lived to about 78 and outlived Beaumont. Their experiments were the first detailed study of digestion.')],
  'whatif': {'title': 'Follow the food', 'text': 'Trace a bite of a sandwich from mouth to the end. Name each organ and say what it does. Where does it get broken down, and where is food absorbed?'},
  'sources': ['Encyclopaedia Britannica, “William Beaumont”']},
 [['About 6 m', 'long is your small intestine.'],
  ['1–2 days', 'for food to make the whole trip.'],
  ['Acid', 'in your stomach helps break down food and kills germs.'],
  ['3–4 days', 'your stomach lining replaces itself.']])
Bd['bones-muscles-nerves'] = (
 {'title': 'A marathon on one leg',
  'dek': 'Terry Fox used bones, muscles and nerves to run across Canada.',
  'beats': [
   B('1977', 'A tough diagnosis', 'Terry Fox, 18, from British Columbia, got bone cancer. Doctors removed his right leg above the knee and gave him an artificial leg.', 'B.C.'),
   B('April 12, 1980', 'The Marathon of Hope', 'Terry dipped his foot in the Atlantic Ocean at St. John’s, Newfoundland, and began running to raise money for cancer research. His goal: run all the way across Canada.', 'St. John’s'),
   B('Every day', 'A marathon a day', 'He ran about 42 km a day, in all kinds of weather. His healthy leg muscles, bones, nerves and heart worked hard. The artificial leg meant a hop-step stride.'),
   B('Sept 1, 1980', 'Stopped', 'After 143 days and about 5,373 km, Terry had to stop near Thunder Bay, Ontario, because the cancer had returned in his lungs.'),
   B('Since', 'A legacy', 'Terry died in June 1981 at age 22. The Terry Fox Run now happens around the world, and has raised hundreds of millions of dollars for cancer research.')],
  'whatif': {'title': 'Think about it', 'text': 'Which bones, muscles and nerves were working when Terry took each step? What do your muscles do in pairs when you bend and straighten your leg?'},
  'sources': ['Terry Fox Foundation', 'The Canadian Encyclopedia, “Terry Fox”']},
 [['5,373 km', 'Terry ran in 143 days.'],
  ['600+', 'muscles in your body.'],
  ['About 120 m/s', 'the speed of your fastest nerve signals.'],
  ['206', 'bones in an adult skeleton.']])
Bd['plant-parts'] = (
 {'title': 'The tree that is really a forest',
  'dek': 'In Utah, thousands of aspen trees are one living thing. Alberta has aspens too.',
  'beats': [
   B('The look', 'A grove of aspens', 'In Utah, USA, there is a stand of quaking aspen trees called Pando. It looks like a forest of 47,000 trees covering about 43 hectares.', 'Utah, USA'),
   B('The surprise', 'One plant', 'Scientists found that every trunk is genetically identical. They all grew from a single root system. The whole grove is one giant living thing.'),
   B('The roots', 'A hidden network', 'Roots do more than hold the plant up and soak up water. In aspens they also send up new shoots. Even if the trunks above are cut or burned, the roots can start again.'),
   B('Big', 'Heavy and old', 'Pando may weigh about 6,000 tonnes, one of the heaviest living things. Scientists think it may be thousands of years old.'),
   B('Alberta', 'Aspens here too', 'Trembling aspen is common in Alberta. Some groves around you can also be clones of one root.')],
  'whatif': {'title': 'Match the jobs', 'text': 'Roots, stem, leaves, flower: give each one’s job. How does water travel from roots to leaves? What happens to the plant if the roots are damaged?'},
  'sources': ['USDA Forest Service, Pando', 'Natural Resources Canada, trembling aspen']},
 [['47,000', 'trunks in Pando, all one plant.'],
  ['116 m', 'the tallest tree is about this high, and still moves water to the top.'],
  ['Roots', 'can spread much wider than the tree is tall.'],
  ['Trembling aspen', 'leaves shake in the faintest breeze.']])
Bd['photosynthesis'] = (
 {'title': 'Where does a tree’s weight come from?',
  'dek': 'A 5-year experiment with a willow tree showed everyone was wrong.',
  'beats': [
   B('1640s', 'The question', 'Plants grow big. Where does the weight come from? Most people thought plants “ate” soil.', 'Belgium'),
   B('The test', 'A willow in a pot', 'Jan Baptist van Helmont weighed dry soil, put it in a pot, and planted a small willow. He watered it for five years and nothing else.'),
   B('Result', 'The soil barely changed', 'The willow grew from about 2 kg to about 77 kg. The soil lost only a tiny bit. He thought the tree’s weight came from water. He was partly right.'),
   B('1771', 'Fresh air from mint', 'Joseph Priestley put a mint plant in a closed jar with a candle that had gone out. Days later the candle could burn again. Plants refresh air.'),
   B('1779', 'It needs light', 'Jan Ingenhousz showed plants make this fresh air only in sunlight, and only in the green parts.')],
  'whatif': {'title': 'Put it together', 'text': 'Photosynthesis uses sunlight, water and carbon dioxide to make sugar and oxygen. Where does most of a tree’s weight really come from? (Hint: carbon dioxide in the air.)'},
  'sources': ['Encyclopaedia Britannica, “Jan Baptist van Helmont”', 'Smithsonian, Priestley’s experiments']},
 [['About half', 'of the oxygen we breathe comes from tiny ocean plants.'],
  ['Green', 'leaves are green because of chlorophyll.'],
  ['5 years', 'van Helmont’s willow experiment.'],
  ['Sunlight', 'plants use is energy that travelled 150 million km.']])
merge('body-systems', Bd)

C = {}
C['algorithms'] = (
 {'title': 'The first computer program',
  'dek': 'Ada Lovelace wrote it for a machine that did not exist yet.',
  'beats': [
   B('1815', 'A mathematical child', 'Ada Lovelace was born in London. Her mother made sure she studied maths and science.', 'England'),
   B('1833', 'A strange machine', 'She met Charles Babbage, who had designed a huge mechanical calculator. He called it the Analytical Engine.'),
   B('1843', 'The notes', 'Ada translated an article about it and added her own notes, three times longer than the article. In them she wrote out a step-by-step plan for the machine to calculate a list of numbers.'),
   B('Big idea', 'More than numbers', 'Ada imagined the machine could one day make music or art, if the steps were written clearly. That is the idea of an algorithm.'),
   B('Later', 'It worked', 'The Analytical Engine was never built. But in 1991 the Science Museum in London built Babbage’s Difference Engine No. 2 from his own plans, and it worked.')],
  'whatif': {'title': 'Write an algorithm', 'text': 'Write exact steps for making a peanut-butter sandwich, so a robot could follow them. A friend reads them out loud, doing exactly what it says. What went wrong?'},
  'sources': ['Science Museum, London, Ada Lovelace', 'Encyclopaedia Britannica, “Ada Lovelace”']},
 [['1843', 'the year of the first published program.'],
  ['Al-Khwarizmi', 'a mathematician from the 800s. The word algorithm comes from his name.'],
  ['Algorithm', 'a list of steps to solve a problem.'],
  ['Ada Lovelace Day', 'is celebrated each October.']])
C['loops'] = (
 {'title': 'The loom that read cards',
  'dek': 'Cloth that repeats a pattern thousands of times, with no person to remember it.',
  'beats': [
   B('Before', 'Slow weaving', 'Weaving a pattern with many colours was slow. A helper pulled threads in the right order. One mistake spoiled the cloth.', 'France'),
   B('1804', 'Jacquard’s idea', 'Joseph Marie Jacquard made a loom controlled by cards with holes. Where there is a hole, a thread is lifted. No hole, no thread.'),
   B('Loop', 'Cards tied in a loop', 'Cards were laced together in a long chain. For a repeating pattern the chain looped back to the start. The loom followed the same steps again and again.'),
   B('Later', 'A woven portrait', 'Later, a silk picture of Jacquard himself was woven using thousands of punched cards.'),
   B('Next', 'Inspiring computers', 'Babbage and Lovelace saw that punch cards could carry instructions for calculating. Early computers used cards for over a century.')],
  'whatif': {'title': 'Spot the loop', 'text': 'Write a pattern of steps for drawing a square: forward, turn, forward, turn... Which steps repeat? How would you shorten it with a loop?'},
  'sources': ['Encyclopaedia Britannica, “Jacquard loom”']},
 [['1804', 'the Jacquard loom.'],
  ['Thousands', 'of punched cards wove one silk portrait.'],
  ['Billions', 'of steps per second: how fast a phone repeats loops.'],
  ['Loop', 'saves typing and avoids mistakes.']])
C['debugging'] = (
 {'title': 'The moth in the machine',
  'dek': 'A real bug in a real computer, and what it taught us about debugging.',
  'beats': [
   B('1947', 'A giant computer', 'At Harvard University, the Mark II computer filled a whole room. Grace Hopper, a U.S. Navy officer and programmer, worked with it.', 'Harvard'),
   B('Sept 9', 'Trouble', 'The computer was giving wrong results. The team searched and found a moth stuck in one of the electrical switches (relays).'),
   B('The log', 'First actual bug', 'They taped the moth into their notebook and wrote: “First actual case of bug being found.” People already used “bug” to mean a problem, but the joke stuck.'),
   B('1999', 'A costly bug', 'A NASA spacecraft, Mars Climate Orbiter, was lost because one team used metric units and another used imperial. Costly, and a lesson in checking.'),
   B('Method', 'Debug step by step', 'Read the code. Guess where the problem is. Test one thing at a time. Fix it. Test again.')],
  'whatif': {'title': 'Be a bug hunter', 'text': 'Look at a robot instruction list that has one mistake. Where is the first step that goes wrong? Fix it and trace the robot again.'},
  'sources': ['Smithsonian National Museum of American History, “Grace Hopper’s moth”', 'NASA, Mars Climate Orbiter']},
 [['1947', 'the moth was found in the Mark II.'],
  ['30 cm', 'the distance light travels in one billionth of a second. Grace Hopper handed out 30 cm pieces of wire to show it.'],
  ['1999', 'Mars Climate Orbiter lost due to a units mix-up.'],
  ['Bugs', 'happen to everyone. Debugging is a skill.']])
C['design-cycle'] = (
 {'title': '5,127 tries',
  'dek': 'One inventor built thousands of prototypes before one worked well.',
  'beats': [
   B('Late 1970s', 'A frustrating vacuum', 'James Dyson was annoyed. His vacuum cleaner lost suction as the bag clogged with dust. He wanted one that would not.', 'England'),
   B('Idea', 'Spin the dust out', 'He saw a sawmill that spun dust out of the air using a cone. He made a small copy from cardboard and tape. It worked a little.'),
   B('Test, improve', 'Again and again', 'He tested, changed one thing, tested again. Over about five years he made 5,127 prototypes.'),
   B('1993', 'Ready', 'His first cleaner without a bag went on sale in Japan. It sold well.'),
   B('Lesson', 'Failing helps', 'Every prototype that failed told him something. That is the design cycle: ask, imagine, plan, build, test, improve.')],
  'whatif': {'title': 'Your challenge', 'text': 'Design a way to protect a raw egg from a fall. Build version 1, test it, change one thing, test again. How many versions did you make?'},
  'sources': ['James Dyson Foundation, “The story of the cyclone vacuum”']},
 [['5,127', 'prototypes before it worked.'],
  ['6', 'steps in the cycle: ask, imagine, plan, build, test, improve.'],
  ['Cardboard', 'was good enough for prototype 1.'],
  ['5 years', 'of tests, 5,127 prototypes.']])
merge('coding-design', C)

I = {}
I['ask-a-question'] = (
 {'title': 'The doctor who drank bacteria',
  'dek': 'He asked a question that everyone thought was answered, and tested it on himself.',
  'beats': [
   B('1980s', 'A stomach puzzle', 'Doctors believed stress and spicy food caused stomach ulcers. Barry Marshall and Robin Warren, in Australia, saw a tiny spiral-shaped germ in many ulcer patients.', 'Australia'),
   B('Question', 'Could a germ cause ulcers?', 'Most scientists laughed. Germs, they said, cannot live in stomach acid.'),
   B('1984', 'Marshall’s test', 'Marshall tried to infect animals, but it did not work. So he swallowed a drink containing the germ. In just three days he began to feel sick.'),
   B('Then', 'Medicine fixes it', 'Antibiotics cured his stomach. Soon doctors treated ulcers with antibiotics, and millions of people were cured.'),
   B('2005', 'Nobel Prize', 'Marshall and Warren won the Nobel Prize. A good question changed medicine.')],
  'whatif': {'title': 'Ask your own', 'text': 'Write a question you can test about something around you, like “Does a ball bounce higher on grass or carpet?” Then make a prediction with a reason.'},
  'sources': ['Nobel Prize, Marshall and Warren (2005)']},
 [['2005', 'Nobel Prize for the ulcer discovery.'],
  ['Question', 'a testable question can be answered by an experiment.'],
  ['Hypothesis', 'a prediction with a reason.'],
  ['Millions', 'of ulcers now cured with medicine.']])
I['fair-tests'] = (
 {'title': 'Twelve sailors and a lemon',
  'dek': 'A sea doctor ran one of history’s first fair tests.',
  'beats': [
   B('1740s', 'A deadly disease', 'On long voyages, many sailors got scurvy. They became weak, and their gums bled. Over 300 years it killed at least two million sailors.', 'At sea'),
   B('1747', 'James Lind’s plan', 'Lind, a ship’s doctor on HMS Salisbury, picked 12 sick sailors. They were all in the same place and ate the same food.'),
   B('The test', 'Six treatments', 'He split them into six pairs. Each pair got a different treatment: cider, vinegar, seawater, a spice paste, a medicine, and oranges and lemons.'),
   B('Result', 'Citrus wins', 'The two sailors who ate oranges and lemons got better quickly. The others did not.'),
   B('Why', 'It was fair', 'Only one thing was different: the treatment. That is a fair test. Many years later the navy adopted lemon juice.')],
  'whatif': {'title': 'Plan a fair test', 'text': 'Does the type of paper change how far a paper plane flies? What do you change? What must you keep the same? What will you measure?'},
  'sources': ['Royal College of Physicians of Edinburgh, James Lind', 'The James Lind Library']},
 [['12', 'sailors in Lind’s test.'],
  ['1 variable', 'changed at a time in a fair test.'],
  ['2 million', 'sailors may have died of scurvy between 1500 and 1800.'],
  ['Controls', 'are the things you keep the same.']])
I['data-and-graphs'] = (
 {'title': 'The nurse who drew with data',
  'dek': 'Florence Nightingale used a graph to change how hospitals work.',
  'beats': [
   B('1854', 'A war hospital', 'Florence Nightingale and a team of nurses arrived at a British army hospital in Turkey. Many soldiers were dying, but not from battle wounds.', 'Scutari, Turkey'),
   B('Counting', 'She kept records', 'She counted who died, when and why. Most deaths came from disease caused by dirty, crowded conditions.'),
   B('Changes', 'Clean up', 'After cleaning, fresh air and better supplies, the death rate fell sharply.'),
   B('1858', 'The rose diagram', 'Back home, Nightingale made a colourful circular chart. Each wedge showed deaths from disease, wounds, and other causes. Leaders understood at a glance.'),
   B('After', 'A pioneer', 'She became a pioneer of statistics, and the first woman elected to the Royal Statistical Society.')],
  'whatif': {'title': 'Graph it', 'text': 'Collect data from your class, like favourite season. Make a bar graph. What does it show at a glance that a list of numbers did not?'},
  'sources': ['Encyclopaedia Britannica, “Florence Nightingale”']},
 [['1858', 'the year of Nightingale’s rose chart.'],
  ['Bar graph', 'compares groups.'],
  ['Line graph', 'shows change over time.'],
  ['Title and labels', 'every graph needs them.']])
I['conclusions'] = (
 {'title': 'Do maggots come from meat?',
  'dek': 'For 200 years, scientists argued. Two experiments settled it.',
  'beats': [
   B('Long ago', 'An old belief', 'Many people believed life could appear from nothing: mice from grain, maggots from meat. It was called spontaneous generation.'),
   B('1668', 'Redi’s jars', 'Francesco Redi, an Italian, put meat in three jars: one open, one covered with gauze, one sealed. Flies laid eggs and maggots appeared on the meat in the open jar, and only on the gauze in the covered one.', 'Italy'),
   B('But', 'Still doubts', 'People said tiny microbes in broth were different. They said air was needed to create life.'),
   B('1860s', 'Pasteur’s swan necks', 'Louis Pasteur boiled broth in flasks with long, curved necks. Air could get in, but dust and microbes got trapped in the bend. The broth stayed clear.'),
   B('1864', 'The conclusion', 'Pasteur told scientists in Paris that the doctrine of spontaneous generation would never recover from this simple experiment. His evidence was clear, so everyone could check it.')],
  'whatif': {'title': 'Write a conclusion', 'text': 'Use this pattern: “My hypothesis was ___. The data showed ___. This supports or does not support my hypothesis because ___.”'},
  'sources': ['Encyclopaedia Britannica, “Spontaneous generation”', 'Institut Pasteur']},
 [['1668', 'Redi’s jars.'],
  ['1864', 'Pasteur’s talk in Paris.'],
  ['Evidence', 'beats opinion.'],
  ['Share', 'results so others can repeat them.']])
merge('investigations', I)

Wt = {}
Wt['what-is-a-wetland'] = (
 {'title': 'The duck factory',
  'dek': 'When the prairies dried up in the 1930s, ducks nearly vanished. Wetlands brought them back.',
  'beats': [
   B('Long ago', 'Dents from glaciers', 'At the end of the last Ice Age, melting glaciers left millions of shallow dents across the Prairies. They filled with water. We call them prairie potholes.', 'Prairies'),
   B('The nursery', 'A duck factory', 'These small wetlands are where a large share of North America’s ducks hatch each year. Food and cover are close together.'),
   B('1930s', 'Drought', 'In the Dust Bowl years the prairies dried. Wetlands disappeared, and duck numbers crashed.'),
   B('1938', 'Taking action', 'Hunters, farmers and scientists formed a group, Ducks Unlimited Canada, to save and rebuild wetlands.'),
   B('Today', 'Still at risk', 'In the farmland of southern and central Alberta, more than half of the original wetlands have been lost. Protecting them protects ducks, frogs and water.')],
  'whatif': {'title': 'Look closer', 'text': 'Name three living things that need a wetland for part of their life. What might happen to them if it dried out?'},
  'sources': ['Ducks Unlimited Canada, history', 'Alberta Environment, Wetlands']},
 [['1938', 'the year Ducks Unlimited Canada began.'],
  ['10,000+', 'years ago glaciers carved the potholes.'],
  ['A quarter', 'of the world’s wetlands are in Canada.'],
  ['Wetland', 'is a land that is wet part or most of the year.']])
Wt['food-chains-webs'] = (
 {'title': 'The otters that saved the kelp',
  'dek': 'A food web in the sea works like one in a wetland. Pull out one piece, and everything shifts.',
  'beats': [
   B('1700s–1900s', 'The fur hunt', 'Sea otters have the thickest fur of any animal. They were hunted for it, and nearly disappeared from B.C.’s coast.', 'B.C. coast'),
   B('Next', 'Urchins boom', 'Otters eat sea urchins. With the otters gone, the urchins multiplied and ate the kelp forests down to bare rock.'),
   B('1969–72', 'Bringing otters back', 'Scientists moved 89 sea otters from Alaska to Vancouver Island’s coast.'),
   B('Result', 'The kelp grows back', 'The otters ate urchins. The kelp came back. Fish, seals and birds returned to the kelp forest.'),
   B('Idea', 'Everything is connected', 'In a food web, taking one animal away changes the whole web. The same is true in a wetland pond.')],
  'whatif': {'title': 'Remove one', 'text': 'Draw a wetland food web with cattails, insects, frogs, herons and a hawk. What would happen if all the frogs vanished?'},
  'sources': ['Fisheries and Oceans Canada, sea otter recovery', 'The Canadian Encyclopedia, “Sea otter”']},
 [['89', 'otters moved to B.C. in 1969–72.'],
  ['Producer', 'makes food from sunlight.'],
  ['Decomposer', 'breaks down dead things.'],
  ['Keystone', 'animals hold a web together.']])
Wt['adaptations'] = (
 {'title': 'The frog that freezes solid',
  'dek': 'The wood frog lives in Alberta. In winter its heart stops, and in spring it hops away.',
  'beats': [
   B('Fall', 'Finding a spot', 'As autumn arrives, a wood frog crawls under leaves on the forest floor. It does not dig deep like some other frogs.', 'Alberta'),
   B('Winter', 'Ice forms', 'When temperatures fall below freezing, ice crystals form in the frog’s body. Its liver releases a lot of sugar, which acts like antifreeze and protects its cells.'),
   B('Frozen', 'Heart stops', 'Up to about two-thirds of the water in its body turns to ice. Its heart stops. It does not breathe. It looks dead.'),
   B('Spring', 'Thaw', 'When the weather warms, the frog thaws, the heart restarts and it hops to a pond to find a mate.'),
   B('Science', 'Studied in Canada', 'Researchers, including Kenneth Storey at Carleton University, study freeze-proof frogs to learn how cells survive extreme cold.')],
  'whatif': {'title': 'Match the adaptation', 'text': 'Choose a wetland animal and name one structure and one behaviour that help it live there. Why would it struggle in a desert?'},
  'sources': ['Canadian Wildlife Federation, wood frog', 'Carleton University, Kenneth Storey']},
 [['Two-thirds', 'of a wood frog’s body water can freeze.'],
  ['Northernmost', 'wood frogs live farther north than any other North American amphibian.'],
  ['Structure', 'a body part that helps survival.'],
  ['Behaviour', 'an action that helps survival.']])
Wt['wetland-sponges'] = (
 {'title': 'The wetland that saved a city billions',
  'dek': 'New York City found that protecting nature beat building a giant filter.',
  'beats': [
   B('1990s', 'A big bill coming', 'New York City’s water came from the Catskill mountains, cleaned naturally by forests and wetlands. Rules said they had to build a huge filter plant if the water got dirtier.', 'New York'),
   B('The choice', 'Build or protect?', 'A treatment plant would be very costly. Instead, the city put money into protecting the land and wetlands that clean the water.'),
   B('Result', 'It worked', 'Wetlands soak up rain like a sponge and slow floods. Plants and soil trap dirt and some pollution, like a filter.'),
   B('Alberta', 'Peace-Athabasca Delta', 'In northern Alberta, the Peace-Athabasca Delta is the largest inland freshwater delta in North America. It lies partly inside Wood Buffalo National Park.', 'Alberta'),
   B('Idea', 'Free services', 'Wetlands provide clean water, flood control and habitat. Protecting them is often cheaper than replacing them.')],
  'whatif': {'title': 'Make a model', 'text': 'Pour water onto a tray of bare soil and onto a tray with moss or sponge. Which holds the water? Which stays clean? What does that tell you about wetlands?'},
  'sources': ['Alberta Environment, Wetland values', 'Ramsar Convention, Peace-Athabasca Delta']},
 [['Cheaper', 'protecting a watershed can cost less than building a filter plant.'],
  ['Sponge', 'wetlands soak up floods.'],
  ['Filter', 'plants and soil trap dirt.'],
  ['Largest', 'national park in Canada: Wood Buffalo, which holds the cranes’ nesting marshes.']])
Wt['save-the-wetlands'] = (
 {'title': 'Twenty-one birds and a secret nest',
  'dek': 'The tallest bird in North America nearly vanished. Alberta wetlands hid its nest.',
  'beats': [
   B('1941', 'Almost gone', 'Only 21 whooping cranes were left in the wild. These huge white birds stand about 1.5 m tall. Nobody knew where they nested.', 'North America'),
   B('1954', 'The secret nest', 'A search party flying over northern Canada finally found their nesting marshes in Wood Buffalo National Park, in Alberta and the Northwest Territories.', 'Wood Buffalo'),
   B('Rescue', 'Protecting a path', 'Canada and the United States protected the nesting area, the winter home in Texas and the long path between them, about 4,000 km each way.'),
   B('Helpers', 'People in the wetlands', 'Scientists raised chicks in captivity and released them. Landowners and farmers kept wetlands along the way.'),
   B('Today', 'Still rare, but back', 'The wild flock that nests in Wood Buffalo now has about 560 birds. Wetlands made this recovery possible.')],
  'whatif': {'title': 'You can help', 'text': 'Choose one action for your school or family to protect a wetland. Who could you tell? What would you say?'},
  'sources': ['Parks Canada, Wood Buffalo National Park', 'Environment and Climate Change Canada, whooping crane recovery']},
 [['21', 'wild whooping cranes were left in 1941.'],
  ['About 560', 'in the Wood Buffalo flock today.'],
  ['4,000 km', 'one-way migration to Texas.'],
  ['1.5 m', 'how tall a whooping crane stands.']])
merge('wetland-ecosystems', Wt)
