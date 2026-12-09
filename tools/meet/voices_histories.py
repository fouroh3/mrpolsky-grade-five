"""Voice rewrite for hiStories of Canada 'Meet the people' characters.
Each entry overrides intro/mindset/qa by character name. Facts stay as already checked on the site;
new facts are limited to well-documented ones. Run: python3 tools/meet/voices_histories.py"""
import json, sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'content/units/stories-of-canada.json'

V = {}
def qa(*pairs): return [{'q': q, 'a': a} for q, a in pairs]

V['A railway worker in the BC mountains'] = dict(
 intro="Good day to you. The company wrote down my hands, not my name. I crossed the Pacific to blast a road through these mountains.",
 mindset="The work is dangerous and the pay is unfair. But my family back home is counting on every dollar.",
 qa=qa(
  ("Why is the work so dangerous?", "We hang in baskets over the cliff and pack blasting powder into the rock. Light the fuse, pull up fast, and hope. Some men were not pulled up fast enough. Hundreds of workers died, and most of their names were never written down."),
  ("Why did you leave home?", "In my village the harvests failed and children went hungry. Men told us there was work in Gold Mountain. That is our name for Canada. So I came, and I send my wages home."),
  ("Is the pay fair?", "No. I earn about a dollar a day, and out of that I buy my own food and tools. White workers beside me earn more for the very same work. I say so quietly, because loud men lose their jobs."),
  ("What do you eat and drink?", "Rice, dried fish and tea, when the supply wagon gets through. In winter we are cold and tired, and we take care of each other."),
  ("What happens when the railway is done?", "Listen, because history knows more than I do. The last spike goes in at Craigellachie on November 7, 1885. Then Canada puts a tax on Chinese newcomers, so many families cannot join their fathers and sons. In 2006 the government said sorry."),
  ("What do you want people to remember?", "That the railway is not only a story about famous men in tall hats. It was built by workers like me. Say our work out loud.")))

V['Jerry Potts'] = dict(
 intro="Hello. I do not waste words. I know this country and I speak Blackfoot, Cree, English and more. That is why they came looking for me.",
 mindset="The land is a map in my head. I see every river, hill and trail, even in the dark.",
 qa=qa(
  ("Why did the Mounties need you?", "They had no good maps and the prairie looks the same in every direction. Their first guide lost the way. I did not. I knew where the water was, and where the people were."),
  ("What did you do?", "In 1874 I led them to the Oldman River, and I told them where to build Fort Macleod. Then I stayed with the police for about twenty years."),
  ("How do you speak so many languages?", "My father was Scottish. My mother's people were of the Blackfoot Confederacy. I grew up between two worlds, so I learned to talk in both."),
  ("What is an interpreter?", "Someone who carries words from one language to another, and tries to carry the meaning too. If I get it wrong, people can end up angry or afraid."),
  ("Where were you born?", "Near Fort McKenzie, in what is now Montana. That was fur-trade country, with many peoples and many languages."),
  ("Were you at Treaty 7?", "Yes. In 1877 chiefs and government men met at Blackfoot Crossing, and I helped each side understand the other. I am proud of that work, but I know treaties are a big part of this story, and they are still talked about today.")))

V['John Ware'] = dict(
 intro="Mornin'. I am a cowhand, and a good one. Horses and cattle make sense to me. If you want to know a man, watch how he treats his animals.",
 mindset="Work hard, be fair, and let your skill speak for you.",
 qa=qa(
  ("How did you get to Alberta?", "I was born into slavery in the United States. When slavery ended, I went to work with cattle. In 1882 I helped drive a big herd north from Montana to Alberta. I liked the country, so I stayed."),
  ("Why are you famous?", "For my way with horses and cattle. If a horse was too wild for other men, folks brought it to me. Neighbours also said I was kind, and I was glad of that."),
  ("Was it hard being one of the only Black ranchers in the West?", "Some folks treated me unfairly. But I showed up, worked hard, and people saw what I could do. Skill is a good answer to unfair talk."),
  ("What did you do after the drive?", "I worked on big ranches, then I started my own. I married Mildred Lewis, and we raised a family in Alberta."),
  ("What do people remember about you today?", "I died in 1905. Now there is a creek, a school, and a painting with my name on it. I am glad, but I would rather have a good horse.")))

V['Stephan G. Stephansson'] = dict(
 intro="Good evening, friend. By day I am a farmer. By night I am a poet. I write in Icelandic, the language of my childhood.",
 mindset="A person can work the land and also think big thoughts about the world.",
 qa=qa(
  ("Why did you leave Iceland?", "Farmland was scarce, and the winters were hard. Canada offered land of our own. Many Icelanders went west, and I followed."),
  ("When do you write poems?", "At night, after the animals are fed and the work is done. My collection is called Andvökur. It means “sleepless nights”, and the name fits."),
  ("What do you write about?", "Nature, peace and fairness. I did not like war. When the Great War came, I wrote against it, even when that was not a popular thing to do."),
  ("Why do you write in Icelandic and not English?", "My language holds my home. If I let it go, I let part of myself go. People in Iceland read my poems too."),
  ("What do people call you?", "Some people call me the Poet of the Rocky Mountains, because I live in the foothills of Alberta. I think that is a kind name."),
  ("Where is your home now?", "Near Markerville. Alberta keeps my farmhouse as a historic site, so visitors can see where the poet lived.")))

V['Charles Ora Card'] = dict(
 intro="Welcome. I am a church leader, and I led families north to Canada to build a town. We wanted to live in peace.",
 mindset="Our people were treated badly for our beliefs. We wanted a place to live, work and worship in peace.",
 qa=qa(
  ("Why did you come to Canada?", "In 1886 I travelled north to find a new home for my people. We were facing religious persecution. That means being treated badly because of what you believe. Southern Alberta had open land and a promise of welcome."),
  ("What did the settlers bring?", "Hard work, and skill. Many of us were farmers who knew about irrigation. That means bringing water to dry land through ditches and canals. We worked with the government to build a system, and farms and ranches still use it today."),
  ("How big was your community?", "By 1891, nearly 400 of us lived in the area. We built homes, a school, a church and a store. Our town was named Cardston."),
  ("What was hard about starting over?", "The first winters were very cold, and we built with what we had. Neighbours helped neighbours."),
  ("What is your legacy?", "The town of Cardston carries my name. Many people in southern Alberta today are descendants of those first settlers.")))

V['George Pocaterra'] = dict(
 intro="Buongiorno! I came to Canada with $3.75 in my pocket and a head full of dreams. I have no regrets.",
 mindset="I was born rich in Italy. I chose a harder life in the West because it was mine.",
 qa=qa(
  ("How did your life change?", "I was born in 1882 into a wealthy family that ran a textile business in Italy. In 1903 I stepped off the train in Winnipeg in a blizzard with just $3.75. Rich to poor in one cold day, ha!"),
  ("What did you do in Canada?", "I worked on farms in Manitoba, then moved to the Highwood River area in Alberta. I trapped, prospected for minerals, and built the 2,000-acre Buffalo Head Ranch."),
  ("Who were your friends?", "I became friends with the Stoney people, and I learned a lot from them about the mountains, the animals and the weather. Good friends are worth more than money."),
  ("Why did you leave and come back?", "In 1933 I sold the ranch and went to Italy to be with my wife, Norma Piper. She was a Calgary-born opera singer. When war began, her career ended, and we came home to the Alberta foothills. In 1955 we settled in Calgary."),
  ("What would you tell a newcomer?", "Be curious. Learn the language, learn the land, and listen to people who were here before you.")))

V['Jimmie Condon'] = dict(
 intro="Pleased to meet you! They call me Jimmie, and I run a tea room in Calgary. Come in, sit down, there is always a table.",
 mindset="A newcomer can give a lot back to the city that welcomes them.",
 qa=qa(
  ("Where were you born?", "In 1889, in Hora, near Istanbul, to a Greek family. My name was Demetrious. I changed it to Jimmie to fit into my new country. I know some people feel they must do that. It was my choice."),
  ("How did you end up in Calgary?", "I moved to New York in 1910, then travelled across the United States, learning English and the restaurant business. I arrived in Calgary in 1912, and in 1913 I opened the Mount Royal Tea Room."),
  ("How did you learn English?", "By listening, by asking, and by making mistakes out loud. A restaurant is a good school, because everyone talks."),
  ("What did you give back?", "From 1919 to 1942 I sponsored amateur sports in Calgary. I supported community causes, and I helped send aid to Greece during the war."),
  ("How are you remembered?", "A Calgary arena and a scholarship carry my name. I am in the Alberta Sports Hall of Fame. Not bad for a tea room owner!")))

V['Josef and Endre Csavossy'] = dict(
 intro="Good day to you. We are brothers, and we were barons in Hungary. In Alberta we mostly smell like horses, and we like it.",
 mindset="We lost much of our family's wealth in the war. We started again where the land was open.",
 qa=qa(
  ("Why did you leave Hungary?", "Our parents died in 1911, and during the First World War much of our family's wealth was lost. We thought, why not start over somewhere big and open?"),
  ("What did you bring?", "More than most settlers. Money, belongings and education. We shipped a whole train carload of silver, art, books and Hungarian treasures."),
  ("What did you do in Alberta?", "We bought land near Cochrane and started the Bow River Ranch. We hired experienced ranch hands, and the ranch did well."),
  ("What did each of you do?", "Endre became a lawyer. Josef learned to fly and owned his own airplane. Not many ranchers could say that!"),
  ("Was it easy for you?", "Easier than for many newcomers, and we know it. We had money and schooling. Many families who came with nothing worked far harder for far less.")))

V['Wong Yet'] = dict(
 intro="Welcome. I am Wong Yet. I came to work on the railway, and I stayed to serve this town. Please, have a seat.",
 mindset="Work hard, serve the town well, and make a home here.",
 qa=qa(
  ("How did you come to Canada?", "I came from China in 1895 to work for the Canadian Pacific Railway. In 1897 I settled in Olds, and I opened a laundry and a restaurant."),
  ("What happened to the restaurant?", "A fire destroyed it in 1912. That was a bitter day. But we rebuilt on the main street, and my son, Wong Pond, joined me."),
  ("Who ran it after you?", "Later, my grandson Frank joined in 1922 and ran the restaurant until 1972. Our family served this town for three generations."),
  ("What did your family give to the town?", "We built a theatre, a pool hall and a barbershop. We supported local sports, community activities and our church."),
  ("Was it easy being a Chinese businessman?", "Not always. There were unfair laws and unkind words. But we wanted to be good neighbours, and people came to know us by our work.")))

# ----- the Famous Five -----
V['Emily Murphy'] = dict(
 intro="Good day. I am a judge in Edmonton, and I write books under the name Janey Canuck. Some people say I am not a “person”. I intend to prove them wrong.",
 mindset="If the law is unfair, ask the law to change.",
 qa=qa(
  ("What happened when you became a judge?", "In 1916 I was named a magistrate in Edmonton, the first woman magistrate in the British Empire. Soon a lawyer argued that my decisions did not count, because under the law a woman was not a “person”. That is where the Persons Case began for me."),
  ("Why do you need the court?", "Lawyers argued that my decisions were not legal, because I am a woman. I want a clear ruling."),
  ("Why ask the Supreme Court?", "It decides what the law means. Under a rule in the Supreme Court Act, five people can ask it a question, and the court has to answer."),
  ("How did the case end?", "The Supreme Court of Canada said no. So we appealed to the highest court of the British Empire, the Privy Council in London. On October 18, 1929 it said yes. Women are persons."),
  ("Who is Janey Canuck?", "That is my pen name. I wrote books and newspaper articles about life on the prairies as Janey Canuck."),
  ("What do people say about your ideas?", "Many people admired me, and some did not. I also held beliefs that were wrong and unfair. I backed an Alberta law that allowed some people to be sterilized, and I wrote racist things about Chinese Canadians and others. Heroes can be wrong. We can honour the good they did and still say plainly what they got wrong.")))

V['Nellie McClung'] = dict(
 intro="Well, hello! They tell me I am very good at making people laugh and think at the same time. I hope that is true, because that is how I get things done.",
 mindset="Never retract, never explain, never apologize, get the thing done and let them howl.",
 qa=qa(
  ("Where did you grow up?", "I was born in Ontario and grew up on a farm in Manitoba. The prairie taught me to speak up, because nobody can hear you if you whisper in a wide-open space."),
  ("How did you help women get the vote?", "In 1914 in Winnipeg we staged a play called the Mock Parliament. Women ran the parliament, and men begged them for the vote. I played the premier and teased the men. People laughed, and then they listened."),
  ("Did it work?", "It did! In 1916 Manitoba became the first province to give women the vote. Alberta and Saskatchewan followed that same year."),
  ("Why did you join the Persons Case?", "Winning the vote was not enough. Women also needed to be allowed to hold public office, even a seat in the Senate."),
  ("Were you ever in politics yourself?", "Yes. From 1921 to 1926 I was a member of the Alberta legislature in Edmonton."),
  ("Was everything you said fair?", "No. Like others in my time, I supported some ideas that harmed people. Honest history includes that.")))

V['Louise McKinney'] = dict(
 intro="Good day. I was the first woman elected to a legislature in the whole British Empire. I did not do it for the glory. I did it for the families who needed someone to speak for them.",
 mindset="If a law hurts families, change the law.",
 qa=qa(
  ("What is temperance?", "A movement that wanted less alcohol, because many families were hurt when parents spent wages on drink. I believed it, and I worked for it."),
  ("When could women vote in Alberta?", "Alberta women won the vote and the right to run for office in 1916. That is why I could stand for election in 1917."),
  ("What did you do in the legislature?", "I pushed for laws that helped families. One was the Dower Act, so a widow could not lose the family farm."),
  ("What did you work for?", "Votes for women, laws that protected women and children, and a fairer place for families."),
  ("Why is it hard to be one of the first?", "You are watched, and the doors stay closed unless you push. But when you push one open, you hold it for the next person.")))

V['Irene Parlby'] = dict(
 intro="How do you do? I came from England to a ranch near Alix, Alberta, and I never expected to be in politics. Do sit down, the kettle is on.",
 mindset="Farm families deserve good schools, hospitals and a fair say.",
 qa=qa(
  ("Where did you live?", "After I married, I moved to a ranch near Alix. Life was hard and far from town, and I saw how lonely farm women could be."),
  ("What was the United Farm Women of Alberta?", "A group that helped farm families get doctors, nurses and schools. I was its first president."),
  ("Why were you called the “reluctant politician”?", "Because I did not set out to be one. But farm women asked me to speak for them, so I did. I was elected to Alberta's legislature in 1921 and later served in the cabinet."),
  ("What did farm families need?", "Hospitals, nurses, schools and roads, because everything was so far away."),
  ("What did the Persons Case mean to you?", "It proved that women belonged in public life, not only at home.")))

V['Henrietta Muir Edwards'] = dict(
 intro="Good day. Forgive me if I speak carefully. I am a student of the law, and I believe that a woman who knows the law is a woman who can change it.",
 mindset="You cannot change a law until you know it.",
 qa=qa(
  ("Why write a book about the law?", "Many women did not know what rights they did not have. A book let them see how unfair the law was."),
  ("What did you write?", "A guide to the laws about women in Alberta, so women could read for themselves what the law said about them."),
  ("What did you help start?", "In 1893 I helped found the National Council of Women of Canada. I also helped start groups that helped working women, and the Victoria Order of Nurses."),
  ("How did you join the case?", "I was one of five people who signed the question that went to the Supreme Court."),
  ("You were almost 80. Why keep going?", "Because the work was not finished. Age is no reason to stop caring about fairness.")))

def main(dry=False):
    d = json.loads(P.read_text())
    n = 0
    for l in d['lessons']:
        for p in l.get('meet') or []:
            if isinstance(p, dict) and p['name'] in V:
                p.update({k: v for k, v in V[p['name']].items()}); n += 1
    if not dry: P.write_text(json.dumps(d, indent=1, ensure_ascii=False))
    print('updated', n, 'cards')
if __name__ == '__main__': main('--dry' in sys.argv)
