import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import *
DATA = {}
DATA['read-and-write-big-numbers'] = {
 'true_story': story('The nine-year-old who named the biggest number', 'In the 1920s, an American mathematician asked his nephew to invent a name for a huge number. The name later became a famous company.', [
   ('About 1920', 'A question for a child', 'Mathematician Edward Kasner wanted a name for 1 followed by 100 zeros. He asked his nine-year-old nephew, Milton Sirotta, to make one up. Milton said: “googol”.', 'New York, USA'),
   ('How big?', 'A 1 and 100 zeros', 'A googol is far bigger than the number of tiny particles in the whole part of the universe we can see (about 1 followed by 80 zeros). Say it with place value: it has 101 digits, far past millions, billions and trillions.'),
   ('Today', 'A number inspires a company name', 'The name of the company Google is a play on the word googol. Its founders liked the idea of a search engine for a huge amount of information.', 'California, USA')],
   sources=['Wikipedia: Googol (coined in 1920 by nine-year-old Milton Sirotta)']),
 'wow_facts': wow(('1 000 000 000', 'is a billion: a 1 with 9 zeros. A million seconds is about 12 days, but a billion seconds is about 32 years.'), ('101 digits', 'is how long a googol is: a 1 and 100 zeros.'), ('about 8 billion', 'people live on Earth, a number written with 10 digits.')),
 'quick_check': [mc('Which number is “four million, twenty thousand, three”?', '4 020 003', [('4 200 003', '4 200 003 has 2 hundred thousands, not 2 ten thousands. Say it: four million, two hundred thousand, three.'), ('4 020 030', 'The last two digits say 30. The words say three, so the ones place is 3.')], 0, '4 million, 0 hundred thousand, 2 ten thousands, 0 thousands, 0 hundreds, 0 tens, 3 ones.')],
}
DATA['the-ten-times-pattern'] = {
 'true_story': story('A dot that became zero', 'Place value only works if you can show an empty place. People worked this out in India more than 1,700 years ago.', [
   ('Long ago', 'A dot in a birch-bark book', 'The Bakhshali manuscript was found in 1881 in a village in what is now Pakistan. It is a maths book written on birch bark, and it uses a dot as a placeholder for zero. Scientists who dated it found different pages from different centuries, between about 200 and 1000 CE, and experts still debate the dates.', 'South Asia'),
   ('628 CE', 'Zero becomes a number', 'The Indian mathematician Brahmagupta wrote rules for using zero in calculations, such as what happens when you add or multiply with it.', 'India'),
   ('Today', 'Why zero matters', 'Without zero, 305 and 35 would look the same. Zero holds an empty place, so each digit is worth ten times more than the digit on its right.')],
   sources=['Wikipedia: Bakhshali manuscript (the dating is still debated); Wikipedia: Brahmagupta (Brahmasphutasiddhanta, 628 CE)']),
 'wow_facts': wow(('×10', 'Every place is worth ten times the place to its right.'), ('XL', 'is 40 in Roman numerals. The Romans had no zero, so they needed different symbols instead of an empty place.'), ('1 digit', 'is all it takes to change a number a lot: 3 000 and 30 000.')),
 'quick_check': [mc('What is 10 times 4 500?', '45 000', [('450 000', 'That is 100 times. Ten times moves every digit one place left.'), ('4 510', 'Multiplying by 10 does not add 10. Every digit shifts one place left.')], 0, 'Each digit moves one place left: 4 500 becomes 45 000.')],
}
DATA['tenths-hundredths-thousandths'] = {
 'true_story': story('The man who made fractions disappear', 'In 1585, a Flemish mathematician wrote a short booklet that changed how Europe did sums with parts.', [
   ('1585', 'The Tenth', 'Simon Stevin published “De Thiende”, which means “The Tenth”. He showed that you can write fractions of tenths, hundredths and thousandths just like whole numbers.', 'The Netherlands'),
   ('The method', 'Circled digits', 'He had no decimal point. He wrote 5.912 as 5 ⓪ 9 ① 1 ② 2 ③, with a circle showing each place. It looked odd, but the idea was brilliant: parts of a whole can use the same place value as big numbers.'),
   ('His promise', 'Everyone can do it', 'Stevin said decimals would make sums so simple that even ordinary people, such as merchants and surveyors, could do them. He was right.')],
   sources=['Wikipedia: Simon Stevin (De Thiende, 1585)']),
 'wow_facts': wow(('0.1', 'is one tenth. It takes ten tenths to make 1.'), ('0.001', 'is one thousandth. A millimetre is a thousandth of a metre.'), ('1585', 'is the year Stevin explained decimals to Europe. Arab mathematicians had used them earlier.')),
 'quick_check': [mc('Which is the value of the 7 in 4.073?', '7 hundredths', [('7 tenths', 'The 7 is the second digit after the point, so it is hundredths.'), ('7 thousandths', 'Thousandths is the third digit after the point. The 3 is in that place.')], 0, 'The places go tenths, hundredths, thousandths. The 7 is in the hundredths place.')],
}
DATA['read-and-write-decimals'] = {
 'true_story': story('The fastest 9.58 seconds ever', 'In Berlin in 2009, Usain Bolt ran so fast that “nine and fifty-eight hundredths” became famous.', [
   ('August 2009', 'A final to remember', 'At the World Championships in Berlin, Usain Bolt of Jamaica lined up for the 100 m final. The stadium was packed.', 'Berlin, Germany'),
   ('9.58', 'Nine and fifty-eight hundredths', 'He crossed the line in 9.58 seconds. We say it as “nine and fifty-eight hundredths seconds”. The 9 is whole seconds, the 5 is five tenths and the 8 is eight hundredths.'),
   ('A record that stands', 'Still the fastest', 'No one has run the 100 m faster in the years since. Timing to hundredths of a second is how races are fairly decided.')],
   sources=['World Athletics: men’s 100 m world record, 9.58 s, Berlin, August 16, 2009']),
 'wow_facts': wow(('0.01 s', 'is smaller than the blink of an eye. Sprint timers measure to the hundredth.'), ('9.58', 'is read “nine and fifty-eight hundredths”: say “and” only for the decimal point.'), ('37.58 km/h', 'is Bolt’s average speed over the whole 100 m. His top speed was even faster.')),
 'quick_check': [mc('How do you say 0.06 in words?', 'six hundredths', [('six tenths', '0.6 is six tenths. 0.06 has the 6 in the hundredths place.'), ('sixty', 'The decimal point makes this a part of a whole. It is smaller than 1.')], 0, 'The 6 is in the hundredths place: six hundredths.')],
}
DATA['decimals-on-a-number-line'] = {
 'true_story': story('The mountain that got re-measured', 'For decades, the tallest mountain in Canada was measured with a ruler, a map and a lot of guessing. Then came satellites.', [
   ('1925', 'First to the top', 'Mount Logan, in Yukon, was first climbed in 1925. It is Canada’s highest mountain.', 'Yukon'),
   ('1925', 'Thought to be taller', 'When the first climbers reached the top in 1925, the mountain was believed to be about 6,050 metres tall.', ''),
   ('1992', 'Measured again', 'A new survey found the height is 5,959 m. The mountain had not shrunk. The measurement had become more exact, like zooming in on a number line.', 'Mount Logan, Yukon')],
   sources=['The Canadian Encyclopedia: Mount Logan (5,959 m from the 1992 resurvey; first climbed 1925)']),
 'wow_facts': wow(('5 959 m', 'is Mount Logan’s height. That is almost 6 km.'), ('0.5', 'is halfway between 0 and 1 on a number line.'), ('zoom', 'Any two decimals have another decimal between them. Number lines can be zoomed in forever.')),
 'quick_check': [mc('Which decimal is halfway between 0.4 and 0.5?', '0.45', [('0.9', '0.4 + 0.5 = 0.9, but halfway is half of that.'), ('0.04', '0.04 is smaller than 0.4.')], 0, 'Zoom in: 0.4 = 0.40 and 0.5 = 0.50, so the middle is 0.45.')],
}
DATA['compare-and-order-numbers'] = {
 'true_story': story('A tie for gold, and a 16-year-old from Toronto', 'At the 2016 Olympics, two swimmers touched the wall at exactly the same time.', [
   ('Rio 2016, day six', 'The 100 m freestyle final', 'In Rio de Janeiro, 16-year-old Penny Oleksiak of Canada raced for gold against the best swimmers in the world.', 'Rio de Janeiro, Brazil'),
   ('52.70', 'Same time, same place', 'Penny and American Simone Manuel finished in exactly 52.70 seconds. They tied, each winning gold. It set a new Olympic record.'),
   ('Comparing', 'Equal decimals', 'When two decimals are exactly equal, the comparison sign is =. If a swimmer had done 52.71, the comparison would be 52.70 < 52.71. Penny won four medals that week, the first Canadian to do that at one Summer Games.')],
   sources=['Olympics.com: Rio 2016 women’s 100 m freestyle; Swimming Canada / COC on Penny Oleksiak']),
 'wow_facts': wow(('52.70 = 52.7', 'Trailing zeros after a decimal point do not change the value.'), ('0.5 > 0.45', 'Even though 45 is more than 5, 0.5 is bigger than 0.45. Compare place by place.'), ('4 medals', 'is how many Penny Oleksiak won in Rio: 1 gold, 1 silver and 2 bronze.')),
 'quick_check': [mc('Which is greater: 0.8 or 0.75?', '0.8', [('0.75', '0.75 has more digits, but 0.8 is 8 tenths, which is more than 7 tenths.'), ('They are equal', '0.80 and 0.75 are different. Compare tenths first.')], 0, '0.8 = 0.80, which is more than 0.75.')],
}
DATA['round-numbers'] = {
 'true_story': story('How tall is Everest? It depends how you round', 'The world’s highest mountain has been given many heights, partly because of rounding.', [
   ('1950s', 'About 8,848 metres', 'A survey of India in the early 1950s measured Everest at about 8,848 m, a number that stayed popular for decades.', 'India and Nepal'),
   ('1999', 'About 8,850 metres', 'An American team used GPS and said 8,850 m. The two numbers are close, and each is a different round-off of the true height.'),
   ('December 8, 2020', '8,848.86 metres', 'China and Nepal announced a joint measurement: 8,848.86 m. Round to the nearest metre and you get 8,849 m. Round to the nearest hundred and it is 8,800 m. Which you use depends on how exact you need to be.', 'Nepal and China')],
   sources=['Wikipedia: Mount Everest (Survey of India 1952 to 1954; 1999 American GPS survey; China and Nepal announcement, December 8, 2020)']),
 'wow_facts': wow(('8 848.86 m', 'is Everest’s official height since 2020.'), ('5 or more', 'rounds up. 4 or less rounds down. 8 848.86 rounds up to 8 849.'), ('~', 'The wavy equals sign (≈) means “about equal”. 8 849 ≈ 8 848.86.')),
 'quick_check': [mc('Round 3 476 to the nearest hundred.', '3 500', [('3 400', 'The tens digit is 7, so round up to 3 500.'), ('3 480', 'That rounds to the nearest ten, not the nearest hundred.')], 0, 'The tens digit is 7 (5 or more), so round the hundreds up: 3 500.')],
}
if __name__ == '__main__':
    apply('place-value', DATA)
