"""Adds the story-first openers ("The true story" + "Wait, really?") to each hiStories of Canada lesson.
Every fact was checked against the sources named in each story (Canadian Encyclopedia, Heritage Newfoundland, US National Park Service,
Veterans Affairs Canada, Galt Museum NWMP site, CBC). Re-run is safe: it overwrites the same keys."""
import json, sys
P = 'content/units/stories-of-canada.json'
d = json.load(open(P, encoding='utf-8'))

def B(when, title, text, where=None):
    b = {'when': when, 'title': title, 'text': text}
    if where: b['where'] = where
    return b

S = {}

S['canada-becomes-a-country'] = (
 {'title': 'The party crashers and the circus',
  'dek': 'Canada began with an uninvited boat, a circus nobody planned for, and a lot of champagne.',
  'beats': [
   B('Aug 1864', 'Eight politicians board a steamer', 'Eight leaders of the Province of Canada climb aboard the steamer Queen Victoria. Three Maritime colonies are about to talk about joining together. The Canadians want to join the talks and pitch a much bigger idea.', 'Quebec City'),
   B('Sept 1864', 'The circus is in town', 'Charlottetown is buzzing, but not for politics. The first circus in 20 years has just arrived. The only welcome is one local lawmaker who rows out to the ship in a small boat. There are not enough hotel rooms.', 'Charlottetown, PEI'),
   B('Sept 1864', 'Persuading with champagne', 'The Canadians explain their big plan in the meetings. The real talking happens at parties, where champagne from the ship’s supplies flows. Some historians say Confederation really started right here.'),
   B('Oct 1864', 'The big plan gets written down', 'A second meeting in Quebec City turns the idea into 72 resolutions. They describe a new country with a central government and provincial governments.', 'Quebec City'),
   B('1866–67', 'London says yes', 'Delegates sail to London to write the law. The British Parliament passes the British North America Act. Queen Victoria signs it on March 29, 1867.', 'London, England'),
   B('1867', 'What do we call it?', 'John A. Macdonald liked “Kingdom of Canada”. Britain worried the United States would not like a “kingdom” next door. A Bible verse about ruling “from sea to sea” gave us another word: Dominion.'),
   B('July 1, 1867', 'Four colonies become one country', 'Ontario, Quebec, Nova Scotia and New Brunswick become the Dominion of Canada. Many people on that first day had no idea how big the country would one day be.')],
  'whatif': {'text': 'The Maritime meeting was only about joining three small colonies. If the Canadians had stayed home, there might have been a Maritime union and no Canada as we know it.'},
  'sources': ['The Canadian Encyclopedia, “Charlottetown 1864: The Persuasive Power of Champagne”', 'The Canadian Encyclopedia, “Charlottetown Conference”']},
 {'items': [['1 circus', 'The first in 20 years nearly stole the spotlight at the Charlottetown talks.'],
            ['72', 'resolutions, or rules, were written at the Quebec conference.'],
            ['Psalm 72', 'The Bible verse behind “Dominion”: ruling “from sea to sea”. It is also on our coat of arms.'],
            ['4', 'provinces on July 1, 1867. Today there are ten provinces and three territories.']]})

S['almost-not-canada'] = (
 {'title': 'Canada by about 7,000 votes',
  'dek': 'In 1948 a whole province decided its future with a pencil. The result was so close that almost half said no.',
  'beats': [
   B('1934', 'A country gives up running itself', 'Newfoundland was its own country. When the Great Depression left it unable to pay its debts, it gave up self-government. A group of appointed officials, the Commission of Government, took over.'),
   B('Jun 3, 1948', 'The first vote has no winner', 'People could choose from three options: self-government, Confederation or keeping the Commission. Self-government got 44.6% and Confederation 41.1%. Nobody had a majority.'),
   B('Jul 22, 1948', 'A second vote, two choices', 'The Commission option is dropped. Joey Smallwood leads the “yes to Canada” side. Newfoundlanders vote again.'),
   B('Jul 22, 1948', 'The count', 'Confederation: 78,323 votes. Self-government: 71,334. That is 52.3% to 47.7%, a gap of 6,989 people in a whole province.'),
   B('Mar 31, 1949', 'Newfoundland becomes the tenth province', 'The deal takes effect, and Canada reaches the Atlantic’s farthest corner. Many people were thrilled. Many were heartbroken. The argument has never completely stopped.'),
   B('Sept 1867', 'Eighty years earlier: Nova Scotia nearly walked out', 'In Nova Scotia’s first election as part of Canada, anti-Confederates won 18 of the 19 seats in Ottawa. Joseph Howe went to London to ask Britain to let the province out. Britain said no.')],
  'whatif': {'text': 'If about 3,500 voters had marked their ballot the other way, the 1948 vote would have flipped by a single vote. Newfoundland might be a separate country today.'},
  'sources': ['Heritage Newfoundland and Labrador, “The 1948 Referendums”', 'The Canadian Encyclopedia, “Newfoundland and Labrador and Confederation”']},
 {'items': [['6,989', 'votes made the difference in 1948: 78,323 to 71,334.'],
            ['3 choices', 'were on the first ballot. None won a majority.'],
            ['18 of 19', 'Nova Scotia seats went to people who wanted OUT of Canada in 1867.'],
            ['3,500', 'voters switching sides would have flipped the 1948 result.']]})

S['the-pig-war'] = (
 {'title': 'The war with exactly one casualty',
  'dek': 'A potato patch, a pig, two empires and an admiral with a lot of common sense.',
  'beats': [
   B('1846', 'A border with a hole in it', 'Britain and the United States agree to continue the border west along the 49th parallel, then through “the channel” to the ocean. But there are two channels, and the San Juan Islands lie between them.'),
   B('Jun 15, 1859', 'A shot in the potatoes', 'An American farmer, Lyman Cutlar, finds a big black pig eating his potatoes. He shoots it. The pig belongs to the British Hudson’s Bay Company. The story goes that he offered $10 and the Company wanted $100.', 'San Juan Island'),
   B('Jul 1859', 'The army arrives', 'American soldiers under Captain George Pickett land on the island. By the end of August, 461 American soldiers and 14 cannon are camped there.'),
   B('Aug 1859', 'Warships and a wise admiral', 'British warships anchor offshore. Governor James Douglas wants the sailors and marines to land. Rear Admiral Baynes says no. He would not “involve two great nations in a war over a squabble about a pig.”'),
   B('1859–72', 'Twelve years of sharing', 'Both countries agree to share the island, each with its own camp. Soldiers on both sides spend more than a decade as neighbours, and nobody fights.'),
   B('Oct 21, 1872', 'An emperor draws the line', 'The two countries ask Kaiser Wilhelm I of Germany to decide. His commission rules for the United States. The islands become American, and the border is final.')],
  'whatif': {'text': 'One shot at the wrong moment could have started a real war. It would have changed where Canada’s west coast ends, and whether British Columbia would ever have stayed British.'},
  'sources': ['US National Park Service, “The Pig War”', 'The Canadian Encyclopedia, “Pig War”']},
 {'items': [['1', 'casualty in the whole “war”: one pig.'],
            ['461', 'American soldiers and 14 cannon on the island by August 31, 1859.'],
            ['12 years', 'of two armies sharing one small island, politely.'],
            ['A kaiser', 'The German emperor was asked to settle the border. He picked the American side.']]})

S['building-the-railway'] = (
 {'title': 'The bent spike',
  'dek': 'A railway that should have been impossible ended with one wrong swing of a hammer.',
  'beats': [
   B('1871', 'A promise to British Columbia', 'BC joins Canada if a railway reaches the coast. Ten years, they said. It took fourteen.'),
   B('1873', 'The Pacific Scandal', 'A businessman, Sir Hugh Allan, hoped to build the railway and gave about $350,000 to the government’s election campaign. When people found out, Prime Minister Macdonald’s government had to resign.'),
   B('1881', 'The route through the Rockies', 'The company picks Kicking Horse Pass. The name comes from a story: in 1858 explorer James Hector was kicked in the chest by his horse there.', 'Rocky Mountains'),
   B('1881–85', 'The workers who built the hardest parts', 'More than 15,000 Chinese labourers helped build the line, mostly through the mountains. They were paid little and given the most dangerous jobs. Historians estimate at least 600 died.', 'British Columbia'),
   B('Spring 1885', 'The railway saves the day', 'When fighting breaks out in the North-West, soldiers use the unfinished railway to travel west. They cross gaps in the track where it isn’t built yet.'),
   B('Nov 7, 1885', 'One swing, one bent spike', 'At Craigellachie, BC, director Donald Smith swings the hammer at a plain iron spike. His first blow misses and bends it. A new spike is driven in. William Van Horne says, “All I can say is that the work has been done well in every way.”', 'Craigellachie, BC'),
   B('After', 'The spike that disappeared', 'The spike was pulled out so souvenir hunters would not take it. A later replacement vanished from a Montreal office. Some people say a piece became a knife handle. Nobody knows.')],
  'whatif': {'text': 'BC had waited fourteen years and many people were furious. Without the railway, some British Columbians might have turned south again. That is why the last spike mattered so much.'},
  'sources': ['The Canadian Encyclopedia, “The Last Spike”', 'The Canadian Encyclopedia, “Canadian Pacific Railway”', 'The Canadian Encyclopedia, “Kicking Horse Pass”']},
 {'items': [['15,000+', 'Chinese labourers helped build the CPR. They don’t appear in the famous last-spike photos.'],
            ['1 bent', 'spike. Donald Smith missed on his first swing.'],
            ['~$350,000', 'went from Sir Hugh Allan to the government’s campaign and brought down a prime minister.'],
            ['5 years', 'early. The CPR was finished in 1885, years ahead of its 1891 deadline.']]})

S['the-march-west'] = (
 {'title': 'The police who could not find the fort',
  'dek': 'About 300 riders, a column 8 km long, no water barrels, and a Métis guide who knew exactly where to go.',
  'beats': [
   B('Jun 1873', 'Killings in the Cypress Hills', 'More than 30 Assiniboine people are killed near a whiskey post in the Cypress Hills. Ottawa decides it needs police on the prairie. The North-West Mounted Police is born.'),
   B('Jul 8, 1874', 'Off they go', 'About 300 officers and men leave Fort Dufferin, Manitoba. They bring horses, oxen, cattle, Red River carts, wagons, two cannon and two mortars. The column stretches almost 8 km.', 'Fort Dufferin, Manitoba'),
   B('Summer', 'Water that makes you sick', 'They carry no water barrels. Men and horses drink from lakes that taste of alkali and from sloughs the bison have muddied. Many get sick.'),
   B('Summer', 'Storms and runaways', 'A thunderstorm panics the horses. They stampede and riders chase them over 160 km. Horses from the east are not used to prairie grass and begin to weaken.'),
   B('Fall', 'Lost on the prairie', 'Commissioner French calls the land “little better than a desert”. He thinks Fort Whoop-Up, the traders’ fort, should be near the junction of two rivers. It is about 120 km away.'),
   B('Oct 1874', 'Jerry Potts takes the lead', 'Métis scout Jerry Potts guides them. At Fort Whoop-Up they find the traders already gone. Not one shot is fired.', 'Southern Alberta'),
   B('Fall 1874', 'A new fort on an island', 'The police build Fort Macleod on an island in the Oldman River. The police and the Blackfoot start building a relationship that will matter for the 1877 treaty.')],
  'whatif': {'title': 'What if Jerry Potts had not been there?', 'text': 'The column was exhausted and nearly 120 km from where its commander thought the fort was. A guide who knew the land made the difference between a rescue and a disaster.'},
  'sources': ['Galt Museum, “The March West”', 'The Canadian Encyclopedia, “North-West Mounted Police”', 'Wikipedia, “March West”']},
 {'items': [['~300', 'police rode about 1,300 km across the prairie in two months.'],
            ['8 km', 'long. That is how far the column stretched from front to back.'],
            ['0', 'water barrels. They drank whatever they found.'],
            ['0 shots', 'fired at Fort Whoop-Up. The traders had already left.']]})

S['mounties-then-and-now'] = (
 {'title': 'One tonne or turn back',
  'dek': 'In the Klondike gold rush, the Mounties had one rule that kept thousands of people alive.',
  'beats': [
   B('Aug 1896', 'Gold in the Klondike', 'A strike in the Klondike River area sets off one of history’s biggest gold rushes. The news reaches the world in July 1897.', 'Yukon'),
   B('1897–98', 'Tens of thousands set out', 'People from all over the world, mostly from the United States, head north. Most had never lived through a northern winter.'),
   B('1898', 'The Mountie checkpoint', 'The NWMP set up checkpoints on the routes into the Yukon. Every person must bring about a tonne of food and supplies, enough to last a year.', 'Chilkoot and White Pass'),
   B('1898', 'Thirty or forty trips', 'Carrying a tonne over the Chilkoot Pass takes a lot of trips. People often climbed the pass 30 or 40 times with loads on their backs.'),
   B('1898', 'Law arrives before the crowds', 'The Mounties turn away criminals from Skagway, Alaska. Superintendent Sam Steele leads the police in the Yukon. Dawson City is far safer than many gold-rush towns.'),
   B('1900s', 'The crowd goes home', 'At its peak more than 25,000 people lived in the Klondike. Within ten years only a few hundred were left.')],
  'whatif': {'text': 'Without the one-tonne rule, thousands more people might have starved in the cold. The Mounties proved they could do more than march. They kept people alive.'},
  'sources': ['The Canadian Encyclopedia, “Klondike Gold Rush”', 'The Canadian Encyclopedia, “North-West Mounted Police”']},
 {'items': [['1 tonne', 'of food and supplies, the Mountie rule for entering the Yukon.'],
            ['30–40', 'trips up the steep Chilkoot Pass to haul it all.'],
            ['25,000+', 'people in the Klondike at its peak. A few hundred left ten years later.'],
            ['2 ways', 'The RCMP ship St. Roch was the first to sail the Northwest Passage in both directions.']]})

S['canada-in-the-world-wars'] = (
 {'title': 'The bear who went to war',
  'dek': 'A soldier, a train stop and a $20 bear cub linked Canada’s First World War to the most famous bear in books.',
  'beats': [
   B('Aug 1914', 'A stop in White River', 'Lieutenant Harry Colebourn, an army vet from Winnipeg, is on a train heading for camp when it stops in White River, Ontario. A trapper is selling a black bear cub. Colebourn pays $20.', 'White River, Ontario'),
   B('Aug 1914', 'Winnie joins up', 'He names her Winnie, after his hometown, Winnipeg. She becomes the mascot of his unit and sails with the soldiers across the Atlantic to England.'),
   B('1914–15', 'A bear can’t go to France', 'When Colebourn’s unit is ordered to France, he knows the front is no place for a bear. He leaves Winnie at the London Zoo.', 'London Zoo'),
   B('1920s', 'A boy named Christopher Robin', 'Children flock to see Winnie. One of them, Christopher Robin Milne, loves her so much that he names his teddy bear “Winnie the Pooh” after her. His father writes the books.'),
   B('1917', 'Meanwhile, at Vimy Ridge', 'On April 9, all four Canadian divisions attack Vimy Ridge side by side for the first time. Many Canadians say this is when the country felt like one nation.', 'France'),
   B('Sept 10, 1939', 'A country decides for itself', 'In 1914 Canada was automatically at war when Britain was. In 1939 Canada’s own Parliament votes, and Canada declares war on its own, a week after Britain.')],
  'whatif': {'text': 'Colebourn could have walked past the train stop that day. Without that $20 bear, there might be no Winnie-the-Pooh.'},
  'sources': ['Veterans Affairs Canada, “Winnie’s story”', 'The Canadian Encyclopedia, “Winnie the Pooh”', 'The Canadian Encyclopedia, “Battle of Vimy Ridge”']},
 {'items': [['$20', 'what a soldier paid for the real Winnie, a bear cub from White River.'],
            ['4 divisions', 'attacked together at Vimy Ridge for the first time, April 9, 1917.'],
            ['A week', 'after Britain, Canada declared war on its own in 1939, on September 10.'],
            ['Over 1 million', 'Canadians served in the Second World War, in a country of about 11 million.']]})

S['remembrance'] = (
 {'title': 'Two minutes before the end',
  'dek': 'The war ended at 11:00 a.m. One Canadian never heard the guns fall silent.',
  'beats': [
   B('May 3, 1915', 'A poem at a grave', 'Near Ypres, Belgium, Canadian doctor John McCrae buries his young friend Alexis Helmer. At the grave he starts writing “In Flanders Fields”.', 'Ypres, Belgium'),
   B('Dec 8, 1915', 'Printed with no name', 'A magazine called Punch prints the poem in London without naming the writer. It is soon the most famous poem of the war.'),
   B('Nov 11, 1918', 'The last morning', 'Canadian soldiers are pushing into the Belgian town of Mons. The armistice, the agreement to stop fighting, is set for 11 a.m. But fighting continues.', 'Mons, Belgium'),
   B('10:58 a.m.', 'Two minutes', 'Private George Lawrence Price, 25, born in Nova Scotia and living in Moose Jaw, Saskatchewan, is checking houses for German machine-guns. A sniper shoots him. He is the last Canadian, and the last soldier of the Commonwealth, killed in the war.', 'Ville-sur-Haine, Belgium'),
   B('11:00 a.m.', 'The guns go quiet', 'At 11 a.m. the war is officially over. Mons is free. The date, November 11, becomes a day to remember.'),
   B('2000', 'The Unknown Soldier comes home', 'The remains of a soldier whose name nobody knows are brought from France to Ottawa. He rests in the National War Memorial and stands for everyone who never came home.', 'Ottawa')],
  'whatif': {'title': 'Why does a single minute matter?', 'text': 'The armistice was a ceasefire and soldiers kept fighting until the very last minute. Remembrance is about real people, each with a home, a family and a name.'},
  'sources': ['CBC News, “George Lawrence Price was last Canadian soldier killed in First World War”', 'Veterans Affairs Canada', 'The Canadian Encyclopedia, “In Flanders Fields”']},
 {'items': [['10:58', 'the time Private George Price was shot, on November 11, 1918.'],
            ['2 minutes', 'before the armistice took effect at 11 a.m.'],
            ['25', 'years old. He was a farm labourer who had moved to Moose Jaw.'],
            ['No name', 'Punch printed “In Flanders Fields” anonymously in 1915.']]})

S['settling-the-west'] = (
 {'title': 'A town named for the man who took over',
  'dek': 'In 1903 almost 2,000 British settlers sailed to the prairies behind a minister with a big plan. It did not go as promised.',
  'beats': [
   B('1903', 'A minister with a big idea', 'Reverend Isaac Barr, an Anglican minister, plans a colony of British settlers on the prairie. He tells people the government supports his plan. It doesn’t.'),
   B('Mar 31, 1903', 'All aboard the Lake Manitoba', 'A total of 1,962 people sail from Liverpool on the SS Lake Manitoba. It is crowded, with poor air and bad food and water.', 'Liverpool, England'),
   B('Apr 1903', 'Canvas Town', 'Most settlers camp in a tent city in Saskatoon. Only about one in five listed a job that had anything to do with farming.', 'Saskatoon'),
   B('1903', 'The settlers take charge', 'Many are angry at Barr. They push him out. Another Anglican minister, George Lloyd, takes over the colony.'),
   B('1903', 'A town gets its name', 'The settlers name their first town after the new leader: Lloydminster. It is still one of the only cities in Canada split by a provincial border, Alberta and Saskatchewan.', 'Lloydminster'),
   B('Winter', 'Help from neighbours', 'Onion Lake Cree people guide, trade with and help the newcomers, even thatching their roofs. The settlers live in sod houses.')],
  'whatif': {'title': 'Would you have gone?', 'text': 'Imagine you read an ad: land, a new life, the government’s support. What three questions would you ask before you packed your bags?'},
  'sources': ['The Canadian Encyclopedia, “Barr Colonists”']},
 {'items': [['1,962', 'British settlers sailed together on one ship in 1903.'],
            ['About 1 in 5', 'colonists had farming experience.'],
            ['Canvas Town', 'A tent city of newcomers popped up in Saskatoon.'],
            ['1 city', 'Lloydminster sits on the Alberta–Saskatchewan border.']]})

S['the-famous-five'] = (
 {'title': 'Not a person? Judge Murphy’s first day',
  'dek': 'Her very first day on the bench, a lawyer said the new judge could not legally be a judge. The reason: she was a woman.',
  'beats': [
   B('Jan 1914', 'A play with a point', 'In Winnipeg, Nellie McClung acts the part of a premier in a mock parliament, where women refuse to give men the vote. The audience roars. Her serious point lands.', 'Winnipeg'),
   B('1916', 'The first day on the bench', 'Emily Murphy becomes a judge in Edmonton, the first woman in the British Empire to serve in that role. On her first day, a lawyer argues she is not a “person” under the law, so she can’t hold the job.', 'Edmonton'),
   B('Apr 19, 1916', 'Alberta women get the vote', 'Alberta women win the right to vote in provincial elections, following Manitoba and Saskatchewan.'),
   B('1917', 'First woman in a legislature', 'Louise McKinney becomes the first woman elected to a provincial legislature in Canada and the British Empire.', 'Alberta'),
   B('1927', 'Five names on a petition', 'Emily Murphy, Nellie McClung, Irene Parlby, Louise McKinney and Henrietta Muir Edwards sign a petition. They ask the Supreme Court of Canada one question: does “persons” include women?')],
  'whatif': {'text': 'What if Judge Murphy had walked out of that courtroom? Because she stayed and kept doing the job, the question about women and “persons” kept coming back until the five answered it.'},
  'sources': ['The Canadian Encyclopedia, “Persons Case”', 'The Canadian Encyclopedia, “Women’s Suffrage”', 'The Canadian Encyclopedia, “Mock Parliament, 1914”']},
 {'items': [['1916', 'Emily Murphy is told on her first day as judge that she is not a “person”.'],
            ['5', 'people could sign a petition to the Supreme Court. So five women did.'],
            ['Apr 19, 1916', 'Alberta women win the right to vote.'],
            ['1917', 'Louise McKinney is the first woman in the British Empire elected to a legislature.']]})

S['the-persons-case'] = (
 {'title': 'Persons, and a Senate seat that was not theirs',
  'dek': 'They won in London, but none of the five ever sat in the Senate.',
  'beats': [
   B('Aug 27, 1927', 'The question', 'The Five sign their petition. The law, written in 1867, says only “qualified persons” can be named to the Senate. Is a woman a person?', 'Alberta'),
   B('Apr 24, 1928', 'Canada’s top court says no', 'The Supreme Court of Canada unanimously rules that women are not “persons” under the Senate section of the law. They lose.', 'Ottawa'),
   B('1928–29', 'On to London', 'At the time, Canada’s final court of appeal was in London, England: the Privy Council. The Five appeal there.', 'London'),
   B('Oct 18, 1929', 'Yes: women are persons', 'The Privy Council reverses the decision. Lord Sankey writes that keeping women out of public office is “a relic of days more barbarous than ours”.', 'London'),
   B('Feb 15, 1930', 'The first woman senator', 'Prime Minister Mackenzie King names Cairine Wilson to the Senate. She is Canada’s first female senator. She is not one of the Famous Five.'),
   B('1933', 'The one who hoped', 'Emily Murphy, who had been suggested for the Senate back in 1922, never gets the call. She dies in October 1933.')],
  'whatif': {'title': 'Think about it', 'text': 'The Five won the case that opened the Senate to women, but not a seat for themselves. Is it still a victory? Who gets the credit when a change is bigger than one person?'},
  'sources': ['The Canadian Encyclopedia, “Persons Case”']},
 {'items': [['1 word', '“Persons” was the whole argument.'],
            ['London', 'Canada’s final court of appeal in 1929 was in England.'],
            ['Feb 15, 1930', 'Cairine Wilson becomes the first woman senator.'],
            ['0 of 5', 'Famous Five members ever sat in the Senate.']]})

S['votes-for-everyone'] = (
 {'title': 'The play that helped win the vote',
  'dek': 'A pretend parliament made a province laugh, and then change.',
  'beats': [
   B('Jan 28, 1914', 'Women’s Parliament', 'At the Walker Theatre in Winnipeg, women act as the government. Nellie McClung plays the premier and turns down a group of men begging for the vote. The theatre sells out, and so does a second night.', 'Winnipeg'),
   B('Jan 28, 1916', 'Exactly two years later', 'Manitoba becomes the first province to let women vote and run for office. Saskatchewan follows on March 14, Alberta on April 19.'),
   B('May 24, 1918', 'Federal vote, with limits', 'Most women 21 and over can vote in federal elections, but not those excluded because of race or because they were Indigenous.'),
   B('1940', 'Quebec is last', 'Quebec women finally get the provincial vote in 1940, after provinces had been giving it since 1916.'),
   B('1948', 'Asian Canadians', 'People of Asian background had been banned from federal voting since 1885. That ban ended in 1948.'),
   B('1960', 'Indigenous peoples', 'Ottawa gives all Indigenous people the vote in 1960. Inuit ballot boxes don’t reach Arctic communities until 1962.')],
  'whatif': {'title': 'Who was still waiting?', 'text': 'Look at the dates. Who got the vote first, and who waited longest? What do you notice about who got to decide?'},
  'sources': ['The Canadian Encyclopedia, “Mock Parliament, 1914”', 'The Canadian Encyclopedia, “Women’s Suffrage”']},
 {'items': [['2 years', 'to the day after the play, Manitoba gave women the vote.'],
            ['1940', 'Quebec women could finally vote in provincial elections.'],
            ['1948', 'Asian Canadians gained the federal vote.'],
            ['1962', 'ballot boxes finally reached Inuit communities in the Arctic.']]})

by = {l['slug']: l for l in d['lessons']}
missing = [k for k in S if k not in by]
if missing: sys.exit('unknown slugs: %s' % missing)
for slug, (story, wow) in S.items():
    by[slug]['true_story'] = story
    by[slug]['wow_facts'] = wow
    by[slug].pop('story', None); by[slug].pop('wow', None)
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=True, indent=1)
open(P, 'a').write('\n')
print('ok', len(S))
