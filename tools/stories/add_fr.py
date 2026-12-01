#!/usr/bin/env python3
"""Add the add/subtract fractions lesson to content/units/fractions.json (idempotent). Run after make_fr.py."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content_lib import *
import make_fr as F  # noqa  (rebuilds base JSON)
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
P = ROOT / 'content/units/fractions.json'; u = json.loads(P.read_text())
gstep, ex, L = F.gstep, F.ex, F.L
les = L('add-subtract-fractions', 'add-subtract-fractions.svg', 'Add and Subtract Fractions', 'Adding and Subtracting Fractions for Grade 5: Same and Different Denominators',
 'Add and subtract fractions by putting the same size pieces together. The denominator stays, the numerators change.', 'Learn to add and subtract fractions with the same denominator and with related denominators (halves, fourths, eighths). Interactive for Grade 5.',
 'Add and subtract fractions with like denominators and with denominators that are multiples of each other.', 'Same size pieces',
 [{'title': 'You can only add pieces of the same size', 'body': '2 fifths + 1 fifth is 3 fifths. The pieces are the same size, so you just count them. The denominator tells the size and does not change.', 'visual': big_vis('Same denominator', '2/5 + 1/5 = 3/5', 'add the numerators, keep the denominator', '#0f766e')},
  {'title': 'Subtract the same way', 'body': '5/8 − 2/8 = 3/8. Take away 2 pieces from 5 pieces. The pieces are still eighths.'},
  {'title': 'Different denominators: change one so they match', 'body': '1/2 + 1/4 does not work yet, because halves and fourths are different sizes. Write 1/2 as 2/4. Now 2/4 + 1/4 = 3/4.', 'visual': steps_vis('1/2 + 1/4', [('1', '1/2 = 2/4'), ('2', '2/4 + 1/4'), ('3', '= 3/4')], '#c2410c')},
  {'title': 'Check the answer', 'body': 'Is it bigger than 1? Make a mixed number. Can it be simplified? Does it make sense? 1/2 + 1/4 should be a bit less than 1, and 3/4 is.'}],
 [['Like denominators', 'Fractions with the same bottom number.'], ['Common denominator', 'A bottom number that both fractions can use.'], ['Numerator', 'The top number. It counts the pieces.'], ['Simplify', 'Write a fraction with smaller numbers.'], ['Equivalent fractions', 'Fractions that name the same amount.'], ['Sum and difference', 'The answers to adding and subtracting.']],
 [mc('3/8 + 2/8 = ?', ['5/8', '5/16', '6/8'], 0, 'Add the numerators and keep the denominator.', {1: 'The denominators are not added.', 2: 'You multiplied the numerators.'})],
 ex('Add and subtract lab', 'Try same denominators first. Then try different denominators, where you first make the pieces match.', 'fraction-add-lab', 'Add and subtract fractions lab', 'Bars show the pieces. Steps tell you why.'),
 [{'title': '3/4 − 1/8', 'steps': ['Fourths and eighths are different sizes.', '3/4 = 6/8 (multiply top and bottom by 2).', '6/8 − 1/8 = 5/8.']}, {'title': '5/6 + 4/6', 'steps': ['Same denominator: 5 + 4 = 9, so 9/6.', '9/6 is more than 1.', '9/6 = 1 3/6 = 1 1/2.']}],
 {'claim': '“To add fractions, add the tops and add the bottoms: 1/2 + 1/3 = 2/5.”', 'why': 'Adding the bottoms gives 2/5, which is smaller than 1/2. It cannot be right. The denominator names the size of the pieces, so it stays the same when the pieces are the same size.'},
 {'problem': 'You ate 3/8 of a pizza at lunch and 1/4 of the pizza at supper.', 'steps': [gstep('Write 1/4 with a denominator of 8. 1/4 = ?/8', ['2'], '4 × 2 = 8, so 1 × 2.', '2/8.'), gstep('Add 3/8 + 2/8. What is the numerator?', ['5'], '3 + 2.', '5.'), gstep('What fraction of the pizza did you eat?', ['5/8'], 'Keep the denominator.', '5/8.'), gstep('How much pizza is left?', ['3/8'], '8/8 − 5/8.', '3/8.')]},
 [mc('4/9 + 2/9 = ?', ['6/9 = 2/3', '6/18', '8/9'], 0, '4 + 2 = 6, and 6/9 simplifies to 2/3.', {1: 'The denominator stays 9.', 2: 'You multiplied the numerators.'}),
  mc('7/10 − 3/10 = ?', ['4/10 = 2/5', '4/0', '10/10'], 0, '7 − 3 = 4.', {1: 'The denominator stays 10.', 2: 'You added instead of subtracting.'}),
  mc('1/2 + 1/4 = ?', ['3/4', '2/6', '2/4'], 0, '2/4 + 1/4 = 3/4.', {1: 'You added the tops and the bottoms.', 2: 'You forgot to change 1/2 to 2/4.'}),
  mc('5/6 − 1/3 = ?', ['1/2', '4/3', '4/6 is wrong'], 0, '1/3 = 2/6, and 5/6 − 2/6 = 3/6 = 1/2.', {1: 'Change 1/3 to sixths first.', 2: '5/6 − 1/3 is not 4/6. Convert first.'}),
  mc('3/5 + 4/5 = ?', ['1 2/5', '7/10', '7/5 is not allowed'], 0, '7/5 = 1 2/5.', {1: 'The denominator stays 5.', 2: '7/5 is allowed. It equals 1 2/5.'}),
  mc('Think harder: why do you not add the denominators?', ['They name the size of the pieces, which stays the same', 'It is a rule with no reason', 'Because the answer would be too big'], 0, 'Fifths plus fifths are still fifths.', {1: 'The bars show why.', 2: 'The answer would actually be too small.'})],
 {'real_world': 'Recipes and measuring tapes use fraction addition: 3/4 cup of flour plus 1/2 cup is 1 1/4 cups. Builders add fractions of an inch all the time.', 'think': 'You walk 3/4 km to school and 1/2 km to the park. How far in all? Write it as a mixed number.'},
 [],
 {'title': 'Recipe doubler', 'text': 'Find a recipe with fractions of a cup. Add two amounts together, then find how much is left of a 2-cup bag after using them.'}, 'Fractions add like objects: only pieces of the same size. Ask “Why can I not add halves and thirds right away?”')
if not any(l['slug'] == 'add-subtract-fractions' for l in u['lessons']):
    u['lessons'].append(les)
    u['lesson_groups'].append({'title': 'Put fractions together', 'text': 'Add and subtract.', 'lessons': ['add-subtract-fractions']})
    u['goals'].append('I can add and subtract fractions with the same denominator and with related denominators.')
    u['keywords'] += ['adding fractions', 'subtracting fractions']
    u['curriculum_note'] = 'Covers fraction concepts, equivalence, mixed numbers, ordering, and adding and subtracting with like and related denominators.'
    u['helping']['teachers'] += ' The add and subtract lesson is new (the old pages did not cover it).'
P.write_text(json.dumps(u, ensure_ascii=False, indent=1)); print(len(u['lessons']))
