"""True stories, wow facts and Did-you-know cards for the Hatchet and Wonder lessons. Merged by tools/add_la_enrichment.py.
No novel text. Each story is about the real world (author, science, places), spoiler-safe for the lesson it sits in."""

def B(when, title, text, where=None):
    d = {"when": when, "title": title, "text": text}
    if where: d["where"] = where
    return d

HATCHET = {
"chapters-1-5": {
 "true_story": {"title": "The writer who really did it", "dek": "Gary Paulsen made Brian’s wilderness feel real because he had spent years in the real thing.",
  "beats": [
   B("1939", "Born in Minneapolis", "Gary Paulsen was born in Minneapolis, Minnesota. His father was a career Army officer, and Gary grew up to be an outdoorsman: a hunter and trapper who loved the wild.", "Minnesota, USA"),
   B("1983", "Dogs, snow and a long race", "Paulsen trained sled dogs and entered the Iditarod, a sled dog race of about 1,150 miles across Alaska. He finished 41st out of 54 racers. He slept in the cold and fought storms, and learned how small a person feels in the wild.", "Alaska, USA"),
   B("Later", "A sailor too", "He also spent more than ten years sailing the Pacific Ocean. All that time outdoors went into his stories.", "Pacific Ocean"),
   B("1987", "Hatchet is published", "He turned what he knew about cold, hunger, bugs and fear into a story about a boy alone. The book earned a Newbery Honor, one of the biggest awards for children’s books."),
  ],
  "whatif": {"title": "Your turn", "text": "Paulsen wrote about what he knew. What do YOU know really well that could make a story feel real?"},
  "sources": ["Wikipedia: Gary Paulsen and Hatchet (novel), checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["200+", "books written by Gary Paulsen, many about the outdoors."], ["3", "Newbery Honors: Dogsong, Hatchet and The Winter Room."], ["1,150", "miles in the Iditarod sled dog race, which Paulsen entered in 1983."], ["1987", "the year Hatchet came out. The same year, a tornado hit Edmonton."]]},
 "wow": [
  {"q": "What is a bush plane?", "a": "A small plane built to land where there are no airports: on lakes (with floats), gravel bars and rough strips. In northern Canada they carry people, mail and groceries to places with no roads."},
  {"q": "Why do pilots keep an emergency beacon on board?", "a": "A beacon is a small radio that sends a signal when switched on. Satellites can hear it and tell rescuers roughly where to look. Today’s beacons are much better than the older ones from the time the book was written."},
  {"q": "How many lakes does Canada have?", "a": "Millions of them. Canada has more lakes than any other country, which is why float planes are so useful here."},
  {"q": "Is the novel a true story?", "a": "No, Brian is made up. But Paulsen worked hard to make the wilderness details true, from the bugs to the cold nights."}]},
"chapters-6-10": {
 "true_story": {"title": "How to light a fire when everything is damp", "dek": "Fire is Brian’s biggest problem. It is a real one for real campers, too.",
  "beats": [
   B("The science", "Three things, always", "Fire needs fuel (something to burn), heat (to get started) and oxygen (air). Take away any one and the fire dies. Firefighters call this the fire triangle."),
   B("The spark", "Steel meets rock", "Strike steel against certain rocks, like flint, and tiny bits of hot metal fly off. Those sparks are the same idea as a hatchet scraping a rock wall. But a spark alone is not a fire. It needs something very dry and very fine to catch."),
   B("The tinder", "Dry, thin and papery", "Good tinder is dry, thin and fluffy: shaved wood, dry grass, or the papery curls that peel off a paper birch tree. Wet moss and big logs will not catch."),
   B("The patience", "Small to big", "Real fire-makers build up slowly: tiny twigs, then fingers, then wrists. Rush it and the flame dies. Brian’s failures are the same ones many beginners have."),
  ],
  "whatif": {"title": "What would you do?", "text": "Brian has no matches. Name the three fire ingredients and decide which one he is missing at first."},
  "sources": ["Wikipedia: Fire triangle, North American porcupine, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["3", "sides of the fire triangle: fuel, heat, oxygen."], ["30,000", "quills cover a grown North American porcupine."], ["0", "quills a porcupine can shoot. It cannot throw them."]]},
 "wow": [
  {"q": "Can a porcupine throw its quills?", "a": "No. That is a myth. Quills come loose very easily when something touches them, which makes it seem like they were thrown. Each quill has tiny barbs, so it is hard to pull out."},
  {"q": "Is it safe to eat wild berries if animals eat them?", "a": "No. Some wild berries and plants are safe to eat only for certain animals. Experts say never eat a wild plant unless you are sure what it is."},
  {"q": "What makes good tinder?", "a": "Tinder is anything dry, thin and fluffy that catches a spark: shredded bark, dry grass, or fine wood shavings. Thick or wet material will not catch."},
  {"q": "What do wilderness experts say about building a shelter first?", "a": "That a shelter, water, and warmth come before food. A person can go much longer without food than without warmth."}]},
"chapters-11-15": {
 "true_story": {"title": "The girl who followed the water", "dek": "In 1971 a real teenager survived alone in the Amazon rainforest. Her secret was not strength. It was knowing what to do.",
  "beats": [
   B("Dec 24, 1971", "A plane breaks apart", "Juliane Koepcke was 17 and flying over the Peruvian rainforest when her plane was struck by lightning and broke apart high in the sky. Sadly, most people on board did not survive.", "Peru"),
   B("The first night", "Alone, hurt and afraid", "She was still strapped to her row of seats on the forest floor. She had a broken collarbone, a hurt knee and many cuts, and almost nothing with her."),
   B("Her training", "Her parents were scientists", "Her parents studied rainforest animals and Juliane had lived at a research station there. She remembered a key lesson: small streams lead to bigger streams, and bigger streams lead to people."),
   B("About 11 days", "Follow the water", "She followed a creek to a river, slowly, day after day, through insect bites and hurt arm. After about nine days she found a camp that forest workers had set up. They came back, found her, and took her by canoe to help."),
   B("Today", "She became a scientist", "Juliane grew up to study bats and other mammals. She says what saved her was staying calm and thinking step by step."),
  ],
  "whatif": {"title": "Think about it", "text": "Brian also has to decide to stop feeling sorry for himself and start thinking. What is the difference between panicking and planning?"},
  "sources": ["Wikipedia: Juliane Koepcke and LANSA Flight 508, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["11 days", "Juliane Koepcke spent alone in the rainforest before she was rescued."], ["17", "her age when it happened."], ["S.T.O.P.", "Stop, Think, Observe, Plan: a real rule that wilderness experts teach."], ["3", "the rule of threes: about 3 minutes without air, 3 days without water, 3 weeks without food."]]},
 "wow": [
  {"q": "What does S.T.O.P. stand for?", "a": "Stop, Think, Observe, Plan. Search and rescue teachers say it for anyone who is lost. First stop moving, calm down, look around, then make a plan."},
  {"q": "Why do fish seem to be in a different place than they really are?", "a": "Light bends when it goes from water into air. The fish is a bit deeper or to one side of where it looks. Spear fishers learn to aim lower."},
  {"q": "Does staying calm really help survival?", "a": "Yes. When people panic they make quick, bad choices and waste energy. Rescue teams practise staying calm."},
  {"q": "What should you do before a hike?", "a": "Tell someone where you are going and when you will be back. It is the single best way to be found."}]},
"chapters-16-19": {
 "true_story": {"title": "Edmonton, 1987: the day the sky turned", "dek": "The year Hatchet came out, a real storm hit Alberta’s capital. It shows why Brian’s storm is not just made up.",
  "beats": [
   B("July 31, 1987", "A hot, sticky Friday", "It was a hot summer day in Edmonton. By afternoon the sky changed colour and a huge storm cloud rose over the city.", "Edmonton, Alberta"),
   B("Late afternoon", "The tornado touches down", "A tornado, a spinning funnel of wind, reached the ground and cut through the east side of the city. It was an F4, one of the strongest tornadoes ever seen in Canada. Sadly 27 people lost their lives."),
   B("Afterwards", "A city helps itself", "Neighbours, strangers and the Red Cross helped each other dig out and rebuild. Edmontonians still call the day Black Friday. Alberta built a new warning system that can break into radio and TV when danger is coming."),
   B("Today", "Warnings that save lives", "Environment Canada now watches storms with radar and sends alerts to phones. Learn the safe place at school and home: the lowest floor, an inside room, away from windows."),
  ],
  "whatif": {"title": "Think about it", "text": "Storms in the book make Brian’s life harder. How can nature be both beautiful and dangerous?"},
  "sources": ["Wikipedia: Edmonton tornado and Cospas-Sarsat, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["27", "people lost their lives in the 1987 Edmonton tornado."], ["F4", "its strength on the Fujita scale (F0 to F5)."], ["60,000+", "people rescued since 1982 with help from a satellite beacon system that Canada helped start."], ["Most", "tornadoes in Canada happen in summer, on the Prairies and in Ontario."]]},
 "wow": [
  {"q": "What is the Fujita scale?", "a": "A scale from F0 to F5 that rates how strong a tornado is by the damage it causes. It is named after Dr. Ted Fujita, a Japanese-American storm scientist."},
  {"q": "What should you do if a tornado warning is issued?", "a": "Go to the lowest floor, into an inside room, away from windows. Crouch low and cover your head. Never try to outrun a tornado."},
  {"q": "How are people rescued in the wilderness today?", "a": "Special rescue centres across Canada track emergency beacons by satellite and send planes, helicopters or ground teams to the location."},
  {"q": "What is a climax?", "a": "The highest point of tension in a story, where the biggest problem is faced. Plot it on your story mountain and ask: could the story have gone another way?"}]},
"themes-and-final-project": {
 "true_story": {"title": "The book that readers would not let end", "dek": "Kids kept writing to Gary Paulsen asking, “But what happened next?” He listened.",
  "beats": [
   B("After 1987", "Readers want more", "Many readers wondered what happened to Brian next, and what would have happened if he had not been rescued."),
   B("1996", "Brian’s Winter", "Paulsen wrote Brian’s Winter, a book that imagines a different ending to Hatchet, where Brian is not rescued and must face a northern winter. A great example of how a writer can ask “what if?”"),
   B("Later", "A whole series", "In all, five Brian books were written: Hatchet (1987), The River (1991), Brian’s Winter (1996), Brian’s Return (1999) and Brian’s Hunt (2003)."),
   B("Today", "Still in classrooms", "Gary Paulsen passed away in 2021, but Hatchet is still one of the most-read novels in classrooms in Canada and the United States."),
  ],
  "whatif": {"title": "Your turn", "text": "Write your own “what if?” about the book. What if Brian had never found the pilot’s survival pack? What might change in his character?"},
  "sources": ["Wikipedia: Hatchet (novel), Brian’s Winter, Gary Paulsen, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["5", "Brian books written by Gary Paulsen."], ["200+", "books in his career."], ["2021", "the year Paulsen passed away, after a long writing life."], ["1991", "year The River, the second Brian book, came out."]]},
 "wow": [
  {"q": "What is a theme?", "a": "A theme is the big idea a story says about life, like “you can change when life gets hard”. It is different from the topic, which might just be “survival”."},
  {"q": "What is a sequel?", "a": "A book that continues a story from an earlier book. Brian’s Winter is not a normal sequel, because it re-imagines the ending of Hatchet."},
  {"q": "Can a story be fiction and still teach real skills?", "a": "Yes. Many readers learn real survival ideas from Hatchet, like building shelter and staying calm, even though the story is made up."},
  {"q": "Why do authors write sequels?", "a": "Because readers love the characters and want more, or because the author has another question about them."}]},
}

WONDER = {
"part-1-august": {
 "true_story": {"title": "The ice cream shop and the song", "dek": "Wonder began with a few seconds at an ice cream shop and a song in a car.",
  "beats": [
   B("A summer day", "A meeting she handled badly", "Author R.J. Palacio was at an ice cream shop with her sons when she saw a girl with a facial difference. Her son reacted with surprise, and in her rush to leave Palacio did not handle the moment the way she wished she had.", "New York, USA"),
   B("Later that day", "A song on the radio", "While driving, she heard the song “Wonder” by Natalie Merchant. The word and its meaning stuck with her. She says that was the moment the story began."),
   B("2012", "A book is born", "Wonder was published in 2012. Palacio wrote it to show what life feels like for a kid who gets stared at. She called the main character August Pullman."),
   B("Today", "Millions of readers", "Wonder became a worldwide bestseller, was turned into a movie in 2017, and has been translated into 29 languages."),
  ],
  "whatif": {"title": "Think about it", "text": "Palacio turned a moment she regretted into something good. Have you ever wished you had handled a moment differently? What would you do now?"},
  "sources": ["Wikipedia: Wonder (Palacio novel) and Treacher Collins syndrome, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["2012", "the year Wonder was published."], ["2017", "the year the movie came out."], ["1 in 50,000", "babies are born with Treacher Collins syndrome, the kind of facial difference the book describes."], ["29", "languages Wonder has been translated into."]]},
 "wow": [
  {"q": "What is a facial difference?", "a": "A face that looks different from most because of how it formed before birth. People with facial differences are just like everyone else inside, and they often face staring or teasing."},
  {"q": "Who played Auggie in the movie?", "a": "Jacob Tremblay, a Canadian actor from Vancouver, British Columbia."},
  {"q": "Is Auggie a real person?", "a": "No. He is a character. But Palacio based his feelings on how real kids with facial differences say it feels."},
  {"q": "Why does Auggie wear an astronaut helmet?", "a": "In the book it helps him hide from stares. In real life, helmets protect astronauts from the dangers of space. It is a nice symbol of being brave in a strange world."}]},
"parts-2-3-via-summer": {
 "true_story": {"title": "One event, many truths", "dek": "In 1950 a movie showed one event told four different ways. Wonder does something similar.",
  "beats": [
   B("1950", "A famous film", "Japanese director Akira Kurosawa made a film called Rashomon. Four people describe the same event, and each tells it differently.", "Japan"),
   B("Since then", "The Rashomon effect", "People now use the name “the Rashomon effect” for when different people remember the same moment in different ways, because they each notice different things."),
   B("In Wonder", "Many narrators", "R.J. Palacio lets Auggie, Via, Summer, Jack, Justin, Miranda and others tell parts of the story. We get inside many heads, so we see how one hallway or one lunch looks different to each."),
   B("In real life", "A lesson for friends", "When two friends disagree about what happened, both may be telling what they really saw. Good friends ask, “What did it look like from where you stood?”"),
  ],
  "sources": ["Wikipedia: Rashomon (1950 film), checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["8", "narrators tell parts of Wonder."], ["1950", "year of the film Rashomon, which made this idea famous."], ["I", "first-person narrators say \u201cI\u201d and let us hear inner thoughts."], ["He/She", "third-person narrators stand outside the character."]]},
 "wow": [
  {"q": "What is point of view?", "a": "The eyes through which we see a story. First person is “I”. Third person is “he” or “she”."},
  {"q": "Why do authors use more than one narrator?", "a": "So readers can understand characters from the inside and see how one event feels different to different people."},
  {"q": "Are there programs for brothers and sisters like Via?", "a": "Yes. Some communities have programs for siblings of kids with special needs, where they meet others who share the same feelings."},
  {"q": "Can two people see the same thing and both be honest?", "a": "Yes. Each person notices different details and remembers through their own feelings."}]},
"parts-4-5-jack-justin": {
 "true_story": {"title": "The villain gets a chapter", "dek": "After Wonder, readers wanted to know more about the other characters. Palacio listened.",
  "beats": [
   B("2012–14", "Readers ask questions", "Many readers asked: why did Julian act the way he did? Palacio had thought about it too."),
   B("2014", "The Julian Chapter", "She wrote a story, now part of Auggie & Me, telling the story from Julian’s point of view. It does not make bad choices okay. It helps us understand why a person might make them."),
   B("2015", "Auggie & Me", "She also wrote Auggie & Me, a companion book with three stories, each telling events of Wonder from a different point of view."),
   B("The big idea", "Understanding isn’t excusing", "To understand why someone did something is not the same as saying it was okay. Writers do this work so that readers learn from mistakes."),
  ],
  "sources": ["Wikipedia: Wonder (Palacio novel), Auggie & Me, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["2014", "The Julian Chapter was published."], ["2015", "Auggie & Me, with three more points of view."], ["2", "friends, Jack and Justin, each show a different side of friendship in Wonder."], ["1", "choice can change a friendship. Can one choice also repair it?"]]},
 "wow": [
  {"q": "Can a person have mixed feelings?", "a": "Yes. Almost everyone does at times. Jack likes Auggie and also worries what others think. Both feelings can be real at once."},
  {"q": "What does “loyalty” mean?", "a": "Staying true to a friend, especially when it is hard."},
  {"q": "Can people change?", "a": "Many can, especially when they notice how their choices affected someone and decide to do better."},
  {"q": "What can you do if you hear someone being unkind?", "a": "Speak up kindly, support the person who was hurt, and tell a trusted adult if needed."}]},
"parts-6-7-august-miranda": {
 "true_story": {"title": "Canadians in space", "dek": "Auggie dreams of being an astronaut. Real Canadians have actually gone.",
  "beats": [
   B("Oct 5, 1984", "The first Canadian in space", "Marc Garneau, an engineer from Quebec City, flew on the space shuttle Challenger. He was the first Canadian ever in space.", "Quebec, Canada"),
   B("1992", "Roberta Bondar", "Dr. Roberta Bondar, a doctor and scientist from Sault Ste. Marie, Ontario, became the first Canadian woman in space, and the first neurologist in space. She studied how the brain and body change without gravity."),
   B("2013", "Chris Hadfield commands", "Chris Hadfield became the first Canadian to command the International Space Station. His videos of life in space, including a song, were seen by millions."),
   B("Today", "A helmet that sees out", "Space helmets protect astronauts from the vacuum, heat and cold. Auggie’s helmet is a kind of shield too. Both let a person move through a hard place."),
  ],
  "sources": ["Wikipedia: Marc Garneau, Roberta Bondar, Chris Hadfield, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["1984", "first Canadian in space: Marc Garneau."], ["1992", "first Canadian woman in space: Roberta Bondar."], ["2013", "Chris Hadfield commands the International Space Station."], ["400 km", "about how high the Space Station circles above Earth."]]},
 "wow": [
  {"q": "Why do astronaut helmets have gold visors?", "a": "A thin layer of gold on the visor reflects strong sunlight and heat, protecting the astronaut’s eyes."},
  {"q": "What is a claim?", "a": "A statement you think is true, like “Miranda is a good friend.” You back it up with evidence from the text."},
  {"q": "Why do characters sometimes hide how they feel?", "a": "Because they are afraid of being judged, hurt, or left out. Good readers look at actions and words for clues."},
  {"q": "Why do hard feelings sometimes come out sideways?", "a": "When someone is hurt or scared, they may snap, hide or pretend. Looking for the feeling under the action is called making an inference."}]},
"part-8-august": {
 "true_story": {"title": "From a book to the big screen", "dek": "A Canadian kid actor brought Auggie to life in 2017.",
  "beats": [
   B("Nov 17, 2017", "The movie arrives", "Wonder came to movie screens in the United States on November 17, 2017, directed by Stephen Chbosky."),
   B("Casting Auggie", "A Canadian star", "Auggie was played by Jacob Tremblay, a young actor from Vancouver, British Columbia. His acting earned him fans around the world.", "Vancouver, Canada"),
   B("The work", "Acting from behind makeup", "To show Auggie’s face, the film team used special makeup. Tremblay still had to show every feeling through it, mostly with his eyes and voice."),
   B("The message", "More alike than different", "Many families and schools watched the movie together. The message they took away: a face is not all a person is."),
  ],
  "sources": ["Wikipedia: Wonder (film), Jacob Tremblay, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["2017", "the Wonder movie came out."], ["2006", "the year Jacob Tremblay was born."], ["8", "narrators in the book."], ["1", "big idea: kindness is a choice."]]},
 "wow": [
  {"q": "What is an arc?", "a": "The path a character travels from the start of a story to the end. Auggie’s arc takes him from hiding to being seen."},
  {"q": "What does “courage” mean?", "a": "Doing the right thing even when you feel afraid. Courage can be small, like saying hello."},
  {"q": "Why do stories end with a ceremony?", "a": "Because it gives readers a clear moment of resolution where the characters’ growth is noticed."},
  {"q": "What is a resolution?", "a": "The part of the plot where the main problem is solved or settled."}]},
"themes-choose-kind": {
 "true_story": {"title": "Fifty pink shirts", "dek": "A real Canadian story of kindness in Nova Scotia that turned into Pink Shirt Day.",
  "beats": [
   B("2007", "A new student is bullied", "On the first day of school, a grade 9 student at a high school in Nova Scotia wore a pink polo shirt. Some older students bullied him for it.", "Nova Scotia"),
   B("That night", "Two older students act", "Grade 12 students David Shepherd and Travis Price of Berwick heard about it. They bought 50 pink shirts to hand out."),
   B("Next day", "A sea of pink", "They shared the pink shirts with students at school, so the bullied student would not be standing alone."),
   B("Since then", "Pink Shirt Day", "Pink Shirt Day is now held every February across Canada. Schools, businesses and families wear pink to show that bullying is not okay."),
  ],
  "whatif": {"title": "Your turn", "text": "Mr. Browne’s precept says choose kind. What would “choose kind” look like at your school tomorrow?"},
  "sources": ["Wikipedia: Pink Shirt Day, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["50", "pink shirts bought by two students."], ["2007", "year it happened."], ["February", "when Pink Shirt Day is held in Canada."], ["365", "days of wonder: Palacio also wrote a book of precepts, one for each day."]]},
 "wow": [
  {"q": "What is a precept?", "a": "A short rule to live by. In Wonder, Mr. Browne gives his class a precept each month."},
  {"q": "What is a theme?", "a": "The big message a story shares. Wonder’s themes include kindness, courage and friendship."},
  {"q": "Is there a book of Mr. Browne’s precepts?", "a": "Yes. R.J. Palacio wrote 365 Days of Wonder: Mr. Browne’s Book of Precepts, with a quote for each day of the year."},
  {"q": "Does kindness make a difference?", "a": "Yes. Even small acts, like those 50 pink shirts, can change a day or a life."}]},
}
