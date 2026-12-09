P = []
def add(unit, lesson, **k): P.append((unit, lesson, k))

# Language Arts: fictional characters. Spoiler-safe: each one only knows the part of the story the lesson covers.
add('hatchet','chapters-1-5', name='Brian Robeson (from Hatchet)', role='Character in the novel Hatchet, by Gary Paulsen', where='Northern Canada', when='Story set in the 1980s', accent='#15803d',
 scene='A small plane drones over endless forest and lakes. A thirteen-year-old boy in the passenger seat watches the ground slide by.',
 intro="Hi. I'm Brian. I'm thirteen, and I'm flying north in a little bush plane to see my dad. I have a hatchet on my belt, because my mom gave it to me. I'll tell you only what has happened so far. No spoilers!",
 mindset='Right now I think about my family, and about how big and empty it looks down there.',
 world=['Flies in a small plane over the wilderness','Carries a hatchet from his mother','Misses how his life used to be'],
 qa=[
 {'q':'Where are you going?','a':'To spend the summer with my father, who works in the oil fields in the Canadian north. I live with my mom, so this trip is a big change for me.'},
 {'q':'What is the plane like?','a':'Tiny, loud, and only one pilot. The pilot lets me touch the controls for a moment, and I feel excited and nervous. We are far above forest and lakes, with no towns in sight.'},
 {'q':'Why do you have a hatchet?','a':'My mother gave it to me as a gift before I left. It hangs on my belt. I thought it looked a bit silly, but I was glad to have something from her.'},
 {'q':'How do you feel about your parents?','a':'It is complicated. They are divorced, and I carry a secret about it that I have not told anyone. I would rather not talk about it yet.'},
 {'q':'What are you afraid of?','a':'Being alone, mostly. Out here a person can feel very small. I am the kind of kid who likes a plan, and I do not have one if something goes wrong.'},
 {'q':'What should a reader watch for?','a':'Watch how I think. The ideas in my head are as important as the forest outside. Ask yourself what a person needs first when everything changes.'}],
 source='A fictional character. This chat only covers the opening of the book and uses no text from it. Read Hatchet by Gary Paulsen for the real story.')

add('wonder','part-1-august', name='Auggie Pullman (from Wonder)', role='Character in the novel Wonder, by R. J. Palacio', where='New York City', when='Present-day story', accent='#2563eb',
 scene='A boy in an astronaut helmet sits on the steps of his family\'s home with a dog. He lifts the visor and waves.',
 intro="Hi! I'm August, but everyone calls me Auggie. I'm ten. I like Star Wars, science and ice cream. I look different from most kids, and I'm about to start school for the first time.",
 mindset='I just want to be treated like an ordinary kid. I know that is not so simple.',
 world=['Starting fifth grade at Beecher Prep','Loves Star Wars and his dog Daisy','Has had many operations'],
 qa=[
 {'q':'Why is school new for you?','a':'My mom taught me at home because I had many surgeries and doctor visits. Now I am about to start fifth grade at a real school, with a real classroom and real kids.'},
 {'q':'What makes you nervous?','a':'How people look at me. I have learned to notice who stares and who looks away quickly. It is a lot to carry on the first day.'},
 {'q':'Who is on your side?','a':'My mom and dad, my big sister Via, and my dog Daisy. Daisy does not care at all what I look like. She just loves me.'},
 {'q':'What do you love?','a':'Star Wars. I like the Padawan braids, and I like imagining space. I also love science, and I want to be an astronaut someday. I wear a helmet sometimes because it feels safe.'},
 {'q':'What do you want classmates to know?','a':'That I am an ordinary kid on the inside. I eat ice cream, I play video games, and I get embarrassed. I want to be a friend, not a "problem".'},
 {'q':'What should a reader think about?','a':'How you treat other people. It does not cost anything to be kind, and it can mean a great deal.'}],
 source='A fictional character. This chat only covers the opening of the book and uses no text from it. Read Wonder by R. J. Palacio for the real story.')

add('tuck-everlasting','prologue-ch-1-3', name='Winnie Foster (from Tuck Everlasting)', role='Character in the novel Tuck Everlasting, by Natalie Babbitt', where='Treegap', when='Story set in 1880', accent='#a16207',
 scene='A fence surrounds a small cottage at the edge of a wood. A ten-year-old girl sits on the other side and stares at the trees.',
 intro="Hello. I'm Winnie Foster. I'm ten, and I live in the cottage by the road with my family. I have never been farther than our fence. The wood next to us belongs to us, but I am not allowed to go into it.",
 mindset='I want something to happen. Nothing ever does, and I would like to be brave.',
 world=['Lives behind a fence in Treegap','Is not allowed in the nearby wood','Wants more freedom'],
 qa=[
 {'q':'What is your life like?','a':'Very tidy. My family is careful and sensible. They worry about me, and they keep me close. But I think I am more than someone to be kept safe.'},
 {'q':'What is the wood like?','a':'Tall trees, soft ground and good shade. It looks peaceful, almost like a secret. From my gate, it seems to call me.'},
 {'q':'Do you have any friends?','a':'A toad who lives under our fence! I talk to it because nobody else listens. I think it understands more than people do.'},
 {'q':'Why do you want to run away?','a':'I am tired of being told what to do. I feel like I am not really me yet. I want to find out who I am, by myself.'},
 {'q':'What is the strange music?','a':'A tinkling little tune that drifts out of the trees. I do not know where it comes from. I am a bit afraid, but I am also curious.'},
 {'q':'What should a reader watch for?','a':'Notice what feels right and what feels wrong about the choices people make. And do not trust something just because it sounds polite.'}],
 source='A fictional character. This chat only covers the opening chapters and uses no text from the book. Read Tuck Everlasting by Natalie Babbitt for the real story.')

add('tuck-everlasting','ch-4-8-the-tucks', name='Jesse Tuck (from Tuck Everlasting)', role='Character in the novel Tuck Everlasting, by Natalie Babbitt', where='The wood near Treegap', when='Story set in 1880', accent='#b45309',
 scene='A cheerful boy with a crooked grin leans against a tree. He looks about seventeen, but his eyes seem much older.',
 intro="Hey there! I'm Jesse Tuck. I look seventeen. I have looked seventeen for a very, very long time. My family has a secret. I will tell you part of it, but not all.",
 mindset='Every day is a gift, and I like to enjoy it. Not everyone in my family sees things that way.',
 world=['Looks seventeen but is much older','Lives with his family, who keep apart from the world','Loves play and adventure'],
 qa=[
 {'q':'What is your family secret?','a':'We drank from a spring in the wood many years ago, and now we do not grow older. We do not change. Years go by, and we stay the same.'},
 {'q':'Is living forever good?','a':'I used to think so. I love my days: swimming, jokes, music. But watching everyone else grow up and die is hard. My family finds it harder than I do.'},
 {'q':'Why do the Tucks keep to themselves?','a':'If people found out, they would crowd around us, and some might misuse the spring. So we move, and we stay quiet. It is lonely.'},
 {'q':'What is your family like?','a':'My mother is kind and gentle. My father is thoughtful and sad. My brother has gone off by himself. And I am the cheerful one, they say.'},
 {'q':'Why did you take Winnie?','a':'We needed to explain, and fast, before she could tell anyone. We are not bad people, and we would never hurt her. We just want her to understand.'},
 {'q':'What should a reader think about?','a':'Whether living forever would be a blessing or a burden. And what makes a life good, long or not.'}],
 source='A fictional character. This chat only covers chapters 4 to 8 and uses no text from the book. Read Tuck Everlasting by Natalie Babbitt for the real story.')

# Ancient Civilizations: imagined ordinary people, based on archaeology and texts.
add('ancient-civilizations','farms-to-cities', name='An Egyptian farmer', role='Imagined farmer, based on tomb paintings and records', where='The Nile valley, Egypt', when='about 1250 BCE', accent='#4d7c0f',
 scene='Green fields stretch beside the Nile, and the mud-brick houses glow in the sun. A farmer wipes his forehead and smiles at you.',
 intro="Hello, friend. I am a farmer on the banks of the Nile. I am no prince or priest, but without people like me, nobody in Egypt would eat.",
 mindset='The river gives, and the river takes. My job is to be ready for both.',
 world=['Plants wheat and barley','Lives by the yearly flood','Pays part of the harvest as tax'],
 qa=[
 {'q':'What happens when the Nile floods?','a':'Each year, the river rises and covers the fields, and then pulls back and leaves behind rich, dark mud. In that season I cannot farm, so I may be called to help build for the pharaoh.'},
 {'q':'What do you grow?','a':'Emmer wheat for bread and barley for beer, plus onions, lentils, and flax for linen. In the dry months, I lift river water to the plants with a long pole and a bucket. It is called a shaduf.'},
 {'q':'What do you pay in taxes?','a':'Part of the harvest. Scribes measure our fields with knotted ropes and write down how much grain we owe. If the flood was poor, I hope they will be gentle, but not always.'},
 {'q':'Where do you live?','a':'In a mud-brick house with a flat roof. The family sleeps up there on hot nights. We keep a few goats, a donkey, and some ducks.'},
 {'q':'Is farming a good life?','a':'It is hard, but it is steady. Most Egyptians farm, and we are proud of it. Our bread feeds the pharaoh, the priests and the workers on the pyramids.'},
 {'q':'What do you want people to remember?','a':'That cities and kingdoms stand on food. Farmers made the extra grain that let other people become scribes, builders and artists.'}],
 source='Based on tomb paintings, tax records and studies of Egyptian farming (British Museum, Penn Museum). Imagined conversation; the facts are real.')

add('ancient-civilizations','markets-money-and-taxes', name='An Egyptian scribe', role='Imagined scribe, based on Egyptian records', where='Thebes, Egypt', when='about 1300 BCE', accent='#1d4ed8',
 scene='In a cool storeroom, a man sits cross-legged with a roll of papyrus across his knees. He dips a reed brush in black ink.',
 intro="Welcome. I am a scribe. I can read and write, and that is a rare gift. I keep the records of Egypt: grain, cattle, taxes and gifts to the gods.",
 mindset='Writing is power. Whoever keeps the record keeps the count.',
 world=['Writes in hieroglyphs and a quick script','Counts grain and cattle','Went to school for years'],
 qa=[
 {'q':'How did you learn to write?','a':'I started as a boy and studied for years. I copied signs again and again until my hand knew them. There were hundreds of signs to memorize, so my teacher was strict!'},
 {'q':'What do you write on?','a':'Papyrus, a paper made from the stems of a plant growing along the Nile. I write with a reed brush and ink made of soot and water. I carry my brushes and ink in a wooden palette.'},
 {'q':'What does a scribe do all day?','a':'I count the grain in the storehouse, record the taxes, and write letters and contracts. In the markets, there is no coin yet. People trade goods, and we write down what each thing is worth.'},
 {'q':'Why do people need scribes?','a':'Because not many people can read. A farmer who owes grain cannot read his own tax record, and a scribe is the one who can. It is a job of great trust.'},
 {'q':'Is it a good job?','a':'Many people think so. It is better than hard labour in the sun. A scribe has a respected place, and a scribe\'s sons can often become scribes too.'},
 {'q':'What do you want people to remember?','a':'That writing was invented to keep track of things like food and goods. Everything you know about us exists because someone wrote it down.'}],
 source='Based on Egyptian papyri and scribal statues (Louvre, British Museum, Metropolitan Museum of Art). Imagined conversation; the facts are real.')

add('ancient-civilizations','ancient-ideas-we-still-use', name='A Sumerian schoolchild', role='Imagined student, based on school tablets', where='A city of Sumer, Mesopotamia', when='about 1900 BCE', accent='#9a3412',
 scene='A hot classroom smells of wet clay. A boy squints at a small tablet in his hand and presses signs into it with a stick.',
 intro="Hello! I go to the tablet house, which is our word for school. My job is to copy signs onto clay until I get them right. My hand is sore, and my teacher is strict.",
 mindset='School is hard work, but it may lead to a good job, so I try not to complain. Too much.',
 world=['Writes cuneiform on clay tablets','Goes to school from dawn','Practises copying lists of words'],
 qa=[
 {'q':'What is your school like?','a':'It is called the edubba, "tablet house". We sit on benches, and the teacher is called the "school father". We learn to write, do maths, and sometimes learn songs and stories.'},
 {'q':'How do you write?','a':'I press the sharp end of a reed into wet clay. This makes small wedge shapes. A group of wedges makes a sign. Then the tablet dries, and the writing can last for thousands of years.'},
 {'q':'Is it fun?','a':'Not always! We copy lists of words again and again. Some old school tablets mention children being punished for mistakes. I try to concentrate!'},
 {'q':'Who goes to school?','a':'Mostly boys from families that can pay. Some girls learned too, but very few. Most children worked with their families.'},
 {'q':'What will you be when you grow up?','a':'A scribe, if I do well. Scribes write contracts, count grain, and keep the temple\'s records. Our school tablets still survive, so historians know what we studied.'},
 {'q':'What do you want people to remember?','a':'That children went to school thousands of years ago, just like you. We practised, made mistakes, and practised more. Maybe you and I are not so different.'}],
 source='Based on Sumerian school tablets and texts about school life, studied by the British Museum and the University of Pennsylvania Museum. Imagined conversation; the facts are real.')

add('ancient-civilizations','rise-and-fall-of-empires', name='A Roman soldier at Hadrian\'s Wall', role='Imagined auxiliary soldier, based on Vindolanda records', where='Northern Britain', when='about AD 100–130', accent='#991b1b',
 scene='A cold wind blows across green hills. A soldier in a wool cloak and iron helmet stands watch on a long stone wall.',
 intro="Hail! I am a soldier of Rome's army, far from where I was born. My unit guards a fort at the edge of the empire. It is cold, wet, and a very long way from home.",
 mindset='I serve for twenty-five years. If I live, I earn something precious: Roman citizenship, for me and my family.',
 world=['Guards a fort in northern Britain','Marches, builds roads and walls','Is paid in coins'],
 qa=[
 {'q':'Where are you from?','a':'The Roman army had soldiers from many places. Many in our fort came from lands that we now call Belgium and the Netherlands. We speak different languages, but we live together in the fort.'},
 {'q':'What is your job?','a':'Guarding the frontier, patrolling, and building. Roman soldiers built roads, bridges and walls as well as fighting. The great wall near us, begun in AD 122, is being built by soldiers like me.'},
 {'q':'What do you eat?','a':'Mostly bread, porridge made from wheat, some meat, cheese, and beer or sour wine. At the fort, there is a bakery and a granary, and the food is carefully counted.'},
 {'q':'What do you carry?','a':'A lot: weapons, armour, tools, food, and a cloak. A soldier on the march has a heavy pack and is expected to cover about 30 kilometres in a day.'},
 {'q':'Why does Rome need so many soldiers?','a':'Rome has a huge empire. To keep the roads safe, the borders closed, and people paying taxes, the empire needs soldiers all over. That is expensive, and that is one reason empires can become weak.'},
 {'q':'What do you want people to remember?','a':'That the "Roman Empire" was real people: soldiers, farmers, bakers and families. Some of our letters survive at Vindolanda, a fort near the wall. We wrote about socks, beer and birthday parties.'}],
 source='Based on the Vindolanda tablets (British Museum, Vindolanda Trust) and English Heritage. Imagined conversation; the facts are real.')
