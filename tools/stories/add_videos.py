"""Embeds one verified video per hiStories lesson where a good one exists (Dec 8 2026).
Every ID was checked in the browser: oembed OK, playableInEmbed true, length and description read. Re-runnable."""
import json
P = 'content/units/stories-of-canada.json'
d = json.load(open(P, encoding='utf-8'))
by = {l['slug']: l for l in d['lessons']}
HM = 'Historica Canada'
NOTE_EUG = ('Honest history: Emily Murphy and Nellie McClung also supported an Alberta law (1928 to 1972) that let the government sterilize people '
            'it called “mentally deficient”. Historians see that as a serious wrong. The Famous Five lesson looks at it too.')

def Q(q, choices, ans, explain, fb):
    return {'q': q, 'choices': choices, 'answer': ans, 'explain': explain, 'feedback': fb}

V = {
 'canada-becomes-a-country': dict(id='vBGNEJpznNE', title='Sir John A. Macdonald (Heritage Minute)', channel=HM, minutes=1,
   notice='Macdonald is on his way to the Charlottetown Conference in 1864. Listen for his big idea for the country.',
   watch_for=['Notice the year and place on the title card.', 'Listen for what Macdonald hopes the new country will be like.', 'Think: who else should have been at the table in 1864?'],
   note='Macdonald led Canada’s first government. He also made decisions that harmed First Nations, Métis and Inuit peoples. Our lessons look at both sides.',
   after=Q('Where was Macdonald heading in this clip?', ['The Charlottetown Conference', 'Vimy Ridge', 'The last spike'], 0, 'He was travelling to the Charlottetown Conference in 1864.',
           [None, 'Vimy was a First World War battle in 1917.', 'The last spike was in 1885.'])),
 'the-pig-war': dict(id='_601S48T7CI', title='How a Pig Almost Sparked a War', channel='Cascade PBS (Mossback’s Northwest)', minutes=7,
   notice='This is a longer video, about seven minutes. Listen for why nobody was sure who owned the island.',
   watch_for=['Listen for why both countries thought San Juan Island was theirs.', 'Notice the officer who may have had his own reasons to start a fight.', 'Think about how a small argument got so big.'],
   after=Q('Which soldier, who later fought in the American Civil War, led the American troops on the island?', ['George Pickett', 'James Douglas', 'Lyman Cutlar'], 0, 'Captain George Pickett led the American soldiers.',
           [None, 'James Douglas was the British governor.', 'Lyman Cutlar was the farmer who shot the pig.'])),
 'building-the-railway': dict(id='EE3ISzalVuo', title='Nitro (Heritage Minute)', channel=HM, minutes=1,
   notice='A young Chinese worker faces a dangerous job on the railway in the 1880s. Notice how risky the work was.',
   watch_for=['Notice what danger the worker takes on.', 'Think about the 15,000 Chinese workers who built the BC section.', 'Ask yourself: who is not in the famous last-spike photo?'],
   after=Q('What dangerous job does the young worker volunteer for?', ['Setting an explosive charge', 'Driving the last spike', 'Guiding a train'], 0, 'He volunteers to set a nitroglycerine charge to blast rock.',
           [None, 'Donald Smith drove the last spike, and it was years later.', 'This clip is about blasting rock, not train driving.'])),
 'mounties-then-and-now': dict(id='r00yaFwZ5bc', title='Sam Steele (Heritage Minute)', channel=HM, minutes=1,
   notice='It is 1898 in the Yukon. See how one Mountie deals with trouble during the gold rush.',
   watch_for=['Notice who is giving the orders in the town.', 'Think about why the Mounties needed rules during a gold rush.', 'Look for how the Mountie stays calm.'],
   after=Q('What does Sam Steele do in this clip?', ['Sends an American gambler out of the Yukon', 'Leads the March West', 'Arrests a train robber'], 0, 'He makes a gambler leave the Yukon during the Klondike Gold Rush.',
           [None, 'The March West was in 1874.', 'This clip takes place in the Klondike.'])),
 'canada-in-the-world-wars': dict(id='rH0Gx3OFFyk', title='Vimy Ridge (Heritage Minute)', channel=HM, minutes=1,
   notice='Before a battle comes a plan. Two generals talk about Vimy Ridge, April 1917.',
   watch_for=['Listen for what the generals are planning.', 'Notice how much preparing the soldiers did first.', 'Think: why did Vimy matter to Canada?'],
   after=Q('What are the two generals doing in this clip?', ['Planning the attack on Vimy Ridge', 'Signing a treaty', 'Celebrating the end of the war'], 0, 'General Currie and General Byng discuss the plan of attack.',
           [None, 'No treaty is signed in this clip.', 'The clip is from before the battle.'])),
 'remembrance': dict(id='1ZDme90k5gY', title='John McCrae (Heritage Minute)', channel=HM, minutes=1,
   notice='Watch how a doctor in a war writes a poem you can still hear every November 11.',
   watch_for=['Notice where McCrae is when he writes.', 'Listen for the words of the poem.', 'Think about why this poem is read every Remembrance Day.'],
   after=Q('What poem does John McCrae write?', ['In Flanders Fields', 'O Canada', 'The Highwayman'], 0, 'He writes “In Flanders Fields”.',
           [None, 'O Canada is our national anthem, written by others.', 'That is a different poem.'])),
 'settling-the-west': dict(id='AUXbZ1R4Ge4', title='Soddie (Heritage Minute)', channel=HM, minutes=1,
   notice='Settlers in the 1890s build their first home from the prairie itself.',
   watch_for=['Notice what the walls are made from.', 'Look at how small the home is.', 'Think: how would you feel in a house made of dirt?'],
   after=Q('What did the settlers build their first home from?', ['Blocks of sod', 'Lumber from the railway', 'Bricks'], 0, 'They cut blocks of prairie sod and stacked them as walls.',
           [None, 'Wood was scarce on the open prairie.', 'Bricks were expensive and far away.'])),
 'the-famous-five': dict(id='gFD3san49W8', title='How 5 Women Changed Canada Forever Over a Cup of Tea', channel='Famous 5 Foundation', minutes=3,
   notice='A short story of five Alberta women and the question that changed Canada.',
   watch_for=['Listen for what the law said about women.', 'Notice how the women worked together.', 'Think: what would you have done?'],
   after=Q('What did the Famous Five want the law to say?', ['That women are persons', 'That women could be Mounties', 'That the vote starts at 18'], 0, 'They wanted women to be counted as “persons” under the law.',
           [None, 'That was not their question.', 'Voting age changed much later.'])),
 'the-persons-case': dict(id='njAO38Og1-k', title='Emily Murphy (Heritage Minute)', channel=HM, minutes=1,
   notice='October 1929: the news arrives. Notice how the Famous Five react.',
   watch_for=['Notice the year on the title card.', 'Listen for what the decision means.', 'Think about who is celebrating.'],
   note=NOTE_EUG,
   after=Q('What did the 1929 decision say about women?', ['Women are persons under the law', 'Women cannot be senators', 'Women must vote'], 0, 'The Privy Council said women are persons.',
           [None, 'That was the 1928 Supreme Court decision, which was reversed.', 'The decision was about who counts as a person.'])),
 'votes-for-everyone': dict(id='SdbG6EIHrbs', title='Nellie McClung (Heritage Minute)', channel=HM, minutes=1,
   notice='Manitoba, 1916. Watch how Nellie McClung stands up to a premier who says no.',
   watch_for=['Notice who is saying no to women voting.', 'Listen for how McClung answers.', 'Think about how a play helped change minds.'],
   note=NOTE_EUG,
   after=Q('Which province’s women does McClung fight for in this clip?', ['Manitoba', 'Quebec', 'Nova Scotia'], 0, 'Manitoba women won the vote on January 28, 1916.',
           [None, 'Quebec women waited until 1940.', 'Nova Scotia women got the vote in 1918.'])),
}
for slug, v in V.items():
    v['provider'] = 'youtube'
    by[slug]['video'] = v
    vid = v['id']
    by[slug]['activities'] = [a for a in by[slug]['activities'] if vid not in a.get('url', '')]
# Winnie: extra story link on the war lesson
w = by['canada-in-the-world-wars']
if not any('MlA6oEs3C18' in x.get('href', '') for x in w['dig_deeper']):
    w['dig_deeper'].append({'title': 'Watch Winnie’s story', 'text': 'A one-minute Heritage Minute about the bear from White River, a boy named Christopher Robin, and his father, the author A. A. Milne.', 'href': 'https://www.youtube.com/watch?v=MlA6oEs3C18', 'link_text': 'Watch Heritage Minute: Winnie'})
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=True, indent=1)
open(P, 'a').write('\n')
print('ok', len(V))
