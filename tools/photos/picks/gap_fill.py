"""Photos for the lessons that had none (Dec 16 2026). Build: python3 tools/photos/picks/gap_fill.py > tools/photos/batches/gap-fill.json"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from build_batch import build
P = {}
def add(unit, slug, **k): P.setdefault(unit, {}).setdefault(slug, []).append(k)

add('body-systems','body-systems', file="Anatomical moulage of human torso (Realistic lifelike model of bodily organs Made in GDR Deutsches Hygiene Museum Dresden Photo Norway 2020-01-22 DSC02499.jpg", w0=3341, h0=5009, credit="Wolfmann", license="CC BY-SA 4.0",
    alt="A pale model of a human head and chest with the front opened to show the organs inside", caption="A teaching model of the human body from a museum in Germany. It shows many organs working side by side.", notice="Pick one organ you can see. Which system does it belong to?", pos="50% 35%")
add('body-systems','bones-muscles-nerves', file="Human skeleton (Rockefeller Museum).jpg", w0=1228, h0=819, credit="Davidbena", license="CC BY-SA 4.0",
    alt="A human skeleton lying in the ground with small shells around the skull", caption="A human skeleton on display at the Rockefeller Museum in Jerusalem. Bones can last a very long time.", notice="Bones give the body its frame. Which ones can you feel in your own hand?")
add('body-systems','plant-parts', file="Plant tissue with xylem & phloem vessels (51422906964).jpg", w0=2448, h0=1920, credit="Atlas of Medical Foreign Bodies", license="CC BY-SA 2.0",
    alt="A microscope picture of plant tissue stained pink and purple, with long tube-shaped vessels", caption="Plant tissue under a microscope. The long tubes are vessels that carry water and food through a plant.", notice="Look for the long tubes. Water climbs through tubes like these from the roots.")
add('flight-floating','four-forces', file="Chanute-Herring glider 9324.jpg", w0=4608, h0=3072, credit="Chris Light", license="CC BY-SA 4.0",
    alt="A wooden-framed glider with cloth wings hanging in a museum", caption="A replica of a glider from the 1890s, in the Museum of Flight in Seattle.", notice="Find the wings. Which force do they make when air flows past?")
add('flight-floating','lift-and-weight', file="Cappadocia Balloon Inflating Wikimedia Commons.JPG", w0=5184, h0=3456, credit="Benh LIEU SONG (Flickr)", license="CC BY-SA 3.0",
    alt="Looking up inside a hot air balloon as it fills, with a flame below the open mouth", caption="A hot air balloon being filled before a flight over Cappadocia, in Turkey.", notice="Hot air weighs less than cooler air. That is how lift beats weight.")
add('grammar-toolbox','joiners', file="Locomotive coupling to a string of ENEOS gasoline tank cars in Hachioji 3.jpg", w0=4032, h0=3024, credit="Syced", license="CC0",
    alt="A locomotive at the front joining onto a line of dark tank cars", caption="A train engine coupling onto a line of tank cars. Joiners like and, but and so do the same job for sentences.", notice="Which words join two ideas in your own writing?")
add('grammar-toolbox','adverbs', file="Cheetah Run.jpg", w0=3133, h0=2088, credit="Mark Dumont", license="CC BY 2.0",
    alt="A cheetah in mid-stride with all four feet off the ground", caption="A cheetah running at the Cincinnati Zoo. How does it run? Swiftly. That word is an adverb.", notice="Try three adverbs for how this cheetah moves.")
add('grammar-toolbox','parentheses-and-abbreviations', file="Abbreviations and signs in Christlieb von Clausberg, Demonstrative Rechenkunst, 1795.jpg", w0=844, h0=1367, credit="Christlieb von Clausberg", license="Public domain",
    alt="A page from an old book listing short signs and abbreviations in rows", caption="A page of abbreviations and signs from a German maths book printed in 1795. Short forms are very old.", notice="People have been shortening words for hundreds of years. Which abbreviations do you use?", pos="50% 25%")
add('grammar','parts-of-speech', file="Printing press (Albion).JPG", w0=3456, h0=2304, credit="Rodw", license="CC BY-SA 3.0",
    alt="An old iron printing press with a big lever, in a museum", caption="An Albion printing press in a museum in England. Printers set every single word by hand.", notice="Printers sorted words one letter at a time. Every word still has a job.")
add('grammar','sentences', file="Fountain pen writing (literacy).jpg", w0=4620, h0=3388, credit="Petar Milošević", license="CC BY-SA 4.0",
    alt="A fountain pen nib writing lines of handwriting on paper", caption="A fountain pen writing on paper. A sentence starts with a thought, then a writer sets it down.", notice="Say it out loud first. Can you hear where one sentence stops?")
add('grammar','verbs', file="Rio 2016 - Eliminatórias 200m Masculino (28444797664).jpg", w0=5568, h0=3712, credit="Ricardo Augusto", license="CC BY-SA 2.0",
    alt="Sprinters running a race on a track, leaning forward with strong strides", caption="Sprinters in a 200 metre heat at the Rio 2016 Olympics. Run, race, sprint and lean are all verbs.", notice="Write one sentence about this race in the past, then in the present.", pos="50% 55%")
add('grammar','punctuation', file="Quotation Marks.jpg", w0=960, h0=540, credit="Aleman902543", license="CC BY-SA 4.0",
    alt="Different styles of quotation marks shown side by side on a plain background", caption="Quotation marks come in a few shapes. They always show that someone is speaking or that words are borrowed.", notice="Find the pairs. Quotation marks always come in twos.")
add('grammar','confused-words', file="Compact Oxford English Dictionary 2.jpg", w0=3794, h0=2595, credit="Cullen328", license="CC BY-SA 4.0",
    alt="An open dictionary with tiny printed columns of words and meanings", caption="A page of the Compact Oxford English Dictionary. It prints four pages in one, so you need a magnifier.", notice="When two words sound the same, a dictionary settles which one fits.")
add('grammar','words-that-cost-money', file="Morse key and soounder at MIT flea.agr.jpg", w0=3264, h0=2448, credit="ArnoldReinhold", license="CC BY-SA 4.0",
    alt="A brass Morse telegraph key and a wooden sounder sitting on a table", caption="A Morse telegraph key and sounder. A telegraph sender tapped out each word, and each word cost money.", notice="Fewer words meant lower cost. What would you cut from your message?")
add('inform-persuade-present','write-to-persuade', file="Carter and Ford in a debate, September 23, 1976 (cropped).jpg", w0=4163, h0=2714, credit="David Hume Kennerly", license="Public domain",
    alt="Two men standing at podiums on a stage during a debate in 1976", caption="Two candidates for U.S. president debating in 1976. Each tried to persuade voters with reasons.", notice="A good persuader gives reasons, not just opinions.", pos="50% 40%")
add('inform-persuade-present','talk-it-through', file="Council Circle at Whaler's Cove.jpg", w0=5184, h0=3456, credit="Kevin Payravi", license="CC BY-SA 4.0",
    alt="A ring of wooden seats on the ground facing each other in an open space by the sea", caption="A council circle at a park in California. Sitting in a circle lets everyone see and hear each other.", notice="Why might a circle work better than rows for sharing ideas?")
add('matter','density-sink-or-float', file="Oil and water don't mix.png", w0=501, h0=422, credit="Linda116", license="CC BY-SA 4.0",
    alt="A clear glass with a layer of oil floating on top of a layer of water, each labelled", caption="Oil floats on water because it is less dense. The two liquids will not mix.", notice="Which layer is on top? Predict where a drop of honey would sit.")
add('matter','mixtures', file="Hot Filtration - Set up.jpg", w0=1039, h0=617, credit="Suman6395", license="CC BY-SA 4.0",
    alt="A flask on a hot plate with a funnel and filter paper held above another flask", caption="A filtering set-up in a science lab. A filter lets liquid through and keeps solid bits back.", notice="Filtering is one way to separate a mixture. What is caught in the paper?")
add('poetry','acrostic-poems', file="Alphabet Blocks.jpg", w0=3456, h0=4608, credit="Mary Mark Ockerbloom", license="CC BY-SA 4.0",
    alt="Old wooden alphabet blocks with painted letters and little drawings", caption="Old wooden alphabet blocks. An acrostic poem starts every line with one letter, like a row of blocks.", notice="Pick a word and spell it down the page. What could each line say?", pos="50% 40%")
add('poetry','shape-poems', file="Calligram in the shape of a lion.jpg", w0=2699, h0=2000, credit="Unknown artist", license="Public domain",
    alt="A lion made out of lines of fine handwriting in ink and gold", caption="A lion made from lines of writing, from Persia in the 1800s. The words are the picture.", notice="The writing makes the lion. What shape would your poem take?")
add('reading-responses','feelings-and-predictions', file="Winslow Homer - Girl Reading Under an Oak Tree (1879).jpg", w0=1716, h0=1166, credit="Winslow Homer", license="Public domain",
    alt="A painting of a girl sitting on the grass under a big oak tree, reading a book", caption="Girl Reading Under an Oak Tree, painted by Winslow Homer in 1879.", notice="How do you think she feels as she reads? What clues tell you?")
add('reading-responses','story-painter-and-summary', file="Taran Lighthouse Kalinigrad Oblast Tatiana Yagunova Watercolor painting.jpg", w0=5423, h0=4394, credit="Tatiana Yagunova", license="CC BY-SA 4.0",
    alt="A watercolour painting of a lighthouse on a cliff above the sea", caption="A watercolour of a lighthouse by Tatiana Yagunova. Story painters turn words into pictures like this.", notice="What would you paint if the story said, a lighthouse on a stormy night?")
add('reading-responses','respond-with-evidence', file="Still-life with Book and Magnifying Glass - Ozias Leduc.jpg", w0=640, h0=440, credit="Ozias Leduc", license="Public domain",
    alt="A painting of a book lying open next to a magnifying glass on a table", caption="Still-life with Book and Magnifying Glass, painted by the Quebec artist Ozias Leduc.", notice="Good readers look closely, like detectives. Where in the book is your proof?")
add('story-writing','story-mountain', file="Evans Peak Panorama.jpg", w0=12648, h0=4000, credit="The Cosmonaut", license="CC BY-SA 2.5 ca",
    alt="A wide view of a rocky mountain peak rising above the forest and valley", caption="A wide view from Evans Peak. A story climbs like a mountain: it builds up, peaks, then comes down.", notice="Where is the peak? In a story that is the exciting moment.")
add('story-writing','great-leads', file="Fishing hooks on white surface.jpg", w0=945, h0=933, credit="daniel jaeger", license="CC BY-SA 2.5",
    alt="A row of silver fishing hooks lined up on a white background", caption="Fishing hooks. A great lead is a hook, too. It catches the reader in the first line.", notice="What would catch you in the first line of a story?")
add('story-writing','revise-and-edit', file="Example of copyedited manuscript.jpg", w0=1836, h0=3264, credit="Phoebe", license="CC BY-SA 3.0",
    alt="A typed page with handwritten marks, crossed-out words and notes in the margins", caption="A typed page covered in edits. Real writers revise again and again.", notice="Find one change. Did it make the writing clearer?", pos="50% 30%")
add('sun-moon-sky','day-and-night', file="Earth's City Lights by DMSP, 1994-1995 (large).jpg", w0=4800, h0=2400, credit="NASA and NOAA (data: Marc Imhoff, Christopher Elvidge)", license="Public domain",
    alt="A map of Earth at night with bright dots of city lights on dark continents", caption="Earth's city lights, built from satellite data. Lights show where it is night and where people live.", notice="Find your part of North America. Why are some places dark?")
add('sun-moon-sky','moon-phases', file="Lunar phases al-Biruni.jpg", w0=2192, h0=1544, credit="Al-Biruni", license="Public domain",
    alt="An old drawing of the Moon in different phases around a circle, with writing in Arabic", caption="Moon phases drawn in a manuscript of the scholar al-Biruni, who lived about 1,000 years ago.", notice="People have drawn the Moon's phases for a very long time. Which phase is tonight's?")
add('tuck-everlasting','ch-4-8-the-tucks', file="Epping Forest High Beach Essex England - spring pond 05.jpg", w0=3000, h0=2000, credit="Acabashi", license="CC BY-SA 4.0",
    alt="A small still pond with mossy banks among trees in a forest", caption="A spring-fed pond in Epping Forest, England. The Tucks' home sits beside a quiet pond in the woods.", notice="Does this look like a place where time could stand still?")
add('tuck-everlasting','ch-12-16-the-wheel-and-the-bargain', file="Ferris-wheel.jpg", w0=800, h0=592, credit="Unknown author", license="Public domain",
    alt="An old black-and-white photograph of a giant Ferris wheel above a fair", caption="The first Ferris wheel, built for the 1893 World's Fair in Chicago. A wheel turns round and round.", notice="Why might the story compare life to a wheel?")
add('tuck-everlasting','ch-17-21-would-you-drink', file="Spring forest in black and white.jpg", w0=4608, h0=3072, credit="JC Essentials ;)", license="CC BY 2.0",
    alt="A black-and-white photo of forest trees and mist in spring", caption="A quiet forest in black and white. The story's spring is hidden in a wood like this.", notice="If you found a spring that stopped time, would you drink? Why?")
add('tuck-everlasting','ch-22-25-epilogue-the-plan', file="Bufo bufo 2015 G3.jpg", w0=4800, h0=3400, credit="George Chernilevsky", license="Public domain",
    alt="A brown toad sitting among tree roots", caption="A common toad among roots. A toad plays a small but important part in this story.", notice="Why would a writer put a small animal in a big story?")
add('tuck-everlasting','themes-and-final-project', file="Growth Rings tree rings 02.jpg", w0=8000, h0=6000, credit="Vijayanrajapuram", license="CC BY-SA 4.0",
    alt="Cut tree trunk ends showing rings of growth", caption="Tree rings. Each ring is one year of growth, a real way to see time passing.", notice="Count the rings on one trunk. What changes as time goes by?")
add('weather-climate','wind-and-fronts', file="Cloud wall associated with fast moving cold front - NOAA.jpg", w0=1804, h0=1208, credit="NOAA National Weather Service", license="Public domain",
    alt="A dark wall of cloud sweeping across flat land as a cold front arrives", caption="A wall of cloud along a fast-moving cold front. Cold air pushes under warm air and lifts it.", notice="Fronts often bring sudden wind and weather changes.")
add('wetland-ecosystems','adaptations', file="Ondatra zibethicus FWS.jpg", w0=600, h0=330, credit="David Menke, U.S. Fish and Wildlife Service", license="Public domain",
    alt="A muskrat swimming with its head above water", caption="A muskrat swimming in a wetland. It has a flat tail and waterproof fur, built for life in water.", notice="Which body parts help it live here?")
add('wetland-ecosystems','save-the-wetlands', file="Prairie Pothole Landscape Lake Andes Wetland Management District South Dakota.jpg", w0=8048, h0=3920, credit="USFWS Mountain-Prairie", license="Public domain",
    alt="A wide view of prairie with many small ponds scattered across the grass", caption="Prairie potholes in South Dakota. Wetlands like these dot the Prairies, including Alberta.", notice="Each small pond is a home for birds, insects and plants.")
add('wonder','parts-2-3-via-summer', file="Photograph of Astronaut Malcolm Scott Carpenter Putting on Space Helmet Prior to Aurora 7 Launch - DPLA - fc6e27066122187385a84c6114477d9d.jpg", w0=2244, h0=2864, credit="U.S. Senate Committee on Aeronautical and Space Sciences", license="Public domain",
    alt="A man in a silver space suit with a helmet being fitted on his head", caption="Astronaut Scott Carpenter putting on his space helmet in 1962. In Wonder, Auggie wears one, too.", notice="Why would a helmet change how people see you, or how you see them?", pos="50% 30%")
add('word-study','word-parts', file="Latin dictionary.jpg", w0=1408, h0=1120, credit="Dr. Marcus Gossler", license="CC BY-SA 3.0",
    alt="Several big old volumes of a Latin dictionary stacked on a reading-room table", caption="A big Latin dictionary. Many English prefixes and roots come from Latin words.", notice="Look for roots you know. Spect means see in inspect.")

add('coding-design','algorithms', file="Pound cake recipe card - Handwritten 2024-05-21 103943 page 1.jpg", w0=994, h0=603, credit="SJGW", license="CC BY-SA 4.0",
    alt="A handwritten recipe card listing ingredients and numbered steps for a pound cake", caption="A handwritten recipe card. A recipe is an algorithm: steps in order that always give the same cake.", notice="What happens if you do two steps in the wrong order?")
add('grammar','spelling', file="Scrabble game in progress.jpg", w0=4908, h0=3252, credit="thebarrowboy", license="CC BY 2.0",
    alt="A Scrabble board with wooden letter tiles spelling crossing words", caption="A Scrabble game in progress. Every word on the board is built from letters, just like prefixes and suffixes.", notice="Find a word that has a prefix or a suffix tile at its end or start.")
add('poetry','sound-and-rhythm', file="Haiku about travel on display in Ueno Station (50516534571).jpg", w0=6240, h0=4160, credit="Real Estate Japan", license="CC BY 2.0",
    alt="A framed display of a haiku poem about travel on a wall in a train station", caption="A haiku on display in Ueno Station in Tokyo. Poems can turn up in everyday places.", notice="Where have you seen a poem outside of a book?")
add('story-writing','characters', file="Marionettes in line.jpg", w0=3968, h0=2848, credit="Herzi Pinki", license="CC BY-SA 3.0",
    alt="A row of marionette puppets hanging side by side, each with a different costume and face", caption="Marionette puppets at a festival in Austria. Each one looks different, just like a good character.", notice="What makes one puppet feel different from the next? Look at faces and clothes.")
add('reading-responses','questions-and-connections', file="Question mark road sign, Australia.jpg", w0=800, h0=648, credit="Colin Kinner", license="CC BY 2.0",
    alt="A red triangle road sign with a white question mark on it, against a blue sky", caption="A road sign in Australia with a question mark. Good readers keep asking questions as they go.", notice="What question would you put on a sign for the book you are reading?")
add('reading-responses','book-clubs', file="Old Books 01.JPG", w0=2400, h0=2466, credit="Ch. Maderthoner", license="CC0",
    alt="A leaning stack of old books with worn leather covers", caption="A stack of old books. A book club gives every book a bigger audience than one reader.", notice="Which book would you choose for your club? Why?")
add('inform-persuade-present','know-your-purpose', file="Thailand Traffic-signs Warning-sign-01a.jpg", w0=1649, h0=1649, credit="CEphoto, Uwe Aranas", license="CC BY-SA 4.0",
    alt="A yellow diamond road sign showing a curve to the right", caption="A curve warning sign in Thailand. Every sign has a purpose: this one informs drivers and keeps them safe.", notice="Does this sign inform, persuade or entertain? Why does that matter?")
add('inform-persuade-present','write-to-inform', file="StoreDanskeEncyklopaedi.jpg", w0=2592, h0=1944, credit="Henning Makholm", license="Public domain",
    alt="A shelf of matching encyclopedia volumes with titles on the spines", caption="A full set of the Danish encyclopedia. Informational writing is made to explain facts clearly.", notice="Where would you look up a fact? How do you know the source is good?")
add('inform-persuade-present','present-it', file="Gooseneck microphone on podium with stage bokeh lights 02.jpg", w0=6000, h0=4000, credit="A S M Jobaer", license="CC BY-SA 4.0",
    alt="A close-up of a microphone on a podium with soft blurry stage lights behind it", caption="A microphone on a podium. Speaking up takes a clear voice, good pace and practice.", notice="What helps you speak clearly in front of a group?")
add('wonder','parts-4-5-jack-justin', file="Jack-o'-lantern 20091031.jpg", w0=3648, h0=2736, credit="ami harikoshi", license="CC BY 2.0",
    alt="A carved jack-o'-lantern pumpkin glowing orange in the dark", caption="A jack-o'-lantern. Halloween is a big night in Wonder, when masks change how people act.", notice="Why might a costume make someone feel braver, or more hidden?")
add('wonder','themes-choose-kind', file="Kindness Rocks Project near Bochum.jpg", w0=942, h0=751, credit="Moonbarker", license="CC0",
    alt="A small painted rock hidden at the foot of a pole, left for someone to find", caption="A painted rock from the Kindness Rocks Project in Germany. People hide them for strangers to find.", notice="What is one small kind thing you could leave for someone to find?")
add('whole-number-operations','long-division-2-digit', file="Black(green)board-eqns.jpg", w0=696, h0=465, credit="Andrzej 22", license="CC0",
    alt="A green blackboard covered in chalk equations", caption="A blackboard full of chalk equations. Long division is worked out step by step, line by line.", notice="Check each step on the board. What stays the same from one line to the next?")
add('word-study','figurative-language', file="Its raining cats and cats (8294831941).jpg", w0=4928, h0=3280, credit="Takashi Hososhima", license="CC BY-SA 2.0",
    alt="Several cats lying and sitting on floor cushions in a cat cafe", caption="A cat cafe in Tokyo. The photographer joked, It is raining cats and cats. The idiom is raining cats and dogs.", notice="Figurative language is not literal. What does raining cats and dogs really mean?")

if __name__=='__main__':
    json.dump(build(P), sys.stdout, indent=1, ensure_ascii=False)
