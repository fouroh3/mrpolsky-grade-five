"""New 'Meet the story behind it' lessons for Language Arts units (storybook + facts). Merged by tools/add_la_meet_pages.py. Facts checked against Wikipedia, Dec 2026."""
A = 'assets/units/la/story/'
def P(img, alt, title, text): return {"img": A + img + ".svg", "alt": alt, "title": title, "text": text}
def QC(q, ch, ans, ex, fb): return {"q": q, "choices": ch, "answer": ans, "explain": ex, "feedback": fb}

LESSONS = {}

LESSONS['hatchet'] = {
 "slug": "meet-gary-paulsen", "path": "la/hatchet/meet-gary-paulsen.html", "title": "Meet Gary Paulsen: the Man Who Raced Sled Dogs",
 "nav_title": "Meet Gary Paulsen", "seo_title": "Gary Paulsen: Author of Hatchet, Biography for Kids",
 "intro": "Hatchet feels real because its author spent years in the wild. Meet the writer behind Brian.",
 "description": "Who was Gary Paulsen? A story-first biography for Grade 5: his Iditarod sled dog race, his years sailing the Pacific and how his adventures shaped Hatchet.",
 "teaches": "Why an author's real experiences make fiction feel true; reading a biography and finding the big ideas", "builds": "How an author's life shapes a story",
 "card": A + "paulsen-4.svg", "learn_heading": "How a real life became a story",
 "story": {"kicker": "The author's story", "title": "From sled dogs to Brian", "label": "A true story in four pictures. The scenes are drawn to match what we know about his life.", "hero": 1, "panels": [
   P("paulsen-1", "A person standing by a lake at sunset with tall pine trees", "A boy who loved the outdoors", "Gary Paulsen was born in Minneapolis, Minnesota, in 1939. His father was a career Army officer. Gary grew up to be an outdoorsman, a hunter and trapper who loved woods and lakes."),
   P("paulsen-2", "A team of white sled dogs pulling a sled under the northern lights", "1,150 miles by dog sled", "In 1983 Paulsen entered the Iditarod, a sled dog race across Alaska that is about 1,150 miles long. He finished 41st out of 54 racers. Cold, storms and tired dogs taught him how small a person can feel in the wild."),
   P("paulsen-3", "A small sailboat on a calm ocean at sunset", "Ten years on the ocean", "He also spent more than ten years sailing the Pacific Ocean. All those days outdoors went into his books, because he never had to guess what cold, hunger and open water feel like."),
   P("paulsen-4", "A small plane flying over a forest and a lake", "Then came Brian", "In 1987 Paulsen published Hatchet, about a boy alone in the Canadian wilderness. It won a Newbery Honor in 1988. Paulsen wrote more than 200 books in all, and Brian came back in four more.")],
  "wonder": {"title": "What do you know so well?", "text": "Paulsen wrote about what he had really lived. What do you know really well that you could write about so it feels true?"},
  "source": "Gary Paulsen and Hatchet pages on Wikipedia, checked December 2026."},
 "learn": [
  {"title": "Authors write what they know", "body": "Many writers use real places, real feelings and real skills in their stories. That is why Brian's days by the lake feel true. Paulsen knew the cold, the bugs, the silence and the hunger from his own life."},
  {"title": "A biography is a true story about a person", "body": "A biography tells the story of someone's real life. When you read one, look for the big events, the turning points and how the person's choices shaped their work."},
  {"title": "Fiction and fact work together", "body": "Brian is made up. But the facts around him, such as how cold feels and why a fire matters, come from real life. Good writers research and live the details so readers believe them."}],
 "vocab": [["biography", "a true story of a person's life, written by someone else"], ["outdoorsman", "a person who spends a lot of time and skill in the outdoors"], ["Iditarod", "a long sled dog race across Alaska"], ["Newbery Honor", "an award for one of the best books for young readers of the year"]],
 "wow": [
  {"q": "How long is the Iditarod?", "a": "About 1,150 miles (1,850 km) across Alaska, over mountains, frozen rivers and forest."},
  {"q": "Did Paulsen win the Iditarod?", "a": "No. He finished 41st out of 54 racers in 1983. Finishing it at all was a big achievement."},
  {"q": "How many Brian books are there?", "a": "Five: Hatchet (1987), The River (1991), Brian's Winter (1996), Brian's Return (1999) and Brian's Hunt (2003)."},
  {"q": "How many Newbery Honors did Paulsen get?", "a": "Three: for Dogsong, Hatchet and The Winter Room."}],
 "quick_check": [
  QC("Why does Hatchet feel so real?", ["Paulsen had lived outdoors in the wild for years", "He copied it from another book", "He never went outside"], 0, "He used real knowledge of cold, hunger, dogs and water.", ["", "Hatchet is Paulsen's own story, written from what he knew.", "Quite the opposite: he spent years outdoors."]),
  QC("What is a biography?", ["A made-up adventure", "A true story about a person's life", "A poem about nature"], 1, "A biography tells the real story of someone's life.", ["It is not made up.", "", "It can be about anything in a person's life, but it is true."])],
 "challenge": {"title": "Go further: write what you know", "text": "Choose something you know very well, like a sport, a place or a skill. Write one paragraph where a character uses that knowledge to solve a problem.", "steps": ["List three things you know well.", "Pick one and list five real details, like sounds, smells and feelings.", "Write your paragraph using at least three details.", "Read it to a friend. Does it feel real?"]},
 "connections": {"real_world": "Many Canadian authors use their own lives and places in their stories. Visit the library and look for a biography of an author you like.", "think": "Which real experience of yours could become part of a story?"},
 "grownups": "This bonus page is about the author. Ask your child to tell you one fact from the story and why they think it helped Paulsen write Hatchet.",
 "activities": [{"type": "explanation", "provider": "Mr. Polsky", "title": "Go back to the novel study", "url": "la/hatchet/index.html", "desc": "Return to the Hatchet lessons and chapter questions."}],
}

LESSONS['wonder'] = {
 "slug": "meet-rj-palacio", "path": "la/wonder/meet-rj-palacio.html", "title": "Meet R.J. Palacio: How Wonder Began",
 "nav_title": "Meet R.J. Palacio", "seo_title": "R.J. Palacio: Author of Wonder, How the Book Began",
 "intro": "A few seconds at an ice cream shop and a song on the radio turned into one of the best-loved books of its time.",
 "description": "How did R.J. Palacio write Wonder? A story-first lesson for Grade 5 about the ice cream shop, the song, Treacher Collins syndrome and the movie.",
 "teaches": "How a real moment can start a story; understanding facial differences with respect", "builds": "How authors find story ideas in real life",
 "card": A + "palacio-1.svg", "learn_heading": "From one moment to one book",
 "story": {"kicker": "The author's story", "title": "The ice cream shop and the song", "label": "A true story in four pictures.", "hero": 0, "panels": [
   P("palacio-1", "An ice cream shop with three ice cream cones and customers outside", "A moment she wished she had handled differently", "R.J. Palacio was at an ice cream shop with her sons. A girl with a facial difference was nearby. Palacio's young son reacted with distress, and she hurried him away. She has said she wished she had handled it better."),
   P("palacio-2", "A blue car driving at night with music notes floating from the radio", "A song on the radio", "While driving that same day, she heard the song “Wonder” by Natalie Merchant. The song and her thoughts about that moment stayed with her. They became the heart of her story."),
   P("palacio-3", "A desk with an astronaut helmet and a lunch box", "A boy in an astronaut helmet", "In the book, August “Auggie” Pullman has a facial difference called Treacher Collins syndrome. It affects about 1 in 50,000 people. Wonder was published on February 14, 2012."),
   P("palacio-4", "A school hallway lined with lockers and students", "A book that travelled", "Wonder has been translated into 29 languages. In 2017 it became a movie directed by Stephen Chbosky, with Canadian actor Jacob Tremblay as Auggie. Its message: choose kind.")],
  "wonder": {"title": "A moment you remember", "text": "Think of a time you wish you had acted differently. What would you do now? Could that become a story?"},
  "source": "Wonder (Palacio novel), Wonder (film), Treacher Collins syndrome and Jacob Tremblay on Wikipedia, checked December 2026."},
 "learn": [
  {"title": "Ideas come from real life", "body": "Writers do not wait for a big idea to arrive. They notice moments that stick with them, sometimes ones they feel sorry about, and ask: what if I wrote about this?"},
  {"title": "Treacher Collins syndrome", "body": "Treacher Collins syndrome affects how the bones of the face grow before birth. It is named after Edward Treacher Collins, an English eye surgeon who described it in 1900. Most people with it are just like everyone else inside. They often face staring and unkind words, which is what Wonder is about."},
  {"title": "Stories can change how we act", "body": "Many readers say Wonder changed how they treat other people. That is the power of a story: it lets you live inside someone else's feelings for a while."}],
 "vocab": [["facial difference", "a face that looks different from most because of how it formed"], ["empathy", "understanding how someone else feels"], ["inspiration", "something that gives you an idea or makes you want to create"], ["narrator", "the voice that tells a story"]],
 "wow": [
  {"q": "When was Wonder published?", "a": "On February 14, 2012."},
  {"q": "Who was the Wonder movie director?", "a": "Stephen Chbosky. The film came out in the United States on November 17, 2017."},
  {"q": "Is Jacob Tremblay Canadian?", "a": "Yes. He was born in Vancouver, British Columbia, in 2006, and played Auggie."},
  {"q": "Are there other Wonder books?", "a": "Yes: Auggie & Me, 365 Days of Wonder: Mr. Browne's Book of Precepts, We're All Wonders and White Bird."}],
 "quick_check": [
  QC("Where did Palacio get the idea for Wonder?", ["From a moment at an ice cream shop and a song", "From a movie", "From a dream about astronauts"], 0, "A real moment and Natalie Merchant's song “Wonder” inspired her.", ["", "The movie came after the book.", "Auggie loves space, but the idea came from a real moment."]),
  QC("How should we treat people who look different?", ["Stare and whisper", "With the same kindness and respect as anyone", "Avoid them"], 1, "Everyone deserves kindness and respect, and a real conversation like any other.", ["Staring hurts. Try saying hello.", "", "Avoiding someone can hurt too. A friendly hello is better."])],
 "challenge": {"title": "Go further: a kind plan", "text": "Make a plan for how you could welcome a new student to your class.", "steps": ["List three things that would make you feel welcome.", "Choose one thing you can do tomorrow.", "Write what you would say.", "Do it, then write one sentence about how it went."]},
 "connections": {"real_world": "Many schools in Canada hold events like Pink Shirt Day to celebrate kindness and stand up to bullying.", "think": "What is one small thing you can do this week to make someone feel included?"},
 "grownups": "This bonus page is about the author and about facial differences. Talk about respect and curiosity. If your child has questions about someone who looks different, kindly answering them helps.",
 "activities": [{"type": "explanation", "provider": "Mr. Polsky", "title": "Go back to the novel study", "url": "la/wonder/index.html", "desc": "Return to the Wonder lessons and chapter questions."}],
}

LESSONS['tuck-everlasting'] = {
 "slug": "meet-natalie-babbitt", "path": "la/tuck-everlasting/meet-natalie-babbitt.html", "title": "Meet Natalie Babbitt: Writer and Illustrator",
 "nav_title": "Meet Natalie Babbitt", "seo_title": "Natalie Babbitt: Author of Tuck Everlasting, Biography for Kids",
 "intro": "A giant wheel, a wood and a question about time: the story behind Tuck Everlasting.",
 "description": "Meet Natalie Babbitt, author and illustrator of Tuck Everlasting. A story-first lesson for Grade 5 about the Ferris wheel, the book, the movies and the musical.",
 "teaches": "Who Natalie Babbitt was and how the Ferris wheel and nature shaped Tuck Everlasting", "builds": "How an author uses real images to carry a big idea",
 "card": A + "babbitt-1.svg", "learn_heading": "The wheel, the wood and the writer",
 "story": {"kicker": "The author's story", "title": "The wheel that kept turning", "label": "A true story in four pictures.", "hero": 0, "panels": [
   P("babbitt-1", "A giant Ferris wheel lit up at dusk with a crowd below", "A wheel for a world's fair", "In 1893 a world's fair in Chicago showed off the very first Ferris Wheel. It was about 80 metres tall and had 36 cars. Each car could carry up to 60 people, so the wheel could carry 2,160 riders at once."),
   P("babbitt-2", "A large tree beside a small spring, with two people in the distance", "A wood, a spring and an artist", "Natalie Babbitt was born in Dayton, Ohio, in 1932. She wrote and drew the pictures for children's books. Her 1975 novel Tuck Everlasting is about a wood, a spring and a question about time."),
   P("babbitt-3", "A small boat on a calm pond with ripples and a few birds", "A pond that is never the same", "A pond looks the same each day, but water is always moving in and out and changing. Babbitt uses pictures like this to talk about time. Look for the pond in the chapters 12 to 16 lesson."),
   P("babbitt-4", "A glowing Ferris wheel under the moon", "A story that kept turning", "Tuck Everlasting was made into a movie in 1981, again in 2002, and into a Broadway musical in 2016. Natalie Babbitt passed away in 2016. Her book is still read in classrooms.")],
  "wonder": {"title": "Pick a picture", "text": "Babbitt used a wheel and a pond to talk about big ideas. What everyday picture could you use to explain time, or growing up?"},
  "source": "Natalie Babbitt, Ferris Wheel (1893), Tuck Everlasting (musical) on Wikipedia, checked December 2026."},
 "learn": [
  {"title": "Authors borrow pictures from life", "body": "A Ferris wheel goes up, pauses and comes down, then goes again. Babbitt borrows that picture to help readers feel how time moves. When an author uses an object to stand for a big idea, it is called a symbol."},
  {"title": "Illustrators and authors", "body": "Babbitt wrote the words and drew the pictures. Many authors work with illustrators, but some, like Babbitt, do both. Her drawings help set the mood."},
  {"title": "One story, many versions", "body": "A good story can be told again in new ways: a book, a movie and a musical. Each version changes some things. Which would you like to compare?"}],
 "vocab": [["symbol", "an object that stands for a bigger idea"], ["illustrator", "a person who draws the pictures for a book"], ["adaptation", "a story retold in a new form, such as a movie"], ["musical", "a play where the characters sing"]],
 "wow": [
  {"q": "How tall was the first Ferris Wheel?", "a": "About 80.4 metres (264 feet), taller than a 25-storey building."},
  {"q": "Why was it called a Ferris wheel?", "a": "It was designed by an engineer named George Washington Gale Ferris Jr."},
  {"q": "When did Natalie Babbitt live?", "a": "From 1932 to 2016."},
  {"q": "Where was the Tuck Everlasting musical performed?", "a": "It opened at the Alliance Theatre in Atlanta in 2015, then on Broadway in New York in 2016."}],
 "quick_check": [
  QC("What does a symbol do in a story?", ["Stands for a bigger idea", "Tells the date", "Names the author"], 0, "A symbol is an object that stands for something bigger.", ["", "A symbol is not about dates.", "A symbol is inside the story, not a name."]),
  QC("Who drew the pictures for Tuck Everlasting?", ["A different artist", "Natalie Babbitt herself", "The movie team"], 1, "Babbitt both wrote and illustrated her books.", ["She did it herself.", "", "The movies came later."])],
 "challenge": {"title": "Go further: your own symbol", "text": "Choose an everyday object that could stand for time, change or growing up. Write four sentences about it.", "steps": ["List three objects, like a clock, a seed or a river.", "Pick one and say what big idea it shows.", "Write four sentences using that object as a symbol.", "Ask a friend what they think it stands for."]},
 "connections": {"real_world": "Symbols are everywhere: a red poppy for remembrance, a maple leaf for Canada, a dove for peace.", "think": "What symbols do you see at school or on your street?"},
 "grownups": "This bonus page is about the author. Ask your child to explain what a symbol is and give an example from their day.",
 "activities": [{"type": "explanation", "provider": "Mr. Polsky", "title": "Go back to the novel study", "url": "la/tuck-everlasting/index.html", "desc": "Return to the Tuck Everlasting lessons and chapter questions."}],
}

LESSONS['story-writing'] = {
 "slug": "real-winnie-the-bear", "path": "la/story-writing/real-winnie-the-bear.html", "title": "The Real Bear Behind Winnie-the-Pooh",
 "nav_title": "The real Winnie", "seo_title": "The Real Winnie-the-Pooh: A True Canadian Story from Winnipeg",
 "intro": "One of the world's favourite characters began as a bear cub bought at a train stop in Ontario for $20.",
 "description": "The true story of Winnipeg the bear and how she inspired Winnie-the-Pooh. A story-first lesson for Grade 5 about where characters come from.",
 "teaches": "How real animals and people inspire fictional characters; building a character from a real source", "builds": "Where character ideas come from",
 "card": A + "winnie-1.svg", "learn_heading": "How a real bear became a character",
 "story": {"kicker": "A true story", "title": "A bear, a soldier and a boy", "label": "A true Canadian story in four pictures.", "hero": 0, "panels": [
   P("winnie-1", "A train at a small station with a soldier and a black bear cub on the platform", "A cub at a train stop", "On August 24, 1914, a Winnipeg vet named Lieutenant Harry Colebourn was on a train heading to join the army in World War I. At a stop in White River, Ontario, he bought a young black bear cub for $20."),
   P("winnie-2", "A ship at sea with a soldier and a bear on board", "A bear named after home", "He named her Winnipeg, Winnie for short, after his hometown. She became a pet of the soldiers and travelled with the army across the Atlantic Ocean to England."),
   P("winnie-3", "A bear behind a fence and a boy with a teddy bear", "A new home at the zoo", "Before Colebourn went to fight in France, he left Winnie at the London Zoo in December 1914. She was gentle and everyone loved her. From 1924, a boy named Christopher Robin Milne visited her often."),
   P("winnie-4", "A teddy bear in a green meadow beside a honey pot", "A character is born", "Christopher renamed his teddy bear “Winnie the Pooh”: Winnie from the bear he loved, Pooh from a swan he liked to feed. His father, A. A. Milne, wrote stories about the bear. In 1992 a statue of Winnipeg was unveiled at the Assiniboine Park Zoo in Winnipeg.")],
  "wonder": {"title": "Your turn", "text": "Which real animal or person could inspire your character? What would you keep? What would you change?"},
  "source": "Winnipeg (bear) and Assiniboine Park Zoo on Wikipedia, checked December 2026."},
 "learn": [
  {"title": "Characters can start in real life", "body": "Many great characters began as real animals or people. The writer notices what is special about them, like gentleness or silliness, and builds a character from those traits."},
  {"title": "Keep, change, add", "body": "When a real person or animal inspires a character, writers decide what to keep, what to change and what to add. Pooh is a teddy bear and a bear cub and a swan's name, all mixed together."},
  {"title": "Names carry stories", "body": "The name Winnie came from Winnipeg, a city in Manitoba. Names can carry a place, a memory and a feeling. Think carefully when you name your own characters."}],
 "vocab": [["inspire", "to give someone an idea or the wish to create"], ["mascot", "an animal or person that brings a group good luck"], ["trait", "a quality that describes a character, like kind or brave"], ["lieutenant", "an officer in the army"]],
 "wow": [
  {"q": "How much did the bear cub cost?", "a": "$20 in Canadian dollars in 1914."},
  {"q": "Where is the statue of Winnipeg the bear?", "a": "At the Assiniboine Park Zoo in Winnipeg, Manitoba. It was unveiled in 1992."},
  {"q": "Where did the name Pooh come from?", "a": "From a swan that Christopher Robin Milne liked to feed."},
  {"q": "What was the bear's real name?", "a": "Winnipeg, nicknamed Winnie."}],
 "quick_check": [
  QC("Where did Winnie-the-Pooh's first name come from?", ["The city of Winnipeg", "A river", "A book title"], 0, "Colebourn named his bear after his hometown, Winnipeg.", ["", "It was not a river.", "It came before the books."]),
  QC("What does a writer do when a real animal inspires a character?", ["Copy it exactly", "Keep, change and add things", "Make it a robot"], 1, "Writers decide what to keep, what to change and what to add.", ["They usually change something.", "", "Not unless the story needs one."])],
 "challenge": {"title": "Go further: a character from real life", "text": "Pick a real pet, animal or person you know. Turn them into a character for a story.", "steps": ["List three real traits.", "Decide one thing to keep, one to change and one to add.", "Name your character and say why.", "Write a short scene where the character solves a problem."]},
 "connections": {"real_world": "Many Canadian places have stories that inspired books. Search your own town for a story that could become a character.", "think": "What is the most interesting real animal you know?"},
 "grownups": "This bonus page tells the true story behind Winnie-the-Pooh. Ask your child which part of the story surprised them most.",
 "activities": [{"type": "explanation", "provider": "Mr. Polsky", "title": "Back to the writing lessons", "url": "la/story-writing/index.html", "desc": "Return to the Story Writing lessons."}],
}

LESSONS['grammar'] = {
 "slug": "words-that-cost-money", "path": "la/grammar/words-that-cost-money.html", "title": "Words That Cost Money: the Telegram Story",
 "nav_title": "Words that cost money", "seo_title": "The Telegram Story: Why Old Messages Were So Short",
 "intro": "When every word cost money, people wrote very short messages. Find out why, and what it teaches us about sentences.",
 "description": "The true story of the telegram and its one-word-at-a-time pricing. A story-first lesson for Grade 5 about sentences, fragments and choosing words.",
 "teaches": "Why sentence structure matters; how word choice changes when space or cost is limited", "builds": "Why complete sentences matter, and when fragments work",
 "card": A + "telegram-1.svg", "learn_heading": "Short, shorter, shortest",
 "story": {"kicker": "A true story", "title": "The message that crossed the wires", "label": "A true story in four pictures.", "hero": 0, "panels": [
   P("telegram-1", "Telegraph poles and wires across a prairie at sunset", "A message across the wires", "On May 24, 1844, Samuel Morse tapped out the famous words “What hath God wrought” on a new telegraph line between Washington and Baltimore. Messages could now race along wires faster than any horse."),
   P("telegram-2", "A telegraph operator beside a machine with a key", "Taps instead of words", "An operator tapped a code of short and long signals. At the other end another operator turned the taps back into words and wrote them down for the person receiving it."),
   P("telegram-3", "A telegram message written on paper beside two coins", "Every word costs money", "People paid by the word to send a telegram. So senders left out small words and wrote in short bursts. Many used the word STOP instead of a period. The result was lots of fragments."),
   P("telegram-4", "A phone showing text messages between two telegraph poles", "Text messages today", "Today we send quick texts, and many are fragments too. But in a story, an essay or a letter, readers need full sentences to follow your ideas. Great writers choose when to be short on purpose.")],
  "wonder": {"title": "Your telegram", "text": "Imagine each word costs a dollar. Write a telegram that tells a friend you will arrive Saturday by train. Which words will you cut?"},
  "source": "Samuel Morse and Telegraphy on Wikipedia, checked December 2026."},
 "learn": [
  {"title": "A sentence is a complete thought", "body": "A sentence has a subject (who or what) and a predicate (what happens). Telegrams often dropped parts of both. “Arriving Saturday” has no subject, so it is a fragment. “I am arriving Saturday” is a full sentence."},
  {"title": "Fragments can be on purpose", "body": "Fragments are fine in texts, in jokes, and in some stories where the writer wants a quick punch: “Silence. Then a crash.” But in most school writing, check that each sentence is complete."},
  {"title": "Choosing the exact word", "body": "When space is short, you pick strong words. A telegram might say “Safe. Home soon.” Good writers do the same, choosing the exact word rather than many weak ones."}],
 "vocab": [["telegraph", "a machine that sends coded signals along wires"], ["telegram", "a message sent by telegraph and printed out"], ["fragment", "a group of words that is missing a subject or a predicate"], ["subject", "the who or what a sentence is about"]],
 "wow": [
  {"q": "Who sent the first long-distance telegram message?", "a": "Samuel Morse, on May 24, 1844. It said “What hath God wrought.”"},
  {"q": "What is Morse code?", "a": "A code made of short and long signals, called dots and dashes, that stand for letters."},
  {"q": "Why did telegrams say STOP?", "a": "Telegram senders often wrote the word STOP in place of a period so that the end of a sentence was clear."},
  {"q": "Are telegrams still used?", "a": "Almost not at all. Text messages and email replaced them."}],
 "quick_check": [
  QC("Which is a complete sentence?", ["Arriving Saturday.", "I am arriving Saturday.", "On the train Saturday."], 1, "It has a subject (I) and a predicate (am arriving Saturday).", ["No subject. It is a fragment.", "", "No subject or verb. It is a fragment."]),
  QC("Why did telegram messages use so few words?", ["Senders paid for each word", "The wires were short", "People did not like to write"], 0, "People paid by the word, so they cut small words.", ["", "The wires could be very long.", "It was about the cost."])],
 "challenge": {"title": "Go further: telegram to sentence", "text": "Turn a telegram into full sentences.", "steps": ["Take this telegram: ARRIVING SATURDAY STOP BRING WARM COAT STOP.", "Rewrite it as complete sentences with a subject and a verb.", "Count how many words you added.", "Write your own telegram and trade with a friend to expand it."]},
 "connections": {"real_world": "Texting and headlines also cut small words to save space. Look at a news headline and add the missing words.", "think": "When is a fragment a good choice? When is it a mistake?"},
 "grownups": "This bonus page uses the story of telegrams to practise complete sentences and fragments. Ask your child to expand a short message into full sentences.",
 "activities": [{"type": "explanation", "provider": "Mr. Polsky", "title": "Back to the Grammar lessons", "url": "la/grammar/index.html", "desc": "Return to the Grammar and Spelling lessons."}],
}
