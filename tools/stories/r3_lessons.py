"""Round 3: World Wars, Remembrance, Famous Five and Persons Case."""
from content_lib import *
U = 'social/stories-of-canada/'
A = 'assets/units/stories-of-canada/'
def ref(provider, title, url, desc, t='reference'): return {'type': t, 'provider': provider, 'title': title, 'url': url, 'desc': desc}
VAC = 'http://www.veterans.gc.ca/eng/remembrance/'
WM = 'http://www.warmuseum.ca/'

WARS = {
 'slug': 'canada-in-the-world-wars', 'path': U + 'canada-in-the-world-wars.html', 'card': A + 'cards/canada-in-the-world-wars.svg',
 'title': 'Canada in the World Wars',
 'seo_title': 'Canada in the First and Second World Wars: How the Wars Changed Canada',
 'intro': 'Two huge wars changed what Canada was. A young country that followed Britain became a country that made its own decisions, built its own factories and found its own voice. Let’s see how, and what it cost.',
 'description': 'How the First and Second World Wars changed Canada politically, economically and socially: Vimy Ridge, conscription, women at work, the home front and the road to independence. Grade 5 Social Studies with an interactive.',
 'teaches': 'Describe how the First and Second World Wars changed Canada politically, economically and socially.',
 'learn_heading': 'Two wars that made a country',
 'learn': [
  {'title': 'In 1914 Canada was a young country', 'body': 'Canada was 47 years old. When Britain went to war in August 1914, Canada was automatically at war too. Thousands of Canadians lined up to join. About 620,000 served in the First World War, and about 61,000 died.',
   'visual': big_vis('Canadians who served', '620,000', 'People who served in the First World War. About 61,000 of them died.', '#9a1b1b')},
  {'title': 'Vimy Ridge: Canada fights together', 'body': 'In April 1917 the four Canadian divisions attacked together for the first time at Vimy Ridge in France. They took a ridge that others had failed to take. Many Canadians say the country grew up on that day. It also cost about 3,600 Canadian lives.'},
  {'title': 'Politics: who decides, and who votes?', 'body': 'The war split the country. In 1917 the government passed conscription (forced service). Many French Canadians were against it. The same year, women with soldiers in their families got the vote, and in 1918 most women could vote federally. Canada signed the peace treaty on its own, and by 1931 Canada was fully self-governing.',
   'visual': steps_vis('War and politics', [('1914', 'At war with Britain'), ('1917', 'Conscription'), ('1918', 'Women vote'), ('1919', 'Signs the peace treaty')], '#9a1b1b')},
  {'title': 'Economy: from farms to factories', 'body': 'Canada made shells, ships, uniforms and food. The government borrowed money from ordinary people through Victory Bonds, and brought in income tax in 1917 as a “temporary” tax. After the war, there were strikes, as soldiers came home to few jobs.'},
  {'title': 'Society: women at work, and fear at home', 'body': 'Women worked in factories and served as nurses. But there was also fear: about 8,500 people from countries at war with Canada, mostly Ukrainians, were held in camps, and thousands more had to report to police. In 1917 the Halifax Explosion killed about 2,000 people. In 1918 the Spanish flu spread.'},
  {'title': 'The Second World War: a country on its own', 'body': 'Canada declared war on its own, on September 10, 1939, a week after Britain. About 1.1 million Canadians served and about 45,000 died. Canadians fought at Dieppe, in Italy, at Juno Beach on D-Day (June 6, 1944), and helped free the Netherlands in 1945. Canada’s navy and air force grew huge.',
   'visual': compare_vis('Two wars, side by side', ('First World War', ['1914–1918', 'About 620,000 served', 'Vimy Ridge, 1917']), ('Second World War', ['1939–1945', 'About 1.1 million served', 'D-Day, 1944']), '#9a1b1b', '#1464ed')},
  {'title': 'The Second World War at home', 'body': 'Factories ran day and night. Women built planes and guns, and many joined the forces. Food and gas were rationed. People grew “victory gardens”. The government started family allowances in 1944. But about 22,000 Japanese Canadians were forced from the BC coast, and their homes and businesses were sold. Canada apologized in 1988.'},
  {'title': 'Canada steps onto the world stage', 'body': 'After 1945 Canada helped start the United Nations and NATO. It had one of the world’s biggest navies and air forces. Canadian soldiers later became peacekeepers. Canada was no longer a colony. It was a country, with a voice.'}],
 'vocab': [['Conscription', 'A law that forces people to serve in the military.', 'con-SCRIP-shun'], ['Home front', 'What people do at home to help in a war.'], ['Ration', 'To limit how much of something each person can buy.'], ['Internment', 'Holding people in a camp, without a trial, because of who they are or where they are from.'], ['Armistice', 'An agreement to stop fighting.', 'AR-mis-tis'], ['Veteran', 'A person who served in the military.']],
 'quick_check': [
  mc('Where did the four Canadian divisions fight together for the first time in 1917?', ['Vimy Ridge', 'Dieppe', 'Juno Beach'], 0, 'At Vimy Ridge in France.', {1: 'Dieppe was in 1942.', 2: 'Juno Beach was D-Day, 1944.'}),
  mc('What is conscription?', ['A law that forces people to serve', 'A kind of tax', 'A peace treaty'], 0, 'It made some men serve, and it split the country.', {1: 'That is income tax.', 2: 'A treaty ends a war.'})],
 'explore': {'heading': 'See how the wars changed Canada', 'text': 'Choose a war, then choose political, economic or social change.', 'type': 'interactive', 'name': 'war-lens', 'title': 'How the wars changed Canada', 'height': 600, 'description': 'Real facts from the First and Second World Wars, sorted three ways.'},
 'examples': [{'title': 'Look closer: why did the wars make Canada more independent?', 'steps': ['In 1914 Canada joined the war because Britain did. It had no choice.', 'Canadians then fought, worked and paid more than anyone expected, and in 1919 Canada signed the peace treaty itself.', 'In 1939 Canada made its own decision to join. A country that decides for itself is independent.']}],
 'misconception': {'claim': '“Wars only matter on the battlefield.”', 'why': 'Wars changed votes, taxes, jobs, families and who counted as a Canadian. Many of the biggest changes happened at home.'},
 'practice': [
  mc('Which tax started in 1917 as a “temporary” tax?', ['Income tax', 'Sales tax', 'Gas tax'], 0, 'It never went away.', {1: 'Check the date.', 2: 'Income tax began in 1917.'}),
  mc('When did most Canadian women win the federal vote?', ['1918', '1867', '1960'], 0, 'In 1918.', {1: '1867 was Confederation.', 2: '1960 is when status First Nations people got it.'}),
  mc('What happened to about 22,000 Japanese Canadians during the Second World War?', ['They were forced from the BC coast', 'They were given awards', 'They moved to Alberta by choice'], 0, 'This was unfair. Canada apologized in 1988.', {1: 'The opposite.', 2: 'It was not a choice.'}),
  mc('Which war began with Canada declaring war on its own?', ['The Second World War', 'The First World War', 'The Pig War'], 0, 'On September 10, 1939.', {1: 'In 1914 Britain’s decision included Canada.', 2: 'The Pig War was in 1859.'}),
  mc('What was a “victory garden”?', ['A garden where families grew food to help in the war', 'A war memorial', 'A military base'], 0, 'People grew food at home.', {1: 'It was a garden.', 2: 'It was a garden.'}),
  mc('Think harder: how can a war make a country both stronger and sadder?', ['It builds pride and industry, and it costs lives and hurts some groups', 'It never does', 'It only makes it richer'], 0, 'Both are true.', {1: 'It can do both.', 2: 'There was loss too.'})],
 'connections': {'real_world': 'Look for a war memorial in your town. Many have names of local people. The Calgary Highlanders and the King’s Own Calgary Regiment are part of this story.', 'think': 'Which change from the wars do you see in your life today: women voting, income tax, or the idea that Canada decides for itself?'},
 'activities': [
  ref('Veterans Affairs Canada', 'Canada’s armed forces', VAC + 'history/canadian-armed-forces', 'The story of the forces.'),
  ref('Veterans Affairs Canada', 'The First World War', VAC + 'history/first-world-war', 'Canada and the First World War.'),
  ref('Veterans Affairs Canada', 'The Second World War', VAC + 'history/second-world-war', 'Canada and the Second World War.'),
  ref('Veterans Affairs Canada', 'Timeline of remembrance', VAC + 'history/timeline', 'Key dates.'),
  ref('Veterans Affairs Canada', 'War art and posters', VAC + 'history/artwork', 'Pictures from the wars.'),
  ref('Canadian War Museum', 'Canada and the First World War', WM + 'firstworldwar/', 'An online exhibit.'),
  ref('Canadian War Museum', 'The Battle of Vimy Ridge', WM + 'cwm/exhibitions/vimy/index_e.shtml', 'Vimy in detail.'),
  ref('Canadian War Museum', 'Over the Top: life in the trenches', WM + 'overthetop/', 'An interactive about the trenches.', 'interactive'),
  ref('Canadian War Museum', 'Canada’s naval history', WM + 'cwm/exhibitions/navy/home-e.aspx', 'Canada’s navy.'),
  ref('Canadian War Museum', 'Democracy at war: Canada and the Second World War', WM + 'cwm/exhibitions/newspapers/canadawar/canadawar_e.shtml', 'Newspapers from the war.'),
  ref('BBC Bitesize', 'World War I for kids', 'https://www.bbc.co.uk/bitesize/topics/zqhyb9q', 'A kid-friendly explainer.'),
  ref('BBC Teach', 'World War II for kids', 'https://www.bbc.co.uk/teach/class-clips-video/history-ks2-world-war-two/zjnyscw', 'Short films for kids.', 'video'),
  ref('Canadian Letters and Images Project', 'Letters home from soldiers', 'http://www.canadianletters.ca/collections-main', 'Real letters from Canadians at war.')],
 'challenge': {'title': 'Be a historian: three kinds of change', 'text': 'Pick one war. Make a three-column chart: political, economic and social change. Find two facts for each column, then choose the change you think mattered most, and explain why.'},
 'grownups': 'This lesson is about how the two World Wars changed Canada’s government, economy and society, including hard parts like internment. Ask your child: which change from the wars do you still see today?',
}

REMEMBER = {
 'slug': 'remembrance', 'path': U + 'remembrance.html', 'card': A + 'cards/remembrance.svg',
 'title': 'Remembrance: Why We Pause',
 'seo_title': 'Remembrance Day in Canada: The Poppy, In Flanders Fields, Calgary Regiments and the Bugle and the Passing Bell',
 'intro': 'Every November 11 at 11 a.m., Canadians go quiet. Why? Learn the stories behind the poppy, the poem, the bugle call and the Calgary regiments, and hear the voices of the people who were there.',
 'description': 'Remembrance Day in Canada for Grade 5: why we pause at 11 a.m., the red poppy, In Flanders Fields, Calgary regiments, and the CBC series The Bugle and the Passing Bell. Interactive and podcast links.',
 'teaches': 'Explain why Canadians observe Remembrance Day, and describe how it honours people who served.',
 'learn_heading': 'Why we remember',
 'learn': [
  {'title': 'The 11th hour of the 11th day of the 11th month', 'body': 'On November 11, 1918, at 11 in the morning, the guns of the First World War fell silent. That agreement was the Armistice. Since then, Canadians gather on November 11 for two minutes of silence at 11 a.m.',
   'visual': steps_vis('Remembrance Day', [('11 a.m.', 'Silence begins'), ('2 min', 'We pause'), ('Last Post', 'Bugle plays'), ('Wreaths', 'Laid at the cenotaph')], '#9a1b1b')},
  {'title': 'In Flanders Fields', 'body': 'In 1915, Canadian doctor and soldier Lieutenant-Colonel John McCrae wrote a poem after a friend was killed near Ypres, in Belgium. Red poppies were growing among the graves. The poem is “In Flanders Fields”. It is why we wear a red poppy.'},
  {'title': 'The red poppy', 'body': 'People wear a poppy from late October to November 11. The poppy campaign is run by the Royal Canadian Legion, and the money helps veterans and their families. The poppy also reminds us that new life grows after a war.'},
  {'title': 'Calgary’s soldiers', 'body': 'Calgary’s regiments carry stories. The Calgary Highlanders began as the 10th Battalion in 1914 and fought at Ypres and Vimy, and later at Normandy and the Netherlands. The King’s Own Calgary Regiment fought at Dieppe in 1942. Lord Strathcona’s Horse (Royal Canadians) was raised in the West in 1900 and is based in Edmonton today. Look for names on your local cenotaph.',
   'visual': cards_vis('Calgary regiments', [('Calgary Highlanders', 'Ypres, Vimy, Normandy'), ('King’s Own Calgary Regiment', 'Dieppe, 1942'), ('Strathcona’s Horse', 'Raised in the West, 1900'), ('Your town', 'Look for names on the cenotaph')], '#9a1b1b')},
  {'title': 'The Bugle and the Passing Bell', 'body': 'The Bugle and the Passing Bell is a CBC series about Canadians in the First World War, told with letters, diaries and the voices of those who were there. The bugle played Last Post, and the passing bell rang for those who died. Listening is one way to remember.'},
  {'title': 'Remembering everyone', 'body': 'Remembrance also includes people who are often left out of the story: Indigenous soldiers who served and came home to unfair rules; Black Canadians who served in a segregated unit; Chinese and Japanese Canadians who served even though they could not vote; and the nurses, families and workers at home. Remembrance asks: who else should we remember?'}],
 'vocab': [['Remembrance', 'Remembering people and events from the past, especially people who died in war.'], ['Cenotaph', 'A monument to people who are buried somewhere else.', 'SEN-uh-taf'], ['Veteran', 'A person who served in the military.'], ['Last Post', 'A bugle call played at Remembrance Day ceremonies.'], ['Poppy', 'A red flower that is a symbol of remembrance.'], ['Armistice', 'An agreement to stop fighting.']],
 'quick_check': [
  mc('At what time do Canadians pause on Remembrance Day?', ['11 a.m.', 'Noon', '9 a.m.'], 0, 'At 11 a.m. on November 11.', {1: 'It is at 11.', 2: 'It is at 11.'}),
  mc('Who wrote the poem “In Flanders Fields”?', ['John McCrae', 'Louis Riel', 'Emily Murphy'], 0, 'A Canadian doctor and soldier.', {1: 'Riel led the Métis.', 2: 'Murphy was a judge.'})],
 'explore': {'heading': 'Explore remembrance', 'text': 'Go through four short stories: November 11, the poppy, Calgary’s regiments and the stories you can listen to. Answer one question for each.', 'type': 'interactive', 'name': 'remember-lab', 'title': 'Remembrance', 'height': 600, 'description': 'Facts about Remembrance Day, the poppy and Calgary regiments.'},
 'examples': [{'title': 'Look closer: why two minutes of silence?', 'steps': ['Words can be too small for some losses, so we use silence.', 'Two minutes is long enough that you notice. For the first two minutes, you think about one person.', 'Many people choose one name to think about: a great-grandparent, a local soldier or a stranger from a cenotaph.']}],
 'misconception': {'claim': '“Remembrance Day celebrates war.”', 'why': 'Remembrance honours the people who served and the people who died, and reminds us how much war costs. Many veterans say, “Never again.”'},
 'practice': [
  mc('What does the red poppy remind us of?', ['People who served and died in war', 'A flower festival', 'The spring'], 0, 'It is a symbol of remembrance.', {1: 'It is about remembrance.', 2: 'It is worn in the fall.'}),
  mc('What is a cenotaph?', ['A monument to those buried elsewhere', 'A kind of flag', 'A war game'], 0, 'Many towns have one.', {1: 'It is a monument.', 2: 'It is a monument.'}),
  mc('Which Calgary regiment fought at Dieppe?', ['The King’s Own Calgary Regiment', 'The Calgary Stampeders', 'The Mounties'], 0, 'Their tanks landed at Dieppe in 1942.', {1: 'That is a football team.', 2: 'The Mounties are police.'}),
  mc('What did the bugle call Last Post tell soldiers?', ['The day’s duty is done', 'Time to charge', 'Time for supper only'], 0, 'It is also played at ceremonies.', {1: 'That is a different call.', 2: 'It is more than supper.'}),
  mc('Why do some people also wear a white or purple poppy?', ['To remember others, like animals or peace', 'To be silly', 'To hide the red one'], 0, 'People wear different poppies for different reasons. Many choose red.', {1: 'It is a choice to remember.', 2: 'It is a choice to remember.'}),
  mc('Think harder: why is it important to remember people who were left out of the story?', ['Everyone who served and sacrificed deserves to be remembered', 'It is not important', 'It was a long time ago'], 0, 'A fair story includes everyone.', {1: 'It is important.', 2: 'It still matters now.'})],
 'connections': {'real_world': 'Find your town’s cenotaph. Read three names. Look up one on the Canadian Virtual War Memorial, or ask a grown-up about a family member who served. At school, listen for the Last Post and stay quiet for two minutes.', 'think': 'What would you like people to remember about the people who lived through hard times, in your family or your community?'},
 'activities': [
  ref('Veterans Affairs Canada', 'Profiles of courage', VAC + 'get-involved/remembrance-day/profiles-of-courage', 'Stories of people who served.'),
  ref('Veterans Affairs Canada', 'Canadian stories of service', VAC + 'get-involved/remembrance-day/closer-look', 'A closer look at service.'),
  ref('CBC', 'The Bugle and the Passing Bell: podcasts', 'http://www.cbc.ca/bugleandthebell/podcasts/', 'CBC podcast series about the First World War (the CBC page may be blocked in some places; try the Apple Podcasts link).', 'video'),
  ref('Apple Podcasts', 'The Bugle and the Passing Bell (from CBC)', 'https://itunes.apple.com/ca/podcast/bugle-passing-bell-from-cbc/id890065017?mt=2', 'Listen to the series.', 'video'),
  ref('BBC Newsround', 'What is Remembrance Day?', 'http://www.bbc.co.uk/newsround/15492752', 'A short explainer for kids.'),
  ref('Canadian War Museum', 'Remembrance Day', WM + 'cwm/exhibitions/remember/remembranceday_e.shtml', 'The War Museum’s page.'),
  ref('Canadian Letters and Images Project', 'Letters home from soldiers', 'http://www.canadianletters.ca/collections-main', 'Real letters.')],
 'challenge': {'title': 'Remember one person', 'text': 'Choose one person from a cenotaph, a family story or Profiles of Courage. Write what you learned, add a drawing of a poppy, and say why remembering matters.'},
 'grownups': 'This lesson is about Remembrance Day: the poppy, In Flanders Fields, the Calgary regiments and the CBC series The Bugle and the Passing Bell. Ask your child: whom would you like to remember, and how?',
}

# ------------------------------------------------------------------ Famous Five
F5_LEARN = [
 {'title': 'Meet five Alberta women', 'body': 'Emily Murphy, Nellie McClung, Louise McKinney, Henrietta Muir Edwards and Irene Parlby were five women who changed Canadian history. They disagreed with how women were treated. They spoke up, argued and peacefully convinced the country that things were not fair.',
  'visual': cards_vis('The Famous Five', [('Emily Murphy', 'Judge and writer, 1868–1933'), ('Nellie McClung', 'Writer and MLA, 1873–1951'), ('Louise McKinney', 'MLA, 1868–1931'), ('Henrietta Muir Edwards', 'Law reformer, 1849–1931'), ('Irene Parlby', 'Cabinet minister, 1868–1965')], '#7c3aed')},
 {'title': 'What was life like for women in 1900?', 'body': 'In the early 1900s a woman could not vote, usually could not own property after she married, and often could not take certain jobs. On a homestead, a woman worked as hard as a man, but the farm was usually in her husband’s name. If a husband died, his farm could be sold out from under his widow and children. Many women thought: this is not fair.'},
 {'title': 'The causes', 'body': 'Each woman had causes. They worked to win the vote, to pass laws such as the Dower Act so widows could keep their family farm, for better health care and schools for farm families, for fair pay and work for women, and for laws that protected children. They wrote, spoke, organized and sometimes ran for office.'},
 {'title': 'First women in the Empire', 'body': 'Emily Murphy became the first woman judge in the British Empire in 1916. Louise McKinney was one of the first women elected to a legislature in the Empire in 1917. In 1921 Nellie McClung was elected in Alberta, and Irene Parlby became Alberta’s first woman cabinet minister. These “firsts” opened doors for others.',
  'visual': steps_vis('Firsts', [('1916', 'Emily Murphy, judge'), ('1917', 'Louise McKinney, MLA'), ('1921', 'McClung and Parlby'), ('1929', 'Persons Case win')], '#7c3aed')},
 {'title': 'Working as a team', 'body': 'They did not agree about everything, and each had her own style. McClung used humour and plays. Murphy used the law. Parlby spoke for farm families. Edwards knew the law books better than most lawyers. Together they won in 1929. The lesson of the Famous Five is that changing something big often takes a team.'},
 {'title': 'Honest history: their mistakes', 'body': 'The Famous Five were not perfect. Some of them supported ideas we now know were unfair and harmful, like Alberta’s law that allowed some people with disabilities to be sterilized against their will. Many wanted votes for women like themselves but did not argue for Indigenous women, Asian Canadian women or poor women. We can respect their courage and still say those ideas were wrong.'}]
F5_MEET = [
 {'name': 'Louise McKinney', 'role': 'Temperance leader and MLA, 1868–1931', 'where': 'Claresholm, Alberta', 'when': '1917', 'accent': '#0f766e',
  'intro': 'I was elected to Alberta’s legislature in 1917.', 'mindset': 'If a law hurts families, change the law.',
  'world': ['Speaks at temperance meetings', 'Sits in the legislature as one of the first women in the Empire', 'Works for fair laws for women'],
  'qa': [{'q': 'What is temperance?', 'a': 'A movement that wanted less alcohol, because many families were hurt when parents spent wages on drink.'}, {'q': 'What did you work for?', 'a': 'Votes for women, laws that protected women and children, and a fairer place for families.'}, {'q': 'Why is it hard to be one of the first?', 'a': 'You are watched, and the doors stay closed unless you push. But you also open them for others.'}],
  'source': 'Based on The Canadian Encyclopedia and the National Council of Women of Canada. Imagined conversation; the facts are real.'},
 {'name': 'Irene Parlby', 'role': 'Rancher and cabinet minister, 1868–1965', 'where': 'Alix, Alberta', 'when': '1921', 'accent': '#7c3aed',
  'intro': 'I came from England to a ranch in Alberta.', 'mindset': 'Farm families need good schools, hospitals and a fair say.',
  'world': ['Leads the United Farm Women of Alberta', 'Becomes Alberta’s first woman cabinet minister in 1921', 'Called herself a “reluctant politician”'],
  'qa': [{'q': 'Why were you called the “reluctant politician”?', 'a': 'I did not set out to be one. But farm women asked me to speak for them, so I did.'}, {'q': 'What did farm families need?', 'a': 'Hospitals, nurses, schools and roads, because everything was far away.'}, {'q': 'What did the Persons Case mean to you?', 'a': 'It proved that women belonged in public life, not only at home.'}],
  'source': 'Based on The Canadian Encyclopedia and the National Council of Women of Canada. Imagined conversation; the facts are real.'},
 {'name': 'Henrietta Muir Edwards', 'role': 'Law reformer, 1849–1931', 'where': 'Fort Macleod and Edmonton', 'when': '1893–1929', 'accent': '#b45309',
  'intro': 'I read the law books, and I write down what they say about women.', 'mindset': 'You cannot change a law until you know it.',
  'world': ['Helps start the National Council of Women of Canada in 1893', 'Writes a book about women and the law in Alberta', 'Joins the Persons Case at age 80'],
  'qa': [{'q': 'Why write a book about the law?', 'a': 'Many women did not know what rights they did not have. A book let them see how unfair the law was.'}, {'q': 'How did you join the case?', 'a': 'I was one of five people who signed the question that went to the Supreme Court.'}, {'q': 'You were almost 80. Why keep going?', 'a': 'Because the work was not finished. Age is no reason to stop caring about fairness.'}],
  'source': 'Based on The Canadian Encyclopedia and the National Council of Women of Canada. Imagined conversation; the facts are real.'}]
OLD = 'http://wayback.archive-it.org/2217/20101208160616/http://www.abheritage.ca/famous5/'
NCW = 'http://www.ncwcanada.com/about-us/our-history/the-famous-5/'
TCE = 'http://www.thecanadianencyclopedia.ca/en/article/'
ENC = 'http://www.encyclopedia.com/women/encyclopedias-almanacs-transcripts-and-maps/'
F5_ACT = [
 ref('Alberta Heritage (archive)', 'Female suffrage', OLD + 'achievements/female_suffrage.html', 'How women won the vote.'),
 ref('Alberta Heritage (archive)', 'Other causes', OLD + 'achievements/other_causes.html', 'More causes the five worked for.'),
 ref('Alberta Heritage (archive)', 'Leadership', OLD + 'leadership/index.html', 'How the five led.'),
 ref('Alberta Heritage (archive)', 'Timeline', OLD + 'timeline.html', 'A timeline of the Famous Five.'),
 ref('Alberta Heritage (archive)', 'Context: single women', OLD + 'context/single_women.html', 'Life as a single woman.'),
 ref('Alberta Heritage (archive)', 'Context: the family', OLD + 'context/the_family.html', 'Family life then.'),
 ref('Alberta Heritage (archive)', 'Context: women on homesteads', OLD + 'context/women_homesteads.html', 'Women on prairie farms.'),
 ref('Alberta Heritage (archive)', 'Context: women in cities and towns', OLD + 'context/women_experiences.html', 'Life in towns.'),
 ref('Alberta Heritage (archive)', 'Context: stereotypes and ideologies', OLD + 'context/stereotypes_ideologies.html', 'Ideas people had about women.'),
]
def person(name, key, pdf_name, heritage, tce, ncw, enc, extra=None):
    out = [ref('Alberta Heritage (archive)', name + ': achievements', OLD + 'achievements/' + key + '.html', 'Her page from the Famous Five site.'),
           ref('Mr. Polsky', name + ': about her (printable)', '/ewExternalFiles/' + pdf_name + '.pdf', 'A printable biography.', 'printable'),
           ref('The Canadian Encyclopedia', name, TCE + tce, 'A full article.'),
           ref('National Council of Women of Canada', name, NCW + ncw, 'The council’s profile.'),
           ref('Encyclopedia.com', name, ENC + enc, 'An encyclopedia entry.')]
    if heritage: out.append(heritage)
    return out + (extra or [])
F5_ACT += person('Emily Murphy', 'emily_murphy', 'Emily%20Murphy', ref('Historica Canada', 'Heritage Minute: Emily Murphy', 'https://www.historicacanada.ca/productions/minutes', 'Find the Emily Murphy minute in this list.', 'video'), 'emily-murphy/', 'emily-murphy-1868-1933/', 'murphy-emily-1868-1933', [ref('YouTube', 'The Canadians: Emily Murphy (documentary)', 'https://www.youtube.com/watch?v=Njmx9M7r-Sg', 'A documentary.', 'video')])
F5_ACT += person('Nellie McClung', 'nellie_mcclung', 'Nellie%20McClung', ref('Historica Canada', 'Heritage Minute: Nellie McClung', 'https://www.historicacanada.ca/productions/minutes', 'Find the Nellie McClung minute in this list.', 'video'), 'nellie-letitia-mcclung/', 'nellie-letitia-mooney-mcclung-1873-1951/', 'mcclung-nellie-l-1873-1951', [ref('CBC', 'CBC profile on Nellie McClung', 'http://www.cbc.ca/player/play/2678421849', 'A short CBC profile.', 'video'), ref('YouTube', 'No Votes for Men! History Bits: Nellie McClung', 'https://www.youtube.com/watch?v=khXcaxIKWb8', 'A short film about her play.', 'video')])
F5_ACT += person('Irene Parlby', 'irene_parlby', 'Irene%20Parlby', None, 'mary-irene-parlby/', 'irene-parlby-1868-1965/', 'parlby-irene-1868-1965', [ref('YouTube', 'Irene Parlby: the Reluctant Politician', 'https://www.youtube.com/watch?v=QwPqcCAEyKM', 'A short film.', 'video')])
F5_ACT += person('Louise McKinney', 'louise_mckinney', 'Louise%20McKinney', None, 'louise-mckinney/', 'louise-crummy-mckinney-1868-1931/', 'mckinney-louise-1868-1931', [ref('Mr. Polsky', 'Louise McKinney: more about her (printable)', '/ewExternalFiles/LouiseMcKinneyAbout.pdf', 'A printable.', 'printable')])
F5_ACT += person('Henrietta Muir Edwards', 'henrietta_edwards', 'Henrietta%20Muir%20Edwards', None, 'henrietta-louise-edwards/', 'henrietta-muir-edwards-1849-1931/', 'edwards-henrietta-muir-1849-1933', [ref('Mr. Polsky', 'Henrietta Edwards: more about her (printable)', '/ewExternalFiles/HenriettaEdwardsAbout.pdf', 'A printable.', 'printable')])

PERSONS_EXTRA = [
 {'title': 'The cause: a question about the word “persons”', 'body': 'The British North America Act (1867) said the Governor General could name “qualified persons” to the Senate. In 1927 the five women asked the Supreme Court a clear question: does “persons” include women? Murphy hoped to be named to the Senate. Five different governments had said women could not be, because they were not “persons”.'},
 {'title': 'The disappointment: “No” in 1928', 'body': 'On April 24, 1928, the Supreme Court of Canada said no. It said “persons” meant what people understood in 1867: men. The five women were disappointed, but not done. They could appeal to the highest court of the British Empire, the Judicial Committee of the Privy Council in London.'},
 {'title': 'The victory: October 18, 1929', 'body': 'On October 18, 1929, the Privy Council said yes. Lord Sankey wrote that the Constitution is a “living tree” that can grow. He said the exclusion of women from public life was “a relic of days more barbarous than ours”. Women were persons. Canada’s constitution could grow with the times.'},
 {'title': 'Reactions and effects', 'body': 'Newspapers and women’s groups cheered. The first woman senator, Cairine Wilson, was named in 1930. The living-tree idea became one of the most important ideas in Canadian law, used still in court cases. Alberta marks Persons Day each October 18. The ruling did not give everyone equal rights: many First Nations, Asian Canadian and other women still could not vote federally for years.'}]
PERSONS_ACT = [
 ref('Alberta Heritage (archive)', 'The Persons Case', OLD + 'achievements/persons_case.html', 'The case in detail.'),
 ref('Alberta Heritage (archive)', 'The cause', 'http://wayback.archive-it.org/2217/20101208165123/http://www.abheritage.ca/famous5/achievements/the_cause.html', 'Why the five took the case.'),
 ref('Alberta Heritage (archive)', 'The disappointment', 'http://wayback.archive-it.org/2217/20101208165123/http://www.abheritage.ca/famous5/achievements/the_disappointment.html', 'The 1928 loss.'),
 ref('Alberta Heritage (archive)', 'The victory', 'http://wayback.archive-it.org/2217/20101208165124/http://www.abheritage.ca/famous5/achievements/the_victory.html', 'The 1929 win.'),
 ref('Reactions and effects', 'The reactions and effects', 'http://www.everwebapp.com/', 'The old page’s link for what happened next. This link may no longer work.')]

F5 = {
 'slug': 'the-famous-five', 'path': 'social-studies-famousfive.html', 'card': A + 'cards/the-famous-five.svg',
 'title': 'The Famous Five: Meet the Five Women',
 'seo_title': 'The Famous Five: Emily Murphy, Nellie McClung, Louise McKinney, Henrietta Muir Edwards and Irene Parlby',
 'intro': 'Five Alberta women. Different talents, different causes, one big fight. Meet Emily Murphy, Nellie McClung, Louise McKinney, Henrietta Muir Edwards and Irene Parlby, and find out how they changed Canada.',
 'description': 'Meet the Famous Five: Emily Murphy, Nellie McClung, Louise McKinney, Henrietta Muir Edwards and Irene Parlby. Their causes, their firsts and the Persons Case. Profiles, videos and a Who am I game. Grade 5 Social Studies.',
 'teaches': 'Describe the Famous Five, the causes they worked for and the firsts they achieved.',
 'learn_heading': 'Five women who changed the law',
 'learn': F5_LEARN,
 'vocab': [['Suffrage', 'The right to vote.', 'SUF-rij'], ['Temperance', 'A movement that wanted less alcohol.'], ['Legislature', 'The group of elected people who make a province’s laws.'], ['Cabinet minister', 'A member of the government who is in charge of an area, like health.'], ['Reform', 'To change something to make it better.'], ['Pioneer', 'One of the first people to do something.']],
 'quick_check': [
  mc('Who became Alberta’s first woman cabinet minister in 1921?', ['Irene Parlby', 'Emily Murphy', 'Henrietta Muir Edwards'], 0, 'Irene Parlby.', {1: 'Murphy was a judge.', 2: 'Edwards worked on laws.'}),
  mc('Who was the first woman judge in the British Empire?', ['Emily Murphy', 'Nellie McClung', 'Louise McKinney'], 0, 'Emily Murphy, in 1916.', {1: 'McClung was a writer and MLA.', 2: 'McKinney was an MLA.'})],
 'explore': {'heading': 'Meet them, then guess who', 'text': 'Tap each woman to meet her. Then try Who am I?', 'type': 'interactive', 'name': 'five-women', 'title': 'The Famous Five', 'height': 600, 'description': 'Real facts about the five women. The quiz uses clues from their lives.'},
 'meet': F5_MEET + [],
 'examples': [{'title': 'Look closer: why did they need a team?', 'steps': ['Murphy knew the courts, McClung knew how to move a crowd, Parlby knew farm families, Edwards knew the law books, and McKinney knew the church groups.', 'Each had a different group of friends and followers. Together they reached the whole country.', 'Big changes happen when different people with different strengths work on one goal.']}],
 'misconception': {'claim': '“The Famous Five fought for every woman.”', 'why': 'They did a lot, but they mostly spoke for women like themselves. Indigenous, Asian Canadian and poor women were often left out, and some of the five held ideas we now see as wrong.'},
 'practice': [
  mc('Which of the Famous Five used humour and a play to make her point?', ['Nellie McClung', 'Henrietta Muir Edwards', 'Irene Parlby'], 0, 'In 1914 she led a mock parliament where women refused to give men the vote.', {1: 'Edwards wrote about law.', 2: 'Parlby worked for farm families.'}),
  mc('What does “suffrage” mean?', ['The right to vote', 'A kind of law book', 'A farm tool'], 0, 'Women’s suffrage movement fought for the vote.', {1: 'It is about voting.', 2: 'It is about voting.'}),
  mc('Which woman helped start the National Council of Women of Canada?', ['Henrietta Muir Edwards', 'Louise McKinney', 'Emily Murphy'], 0, 'She helped found it in 1893.', {1: 'McKinney was elected in 1917.', 2: 'Murphy was a judge.'}),
  mc('Why did farm women need hospitals and schools?', ['Everything was far away', 'They did not like towns', 'They had no children'], 0, 'On the prairies, a hospital could be days away.', {1: 'It was distance.', 2: 'It was distance.'}),
  mc('Which cause did Louise McKinney work for?', ['Temperance and women’s rights', 'Railways', 'Gold mining'], 0, 'She worked for less alcohol and fairer laws.', {1: 'Not a railway person.', 2: 'Not a miner.'}),
  mc('Think harder: why is it important to say that some of the Famous Five held unfair ideas?', ['Honest history includes mistakes as well as courage', 'To make them look bad', 'It is not important'], 0, 'We can respect courage and still be honest.', {1: 'The goal is honesty.', 2: 'It is important.'})],
 'connections': {'real_world': 'The Famous Five were on the back of an older $50 bill. There are statues of them in Calgary’s Olympic Plaza and on Parliament Hill. Persons Day is October 18 each year.', 'think': 'Which of the five would you most like to talk to? What would you ask?'},
 'activities': F5_ACT + [ref('Mr. Polsky', 'Milestones for Canadian women', '/ewExternalFiles/Milestones%20For%20Canadian%20Women.pdf', 'A timeline of women’s firsts in Canada.', 'printable')],
 'challenge': {'title': 'Make a Famous Five trading card', 'text': 'Choose one of the five. On a card, put her name, dates, three facts, one quote from her life, and a drawing. On the back, say what she fought for and what you can learn from her.'},
 'grownups': 'This lesson introduces the Famous Five and the causes they worked for, including honest notes about their mistakes. Ask your child: which woman would you most like to meet?',
}
