P = []
def add(unit, lesson, **k): P.append((unit, lesson, k))

add('informed-citizenship','sources-and-perspectives', name='Nellie Bly', role='Reporter, 1864–1922', where='New York City', when='1887–1890', accent='#b91c1c',
 scene='A newspaper office clatters with typewriters and shouting. A young woman with a notebook strides toward you.',
 intro="Hello, I'm Nellie Bly, reporter for the New York World. I find out what is really happening, then I tell the public. Facts first, folks!",
 mindset='Do not just repeat what powerful people say. Go and see for yourself.',
 world=['Reports for the New York World newspaper','Goes undercover to learn the truth','Races around the world for a story'],
 qa=[
 {'q':'How did you become a reporter?','a':'A Pittsburgh newspaper printed a column saying girls were only good for homemaking. I wrote an angry letter to the editor. He liked my writing so much that he gave me a job!'},
 {'q':'What was your most daring story?','a':'In 1887 I pretended to be ill and was sent to an asylum for women on Blackwell\'s Island. After ten days, I came out and wrote about the cold rooms, bad food and cruel treatment. Why believe a rumour when you can look yourself?'},
 {'q':'Did the story change anything?','a':'Yes. People were shocked. Officials looked into it, and the city gave much more money to care for the patients. A true story told well can change a rule.'},
 {'q':'Why did you race around the world?','a':'A famous book had a character who travelled around the world in 80 days. I wanted to beat that. I left New York on November 14, 1889, and I was home in 72 days, with just one small bag.'},
 {'q':'How do you know a source is trustworthy?','a':'I ask: Who is telling me this? Were they there? What would they gain? Then I check with a second person. One voice is a clue. Two voices that agree are better.'},
 {'q':'What do you want people to remember?','a':'Be curious and be brave, but also be fair. Report what you saw, not what you wish you had seen.'}],
 source='Based on Britannica, the Library of Congress and Nellie Bly\'s own books. Imagined conversation; the facts are real.')

add('informed-citizenship','ways-to-help', name='Terry Fox', role='Runner and fundraiser, 1958–1981', where='Port Coquitlam, B.C.', when='1980', accent='#dc2626',
 scene='You stand beside a highway in Ontario. A young man with curly hair hops, then steps, then hops again on an artificial leg.',
 intro="Hi. I'm Terry. I'm running across Canada to raise money for cancer research. I run about a marathon every day.",
 mindset='Dreams are made if people try. One person can start something much bigger than themselves.',
 world=['Runs about 42 km (a marathon) a day','Has an artificial right leg','Wants a dollar from every Canadian'],
 qa=[
 {'q':'Why are you running?','a':'When I was 18, I had a cancer called osteosarcoma, and my right leg was taken off above the knee. In the hospital I saw kids who were very sick, and I decided to do something.'},
 {'q':'Where did you start?','a':'On April 12, 1980, in St. John\'s, Newfoundland. I dipped my artificial leg in the Atlantic Ocean. My plan was to dip it again in the Pacific Ocean at the end.'},
 {'q':'How much are you trying to raise?','a':'One dollar from every Canadian, which was about 24 million dollars. At first not many people noticed. But as I ran through towns, the crowds got bigger.'},
 {'q':'What is a hard day like?','a':'It hurts, I will not pretend. The leg rubs and I get tired. But I think about the people in the hospital. If they can keep going, so can I.'},
 {'q':'Why did your run stop?','a':'On September 1, 1980, near Thunder Bay, Ontario, I had to stop. The cancer had come back in my lungs. I had run 5,373 kilometres in 143 days. I hoped to finish, but I could not.'},
 {'q':'What happened after that?','a':'Canadians kept giving. By February 1981, the Marathon of Hope had raised over 24 million dollars. I died on June 28, 1981, at age 22. Each year, people still run in the Terry Fox Run, in Canada and in other countries.'}],
 source='Based on the Terry Fox Foundation, The Canadian Encyclopedia and Library and Archives Canada. Imagined conversation; the facts are real.')

add('informed-citizenship','speaking-up', name='Viola Desmond', role='Businesswoman, 1914–1965', where='Halifax and New Glasgow, Nova Scotia', when='1946', accent='#7c2d12',
 scene='A November evening in 1946. You are in a small-town movie theatre, and a woman in a neat hat has just refused to move seats.',
 intro="Good evening. I run a beauty business in Halifax. I teach young Black women a skill so they can support themselves. Tonight I only wanted to see a movie.",
 mindset='Be polite, be calm, and do not agree to be treated as less than anyone else.',
 world=['Owns a beauty salon and school','Travels to Sydney, N.S., for business','Refuses an unfair rule at a theatre'],
 qa=[
 {'q':'What happened at the theatre?','a':'On November 8, 1946, my car broke down in New Glasgow, so I went to the Roseland Theatre while it was repaired. I sat on the main floor, where I could see better. The ticket seller had sold me a balcony ticket, because that theatre kept the main floor for white people only.'},
 {'q':'What did you do?','a':'The manager told me to move. I would not. I had not been told this rule when I bought my ticket, and I believed it was wrong. They called a policeman who took me out of the theatre, and I spent the night in a cell.'},
 {'q':'What was the charge?','a':'They said I cheated the government of one cent in tax, the difference between the balcony and main-floor ticket prices. They fined me 20 dollars. It was never really about a cent. It was about race.'},
 {'q':'Did anyone help you?','a':'Yes. Carrie Best printed my story in her newspaper, The Clarion, and Black Nova Scotians raised money to appeal. The court still ruled against me. But people had started talking.'},
 {'q':'Were you ever pardoned?','a':'After my death. In 2010 the Nova Scotia government gave me a free pardon and apologised. In 2018 my face appeared on the Canadian ten-dollar bill.'},
 {'q':'What do you want students to remember?','a':'Speak up when something is unfair. You may not win the same day. But you can start people thinking, and change comes after that.'}],
 source='Based on The Canadian Encyclopedia, the Bank of Canada and Nova Scotia\'s Viola Desmond pages. Imagined conversation; the facts are real.')

add('regions-of-canada','great-lakes', name='Jacques Cartier', role='French sea captain, 1491–1557', where='The St. Lawrence River', when='1534–1536', accent='#1e40af',
 scene='A small wooden ship sits in a river bigger than any you have seen. A bearded sailor in a heavy coat studies the shore.',
 intro="Good day. I am Jacques Cartier of Saint-Malo, in France. King François sent me to find a sea road to Asia. Instead I found a mighty river.",
 mindset='What is not on any map is worth a voyage. But I looked for gold and spice, and I did not first ask whose land it was.',
 world=['Sails from Saint-Malo, France','Meets the Stadaconans and the Hochelagans','Looks for a route to Asia'],
 qa=[
 {'q':'Why did you sail here?','a':'The King wished a western passage to the riches of Asia, as Spain and Portugal had found. In 1534 I crossed the Atlantic in only twenty days and explored the Gulf of St. Lawrence.'},
 {'q':'Did you find the way to Asia?','a':'No. In 1535, I sailed far up the great river, to the village of Stadacona (where Quebec City is now) and farther to Hochelaga (now Montreal). The rapids stopped my ships. It was not the road to Asia.'},
 {'q':'Who lived here?','a':'The Iroquoian people of the St. Lawrence Valley, whose villages had longhouses and fields of corn, beans and squash. They knew this river and land long before any French ship came.'},
 {'q':'How did you survive the winter?','a':'Badly. Ice trapped our ships, and a sickness called scurvy (caused by lacking vitamin C) killed about 25 of my men. The people of Stadacona showed us a tea from tree leaves that cured it. Without that help, we may all have died.'},
 {'q':'Where does the name Canada come from?','a':'Two young men told us about "kanata", their word for a village. I wrote it down for the whole region. That is how the word "Canada" began.'},
 {'q':'Did you treat people fairly?','a':'Not always. In 1534 I took two sons of Chief Donnacona to France, and in 1536 I took the chief himself and others, too. Most never saw their homes again. Do not think only of my voyages. Think of those who were taken.'}],
 source='Based on The Canadian Encyclopedia, Parks Canada and Library and Archives Canada. Imagined conversation; the facts are real.')

add('regions-of-canada','great-lakes', name='Donnacona', role='Chief (agouhanna) of Stadacona', where='Stadacona, now Quebec City', when='1534–about 1539', accent='#065f46',
 scene='A village of long bark houses stands beside the river. A tall leader in a cloak of furs greets the strange ships.',
 intro="I am Donnacona. My people live in Stadacona, a village of many longhouses. We have our fields and our fishing, and we have seen strange ships on the river.",
 mindset='A leader keeps his people safe, shares fairly, and listens before he speaks. Visitors are welcome if they come in peace.',
 world=['Leads the village of Stadacona','Trades fish, furs and corn','Tells stories of lands upriver'],
 qa=[
 {'q':'What do you think when the French arrive?','a':'We are curious. They wear strange clothes and come in big ships. Our people trade furs, food and knowledge with them. But I am careful. A guest who does not ask permission is a worry.'},
 {'q':'What was your village like?','a':'Longhouses made of bark, with many families inside each. We grow corn, beans and squash, fish the river, and hunt. In winter, the smoke curls up from every roof.'},
 {'q':'Why did the French sailors get sick?','a':'It was winter and they ate little fresh food. Our people showed them a tea from the leaves and bark of a tree, which they call annedda. They got well. We shared what we knew.'},
 {'q':'What did you tell Cartier?','a':'I told him of lands far upriver, rich with metal and furs, which my people called the Kingdom of Saguenay. Many historians think the stories were partly true and partly what Cartier wished to hear.'},
 {'q':'What happened to you?','a':'In 1536 Cartier tricked us and took me and nine others to France. I told the King of the lands I knew. I never returned home. I died in France a few years later.'},
 {'q':'What do you want students to remember?','a':'That this land was a home before it was a map. Our village was real, and the people of Stadacona were generous. We were not just a stop on someone else\'s journey.'}],
 source='Based on The Canadian Encyclopedia and Parks Canada. Donnacona is known mostly through Cartier\'s own records, so some details are uncertain. Imagined conversation.')

add('regions-of-canada','interior-plains', name='Crowfoot (Isapo-muxika)', role='Head chief of the Siksika (Blackfoot) Nation, about 1830–1890', where='Blackfoot Crossing, Alberta', when='1870s–1880s', accent='#92400e',
 scene='You stand on the open prairie beside the Bow River. The grass moves like water, and a leader in a feathered headdress looks across it.',
 intro="I am Isapo-muxika, known as Crowfoot. My people, the Siksika, have lived on these plains for a very long time. We followed the buffalo, and the buffalo fed us.",
 mindset='A chief thinks about the next winter, and the winters of his grandchildren. When the world changes, you protect your people first.',
 world=['Leads the Siksika (one of the Blackfoot nations)','Lives on the plains of today\'s Alberta','Faces the loss of the buffalo'],
 qa=[
 {'q':'How did your people live?','a':'We moved with the seasons and the great buffalo herds. The buffalo gave us food, hides for tipis and clothing, and bone for tools. Almost nothing was wasted.'},
 {'q':'What happened to the buffalo?','a':'By the late 1870s, the herds were nearly gone, from heavy hunting for hides and settlers\' pressure on the land. My people were hungry. That changed everything.'},
 {'q':'What is Treaty 7?','a':'In September 1877, at Blackfoot Crossing, our leaders and the Queen\'s government signed an agreement. In it we shared the land and the government promised help, food and farm tools. Many of the promises were not kept well.'},
 {'q':'Who were the other nations?','a':'The Kainai (Blood), the Piikani (Peigan), the Stoney Nakoda and the Tsuut\'ina signed Treaty 7 too. We had our own languages and customs, but we shared the plains.'},
 {'q':'Why did you allow the railway?','a':'In 1883 the Canadian Pacific Railway wanted to cross our land. I judged that I could not stop it, and I hoped for fair treatment. I made peace, and I did not want my people hurt.'},
 {'q':'What do you want people to remember?','a':'That the Siksika are still here. I died in 1890, but our nation lives on near Gleichen, Alberta. Our history is not only in the past.'}],
 source='Based on The Canadian Encyclopedia, Siksika Nation and Glenbow. Imagined conversation; the facts are real.')
