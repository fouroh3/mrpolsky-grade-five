"""Round 1 (hiStories of Canada): new lessons and enrichments. Imported by make_unit.py"""
from content_lib import *
U = 'social/stories-of-canada/'
A = 'assets/units/stories-of-canada/'
def ref(provider, title, url, desc, t='reference'): return {'type': t, 'provider': provider, 'title': title, 'url': url, 'desc': desc}

ALMOST = {
 'slug': 'almost-not-canada', 'path': U + 'almost-not-canada.html', 'card': A + 'cards/almost-not-canada.svg',
 'title': 'Almost Not Canada: Close Calls',
 'seo_title': 'Almost Not Canada: How Close BC, Nova Scotia, PEI and Newfoundland Came to Staying Out',
 'intro': 'Canada was not bound to happen. Provinces said no, argued, bargained and nearly walked away. Here are the closest calls, and the people who decided them.',
 'description': 'How close did Canada come to not existing? Nova Scotia tried to leave, PEI said no, BC talked about joining the US, and Newfoundland voted by a hair. Grade 5 Social Studies with a guess-and-reveal game.',
 'teaches': 'Explain that joining Canada was a choice that people argued about, and describe at least three close calls.',
 'learn_heading': 'The country that nearly did not happen',
 'learn': [
  {'title': 'Canada was a deal, not a given', 'body': 'We often hear the story as if it was always going to happen. It was not. Each place had to decide, and some said no first. People argued in newspapers, in meeting halls and at the ballot box.',
   'visual': cards_vis('Five close calls', [('Nova Scotia 1867', 'Tried to get out'), ('Red River 1870', 'Said “ask us first”'), ('BC 1871', 'Almost looked south'), ('PEI 1873', 'Said no, then yes'), ('Newfoundland 1948', 'Won by 52%')], '#be123c')},
  {'title': 'British Columbia: the railway or the United States?', 'body': 'In 1867 the US bought Alaska, and BC was nearly surrounded. Some people in BC wanted to join the US. Canada offered a deal: a railway to the coast within ten years. BC joined on July 20, 1871. The railway took fourteen years, and BC was often angry about the wait.'},
  {'title': 'Nova Scotia: “Repeal!”', 'body': 'Joseph Howe led Nova Scotians who wanted out right away. In the first federal election, his side won 18 of the 19 seats. Howe went to London to plead, and Britain said no. Canada then offered “better terms”, which was more money. Howe finally joined the government in Ottawa.'},
  {'title': 'Newfoundland: 52% to 48%', 'body': 'Newfoundland said no to Confederation in 1869. It was a separate country until money troubles in the 1930s. In a 1948 vote, about 52 out of every 100 voters said yes. Almost half said no. Newfoundland and Labrador joined on March 31, 1949.',
   'visual': big_vis('The closest vote', '52 – 48', 'The percent of voters who chose Canada, and who chose not to, in July 1948.', '#be123c')},
  {'title': 'Whose choice was it?', 'body': 'In every one of these close calls, the people who decided were mostly men with a vote. Women could not vote. First Nations, Métis and Inuit peoples were usually not asked at all, even when the land was theirs. At Red River, Métis people fought hard to be heard, and they were.'}],
 'vocab': [['Anti-Confederate', 'A person who was against joining Canada.'], ['Referendum', 'A vote where everyone answers one question, like “Join Canada or not?”', 'ref-er-EN-dum'], ['Terms', 'The promises in a deal.'], ['Annex', 'To take over a place and make it part of your country.'], ['Debt', 'Money that is owed.'], ['Dominion', 'A self-governing country in the British Empire.']],
 'quick_check': [
  mc('What did Canada promise BC in 1871?', ['A railway to the coast', 'A new flag', 'A holiday'], 0, 'A railway within ten years.', {1: 'The flag came later.', 2: 'BC wanted a railway.'}),
  mc('How did Newfoundland’s 1948 vote end?', ['A close win for Canada', 'A huge win for Canada', 'A win for staying out'], 0, 'About 52% to 48%.', {1: 'It was very close.', 2: 'The “join Canada” side won.'})],
 'explore': {'heading': 'Guess what happened', 'text': 'Pick a close call. Read the story. Guess, then find out.', 'type': 'interactive', 'name': 'close-calls', 'title': 'Almost not Canada', 'height': 600, 'description': 'Five real close calls from 1867 to 1949.'},
 'examples': [{'title': 'Look closer: why would a province say no?', 'steps': ['Joining Canada meant giving up some power to a far-away government.', 'Each place asked: what do we get, and what do we give up? BC wanted a railway. PEI wanted its debt paid. Nova Scotia wanted more money.', 'That is why Confederation was a series of deals. Each deal had to be good enough for people to say yes.']}],
 'misconception': {'claim': '“Everyone wanted to join Canada.”', 'why': 'Many people said no. Nova Scotia, PEI and Newfoundland all had large groups who were against it, and some of them stayed against it for years.'},
 'practice': [
  mc('Who led the Nova Scotians who wanted out of Canada?', ['Joseph Howe', 'Louis Riel', 'Joey Smallwood'], 0, 'Joseph Howe, a newspaper man and politician.', {1: 'Riel led the Métis at Red River.', 2: 'Smallwood led the “yes” side in Newfoundland.'}),
  mc('Why did PEI finally join in 1873?', ['It owed a lot of money for a railway', 'It was invaded', 'It lost its island'], 0, 'Canada offered to take on the debt.', {1: 'Nobody invaded PEI.', 2: 'It is still an island.'}),
  mc('What did the Métis at Red River want?', ['To be asked and to protect their rights', 'To leave North America', 'A bigger railway'], 0, 'They wrote a List of Rights.', {1: 'They wanted to stay in their home.', 2: 'The railway was not the issue.'}),
  mc('Which close call ended in a vote of the whole population?', ['Newfoundland, 1948', 'BC, 1871', 'Nova Scotia, 1867'], 0, 'A referendum was held twice in 1948.', {1: 'BC’s legislature decided.', 2: 'The Nova Scotia government decided without a vote.'}),
  mc('Which is a good reason a leader might want to join Canada?', ['Shared costs and a railway', 'No taxes at all', 'A chance to move the capital'], 0, 'Together, colonies could build things they could not afford alone.', {1: 'Canada has taxes.', 2: 'Moving the capital was not the goal.'}),
  mc('Think harder: why does it matter that Indigenous peoples were mostly not asked?', ['It was their land, and the deals affected their lives', 'It does not matter', 'They did not live there'], 0, 'People should have a say in decisions about their own home.', {1: 'It matters a lot to them and to us today.', 2: 'They lived here for thousands of years.'})],
 'connections': {'real_world': 'Close calls still happen. Quebec held referendums in 1980 and 1995. In 1995, the “No” side won by about 1 vote in every 100. Countries are made, and kept, by the people in them.', 'think': 'If you could have voted in 1948 in Newfoundland, what would you have wanted to know first?'},
 'activities': [
  ref('The Canadian Encyclopedia', 'Charlottetown Conference', 'https://www.thecanadianencyclopedia.ca/en/article/charlottetown-conference', 'The 1864 meeting where the idea of Confederation took off.'),
  ref('Natural Resources Canada', 'Territorial Evolution: how Canada grew', 'https://atlas.gc.ca/ette/en/index.html', 'Maps from 1867 to 2017 that show how the borders changed.', 'interactive')],
 'challenge': {'title': 'Debate: join or stay out?', 'text': 'Pick one close call. Half the class argues to join Canada and half argues to stay out. Use at least two reasons. At the end, vote, and see how close it is.'},
 'grownups': 'This lesson shows that Confederation was bargained, and sometimes nearly failed. Ask your child: which close call surprised you most, and why?',
}

PIG = {
 'slug': 'the-pig-war', 'path': U + 'the-pig-war.html', 'card': A + 'cards/the-pig-war.svg',
 'title': 'The Pig War: A War Over a Pig',
 'seo_title': 'The Pig War of 1859: The Strange Story of a Pig, the San Juan Islands and Almost a War',
 'intro': 'In 1859 a farmer shot a pig, and two great empires nearly went to war. Nobody was hurt, except the pig. This is the true story of one of the strangest border fights in history.',
 'description': 'The Pig War of 1859: how a shot pig on San Juan Island brought Britain and the United States close to war over the border with British Columbia. Interactive timeline and decision. Grade 5 Social Studies.',
 'teaches': 'Tell the story of the Pig War and explain how borders can be settled peacefully.',
 'learn_heading': 'How a pig nearly started a war',
 'learn': [
  {'title': 'The border had a gap', 'body': 'In 1846 Britain and the United States agreed on a border through the “middle of the channel” near Vancouver Island. But there were two channels, and the San Juan Islands lay between them. Both countries said the islands were theirs.',
   'visual': compare_vis('Two channels, two claims', ('Britain said', ['Use the Rosario Strait', 'The islands are British', 'The Hudson’s Bay Company has a farm here']), ('The US said', ['Use the Haro Strait', 'The islands are American', 'American settlers live here too']), '#1464ed', '#be123c')},
  {'title': 'June 15, 1859: a shot in a potato patch', 'body': 'An American farmer, Lyman Cutlar, found a pig eating his potatoes. He shot it. The pig belonged to a British company, the Hudson’s Bay Company. Cutlar offered $10. The owner wanted $100. The British said they would arrest Cutlar.'},
  {'title': 'Soldiers and warships arrive', 'body': 'American settlers asked for help. Captain George Pickett and dozens of soldiers landed. Britain’s governor in Victoria sent warships. By August, about 460 American soldiers with cannons faced five British warships carrying more than 2,000 sailors and marines.',
   'visual': big_vis('A very big standoff', '460 vs 2,000+', 'American soldiers on the island and British sailors and marines on the ships.', '#be123c')},
  {'title': 'One admiral said wait', 'body': 'Rear Admiral Robert Baynes was ordered to land troops. He refused. He said he would not “involve two great nations in a war over a squabble about a pig.” Talks began, and nobody fired.'},
  {'title': 'Twelve years of sharing, then a decision', 'body': 'For twelve years, 100 British and 100 American soldiers shared the island in two camps. They held parties and sports days together. In 1872, a German emperor and a team of experts decided that the islands belong to the United States.',
   'visual': steps_vis('Pig War timeline', [('1846', 'Border gap'), ('1859', 'The pig'), ('1859', 'Standoff'), ('1872', 'The Kaiser decides')], '#1464ed')},
  {'title': 'What it means for Canada', 'body': 'The Pig War helped set the western border of British Columbia. It also shows that Canada’s story includes peaceful, clever decisions as well as big events. The Coast Salish peoples lived on these islands for thousands of years. They were not asked.'}],
 'vocab': [['Border', 'The line that divides one country from another.'], ['Standoff', 'A tense situation when neither side will back down.'], ['Arbitration', 'When a neutral person or group decides a dispute.', 'ar-bi-TRAY-shun'], ['Channel', 'A narrow body of water between land.'], ['Dispute', 'A serious disagreement.'], ['Hudson’s Bay Company', 'A fur-trading company that ran much of the West before Canada.']],
 'quick_check': [
  mc('What animal started the Pig War?', ['A pig', 'A horse', 'A bear'], 0, 'An American farmer shot a pig.', {1: 'It was a pig.', 2: 'It was a pig.'}),
  mc('Who finally decided which country got the islands?', ['A German emperor', 'The British Queen', 'The Mounties'], 0, 'Kaiser Wilhelm I, helped by experts, in 1872.', {1: 'It was a neutral person.', 2: 'The Mounties were not formed until 1873.'})],
 'explore': {'heading': 'Make the call', 'text': 'Step through the Pig War. Watch the danger meter. Then decide what the admiral should do.', 'type': 'interactive', 'name': 'pig-war', 'title': 'The Pig War, 1859', 'height': 600, 'description': 'Real dates and numbers. The danger meter is a guide.'},
 'examples': [{'title': 'Look closer: why did a small thing grow so big?', 'steps': ['The pig was not the real problem. The real problem was who owned the islands.', 'Both sides already had soldiers nearby, and both thought backing down would look weak.', 'When a small event meets a big, unsolved problem, trouble grows fast. Waiting and talking can cool things down.']}],
 'misconception': {'claim': '“Wars always start because of big reasons.”', 'why': 'Sometimes a small event lights an old fight. The pig was a spark. The border question was the fuel.'},
 'practice': [
  mc('What was the pig’s owner?', ['The Hudson’s Bay Company', 'The US Army', 'The Mounties'], 0, 'A British company owned the pig.', {1: 'The US Army sent soldiers.', 2: 'The Mounties did not exist yet.'}),
  mc('What did the admiral choose?', ['To wait and talk', 'To fire the cannons', 'To sail home right away'], 0, 'Baynes refused to start a war.', {1: 'He did not fire.', 2: 'He stayed and waited.'}),
  mc('How many people were killed in the Pig War?', ['None, except the pig', 'About 100', 'About 10'], 0, 'It was a war without a battle.', {1: 'Nobody was killed.', 2: 'Nobody was killed.'}),
  mc('Which side got the San Juan Islands in 1872?', ['The United States', 'Britain', 'Nobody'], 0, 'The Kaiser’s experts chose the Haro Strait line.', {1: 'The decision went the other way.', 2: 'The islands now belong to the US.'}),
  mc('What is “arbitration”?', ['When a neutral person decides a dispute', 'A kind of battle', 'A type of ship'], 0, 'Both sides agreed to accept the decision.', {1: 'It is the opposite of a battle.', 2: 'It is not a ship.'}),
  mc('Think harder: what is one way to solve a border dispute without a war?', ['Talk, share for a while and let a neutral judge decide', 'Send more soldiers', 'Ignore it'], 0, 'That is what happened in 1859 to 1872.', {1: 'That would make it worse.', 2: 'The problem would stay.'})],
 'connections': {'real_world': 'You can visit San Juan Island National Historical Park in Washington State, where the British and American camps are still preserved. Borders around the world are still settled by talks and judges.', 'think': 'The pig’s owner wanted $100 and the farmer offered $10. What could they have done to avoid a bigger fight?'},
 'activities': [
  ref('Canada’s History', 'The Pig War', 'https://www.canadashistory.ca/explore/peace-conflict/the-pig-war', 'A full telling of the story from Canada’s History magazine.'),
  ref('The Canadian Encyclopedia', 'The Pig War', 'https://www.thecanadianencyclopedia.ca/en/article/pig-war', 'An encyclopedia article about the Pig War.')],
 'challenge': {'title': 'Write the newspaper', 'text': 'Write a newspaper front page from Victoria in August 1859. Give it a headline, a short story, and one interview with a person on either side.'},
 'grownups': 'The Pig War is a great dinner-table story. Ask your child to retell it, then ask: how did one person’s choice stop a war?',
}

# extra learn items for lessons
CONF_EXTRA = [
  {'title': 'Why join? Three big worries', 'body': 'The colonies worried about three things. Money and trade: the US had ended a trade deal in 1866. Safety: the American Civil War had just ended, and some leaders feared an attack. And size: they were small and far apart. Together they could build railways and defend a country.',
   'visual': cards_vis('Three reasons to join', [('Trade', 'The US ended its trade deal'), ('Safety', 'Fear after the Civil War'), ('Railways', 'Too big for one colony'), ('Strength', 'Better together')], '#1464ed')},
  {'title': 'The conferences: Charlottetown, Quebec, London', 'body': 'In September 1864, leaders met in Charlottetown. A travelling circus had filled the town’s hotels, but the Province of Canada’s delegates arrived by ship with a plan and a lot of champagne. A month later in Quebec City they wrote 72 Resolutions, the plan for the new country. In 1866 they went to London, and in 1867 Britain’s Parliament passed the British North America Act.',
   'visual': steps_vis('The road to 1867', [('1864', 'Charlottetown'), ('1864', 'Quebec City'), ('1866', 'London'), ('1867', 'Canada is born')], '#1464ed')},
  {'title': 'The Fathers of Confederation, and who was missing', 'body': 'About 36 men are called the Fathers of Confederation. Sir John A. Macdonald, who became the first prime minister, and George-Étienne Cartier from Quebec were two of the big leaders. No women and no Indigenous leaders were at the tables. Today we also ask: who else should have been there?'}]
CPR_EXTRA = [
  {'title': 'A project so big it almost broke the country', 'body': 'In 1871 Canada had about 3.5 million people. The railway would cost more than Canada could pay. Politicians fought for years. Many experts said it was impossible: the Shield was rock and lakes, the prairie was empty, and the Rockies were walls. One newspaper called it a “mad dream.”',
   'visual': big_vis('Why it seemed crazy', '3.5 million', 'The number of Canadians in 1871, building a railway longer than any in the world.', '#be123c')},
  {'title': 'Scandal, money trouble and a company that almost went broke', 'body': 'In 1873 the Pacific Scandal broke out: companies that wanted the railway contract gave money to Macdonald’s party. He had to resign. Later, a new company, the Canadian Pacific Railway, took the job in 1881. By 1884 it was nearly out of money, and the government had to lend it more.'},
  {'title': 'Track-laying at a crazy pace', 'body': 'William Cornelius Van Horne, the general manager, promised to lay 800 km of track in a year. In 1882 crews laid about 670 km across the prairie, often a mile or more a day. They used thousands of workers, horses, and over a million railway ties.'},
  {'title': 'The rebellion that helped save it', 'body': 'In spring 1885, conflict broke out on the prairies between the Métis and Canada. Troops needed to travel fast. The CPR carried soldiers west in about 11 days, even across gaps where tracks were not yet finished. Canada saw how useful the railway was, and Parliament loaned the company more money, which saved it.'},
  {'title': 'One time for everywhere', 'body': 'Before railways, every town set its own clock by the sun. That caused chaos for train schedules. Sandford Fleming, a railway engineer, proposed standard time zones. In 1883, North American railways adopted them. That is why Calgary and Vancouver can agree about when the train leaves.'}]
CPR_ACT = [
  ref('The Canadian Encyclopedia', 'Pacific Scandal', 'https://www.thecanadianencyclopedia.ca/en/article/pacific-scandal', 'The scandal that put Macdonald’s government out in 1873.'),
  ref('The Canadian Encyclopedia', 'Canadian Pacific Railway', 'https://www.thecanadianencyclopedia.ca/en/article/canadian-pacific-railway', 'A full article about the railway.')]
CONF_ACT = [
  ref('The Canadian Encyclopedia', 'Sir George-Étienne Cartier', 'https://www.thecanadianencyclopedia.ca/en/article/sir-george-etienne-cartier', 'A leader of Confederation from Quebec.'),
  ref('The Canadian Encyclopedia', 'Charlottetown Conference', 'https://www.thecanadianencyclopedia.ca/en/article/charlottetown-conference', 'The 1864 meeting that started it all.'),
  ref('Natural Resources Canada', 'Territorial Evolution, 1867 to 2017', 'https://atlas.gc.ca/ette/en/index.html', 'Official maps of how Canada’s borders changed, the source for our map.', 'interactive'),
  ref('Historica Canada', 'Heritage Minutes', 'https://www.historicacanada.ca/productions/minutes', 'One-minute films about people and moments in Canada’s past.', 'video')]
