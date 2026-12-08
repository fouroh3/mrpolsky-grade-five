"""Dec 8 link pass for hiStories: every external link was checked (WebFetch) or dropped. Keeps 3 to 6 verified cards per lesson
and moves the best links into the lesson itself (dig_deeper 'If you're curious' cards). Re-runnable. Run from repo root."""
import json
P = 'content/units/stories-of-canada.json'
d = json.load(open(P, encoding='utf-8'))
CE = 'The Canadian Encyclopedia'
def A(t, title, desc, prov, url): return {'type': t, 'title': title, 'desc': desc, 'provider': prov, 'url': url}
ce = lambda title, desc, slug: A('reference', title, desc, CE, 'https://www.thecanadianencyclopedia.ca/en/article/' + slug)
V = 'Mr. Polsky'
ACT = {
 'canada-becomes-a-country': [
  A('printable', 'We Are a Country (Voices of Canada ch. 11)', 'The textbook chapter, to read and mark up.', V, '/ewExternalFiles/CH%2011%20We%20are%20a%20Country.pdf'),
  ce('Confederation in plain language', 'A short, clear summary of how Canada began.', 'confederation-plain-language-summary'),
  A('reference', 'Stories of Confederation', 'People, meetings and arguments behind 1867.', 'Canadian Museum of History', 'https://historymuseum.ca/teachers-zone/stories-of-confederation'),
  A('interactive', 'Territorial Evolution, 1867 to 2017', 'Press play and watch Canada’s map grow.', 'Natural Resources Canada', 'https://atlas.gc.ca/ette/en/index.html')],
 'almost-not-canada': [
  ce('Charlottetown Conference', 'The 1864 meeting that started it all.', 'charlottetown-conference'),
  A('interactive', 'Territorial Evolution: how Canada grew', 'Watch provinces and territories join, year by year.', 'Natural Resources Canada', 'https://atlas.gc.ca/ette/en/index.html')],
 'the-pig-war': [
  A('reference', 'The Pig War', 'The story in Canada’s History magazine.', 'Canada’s History', 'https://www.canadashistory.ca/explore/peace-conflict/the-pig-war'),
  ce('The Pig War', 'The facts and the final decision.', 'pig-war')],
 'building-the-railway': [
  A('printable', 'Building Canada (Voices of Canada ch. 8)', 'The textbook chapter, to read and mark up.', V, '/ewExternalFiles/Ch%208%20Building%20Canada.pdf'),
  A('printable', 'Understanding a coat of arms', 'A picture guide to the symbols on a coat of arms.', V, '/ewExternalFiles/Understanding%20A%20Coat%20of%20Arms.jpg'),
  ce('The last spike', 'The Craigellachie ceremony, 1885.', 'the-last-spike'),
  ce('Canadian Pacific Railway', 'How the railway was planned, funded and built.', 'canadian-pacific-railway'),
  ce('Pacific Scandal', 'The railway deal that brought down a government.', 'pacific-scandal')],
 'the-march-west': [
  A('interactive', 'Trace the march on the map', 'Follow the 1874 route stop by stop and make the choices.', V, '/interactives/march-west-lab/index.html'),
  A('interactive', 'A Tradition in Scarlet: the NWMP', 'The Galt Museum’s online exhibit, chapter by chapter.', 'Galt Museum', 'https://nwmp.galtmuseum.com/'),
  A('reference', 'History of the RCMP', 'From the NWMP in 1873 to today.', 'RCMP', 'https://www.rcmp-grc.gc.ca/en/history-rcmp'),
  ce('North-West Mounted Police', 'A full article on the force, 1873 to 1920.', 'north-west-mounted-police'),
  A('printable', 'NWMP: a brief history', 'A printable history of the North-West Mounted Police.', V, '/ewExternalFiles/NWMP%20Brief%20History.pdf')],
 'mounties-then-and-now': [
  A('reference', 'First Nations people and the signing of the treaties', 'Treaties 6, 7 and 8 and the Mounties’ part in them.', 'Galt Museum', 'https://nwmp.galtmuseum.com/chapters/first-nations-people-and-the-signing-of-the-treaties'),
  A('reference', 'The legacy of the NWMP today', 'How the Mounties became a symbol: books, films and the Musical Ride.', 'Galt Museum', 'https://nwmp.galtmuseum.com/chapters/the-legacy-of-the-nwmp-today'),
  ce('Red Coat Trail', 'The 1,300 km route you can still drive.', 'red-coat-trail'),
  A('reference', 'The North-West Resistance', 'The 1885 conflict and the Mounties’ role.', CE, 'http://www.thecanadianencyclopedia.ca/en/article/north-west-rebellion/'),
  ce('Bill Miner', 'The outlaw who robbed trains in B.C.', 'william-miner'),
  A('printable', 'How Preston became a Mountie (comic)', 'A comic about Sergeant Preston.', V, '/ewExternalFiles/how-sergeant-preston-became-a-mountie.jpg'),
  A('printable', 'The case that made him a sergeant (comic)', 'The next Sergeant Preston comic.', V, '/ewExternalFiles/the-case-that-made-him-a-sergeant.jpg')],
 'canada-in-the-world-wars': [
  ce('First World War', 'The full story of Canada in the First World War.', 'first-world-war-wwi'),
  ce('Second World War', 'The full story of Canada in the Second World War.', 'second-world-war-wwii'),
  ce('Battle of Vimy Ridge', 'April 1917, and why it matters.', 'vimy-ridge'),
  A('reference', 'Canada and the First World War', 'The Canadian War Museum’s online exhibit.', 'Canadian War Museum', 'https://www.warmuseum.ca/firstworldwar/'),
  A('reference', 'Letters home from soldiers', 'Real letters, read in the soldiers’ own words.', 'Canadian Letters', 'http://www.canadianletters.ca/collections-main')],
 'remembrance': [
  ce('Remembrance Day in Canada', 'Why we pause at 11 a.m. on November 11.', 'remembrance-day'),
  A('reference', 'Remembrance Day resources', 'Teaching materials for Remembrance Day, from the Canadian War Museum.', 'Canadian War Museum', 'https://www.warmuseum.ca/cwm/exhibitions/remember/remembranceday_e.shtml'),
  A('reference', 'Letters home from soldiers', 'Real letters, read in the soldiers’ own words.', 'Canadian Letters', 'http://www.canadianletters.ca/collections-main')],
 'settling-the-west': [
  A('printable', 'Changing ways (Voices of Canada ch. 9)', 'The textbook chapter, to read and mark up.', V, '/ewExternalFiles/Ch%209%20Changing%20Ways.pdf'),
  A('printable', 'Promoting settlement in the West', 'Read the ads that persuaded people to come.', V, '/ewExternalFiles/Promoting%20Settlement%20in%20the%20West.pdf'),
  A('printable', 'Newcomers diary', 'Write a diary entry as a newcomer.', V, '/ewExternalFiles/Newcomers%20Diary%202016.pdf'),
  A('printable', 'Where in the world does my family come from?', 'A family-history project.', V, '/News/ewExternalFiles/Where%20in%20the%20World%20does%20my%20Family%20come%20from.pdf'),
  A('reference', 'Railways and immigration to Canada', 'How the railway brought newcomers west.', 'Exporail', 'https://histoiredurailhistory.ca/immigration_en.html'),
  A('video', '150 Years of Immigration', 'Canada’s immigration story in numbers.', 'Statistics Canada', 'https://www.statcan.gc.ca/en/sc/video/2016census-immigration'),
  A('reference', 'Culture trunks', 'What would you pack in a trunk from home?', 'Pier 21', 'https://pier21.ca/discoveries-everyone/culture-trunks')],
 'the-famous-five': [
  A('reference', 'The Famous 5', 'The five women, their achievements and their timeline.', 'Famou5', 'https://www.famous5.ca/achievements'),
  A('reference', 'The Famous Five (Grade 5 Social Studies)', 'A classroom lesson from Alberta Education.', 'LearnAlberta', 'https://www.learnalberta.ca/content/ssoc5/html/famousfive_cc_references.html'),
  A('printable', 'Milestones for Canadian women', 'A printable timeline.', V, '/ewExternalFiles/Milestones%20For%20Canadian%20Women.pdf')],
 'the-persons-case': [
  ce('Persons Case', 'The case, the Privy Council and the 1929 decision.', 'persons-case'),
  A('reference', 'The Famous 5', 'The five women and what they achieved.', 'Famou5', 'https://www.famous5.ca/achievements'),
  A('reference', 'The Famous Five (Grade 5 Social Studies)', 'A classroom lesson from Alberta Education.', 'LearnAlberta', 'https://www.learnalberta.ca/content/ssoc5/html/famousfive_cc_references.html'),
  A('printable', 'Milestones for Canadian women', 'A printable timeline.', V, '/ewExternalFiles/Milestones%20For%20Canadian%20Women.pdf')],
 'votes-for-everyone': [
  A('printable', 'Through bad and good (Voices of Canada ch. 10)', 'The textbook chapter, to read and mark up.', V, '/ewExternalFiles/Ch%2010%20Through%20Bad%20&%20Good.pdf'),
  A('printable', 'Milestones for Canadian women', 'A printable timeline.', V, '/ewExternalFiles/Milestones%20For%20Canadian%20Women.pdf'),
  ce('Women’s suffrage in Canada', 'How and when women won the vote.', 'womens-suffrage')],
}
CEL = 'https://www.thecanadianencyclopedia.ca/en/article/'
# links worked into the lesson itself: (card title) -> (href, link text); new cards appended
DIG = {
 'canada-becomes-a-country': {'Find the four': ('https://atlas.gc.ca/ette/en/index.html', 'Watch the map grow')},
 'building-the-railway': {'A plain iron spike': (CEL + 'the-last-spike', 'Read about the last spike')},
 'the-march-west': {'Fort Macleod': ('https://nwmp.galtmuseum.com/major-posts/fort-macleod', 'Read about Fort Macleod'),
                    'Pack for the march': ('https://nwmp.galtmuseum.com/chapters/recruitment-and-training', 'See who the recruits were')},
 'mounties-then-and-now': {'The red serge': ('https://nwmp.galtmuseum.com/chapters/the-legacy-of-the-nwmp-today', 'How the Mounties became a symbol'),
                           'Both sides of the story': ('https://nwmp.galtmuseum.com/chapters/first-nations-people-and-the-signing-of-the-treaties', 'Read about the treaties')},
 'canada-in-the-world-wars': {'The Vimy Memorial': (CEL + 'vimy-ridge', 'Read about Vimy Ridge'),
                              'Ask your family': ('http://www.canadianletters.ca/collections-main', 'Read real soldiers’ letters')},
 'the-persons-case': {'The final court was in London': (CEL + 'persons-case', 'Read about the Persons Case')},
}
NEW = {
 'the-march-west': [
  {'title': 'See the route', 'text': 'A map of the 1874 march, from Fort Dufferin to Fort Macleod.', 'href': 'https://www.ulethbridge.ca/lib/digitized_collections/ourheritage/index_page_stuff/Following_Trails/NWMP_Background/MapofMarchWest.html', 'link_text': 'Open the map'},
  {'title': 'The march from the horses’ point of view', 'text': 'The horses suffered most on the trail. A horse magazine tells the story from their side.', 'href': 'https://www.horsejournals.com/popular/history-heritage/march-west-birth-rcmp-150-years-ago', 'link_text': 'Read the article'}],
 'mounties-then-and-now': [
  {'title': 'Drive the Red Coat Trail', 'text': 'A highway route follows the 1874 march across the prairies.', 'href': CEL + 'red-coat-trail', 'link_text': 'Read about the trail'}],
 'settling-the-west': [
  {'title': 'John Ware', 'text': 'John Ware came to Alberta in 1882 and became one of its best-known ranchers. Read a printable profile.', 'href': '/ewExternalFiles/5%20John%20Ware.pdf', 'link_text': 'Open the profile (PDF)'},
  {'title': 'Stephan G. Stephansson', 'text': 'An Icelandic poet who farmed near Markerville, Alberta. Read a printable profile.', 'href': '/ewExternalFiles/6%20Stephan%20Stephansson.pdf', 'link_text': 'Open the profile (PDF)'},
  {'title': 'Charles Ora Card', 'text': 'Card led a group of settlers who founded Cardston, Alberta. Read a printable profile.', 'href': '/ewExternalFiles/2%20Charles%20Ora%20Card.pdf', 'link_text': 'Open the profile (PDF)'},
  {'title': 'George Pocaterra', 'text': 'An Italian who ranched and explored in the Alberta foothills. Read a printable profile.', 'href': '/ewExternalFiles/3%20George%20Pocaterra.pdf', 'link_text': 'Open the profile (PDF)'},
  {'title': 'Three more Alberta newcomers', 'text': 'Meet the Csavossy brothers, Jimmie Condon and Wong Yet.', 'links': [['Csavossy brothers (PDF)', '/ewExternalFiles/1%20Barons%20Josef%20&%20Endre%20Csavossy.pdf'], ['Jimmie Condon (PDF)', '/ewExternalFiles/4%20Jimmie%20Condon.pdf'], ['Wong Yet (PDF)', '/ewExternalFiles/7%20Wong%20Yet.pdf']]}],
 'the-famous-five': [
  {'title': 'Emily Murphy', 'text': 'Magistrate, writer and the leader of the Persons Case.', 'links': [['Encyclopedia article', CEL + 'emily-murphy'], ['Printable (PDF)', '/ewExternalFiles/Emily%20Murphy.pdf']]},
  {'title': 'Nellie McClung', 'text': 'Author and speaker who campaigned for the vote.', 'links': [['Encyclopedia article', CEL + 'nellie-letitia-mcclung'], ['Printable (PDF)', '/ewExternalFiles/Nellie%20McClung.pdf']]},
  {'title': 'Louise McKinney', 'text': 'The first woman elected to a legislature in the British Empire.', 'links': [['Encyclopedia article', CEL + 'louise-mckinney'], ['Printable (PDF)', '/ewExternalFiles/Louise%20McKinney.pdf'], ['More (PDF)', '/ewExternalFiles/LouiseMcKinneyAbout.pdf']]},
  {'title': 'Irene Parlby', 'text': 'Rancher, cabinet minister and champion of rural families.', 'links': [['Encyclopedia article', CEL + 'mary-irene-parlby'], ['Printable (PDF)', '/ewExternalFiles/Irene%20Parlby.pdf']]},
  {'title': 'Henrietta Muir Edwards', 'text': 'Founder of groups that helped women and children, and a legal expert on women’s rights.', 'links': [['Encyclopedia article', CEL + 'henrietta-louise-edwards'], ['Printable (PDF)', '/ewExternalFiles/Henrietta%20Muir%20Edwards.pdf'], ['More (PDF)', '/ewExternalFiles/HenriettaEdwardsAbout.pdf']]}],
}
for l in d['lessons']:
    s = l['slug']
    if s in ACT: l['activities'] = ACT[s]
    dd = l.get('dig_deeper') or []
    for c in dd:
        if s in DIG and c['title'] in DIG[s]:
            c['href'], c['link_text'] = DIG[s][c['title']]
    have = {c['title'] for c in dd}
    for c in NEW.get(s, []):
        if c['title'] not in have: dd.append(c)
    if dd: l['dig_deeper'] = dd
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=True, indent=1)
# The NWMP theme keys and chip placements live in tools/stories/nwmp_theme.py
