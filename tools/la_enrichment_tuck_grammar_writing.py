"""True stories, wow facts and Did-you-know cards for Tuck Everlasting, Grammar and Story Writing. Merged by tools/add_la_enrichment.py."""

def B(when, title, text, where=None):
    d = {"when": when, "title": title, "text": text}
    if where: d["where"] = where
    return d

TUCK = {
"prologue-ch-1-3": {
 "true_story": {"title": "The wheel that Chicago built", "dek": "Natalie Babbitt starts her book with the top of a Ferris wheel. The real Ferris wheel is a great story too.",
  "beats": [
   B("1889", "A tower sets the bar", "Paris built the Eiffel Tower for a world’s fair. When Chicago planned a world’s fair for 1893, it needed something just as amazing.", "Paris, then Chicago"),
   B("1893", "An engineer’s big idea", "Engineer George Ferris designed a giant rotating wheel. It stood about 80 metres tall and had 36 cars, each able to carry up to 60 people, so about 2,160 riders at a time."),
   B("1893", "A wheel for a world’s fair", "The Ferris Wheel opened at the fair in 1893. Riders rose high above the fairgrounds, with a view over the whole city. Babbitt borrows that feeling: the top of a wheel is the highest point, and the only way to go from there is down."),
   B("1975", "A writer borrows the picture", "Babbitt, who also drew the pictures for her book, used the wheel as a way to show the year turning and time passing."),
  ],
  "whatif": {"title": "Think about it", "text": "Why would an author compare a hot, still week of summer to the top of a wheel?"},
  "sources": ["Wikipedia: Ferris Wheel (1893), checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["80 m", "how tall the first Ferris wheel was (264 feet)."], ["60", "people could ride in each car."], ["1975", "the year Tuck Everlasting was published."], ["Dog days", "the hottest part of summer, named for the Dog Star, Sirius."]]},
 "wow": [
  {"q": "Why are the hottest days called the dog days?", "a": "Ancient Greeks and Romans noticed that the bright star Sirius, the Dog Star, rose with the sun in late summer. They blamed it for the heat. We still say dog days of summer."},
  {"q": "What does a prologue do?", "a": "It is a short opening that sets the mood before the story begins."},
  {"q": "Who is Natalie Babbitt?", "a": "An American author and illustrator who wrote and drew Tuck Everlasting."},
  {"q": "What is imagery?", "a": "Words that help you see, hear, smell, taste and feel a place."}]},
"ch-4-8-the-tucks": {
 "true_story": {"title": "The fountain nobody found", "dek": "People have told stories about water that stops ageing for thousands of years. Is any of it real?",
  "beats": [
   B("Very long ago", "Magic water in old tales", "Stories from many parts of the world, including ancient Greece and Asia, tell of a spring or river that keeps people young."),
   B("1513", "Ponce de León lands in Florida", "Spanish explorer Juan Ponce de León sailed to Florida in 1513. Years after he died, writers claimed he had been hunting for a fountain of youth, but historians think this was made up.", "Florida, USA"),
   B("Today", "The Fountain of Youth park", "In St. Augustine, Florida there is a tourist park called the Fountain of Youth. It is a fun attraction, not magic."),
   B("The big idea", "Why do we keep wanting it?", "People have always wondered what it would be like to never grow old. Natalie Babbitt asks: would it really be a gift?"),
  ],
  "sources": ["Wikipedia: Juan Ponce de León, Methuselah, Ming (clam), Greenland shark, Turritopsis dohrnii, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["1513", "Ponce de León landed in Florida."], ["About 4,850", "years old: Methuselah, a bristlecone pine in California, one of the oldest living trees."], ["500+", "years: the age of Ming, an ocean quahog clam found in 2006."], ["272+", "years: the least a Greenland shark can live, say scientists. Some may live to 400 or more."]]},
 "wow": [
  {"q": "What is the oldest living thing?", "a": "Some trees are the oldest single living things we know. A bristlecone pine named Methuselah in California is about 4,850 years old."},
  {"q": "Which animals live the longest?", "a": "Greenland sharks and some clams are famous for living hundreds of years."},
  {"q": "Is there a jellyfish that can turn back into a baby?", "a": "Yes. A tiny jellyfish called Turritopsis dohrnii can return to an earlier life stage. Scientists call it the “immortal jellyfish”, though it can still be eaten or get sick."},
  {"q": "Why do the Tucks hide?", "a": "Because they never change while everyone around them does, and they know people would notice."}]},
"ch-9-11-the-tuck-house": {
 "true_story": {"title": "A small flower, a huge meaning", "dek": "Authors use small objects to say big things. Canada has a real example: the poppy.",
  "beats": [
   B("May 1915", "A poem after a funeral", "Canadian doctor John McCrae wrote “In Flanders Fields” on May 3, 1915, after the funeral of his friend Alexis Helmer, who died in the fighting at Ypres in Belgium. The poem describes red poppies growing among the graves.", "Belgium"),
   B("Why poppies?", "Flowers in torn-up ground", "Poppies bloom in earth that has been disturbed, so they grew in the fields where battles had taken place."),
   B("Since then", "A symbol of remembrance", "Every November, Canadians wear red poppies to remember soldiers who died. A small flower now stands for a huge idea."),
   B("In the book", "Small things, big meanings", "Natalie Babbitt does the same with a toad, a music box and a supper table. When an object appears again and again, ask: what does it stand for?"),
  ],
  "sources": ["Wikipedia: In Flanders Fields, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["1915", "the year John McCrae wrote “In Flanders Fields”."], ["Nov 11", "Remembrance Day in Canada."], ["1796", "year a Geneva clockmaker made the first music box with a metal comb."]]},
 "wow": [
  {"q": "What is a symbol?", "a": "An object, colour or animal that stands for something bigger, like a dove for peace or a poppy for remembrance."},
  {"q": "What is the difference between a simile and a metaphor?", "a": "A simile compares using “like” or “as”. A metaphor says one thing is another."},
  {"q": "Where did the modern music box come from?", "a": "In 1796 a clockmaker in Geneva, Switzerland, replaced a stack of tiny bells with a metal comb of tuned teeth. That is the design in music boxes today."},
  {"q": "Why describe a messy house in so much detail?", "a": "Details show character. A house can tell you who lives there before anyone speaks."}]},
"ch-12-16-the-wheel-and-the-bargain": {
 "true_story": {"title": "The water that never leaves", "dek": "The Earth has a wheel too. Water goes around and around and never stops.",
  "beats": [
   B("Always", "Water goes up", "The sun warms oceans, lakes and ponds. Water turns into a gas called water vapour and rises. This is evaporation."),
   B("Then", "Clouds form", "High in the sky it cools into tiny drops, making clouds. This is condensation."),
   B("Then", "Rain and snow fall", "Drops get heavy and fall as rain, snow or hail. This is precipitation. Rivers carry it back to the sea."),
   B("The wow", "Old water", "There is about the same amount of water on Earth now as there always was. The water you drink has been around the cycle for billions of years, probably through dinosaurs too."),
  ],
  "whatif": {"title": "Think about it", "text": "A pond seems the same each day but its water is always changing. How is that like the wheel Babbitt describes?"},
  "sources": ["Wikipedia: Water cycle, Fresh water, Water distribution on Earth, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["3", "main steps: evaporation, condensation, precipitation."], ["Billions", "of years the same water has been recycling."], ["97%", "of Earth’s water is salty ocean water."], ["2.5%", "of Earth’s water is fresh. Most of that is frozen or underground."]]},
 "wow": [
  {"q": "Is the water I drink really millions of years old?", "a": "The water molecules are. Earth recycles its water, so the water in your glass has been in oceans, clouds and rivers many times."},
  {"q": "What is a bargain?", "a": "A deal where each side gives something. A fair bargain is good for both. A trick bargain only helps one side."},
  {"q": "What is foreshadowing?", "a": "Clues an author plants early that hint at what will happen later."},
  {"q": "What does a pond teach about change?", "a": "Even if it looks still, water flows in and out, plants grow and animals come and go. Change can be slow and hidden."}]},
"ch-17-21-would-you-drink": {
 "true_story": {"title": "How long can a person live?", "dek": "Scientists have tried to find the limit. Here is what they know.",
  "beats": [
   B("1997", "The record holder", "Jeanne Calment of France lived to 122 years and 164 days, the longest confirmed human life.", "France"),
   B("1961", "Cells can only divide so many times", "Scientist Leonard Hayflick found that normal human cells divide about 40 to 60 times and then stop. This is called the Hayflick limit."),
   B("Today", "Why people live longer", "People in Canada now live to over 80 on average, thanks to clean water, vaccines and medicine. That is a gift. But no one yet knows how to stop ageing."),
   B("The big question", "A dilemma", "A dilemma is a hard choice. Babbitt asks you to think about a choice between living forever and living a normal life. There is no easy answer, and that is the point."),
  ],
  "whatif": {"title": "Your turn", "text": "List one good thing and one bad thing about never growing old. Which one weighs more for you?"},
  "sources": ["Wikipedia: Jeanne Calment and Hayflick limit, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["122", "years old: Jeanne Calment, the oldest person ever confirmed."], ["40–60", "times normal human cells can divide: the Hayflick limit."], ["80+", "average life span in Canada."], ["1", "big question: would you drink?"]]},
 "wow": [
  {"q": "What does dilemma mean?", "a": "A hard choice where both options have a cost."},
  {"q": "Why can’t we just live forever?", "a": "Our bodies wear out. Scientists are still studying why, and no one has found a way to stop ageing."},
  {"q": "What is a villain’s motive?", "a": "The reason a villain wants something. Knowing it helps readers predict what he will do."},
  {"q": "How do authors build suspense?", "a": "By slowing down, adding danger and making readers wait for the answer."}]},
"ch-22-25-epilogue-the-plan": {
 "true_story": {"title": "A box for the year 8113", "dek": "The epilogue jumps decades ahead. Some real people have made a message for the far future.",
  "beats": [
   B("May 25, 1940", "A vault is sealed", "At Oglethorpe University near Atlanta, Georgia, a room-sized vault called the Crypt of Civilization was closed in a ceremony. It holds books, recordings and objects that show how people lived.", "Atlanta, USA"),
   B("The plan", "Open it in 8113", "It is meant to be opened in the year 8113, about 6,000 years after it was closed."),
   B("Time capsules", "Messages to the future", "People all over the world bury time capsules. Some are opened after 25 or 100 years."),
   B("In the book", "The jump forward", "An epilogue is a short last chapter that jumps ahead in time. It shows how the choices in the story turned out, long after the plot is over."),
  ],
  "sources": ["Wikipedia: Crypt of Civilization, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["8113", "the year the Crypt of Civilization is to be opened."], ["1940", "the year it was sealed."], ["~6,000", "years of waiting."], ["1", "epilogue per story, if the author wants one."]]},
 "wow": [
  {"q": "What is an epilogue?", "a": "A short ending that jumps forward in time to show what happened after the main story."},
  {"q": "What is the climax?", "a": "The highest point of tension, where the biggest event happens."},
  {"q": "What is the resolution?", "a": "The part where the main problem is settled."},
  {"q": "What would you put in a time capsule?", "a": "Pick three items that show life today and explain why."}]},
"themes-and-final-project": {
 "true_story": {"title": "A book that kept coming back", "dek": "Tuck Everlasting was written in 1975. Almost 50 years later people are still telling it.",
  "beats": [
   B("1975", "The book appears", "Natalie Babbitt wrote and illustrated Tuck Everlasting. Readers loved how it made them think about big questions."),
   B("1981 and 2002", "Two movies", "It was made into a movie in 1981 and again in 2002, the second one a Disney film."),
   B("2016", "A musical", "In 2016 it came to Broadway as a musical, so now audiences could sing about the wheel of life."),
   B("2016", "A life well lived", "Natalie Babbitt passed away in 2016. Her story about time, choices and living fully is still read in classrooms."),
  ],
  "sources": ["Wikipedia: Natalie Babbitt, Tuck Everlasting (musical), checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["1975", "published."], ["2", "movies made from the book."], ["2016", "Broadway musical."], ["1", "theme you can prove: pick one and find evidence."]]},
 "wow": [
  {"q": "What is a theme?", "a": "A message about life that a story shares, like “Life is worth living because it ends”. It is not the same as the topic."},
  {"q": "How do I prove a theme?", "a": "State it, then find at least two pieces of evidence in the story and explain how each one proves it."},
  {"q": "What is a letter in role?", "a": "A letter you write as if you were a character. It is a way to show you understand how they think."},
  {"q": "Why do we read old books?", "a": "Because people long ago faced questions we still ask today."}]},
}

GRAMMAR = {
"parts-of-speech": {
 "true_story": {"title": "The grammar book that is 2,000 years old", "dek": "People were sorting words into jobs long before there were classrooms.",
  "beats": [
   B("Over 2,000 years ago", "Panini in India", "A scholar named Panini wrote down the rules of Sanskrit in about 4,000 short rules. It is one of the oldest grammars in the world.", "India"),
   B("About 100 BCE", "A Greek grammar", "A Greek grammar credited to Dionysius Thrax sorts words into eight classes, a list very much like our parts of speech. Scholars still debate which parts he wrote himself."),
   B("Over time", "Latin and English", "The Romans, and later English teachers, kept the idea of sorting words by job. Our list changed a little, but there are still eight."),
   B("Today", "Why it still matters", "Knowing the jobs words do helps you write clearly and learn other languages."),
  ],
  "sources": ["Wikipedia: Pāṇini, Dionysius Thrax, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["8", "parts of speech in English."], ["4,000", "short rules in Panini’s Sanskrit grammar, one of the oldest grammars known."], ["2,000+", "years since people first sorted words into classes like nouns and verbs."]]},
 "wow": [
  {"q": "Can a word be two parts of speech?", "a": "Yes. “Run” can be a verb (I run) or a noun (a long run). Check the job in the sentence."},
  {"q": "Which part of speech is the most common?", "a": "Nouns are the biggest group, but small words like “the” and “of” are used most often."},
  {"q": "Are new words still being added?", "a": "Yes. Every year dictionaries add words like “emoji” and “selfie”."},
  {"q": "Why call them parts of speech?", "a": "Because each word is a part of the machine that makes a sentence work."}]},
"sentences": {
 "true_story": {"title": "The sentences that cost money", "dek": "When telegrams were sent in the 1800s, every word cost money, so people wrote very short.",
  "beats": [
   B("May 24, 1844", "The first message", "Samuel Morse sent a message by telegraph from Washington to Baltimore: “What hath God wrought.”", "USA"),
   B("After that", "Pay by the word", "Telegram companies charged by the word, so people left out small words. They wrote in fragments."),
   B("The word STOP", "A full stop that costs", "Punctuation was hard to send, so writers spelled out the word STOP to end a sentence."),
   B("Today", "Why we still care", "A fragment can be a fun choice when you mean it. But in most schoolwork we need full sentences with a subject and a predicate."),
  ],
  "sources": ["Wikipedia: Samuel Morse, Telegraphy, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["1844", "the first long-distance telegraph message."], ["Buffalo ×8", "one word repeated eight times makes a grammatically correct sentence."], ["1", "word is enough: “Go.” is a full sentence."], ["2", "parts every sentence needs: subject and predicate."]]},
 "wow": [
  {"q": "Is “Go.” a sentence?", "a": "Yes. The subject “you” is understood."},
  {"q": "What is a run-on?", "a": "Two or more complete thoughts jammed together without correct punctuation."},
  {"q": "Can a sentence be grammatical but silly?", "a": "Yes. “Colourless green ideas sleep furiously” follows the rules but makes no sense. A famous linguist invented it."},
  {"q": "Is “Buffalo buffalo Buffalo buffalo buffalo buffalo Buffalo buffalo” a real sentence?", "a": "Yes. It is grammatically correct. It uses buffalo as a city name, an animal and a verb."}]},
"verbs": {
 "true_story": {"title": "The verb that is made from four old verbs", "dek": "Why do we say “am”, “is”, “are”, “was” and “be”? Because they were once different words.",
  "beats": [
   B("Old English", "Several verbs for being", "Long ago, people used different verbs for being. Over time they merged into one list."),
   B("The mix", "Am, are, was, be", "“Am”, “are”, “was” and “be” come from different roots. That is why they look so unlike each other."),
   B("Same with go", "Went was once a different verb", "The past tense of “go” is “went”, which comes from the old verb “wend” (as in “wend your way”)."),
   B("What to do", "Learn the usual troublemakers", "The most-used verbs are often irregular. Learn them one by one and they stop tripping you up."),
  ],
  "sources": ["Wikipedia: Go (verb), checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["3", "main tenses: past, present, future."], ["5", "forms of “be” you use every day: am, is, are, was, were."], ["Around 200", "irregular verbs exist in English, and many of the most-used verbs are among them."], ["1", "past form of “go”: went."]]},
 "wow": [
  {"q": "What is an irregular verb?", "a": "A verb that does not add -ed in the past tense, like swim to swam."},
  {"q": "What is subject-verb agreement?", "a": "When the verb matches its subject: “The dog barks. The dogs bark.”"},
  {"q": "Is “ain’t” a verb?", "a": "It is a contraction used in speech. Schools ask for standard English in writing."},
  {"q": "Why is English so irregular?", "a": "It has borrowed from many languages, including Old English, French and Latin."}]},
"punctuation": {
 "true_story": {"title": "The comma that cost millions", "dek": "In 2017 a missing comma was at the heart of a court case in the United States.",
  "beats": [
   B("The case", "Dairy drivers want overtime", "Delivery drivers for a dairy company in Maine said they should be paid for extra hours. A law listed things that did not count, but there was no comma before the last item."),
   B("2017", "The court looked at the comma", "A US appeals court said the missing comma made the law unclear. The drivers won."),
   B("The settlement", "$5 million", "The company agreed to pay the drivers $5 million to settle the case."),
   B("Even older", "The semicolon", "In 1496, a Venetian printer named Aldus Manutius printed a book that contains one of the earliest known semicolons. He also helped standardize the comma."),
  ],
  "sources": ["Wikipedia: Serial comma, Semicolon, Aldus Manutius, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["$5 million", "the settlement in the comma case."], ["1496", "year of one of the earliest semicolons in print."], ["3", "main jobs of an apostrophe: contractions, possession and special plurals."], ["1", "comma can change meaning: “Let’s eat, Grandma!”"]]},
 "wow": [
  {"q": "What is an Oxford comma?", "a": "The comma before “and” in a list: apples, oranges, and pears."},
  {"q": "Why do we use quotation marks?", "a": "To show the exact words someone said or wrote."},
  {"q": "Who invented the question mark?", "a": "No one knows for sure. It may come from a Latin word for question, quaestio, written small."},
  {"q": "Does punctuation change meaning?", "a": "Yes. “A woman without her man is nothing” can be punctuated two ways with opposite meanings."}]},
"confused-words": {
 "true_story": {"title": "Flour and flower are twins", "dek": "Some look-alike words did not start out as different words at all.",
  "beats": [
   B("Long ago", "One word with two jobs", "Flour and flower were once the same word, from French. “Flour” was the “flower”, or best part, of the wheat."),
   B("Later", "They split", "People started spelling the two meanings differently so readers could tell them apart."),
   B("Why so many?", "English borrowed", "English borrowed words from many languages, so different words ended up sounding alike."),
   B("What to do", "Use a memory trick", "To remember there, think “here” and “there” both show a place. “Their” belongs to people, like “heir”."),
  ],
  "sources": ["Wikipedia: Flour (etymology), checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["2", "words from one: flour and flower."], ["3", "twin words: their, there, they’re."], ["Hundreds", "of homophone pairs in English."], ["1", "trick: make a memory trick for each pair."]]},
 "wow": [
  {"q": "What is a homophone?", "a": "Words that sound the same but have different spellings and meanings."},
  {"q": "What is the difference between its and it’s?", "a": "“It’s” means it is or it has. “Its” shows belonging."},
  {"q": "What is the difference between affect and effect?", "a": "Affect is usually a verb (to change). Effect is usually a noun (the result)."},
  {"q": "Why does spell check not catch these?", "a": "Because both words are real. Only you can check the meaning."}]},
"spelling": {
 "true_story": {"title": "Why “knight” has a silent k", "dek": "Spelling looks odd today because it was set in stone before pronunciation changed.",
  "beats": [
   B("Long ago", "Say every letter", "In Old and Middle English people pronounced the k in knight and knee, and the gh in night sounded like a rough breath."),
   B("1476", "The printing press arrives", "William Caxton brought the printing press to England. Printing helped fix spellings in place."),
   B("1400s–1600s", "Speech kept changing", "Over the next 200 years, vowel sounds shifted a lot. Spelling did not change. That is why we have silent letters."),
   B("Canada", "A mix of two traditions", "Canadians spell colour and centre like the British, but realize like the Americans. We have our own mix."),
  ],
  "sources": ["Wikipedia: William Caxton, Great Vowel Shift, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["1476", "year Caxton set up the first printing press in England."], ["Silent", "k in knight was once spoken."], ["colour", "Canadian spelling keeps the u."], ["centre", "and -re words: another Canadian choice."]]},
 "wow": [
  {"q": "Why does English have so many silent letters?", "a": "Many used to be pronounced, but speech changed while spelling stayed the same."},
  {"q": "What is a prefix?", "a": "A word part at the start, like un- in unhappy, that changes the meaning."},
  {"q": "What is a suffix?", "a": "A word part at the end, like -ful in helpful."},
  {"q": "Who decided how to spell colour in Canada?", "a": "No one single person. Canadians mix British and American spellings, which is why dictionaries list both."}]},
}

WRITING = {
"story-mountain": {
 "true_story": {"title": "The oldest writing advice in the world", "dek": "People have been drawing story shapes for more than 2,000 years.",
  "beats": [
   B("About 335 BCE", "Aristotle says: beginning, middle, end", "The Greek thinker Aristotle wrote that a good story has a beginning, a middle and an end, joined together so that one thing leads to the next.", "Greece"),
   B("1863", "Freytag’s pyramid", "A German writer named Gustav Freytag drew a shape for a play: build up, a high point, then a fall. Teachers now call it the story mountain."),
   B("Fairy tales", "The rule of three", "The Three Little Pigs and Goldilocks work because things happen in threes: try, try again, then the big change."),
   B("Your turn", "Climb it yourself", "Plan your story on the mountain before you write. You will know where it is going."),
  ],
  "sources": ["Wikipedia: Poetics (Aristotle), Gustav Freytag, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["2,300+", "years since Aristotle talked about story shape."], ["1863", "year of Freytag’s pyramid."], ["5", "parts of the story mountain."], ["3", "tries in many fairy tales."]]},
 "wow": [
  {"q": "What is the climax?", "a": "The high point of the story where the biggest problem is faced."},
  {"q": "What is rising action?", "a": "The events that build the problem and make it harder."},
  {"q": "Do all stories follow the mountain?", "a": "Most do in some way. Some skip or bend it on purpose."},
  {"q": "What is the setting?", "a": "Where and when the story happens."}]},
"pixar-story-spine": {
 "true_story": {"title": "From improv class to Toy Story", "dek": "Six sentence starters travelled from a drama class to movie studios.",
  "beats": [
   B("Later", "An improv teacher’s tool", "Kenn Adams, an improv teacher, wrote down the Story Spine: Once upon a time, Every day, Until one day, Because of that, Because of that, Until finally.", "USA"),
   B("1995", "Toy Story", "Pixar released Toy Story, the first full-length movie made completely with computer animation."),
   B("Online", "Pixar story tips", "Pixar story artist Emma Coats shared 22 storytelling tips she learned at the studio. They spread online and many teachers now use them."),
   B("Today", "Use it yourself", "Fill in the six lines and you will have a whole story in minutes."),
  ],
  "sources": ["Wikipedia: Toy Story, checked Dec 2026; Story Spine by Kenn Adams and Emma Coats’ tips (author sites)"]},
 "wow_facts": {"title": "Wait, really?", "items": [["6", "sentence starters in the Story Spine."], ["1995", "Toy Story, the first fully computer-animated film."], ["22", "tips from a Pixar story artist."], ["1", "simple spine can hold any story."]]},
 "wow": [
  {"q": "Who invented the Story Spine?", "a": "Kenn Adams, an improvisation teacher, in the 1990s."},
  {"q": "Why do stories have trouble in them?", "a": "Without trouble there is nothing to solve. Readers keep reading to find out what happens."},
  {"q": "Do movies need a script?", "a": "Yes, and a storyboard too, which is a comic strip version of the film."},
  {"q": "Can a short story use the spine?", "a": "Yes. Even a four-sentence story can have all six parts."}]},
"characters": {
 "true_story": {"title": "The real bear behind Winnie-the-Pooh", "dek": "One of the world’s most loved characters began as a real bear cub in Canada.",
  "beats": [
   B("Aug 24, 1914", "A soldier buys a cub", "Lieutenant Harry Colebourn, a vet from Winnipeg, was travelling by train to join the army. At a train stop in White River, Ontario, he bought a young black bear cub for $20.", "White River, Ontario"),
   B("1914", "Named after home", "He named her Winnipeg, “Winnie” for short, after his hometown. She became a unit pet and travelled with the army to England."),
   B("Dec 1914", "A home at the zoo", "Before Colebourn went to France, he left Winnie at the London Zoo. She was gentle and visitors loved her. From 1924, a boy named Christopher Robin Milne visited her often."),
   B("1926", "A character is born", "Christopher’s father, A. A. Milne, wrote Winnie-the-Pooh. Christopher had renamed his teddy bear “Winnie the Pooh”: Winnie from the bear, Pooh from a swan he liked to feed. A real bear and a real boy became a character."),
  ],
  "whatif": {"title": "Your turn", "text": "Which real animal or person could inspire your character? What would you keep? What would you change?"},
  "sources": ["Wikipedia: Winnipeg (bear), Assiniboine Park Zoo, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["$20", "what Colebourn paid for the cub."], ["1926", "year Winnie-the-Pooh was first published."], ["Winnipeg", "the city that gave Winnie her name."], ["Swan", "the bird that gave Pooh his name."]]},
 "wow": [
  {"q": "Is there a statue of Winnie in Canada?", "a": "Yes. A statue honouring Winnipeg the Bear was unveiled at the Assiniboine Park Zoo in Winnipeg in 1992."},
  {"q": "What is a character trait?", "a": "A word that describes who a character is, like brave or shy."},
  {"q": "What is show, don’t tell?", "a": "Show a feeling with actions instead of just naming it."},
  {"q": "What makes a character feel real?", "a": "They want something, they have flaws and they make choices."}]},
"great-leads": {
 "true_story": {"title": "The eight-year-old who wanted chapter two", "dek": "A great beginning can change a writer’s life. It changed J.K. Rowling’s.",
  "beats": [
   B("1990s", "Many publishers say no", "J.K. Rowling’s first Harry Potter book was turned down by twelve publishers.", "England"),
   B("Bloomsbury", "A kid reads it", "Bloomsbury’s chief executive gave the first chapter to his eight-year-old daughter to read."),
   B("Her verdict", "Much better than the rest", "She said it was so much better than anything else, and she wanted more. Bloomsbury accepted the book."),
   B("1997", "The book is published", "Bloomsbury said yes and Harry Potter and the Philosopher’s Stone came out in 1997. A strong beginning grabbed the first reader."),
  ],
  "whatif": {"title": "Your turn", "text": "Write three different first sentences for your story. Read them to a friend. Which one makes them ask a question?"},
  "sources": ["Wikipedia: Harry Potter and the Philosopher’s Stone and Harry Potter, checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["12", "publishers said no."], ["8", "age of the girl who said it was better than anything else."], ["1997", "year the book came out."], ["1", "sentence can hook a reader."]]},
 "wow": [
  {"q": "What is a lead?", "a": "The first sentence or two of a piece of writing that grabs the reader."},
  {"q": "Which first line is famous?", "a": "“Where’s Papa going with that ax?” said Fern. It starts Charlotte’s Web."},
  {"q": "Can I change my lead later?", "a": "Yes. Many writers write the lead last."},
  {"q": "What are some kinds of leads?", "a": "Action, dialogue, a question, a strange fact, a sound and a thought."}]},
"revise-and-edit": {
 "true_story": {"title": "Roald Dahl’s missing kids", "dek": "Even famous writers rewrite. Dahl’s chocolate factory looked very different at first.",
  "beats": [
   B("Early drafts", "Nine golden tickets", "In Dahl’s first unpublished drafts of Charlie and the Chocolate Factory, nine children won golden tickets, not five, and the factory had more rooms to test them.", "England"),
   B("The cuts", "Combine and rename", "Dahl cut and combined children. Miranda Grope and Augustus Pottle became Augustus Gloop. Elvira Entwhistle was renamed Veruca Salt. Miranda Mary Piker had a chapter of her own that was cut."),
   B("Why cut?", "To make it stronger", "Cutting parts that do not help the story makes the good parts shine."),
   B("The lesson", "Rewriting is writing", "Even famous authors change their minds. Cut what does not help the story, then revise, then edit."),
  ],
  "sources": ["Wikipedia: Charlie and the Chocolate Factory (Unused chapters), checked Dec 2026"]},
 "wow_facts": {"title": "Wait, really?", "items": [["5", "steps in the writing process: plan, draft, revise, edit, publish."], ["2", "steps: revise first, edit second."], ["COPS", "a checklist: Capitals, Organization, Punctuation, Spelling."], ["1", "friend reading aloud can find mistakes you missed."]]},
 "wow": [
  {"q": "What is the difference between revising and editing?", "a": "Revising improves ideas and order. Editing fixes spelling and punctuation."},
  {"q": "Why read aloud?", "a": "Your ear hears awkward spots your eye misses."},
  {"q": "What is a rubric?", "a": "A chart that shows what a great piece of writing needs."},
  {"q": "Do real authors have editors?", "a": "Yes. Almost every published book has an editor who suggests changes."}]},
}
