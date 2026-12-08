"""Adds the lesson 'Divisibility and Factors' to whole-number-operations (Alberta Gr5 'determine divisibility of natural numbers').
Run: python3 tools/math4/divisibility.py   (idempotent)"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scenes_div
ROOT = pathlib.Path(__file__).resolve().parents[2]
UID = 'whole-number-operations'
KEY = 'divisibility-and-factors'
art = ROOT / f'site/assets/units/{UID}/story'; art.mkdir(parents=True, exist_ok=True)
cards = ROOT / f'site/assets/units/{UID}/cards'
for i in (1, 2, 3):
    (art / f'divisibility-{i}.svg').write_text(scenes_div.S[f'divisibility-{i}'])
(cards / f'{KEY}.svg').write_text(scenes_div.S['divisibility-3'])

def q(text, right, wrong, explain):
    ch = [right] + [w[0] for w in wrong]
    return {'q': text, 'right': right, 'wrong': wrong, 'explain': explain}
import zlib
def mc(text, right, wrong, explain):
    choices = [right] + [w[0] for w in wrong]
    fb = [''] + [w[1] for w in wrong]
    k = zlib.crc32(text.encode()) % len(choices)
    choices.insert(k, choices.pop(0)); fb.insert(k, fb.pop(0))
    return {'q': text, 'choices': choices, 'answer': k, 'explain': explain, 'feedback': fb}

L = {
 'slug': KEY, 'path': f'math/{UID}/{KEY}.html', 'card': f'assets/units/{UID}/cards/{KEY}.svg',
 'title': 'Divisibility and Factors',
 'seo_title': 'Divisibility Rules and Factors: Tests for 2, 3 and 5 (Grade 5 Math)',
 'intro': 'Find out whether one number divides another with nothing left over, and use quick tests to find every factor.',
 'description': 'Grade 5 math lesson on divisibility. Learn the tests for 2, 3 and 5, find all the factors of a number in pairs, and tell prime numbers from composite numbers. With a free interactive.',
 'teaches': 'Determine divisibility of natural numbers using tests for 2, 3 and 5, and find factors of natural numbers.',
 'learn_heading': 'Does it divide evenly?',
 'learn': [
  {'title': 'Divisible means no remainder', 'body': 'A number is divisible by another number if you can divide it and the remainder is 0. 24 is divisible by 6 because 24 ÷ 6 = 4 exactly. 25 is not divisible by 6 because 25 ÷ 6 leaves 1 left over. Careful: you can never divide by zero. Nothing can be shared into zero groups.',
   'say': 'A number is divisible by another number if you can divide it and the remainder is zero.'},
  {'title': 'Factors come in pairs', 'body': 'A factor of a number is a number that divides it exactly. The factors of 12 are 1, 2, 3, 4, 6 and 12. Find them in pairs: 1 × 12, 2 × 6 and 3 × 4 all make 12. Try 1, 2, 3 and so on in order, and stop when the pairs start to repeat.',
   'visual': '<p style="font-weight:800;font-size:1.1em;margin:.3rem 0">12 = 1 × 12 &nbsp; = 2 × 6 &nbsp; = 3 × 4</p>'},
  {'title': 'The test for 2 and the test for 5 use the last digit', 'body': 'A number is divisible by 2 if its last digit is 0, 2, 4, 6 or 8. It is divisible by 5 if its last digit is 0 or 5. You only need to look at the last digit. 3,470 is divisible by both 2 and 5. 3,475 is divisible by 5 but not by 2.'},
  {'title': 'The test for 3 adds the digits', 'body': 'A number is divisible by 3 if the sum of its digits is divisible by 3. Take 4,521: 4 + 5 + 2 + 1 = 12, and 12 is divisible by 3, so 4,521 is too. Take 4,522: 4 + 5 + 2 + 2 = 13, and 13 is not divisible by 3, so 4,522 is not.'},
  {'title': 'Prime and composite numbers', 'body': 'A prime number has exactly two factors: 1 and itself. 2, 3, 5, 7, 11 and 13 are prime. A composite number has more than two factors, like 12. The number 1 is neither: it has only one factor.'},
 ],
 'vocab': [['Divisible', 'Can be divided with a remainder of 0.'], ['Factor', 'A number that divides another number exactly.'], ['Multiple', 'What you get when you multiply a number by 1, 2, 3 and so on.'],
           ['Divisibility test', 'A quick check that tells you if a number divides evenly without doing the division.'], ['Prime number', 'A number with exactly two factors: 1 and itself.'], ['Composite number', 'A number with more than two factors.']],
 'quick_check': [
  mc('Which number is divisible by 5?', '3,460', [('3,462', 'The last digit must be 0 or 5.'), ('3,468', 'The last digit must be 0 or 5.')], 'It ends in 0.'),
  mc('Is 2,418 divisible by 3?', 'Yes, the digits add to 15', [('No, the digits add to 14', 'Add again: 2 + 4 + 1 + 8 = 15.'), ('No, it is an even number', 'Even numbers can still be divisible by 3. Add the digits instead.')], '2 + 4 + 1 + 8 = 15, and 15 is divisible by 3.'),
  mc('Which list shows all the factors of 18?', '1, 2, 3, 6, 9, 18', [('1, 2, 3, 6, 18', 'You are missing 9: 2 × 9 = 18.'), ('2, 3, 6, 9', 'Every number has 1 and itself as factors.')], '1 × 18, 2 × 9 and 3 × 6.'),
 ],
 'explore': {'heading': 'Factor lab', 'text': 'Slide to any number from 1 to 100 and see its tests and every dot rectangle. Then try the Divisible? and Find factors challenges.', 'type': 'interactive', 'name': 'factor-lab', 'title': 'Factor lab', 'height': 600, 'description': 'Explore tests for 2, 3 and 5, practise divisibility, and find all the factors of a number.'},
 'examples': [
  {'title': 'Is 7,235 divisible by 2, 3 or 5?', 'steps': ['The last digit is 5, so it is divisible by 5. It is not 0, 2, 4, 6 or 8, so it is not divisible by 2.', 'Digits: 7 + 2 + 3 + 5 = 17. 17 is not divisible by 3, so 7,235 is not divisible by 3.', 'Answer: divisible by 5 only.']},
  {'title': 'Find all the factors of 36', 'steps': ['Try numbers in order: 1 × 36 = 36, 2 × 18 = 36, 3 × 12 = 36, 4 × 9 = 36.', '5 does not work. 6 × 6 = 36.', 'The next number to try would be 7, but 7 is bigger than 6, so the pairs repeat. Stop.', 'Factors: 1, 2, 3, 4, 6, 9, 12, 18, 36.']},
 ],
 'misconception': {'claim': '“Every odd number is prime.”', 'why': 'Not true. 9 is odd, but 3 × 3 = 9, so 9 has three factors: 1, 3 and 9. 15 and 21 are odd and composite too.'},
 'guided': {'problem': 'Is 1,236 divisible by 2, 3 and 5? Find out with the tests.', 'steps': [
  {'q': 'What is the last digit of 1,236?', 'answers': ['6'], 'hint': 'Look at the number on the far right.', 'explain': 'The last digit is 6.'},
  {'q': 'Is 1,236 divisible by 2? (yes or no)', 'answers': ['yes', 'y'], 'hint': 'Is 6 one of 0, 2, 4, 6, 8?', 'explain': 'Yes, 6 is an even digit.'},
  {'q': 'What do the digits of 1,236 add up to?', 'answers': ['12'], 'hint': '1 + 2 + 3 + 6', 'explain': '1 + 2 + 3 + 6 = 12.'},
  {'q': 'Is 1,236 divisible by 3? (yes or no)', 'answers': ['yes', 'y'], 'hint': 'Is 12 divisible by 3?', 'explain': 'Yes: 12 ÷ 3 = 4.'},
  {'q': 'Is 1,236 divisible by 5? (yes or no)', 'answers': ['no', 'n'], 'hint': 'The last digit must be 0 or 5.', 'explain': 'No. The last digit is 6.'}]},
 'practice': [
  mc('Which number is NOT divisible by 2?', '1,507', [('1,508', 'It ends in 8, so it is divisible by 2.'), ('1,500', 'It ends in 0, so it is divisible by 2.')], '1,507 ends in 7, an odd digit.'),
  mc('Which number is divisible by 3?', '513', [('514', '5 + 1 + 4 = 10, not divisible by 3.'), ('515', '5 + 1 + 5 = 11, not divisible by 3.')], '5 + 1 + 3 = 9, and 9 is divisible by 3.'),
  mc('How many factors does 7 have?', '2', [('1', '7 has 1 and 7.'), ('3', 'Only 1 × 7 = 7 works.')], '7 is prime: 1 and 7.'),
  mc('Which is a pair of factors of 28?', '4 and 7', [('3 and 9', '3 × 9 = 27, not 28.'), ('5 and 6', '5 × 6 = 30, not 28.')], '4 × 7 = 28.'),
  mc('Which number is composite?', '21', [('13', '13 only has factors 1 and 13, so it is prime.'), ('17', '17 only has factors 1 and 17, so it is prime.')], '21 = 3 × 7, so it has more than two factors.'),
  mc('A number is divisible by both 2 and 5. What must its last digit be?', '0', [('5', '5 is not even, so 2 does not work.'), ('2', '2 is not 0 or 5, so 5 does not work.')], 'Only 0 is both even and 0 or 5.'),
 ],
 'connections': {'real_world': 'Divisibility helps you share fairly. If 36 students need equal teams, the factors of 36 tell you the team sizes that work: 2, 3, 4, 6, 9, 12 or 18. Bakers, planners and game designers use factors to arrange things in equal rows.', 'think': 'Why do you think the number 24 is a popular number of hours, eggs or pencils in a box?'},
 'activities': [
  {'type': 'video', 'provider': 'Math with Mr. J', 'title': 'Multiples vs. Factors', 'url': 'https://www.youtube.com/watch?v=1qPfLkOEuYY', 'desc': 'A 5-minute explanation of the difference between factors and multiples.'},
  {'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up factor, multiple, prime and composite in plain language.'}],
 'challenge': {'title': 'Team builder', 'text': 'Your class has 30 students. List every way to make equal teams with no one left out. Which team sizes work? Which sizes would be best for a game of four rounds?'},
 'grownups': 'Ask your child to test a licence plate or a phone number for divisibility by 2, 3 and 5. Explaining the digit-sum test for 3 out loud is great practice.',
 'big_picture': {'hook': 'Some numbers share out perfectly, and some always leave a bit over.', 'question': 'How can I tell if a number divides evenly without dividing?', 'outcome': 'Use tests for 2, 3 and 5, find all the factors of a number and tell prime from composite.'},
 'builds': 'Divisibility tests and factors',
 'dig_deeper': [{'title': 'The sieve of Eratosthenes', 'text': 'Write the numbers from 2 up. Cross out all the multiples of 2, then of 3, then of 5, and keep going. The numbers left over are the primes. The method is named after Eratosthenes of Cyrene, a Greek mathematician from the 3rd century BCE.'}],
 'video': {'provider': 'youtube', 'id': 'cqnYjR46T58', 'title': 'Divisibility Rules (2, 3, 4, & 5)', 'channel': 'Math with Mr. J', 'minutes': 4, 'notice': 'Watch for how each test uses the last digit or the sum of the digits. Try each rule on a number of your own.'},
 'wow_facts': {'title': 'Wait, really?', 'items': [['7', 'cicada species in North America live 13 or 17 years underground. Both 13 and 17 are prime numbers.'], ['1', 'is the only number that is neither prime nor composite.'], ['2', 'is the only even prime number. Every other even number has 2 as a factor.']]},
 'story': {'kicker': 'A true story', 'title': 'The insects that count in primes', 'label': 'Real insects, real numbers. The pictures are drawn to match what scientists describe.', 'no_hero': True,
  'panels': [
   {'img': f'assets/units/{UID}/story/divisibility-1.svg', 'alt': 'Cream-coloured baby cicadas under the soil, clinging to tree roots', 'title': 'Seventeen years in the dark', 'text': 'Deep under the soil of eastern North America, baby insects called periodical cicadas sip juice from tree roots. They stay in the dark for 13 or 17 years, about 99.5% of their whole lives.'},
   {'img': f'assets/units/{UID}/story/divisibility-2.svg', 'alt': 'Hundreds of cicadas covering tree trunks at sunset', 'title': 'Then, all at once', 'text': 'When the year comes, they climb out together. In some places there have been more than 1.5 million cicadas on a single acre. After they sing and mate, the adults die.'},
   {'img': f'assets/units/{UID}/story/divisibility-3.svg', 'alt': 'Three rows of dots, each repeating at a different rhythm, with highlighted columns where two rhythms match', 'title': 'Why 13 and 17?', 'text': 'Both numbers are prime. Scientists have a hypothesis: a prime cycle hardly ever lines up with the shorter cycles of predators. A 13-year group and a 17-year group would only emerge in the same year once every 13 × 17 = 221 years.'}],
  'wonder': {'title': 'Try it', 'text': 'In the picture, one row jumps every 4 steps, one every 6 and one every 5. Which two rows meet most often? Try it yourself with the factor lab: find the factors of 4 and 6.'},
  'source': 'Wikipedia, Magicicada (numbers and prime-number hypotheses, which are not settled facts)'},
}

if __name__ == '__main__':
    p = ROOT / f'content/units/{UID}.json'
    u = json.loads(p.read_text())
    L['story']['wonder']['text'] = L['story']['wonder']['text']
    ls = [l for l in u['lessons'] if l['slug'] != KEY]
    idx = next(i for i, l in enumerate(ls) if l['slug'] == 'multiply') + 1
    ls.insert(idx, L)
    u['lessons'] = ls
    p.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
    print('lessons', len(ls))
