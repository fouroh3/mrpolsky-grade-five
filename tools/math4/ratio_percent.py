"""Adds 'Ratios and Percents' to Fractions (Alberta Gr5: ratios part-part and part-whole, percent as ratio out of 100). Idempotent."""
import json, pathlib, sys, zlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scenes_ratio
ROOT = pathlib.Path(__file__).resolve().parents[2]
UID, KEY = 'fractions', 'ratios-and-percents'
art = ROOT / f'site/assets/units/{UID}/story'; cards = ROOT / f'site/assets/units/{UID}/cards'
art.mkdir(parents=True, exist_ok=True); cards.mkdir(parents=True, exist_ok=True)
for i in (1, 2, 3): (art / f'ratio-{i}.svg').write_text(scenes_ratio.S[f'ratio-{i}'])
(cards / f'{KEY}.svg').write_text(scenes_ratio.S['ratio-2'])
def mc(text, right, wrong, explain):
    choices = [right] + [w[0] for w in wrong]; fb = [''] + [w[1] for w in wrong]
    k = zlib.crc32(text.encode()) % len(choices); choices.insert(k, choices.pop(0)); fb.insert(k, fb.pop(0))
    return {'q': text, 'choices': choices, 'answer': k, 'explain': explain, 'feedback': fb}
S = lambda n: f'assets/units/{UID}/story/{n}.svg'
L = {
 'slug': KEY, 'path': f'math/{UID}/{KEY}.html', 'card': f'assets/units/{UID}/cards/{KEY}.svg',
 'title': 'Ratios and Percents',
 'seo_title': 'Ratios and Percents for Grade 5: Part-to-Part and Part-to-Whole',
 'intro': 'Compare two amounts with a ratio, then see how a percent is a ratio out of 100 that also has a fraction and a decimal name.',
 'description': 'Grade 5 math lesson on ratios (part-to-part and part-to-whole) and percent as a ratio out of 100, with fraction and decimal equivalents and an interactive paint-and-grid lab.',
 'teaches': 'Write part-to-part and part-to-whole ratios, and show a percent as a fraction, decimal and ratio out of 100.',
 'learn_heading': 'How do I compare two amounts?',
 'learn': [
  {'title': 'A ratio compares two amounts', 'body': 'A ratio tells how two amounts compare. If a paint mix has 2 red drops and 3 blue drops, the ratio of red to blue is 2 to 3. We write it with a colon: 2 : 3. The order matters. Blue to red would be 3 : 2.',
   'say': 'A ratio tells how two amounts compare. Two red drops and three blue drops make a ratio of two to three.'},
  {'title': 'Part-to-part and part-to-whole', 'body': 'A part-to-part ratio compares one part with another part: red to blue is 2 : 3. A part-to-whole ratio compares one part with the whole group: red to all drops is 2 : 5, because 2 + 3 = 5. A part-to-whole ratio can also be written as a fraction. Red is 2/5 of the drops.'},
  {'title': 'Percent means out of 100', 'body': 'A percent is a part-to-whole ratio where the whole is 100. “Per cent” means “for every hundred”. If 37 squares out of 100 are shaded, then 37% are shaded. A hundred grid makes percent easy to see: each little square is 1%.'},
  {'title': 'One amount, many names', 'body': 'The same amount can be a fraction, a decimal, a percent and a ratio. Half is 1/2, 0.5, 50% and 1 out of 2. To change a fraction like 3/5 into a percent, make the denominator 100: multiply top and bottom by 20 to get 60/100, which is 60%. As a decimal, 60/100 is 0.60 or 0.6.'},
  {'title': 'Benchmarks to remember', 'body': '1/2 = 0.5 = 50%. 1/4 = 0.25 = 25%. 3/4 = 0.75 = 75%. 1/10 = 0.1 = 10%. 1/5 = 0.2 = 20%. 1/100 = 0.01 = 1%. Learn these and you can estimate almost any percent.'},
 ],
 'vocab': [['Ratio', 'A comparison of two amounts, written like 2 : 3 or “2 to 3”.'], ['Part-to-part ratio', 'Compares one part of a group with another part, like red drops to blue drops.'], ['Part-to-whole ratio', 'Compares one part with the whole group, like red drops to all drops.'],
           ['Percent', 'A ratio out of 100. The symbol is %.'], ['Equivalent', 'Having the same value, like 1/2, 0.5 and 50%.'], ['Hundred grid', 'A 10 by 10 grid of 100 squares used to show percents.']],
 'quick_check': [
  mc('A bag has 3 red and 5 blue marbles. What is the ratio of red to blue?', '3 : 5', [('5 : 3', 'That is blue to red. Say red first.'), ('3 : 8', 'That compares red to all the marbles. 8 is red plus blue.')], 'Red to blue is part-to-part: 3 : 5.'),
  mc('A bag has 3 red and 5 blue marbles. What fraction of the marbles are red?', '3/8', [('3/5', 'The whole is all 8 marbles, not just the blue ones.'), ('5/8', 'That is the fraction that are blue.')], '3 + 5 = 8 marbles, and 3 of them are red.'),
  mc('If 40 squares out of 100 are shaded, what percent is shaded?', '40%', [('4%', 'Percent means out of 100. 40 out of 100 is 40%.'), ('60%', 'That is the part that is not shaded.')], '40 out of 100 = 40%.'),
 ],
 'explore': {'heading': 'Ratio lab', 'text': 'Count paint drops, shade a hundred grid and match fractions, decimals and percents.', 'type': 'interactive', 'name': 'ratio-lab', 'title': 'Ratio lab', 'height': 600, 'description': 'Part-to-part and part-to-whole ratios with paint drops, then percent on a hundred grid.'},
 'examples': [
  {'title': '4 yellow and 6 green beads', 'steps': ['Yellow to green is part-to-part: 4 : 6.', 'There are 4 + 6 = 10 beads in all.', 'Yellow to all is 4 : 10, or the fraction 4/10. That is 40/100, so 40% are yellow.']},
  {'title': 'Change 7/20 into a percent', 'steps': ['Make the denominator 100: 20 × 5 = 100.', 'Multiply the top by 5 too: 7 × 5 = 35.', '7/20 = 35/100 = 35% = 0.35.']},
 ],
 'misconception': {'claim': '“The ratio 2 : 3 means 2 out of 3.”', 'why': 'Not always. 2 : 3 as a part-to-part ratio compares two groups: 2 of one kind for every 3 of the other. There are 5 in all, so the part-to-whole is 2 out of 5.'},
 'guided': {'problem': 'A class has 12 girls and 8 boys. Find the ratio of girls to the whole class, and the percent of the class that are girls.', 'steps': [
  {'q': 'How many students are in the class?', 'answers': ['20'], 'hint': 'Add girls and boys.', 'explain': '12 + 8 = 20 students.'},
  {'q': 'The ratio of girls to the whole class is 12 : ?', 'answers': ['20'], 'hint': 'The whole class is the second number.', 'explain': 'Girls to whole class is 12 : 20.'},
  {'q': 'Write 12/20 with denominator 100. What is the top number?', 'answers': ['60'], 'hint': '20 × 5 = 100. Multiply 12 by 5.', 'explain': '12 × 5 = 60, so 12/20 = 60/100.'},
  {'q': 'What percent of the class are girls?', 'answers': ['60', '60%'], 'hint': '60 out of 100.', 'explain': '60 out of 100 is 60%.'}]},
 'practice': [
  mc('A recipe uses 2 cups of flour for every 1 cup of sugar. What is the ratio of flour to sugar?', '2 : 1', [('1 : 2', 'That is sugar to flour.'), ('2 : 3', 'That compares flour to the whole mix.')], 'Flour first, then sugar: 2 : 1.'),
  mc('Out of 10 fruits, 7 are apples. What fraction are apples?', '7/10', [('7/3', 'The whole is 10, not 3.'), ('3/10', 'That is the fraction that are not apples.')], '7 of 10 are apples.'),
  mc('What is 3/5 as a percent?', '60%', [('35%', 'Make the denominator 100: multiply top and bottom by 20.'), ('30%', '3/10 would be 30%. Here the whole is 5.')], '3/5 = 60/100 = 60%.'),
  mc('Which is equal to 0.25?', '25%', [('2.5%', 'Percent is out of 100. 0.25 = 25/100.'), ('52%', 'Digits in the wrong order.')], '0.25 = 25/100 = 25%.'),
  mc('Which is the same amount as 1/2?', '50%', [('12%', 'Half of 100 is 50.'), ('20%', '1/5 is 20%. Half of 100 is 50.')], '1/2 = 50/100 = 50%.'),
  mc('Which amount is the largest?', '3/4', [('0.7', '0.7 = 70%. 3/4 = 75%.'), ('65%', '3/4 = 75%, which is more than 65%.')], '3/4 = 75%. That beats 0.7 (70%) and 65%.'),
 ],
 'connections': {'real_world': 'Ratios and percents are everywhere: a sale of 25% off, a battery that is 80% full, a hockey team that wins 3 of every 5 games. Stores and phones use them to show you how much of something you have.', 'think': 'Your phone is at 40% battery. Write that as a fraction, a decimal and a ratio out of 100.'},
 'activities': [
  {'type': 'video', 'provider': 'Primary Explained', 'title': 'Percent: a fraction out of one hundred (Grade 5)', 'url': 'https://www.youtube.com/watch?v=DUIH2We92J8', 'desc': 'A 4-minute lesson on percent as a fraction out of 100.'},
  {'type': 'video', 'provider': 'Math Antics', 'title': 'What Are Percentages?', 'url': 'https://www.youtube.com/watch?v=JeVSmq1Nrpw', 'desc': 'A fun 9-minute introduction to percentages.'},
  {'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up ratio, percent and other math words.'}],
 'challenge': {'title': 'Design a color mix', 'text': 'Choose two colors and a ratio, like 3 : 2. Draw the drops. Write the part-to-part and part-to-whole ratios, then the percent of each color. Check that the two percents add to 100.'},
 'grownups': 'Look for percents together on food labels, phone batteries and store signs. Ask your child to say each one as a fraction out of 100.',
 'big_picture': {'hook': 'The same amount can have many names: a ratio, a fraction, a decimal and a percent.', 'question': 'How can I compare two amounts, and how does a percent fit in?', 'outcome': 'Write part-to-part and part-to-whole ratios, and show a percent as a fraction, decimal and ratio.'},
 'builds': 'Ratios and percents',
 'dig_deeper': [{'title': 'Why is it called a percent?', 'text': '“Per cent” comes from the Latin per centum, which means “by the hundred”. A fraction with denominator 100 is easy to compare, which is why percents are everywhere.'}],
 'video': {'provider': 'youtube', 'id': '3WAxtdMawCA', 'title': 'Ratios | Part-to-Part vs. Part-to-Whole | Math with Mr. J', 'channel': 'Math with Mr. J', 'minutes': 2.2, 'notice': 'A short video that shows the difference between comparing parts and comparing a part to the whole.'},
 'wow_facts': {'title': 'Wait, really?', 'items': [['Per centum', 'is Latin for “by the hundred”. That is where the word percent comes from.'], ['Augustus', 'a Roman emperor, put a tax of 1/100 on goods sold at auction. Working it out was the same as finding 1%.'], ['logos', 'is the ancient Greek word that early translators turned into the Latin ratio, which means “reason”.']]},
 'story': {'kicker': 'A true story', 'title': 'A tax of one in a hundred', 'label': 'Where percents and ratios got their names.', 'no_hero': True,
  'panels': [
   {'img': S('ratio-1'), 'alt': 'A tall board holding a hundred coins with one gold coin, between Roman columns and two people', 'title': 'One coin in every hundred', 'text': 'The Roman emperor Augustus put a tax of 1/100 on goods sold at auction. It was called the centesima rerum venalium. Finding it was the same as finding 1%. For every 100 coins a sale earned, 1 coin went to the tax.'},
   {'img': S('ratio-2'), 'alt': 'A desk with an open ledger showing a percent sign next to a candle lantern', 'title': 'The sign that grew from two words', 'text': 'The word percent comes from Latin per centum, “by the hundred”. The percent sign grew from the Italian words per cento. People shortened “per” and drew the “cento” as two small circles with a line between them, giving us today’s sign.'},
   {'img': S('ratio-3'), 'alt': 'Two lines of different lengths drawn in sand while two people in robes watch near white columns', 'title': 'Comparing lengths with logos', 'text': 'In his book Elements, the Greek mathematician Euclid defined a ratio as a comparison between two quantities of the same kind, like length with length. The Greek word for it was logos. Early translators turned it into the Latin ratio, which means “reason”.'}],
  'wonder': {'title': 'Try it', 'text': 'Draw a line 4 cm long and another 10 cm long. Write the ratio of short to long. Then write the short line as a fraction of the long line, and as a percent.'},
  'source': 'Wikipedia: Percentage; Ratio'},
}
if __name__ == '__main__':
    p = ROOT / f'content/units/{UID}.json'; u = json.loads(p.read_text())
    ls = [l for l in u['lessons'] if l['slug'] != KEY]; ls.append(L); u['lessons'] = ls
    gs = [g for g in u['lesson_groups'] if g['title'] != 'Ratios and percents']
    gs.append({'title': 'Ratios and percents', 'text': 'Compare amounts and think out of 100.', 'lessons': [KEY]}); u['lesson_groups'] = gs
    goal = 'I can write part-to-part and part-to-whole ratios and show a percent as a fraction, decimal and ratio.'
    if goal not in u['goals']: u['goals'].append(goal)
    p.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n'); print('lessons', len(ls))
