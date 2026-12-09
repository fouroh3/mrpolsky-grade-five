"""Rewrite the answers in site/assets/units/ancient-civilizations/people/*.json so each person
speaks in their own manner (diction, rhythm, images from their world) at Grade 5 reading level.
Questions, 'fact' notes and every claim stay the same. Run: python3 tools/meet/voices_ancient.py"""
import json, pathlib
D = pathlib.Path(__file__).resolve().parents[2] / 'site/assets/units/ancient-civilizations/people'
A = {
'amanirenas': [
 "Meroe is the jewel of Kush. Palaces, temples, and the roar of the iron-workers' fires. Our smiths hammer out spears and tools, and on the ridge nearby sleep our rulers, beneath steep pyramids.",
 "Rome swallowed Egypt, and then it looked south. Do you think a queen waits for the lion to reach her door? When many Roman soldiers marched away, we struck their forts near Aswan.",
 "I will not dress it up like a bard's tale. A Roman army burned Napata and dragged many of my people away. But we did not kneel. We kept fighting, and in the end the emperor asked for peace.",
 "Ha! My warriors carried off a bronze statue of the Roman emperor. The head was buried beneath the steps of a temple in Meroe. Everyone who entered would tread upon him. I like to think that was no accident.",
 "A Roman writer says I have one eye. Perhaps. Perhaps not. Romans wrote about their enemies as they pleased. A queen need not be handsome to be feared.",
 "Remember that Africa has great queens and mighty kingdoms. Rome, which thought itself master of the world, made peace with Kush. We were no small place."],
'ashoka': [
 "Kalinga. I wish I could forget it. I won a great war there, yet I saw only grief: the fallen, the captured, the families torn apart. The victory tasted like ash. I vowed I would not make war like that again.",
 "A king's words should reach his people. So I had them carved on rocks and tall stone pillars beside roads and towns. Travellers read them in the languages they spoke. Stone does not forget.",
 "Dhamma means the right way to live. Be kind. Tell the truth. Honour your parents and teachers. Be gentle with animals. And listen with respect to those whose beliefs differ from your own.",
 "I tried to be a father to my people. Wells were dug. Shade trees were planted along the roads. Rest houses were built for weary travellers, and I cared for the sick, both people and animals.",
 "In Pataliputra, my capital, beside the mighty river Ganga. Traders, officials and visitors from distant lands crowd its streets. It is the greatest city I have seen.",
 "That a man can change. I began as a conqueror. I came to want to win hearts instead of land. Yet I kept my army, and I kept my empire. I was not a saint. I was a ruler who tried to learn."],
'bead-maker': [
 "Beads, friend! Stone, shell and clay, shaped small as a lentil. My drill spins and spins until a hole goes right through. My favourite is red carnelian. In the sun it glows like a coal.",
 "You would like our streets. They run straight as a ruler, and our bricks are all one size. Every house sends its water out through a covered drain under the street. We are a tidy people!",
 "Flatbread of wheat or barley, peas, sesame and sweet dates. When the river is kind, fish. We bake it all in clay ovens, and the whole street smells of it.",
 "The children! They love clay carts with wheels that really turn, bird-shaped whistles and rattles. The grown-ups play with dice and counters. A good game can last until the lamps burn low.",
 "Oh yes. Traders carry my beads off by cart and by boat. I press my seal into clay to mark every bundle as mine. Somebody far away might wear my beads and never know my name.",
 "That ordinary people built this city. You will find no great statue of a king to tell my story. Look at the bricks, the drains and the beads instead. They are our words."],
'claudia-severa': [
 "Oh, it is my birthday, and I am inviting my dear friend Lepidina! Do come, sister. The day will be so much merrier with you. At the end, I wrote a few words myself, in my own hand.",
 "A thin slice of wood, rather like a postcard! I write on it in ink with a pen, fold it in half and tie it with string. Then a messenger carries it across the fort.",
 "Cold and rainy! I wear a thick woollen cloak and warm socks, and still I shiver. Many of the soldiers here come from faraway places, such as the lands you now call Belgium and the Netherlands.",
 "Servants and enslaved people cook, clean and carry. They did not choose that life. Slavery is common in the Roman world, but common does not make it fair.",
 "Perhaps chicken, eggs, oysters and fresh bread! The grown-ups will drink wine, and some people here prefer beer. Everyone will bring news from their forts. I do love a good gossip.",
 "That Roman women had friends and parties and jokes, too. And that a small letter can last a very long time. Look for my last few words. They are mine."],
'cyrus': [
 "With armies. I will not pretend otherwise. We took Media, Lydia and Babylon. But I tried not to wreck what I won. A city that keeps its temples and its customs gives its master less trouble.",
 "A barrel of clay, covered with tiny wedge-shaped writing. When Babylon fell, it was made to say what I had done. The statues of the gods went home to their temples, and the people could go home too.",
 "Pasargadae, my capital, is a place of stone halls and tall columns in a great garden. Water runs in stone channels between the trees. Beyond lie hills and open land, good for horses.",
 "A king who wins often knows how fast a war can turn. Our farthest campaigns lie far from home, and food, horses and water must all travel with us. Only a fool feels no fear.",
 "I let people keep their own gods, their own languages and their own leaders where I could. Governors watch over each region. People who feel respected rise up against you less often.",
 "That a ruler can win lands and still treat people with respect. But look at the wars as well, and look at the evidence. Judge me carefully, not only by the stories."],
'enheduanna': [
 "I serve Nanna, the moon god. I lead the prayers, keep the temple, and help to count the workers and the grain. Then, when the lamps are lit, I write.",
 "I do. Hymns, which are songs of praise, for the goddess Inanna and for the temples of Sumer. I press the signs into wet clay with a reed. I pray that people will keep reading them.",
 "Barley bread and porridge, dates, onions, and fish from the river. We drink beer made from barley. At temple feasts there is roast lamb, but I love the sweet dates best.",
 "Yes. A man named Lugal-ane rose up, took the city, and drove me out of my temple. I was alone and afraid. So I wrote to the goddess Inanna and asked her for help.",
 "Music! At festivals the temple fills with singers and harp players. And I watch the moon. It grows from a thin curve to a full circle, then shrinks away again, and it never grows tired of it.",
 "Yes. My father is Sargon, king of Akkad, who joined many cities under one ruler. He made me high priestess in Ur, and that helped bind north and south together."],
'hammurabi': [
 "I read letters from my officials. I answer questions about canals, taxes and soldiers. I hear the complaints of my people. A king has a thousand small tasks, and not one of them may be neglected.",
 "Let the people see the rules for themselves! Few can read, but all know the stone is there. Its words declare that I wish the strong not to harm the weak.",
 "Some were fair. But the punishments were not the same for everyone. A rich man, a poor man and an enslaved person could be treated very differently. You would call that unfair today, and you would be right.",
 "Bread and porridge of barley, dates, onions, fish from the Euphrates, and beer. Rich households eat more meat. We dine in the courtyard when the evening cools.",
 "Yes. Other kings had large armies. I fought rival cities, and I won. But a king always fears the day he loses. After I am gone, my kingdom will not stay so strong.",
 "That a ruler should care for justice. And remember Babylon's farmers, scribes and builders, too. Many hands made my kingdom work."],
'hatshepsut': [
 "The royal beard is a tied-on symbol, like a crown. It tells all who see me that I am the king. I am a woman, yes. The task is the same.",
 "My husband, Thutmose II, died. His son, Thutmose III, was only a small child, my stepson. I ruled for him at first. Then I took the title of pharaoh, and the two of us ruled together.",
 "Bread, beer, onions, figs and dates, fish from the Nile, and duck. At the great feasts there is beef, and sweet cakes made with honey.",
 "A woman pharaoh was unusual, so some may have doubted me. I made sure the carvings explained that the gods themselves chose me. And I built great temples, to show I could do the work.",
 "Ah, Punt! I sent five ships down the Red Sea. They came home laden with myrrh trees, gold, ivory and strange animals. It was the grandest trading journey of my time.",
 "That I built, and I traded, and I made Egypt strong. I set my name on beautiful buildings. Later, some of my face was chipped from the carvings. I hope you remember me anyway."],
'mansa-musa': [
 "Mali's gold makes us rich. On my journey I gave away so much, the writers say, that I ran short in Cairo and had to borrow for the trip home. Gold stayed cheap there for years.",
 "Mecca is the holy city of Islam. Every Muslim who is able is asked to make the journey once. We call it the hajj. I went with a vast caravan, and it took many months.",
 "Officials, soldiers, servants, and also enslaved people. Slavery was part of life in many lands then, Mali included. I wish to be honest about that.",
 "Scholars, builders and books. In Cairo and Mecca I met learned men, and I invited some to come to Mali. I wanted strong mosques and places of learning.",
 "A meeting place, friend. Camel caravans bring salt from the Sahara, and boats carry goods along the river Niger. We build with mud bricks, which keep our homes cool.",
 "That West Africa had great kingdoms, learning and trade long ago. Not only gold. Books and schools mattered just as much."],
'pericles': [
 "No, friend. Athens has no king. Free men born in Athens vote in the Assembly, and I must persuade them. Women, enslaved people and foreigners cannot vote. That is not fair, and I will not pretend otherwise.",
 "The Parthenon! A great marble temple to the goddess Athena, on the hill we call the Acropolis. Many workers cut and carved the stone. The main temple took about nine years.",
 "Bread or barley cake, olives, figs, cheese, and fish when we are near the sea. We mix our wine with water. Meat is mostly for festival days.",
 "Yes. When Sparta's army drew near, the farmers crowded inside our walls. Then a sickness swept through the packed city. Many died, and I feared greatly for Athens.",
 "I go to the theatre! The plays belong to a festival for the god Dionysus. Everyone sits outdoors on the hillside, and the actors wear masks.",
 "That ordinary citizens can share in the decisions of their city. And that Athens left out many people, so the idea was only a beginning. You may make it fairer."],
'qin-shi-huang': [
 "I had beaten the other states and joined their lands. The word king felt too small. So I took a new title, huangdi, and I hoped my family would rule for ten thousand generations.",
 "Each land had its own writing, its own coins and its own measures. Traders and officials were confused. So I made one script, one coin and one set of weights for all.",
 "It is for my afterlife. I had guards in life, so I will have guards in death. Thousands of clay soldiers stand ready, and each has his own face.",
 "Not always. My laws were strict and my punishments harsh. I made many people labour on roads, walls and my tomb. I also ordered many old books burned. People still argue about me.",
 "I feared death. I sent men to search for a medicine that would let me live for ever. They never found it.",
 "That I made one country from many warring ones. The same roads, writing and laws held it together. The idea of one China lasted long after me."],
'terentius-neo': [
 "Hot and dusty, friend! Donkeys turn the stone mills that grind our grain. We knead, we shape, and we slide the loaves into a great brick oven. Half the town wants bread by morning.",
 "The cuts mark eight pieces, so the loaf breaks easily at the table. Some bakers stamp the dough as well, so folks know whose bread it is.",
 "Some are free people. Many are enslaved. They do the heaviest work, like turning the mills, and they cannot choose to leave. That is how Rome worked, and it was cruel.",
 "I go to the public baths, watch the plays, or cheer at the amphitheatre where gladiators fight. We read the jokes and notes people scratch on the walls, too.",
 "Not really. To us it is a green mountain with vineyards. We had a bad earthquake some years ago, but people rebuilt. Nobody expects the mountain to explode.",
 "A scroll shows we can read and write. We want to look educated and respected. The painting says: we are somebody in this town, and we want to be remembered."],
}
for slug, answers in A.items():
    f = D / f'{slug}.json'
    p = json.loads(f.read_text())
    assert len(p['ask']) == len(answers), slug
    for x, a in zip(p['ask'], answers): x['a'] = a
    f.write_text(json.dumps(p, indent=1, ensure_ascii=False))
print('ok')
