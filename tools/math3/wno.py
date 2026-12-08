import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import *
MA, MJ = 'Math Antics', 'Math with Mr. J'
KH = lambda t, u, d: act('practice', 'Khan Academy', t, u, d)
MIF = lambda t, u, d: act('explanation', 'Math Is Fun', t, u, d)
DATA = {}

DATA['add-and-subtract'] = {
 'video': video('mAvuom42NyY', 'Multi-digit addition, step by step', MA, 6.5,
   'Watch how the numbers line up in columns and what happens when a column adds to more than 9.',
   ['Find the moment a column gets too full and a ten is carried to the next column.', 'Say each place (ones, tens, hundreds) out loud as the columns are added.', 'Estimate each answer before the video does. Is it close?'],
   mc('Add 478 + 365 in columns. What do you carry from the ones column?', '1 ten', [('1 hundred', '8 + 5 = 13 ones. 13 ones is 1 ten and 3 ones, not a hundred.'), ('3 tens', 'The 3 is the ones digit of 13. Only the 1 is carried.')], 0, '8 + 5 = 13. Write 3 in the ones and carry 1 ten to the tens column.')),
 'true_story': story('The scribe who copied a 3,500-year-old maths book', 'Long before columns, someone had to add and subtract with symbols that had no place value at all.', [
   ('About 1550 BCE', 'Ahmes copies the old problems', 'In Egypt, a scribe named Ahmes copied a maths book onto a long roll of papyrus. He said the problems were much older than his copy. His roll has about 90 problems about bread, grain, land and beer.', 'Egypt'),
   ('1858 CE', 'A tourist buys a roll in Luxor', 'A Scottish lawyer named Henry Rhind bought the papyrus in the Egyptian city of Luxor. Today we call it the Rhind Papyrus. It is about 5 metres long when it is unrolled.', 'Luxor, Egypt'),
   ('Today', 'It sits in the British Museum', 'You can see it there. Egyptians added by writing symbols for 1, 10, 100 and 1000 over and over, with no zero and no columns. Our column method does the same job with just ten digits.', 'London'),
 ], whatif=('Try it the Egyptian way', 'Egyptians wrote 23 as two ten-symbols and three one-symbols. Add 23 + 15 by counting symbols. Which is easier: their way, or columns?'),
 sources=['British Museum: Rhind Mathematical Papyrus (EA 10058)', 'Encyclopaedia Britannica: Rhind papyrus']),
 'wow_facts': wow(('11.6 days', 'is how long 1 000 000 seconds lasts.'), ('about 32 years', 'is how long 1 000 000 000 seconds lasts.'), ('1557', 'is the year Robert Recorde invented the equals sign (=). He picked two lines of the same length because, he said, no two things are more equal.')),
 'quick_check': [
   mc('Estimate first: about how much is 4 892 + 3 117?', 'About 8 000', [('About 7 000', 'Round 4 892 up to 5 000 and 3 117 down to 3 000: that is 8 000.'), ('About 80 000', 'Check the size: two numbers under 5 000 cannot add to 80 000.')], 0, '5 000 + 3 000 = 8 000. The exact answer is 8 009.'),
   mc('Subtract 703 − 258. What is the first step in the ones column?', 'Regroup, because 3 is less than 8', [('Subtract 3 − 8 and write 5', 'You cannot take 8 from 3 and get a whole-number answer here. Regroup first.'), ('Subtract 8 − 3 and write 5', 'The top number must stay on top. Always take the bottom number from the top number.')], 0, 'There are not enough ones, so regroup. The answer is 445.')],
}

DATA['multiply'] = {
 'video': video('n3q3XzzIGSY', 'Box method multiplication', MJ, 7.3,
   'Watch how one big multiplication is broken into small, easy boxes, then put back together.',
   ['Notice how each number is split by place value: tens and ones.', 'Find the four small products in the four boxes.', 'Watch the last step: the box answers are added together.'],
   mc('A 2-digit by 2-digit box method has how many small boxes?', '4', [('2', 'Each number splits into tens and ones, so there are two rows and two columns.'), ('6', 'Two rows times two columns is 4 boxes.')], 0, '23 × 14 splits into 20 and 3, and 10 and 4. 2 × 2 = 4 boxes.')),
 'true_story': story('The chessboard and the grains of rice', 'A very old story about one tiny request that turns into more rice than the world has.', [
   ('A legend', 'The inventor asks for a small reward', 'The legend says a king loved the new game of chess and told its inventor to name any prize. The inventor asked for 1 grain of rice on the first square, 2 on the second, 4 on the third. Each square gets double the one before.', 'India or Persia (the story is a legend)'),
   ('Square 10', 'Still just a bag of rice', 'By square 10 the number is 512 grains. By square 20 it is more than half a million. The king laughs. This is easy.'),
   ('Square 64', 'The king cannot pay', 'The last square needs more than 9 000 000 000 000 000 000 grains. That is far more rice than the whole world grows in hundreds of years. Doubling is multiplying by 2, again and again, and it grows faster than you expect.')],
   whatif=('Try it', 'Start with 1 and double 10 times on a calculator. Which square gets you past 1 000 grains?'),
   sources=['Told in many versions. The numbers are exact: the last square holds 2 to the power 63 grains, a number with 19 digits.']),
 'wow_facts': wow(('42 folds', 'is how many times you would need to fold a piece of paper to reach the Moon, if paper could fold that much. It cannot: the world record is 12 folds.'), ('12 × 12', 'is the biggest times table most students in Canada learn. Babylonian students 4,000 years ago used clay tablets with multiplication tables too.'), ('628 CE', 'is when the Indian mathematician Brahmagupta wrote down rules for using zero in calculations, including adding and multiplying with it.')),
 'quick_check': [
   mc('Which is the best estimate for 38 × 21?', 'About 800', [('About 600', '38 is close to 40 and 21 is close to 20. 40 × 20 = 800.'), ('About 8 000', '40 × 20 is 800, not 8 000. Count the zeros.')], 0, '40 × 20 = 800. The exact answer is 798.'),
   mc('In 46 × 30, what is the first step that makes it easy?', 'Multiply 46 × 3, then multiply by 10', [('Add 46 thirty times', 'That works but is very slow. Multiplying by 3 then 10 is quick.'), ('Multiply 46 × 3 and stop', '46 × 3 = 138 is only 3 groups. You need 30 groups, so multiply by 10 too.')], 0, '46 × 3 = 138, and 138 × 10 = 1 380.')],
 'activities': [MIF('Multiplication interactive', 'https://www.mathsisfun.com/numbers/multiplication.html', 'Try multiplication with an interactive tool.')],
}

DATA['long-division'] = {
 'video': video('ITpzAicMmqo', 'Dividing a 3-digit number by a 1-digit number', MJ, 6.1,
   'Follow the four steps again and again: divide, multiply, subtract, bring down.',
   ['Say the four steps with the teacher each time they repeat.', 'Find where the remainder is written.', 'Check: does the teacher multiply the answer back to check?'],
   mc('In 756 ÷ 3, what do you write above the 7 first?', '2', [('7', '7 is what you are dividing. The first answer digit says how many 3s fit in 7.'), ('3', '3 is the divisor. How many groups of 3 fit in 7?')], 0, '3 goes into 7 two times, with 1 left over. Then bring down the 5.')),
 'true_story': story('The “galley” that looked like a ship', 'Long division is more than 500 years old. For a while, it was drawn so that it looked like a ship.', [
   ('1202', 'Fibonacci brings the digits to Europe', 'A young trader from Pisa named Leonardo, nicknamed Fibonacci, wrote a book that taught Europeans our ten digits, 0 to 9. Before this, many used Roman numerals, which are terrible for dividing.', 'Pisa, Italy'),
   ('1500s', 'Dividing on a “galley”', 'Teachers in Europe used a method called the galley method. As the digits were crossed out, the finished work looked like a sailing ship, called a galley. It was used for about 300 years.'),
   ('Today', 'Same steps, tidier page', 'We still divide, multiply, subtract and bring down. The steps are the same, but the work stays neat in a column.')],
   sources=['Encyclopaedia Britannica on Fibonacci and Liber Abaci', 'Division methods: Wikipedia, “Galley division” and “Long division”']),
 'wow_facts': wow(('4 steps', 'repeat in every long division, however big the numbers: divide, multiply, subtract, bring down.'), ('Never 0', 'You cannot divide by zero. No number of groups of 0 can ever add up to 12.'), ('÷', 'was first used for division in print in 1659 by Johann Rahn, a Swiss mathematician.')),
 'quick_check': [
   mc('What is 8 ÷ 3 as a quotient with remainder?', '2 remainder 2', [('2 remainder 1', '3 × 2 = 6, and 8 − 6 = 2, not 1.'), ('3 remainder 0', '3 × 3 = 9 is too big. Only 2 groups of 3 fit in 8.')], 0, '3 × 2 = 6 and 8 − 6 = 2.'),
   mc('Which check proves 84 ÷ 4 = 21?', '21 × 4 = 84', [('21 + 4 = 25', 'Checking division uses multiplication, the opposite operation.'), ('84 × 4 = 336', 'Multiply the answer by the divisor, not the dividend.')], 0, 'The answer times the divisor must give back the number you started with.')],
 'activities': [MIF('Long Division', 'https://www.mathsisfun.com/long_division.html', 'A clear step-by-step page with pictures.')],
}

DATA['long-division-2-digit'] = {
 'video': video('vUORnddaVYY', 'Dividing a 3-digit number by a 2-digit number', MJ, 7.0,
   'Watch how the teacher estimates how many times the divisor fits, using friendly numbers.',
   ['Find the estimate: what friendly number does the teacher use to guess?', 'Notice when a guess is too big and has to be tried again with one less.', 'Watch the check at the end.'],
   mc('Which friendly fact helps you start 144 ÷ 12?', '12 × 10 = 120 is close', [('12 × 2 = 24', 'That is much smaller than 144. Try a bigger friendly number.'), ('12 + 144', 'Division is not about adding. Think: how many 12s fit in 144?')], 0, '12 × 10 = 120 and 12 × 12 = 144, so the answer is 12.')),
 'true_story': story('How a Greek librarian measured the whole Earth with a stick', 'More than 2,200 years ago, long before satellites, one division problem told us how big Earth is.', [
   ('More than 2,200 years ago', 'A well, a stick and a shadow', 'Eratosthenes, a head librarian in Alexandria, Egypt, heard that at noon on the longest day of the year, the Sun shone straight down a well in the town of Syene. In Alexandria, a stick still made a shadow.', 'Alexandria, Egypt'),
   ('The big idea', 'The shadow angle was 1/50 of a circle', 'The shadow showed that the angle was about 7.2 degrees. A full circle is 360 degrees. 360 ÷ 7.2 = 50. So the distance between the two cities was 1/50 of the way around Earth.'),
   ('The answer', 'Multiply by 50', 'The cities were about 5,000 stadia apart (an old unit of distance). 5,000 × 50 = 250,000 stadia around the Earth. That is close to the real distance of about 40,000 km. (Experts still argue about exactly how long his stadion was.)')],
   whatif=('Your turn', 'If a road between two towns is 800 km and the angle is 1/50 of a circle, how far is it around the whole Earth? Multiply by 50.'),
   sources=['Encyclopaedia Britannica: Eratosthenes', 'NASA: Eratosthenes measures Earth (the exact stadion length is debated)']),
 'wow_facts': wow(('about 40 000 km', 'is how far it is around Earth at the equator. Eratosthenes was close.'), ('7.2°', 'was the shadow angle. That is 1/50 of 360°.'), ('2 200+ years', 'ago he did this with a stick, a measured distance and division.')),
 'quick_check': [
   mc('Which is the best estimate for 612 ÷ 18?', 'About 30', [('About 3', '18 × 3 = 54. That is much too small for 612.'), ('About 300', '18 × 300 = 5 400. That is far too big.')], 0, '18 is close to 20 and 600 ÷ 20 = 30. The exact answer is 34.'),
   mc('You try 15 × 6 = 90, but you only have 85. What do you do?', 'Try one less: 5', [('Try one more: 7', '7 groups of 15 is 105, which is even bigger than 85.'), ('Keep 6 and ignore it', '90 is more than 85, so 6 is too big.')], 0, 'When your guess is too big, lower it by one and try again.')],
 'activities': [MIF('Long division with remainders', 'https://www.mathsisfun.com/long_division2.html', 'Worked examples that include remainders.')],
}

DATA['division-danger-zones'] = {
 'video': video('LEsLbfMr0mw', 'Remainders or decimals? What to do with the leftovers', MA, 3.8,
   'A remainder is not always the end of the story. Decide what the leftover means in each problem.',
   ['Find the two different ways the video writes what is left over.', 'Notice how the real-life question decides which answer makes sense.', 'Predict the next answer before the video says it.'],
   mc('You need 25 seats and a van holds 8. How many vans do you need?', '4 vans', [('3 vans', '3 × 8 = 24. That leaves one person without a seat.'), ('3 remainder 1 vans', 'You cannot send part of a van. Round up so everyone fits.')], 0, '25 ÷ 8 = 3 remainder 1. The 1 left-over person needs a fourth van.')),
 'true_story': story('The ten days that disappeared', 'In 1582, one remainder was big enough that people had to skip 10 days on the calendar.', [
   ('The problem', 'A year is not a whole number of days', 'Earth takes about 365 and a quarter days to go around the Sun. So 365 ÷ 7 leaves a remainder: a year is 52 weeks and 1 day. The extra quarter day adds up, so we add a leap day every four years.', 'Europe'),
   ('1582', 'Leap years were a bit too common', 'The old Julian calendar added a leap day every four years with no exceptions. That is slightly too much. After more than 1,500 years, the calendar had drifted about 10 days away from the seasons.', 'Rome'),
   ('October 1582', 'Thursday the 4th, then Friday the 15th', 'Pope Gregory XIII fixed it. In places that adopted his calendar, the day after Thursday, October 4 was Friday, October 15. Ten days vanished. The new rule: a year divisible by 100 is not a leap year unless it also divides by 400. 1900 was not a leap year. 2000 was.', 'Rome')],
   whatif=('Check it', 'Is 2100 a leap year? 2100 ÷ 4 has no remainder, but 2100 ÷ 400 does. Decide using the rule.'),
   sources=['Encyclopaedia Britannica: Gregorian calendar', 'Royal Museums Greenwich: the calendar change of 1582']),
 'wow_facts': wow(('52 weeks + 1 day', 'is one ordinary year. That is why your birthday moves one weekday later each year.'), ('11 days', 'were skipped in September 1752, when Britain and its colonies finally switched to the Gregorian calendar.'), ('0', 'is a very special remainder. It means one number divides evenly into another.')),
 'quick_check': [
   mc('A class of 29 students sits in teams of 4. How many full teams are there?', '7 full teams', [('8 full teams', '8 × 4 = 32, which is more than 29 students.'), ('7 remainder 1', 'The question asks for full teams. The 1 left over is one extra student.')], 0, '29 ÷ 4 = 7 remainder 1. There are 7 full teams and 1 student left.'),
   mc('Which division has a remainder of 0?', '48 ÷ 6', [('47 ÷ 6', '6 × 7 = 42, which leaves 5.'), ('50 ÷ 6', '6 × 8 = 48, which leaves 2.')], 0, '6 × 8 = 48 exactly, so nothing is left over.')],
 'activities': [MIF('Division', 'https://www.mathsisfun.com/numbers/division.html', 'Clear explanations of division and remainders.')],
}

DATA['fact-fluency'] = {
 'video': video('IrQ9qE9Ea_0', 'Greg Tang teaches multiplication', 'Tang Math', 2.7,
   'Watch for the clever way to see a multiplication fact so you do not have to memorize it.',
   ['Find the trick the video uses to make a hard fact easy.', 'Try the trick on a fact you find tricky.', 'Notice how one fact helps you find another.'],
   mc('If you know 5 × 7 = 35, how can you find 6 × 7?', 'Add one more 7 to 35', [('Add 6 to 35', 'One more group of 7 means adding 7, not 6.'), ('Subtract 7 from 35', 'That would find 4 × 7. You want one more group, so add.')], 0, '6 × 7 is one group of 7 more than 5 × 7. 35 + 7 = 42.')),
 'true_story': story('The boy who added 1 to 100 in seconds', 'A famous story about a clever student, a bored teacher and a pattern.', [
   ('About 1787', 'A teacher wants some quiet time', 'The story is told about Carl Friedrich Gauss, who later became one of the greatest mathematicians ever. His teacher in Germany, hoping for a long quiet time, told the class to add up all the numbers from 1 to 100.', 'Brunswick, Germany'),
   ('Seconds later', 'The pattern', 'Young Gauss saw that 1 + 100 = 101, 2 + 99 = 101, 3 + 98 = 101. There are 50 pairs like that. 50 × 101 = 5 050. He wrote the answer on his slate right away.'),
   ('Why it matters', 'Facts plus patterns beat counting', 'Gauss did not know a special trick. He used number facts and a pattern. That is what fluency really means: seeing how numbers work together.')],
   sources=['Told about Carl Friedrich Gauss, probably with some details added over time. The maths (50 pairs of 101) is exact.']),
 'wow_facts': wow(('4,000 years', 'ago, Babylonian students used clay tablets with multiplication tables.'), ('5 050', 'is the sum of every number from 1 to 100.'), ('9s trick', 'The digits of every answer in the 9s facts add to 9: 18 (1+8), 27 (2+7), 36 (3+6).')),
 'quick_check': [
   mc('Which fact does 8 × 7 equal?', '56', [('54', '54 = 6 × 9. For 8 × 7, think 8 × 7 = 8 × 5 + 8 × 2 = 40 + 16.'), ('49', '49 = 7 × 7. 8 × 7 is one more group of 7.')], 0, '7 × 7 = 49, and one more 7 is 56.'),
   mc('Which trick finds 9 × 6 fast?', '10 × 6 − 6', [('9 + 6', 'That is addition. Multiplication means 9 groups of 6.'), ('10 × 6 + 6', '10 × 6 + 6 is 11 groups. Take one group away instead.')], 0, '10 × 6 = 60 and one less group of 6 is 54.')],
 'activities': [MIF('Multiplication Tables', 'https://www.mathsisfun.com/tables.html', 'Make a table, practise facts and print it.')],
}

DATA['_hub'] = {
 'hub_video': video('cZH0YnFpjwU', 'A brief history of numerical systems', 'TED-Ed', 5.1,
   'People have counted in lots of ways. See why our ten-digit place-value system won.',
   ['Count how many different number systems the video shows.', 'Notice what is missing in the older systems.', 'Find the idea that makes our system easy for big numbers.']),
}

if __name__ == '__main__':
    apply('whole-number-operations', DATA)
