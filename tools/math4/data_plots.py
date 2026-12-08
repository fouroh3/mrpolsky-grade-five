"""Adds 'Frequency, Mode and Data Displays' to Data and Probability (Alberta Gr5: frequency, mode, closed/open questions, dot plots, stem-and-leaf). Idempotent."""
import json, pathlib, sys, zlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scenes_data
ROOT = pathlib.Path(__file__).resolve().parents[2]
UID, KEY = 'data-probability', 'frequency-mode-and-plots'
art = ROOT / f'site/assets/units/{UID}/story'; cards = ROOT / f'site/assets/units/{UID}/cards'
art.mkdir(parents=True, exist_ok=True); cards.mkdir(parents=True, exist_ok=True)
for i in (1, 2, 3): (art / f'data-{i}.svg').write_text(scenes_data.S[f'data-{i}'])
(cards / f'{KEY}.svg').write_text(scenes_data.S['data-1'])
def mc(text, right, wrong, explain):
    choices = [right] + [w[0] for w in wrong]; fb = [''] + [w[1] for w in wrong]
    k = zlib.crc32(text.encode()) % len(choices); choices.insert(k, choices.pop(0)); fb.insert(k, fb.pop(0))
    return {'q': text, 'choices': choices, 'answer': k, 'explain': explain, 'feedback': fb}
S = lambda n: f'assets/units/{UID}/story/{n}.svg'
L = {
 'slug': KEY, 'path': f'math/{UID}/{KEY}.html', 'card': f'assets/units/{UID}/cards/{KEY}.svg',
 'title': 'Frequency, Mode and Data Displays',
 'seo_title': 'Frequency Tables, Mode, Dot Plots and Stem-and-Leaf Plots: Grade 5',
 'intro': 'Ask a good question, count the answers, find the mode, and show your data three ways: a frequency table, a dot plot and a stem-and-leaf plot.',
 'description': 'Grade 5 math lesson on frequency, mode (none, one or many), closed and open-ended survey questions, frequency tables, dot plots and stem-and-leaf plots, with an interactive plot lab.',
 'teaches': 'Collect and organize data with frequency tables, dot plots and stem-and-leaf plots, and find the mode.',
 'learn_heading': 'How do I make data easy to read?',
 'learn': [
  {'title': 'Start with a good question', 'body': 'A closed question has a list of choices: “Which is your favourite fruit: apple, banana, grape or orange?” An open-ended question lets people answer in their own words: “What is your favourite fruit?” Closed questions are easy to count. Open-ended questions can give surprising answers, but you must sort them into groups.',
   'say': 'A closed question gives a list of choices. An open-ended question lets people answer in their own words.'},
  {'title': 'Frequency means how many', 'body': 'The frequency of a choice is how many times it happened. A frequency table lists each choice with its tally marks and its frequency. Draw tally marks in groups of five: four lines and a slash across them. Counting by fives is fast.'},
  {'title': 'The mode is the most common', 'body': 'The mode is the value with the highest frequency. A set of data can have one mode, two modes, many modes, or no mode if every value happens equally often. If the votes are 5, 5, 3, 2, there are two modes because two choices tie for the most. The mode can be a word, like “banana”, or a number.'},
  {'title': 'Dot plots show numbers on a line', 'body': 'A dot plot puts a dot above a number line for every piece of data. If three students have 2 pets, there are three dots stacked above 2. The tallest stack is the mode. A dot plot shows clusters (where data bunch up) and gaps (where there is no data).'},
  {'title': 'Stem-and-leaf plots keep every number', 'body': 'A stem-and-leaf plot splits each number. For 34, the stem is the tens digit, 3, and the leaf is the ones digit, 4. Write each stem once. List the leaves in order beside it. Always add a key like “3 | 4 means 34”. A stem-and-leaf plot keeps the actual numbers and shows the shape of the data.'},
  {'title': 'Pick the best display', 'body': 'Use a frequency table when you have categories and want exact counts. Use a dot plot for small sets of numbers, like pets or shoe sizes. Use a stem-and-leaf plot for two-digit numbers like test scores. Use a bar graph to compare categories at a glance.'},
 ],
 'vocab': [['Frequency', 'How many times a value or choice happens.'], ['Frequency table', 'A table that lists each choice with its tally marks and frequency.'], ['Mode', 'The value that happens most often. There can be one, more than one, or none.'], ['Dot plot', 'A graph with a dot above a number line for each piece of data.'],
           ['Stem-and-leaf plot', 'A display that splits each number into a stem (tens) and a leaf (ones).'], ['Closed question', 'A survey question with a list of choices.'], ['Open-ended question', 'A survey question that allows any answer.']],
 'quick_check': [
  mc('Votes: apple 6, banana 9, grape 4. What is the mode?', 'banana', [('9', 'The mode is the choice, banana, not its frequency.'), ('apple', 'Banana has the most votes, 9.')], 'Banana has the highest frequency, 9, so the mode is banana.'),
  mc('Which is a closed question?', 'Is your favourite colour red, blue or green?', [('What is your favourite colour?', 'That lets people answer anything, so it is open-ended.'), ('Why do you like that colour?', 'That is open-ended too.')], 'A closed question gives a list of choices to pick from.'),
  mc('In a stem-and-leaf plot, what number is “4 | 7”?', '47', [('11', 'Do not add. The stem is the tens digit and the leaf is the ones digit.'), ('74', 'The stem comes first: 4 tens and 7 ones.')], '4 tens and 7 ones is 47.'),
 ],
 'explore': {'heading': 'Plot lab', 'text': 'Count tally marks, read dot plots and stem-and-leaf plots, and find the mode every time.', 'type': 'interactive', 'name': 'plot-lab', 'title': 'Plot lab', 'height': 700, 'description': 'Frequency tables, dot plots and stem-and-leaf plots with new data every time.'},
 'examples': [
  {'title': 'Pets in a class: 1, 2, 2, 3, 2, 0, 1, 2, 3, 1', 'steps': ['Count each value: 0 appears 1 time, 1 appears 3 times, 2 appears 4 times, 3 appears 2 times.', 'Make a dot plot with 1, 3, 4 and 2 dots above 0, 1, 2 and 3.', 'The tallest stack is above 2, so the mode is 2.']},
  {'title': 'Scores: 23, 27, 31, 31, 38, 42, 45', 'steps': ['Stems are 2, 3 and 4.', 'Leaves: 2 | 3 7, 3 | 1 1 8, 4 | 2 5.', 'The leaf 1 repeats in the 30s, so the mode is 31. Key: 3 | 1 means 31.']},
 ],
 'misconception': {'claim': '“The mode is the biggest number.”', 'why': 'No. The mode is the value that happens most often. In 2, 5, 5, 9, the biggest number is 9 but the mode is 5, because it happens twice.'},
 'guided': {'problem': 'Make a frequency table for these shoe sizes: 3, 4, 4, 5, 4, 3, 5, 4. Find the mode.', 'steps': [
  {'q': 'How many times does 3 appear?', 'answers': ['2'], 'hint': 'Count the 3s.', 'explain': '3 appears 2 times.'},
  {'q': 'How many times does 4 appear?', 'answers': ['4'], 'hint': 'Count the 4s.', 'explain': '4 appears 4 times.'},
  {'q': 'How many times does 5 appear?', 'answers': ['2'], 'hint': 'Count the 5s.', 'explain': '5 appears 2 times.'},
  {'q': 'What is the mode?', 'answers': ['4'], 'hint': 'Which size has the biggest frequency?', 'explain': 'Size 4 has the highest frequency, 4, so the mode is 4.'}]},
 'practice': [
  mc('Data: 3, 6, 6, 8, 8, 9. What is the mode?', 'There are two modes: 6 and 8', [('6', 'The value 8 also appears twice.'), ('9', '9 only appears once. The mode is the value that happens most.')], '6 and 8 both appear twice, more than any other value.'),
  mc('Data: 2, 4, 5, 7. What is the mode?', 'There is no mode', [('2', 'Every value appears once, so none stands out.'), ('7', 'The largest value is not the mode.')], 'Every value appears the same number of times, so there is no mode.'),
  mc('A dot plot has 4 dots above 5, 2 dots above 6 and 1 dot above 7. How many pieces of data are there?', '7', [('3', 'That counts the number of columns. Count the dots.'), ('18', 'Do not add the values 5, 6 and 7. Add the dots: 4 + 2 + 1.')], '4 + 2 + 1 = 7 dots, so 7 pieces of data.'),
  mc('A stem-and-leaf plot shows 2 | 1 5 5 and 3 | 0 2. Which is the mode?', '25', [('15', 'The stem is 2, so the number is 25.'), ('32', '32 appears once. 25 appears twice.')], 'The leaf 5 repeats next to stem 2, so 25 is the mode.'),
  mc('Which is the best display for a set of two-digit test scores?', 'Stem-and-leaf plot', [('Tally chart of names', 'A stem-and-leaf plot keeps each score and shows the shape.'), ('Pictograph', 'A stem-and-leaf plot is better for exact two-digit numbers.')], 'A stem-and-leaf plot keeps every score and shows how they are spread out.'),
  mc('A tally has two groups of five and 3 more lines. What is the frequency?', '13', [('8', 'Each group of five counts as 5: 5 + 5 + 3.'), ('23', 'Two groups of five is 10, not 20.')], '5 + 5 + 3 = 13.'),
 ],
 'connections': {'real_world': 'News reports, sports pages and science projects use frequency tables and dot plots. A teacher who wants to know which lunch option is most popular looks for the mode. A coach tracks scores in a stem-and-leaf plot to see which results bunch up. Good questions make good data.', 'think': 'Write a closed question and an open-ended question about your classmates’ favourite sport. Which one is easier to graph? Which one might teach you something new?'},
 'activities': [
  {'type': 'video', 'provider': 'Math with Mr. J', 'title': 'How to Read a Stem-and-Leaf Plot (2-Digits)', 'url': 'https://www.youtube.com/watch?v=Uysh0CbbRFE', 'desc': 'A 5-minute video on reading stem-and-leaf plots.'},
  {'type': 'video', 'provider': 'Underwater Math', 'title': 'Interpret Data on a Dot Plot (5th Grade)', 'url': 'https://www.youtube.com/watch?v=MmKwfeo_3fc', 'desc': 'A 3-minute lesson on reading dot plots.'},
  {'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up frequency, mode and other math words.'}],
 'challenge': {'title': 'Run your own survey', 'text': 'Pick a topic. Write one closed question. Ask at least 20 people. Make a frequency table, then a dot plot or bar graph. Find the mode and write two sentences about what the data tells you.'},
 'grownups': 'Collect data together, like the number of letters in family members’ names or the shoe sizes in your home. Ask your child to make a dot plot and say which number is the mode.',
 'big_picture': {'hook': 'Data tells a story only when it is organized so you can see the pattern.', 'question': 'How can I count, organize and show data so the most common value stands out?', 'outcome': 'Make frequency tables, dot plots and stem-and-leaf plots, and find the mode.'},
 'builds': 'Frequency, mode and plots',
 'dig_deeper': [{'title': 'Which question is better?', 'text': 'Closed questions are easy to count, but they can leave out the answer someone wants to give. Many surveys use a closed list with an “other” choice so nobody is left out.'}],
 'video': {'provider': 'youtube', 'id': 'ZQ5cXMx3Db0', 'title': 'Frequency Tables and Dot Plots | Math with Mr. J', 'channel': 'Math with Mr. J', 'minutes': 9.9, 'notice': 'Watch how each tally mark becomes a dot. The tallest stack of dots shows the mode.'},
 'wow_facts': {'title': 'Wait, really?', 'items': [['1895', 'is when mathematician Karl Pearson introduced the word “mode” for the most common value.'], ['1977', 'is when John Tukey’s book on exploring data helped make the stem-and-leaf plot popular. It grew from earlier work by Arthur Bowley in the early 1900s.'], ['1884', 'is how far back hand-drawn dot plots for showing distributions go.']]},
 'story': {'kicker': 'A true story', 'title': 'Naming the most common', 'label': 'How the mode, the stem-and-leaf plot and dot plots got started.', 'no_hero': True,
  'panels': [
   {'img': S('data-1'), 'alt': 'A scholar pointing at a chalkboard graph with blue towers and a tallest gold tower marked with an arrow', 'title': 'A word for the peak', 'text': 'In 1895, the mathematician Karl Pearson introduced the word “mode” for the most common value in a set of data. In a footnote he wrote that he found it convenient to use the term for the spot with the highest frequency. We still use his word today.'},
   {'img': S('data-2'), 'alt': 'A typewriter with a sheet of paper showing a vertical line and short rows of marks', 'title': 'Stems on a typewriter', 'text': 'The stem-and-leaf plot grew from the work of Arthur Bowley in the early 1900s. John Tukey’s 1977 book helped make it popular. In the 1980s it spread even more, partly because it could be printed neatly in typewriter-style type by the computers of that time.'},
   {'img': S('data-3'), 'alt': 'A sheet of paper on a desk with a number line and stacks of blue dots, beside an ink bottle and pen', 'title': 'Dots by hand', 'text': 'Dot plots that show how data are spread out were drawn by hand as far back as 1884. Statisticians like them because they keep every piece of data and show clusters, gaps and unusual values at a glance.'}],
  'wonder': {'title': 'Try it', 'text': 'Count the letters in the first names of 15 classmates. Make a dot plot. What is the mode? Is there a gap?'},
  'source': 'Wikipedia: Mode (statistics); Stem-and-leaf display; Dot plot (statistics)'},
}
if __name__ == '__main__':
    p = ROOT / f'content/units/{UID}.json'; u = json.loads(p.read_text())
    ls = [l for l in u['lessons'] if l['slug'] != KEY]
    i = next(i for i, l in enumerate(ls) if l['slug'] == 'graphs-and-data') + 1; ls.insert(i, L); u['lessons'] = ls
    for g in u['lesson_groups']:
        if 'graphs-and-data' in g['lessons']:
            g['lessons'] = [x for x in g['lessons'] if x != KEY]; g['lessons'].insert(g['lessons'].index('graphs-and-data') + 1, KEY)
    goal = 'I can make frequency tables, dot plots and stem-and-leaf plots, and find the mode.'
    if goal not in u['goals']: u['goals'].append(goal)
    p.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n'); print('lessons', len(ls))
