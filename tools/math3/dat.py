import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import *
MJ = 'Math with Mr. J'
MIF = lambda t, u, d: act('explanation', 'Math Is Fun', t, u, d)
DATA = {}

DATA['probability-intro'] = {
 'video': video('7XuNVVlD98g', 'Probability!', 'Scratch Garden', 6.2,
   'Probability tells us how likely something is. Watch how events are placed from impossible to certain.',
   ['Find the words used from impossible to certain.', 'Notice how a spinner or a bag of marbles shows the chances.', 'Predict an outcome before the video shows it.'],
   mc('Which word best describes picking a red marble from a bag with only blue marbles?', 'Impossible', [('Unlikely', 'Unlikely means it could happen, but probably will not. Here there is no red marble at all.'), ('Certain', 'Certain means it will happen every time.')], 0, 'No red marbles means it cannot happen. That is impossible.')),
 'true_story': story('A gambler’s question that started probability', 'In 1654, a French nobleman asked a question about a dice game. The answer started a whole new kind of maths.', [
   ('1654', 'A puzzle about an unfinished game', 'Antoine Gombaud, a nobleman known as the Chevalier de Méré, loved gambling. He asked the great mathematician Blaise Pascal: if a game of chance has to stop early, how should the prize be shared fairly?', 'Paris, France'),
   ('The letters', 'Pascal writes to Fermat', 'Pascal wrote to another mathematician, Pierre de Fermat. Over the summer they sent letters back and forth, working out what each player’s chances were.'),
   ('The result', 'The birth of probability', 'Their letters are often called the start of probability theory. Today probability helps predict the weather, test medicines and plan games.')],
   whatif=('Try it', 'Two players flip a coin and the first to reach 3 heads wins. The game stops when it is 2 heads to 1. How would you split the prize? Compare with a friend.'),
   sources=['Encyclopaedia Britannica: probability theory; Pascal–Fermat correspondence of 1654 (“the problem of points”)']),
 'wow_facts': wow(('0 to 1', 'is the scale of probability. 0 is impossible and 1 is certain.'), ('70%', 'chance of rain means that on 100 days with weather like this, about 70 of them have rain.'), ('1 in 14 million', 'is roughly the chance of winning the Lotto 6/49 jackpot: 1 in 13,983,816.')),
 'quick_check': [
   mc('A spinner has 4 equal sections: 1 red and 3 blue. Which colour is more likely?', 'Blue', [('Red', 'Red covers only 1 of 4 sections.'), ('They are equally likely', 'Blue covers 3 of 4 sections and red only 1 of 4.')], 0, 'Blue takes up 3 of the 4 equal sections.'),
   mc('Which event is certain?', 'The Sun will rise tomorrow', [('It will snow in July in Edmonton', 'It is unlikely, but not impossible.'), ('You will roll a 7 on a regular die', 'A regular die only goes to 6, so this is impossible.')], 0, 'Certain means it will happen. The Sun rising is certain.')],
 'activities': [MIF('Probability', 'https://www.mathsisfun.com/data/probability.html', 'Probability explained with coins, dice and cards.')],
}

DATA['theoretical-probability'] = {
 'video': video('LNmNFnkngFw', 'What is theoretical probability?', MJ, 6.3,
   'Theoretical probability is what should happen. Watch how to write it as a fraction.',
   ['Find the number of favourable outcomes and the number of possible outcomes.', 'Notice how the answer is written as a fraction.', 'See what probability of 0 and 1 mean.'],
   mc('What is the probability of rolling an even number on a regular die?', '1/2', [('1/6', '1/6 is the chance of one particular number.'), ('2/6 ... 1/3', 'There are three even numbers (2, 4, 6), not two.')], 0, '3 favourable outcomes out of 6 possible: 3/6 = 1/2.')),
 'true_story': story('The gambler who wrote the first book about dice', 'Girolamo Cardano lost money at gambling, then wrote down how to win. His idea: count the outcomes.', [
   ('1500s', 'A doctor who loved dice', 'Cardano was an Italian doctor and mathematician. He also gambled a lot. Around 1564 he wrote a book about games of chance: the first to count the ways dice could land.', 'Milan, Italy'),
   ('The idea', 'Count all the outcomes', 'With one die there are 6 equally likely sides. So the chance of any one number is 1 out of 6. With two dice there are 36 pairs. Only 1 of the pairs adds up to 12, but 6 of them add up to 7.'),
   ('The book', 'Printed 100 years later', 'His book “Liber de Ludo Aleae” (“The Book on Games of Chance”) was not printed until 1663, long after he died. It was one of the first steps toward the maths of chance.', 'Lyon, France')],
   whatif=('Try it', 'List all 36 pairs of two dice. How many add to 7? To 2? Which sum is most likely?'),
   sources=['Encyclopaedia Britannica: Girolamo Cardano; Liber de Ludo Aleae (written about 1564, published 1663)']),
 'wow_facts': wow(('36', 'ways two dice can land. 6 of them make a sum of 7, so 7 is the most likely sum.'), ('1/2', 'is the theoretical probability of heads on a fair coin.'), ('52', 'cards in a deck. The chance of drawing an ace is 4/52 = 1/13.')),
 'quick_check': [
   mc('A bag has 3 red, 5 blue and 2 green marbles. What is P(blue)?', '5/10', [('5/3', 'Probability cannot be more than 1. Use the total number of marbles.'), ('5/7', '7 is not the total. There are 3 + 5 + 2 = 10 marbles.')], 0, '5 blue out of 10 marbles: 5/10 = 1/2.'),
   mc('What is the probability of rolling a 7 on a regular die?', '0', [('1/7', 'A regular die has no 7.'), ('1', 'Probability 1 means certain.')], 0, 'It is impossible, so the probability is 0.')],
 'activities': [MIF('Probability', 'https://www.mathsisfun.com/data/probability.html', 'Probability explained with coins, dice and cards.')],
}

DATA['experimental-probability'] = {
 'video': video('YP6y9KstyMM', 'What is experimental probability?', MJ, 7.7,
   'Experimental probability comes from trying something many times and keeping track.',
   ['Find the tally or table the teacher uses.', 'Notice how the experimental fraction is written.', 'See why more trials gives a better answer.'],
   mc('You flip a coin 20 times and get 12 heads. What is the experimental probability of heads?', '12/20 = 3/5', [('1/2', '1/2 is the theoretical probability. The experiment gave a different result.'), ('12/8', '8 is the number of tails. Use the total number of flips.')], 0, '12 heads out of 20 flips is 12/20 = 3/5.')),
 'true_story': story('10,000 coin flips in a prison camp', 'During World War II, a mathematician stuck in a camp used his time to test chance.', [
   ('1940', 'A mathematician is interned', 'John Kerrich, a South African mathematician visiting Denmark, was interned (held) by German forces during World War II. He had plenty of time.', 'Denmark'),
   ('The experiment', 'Flip a coin 10,000 times', 'Kerrich flipped a coin 10,000 times and wrote down every result. In the early flips the percentage of heads bounced around. By 10,000 flips it had settled close to half.'),
   ('The result', '5,067 heads', 'He got 5,067 heads out of 10,000. That is 50.67%, very close to the theoretical 50%. The more times you repeat an experiment, the closer experimental probability gets to theoretical probability.', 'Denmark')],
   whatif=('Try it', 'Flip a coin 20 times and record. Then combine your class results. Which is closer to 50%: your 20 flips, or your whole class’s results?'),
   sources=['Kerrich, J. E. (1946), An Experimental Introduction to the Theory of Probability; widely quoted in statistics textbooks']),
 'wow_facts': wow(('5,067', 'heads in 10,000 flips was Kerrich’s result.'), ('24,000', 'coin flips were made by statistician Karl Pearson around 1900. He got 12,012 heads.'), ('Law of large numbers', 'is the name for the idea that results get closer to the theory the more trials you do.')),
 'quick_check': [
   mc('A spinner landed on red 7 times out of 25 spins. What is the experimental probability of red?', '7/25', [('7/18', '18 is the number of non-red spins. Use the total.'), ('25/7', 'The total spins go on the bottom.')], 0, 'Experimental probability = successes ÷ total trials = 7/25.'),
   mc('Which gives a more trustworthy experimental result?', '500 trials', [('5 trials', 'Few trials can be far from the theory by luck.'), ('10 trials', 'More trials is better than 10.')], 0, 'More trials gives a result closer to the theoretical probability.')],
 'activities': [MIF('Probability', 'https://www.mathsisfun.com/data/probability.html', 'Probability explained with coins, dice and cards.')],
}

DATA['graphs-and-data'] = {
 'video': video('bmY28wdGL9M', 'Graphs for kids: learn all about basic graphs', 'Learn Bright', 6.6,
   'Different graphs show data in different ways. See which graph fits which kind of data.',
   ['Find the kinds of graph the video shows.', 'Notice what the bars or points tell you.', 'Say when a line graph is better than a bar graph.'],
   mc('Which graph is best for showing how temperature changes over a week?', 'Line graph', [('Pictograph', 'A pictograph compares amounts with symbols, but is not good at showing change over time.'), ('Circle graph', 'A circle graph shows parts of a whole, not change over time.')], 0, 'A line graph shows change over time.')),
 'true_story': story('The nurse who used a diagram to save lives', 'Florence Nightingale changed hospitals, in part because of a picture.', [
   ('1854', 'A war hospital', 'Florence Nightingale was a British nurse who worked in army hospitals during the Crimean War. She noticed that many more soldiers were dying from disease than from battle wounds.', 'Scutari (now Istanbul, Turkey)'),
   ('Back in England', 'A new kind of chart', 'Back in England, she wanted leaders to act. Tables of numbers did not convince them. So she drew a circular chart, a “rose” diagram, whose coloured wedges showed the causes of death each month. Disease was the biggest by far.'),
   ('The result', 'Data changed the rules', 'Her graphs helped persuade the British government to improve hospital cleanliness. In 1859 she became the first woman elected to the Royal Statistical Society.')],
   whatif=('Your turn', 'Collect data: how did everyone in your class get to school today? Choose a graph, bar or circle, to show it best.'),
   sources=['Wikipedia: Florence Nightingale (Crimean War 1854; elected to the Royal Statistical Society 1859)']),
 'wow_facts': wow(('1786', 'is when William Playfair, a Scottish engineer, invented the bar graph in a book about trade.'), ('1854', 'is when John Snow used a dot map of cholera deaths in London to find a contaminated water pump.'), ('1801', 'is when Playfair published what were probably the very first pie charts.')),
 'quick_check': [
   mc('A bar graph shows Monday 12, Tuesday 15, Wednesday 9. Which day was highest?', 'Tuesday', [('Monday', '12 is less than 15.'), ('Wednesday', 'Wednesday has the shortest bar, 9.')], 0, '15 is the largest value.'),
   mc('What does the scale on a graph do?', 'Shows what each mark or unit is worth', [('Gives the graph a title', 'The title says what the graph is about. The scale shows the values.'), ('Tells you who made the graph', 'That is the source, not the scale.')], 0, 'A scale tells you how big each step on the axis is.')],
 'activities': [MIF('Bar graphs', 'https://www.mathsisfun.com/data/bar-graphs.html', 'How to read and make bar graphs.'), MIF('Line graphs', 'https://www.mathsisfun.com/data/line-graphs.html', 'How to read and make line graphs.')],
}

DATA['math-marchmadness'] = {
 'video': video('ExSuTaRLkug', 'Why a perfect NCAA tournament bracket is (near) impossible', 'March Madness', 6.9,
   'A bracket has 63 games. See why getting every one right is so unlikely.',
   ['Find how many games are in the whole bracket.', 'Listen for the number of possible brackets.', 'Decide: is every game really a 50-50 guess?'],
   mc('A bracket has 63 games. If each is a 50-50 guess, what do you multiply?', '2 × 2 × 2 ... 63 times', [('63 × 2', 'That gives 126. Each game doubles the number of possibilities.'), ('63 ÷ 2', 'That is not how outcomes combine. Multiply 2 by itself 63 times.')], 0, 'Each game has 2 outcomes, so there are 2 multiplied by itself 63 times possible brackets.')),
 'true_story': story('A billion dollars for a perfect bracket', 'In 2014, billionaire Warren Buffett offered one billion dollars to anyone who could pick every game right.', [
   ('2014', 'The Billion Dollar Bracket', 'Quicken Loans and Yahoo Sports promised $1 billion to anyone who could fill out a perfect NCAA basketball bracket: all 63 games. Warren Buffett’s company, Berkshire Hathaway, insured the prize in case anyone won.', 'USA'),
   ('The odds', '1 in 9.2 quintillion', 'If every game were a coin flip, the chances would be 1 in 2 × 2 × 2 ... 63 times. That is 1 in 9,223,372,036,854,775,808. Knowing basketball helps, so other experts guess much better odds. They are still in the billions.'),
   ('The result', 'Nobody won', 'Before the first round was even over, every entry had at least one mistake. The prize was never paid.')],
   whatif=('Try it', 'Make a mini-bracket with 8 teams (7 games). If every game is a coin flip, there are 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128 brackets. What are your chances of a perfect mini-bracket?'),
   sources=['CNN Money (March 22, 2014): No winners for $1 billion NCAA challenge']),
 'wow_facts': wow(('63', 'games make a full 64-team bracket: 32 + 16 + 8 + 4 + 2 + 1.'), ('64', 'teams start the tournament. Half are knocked out each round.'), ('6', 'rounds from 64 teams to 1 champion: 64 → 32 → 16 → 8 → 4 → 2 → 1.')),
 'quick_check': [
   mc('How many games are played in an 8-team single-elimination bracket?', '7', [('8', 'Each game removes one team. To get from 8 teams to 1, you need 7 games.'), ('4', '4 is only the first round.')], 0, '4 + 2 + 1 = 7 games.'),
   mc('In a 50-50 coin-flip bracket with 3 games, how many different brackets are there?', '8', [('6', '2 + 2 + 2 = 6 adds. Outcomes multiply: 2 × 2 × 2.'), ('3', 'Each game has 2 outcomes, not 1.')], 0, '2 × 2 × 2 = 8 brackets.')],
 'activities': [MIF('Probability', 'https://www.mathsisfun.com/data/probability.html', 'Probability explained with coins, dice and cards.')],
}
DATA['_hub'] = {
 'hub_video': video('zF_dBk8EPDk', 'Data!', 'Scratch Garden', 8.2,
   'See how people collect data and show it in graphs, so the numbers tell a story.',
   ['Find the different kinds of graph in the video.', 'Notice what question each graph helps answer.', 'Think of a question you could collect data about.']),
}

if __name__ == '__main__':
    apply('data-probability', DATA)
