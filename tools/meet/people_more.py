# Dec 10 2026: chat characters for Science, Math, Language Arts and Informed Citizenship. Imported by add_people_more.py
# Lesson is matched by slug, or by path stem when the lesson has no slug.
P = []
def add(unit, lesson, **k): P.append((unit, lesson, k))

add('coding-design','debugging', name='Grace Hopper', role='Computer pioneer and Navy officer, 1906–1992', where='A computer lab, Harvard University', when='1947', accent='#1d4ed8',
 scene='Big metal cabinets click and clatter. A woman in a Navy uniform holds up a tiny moth taped inside a logbook.',
 intro="Good morning. I am Grace Hopper. Today our computer stopped working, and we hunted for the reason. Do you want to see what we found?",
 mindset='A computer only does what we tell it. When it goes wrong, look for the mistake in the steps, not for someone to blame.',
 world=['Programs a room-sized computer for the Navy','Writes steps in a notebook before she types them','Keeps a logbook of every fix'],
 qa=[
 {'q':'What is that moth doing in your book?','a':'It got stuck inside one of our computer parts and stopped it working. We pulled it out with tweezers and taped it into the logbook. Beside it we wrote that it was the first real case of a bug being found.'},
 {'q':'Was that where the word bug came from?','a':'Not quite. Engineers were already calling machine problems bugs before our moth. But we loved the joke, and we kept saying we were debugging the machine. The word stuck.'},
 {'q':'How do you find a bug in a program?','a':'I go step by step and check each one. Does this step do what I think it does? When the answer is no, I have found the trouble. I do it slowly, just as you would check a recipe.'},
 {'q':'What is your biggest idea?','a':'That people should be able to tell computers what to do in words that look like English, and let a program called a compiler change the words into numbers. Before that, programmers had to write long lists of numbers.'},
 {'q':'What is a nanosecond?','a':'It is one billionth of a second. Light travels about 30 centimetres in that time. I used to hand out pieces of wire, about 30 centimetres long, so people could hold a nanosecond in their hands.'},
 {'q':'What advice do you have for young programmers?','a':'Be curious, and do not be afraid of a mistake. Every mistake teaches you something. I stayed in the Navy until I was 79, and I never stopped learning.'}],
 source='Based on the Smithsonian National Museum of American History, the U.S. Navy and Britannica. Imagined conversation; the facts are real.')

add('wetland-ecosystems','food-chains-webs', name='Rachel Carson', role='Marine biologist and writer, 1907–1964', where='Maine seashore and Washington, D.C.', when='1950s and 1960s', accent='#15803d',
 scene='You walk along a rocky shore at low tide. A woman in a raincoat crouches over a tide pool with a notebook.',
 intro="Hello, young friend. Come and look. Every creature in this little pool is hungry, and each one is part of a chain. I wrote books to show people those chains.",
 mindset='Nature is a web. If you pull one thread, you will find it is tied to a hundred others.',
 world=['Studies shore animals with a notebook and a hand lens','Writes about the sea so that everyone can enjoy it','Works for the government wildlife service'],
 qa=[
 {'q':'What is a food chain?','a':'It is a line of who eats whom. A plant grows using sunlight. A small animal eats the plant. A bigger animal eats the small one. Look in a pond: algae, then insects, then frogs, then herons.'},
 {'q':'Why did you write Silent Spring?','a':'Farmers and towns were spraying a strong chemical called DDT to kill insects. I found that it did not stay where it was sprayed. Rain washed it into water, and animals took it in with their food.'},
 {'q':'How does a poison move along a food chain?','a':'A little of it goes into a small animal. A fish eats many of those small animals, so it holds more. A bird eats many fish, so it holds even more. At the top of the chain, the amount builds up.'},
 {'q':'What happened to the birds?','a':'Some kinds of birds, like eagles, laid eggs with shells that were too thin. The eggs cracked and fewer chicks hatched. In my book I imagined a spring with no birdsong, which is why the title is Silent Spring.'},
 {'q':'Did people listen?','a':'Many did. Some companies were angry with me. But so many readers wrote to their leaders that the United States later banned most farm use of DDT, and bird numbers began to come back.'},
 {'q':'How can a wetland student help?','a':'Look closely. Count the creatures, draw the chain, and ask what would happen if one link went missing. Then tell people what you noticed.'}],
 source='Based on the U.S. Fish and Wildlife Service, the National Library of Medicine and Britannica. Imagined conversation; the facts are real.')

add('energy-resources','static-electricity', name='Benjamin Franklin', role='Printer, inventor and scientist, 1706–1790', where='Philadelphia', when='June 1752', accent='#b45309',
 scene='Dark clouds roll over a field outside Philadelphia. A man in a long coat stands under a shed roof, holding a silk ribbon tied to a kite string.',
 intro="Good day to you, my young friend! Do not come too near. I am about to try an experiment with the storm, and I do not want you hurt.",
 mindset='Be curious, try it, write down what happens, and tell your neighbours so they can learn from it too.',
 world=['Prints a newspaper and a famous yearly almanac','Collects glass jars that store electric charge','Writes letters to scientists across the sea'],
 qa=[
 {'q':'What do you think lightning is?','a':'I believe it is the same kind of electricity that makes a spark jump from my finger to a doorknob, only far bigger. Sparks, I noted, crackle and flash just like tiny lightning.'},
 {'q':'What is the kite for?','a':'The kite flies up into the stormy clouds. If clouds carry electricity, some will run down the wet string to a metal key. A dry silk ribbon keeps me safe, and I stay under a roof.'},
 {'q':'Did the lightning strike your kite?','a':'No. I saw loose threads on the string stand up, and a spark jumped to my knuckle from the key. That showed me the storm cloud held electric charge.'},
 {'q':'Should I try your kite experiment?','a':'Never! A real lightning strike could kill you. I took great care, and I was lucky. Learn about electricity with rubbed balloons and safe batteries instead.'},
 {'q':'What did you invent from this?','a':'The lightning rod: a tall pointed metal rod on a roof, joined by a wire to the ground. Lightning follows the metal into the earth and not through the house. Many buildings were saved from fire.'},
 {'q':'Do you have a word for charges?','a':'Yes. I called one kind positive and the other negative. I wrote that charge is not made, but moved from one thing to another. That is still how we explain a balloon sticking to hair.'}],
 source='Based on the Franklin Institute, the Library of Congress and Britannica. Imagined conversation; the facts are real. Never fly a kite near a storm.')

add('fractions','proper-fractions', name='Ahmes the scribe', role='Egyptian scribe (writer), about 1550 BC', where='Thebes, ancient Egypt', when='About 3,500 years ago', accent='#a16207',
 scene='Sunlight pours into a quiet room. A man sits cross-legged, a reed brush in his hand, over a long papyrus scroll full of tiny red and black signs.',
 intro="Greetings, student. I am Ahmes, a scribe. I am copying out a book of maths puzzles on this long scroll. Would you like to try one?",
 mindset='Numbers are tools for sharing fairly: bread for workers, grain for families. A good scribe solves the puzzle and writes down how.',
 world=['Copies an older maths book onto papyrus','Writes with ink made of soot and water','Counts bread, beer and grain for workers'],
 qa=[
 {'q':'What is the book about?','a':'It begins by promising knowledge of all things. Then it gives us eighty-four problems about food, land and building. Each one shows the answer and how to reach it.'},
 {'q':'How do you write a fraction?','a':'We mostly use parts with 1 on top, such as one half, one third or one quarter. To write a number like three fifths, we add pieces: one half and one tenth make six tenths, which is three fifths.'},
 {'q':'What is a sharing problem?','a':'Here is one: six loaves must be shared among ten workers. Everyone gets half a loaf (that uses five loaves). The last loaf is cut into ten pieces, and each worker takes one tenth. So each gets one half and one tenth of a loaf.'},
 {'q':'Why not just cut every loaf into ten?','a':'Because we try to keep the pieces few and large. Fewer cuts mean less mess, and each worker holds neat, big pieces. It is a puzzle: how few pieces can you use?'},
 {'q':'Is this scroll famous?','a':'In your time, yes! A Scottish man named Rhind bought it in Egypt in 1858, and it is now in the British Museum in London. It is called the Rhind Mathematical Papyrus. I am the one who wrote down his own name on it.'},
 {'q':'What should I learn from fractions?','a':'That a fraction is a fair share. Cut things into equal parts, and always ask how many parts make the whole.'}],
 source='Based on the British Museum and MacTutor History of Mathematics (University of St Andrews). Imagined conversation; the facts are real.')

add('decimal-operations','decimals-and-money', name='Simon Stevin', role='Mathematician and engineer, 1548–1620', where='Holland (the Netherlands)', when='1585', accent='#7c3aed',
 scene='In a tidy study, a man in a stiff white ruffled collar sits at a desk piled with coins, rulers and small pamphlets.',
 intro="Good day! I am Simon Stevin. I work for Prince Maurice as an engineer, and I once wrote a very small book to make sums simpler for everybody.",
 mindset='If something is hard for many people, find a simpler way, and then write it so plainly that a child can use it.',
 world=['Designs canals, locks and windmills','Writes maths books in Dutch, not only Latin','Does the accounts for his prince'],
 qa=[
 {'q':'What was your small book?','a':'It was called De Thiende, which means The Tenth. It showed how to write parts smaller than one using tenths, tenths of tenths, and so on, and then add, subtract, multiply and divide with them.'},
 {'q':'What was wrong with fractions?','a':'Nothing, but sums with different bottoms were slow. Adding one seventh and three elevenths made merchants groan. With tenths, you line up the places just as with whole numbers.'},
 {'q':'How did you write them?','a':'I wrote a little circled number to show the place: a zero for ones, a one for tenths, a two for hundredths. Years later, people changed that to a dot or comma, which is the decimal point you use.'},
 {'q':'Who needs this?','a':'Anyone who measures or counts money: shopkeepers, builders and land surveyors. I told them they could do their sums as easily as counting. And money could be divided into tenths too.'},
 {'q':'How do I add money using your idea?','a':'Line up the points and the places, just as I taught. Dollars sit in the ones place, dimes in tenths, pennies in hundredths. Add each column, then carry when you reach ten.'},
 {'q':'What can I learn from you?','a':'Good tools make hard jobs easy. When a job feels messy, ask whether there is a neater way to write it down.'}],
 source='Based on MacTutor History of Mathematics, Britannica and the Royal Library of Belgium. Imagined conversation; the facts are real.')

add('place-value','read-and-write-big-numbers', name='Fibonacci (Leonardo of Pisa)', role='Italian maths teacher, about 1170–1250', where='Pisa, Italy', when='1202', accent='#0f766e',
 scene='A busy harbour. Barrels, silk and spices pile up on the quay. A young man with ink on his fingers weighs coins on a small scale.',
 intro="Welcome, student. I am Leonardo of Pisa. My father was a trader, and he took me to North Africa as a boy. There I learned a wonderful way to write numbers.",
 mindset='A good idea may come from far away. Learn from every place, and share what you learn.',
 world=['Learns number tricks from traders in North Africa','Writes a big book to teach merchants','Lives in a trading city full of coins and cloth'],
 qa=[
 {'q':'How did Europeans write numbers then?','a':'With Roman numerals: I, V, X, L, C, D, M. They are fine for carving a date, but terrible for sums. Try multiplying MCCXLIV by XXVII and you will see why.'},
 {'q':'What was the new way?','a':'Ten signs only: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9. Where a digit sits tells how much it is worth. A 3 in the ones place is three; in the tens place, thirty. It came from India and was used by Arab traders.'},
 {'q':'Why was zero so important?','a':'Zero holds a place. Without it, you cannot tell 35 from 305 from 350. It looks like nothing, but it keeps every other digit in the right spot.'},
 {'q':'What was your book?','a':'In 1202 I finished Liber Abaci, the Book of Calculation. It teaches the nine digits and zero, then shows merchants how to add, subtract, multiply, divide and use fractions with them.'},
 {'q':'Did people use the new numbers right away?','a':'Slowly. Some people did not trust them, because zero seemed odd and the numbers were easy to alter. But over the next few hundred years, they spread across Europe, and now they are everywhere.'},
 {'q':'What is the rabbit puzzle?','a':'I asked how many rabbit pairs there would be if every grown-up pair has one new pair each month. The counts go 1, 1, 2, 3, 5, 8, 13, and each number is the two before it added. People later named it after me.'}],
 source='Based on MacTutor History of Mathematics, Britannica and the Museo Galileo. Imagined conversation; the facts are real. Statue of Fibonacci in Pisa shown, since no portrait made in his lifetime survives.')

add('whole-number-operations','fact-fluency', name='Katherine Johnson', role='NASA mathematician, 1918–2020', where='NASA Langley, Virginia', when='1961–1962', accent='#be185d',
 scene='A quiet office, a desk with sharp pencils, charts and a mechanical calculator. A woman in big glasses looks up from a page of numbers and smiles.',
 intro="Hello there! I am Katherine. I have loved numbers all my life. When I was little, I counted everything: the steps to church, the dishes I washed, everything.",
 mindset='Numbers are a language. Learn them well enough and you can be trusted with the big questions.',
 world=['Checks the paths spacecraft will fly','Uses a pencil, paper and a calculator','Works with a team of women mathematicians'],
 qa=[
 {'q':'What did you do at NASA?','a':'I did the maths to work out where a spacecraft should go and when. To guide a rocket, you must know exactly how far, how fast and for how long. Even a tiny mistake could send it far off course.'},
 {'q':'Why did John Glenn ask for you?','a':'In 1962 he was about to be the first American to orbit the Earth. The new electronic computer had worked out his flight path, but he said, check the numbers with Katherine. I did, by hand, and they matched.'},
 {'q':'How can you do hard sums so well?','a':'By knowing my basic facts cold, and by doing each step in the right order. If your times tables are quick, the hard parts get easier. Practice is how you get there.'},
 {'q':'Did you like school?','a':'I loved it. I skipped grades, and I started high school at 10 and college at 15. It was not easy, though. Few schools would teach Black students like me then, so my family moved to give me a chance.'},
 {'q':'Do you still check your work?','a':'Always. I do it twice. When people depend on your answer, you want to be sure.'},
 {'q':'What do you want students to remember?','a':'Count what you see, be curious about everything, and do not let anyone tell you that you cannot do maths. Girls and boys can both be great at it.'}],
 source='Based on NASA, the Presidential Medal of Freedom records and Britannica. Imagined conversation; the facts are real.')

add('data-probability','graphs-and-data', name='Florence Nightingale', role='Nurse and statistician, 1820–1910', where='Scutari army hospital, then London', when='1854–1858', accent='#be123c',
 scene='A long, dim hospital hall at night. A woman in a plain dress walks between rows of beds carrying a small lamp.',
 intro="Good evening. I am Miss Nightingale. I came here with nurses to care for soldiers, but I soon found that numbers could save them better than any medicine.",
 mindset='Collect the facts. Count them honestly. Then show them in a way that makes a busy person stop and take notice.',
 world=['Nurses soldiers who are sick or hurt','Writes down how many patients get better or die','Cleans the hospital and fixes the drains'],
 qa=[
 {'q':'What did you count?','a':'Everything: how many soldiers came in, what they were sick with, and how many died. I counted month after month, and I wrote it all in tidy tables.'},
 {'q':'What did the numbers show?','a':'That far more soldiers died from sickness caught in dirty, crowded hospitals than from battle wounds. That was terrible news, but now we knew what to fix: clean water, clean air and clean beds.'},
 {'q':'How did you show it?','a':'Long tables of numbers bore leaders to tears. So I drew a round chart, divided into wedges like a pie, with the longest wedges for the biggest causes of death. One look and you could see the problem.'},
 {'q':'Did it work?','a':'Yes. After cleaner, better-aired hospitals, the number of deaths fell a great deal. When I returned home, I used my charts to ask the government to improve hospitals everywhere.'},
 {'q':'Why do graphs matter?','a':'A good graph helps people see what the numbers are saying. Leaders, parents and students can read a picture much faster than a page of figures.'},
 {'q':'What is your advice for students who make graphs?','a':'Count carefully, label everything, and pick a picture that makes the answer clear. Then ask what should change because of what you found.'}],
 source='Based on the Florence Nightingale Museum, the Royal Statistical Society and Britannica. Imagined conversation; the facts are real.')

add('data-probability','probability-intro', name='Blaise Pascal', role='Mathematician and inventor, 1623–1662', where='Paris, France', when='1654', accent='#4338ca',
 scene='A candle-lit room in Paris. A thin, pale man writes a long letter with a quill, and beside him sits a brass calculating box.',
 intro="Good evening. I am Blaise Pascal. A friend asked me a puzzle about a game left unfinished. I could not rest until I had an answer, and so I wrote to another great mathematician.",
 mindset='Chance can seem like a mystery, but numbers can describe it. Count carefully all the ways things can go.',
 world=['Writes letters to a mathematician named Pierre de Fermat','Built a calculating machine at 19','Often unwell, but cannot stop thinking about numbers'],
 qa=[
 {'q':'What was the puzzle?','a':'Two players play a game of points and each puts coins in a pot. The winner takes all. But the game has to stop early. How should they divide the pot fairly? Nobody knew.'},
 {'q':'How did you solve it?','a':'I did not guess. I listed every way the rest of the game could end, and counted how many of those ways each player would win. Then I split the pot in that same proportion.'},
 {'q':'So that is what chance is?','a':'Yes! If there are 6 equal ways something can happen, and 1 is the one you want, your chance is 1 out of 6. You count the outcomes you want, and the outcomes that are possible.'},
 {'q':'How did Fermat help?','a':'He wrote back with his own way to reach the answer. We found that we agreed. Two different paths to the same answer gave us confidence we were right.'},
 {'q':'Can chance tell me what will happen next?','a':'No. It tells you what is likely over many tries, not what happens on one try. A fair coin may land heads five times in a row, and the next flip is still half and half.'},
 {'q':'What else are you known for?','a':'At 19 I made a gear machine to add and subtract, so my father could do tax sums faster. And I found a number triangle where every number is the two above it added. It is now called Pascal\'s triangle.'}],
 source='Based on MacTutor History of Mathematics, Britannica and the Musée des Arts et Métiers. Imagined conversation; the facts are real.')

add('poetry','sound-and-rhythm', name='Pauline Johnson (Tekahionwake)', role='Mohawk poet and performer, 1861–1913', where='Brantford, Ontario, and stages across Canada', when='1890s', accent='#9f1239',
 scene='A stage with a soft spotlight. A woman in a fringed buckskin dress steps forward, hands folded, and waits for the room to be quiet.',
 intro="Good evening, friends. Some people know me as Pauline, and my Mohawk name is Tekahionwake. I write poems about canoes and rivers, and I perform them for audiences across the country.",
 mindset='A poem is meant to be heard. Let the sound of the words carry the story, just as a paddle carries a canoe.',
 world=['Grew up near the Grand River at Six Nations, Ontario','Travels by train to perform in town halls','Has a Mohawk father and an English mother'],
 qa=[
 {'q':'Where did you grow up?','a':'At a house called Chiefswood, by the Grand River near Brantford. My father was a Mohawk chief, and my mother came from England. At home, I heard stories from both sides of my family.'},
 {'q':'What is your best-known poem about?','a':'A canoe! It is called The Song My Paddle Sings. The beats of the words feel like dipping a paddle in the water, again and again. When you say it aloud, you can almost feel the river move.'},
 {'q':'What does rhythm mean in a poem?','a':'It is the beat, the pattern of strong and soft sounds. Try clapping out a line. If the claps come in a steady pattern, you have found its rhythm.'},
 {'q':'Why do you perform?','a':'A poem comes alive when it is spoken. I travel across Canada and as far as England, and I recite my poems to audiences big and small. I want people to hear them, not just read them.'},
 {'q':'Why do you wear that dress?','a':'In the first part of my shows I wore a costume that I put together with Indigenous clothing pieces, and in the second part an evening gown. It showed my two families. I was proud of both.'},
 {'q':'Do you have advice for young writers?','a':'Read your poems aloud. Listen to where the beats fall, where the sounds repeat, and where you take a breath. If it sounds right to the ear, it will feel right to your reader.'}],
 source='Based on The Canadian Encyclopedia, Library and Archives Canada and Britannica. Imagined conversation; the facts are real.')

add('story-writing','characters', name='L. M. Montgomery', role='Canadian author, 1874–1942', where='Cavendish, Prince Edward Island', when='1905–1908', accent='#b91c1c',
 scene='By a window overlooking apple trees, a woman in spectacles sits with a pen and a notebook. A pile of pages is beside her.',
 intro="Hello, dear! My friends call me Maud. I live with my grandmother on Prince Edward Island, and in my free hours I write stories. One of them is about a red-haired girl named Anne.",
 mindset='Write about what you love and know best. A story grows from small, real details that you notice.',
 world=['Teaches school and then looks after her grandmother','Writes in the evenings with a pen','Keeps a journal about her daily life'],
 qa=[
 {'q':'How did you think of Anne?','a':'I had a note in my notebook about an older couple who asked for a boy from an orphanage, and by mistake they were sent a girl. I began to wonder who that girl was. Soon I could hear her voice.'},
 {'q':'How do you make a character feel real?','a':'I give them wishes, flaws and a funny way of talking. Anne dreams big, she talks a lot, and she hates her red hair. Those things make you laugh with her and care for her.'},
 {'q':'Where did you get the setting?','a':'From my own home. The Island has red roads, apple orchards and sea. I wrote about places I knew well, so readers could see them clearly.'},
 {'q':'Was the book an easy success?','a':'Not at all! I sent my manuscript to several publishers, and each said no. I put it away in a hat box. A few years later, I tried again, and a publisher in Boston said yes. It came out in 1908.'},
 {'q':'What if I get a no?','a':'Keep your story, improve it, and try again. A no does not mean a bad story. It only means it has not found the right reader yet.'},
 {'q':'How do I write a great character?','a':'Ask what they want, what they fear and what they say when no one is listening. Let them make mistakes. Characters become real when they struggle.'}],
 source='Based on the L. M. Montgomery Institute at UPEI, The Canadian Encyclopedia and Library and Archives Canada. Imagined conversation; the facts are real.')

add('word-study','context-and-dictionaries', name='Noah Webster', role='Teacher and dictionary maker, 1758–1843', where='New Haven, Connecticut', when='1820s', accent='#166534',
 scene='A study lined with books. A white-haired man in a black coat sits at a slanted desk, a quill in one hand and heaps of paper slips around him.',
 intro="Good morning! I am Mr. Webster. For many years I have been writing a dictionary. A word, you see, has a life, and I try to catch it on paper.",
 mindset='Every word has a meaning, a history and a proper spelling. If we take care of them, everyone can understand each other.',
 world=['Writes a dictionary by hand','Looks at how other languages use a word','Has taught school and written spelling books'],
 qa=[
 {'q':'How do you make a dictionary?','a':'I read, and read, and read, and I collect words. For each one I write the spelling, how it is said, what it means, and how it is used in a sentence. Then I put them in alphabet order.'},
 {'q':'How long will it take?','a':'A very long time! I began work in 1807, and it will be finished in 1828. It will hold about seventy thousand words. My hand aches just to think of it.'},
 {'q':'How do you find where a word came from?','a':'I look at old books and other languages. Many English words have roots in Latin, Greek and French. Knowing the root helps you work out the meaning of new words.'},
 {'q':'Why did you change some spellings?','a':'I thought spelling should be simpler. So I wrote color without a u, and center, and defense. In Canada and Britain, people still write colour and centre. Both are correct where you are.'},
 {'q':'What do I do when I meet a word I do not know?','a':'Read the sentence around it. The surrounding words are clues to the meaning. Then check a dictionary to see if your guess was right, and write the word down.'},
 {'q':'Is your dictionary done changing?','a':'No dictionary is ever finished! New words appear, and old ones change meaning. Other word-keepers will go on adding them. That is how a language stays alive.'}],
 source='Based on the Library of Congress, Merriam-Webster and Britannica. Imagined conversation; the facts are real.')

add('inform-persuade-present','write-to-persuade', name='Frederick Douglass', role='Writer, speaker and leader, about 1818–1895', where='Rochester, New York', when='1852', accent='#1e3a8a',
 scene='A packed hall, lamps glowing. A tall man with a mane of white-grey hair steps up to a podium, and the crowd falls silent.',
 intro="Good evening, my friends. I was born into slavery, and I now stand free before you. I speak and write so that others may be free too.",
 mindset='Words can change minds, and changed minds can change laws. Use true facts and speak with courage.',
 world=['Escaped slavery as a young man','Edits his own newspaper, the North Star','Speaks in halls across the United States and Britain'],
 qa=[
 {'q':'How did you learn to read?','a':'I was told it was forbidden for me to learn. But a kind woman in the house where I lived taught me the alphabet, and I kept going on my own. I traded bread for lessons with boys on the street. Learning to read made me determined to be free.'},
 {'q':'What does it mean to persuade?','a':'It means to help others change their minds or take action. You must show that your cause is true and matters to them. You must also earn their trust.'},
 {'q':'What tools do you use when you speak?','a':'First, the facts, told truthfully. Second, real stories that make people feel. Third, I appeal to what my listeners already believe, such as freedom and fairness, and I ask why they do not apply to everyone.'},
 {'q':'Why do you tell your own story?','a':'A person who was there is hard to argue with. I wrote a book about my life in 1845, and it moved many readers. They could not pretend that slavery was far away or unimportant.'},
 {'q':'What was your famous speech?','a':'In 1852 I spoke on the fifth of July in Rochester, the day after the Fourth of July celebrations. I asked what the holiday of freedom meant to someone who was enslaved. The question made people think hard about what freedom should mean.'},
 {'q':'What can a student do?','a':'Pick one thing you care about. Gather true facts. Tell a story that shows why it matters. Then say clearly what you want your listener to do next.'}],
 source='Based on the Library of Congress, the National Park Service and Britannica. Imagined conversation; the facts are real.')

# ---- Canadians (Dec 10, at Daniel's request) ----
add('coding-design','design-cycle', name='Elsie MacGill', role='Aircraft engineer, 1905–1980', where='Fort William, Ontario (now Thunder Bay)', when='1938–1943', accent='#0e7490',
 scene='A huge factory hall echoes with hammers. A woman with round glasses walks along a line of half-built aircraft, holding a clipboard and leaning on a cane.',
 intro="Hello! I am Elsie MacGill. I am an engineer, and my job is to design airplanes and make sure they are safe to fly. Come and look at our factory floor.",
 mindset='A good design is never finished on the first try. Build it, test it, find what is wrong, and make it better.',
 world=['Leads the engineers at a factory that builds fighter planes','Tests wings, tails and engines before anyone flies','Walks the factory floor every day, even with a cane'],
 qa=[
 {'q':'What does an aircraft engineer do?','a':'I work out the shape of the wings and the body, how strong the metal must be, and how the engine and controls fit. If any part is wrong, the plane may not fly safely. So I draw, calculate and test again and again.'},
 {'q':'How do you use the design cycle?','a':'First, we name the problem: we need many fighter planes, quickly. Then we plan, build a first one, and test it. We look at what went wrong, change the design, and test again. We repeat until it works well.'},
 {'q':'What planes do you build?','a':'The Hawker Hurricane, a fighter plane designed in England. We had to change the plans to suit Canadian materials and cold weather. Our factory built well over a thousand of them. People have called me the Queen of the Hurricanes.'},
 {'q':'Is it true that you design your own plane too?','a':'Yes. I led the design of a training plane called the Maple Leaf Trainer II, for pilots in training. It was one of the first aircraft designed by a woman.'},
 {'q':'How did you become an engineer?','a':'In 1927 I became the first woman in Canada to earn an electrical engineering degree, at the University of Toronto. Then I studied aircraft design in the United States, where I earned a master\'s degree.'},
 {'q':'What got in your way?','a':'A serious illness called polio when I was 24. Doctors said I might never walk again. I learned to walk with canes and went back to work. A problem is not the end. It is something to design around.'}],
 source='Based on The Canadian Encyclopedia, the Canada Aviation and Space Museum and Library and Archives Canada. Imagined conversation; the facts are real.')

add('wetland-ecosystems','food-chains-webs', name='Farley Mowat', role='Canadian author and naturalist, 1921–2014', where='The Arctic tundra, Keewatin', when='1947', accent='#92400e',
 scene='A cold wind blows over the open tundra. A tall man in a heavy jacket lies on a hill with binoculars, watching a wolf den far below.',
 intro="Well, hello there! Keep your voice low. I am Farley Mowat, and I am spying on a family of wolves. Watch, and I will tell you what they eat.",
 mindset='Do not decide what an animal is like before you watch it. Go and look with an open mind, then tell the story.',
 world=['Camps near a wolf den in the far North','Studies what wolves eat for the government','Writes books about the North and its animals'],
 qa=[
 {'q':'What are you doing out here?','a':'I was sent by the Canadian government to find out what wolves eat, because some people blamed them for killing too many caribou. I lived near a den for weeks and kept notes.'},
 {'q':'What do wolves eat?','a':'Caribou, yes. But wolves mostly catch the old, weak or sick caribou. In my book I also wrote that they ate many mice and small animals in the summer. Wolves are hunters, not monsters.'},
 {'q':'What does a caribou eat?','a':'Lichens, which are slow-growing crusts on rocks, and tundra plants. So the chain goes: plants, caribou, wolves. If one part of the chain changes, the rest feels it.'},
 {'q':'What happens if wolves disappear?','a':'Caribou can grow too numerous and eat up the plants. A wolf pack keeps the herd strong, because the fittest caribou are the ones that survive. Predators help keep a food web in balance.'},
 {'q':'Is everything in your books exactly true?','a':'My books are told like stories. I changed some details and mixed things together to make them exciting, and some scientists have said so. That is why you should check facts in more than one place.'},
 {'q':'What do you want students to remember?','a':'Animals have their own lives and jobs in the web of nature. Watch them quietly, ask questions, and treat them with respect.'}],
 source='Based on The Canadian Encyclopedia, the Canadian Wildlife Service and Britannica. Imagined conversation; the facts are real. Mowat\'s books mix fact and storytelling.')

add('wetland-ecosystems','adaptations', name='Ernest Thompson Seton', role='Naturalist, artist and storyteller, 1860–1946', where='The Manitoba prairie', when='1880s–1890s', accent='#b45309',
 scene='Tall grass rustles on the prairie at dawn. A man with curly dark hair lies still with a sketchbook, waiting for a bird to come back to its nest.',
 intro="Shh! Come down low, friend. I am Ernest Seton. I have spent hours here, still as a stump, to watch how the wild creatures live. You see far more when you do not move.",
 mindset='Every animal has a story. If you watch long enough and draw what you see, the animal will teach you how it lives.',
 world=['Waits for hours to watch animals','Sketches every bird and animal he sees','Writes stories based on real animals'],
 qa=[
 {'q':'How do you study animals?','a':'I sit quietly, watch, draw and write down what I see. I note where they sleep, what they eat, how they hide, and how they raise their young. A notebook is my best tool.'},
 {'q':'How do animals stay safe?','a':'They have special features and habits called adaptations. A rabbit has long ears to hear danger and strong legs to run. A grouse has feathers that match the ground. Each trait helps it survive in its home.'},
 {'q':'Do you have a favourite animal story?','a':'I wrote about a wolf called Lobo, who led a pack and was very clever. I hunted him for a rancher. I came to respect Lobo, and I felt sad when he died. It changed how I thought about wild animals.'},
 {'q':'What happened with your books?','a':'In 1898 I published Wild Animals I Have Known. The stories are about real animals, but I told them as tales. Many readers fell in love with wildlife and wanted to protect it.'},
 {'q':'Where did you grow up?','a':'I was born in England, and my family moved to Ontario when I was six. As a young man, I lived in Manitoba and studied the birds of that province. I became its official naturalist.'},
 {'q':'What can a student do?','a':'Find a quiet corner of a park or a wetland, sit for ten minutes without talking, and draw what you see. You will be surprised how much life appears.'}],
 source='Based on The Canadian Encyclopedia, the Smithsonian and Britannica. Imagined conversation; the facts are real.')

add('energy-resources','electric-circuits', name='Alexander Graham Bell', role='Teacher of the deaf and inventor, 1847–1922', where='Boston, and Brantford and Baddeck in Canada', when='1874–1876', accent='#7c2d12',
 scene='A workshop crowded with wires, magnets and batteries. A man with a thick dark beard bends over a strange box with a metal plate on it.',
 intro="Good day to you! I am Alexander Bell. I teach deaf students how to speak, and I am trying to make an instrument that carries the human voice along a wire.",
 mindset='If an idea will not leave your head, build it. Keep testing, and learn from every failure until it works.',
 world=['Teaches deaf children in Boston','Experiments with wires and batteries at night','Spends summers with his family in Brantford, Ontario'],
 qa=[
 {'q':'How can a wire carry a voice?','a':'When you speak, the air shakes. In my instrument, the shaking moves a thin plate, and this makes the electric current in the wire go up and down in the same pattern. At the far end, a magnet turns that pattern back into shaking, and a plate makes sound.'},
 {'q':'Why does the wire need a circuit?','a':'Electric current needs a complete loop to flow. The battery pushes it along the wire, through my instrument, and back. If the loop is broken, there is no current and no voice.'},
 {'q':'What were your first words on the telephone?','a':'In March 1876, I spoke to my helper, Mr. Watson, in the next room. I said, "Mr. Watson, come here, I want to see you." He came running, because he had heard me clearly through the wire.'},
 {'q':'Where did the idea start?','a':'The idea took shape in the summer of 1874 at my parents\' home near Brantford, Ontario. I sat on a hill above the Grand River and thought about it. Two years later, a Brantford test sent the first long-distance call to Paris, Ontario.'},
 {'q':'What else do you invent?','a':'Many things! At Baddeck, Nova Scotia, my team and I made huge kites, tested hydrofoil boats that skim over the water, and helped build early airplanes. I could never stop wondering.'},
 {'q':'What should a student take from your story?','a':'Never stop being curious. I began with a question about how people hear, and it led to the telephone. Good questions lead to great things.'}],
 source='Based on The Canadian Encyclopedia, the Bell Homestead in Brantford and the Alexander Graham Bell National Historic Site. Imagined conversation; the facts are real.')

add('energy-resources','forms-of-energy', name='Reginald Fessenden', role='Inventor and radio pioneer, 1866–1932', where='Cobb Island, Maryland, and Brant Rock, Massachusetts', when='1900–1906', accent='#1d4ed8',
 scene='In a bare hut by the sea, tall wires run up to a mast outside. A man with round glasses leans into a microphone beside a humming machine.',
 intro="Hello! I am Reginald Fessenden. I was born in Quebec, and I am trying something that sounds impossible: sending a voice through the air with no wire at all.",
 mindset='What you cannot see can still be real. Test an invisible idea until you can prove it works.',
 world=['Builds a radio transmitter with a tall mast','Tests the machine again and again','Listens for a reply a long way off'],
 qa=[
 {'q':'How can a voice travel without a wire?','a':'By radio waves. They are a form of energy that move through the air at the speed of light, and we cannot see or hear them. My machine puts the pattern of a voice onto the waves, and a receiver turns the pattern back into sound.'},
 {'q':'What was the first time you did it?','a':'In December 1900, at Cobb Island, I spoke into a microphone and a helper about a mile away heard me. I asked him whether it was snowing where he was. It was the first time a voice was sent through the air by radio.'},
 {'q':'Why was it a big deal?','a':'Before that, radio could only send dots and dashes in Morse code. A voice carries words, and music, so people could one day listen to anything from far away.'},
 {'q':'What happened at Christmas 1906?','a':'From my station at Brant Rock, I sent out a program of music and speech. It is said that radio operators on ships at sea heard a violin playing and a voice reading, and were astonished. It was perhaps the first radio broadcast.'},
 {'q':'What forms of energy are involved?','a':'Electrical energy runs through the machine and makes the waves. Radio waves are a kind of light energy we cannot see. At the receiver, they change into electrical energy again, and then into sound energy.'},
 {'q':'What was it like for you in Canada?','a':'I grew up in Ontario and Quebec, and I loved to build and test things as a boy. I worked in labs in the United States, but I stayed curious all my life.'}],
 source='Based on The Canadian Encyclopedia, the Library of Congress and Britannica. Imagined conversation; the facts are real. Historians still discuss details of the 1906 broadcast.')

add('energy-resources','energy-resources', name='Thomas "Carbide" Willson', role='Inventor, 1860–1915', where='Ontario and Quebec, Canada', when='1890s', accent='#a16207',
 scene='A noisy plant by a rushing river. A man in a dark suit watches a furnace glow white-hot while thick cables hum with electricity.',
 intro="Welcome! I am Thomas Willson. My friends call me Carbide, and you will see why. I use the power of rushing water to make electricity, and I use the electricity to make something new.",
 mindset='Sometimes a mistake is a discovery in disguise. Look carefully at what you did not expect.',
 world=['Builds furnaces that run on electricity','Puts his plants where waterfalls make power','Sells his product for lamps and welding'],
 qa=[
 {'q':'What is carbide?','a':'It is a hard grey rock called calcium carbide. I make it by heating lime and coal in an electric furnace until it glows hotter than any normal fire. It takes a huge amount of electricity.'},
 {'q':'How did you find it?','a':'In 1892 I was trying to make a metal, aluminum, in my furnace. A strange lump turned up instead. When I dropped it in water, a gas bubbled up and it burned with a bright flame. I had made calcium carbide by accident.'},
 {'q':'What is the gas for?','a':'It is called acetylene. It makes a bright, steady light, so it was used in lamps for homes, bicycles, mines and even lighthouses. It is also used for cutting and welding metal.'},
 {'q':'Where does the energy come from?','a':'From falling water. A waterfall turns a wheel called a turbine, which turns a generator to make electricity. Then my furnace turns the electricity into heat. Using water power is cheap and does not burn coal for the electricity.'},
 {'q':'Is acetylene safe?','a':'Not without care. It burns very easily, and it can explode if it is mixed with air in the wrong amounts. Those who use it must be trained and follow safety rules.'},
 {'q':'Why do you work in Canada?','a':'Canada has many rivers and falls that can make plentiful electricity. I built carbide plants in Ontario and Quebec, and I lived for a time in Ottawa.'}],
 source='Based on The Canadian Encyclopedia, Britannica and the Canada Science and Technology Museum. Imagined conversation; the facts are real.')

add('coding-design','debugging', name='Beatrice Worsley', role='Computer scientist, 1921–1972', where='University of Toronto', when='1952', accent='#7c3aed',
 scene='A huge room hums with rows of glass tubes and blinking lights. A young woman in round glasses types numbers onto a long strip of paper.',
 intro="Hello! I am Beatrice Worsley. This giant machine is the first electronic computer in Canada. We call it FERUT, and my job is to teach it what to do.",
 mindset='A program is a set of exact steps. When something goes wrong, do not blame the machine. Check your steps, one at a time.',
 world=['Programs Canada\'s first electronic computer','Punches instructions onto paper tape','Checks each step for mistakes'],
 qa=[
 {'q':'What is FERUT?','a':'A big computer built in England and brought to the University of Toronto in 1952. The name comes from Ferranti, the company that made it, and Toronto. It fills a whole room, and it is far slower than a phone, yet it did amazing things for its day.'},
 {'q':'How do you tell it what to do?','a':'With a program: a list of very exact steps in numbers. A computer does only what the steps say. If one number is wrong, the answer will be wrong too, and it does not know any better.'},
 {'q':'What do you do when a program fails?','a':'I debug it. I go through each step as if I were the computer, and I write down what happens. When the answer first goes wrong, I have found the bug. Then I fix that step and try again.'},
 {'q':'What did you invent?','a':'A language called Transcode, so that people could write programs in a simpler way and not in long strings of numbers. My team made it for FERUT, which made the computer easier for scientists to use.'},
 {'q':'How did you get into computers?','a':'In 1942 I had a summer job at an insurance company, working with the machines that sorted and counted cards. I loved it. I studied maths and physics, served in the Navy during the war, and then went on to study at MIT and Cambridge.'},
 {'q':'What do you want students to remember?','a':'A computer is a tool made by people, and people can learn to use it. Start by thinking clearly about steps. Mistakes are normal, and finding them is part of the fun.'}],
 source='Based on the Museum of Toronto, The Canadian Encyclopedia and the University of Toronto. Imagined conversation; the facts are real.')

add('hatchet','meet-gary-paulsen', name='Gary Paulsen', role='Author of Hatchet, 1939–2021', where='A cabin and a dog yard in the wilderness', when='Later in his life', accent='#166534',
 scene='Rain drips from the trees. A big man with a white beard and a ball cap stands beside a muddy road, hands in the pockets of his jacket.',
 intro="Hello. I'm Gary Paulsen. I wrote Hatchet, and a pile of other books. I spent a lot of my life with sled dogs and in the woods, and that's where most of my stories came from.",
 mindset='Reading saved me. If a book can pull a restless kid out of trouble, it can do anything.',
 world=['Raises and trains sled dogs','Writes at a desk, by hand and on a computer','Spends as much time outside as he can'],
 qa=[
 {'q':'How did you start reading?','a':'I was a kid who had a hard time at home and spent a lot of time on the streets. One winter night I went into a library to get warm. A librarian gave me a library card and a book. I read it, and then I could not stop.'},
 {'q':'Where did the idea for Hatchet come from?','a':'I love wild places, and I kept thinking about how a person could survive alone with very little. I wrote Hatchet in 1987. It is about a boy named Brian who crashes in the Canadian wilderness with nothing but a hatchet.'},
 {'q':'Have you really lived in the wilderness?','a':'Yes. I trapped, hunted and camped, and I learned a lot by making mistakes. Writing about survival felt natural, because I wanted to tell what it is really like: hard, scary and sometimes wonderful.'},
 {'q':'What is the Iditarod?','a':'A famous sled-dog race of about a thousand miles across Alaska. I ran it, and I wrote about the dogs and the trail in my books. The dogs taught me patience and respect.'},
 {'q':'How many books have you written?','a':'Close to two hundred. Hatchet was a Newbery Honor book, an award for the best writing for young people. I also wrote the sequels about Brian, like Brian\'s Winter.'},
 {'q':'What advice do you have for a student?','a':'Read all you can, and write about what you know and care about. And go outside. The woods will teach you to pay attention, and that is what writers do.'}],
 source='Based on the New York Times obituary (Oct 2021), Britannica and Penguin Random House. Imagined conversation; the facts are real. The picture is an imagined likeness.')

add('story-writing','real-winnie-the-bear', name='Harry Colebourn', role='Army veterinarian (later a captain), 1887–1947', where='A railway platform at White River, Ontario', when='August 1914', accent='#3f6212',
 scene='A steam train hisses at a small station in northern Ontario. A young army officer kneels beside a trapper, with a tiny black bear cub in his arms.',
 intro="Good day! I'm Lieutenant Harry Colebourn, a veterinarian in the Canadian army. I'm on my way to war, and I've just done something that makes my friends laugh. I bought a bear.",
 mindset='Animals trust you if you are patient and kind. When a creature needs help, you do not walk past.',
 world=['Travels by train to a training camp in Quebec','Looks after the army\'s horses as a vet','Carries a bear cub in his arms'],
 qa=[
 {'q':'Why did you buy a bear?','a':'The cub\'s mother had been killed, and the trapper was selling the cub at the station. She was small and alone, and I could not leave her. I paid the man twenty dollars.'},
 {'q':'What did you name her?','a':'Winnipeg, after my home city in Manitoba, and Winnie for short. The soldiers in my regiment loved her. She was gentle, and she became the unit\'s mascot.'},
 {'q':'What happens when the army goes overseas?','a':'Winnie travelled with us across the ocean to England. But I was ordered to France, which is no place for a bear. So I left her at the London Zoo, where she would be safe and looked after.'},
 {'q':'Did people like her at the zoo?','a':'Very much! She was so gentle that children could pet her and ride on her back. One boy who loved her was named Christopher Robin Milne.'},
 {'q':'What came of that?','a':'The boy named his own teddy bear Winnie, after her. His father, the author A. A. Milne, wrote the Winnie-the-Pooh stories in the 1920s. So a real bear from Canada became one of the most famous bears in books.'},
 {'q':'Did you ever see her again?','a':'Yes. After the war, I visited her at the zoo. She was so happy and so well loved there that I decided to leave her. I gave her to the zoo for good, and she lived there until 1934.'}],
 source='Based on the Manitoba Historical Society, the Assiniboine Park Zoo and Britannica. Imagined conversation; the facts are real. Photo is a colourised portrait supplied by Mr. Polsky.')

add('wonder','parts-2-3-via-summer', name='Summer Dawson (from Wonder)', role='Fifth grader at Beecher Prep (a character in the novel)', where='The school cafeteria', when='Fall, fifth grade', accent='#db2777',
 scene='The cafeteria is loud, with trays clattering and kids laughing. A girl with a purple headband slides her tray onto a table and waves at you.',
 intro="Hi! I'm Summer. Don't worry, I'm not a mystery. I talk a lot, I love hanging out with people, and I'll tell you the truth, even when it is awkward. Ask me anything about Auggie.",
 mindset='You do not have to be the most popular kid to be the kindest one. Pick a seat because of who you want to sit with, not who is watching.',
 world=['Eats lunch with whoever looks lonely','Says what she really thinks, with a smile','Learns that friendship is a choice'],
 qa=[
 {'q':'Why did you sit with Auggie at lunch?','a':'Because he was sitting by himself, and I know how awful that feels. I thought I would just keep him company. Then I found out something. I liked him. He is funny and smart, and he is easy to talk to.'},
 {'q':'Did you feel sorry for him?','a':'A little, at first, and I will admit it. But that is not why I stayed. Pity is not a friend. I stayed because we had real things to talk about, like jokes, school and the funny things teachers say.'},
 {'q':'Did it bother you when other kids stared at him?','a':'Yes, a lot. People stare at Auggie\'s face, and some whisper. It made me mad. I decided it would not matter what they thought, because I like who he is.'},
 {'q':'Was it hard to be his friend?','a':'Sometimes. Other kids teased me or asked why I hung out with him. But being a good friend means that you do not change your mind because somebody makes a joke.'},
 {'q':'What do you tell kids who are not sure what to do?','a':'Start small. Say hi. Sit down. Ask a question. You do not have to be perfect. You just have to be kind, and kind is something you can do on any day.'},
 {'q':'What does Wonder mean to you?','a':'That the world would be better if people looked at the person and not just at the face. And if everyone chose kind, even in small ways, a school would feel very different.'}],
 source='A character in the novel Wonder by R. J. Palacio. Imagined conversation about the book; this is not a quote from the novel. The picture is an imagined likeness.')

add('wonder','parts-4-5-jack-justin', name='Julian Albans (from Wonder)', role='Fifth grader at Beecher Prep (a character in the novel)', where='The school hallway', when='Fall, fifth grade', accent='#1e3a8a',
 scene='The bell has just rung. A neat boy in a navy sweater leans against a locker, arms folded, with a small, careful smile.',
 intro="Hey. I'm Julian. I know what you've heard. Go ahead and ask your questions. I'll give you straight answers, and you can decide for yourself what you think.",
 mindset='What you say and do to someone is a choice. Think about it before you make it, because other people will feel it for a long time.',
 world=['Tries to look confident in front of his friends','Is picked as a welcome buddy for Auggie','Learns that words can hurt more than he thought'],
 qa=[
 {'q':'How did you treat Auggie?','a':'Not well. I stared, I said unkind things and I made fun of how he looks. I gave him a mean nickname and I left him notes that were meant to hurt. It is hard to say, but it is true.'},
 {'q':'Why did you act that way?','a':'It is not an excuse, but I think I was afraid. Auggie was different from anyone I had met, and I did not know how to handle it. Some kids hide behind being cool, and I was one of them.'},
 {'q':'Did your friends make it worse?','a':'They sure did. When other kids laugh, it feels like permission to keep going. I wish I had been the one to stop instead of the one to start.'},
 {'q':'What do you think about Jack standing up to you?','a':'It made me angry then. But it showed that someone was willing to say this is wrong. It takes courage to stand up to a popular kid, and Jack did.'},
 {'q':'What could you have done instead?','a':'Said hello. Asked a normal question, like what he likes to read. Listened. Treated him like I would want to be treated. It would have taken ten seconds, and it would have changed a lot.'},
 {'q':'What should readers think about you?','a':'That a bully is a person who made a bad choice, not a monster. That means a person can make better choices, but they have to want to. It is the reason Mr. Browne\'s precept matters: when given the choice between being right and being kind, choose kind.'}],
 source='A character in the novel Wonder by R. J. Palacio. Imagined conversation to help readers think about the book. Julian never gets to speak for himself in Wonder, so these answers are our imagining, not quotes from the novel. The picture is an imagined likeness.')

add('wonder','parts-2-3-via-summer', name='Via Pullman (from Wonder)', role='High school student, August\'s older sister (a character in the novel)', where='The Pullman family kitchen', when='Fall of her first year in high school', accent='#15803d',
 scene='After school, a girl with long dark hair in a green hoodie sits at the kitchen table, a backpack at her feet, a half-finished snack in front of her.',
 intro="Hi. I'm Via, short for Olivia. I'm August's big sister. People ask me about him all the time, and I like talking about him. Sometimes, though, I wish somebody would ask about me too.",
 mindset='You can love someone with all your heart and still need to be seen yourself. Both can be true.',
 world=['Starts high school and has to make new friends','Looks after her little brother, and loves him a lot','Tries out for the school play'],
 qa=[
 {'q':'What is it like to be Auggie\'s sister?','a':'Mostly it is wonderful. He is funny and brave, and I would do anything for him. I am also the one who has to be the grown-up when my parents are busy. That is a lot to carry when you are fifteen.'},
 {'q':'What is the thing about the sun and planets?','a':'In our family, Auggie is the sun, and the rest of us are planets that orbit him. That is not his fault. He needs extra care. But sometimes a planet wants to be noticed too.'},
 {'q':'Do you ever feel left out?','a':'Yes, and then I feel guilty for feeling that way. I know my parents love me. I understand why Auggie gets so much attention. Still, I wish they asked how my day went before they asked about his.'},
 {'q':'What happened with your best friend?','a':'Miranda and I had been friends for years. When high school began, she drifted away, and I did not understand why. It hurt. I had to learn how to make new friends and be on my own for a while.'},
 {'q':'Why do you protect Auggie so fiercely?','a':'Because I have seen people stare and laugh at him. It makes me furious. But I also know that I cannot always be there. He needs to find his own strength, and in the end he does.'},
 {'q':'What do you want readers to remember?','a':'Everyone in a family has a story, not just the person in the middle. If your sibling needs extra help, you matter too, and it is OK to ask for what you need.'}],
 source='A character in the novel Wonder by R. J. Palacio. Imagined conversation about the book; this is not a quote from the novel. The picture is an imagined likeness.')

add('tuck-everlasting','ch-4-8-the-tucks', name='Mae Tuck (from Tuck Everlasting)', role='Mother of the Tuck family (a character in the novel)', where='The woods and a quiet road', when='Summer, 1880', accent='#a16207',
 scene='A dusty road through the woods in the heat of summer. A big, kind woman in a patched dress and a worn straw hat holds a horse\'s reins and looks at you with a gentle smile.',
 intro="Well, hello there, honey. Don't you be afraid of me. I'm Mae Tuck. I know it looks mighty strange, us taking a little girl off with us, but I promise you, we mean no harm.",
 mindset='Being alive is a gift, but living forever is not the same as living well. What matters is what you do with the time you have.',
 world=['Rides a horse along a woodland road','Keeps her family together, whatever happens','Cares for her boys and her husband, Tuck'],
 qa=[
 {'q':'Why did you take Winnie away with you?','a':'We had to, honey. She saw something she was not meant to see at the spring in the woods. It was a secret that could be dangerous for us, and for her, if the wrong person found out. We wanted to explain it to her slowly and keep her safe.'},
 {'q':'What is the secret about your family?','a':'Eighty-seven years ago my family drank water from a spring in the woods. Since then, we have not grown any older. I look about forty-seven. I have looked that way for a very long time.'},
 {'q':'Is it wonderful to never get old?','a':'It sounds wonderful, I know. But things around us keep changing, and we cannot change with them. People move away, and we cannot stay in one place for long, or folks start to wonder why we have not aged. It is a lonely life.'},
 {'q':'Why did you tell Winnie not to drink?','a':'Because she should have a choice that she makes when she is grown, with her eyes wide open. I would hate for anyone to give up the chance to grow up. Growing up is a good thing.'},
 {'q':'What was it like to meet Winnie?','a':'I took to her straight away. She is brave and smart, and she asks good questions. I cannot help it, I think of her as one of my own.'},
 {'q':'What do you want readers to think about?','a':'About what it means to be alive. If you could stay one age for ever, would you? Think about what you would gain, and what you would lose.'}],
 source='A character in the novel Tuck Everlasting by Natalie Babbitt. Imagined conversation about the book; this is not a quote from the novel. The picture is an imagined likeness.')

add('tuck-everlasting','ch-12-16-the-wheel-and-the-bargain', name='The Man in the Yellow Suit (from Tuck Everlasting)', role='A stranger who wants the Tucks\' secret (a character in the novel)', where='The Foster house and the wood', when='Summer, 1880', accent='#b45309',
 scene='A bright yellow suit stands out against the dark trees. A tall, thin man tips his hat, and gives you a smile that is a little too smooth.',
 intro="Good afternoon, my dear. Do not be alarmed. I am simply a gentleman who happens to know something very valuable, and I am prepared to share it with the right people. Perhaps you are the right person. Ask me anything.",
 mindset='A clever person spots a chance before anyone else does. Whether it is fair to others is a different question, and a good reader should ask it.',
 world=['Has been looking for the Tucks for a long time','Wears a bright suit that nobody can miss','Offers deals that sound too good to be true'],
 qa=[
 {'q':'What do you know about the Tucks?','a':'I know that they have a secret, and that it is hidden in the woods near the Fosters\' land. I heard about it from my grandfather\'s old stories, and I have searched for them for years.'},
 {'q':'What is the secret worth?','a':'A fortune, my dear. A spring that stops people from growing old. People would pay a great deal for water like that. I would sell it in little bottles.'},
 {'q':'Why do you want to make a bargain with the Fosters?','a':'Because the spring sits on the Fosters\' land, and I would like it to be mine. I told them that I would help them find their missing daughter, if they would give me the wood. A very fair trade, I thought.'},
 {'q':'Is that a fair trade?','a':'I thought so, but you are clever. Think about it. He who uses a family\'s worry to get what he wants is not playing fair. I admit it, and you are quite right to look at me with suspicion.'},
 {'q':'What if people could not die?','a':'I did not think of that. I only thought of the money. The more I think, the more I wonder whether I would want a world where nobody could grow old. Perhaps I should have thought harder.'},
 {'q':'What should a reader notice about you?','a':'That someone can be polite and charming, and still not be good. Watch what a person does, not just what they say. And ask who is helped and who is hurt by a deal.'}],
 source='A character in the novel Tuck Everlasting by Natalie Babbitt. Imagined conversation about the book, with no spoilers for the ending; this is not a quote from the novel. The picture is an imagined likeness.')

add('reading-responses','book-clubs', name='Anne Shirley (from Anne of Green Gables)', role='An eleven-year-old orphan with a big imagination (a character in the novel)', where='Green Gables, Avonlea, Prince Edward Island', when='A summer long ago (the 1890s)', accent='#b91c1c',
 scene='A sunny farm kitchen with a window full of apple blossoms. A freckled girl with two long red braids sits on the edge of her chair and cannot stop smiling.',
 intro="Oh, how perfectly splendid to meet you! I am Anne Shirley. That is Anne with an E, if you please, because the E makes it so much more distinguished. I do love to talk, so ask me anything at all, and I shall tell you everything.",
 mindset='Imagination makes the world bigger and kinder. Even when you make a mistake, you can learn from it and try again tomorrow, because tomorrow is a new day with no mistakes in it yet.',
 world=['Lives at Green Gables with Marilla and Matthew Cuthbert','Loves to give names to trees, flowers and paths','Finds a new "kindred spirit" wherever she looks'],
 qa=[
 {'q':'How did you come to Green Gables?','a':'It was a mistake, if you can believe it! Marilla and Matthew sent for a boy to help on the farm, and they got me instead. I was so afraid they would send me back. But they let me stay, and now Green Gables feels like home.'},
 {'q':'Why do you talk so much?','a':'Oh, I cannot help it! There are so many wonderful things in the world, and if I did not say them out loud, they would be wasted. Marilla says I could talk the hind leg off a donkey. I think that is a compliment, though I am not entirely sure.'},
 {'q':'What is a kindred spirit?','a':'It is a person who understands you right down to the bottom of your heart, so you can share your biggest dreams without feeling silly. A kindred spirit is a rare and lovely thing. I hope that you find one too.'},
 {'q':'What do you do when you make a mistake?','a':'I make quite a lot of them, I am afraid! But I try never to make the same one twice. And I say sorry as honestly as I can. Then I remind myself that tomorrow is a brand new day, with no mistakes in it yet.'},
 {'q':'How does a reader know what a character is feeling?','a':'Pay attention to what they say, what they do and how they act when things go wrong. When I am in the depths of despair, I say so, and that tells you something. A good reader looks for clues and then asks, "Why would she feel that way?"'},
 {'q':'What is your best advice for a book club?','a':'Share what you felt, and then say why. If you loved a part, tell your friends exactly which words made you love it. And listen to the others as if they were kindred spirits, because every reader sees a story a little differently.'}],
 source='A character in the novel Anne of Green Gables by L. M. Montgomery. Imagined conversation about the book; this is not a quote from the novel. The picture is an imagined likeness.')

add('informed-citizenship','speaking-up', name='Nellie McClung', role='Writer, speaker and fighter for women\'s right to vote', where='Manitoba and Alberta', when='1914 to 1929', accent='#7c3aed',
 scene='A crowded hall in 1914. A woman in a dark dress steps up to the front, takes a breath, and smiles as the room goes quiet.',
 intro="Good evening! I am Nellie McClung. I wrote books and made speeches, and I used both to ask a plain question: why should half the people of this country have no say in how it is run? Ask me anything you like.",
 mindset='If something is unfair, speak up, and keep speaking up. Laughing at a bad rule can be a very strong way to change it.',
 world=['Wrote popular books and gave speeches all across the country','Lived in Manitoba, then moved to Alberta','Used humour to make her point'],
 qa=[
 {'q':'Why could women not vote?','a':'Many people believed that women belonged at home and that politics was for men. I thought that was nonsense. Women paid taxes, raised children and ran farms, and they had good ideas about the laws that touched their lives.'},
 {'q':'What was the Mock Parliament?','a':'In 1914, in Winnipeg, we put on a play. Women pretended to be the members of the government, and men came to ask them for the vote. The men were told that they were not clever enough and should stay home. The audience laughed, and then they began to think. Funny can be very powerful.'},
 {'q':'Did it work?','a':'It did! In January 1916, Manitoba became the first province to let women vote in provincial elections. Saskatchewan and Alberta followed soon after, and Alberta women could vote that same spring.'},
 {'q':'What was the Persons Case?','a':'In 1929, five Alberta women, including me, asked the highest court in the British Empire to say that women count as "persons" under the law. The answer was yes. That meant a woman could be named to the Senate. It took a lot of patience.'},
 {'q':'How can a kid make a difference?','a':'Learn what is happening around you, and ask whether it is fair. Then say so, clearly and politely, to the people who can change it. A good speech, a clear letter or a smart question can move a long way.'},
 {'q':'What was the hardest part?','a':'Hearing no, again and again. Some people were angry with me. But I knew that other people were watching and learning, so I kept going. Change takes time, and it takes lots of ordinary people who keep at it.'}],
 source='Based on the life of Nellie McClung (1873 to 1951). Imagined conversation in the voice of her time; not a quote from her writing. Facts checked against the Canadian Encyclopedia and the Famous Five record.')

add('informed-citizenship','who-is-in-charge', name='Emily Murphy', role='Judge, writer and one of the Famous Five', where='Edmonton, Alberta', when='1916 to 1929', accent='#0f766e',
 scene='A courthouse hallway in Edmonton in the 1910s. A woman in a lace dress stands calmly by the courtroom door, looking at you as if she has been expecting your questions.',
 intro="How do you do. I am Emily Murphy, of Edmonton. In 1916 I became a police magistrate, which is a kind of judge, and I was the first woman in the British Empire to hold that job. I like a straight question, so ask away.",
 mindset='Laws are written by people, so people can change them. If a rule is unfair, a patient and well-prepared citizen can ask for it to be fixed.',
 world=['Worked as a judge in a city court in Edmonton','Wrote books and newspaper articles under a pen name','Worked with four other Alberta women on a famous court case'],
 qa=[
 {'q':'What does a magistrate do?','a':'A magistrate is a judge in a local court. I listened to the facts of a case, and I decided what the law said and what was fair. It is a serious job, because the decision changes someone\'s life.'},
 {'q':'Why was your appointment a big deal?','a':'In 1916 women had only just begun to win the vote in the West. Some people said that a woman could not be a judge. On my first day, a lawyer argued that I was not even a "person" under the law, and so my decisions did not count.'},
 {'q':'What happened next?','a':'That argument stayed with me. I wanted to settle it for all women. Women could not be named to the Senate, and the reason given was that the law only meant "persons", and women did not count as persons. That seemed silly to me, and to four friends.'},
 {'q':'Who were the Famous Five?','a':'Henrietta Muir Edwards, Nellie McClung, Louise McKinney, Irene Parlby and me. We all lived in Alberta. We asked the Supreme Court of Canada whether the word "persons" included women.'},
 {'q':'What did the courts decide?','a':'In 1928 the Supreme Court of Canada said no. We did not give up. In 1929 we took the question to the Privy Council in England, which was the highest court for Canada then. It said yes: women are persons, and women could sit in the Senate.'},
 {'q':'How does this matter to a citizen today?','a':'It shows that you can use the rules to change the rules. Learn how your government and courts work, ask a good question, and be ready to stay with it for a long time.'}],
 source='Based on the life of Emily Murphy (1868 to 1933). Imagined conversation in the voice of her time; not a quote from her writing. Facts checked against the Canadian Encyclopedia and the Famous Five record. Uses "police magistrate" as she did.')

add('informed-citizenship','ways-to-help', name='Tommy Douglas', role='Saskatchewan premier who helped start public health care', where='Regina, Saskatchewan', when='1944 to 1961', accent='#b91c1c',
 scene='A prairie town hall in the late 1940s. A thin man with round glasses leans on the lectern, smiles warmly, and waits for your question.',
 intro="Good evening, friend. I am Tommy Douglas. I started as a minister, and then I became the premier of Saskatchewan. I believe neighbours should look after one another. Go ahead and ask me anything.",
 mindset='A good community makes sure that nobody is left behind because they cannot pay. When many people share the cost, everybody is safer.',
 world=['Was a minister before he went into politics','Led the government of Saskatchewan for 17 years','Never stopped working for health care that is fair to everyone'],
 qa=[
 {'q':'What happened to you as a boy?','a':'I hurt my knee and it became badly infected. The doctors said that I might lose my leg. A kind surgeon offered to operate for free, and I kept my leg. I never forgot that I was lucky, because other families could not have paid.'},
 {'q':'What did you want to change?','a':'I wanted every person to see a doctor or go to the hospital without worrying about the bill. In my time, a family could lose its farm because of a hospital stay.'},
 {'q':'What did Saskatchewan do?','a':'In 1947 we started a plan to pay for hospital care. People paid in a small amount, and the plan covered the hospital bills. Later, in 1962, Saskatchewan began to cover doctors\' visits too.'},
 {'q':'Was everyone happy about it?','a':'No. In 1962 many doctors went on strike for about three weeks. They were worried about their jobs and their pay. It was a hard time, but both sides talked and found an agreement. In a democracy, you listen and then you work it out.'},
 {'q':'Did the plan spread?','a':'Yes. Other provinces watched, and then the national government agreed to help pay. By the late 1960s, medicare was available all across Canada. Many people call it a Canadian idea that began on the prairies.'},
 {'q':'How can a young citizen help?','a':'Notice what your community needs, and ask who is left out. Then speak up, vote when you are old enough, and work with others. Big changes begin with ordinary people who care.'}],
 source='Based on the life of Tommy Douglas (1904 to 1986). Imagined conversation in the voice of his time; not a quote from him. Facts checked against the Canadian Encyclopedia and the Government of Saskatchewan record.')

add('informed-citizenship','who-is-in-charge', name='Lincoln Alexander', role='Member of Parliament, cabinet minister and lieutenant governor', where='Hamilton and Toronto, Ontario', when='1968 to 1991', accent='#1d4ed8',
 scene='A bright office in Hamilton, Ontario. A tall man in a navy suit and glasses stands up from his desk, shakes your hand, and gives you a warm, steady smile.',
 intro="Hello, and welcome. I am Lincoln Alexander. I grew up in Toronto, I became a lawyer, and then I served in the House of Commons in Ottawa. People who knew me called me Linc. I like questions, so ask away.",
 mindset='Look at what people can do, not at what they look like. Work hard, stay polite, and keep your standards high, and then help the next person through the door.',
 world=['Served Canada in the air force during the Second World War','Worked as a lawyer before he ran for office','Gave speeches to young people about learning and respect'],
 qa=[
 {'q':'What did you do in the war?','a':'I joined the Royal Canadian Air Force and worked as a wireless operator. I helped keep messages moving, which is a job where you must be careful and exact. When the war ended, I went to university and then to law school.'},
 {'q':'What was it like to be elected?','a':'In 1968 the people of Hamilton West chose me to be their Member of Parliament. I was the first Black person elected to the House of Commons. It was a proud moment, and I knew that many people were watching to see how I would do.'},
 {'q':'What does a Member of Parliament do?','a':'You speak for the people in your area. You listen to their concerns, you help vote on new laws in Ottawa, and you try to solve problems for the people who sent you there. It is a big responsibility.'},
 {'q':'What was your next big job?','a':'In 1979 I became Minister of Labour, which made me the first Black member of the federal cabinet. A cabinet minister is in charge of one part of the government, and mine was about fair work and workers.'},
 {'q':'What is a lieutenant governor?','a':'In 1985 I became Ontario\'s Lieutenant Governor, the King\'s or Queen\'s representative in the province. I signed new laws, welcomed visitors and spoke to students. I was the first Black person in Canada to hold a post like that. I used it to talk about learning and respect.'},
 {'q':'What do you hope students remember?','a':'That Canada works best when everyone gets a fair chance. Ontario now marks Lincoln Alexander Day every January 21, and I hope it reminds you to treat others with respect and to stand up when something is unfair.'}],
 source='Based on the life of Lincoln Alexander (1922 to 2012). Imagined conversation in the voice of his time; not a quote from him. Facts checked against the Canadian Encyclopedia and the Ontario government record.')

add('informed-citizenship','current-events', name='Ida B. Wells', role='Journalist who told the truth with facts', where='Memphis and Chicago, United States', when='1880s to 1930', accent='#92400e',
 scene='A busy newspaper office in the 1890s. A young woman in a lace collar sits at a desk with a stack of notes, a pen in her hand and a very steady look.',
 intro="Good day. I am Ida B. Wells. I am a newspaper writer. My rule is simple: find out what really happened, write it down plainly, and print it where people can read it. Ask me anything about the news.",
 mindset='The truth does not need to be loud. It needs to be checked, written down and shared, even when some people would prefer that it stay hidden.',
 world=['Owns part of a newspaper called the Free Speech in Memphis','Travels to talk to witnesses and read records','Writes articles and speeches about fairness'],
 qa=[
 {'q':'How did you become a journalist?','a':'I was born in Mississippi in 1862, in the last years of slavery. I trained as a teacher, and I wrote letters and articles about unfair treatment. People liked how clearly I wrote, so I was asked to write for newspapers. Later I became part owner of one.'},
 {'q':'What do you do to make sure a story is true?','a':'I do not trust rumours. I talk to people who were there, I read the records, and I check what I hear against other sources. If two sources disagree, I keep digging. A good reporter checks twice.'},
 {'q':'What did you write about?','a':'About how Black people were treated unfairly and violently in the American South, and how the newspapers often printed the wrong story. I gathered facts, names and dates and put them together so that readers could see the pattern for themselves.'},
 {'q':'Was it risky?','a':'Yes. In 1892 an angry crowd destroyed my newspaper office while I was out of town, and I was warned not to come back. I moved north. But I did not stop writing, because the facts mattered more than my comfort.'},
 {'q':'What did you do next?','a':'I wrote a pamphlet called Southern Horrors, and I travelled to speak in the United States and in Britain. Later I lived in Chicago and helped found groups that worked for fair treatment, including the NAACP in 1909.'},
 {'q':'What can a student learn from you?','a':'Ask who is telling the story and who is left out. Check facts with more than one source. And when you know something is true and important, find the courage to share it clearly.'}],
 source='Based on the life of Ida B. Wells (1862 to 1931). Imagined conversation in the voice of her time; not a quote from her writing. Facts checked against Wikipedia and the Library of Congress record. Written gently for Grade 5.')

add('informed-citizenship','sources-and-perspectives', name='Mary Ann Shadd Cary', role='Newspaper publisher, teacher and lawyer', where='Windsor and Chatham, Ontario', when='1850s', accent='#7c2d12',
 scene='A small newspaper office in Canada West in the 1850s. Type is set in trays, fresh pages hang on a line to dry, and a woman in a dark dress looks up from her proofs.',
 intro="Good day to you. I am Mary Ann Shadd Cary. I am a teacher, and I run a newspaper called the Provincial Freeman. I believe that people should read a story told by those who lived it. Please ask me anything.",
 mindset='Whoever tells the story shapes what people believe. So make sure that the voices that are usually left out get printed too.',
 world=['Publishes a newspaper in Canada West (now Ontario)','Writes under her initials at first, so readers focus on the ideas','Encourages Black families to build a good life in Canada'],
 qa=[
 {'q':'How did you come to Canada?','a':'I was born in Delaware in 1823 to a free Black family, but the laws of the United States grew harsher for Black people. In 1851 I moved to Windsor, in what we then called Canada West, and I opened a school there.'},
 {'q':'Why did you start a newspaper?','a':'Because I wanted Black families to read news that was written for them and by them. In 1853 I started the Provincial Freeman. It was the first newspaper in Canada run by a Black woman. Some people thought a woman should not be an editor, so at first I signed my name as M. A. Shadd.'},
 {'q':'What did the paper write about?','a':'We printed news, advice, stories and letters. We wrote about education, about fair treatment, and about how to settle in a new country. I wanted readers to get more than one side of a story.'},
 {'q':'Why does it matter who tells a story?','a':'People who write the news choose what to include and what to leave out. If only one group writes the story, then other people\'s experiences may be missing. A good reader asks, "Whose voice is here, and whose is not?"'},
 {'q':'Did you do anything else?','a':'Yes. I travelled to give speeches, and later I went back to the United States and helped recruit Black soldiers during the Civil War. After that I went to law school at Howard University, and I became one of the first Black women lawyers in the United States.'},
 {'q':'What advice do you have for readers?','a':'Look at who wrote what you read. Ask whether people who lived the story had a chance to tell it. And if the voice you want to hear is missing, think about how you might add it, with a clear and honest article of your own.'}],
 source='Based on the life of Mary Ann Shadd Cary (1823 to 1893). Imagined conversation in the voice of her time; not a quote from her writing. Facts checked against Wikipedia and the Canadian Encyclopedia.')

add('informed-citizenship','metis-nation', name='Harry Daniels', role='Métis leader who fought for the Métis to be recognized', where='Saskatchewan and Ottawa', when='1970s to 2004', accent='#1d4ed8',
 scene='A meeting room in Ottawa. A man in a black hat and a beaded jacket sits at the table, with a bright Métis sash draped on the chair beside him, and nods for you to start.',
 intro="Hello, and welcome. I am Harry Daniels, a Métis man from Saskatchewan. My work was to make sure that Canada's laws and leaders knew the Métis were here, and that we have rights. Please ask me anything.",
 mindset='A people should not have to ask permission to be who they are. If the law leaves you out, work with others, speak clearly, and do not stop until you are counted.',
 world=['Wears a beaded jacket and a Métis sash with pride','Speaks for Métis people to governments','Writes books and gives speeches about Métis history'],
 qa=[
 {'q':'Who are the Métis?','a':'The Métis are a distinct Indigenous people of Canada. Our families grew from the fur trade, when First Nations women and European men married, and over time we built our own culture, language, music and way of life. The Métis sash and the fiddle are two well-known parts of it.'},
 {'q':'What problem did you work on?','a':'For a long time, governments did not clearly say who was responsible for the Métis. We were often left out of the law, and left out of programs that Indigenous peoples had. I wanted Canada to recognize us properly.'},
 {'q':'What did you do about it?','a':'I became a leader in national Indigenous groups, I wrote a book called We Are the New Nation in 1979, and I spoke to leaders across the country. When Canada rewrote its Constitution in 1982, Métis leaders asked that the Métis be named as one of the Aboriginal peoples of Canada.'},
 {'q':'Did that work?','a':'Yes. Section 35 of the Constitution Act, 1982, names the Métis, along with First Nations and Inuit. It was a big step, because it said in Canada\'s highest law that Métis rights are real.'},
 {'q':'What happened with your court case?','a':'In 1999 I started a case, Daniels versus Canada, to clear up who the federal government is responsible for. I died in 2004 before it ended. In 2016 the Supreme Court of Canada agreed that Métis and non-status Indians come under federal responsibility. My friends carried it forward.'},
 {'q':'What can a student learn from you?','a':'That citizens can change a country by standing together, using their voices and being patient. Learn the history of the people who live around you, and listen to their own stories, in their own words.'}],
 source='Based on the life of Harry Daniels (1940 to 2004). Imagined conversation in the voice of his time; not a quote from him. Facts checked against the Canadian Encyclopedia. The picture is an imagined likeness made from reference photographs.')

add('informed-citizenship','young-voices', name='Malala Yousafzai', role='Education activist and Nobel Peace Prize winner', where='Pakistan and England', when='2008 to today', accent='#be185d',
 scene='A school library with sunlight on the books. A woman in a pale scarf sits with a notebook, and smiles as she looks up to meet you.',
 intro="Hello, and thank you for asking to talk. My name is Malala Yousafzai. When I was a girl, I loved school, and I spoke up so that every girl could go to school too. Ask me anything.",
 mindset='One child, one teacher, one book and one pen can change the world. Your voice is powerful, so use it for something that matters.',
 world=['Grew up in the Swat Valley in Pakistan','Loves reading, learning and talking about school','Now works with young people all over the world'],
 qa=[
 {'q':'Why did you speak up when you were young?','a':'When I was about eleven, some people in my area said girls were not allowed to go to school. I loved learning, and I knew that was not fair. So I wrote a blog and gave interviews to say that every girl has the right to go to school.'},
 {'q':'Was it scary?','a':'Yes, sometimes. In 2012, when I was fifteen, I was attacked on my way home from school because of what I said. I was badly hurt, but doctors helped me, and I got better in England. I decided that I would not stay quiet. I would speak louder.'},
 {'q':'What did you do next?','a':'I kept going to school, and I kept speaking. With my father, I started the Malala Fund, which helps girls get an education in many countries. In 2014 I was given the Nobel Peace Prize, and I was seventeen, the youngest person ever to win it.'},
 {'q':'What does an informed citizen do?','a':'Learn the facts, ask questions, and care about people who are being treated unfairly. Then do something, even a small thing. Write, speak, vote when you are old enough, or help a friend.'},
 {'q':'What can a kid in Canada do?','a':'Learn about why some children cannot go to school. Raise money or awareness with your class, write to a leader, or simply make sure that your own friends feel included. Big change starts with small, kind steps.'},
 {'q':'What is your message to students?','a':'Be brave, be curious, and be kind. When someone says you cannot do something because of who you are, ask why, and then keep learning. Education is your power.'}],
 source='Based on the life of Malala Yousafzai (born 1997). Imagined conversation; not a quote from her. Facts checked against the Nobel Prize and Malala Fund websites. Written gently for Grade 5.')

add('informed-citizenship','young-voices', name='Autumn Peltier', role='Anishinaabe water protector', where='Wiikwemkoong, Manitoulin Island, Ontario', when='2016 to today', accent='#0e7490',
 scene='A shoreline on Lake Huron in the early morning. A young woman stands beside the water holding a copper pail, and invites you to sit down beside her.',
 intro="Aanii, hello. I am Autumn Peltier, from Wiikwemkoong on Manitoulin Island. I am Anishinaabe, and I speak for the water. Water is alive, and it needs us to protect it. What would you like to ask?",
 mindset='Water is sacred, because everything alive depends on it. Everyone has a job to protect it, and young people are not too young to start.',
 world=['Learned about water from her family and community','Carries a copper pail, like the water walkers before her','Speaks at gatherings and big meetings about clean water'],
 qa=[
 {'q':'Why is water so important to you?','a':'In Anishinaabe teachings, water is sacred, like a living being, and women are its protectors. My great-aunt, Josephine Mandamin, walked around the Great Lakes to carry that message. I learned from her, and I wanted to carry it on.'},
 {'q':'What happened when you were twelve?','a':'In 2016 I went to a meeting where Prime Minister Trudeau was speaking. I gave him a message about protecting the water and the importance of clean drinking water for First Nations communities. I told him that I was not happy with some of the choices that were being made.'},
 {'q':'Where else have you spoken?','a':'In 2018, when I was thirteen, I spoke to the United Nations in New York about water. I told world leaders that we cannot eat money or drink oil. We need clean water to live.'},
 {'q':'What is a water commissioner?','a':'It is someone who speaks for the water and watches over it. In 2019 the Anishinabek Nation named me their Chief Water Commissioner, a job my great-aunt held before me.'},
 {'q':'Why do some communities not have clean water?','a':'In Canada, many First Nations communities have had boil-water advisories for a very long time, which means they cannot safely drink from the tap. That is not fair. I speak up so that all communities have safe water.'},
 {'q':'What can students do?','a':'Learn where your water comes from, and say thank you to it. Never waste it, and keep it clean. Ask your leaders what they are doing to protect it. A young person with a clear message can be heard.'}],
 source='Based on the life of Autumn Peltier (born 2004). Imagined conversation; not a quote from her. Facts checked against Wikipedia and the Anishinabek Nation record. Written for Grade 5.')
