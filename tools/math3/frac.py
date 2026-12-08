import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import *
MA, MJ = 'Math Antics', 'Math with Mr. J'
MIF = lambda t, u, d: act('explanation', 'Math Is Fun', t, u, d)
DATA = {}

DATA['proper-fractions'] = {
 'video': video('CA9XLJpQp3c', 'Fractions are parts', MA, 5.3,
   'See a fraction as equal parts of one whole. Watch what the top and the bottom number each tell you.',
   ['Find what the bottom number (denominator) counts.', 'Find what the top number (numerator) counts.', 'Notice why the parts must be equal.'],
   mc('A pizza is cut into 8 equal slices and you eat 3. What fraction did you eat?', '3/8', [('8/3', 'The bottom number is the total number of equal parts: 8.'), ('3/5', '5 is the slices that are left. The bottom number counts all the slices, 8.')], 0, '3 parts out of 8 equal parts is 3/8.')),
 'true_story': story('Egypt’s unit fractions and the oldest fraction table', 'The Egyptians loved fractions with 1 on top, and they wrote down tables to find them.', [
   ('About 1550 BCE', 'Everything is a piece of 1', 'Egyptian scribes wrote most fractions as unit fractions: ones with 1 on top, such as 1/2, 1/3 or 1/10. To write 3/4 they wrote 1/2 + 1/4. There was one exception: they also had a special sign for 2/3.', 'Egypt'),
   ('The table', 'A cheat sheet for sharing', 'The Rhind Papyrus starts with a long table that shows how to write 2 divided by every odd number from 3 to 101 as unit fractions. Scribes used it to share bread and beer fairly.'),
   ('Today', 'Fractions everywhere', 'Our top and bottom numbers (numerator and denominator) came later. Fractions are still how we share pizza, tell time (a quarter past) and read music (a half note).')],
   whatif=('Try it', 'Show 3/4 as 1/2 + 1/4 with two paper strips. Is there another way to write 3/4 as unit fractions?'),
   sources=['British Museum and Encyclopaedia Britannica: Rhind Papyrus and Egyptian fractions']),
 'wow_facts': wow(('1/2', 'is half. A “half note” in music lasts half as long as a whole note.'), ('1/4', 'of an hour is 15 minutes. That is why we say “quarter past”.'), ('about 1202', 'is when Fibonacci helped to bring the fraction bar (the line between top and bottom) to Europe from the Arab world.')),
 'quick_check': [
   mc('Which fraction is largest?', '3/4', [('1/4', 'Same size parts, but 1 part is smaller than 3 parts.'), ('3/8', '8 parts means each part is smaller than a quarter. 3/8 is less than 3/4.')], 0, '3/4 is the largest. 1/4 and 3/8 are both less than 1/2.'),
   mc('What does the 5 mean in 2/5?', 'The whole is cut into 5 equal parts', [('You have 5 parts', 'You have 2 parts. The 5 tells how many equal parts make the whole.'), ('There are 5 wholes', 'It is 1 whole cut into 5 equal parts.')], 0, 'The bottom number says how many equal parts the whole is cut into.')],
 'activities': [MIF('Fractions', 'https://www.mathsisfun.com/fractions.html', 'Clear, friendly explanations of fractions with pictures.')],
}

DATA['equivalent-fractions'] = {
 'video': video('dBZ2QGZBH6M', 'Equivalent fractions', MJ, 6.5,
   'Watch how the same amount can be written with different tops and bottoms.',
   ['Find the number the top and bottom are multiplied by.', 'Notice that the fraction looks different but the amount does not change.', 'Try a fraction on your own before the teacher does.'],
   mc('Which fraction is equivalent to 2/3?', '8/12', [('3/4', 'Not the same amount. 3/4 is 9/12, and 2/3 is 8/12.'), ('2/6', 'Only the bottom was multiplied by 2. The top must change too.')], 0, '2/3 × 4/4 = 8/12.')),
 'true_story': story('Six loaves, ten hungry men', 'A 3,500-year-old Egyptian maths problem about sharing bread equally.', [
   ('About 1550 BCE', 'A problem on a papyrus', 'The Rhind Papyrus has this problem: share 6 loaves of bread equally among 10 men. How much does each man get?', 'Egypt'),
   ('The answer', 'Each gets 6/10', 'Each man gets 6 ÷ 10 = 6/10 of a loaf. The scribe wrote it as 1/2 + 1/10, because he only used unit fractions.'),
   ('The check', '6/10 = 3/5 = 5/10 + 1/10', '5/10 is the same as 1/2, and 1/10 stays 1/10. 5/10 + 1/10 = 6/10, so the scribe’s answer and ours are equivalent fractions: different names for the same amount of bread.')],
   sources=['Rhind Mathematical Papyrus, Problem 3 (British Museum EA 10058)']),
 'wow_facts': wow(('1/2 = 2/4 = 4/8', 'You can find these on any tape measure or ruler. Carpenters use them all day.'), ('50%', 'is another name for 1/2. Fractions, decimals and percents are all names for amounts.'), ('Infinite', 'There are infinitely many fractions equal to 1/2: 1/2, 2/4, 3/6, 4/8, 5/10 and so on forever.')),
 'quick_check': [
   mc('Which fraction is equal to 3/5?', '9/15', [('6/15', 'Top and bottom both need to be multiplied by 3: 3 × 3 = 9.'), ('3/15', 'The bottom changed (5 → 15) but the top did not.')], 0, '3/5 × 3/3 = 9/15.'),
   mc('Simplify 12/16.', '3/4', [('6/8', 'That is equivalent, but it is not in simplest form. Divide by 4, not 2.'), ('4/3', 'The top and bottom are flipped.')], 0, 'Divide the top and bottom by 4: 3/4.')],
 'activities': [MIF('Equivalent Fractions', 'https://www.mathsisfun.com/equivalent_fractions.html', 'Pictures and rules for equivalent fractions.')],
}

DATA['mixed-numbers'] = {
 'video': video('96NOYcnmThU', 'Mixed numbers to improper fractions', MJ, 4.3,
   'See a mixed number as whole pieces plus some extra pieces.',
   ['Notice how the whole number is changed into fraction pieces.', 'Find the step where the extra pieces are added.', 'Check the answer by changing it back.'],
   mc('How many quarters are in 2 1/4 dollars?', '9 quarters', [('8 quarters', '2 dollars is 8 quarters, but you also have 1 more quarter.'), ('6 quarters', 'Each whole dollar is 4 quarters, not 3.')], 0, '2 × 4 = 8 quarters plus 1 more = 9 quarters.')),
 'true_story': story('The fraction that gave us “ounce” and “inch”', 'The Romans loved the number 12 so much that their fractions were all twelfths.', [
   ('Ancient Rome', 'A whole is 12 parts', 'The Romans used fractions with 12 on the bottom. One twelfth was called an “uncia”. Their coin, the “as”, was split into 12 unciae.', 'Rome'),
   ('The word', 'Uncia travels', 'The word “uncia” turned into our words “ounce” (one twelfth of a Roman pound) and “inch” (one twelfth of a foot).'),
   ('Mixed numbers', 'A foot and a bit', 'That is why a mixed measurement like 2 feet 5 inches feels natural: 2 5/12 feet. A mixed number is just whole units plus a fraction of one.')],
   sources=['Oxford English Dictionary and Encyclopaedia Britannica: Roman fractions; the origins of the words ounce and inch']),
 'wow_facts': wow(('2 1/2', 'cups of flour is a very common recipe amount, a mixed number.'), ('12', 'is a great denominator: it splits into halves, thirds, quarters and sixths.'), ('3 1/7', 'was a very old fraction used to estimate pi, the number you get when you divide a circle’s distance around by its distance across.')),
 'quick_check': [
   mc('What is 3 2/5 as an improper fraction?', '17/5', [('15/5', '3 wholes are 15/5, but you forgot the 2/5 left over.'), ('32/5', 'Do not join the digits. 3 × 5 = 15, then add 2.')], 0, '3 × 5 = 15, and 15 + 2 = 17. So 3 2/5 = 17/5.'),
   mc('Where is 2 3/4 on a number line?', 'Between 2 and 3, closer to 3', [('Between 3 and 4', 'The whole number part is 2, so it is just past 2.'), ('Between 2 and 3, closer to 2', '3/4 is more than half, so it is closer to 3.')], 0, '2 3/4 is three quarters of the way from 2 to 3.')],
 'activities': [MIF('Mixed Fractions', 'https://www.mathsisfun.com/mixed-fractions.html', 'Mixed fractions explained with pictures.')],
}

DATA['improper-fractions'] = {
 'video': video('EpXCr2iax5E', 'Improper fractions to mixed numbers', MJ, 5.9,
   'See how many wholes are hiding inside a fraction with a big top number.',
   ['Find the division the teacher does with the top and bottom numbers.', 'Say what the quotient and the remainder each become.', 'Check by drawing the wholes.'],
   mc('What is 11/4 as a mixed number?', '2 3/4', [('2 1/4', '11 ÷ 4 = 2 with 3 left, not 1.'), ('3 2/4', '4 × 3 = 12, which is bigger than 11.')], 0, '11 ÷ 4 = 2 remainder 3, so it is 2 3/4.')),
 'true_story': story('Five beats in a bar: the jazz song that was “wrong”', 'Most songs count 4 beats in a bar. In 1959, a jazz band recorded one with 5.', [
   ('1959', 'A tune in 5/4 time', 'Dave Brubeck’s quartet recorded “Take Five”, written by saxophonist Paul Desmond. The title tells you the secret: five quarter-note beats in every bar. That is the fraction 5/4, an improper fraction.', 'New York, USA'),
   ('Listen for it', 'Count 1-2-3-4-5', 'Most songs feel like 4/4: four beats of one quarter note each. In “Take Five”, each bar has one extra beat, so it feels like it keeps tripping forward.'),
   ('Improper? No way', 'More than a whole is just fine', '5/4 means more than one whole bar of 4/4. That is what “improper” means: the top is bigger than the bottom. It is not wrong, just bigger than 1.')],
   sources=['Encyclopaedia Britannica: Dave Brubeck; Library of Congress: “Take Five” (National Recording Registry)']),
 'wow_facts': wow(('5/4', 'is the time signature of “Take Five”. “Time signatures” look like fractions!'), ('7/4', 'The song “Money” by Pink Floyd is in 7/4 time.'), ('4/4', 'is called “common time” and is the most common time signature in popular music.')),
 'quick_check': [
   mc('Which is an improper fraction?', '9/7', [('7/9', 'The top is smaller than the bottom. That is a proper fraction.'), ('1 2/7', 'This is a mixed number, not a fraction with the top bigger than the bottom.')], 0, '9/7 is more than 1 because 9 is more than 7.'),
   mc('Change 13/5 to a mixed number.', '2 3/5', [('3 2/5', '13 ÷ 5 = 2 with a remainder of 3.'), ('2 5/3', 'The remainder goes over the original bottom number, 5.')], 0, '13 ÷ 5 = 2 remainder 3, so it is 2 3/5.')],
 'activities': [MIF('Improper Fractions', 'https://www.mathsisfun.com/improper-fractions.html', 'Improper fractions and mixed numbers explained.')],
}

DATA['compare-and-order'] = {
 'video': video('KNdUJQ_qd4U', 'Comparing fractions', MA, 6.5,
   'Watch the three ways to compare fractions: same bottom, same top, and finding a common denominator.',
   ['Find which case is easiest to compare.', 'Watch how the common denominator is chosen.', 'Test the trick: does the bigger bottom number mean a bigger fraction?'],
   mc('Which is bigger, 1/3 or 1/4?', '1/3', [('1/4', 'A bigger bottom number means smaller pieces, so 1/4 is smaller.'), ('They are equal', '1/3 is cut into 3 parts, 1/4 into 4 parts. Thirds are bigger pieces.')], 0, 'The more pieces a whole is cut into, the smaller each piece is.')),
 'true_story': story('The burger that people thought was too small', 'In the 1980s, one burger company lost a big battle with a fraction.', [
   ('1980s', 'A bigger burger for the same price', 'The A&W restaurant chain in the United States introduced a 1/3-pound burger to compete with McDonald’s 1/4-pound Quarter Pounder. It was bigger and cost the same. It also tasted better in tests.', 'USA'),
   ('The problem', 'Customers thought 1/4 was bigger', 'The burger did not sell. Many customers thought 1/4 was bigger than 1/3 because 4 is bigger than 3. They believed they were getting less meat for the same money.'),
   ('The lesson', 'Bigger bottom, smaller piece', 'A pizza cut into 3 slices has bigger slices than one cut into 4. 1/3 > 1/4. Comparing fractions the right way can save a business, and your lunch.')],
   sources=['Alfred Taubman’s memoir Threshold Resistance (2007) and news reports on the A&W “Third Pounder”']),
 'wow_facts': wow(('1/3 > 1/4', 'Yes, a third of a pizza is more than a quarter of the same pizza.'), ('0.333...', 'is 1/3 as a decimal. The 3s never stop.'), ('1/8', 'The “eighth note” in music is a fraction of a bar: eight of them fit in a bar of 4/4.')),
 'quick_check': [
   mc('Which fraction is closest to 1/2?', '5/9', [('1/9', '1/9 is much smaller than 1/2.'), ('8/9', '8/9 is close to 1, not 1/2.')], 0, 'Half of 9 is 4.5, so 5/9 is very close to 1/2.'),
   mc('Order from smallest to largest: 1/2, 1/4, 3/4.', '1/4, 1/2, 3/4', [('1/2, 1/4, 3/4', '1/4 is smaller than 1/2. Think of quarters: 1/4, 2/4, 3/4.'), ('3/4, 1/2, 1/4', 'That is from largest to smallest.')], 0, '1/2 = 2/4, so the order is 1/4, 2/4, 3/4.')],
 'activities': [MIF('Fractions', 'https://www.mathsisfun.com/fractions.html', 'Clear, friendly explanations of fractions with pictures.')],
}

DATA['add-subtract-fractions'] = {
 'video': video('CoCmsyFQ_Xc', 'Adding fractions with unlike denominators', MJ, 7.7,
   'Watch how both fractions are changed to the same-size pieces before they can be added.',
   ['Find the common denominator the teacher picks.', 'Notice that only the top numbers are added.', 'Watch the final step: is the answer simplified?'],
   mc('What is 1/2 + 1/4?', '3/4', [('2/6', 'You cannot add the tops and the bottoms. Make the pieces the same size first.'), ('1/4', 'You should end up with more than 1/2, not less.')], 0, '1/2 = 2/4. 2/4 + 1/4 = 3/4.')),
 'true_story': story('A 3,500-year-old way to add 1/3 and 1/15', 'Egyptian scribes had no calculators, but they could add fractions with different bottoms.', [
   ('About 1550 BCE', 'Splitting 2 loaves', 'The Rhind Papyrus table says that 2/5 = 1/3 + 1/15. That means two fifths of a loaf is the same as a third of a loaf plus a fifteenth.', 'Egypt'),
   ('Check it', 'Make the pieces the same size', '1/3 = 5/15. So 5/15 + 1/15 = 6/15. Divide the top and bottom by 3 and you get 2/5. The scribe was right.'),
   ('The skill', 'Common denominators', 'To add fractions with different bottoms, change them to a common denominator first. People have used this idea for at least 3,500 years.')],
   whatif=('Your turn', 'Show that 1/2 + 1/3 = 5/6 using sixths.'),
   sources=['Rhind Mathematical Papyrus, 2/n table (British Museum EA 10058)']),
 'wow_facts': wow(('1/2 + 1/3 + 1/6', 'equals exactly 1. A whole in three unit fractions!'), ('5/6', 'of a pizza is left after you eat 1/6. Subtracting fractions is taking pieces away.'), ('1/2 + 1/4 + 1/8 + 1/16 + ...', 'If you keep adding half of what is left, you get closer and closer to 1 but never go over.')),
 'quick_check': [
   mc('What is 3/4 − 1/8?', '5/8', [('2/4', 'You cannot subtract tops and bottoms separately. Change 3/4 to eighths.'), ('2/8', '3/4 = 6/8, and 6/8 − 1/8 = 5/8.')], 0, '3/4 = 6/8. 6/8 − 1/8 = 5/8.'),
   mc('Estimate: is 2/5 + 3/8 more or less than 1?', 'Less than 1', [('More than 1', '2/5 and 3/8 are both less than 1/2, so they add to less than 1.'), ('Exactly 1', '2/5 + 3/8 = 31/40, which is less than 40/40.')], 0, 'Both fractions are less than 1/2, so the sum is less than 1.')],
 'activities': [MIF('Adding Fractions', 'https://www.mathsisfun.com/fractions_addition.html', 'Adding fractions with the same and different denominators.')],
}

DATA['_hub'] = {
 'hub_video': video('362JVVvgYPE', 'Fractions!', 'Scratch Garden', 6.7,
   'A fun introduction to what fractions are, and why we need them.',
   ['Find all the things that can be split into fractions.', 'Notice how every fraction needs equal parts.', 'Count the ways a fraction is used in real life.']),
}
if __name__ == '__main__':
    apply('fractions', DATA)
