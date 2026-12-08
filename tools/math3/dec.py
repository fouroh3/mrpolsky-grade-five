import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import *
MA, MJ = 'Math Antics', 'Math with Mr. J'
MIF = lambda t, u, d: act('explanation', 'Math Is Fun', t, u, d)
DATA = {}

DATA['add-subtract-decimals'] = {
 'video': video('PnwLv6khwk8', 'Adding and subtracting decimals', MJ, 6.1,
   'Watch how the decimal points line up in a straight column, and where zeros can be added to help.',
   ['Find the line the decimal points make down the page.', 'Spot where a placeholder zero is added.', 'Estimate each answer before the teacher finishes.'],
   mc('Which way sets up 4.5 + 0.32 correctly?', 'Line up the decimal points', [('Line up the last digits on the right', 'That lines up 5 tenths with 2 hundredths. Only digits in the same place can be added.'), ('Line up the first digits on the left', 'The first digits are different places here. Line up the decimal points instead.')], 0, 'Add 4.50 + 0.32 = 4.82. Zeros hold empty places so every digit has a partner.')),
 'true_story': story('The gold medal decided by one hundredth of a second', 'At the 2008 Olympics, a hundredth of a second was the difference between winning and losing.', [
   ('August 16, 2008', 'The 100 m butterfly final', 'American swimmer Michael Phelps was going for his seventh gold medal in Beijing. Serbia’s Milorad Čavić led almost the whole race. At the very end, Phelps was behind.', 'Beijing, China'),
   ('The last stroke', 'A half stroke, a glide', 'Phelps took a short, quick final stroke. Čavić glided into the wall. The scoreboard showed Phelps 50.58 seconds and Čavić 50.59 seconds.'),
   ('0.01 s', 'What 0.01 looks like', 'The gap was 50.59 − 50.58 = 0.01 seconds. That is about 1 centimetre of water. Sports clocks measure to the hundredth so that places like first and second can be told apart fairly.')],
   whatif=('Subtract it yourself', 'A swimmer finishes in 52.70 s and another in 52.58 s. Line up the decimal points and find the difference.'),
   sources=['Olympics.com: Beijing 2008 men’s 100 m butterfly results (50.58 and 50.59)']),
 'wow_facts': wow(('0.01 s', 'is the smallest difference Olympic swimming timers report.'), ('9.58 s', 'is the world record for the 100 m sprint, set by Usain Bolt in 2009.'), ('0.1 + 0.2', 'is exactly 0.3 in maths, but some computers get 0.30000000000000004. Computers store decimals in a different way!')),
 'quick_check': [
   mc('What is 6 − 2.47?', '3.53', [('4.47', 'Write 6 as 6.00 and line up the decimal points. You cannot subtract 2 from 6 only.'), ('3.47', 'Regroup carefully. 6.00 − 2.47: the hundredths column needs regrouping.')], 0, '6.00 − 2.47 = 3.53. Check: 3.53 + 2.47 = 6.'),
   mc('Estimate 7.89 + 4.12 by rounding to the nearest whole number.', '12', [('11', '7.89 rounds to 8 and 4.12 rounds to 4. 8 + 4 = 12.'), ('13', '7.89 rounds to 8, not 9.')], 0, '8 + 4 = 12. The exact sum is 12.01.')],
 'activities': [MIF('Adding and subtracting decimals', 'https://www.mathsisfun.com/decimals.html', 'Start from the decimals page, with clear explanations and examples.')],
}

DATA['multiply-divide-by-10'] = {
 'video': video('qJB19dAZPpY', 'Multiply and divide by powers of 10', MA, 4.9,
   'See why the digits stay the same but the decimal point seems to move.',
   ['Count how many places the decimal point moves for 10, 100 and 1000.', 'Notice the direction of the move for multiplying and for dividing.', 'Find the zeros that get added when there are no digits left.'],
   mc('What is 3.4 × 100?', '340', [('34', 'Multiplying by 100 moves digits 2 places. 3.4 × 10 = 34 and one more ×10 gives 340.'), ('3.400', 'This did not change the value. The digits must shift two places left.')], 0, 'Each digit becomes 100 times bigger and moves 2 places left: 3.4 → 340.')),
 'true_story': story('A French plan to measure everything in tens', 'Before the 1790s, a “foot” could be a different length in every town. France decided to fix that, with tens.', [
   ('1790s', 'Fix the chaos', 'France was in the middle of a revolution. Scientists were asked to invent measurements that were the same for everyone, and easy to use. Their idea: build everything on powers of 10.', 'Paris, France'),
   ('1791', 'The metre', 'They defined the metre as one ten-millionth of the distance from the North Pole to the equator, measured along a line through Paris. Then came the prefixes: kilo means 1 000, centi means 1/100, milli means 1/1 000.'),
   ('Today', 'Almost everyone uses it', 'Canada went metric in the 1970s. Because it is based on 10, changing units is just moving the decimal point: 2.5 m is 250 cm, and 4 500 g is 4.5 kg.')],
   whatif=('Convert it', 'A pencil is 17.5 cm long. How many millimetres is that? Multiply by 10.'),
   sources=['Encyclopaedia Britannica: metric system; The Canadian Encyclopedia: Metric System']),
 'wow_facts': wow(('1 big exception', 'Almost every country uses the metric system. The United States is the big one that mostly does not.'), ('1999', 'is when NASA lost the Mars Climate Orbiter because one piece of software used pound-force seconds and another expected newton-seconds. A units mix-up.'), ('1 000 000', 'micrometres fit in a metre. Prefixes keep going all the way down, powers of 10 at a time.')),
 'quick_check': [
   mc('What is 52.8 ÷ 10?', '5.28', [('528', 'Dividing makes numbers smaller. The decimal point moves left.'), ('0.528', 'That is a division by 100. Dividing by 10 moves the point only one place.')], 0, 'Dividing by 10 moves every digit 1 place right: 52.8 → 5.28.'),
   mc('How many millimetres are in 4.2 cm?', '42 mm', [('0.42 mm', '1 cm is 10 mm, so millimetres are smaller and there are more of them.'), ('420 mm', '4.2 × 10 = 42, not 420.')], 0, '1 cm = 10 mm, so 4.2 × 10 = 42 mm.')],
 'activities': [MIF('Decimals', 'https://www.mathsisfun.com/decimals.html', 'A simple overview of decimals and place value.')],
}

DATA['multiply-decimals'] = {
 'video': video('Dm028SSei88', 'Multiply a decimal by a decimal', MJ, 3.9,
   'Watch how the teacher multiplies as if there were no decimal points, then puts the point back in.',
   ['Find the step where the decimal points are ignored.', 'Count the digits after the decimal points in both numbers.', 'Estimate first: is the final answer smaller or bigger than each number?'],
   mc('What is 0.3 × 0.4?', '0.12', [('1.2', '3 × 4 = 12, but 0.3 and 0.4 are tenths. Tenths times tenths gives hundredths.'), ('0.012', 'Two decimals places total gives hundredths: 0.12, not thousandths.')], 0, '3 × 4 = 12. There are 2 decimal places in total, so the answer is 0.12.')),
 'true_story': story('A 40 kg kid on the Moon', 'On July 20, 1969, people stood on the Moon for the first time and found that they could bounce.', [
   ('July 20, 1969', 'The first steps', 'Neil Armstrong and Buzz Aldrin walked on the Moon during NASA’s Apollo 11 mission. They wore heavy spacesuits and backpacks, but they could still hop along.', 'The Moon'),
   ('The multiplier', 'The Moon pulls 0.165 times as hard', 'The Moon’s gravity is about 0.165 times Earth’s. Multiply what you feel on Earth by 0.165 to find what you would feel on the Moon.'),
   ('Do the maths', '40 × 0.165', 'A 40 kg student would feel as if they weighed 40 × 0.165 = 6.6 kg. A spacesuit that is heavy on Earth felt light enough to bounce around in. Your mass stays the same, but the pull changes.')],
   whatif=('Your turn', 'About how heavy would you feel on the Moon? Multiply your mass in kg by 0.165. Estimate first: it is about one sixth.'),
   sources=['NASA: Apollo 11 mission overview; NASA: Moon facts (surface gravity about 1.62 m/s², 16.5% of Earth’s)']),
 'wow_facts': wow(('0.165', 'is the Moon’s gravity as a decimal of Earth’s. That is about 1/6.'), ('0.38', 'is Mars’s gravity compared with Earth’s.'), ('2.5', 'times Earth’s gravity is roughly what Jupiter’s cloud tops pull with. A 40 kg kid would feel like 100 kg there.')),
 'quick_check': [
   mc('Estimate: is 4.8 × 0.5 more or less than 4.8?', 'Less than 4.8', [('More than 4.8', 'Multiplying by a number less than 1 makes the answer smaller.'), ('Exactly 4.8', 'Only multiplying by exactly 1 keeps a number the same.')], 0, '0.5 is half, so 4.8 × 0.5 = 2.4, less than 4.8.'),
   mc('What is 1.5 × 0.2?', '0.30', [('3.0', '15 × 2 = 30, but there are 2 decimal places in total.'), ('0.030', 'There are only 2 places in total, not 3.')], 0, '15 × 2 = 30. Two decimal places in total gives 0.30, or 0.3.')],
 'activities': [MIF('Decimals', 'https://www.mathsisfun.com/decimals.html', 'A simple overview of decimals and place value.')],
}

DATA['divide-decimals'] = {
 'video': video('Val4TmjHXRY', 'How to divide a decimal by a decimal', MJ, 6.7,
   'Watch how the teacher shifts both numbers so that the divisor becomes a whole number.',
   ['Find out what is done to both numbers at the very start.', 'Notice where the decimal point goes in the answer.', 'See how the answer is checked by multiplying.'],
   mc('To divide 4.5 ÷ 0.9, you can multiply both numbers by 10. What do you divide?', '45 ÷ 9', [('4.5 ÷ 9', 'Both numbers must be multiplied by the same number, so both change.'), ('45 ÷ 0.9', 'The divisor 0.9 also needs to become 9.')], 0, '45 ÷ 9 = 5, which is the same answer as 4.5 ÷ 0.9.')),
 'true_story': story('The boy with one leg who ran across Canada', 'In 1980, Terry Fox started a run that has helped raise billions of dollars for cancer research.', [
   ('April 12, 1980', 'Dipping a shoe in the ocean', 'Terry Fox, 21 years old, dipped his artificial leg in the Atlantic Ocean at St. John’s, Newfoundland. His goal was to run across Canada to raise money for cancer research. He called it the Marathon of Hope.', 'St. John’s, Newfoundland'),
   ('143 days', 'A marathon every day', 'Terry ran about 5,373 km in 143 days. To find his average daily distance, divide: 5 373 ÷ 143 = 37.6 km a day. A marathon is 42.2 km. He ran almost that far every single day, with one leg and one artificial one.'),
   ('September 1, 1980', 'Stopped near Thunder Bay', 'The cancer came back and Terry had to stop. He died in June 1981 at age 22. Every year, people across Canada and around the world still run in his name.', 'Thunder Bay, Ontario')],
   whatif=('Do the division', 'If Terry ran 5,373 km in 143 days, how far was that per week? Find a week by multiplying the daily distance by 7.'),
   sources=['Terry Fox Foundation: Marathon of Hope (5,373 km, 143 days); The Canadian Encyclopedia: Terry Fox']),
 'wow_facts': wow(('$1 each', 'was Terry’s goal: one dollar from every Canadian, about 24 million people. By February 1981 the Marathon of Hope fund had reached $24.17 million.'), ('September', 'is when schools and communities hold Terry Fox Runs, which have raised hundreds of millions of dollars.'), ('37.6 km', 'is Terry’s average distance per day. That is almost a marathon every day.')),
 'quick_check': [
   mc('What is 6.4 ÷ 0.8?', '8', [('0.8', 'Estimate: 0.8 fits into 6.4 many times. Answer 8, not 0.8.'), ('80', '0.8 × 80 = 64, not 6.4.')], 0, 'Multiply both by 10: 64 ÷ 8 = 8.'),
   mc('A 2.4 m ribbon is cut into pieces 0.3 m long. How many pieces?', '8 pieces', [('7 pieces', '0.3 × 7 = 2.1, which leaves a leftover piece.'), ('0.8 pieces', 'The answer is a count of pieces. 24 ÷ 3 = 8.')], 0, '2.4 ÷ 0.3 = 24 ÷ 3 = 8.')],
 'activities': [MIF('Decimals', 'https://www.mathsisfun.com/decimals.html', 'A simple overview of decimals and place value.')],
}

DATA['decimals-and-money'] = {
 'video': video('fxCXHQBUidU', 'Decimal place value song: tenths and hundredths', 'Numberock', 3.4,
   'Money is the decimal you already know. See how cents are hundredths of a dollar.',
   ['Find where tenths and hundredths appear in $3.45.', 'Sing or tap along to the tenths-then-hundredths pattern.', 'Think: a dime is how many cents? A penny?'],
   mc('How many cents are in $0.07?', '7 cents', [('70 cents', '$0.07 is 7 hundredths of a dollar. $0.70 would be 70 cents.'), ('0.07 cents', 'The 7 is in the hundredths place, so it is 7 cents.')], 0, 'Cents are hundredths of a dollar, so $0.07 is 7 cents.')),
 'true_story': story('The day Canada changed its money', 'Before 1858, people in the Province of Canada counted pounds, shillings and pence. Then came decimals.', [
   ('Before 1858', 'A messy mix of coins', 'People used British pounds, shillings and pence, but also American dollars and Spanish coins. A pound had 20 shillings, and a shilling had 12 pence. Doing sums was slow.', 'The Province of Canada'),
   ('1858', 'Dollars and cents', 'The Province of Canada switched to a decimal system: 100 cents in a dollar. The first Canadian cents were issued that year. Now every price could be written as a decimal.'),
   ('February 4, 2013', 'The penny retires', 'The last penny was made in 2012. Since 2013, cash totals are rounded to the nearest 5 cents. A total of $4.52 becomes $4.50. A total of $4.53 becomes $4.55.', 'Canada')],
   whatif=('Round it', 'Your total is $6.38 and you pay cash. What is the rounded total? Is it closer to $6.40 or $6.35?'),
   sources=['Bank of Canada Museum and the Royal Canadian Mint: history of the Canadian cent; Government of Canada: Canada’s penny phase-out']),
 'wow_facts': wow(('100', 'cents make 1 dollar. Cent comes from the Latin “centum”, which means one hundred.'), ('$0.05', 'is the nickel. It is Canada’s smallest coin since the penny stopped.'), ('1987', 'is when the loonie, our one-dollar coin, started. The two-dollar toonie arrived in 1996.')),
 'quick_check': [
   mc('You buy a $3.75 snack and pay with a $5 bill. What is your change?', '$1.25', [('$1.75', '$5.00 − $3.75: line up the decimal points and regroup.'), ('$2.25', '$3.75 + $2.25 = $6.00, which is more than $5.')], 0, '$5.00 − $3.75 = $1.25. Check: $3.75 + $1.25 = $5.00.'),
   mc('Which price is the best deal per item? 4 for $5.20, or 3 for $4.50?', '4 for $5.20', [('3 for $4.50', '$4.50 ÷ 3 = $1.50 each, which is more than $1.30.'), ('They cost the same', '$5.20 ÷ 4 = $1.30 each. $4.50 ÷ 3 = $1.50 each.')], 0, '$5.20 ÷ 4 = $1.30 and $4.50 ÷ 3 = $1.50. Buy 4 for $5.20.')],
 'activities': [MIF('Decimals', 'https://www.mathsisfun.com/decimals.html', 'A simple overview of decimals and place value.')],
}

DATA['_hub'] = {
 'hub_video': video('fxCXHQBUidU', 'Decimal place value song: tenths and hundredths', 'Numberock', 3.4,
   'Decimals are just place value that keeps going to the right of the point.',
   ['Find tenths and hundredths in the song.', 'Notice the decimal point is the “middle” of every number.', 'Say what each place is worth.']),
}
if __name__ == '__main__':
    apply('decimal-operations', DATA)
