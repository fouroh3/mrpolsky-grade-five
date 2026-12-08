"""Adds 'Order of Operations' to whole-number-operations (Alberta Gr5 Algebra: evaluate numerical expressions with parentheses). Idempotent."""
import json, pathlib, sys, zlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scenes_ops
ROOT = pathlib.Path(__file__).resolve().parents[2]
UID, KEY = 'whole-number-operations', 'order-of-operations'
art = ROOT / f'site/assets/units/{UID}/story'; cards = ROOT / f'site/assets/units/{UID}/cards'
for i in (1, 2, 3): (art / f'operations-{i}.svg').write_text(scenes_ops.S[f'operations-{i}'])
(cards / f'{KEY}.svg').write_text(scenes_ops.S['operations-3'])
def mc(text, right, wrong, explain):
    choices = [right] + [w[0] for w in wrong]; fb = [''] + [w[1] for w in wrong]
    k = zlib.crc32(text.encode()) % len(choices); choices.insert(k, choices.pop(0)); fb.insert(k, fb.pop(0))
    return {'q': text, 'choices': choices, 'answer': k, 'explain': explain, 'feedback': fb}
L = {
 'slug': KEY, 'path': f'math/{UID}/{KEY}.html', 'card': f'assets/units/{UID}/cards/{KEY}.svg',
 'title': 'Order of Operations',
 'seo_title': 'Order of Operations with Brackets: BEDMAS for Grade 5',
 'intro': 'When a number sentence has more than one operation, there is one agreed order to follow. Learn it and everyone gets the same answer.',
 'description': 'Grade 5 math lesson on order of operations with brackets (BEDMAS). Learn to do brackets first, then multiply and divide, then add and subtract, with an interactive lab.',
 'teaches': 'Evaluate numerical expressions with several operations and brackets using the order of operations.',
 'learn_heading': 'Which part goes first?',
 'learn': [
  {'title': 'One sentence, two answers', 'body': 'What is 3 + 4 × 2? If you add first you get 14. If you multiply first you get 11. Both seem reasonable, so mathematicians agreed on one order. That agreement is called the order of operations. With it, everyone gets 11.',
   'say': 'What is three plus four times two? Mathematicians agreed on one order, called the order of operations.'},
  {'title': 'Brackets first', 'body': 'Do whatever is inside brackets before anything else. In (3 + 4) × 2, work out 3 + 4 = 7 first. Then 7 × 2 = 14. Brackets let you change the order on purpose. In some countries they are called parentheses.'},
  {'title': 'Then multiply and divide', 'body': 'After brackets, do multiplication and division, moving from left to right. Think of × and ÷ as a team: they have the same rank, so the one on the left goes first. In 20 − 6 ÷ 2, divide first: 6 ÷ 2 = 3, then 20 − 3 = 17.'},
  {'title': 'Then add and subtract', 'body': 'Last, do addition and subtraction, also from left to right. + and − have the same rank. In 10 − 4 + 3, go left to right: 10 − 4 = 6, then 6 + 3 = 9. If you added first you would get 3, which is wrong.'},
  {'title': 'BEDMAS helps you remember', 'body': 'In Canada many classes use BEDMAS: Brackets, Exponents, Division and Multiplication, Addition and Subtraction. Grade 5 has no exponents yet, so you only need B, then D and M together, then A and S together. Careful: D and M are partners, and so are A and S. Do not think “multiply, then divide” or “add, then subtract”.'},
 ],
 'vocab': [['Operation', 'A math action: add, subtract, multiply or divide.'], ['Expression', 'A number sentence with numbers and operations, like 3 + 4 × 2.'], ['Brackets', 'Curved marks ( ) that tell you to work out the inside first. Also called parentheses.'],
           ['Order of operations', 'The agreed order for doing operations: brackets, then × ÷, then + −.'], ['Evaluate', 'To work out the value of an expression.']],
 'quick_check': [
  mc('What is 5 + 3 × 2?', '11', [('16', 'You added first. Multiply 3 × 2 before adding.'), ('13', 'Check: 3 × 2 = 6, then 5 + 6.')], '3 × 2 = 6, then 5 + 6 = 11.'),
  mc('What is (5 + 3) × 2?', '16', [('11', 'Brackets first: 5 + 3 = 8, then 8 × 2.'), ('13', 'The brackets are around 5 + 3.')], '5 + 3 = 8, then 8 × 2 = 16.'),
  mc('What is 20 − 8 + 2?', '14', [('10', 'Go left to right. 20 − 8 = 12, then 12 + 2.'), ('12', 'You forgot to add the 2 at the end.')], '20 − 8 = 12, then 12 + 2 = 14.'),
 ],
 'explore': {'heading': 'Order lab', 'text': 'Tap the operation you should do first and watch the lab rewrite the sentence. Then add brackets to make a sentence true, and compare two calculators.', 'type': 'interactive', 'name': 'order-lab', 'title': 'Order lab', 'height': 600, 'description': 'Solve step by step, place brackets, and see why a simple calculator can be wrong.'},
 'examples': [
  {'title': '8 + 6 ÷ 2 × 3', 'steps': ['No brackets. Do × and ÷ left to right: 6 ÷ 2 = 3.', 'Now 3 × 3 = 9, so the sentence is 8 + 9.', '8 + 9 = 17.']},
  {'title': '(12 − 4) × 3 + 5', 'steps': ['Brackets first: 12 − 4 = 8.', 'Then multiply: 8 × 3 = 24.', 'Then add: 24 + 5 = 29.']},
 ],
 'misconception': {'claim': '“Always do addition before subtraction.”', 'why': 'Not true. + and − have the same rank, so go left to right. In 9 − 3 + 2, do 9 − 3 = 6 first, then 6 + 2 = 8. If you add first (3 + 2 = 5) you get 9 − 5 = 4, which is wrong.'},
 'guided': {'problem': 'Evaluate 4 + (9 − 3) × 2.', 'steps': [
  {'q': 'What do you do first?', 'answers': ['9 - 3', '9−3', 'brackets', 'bracket', 'the brackets'], 'hint': 'Look for the brackets.', 'explain': 'Brackets first: 9 − 3.'},
  {'q': 'What is 9 − 3?', 'answers': ['6'], 'hint': '9 take away 3.', 'explain': '9 − 3 = 6. The sentence is now 4 + 6 × 2.'},
  {'q': 'What is 6 × 2?', 'answers': ['12'], 'hint': 'Multiply before adding.', 'explain': '6 × 2 = 12. Now 4 + 12.'},
  {'q': 'What is 4 + 12?', 'answers': ['16'], 'hint': 'Last step: add.', 'explain': '4 + 12 = 16.'}]},
 'practice': [
  mc('What is 7 + 2 × 5?', '17', [('45', 'You added first. Multiply 2 × 5 first.'), ('19', 'Check 2 × 5 = 10, then 7 + 10.')], '2 × 5 = 10, then 7 + 10 = 17.'),
  mc('What is 30 ÷ 5 − 2?', '4', [('3', 'Divide first: 30 ÷ 5 = 6, then 6 − 2.'), ('8', 'You subtracted before dividing. Divide first.')], '30 ÷ 5 = 6, then 6 − 2 = 4.'),
  mc('What is 6 × (4 + 3)?', '42', [('27', 'Brackets first: 4 + 3 = 7, then 6 × 7.'), ('28', 'The brackets hold 4 + 3, which is 7.')], '4 + 3 = 7, then 6 × 7 = 42.'),
  mc('What is 24 ÷ 4 × 3?', '18', [('2', 'Go left to right: 24 ÷ 4 = 6, then 6 × 3.'), ('72', 'You multiplied first. ÷ and × go left to right.')], '24 ÷ 4 = 6, then 6 × 3 = 18.'),
  mc('Where do the brackets go to make 2 + 3 × 4 = 20?', '(2 + 3) × 4', [('2 + (3 × 4)', 'That is 14, the same as without brackets.'), ('2 + 3 × (4)', 'Brackets around one number change nothing.')], '(2 + 3) × 4 = 5 × 4 = 20.'),
  mc('What is 15 − (6 + 4) ÷ 2?', '10', [('2', 'Brackets, then divide before subtracting.'), ('7', 'After the brackets, divide 10 ÷ 2 = 5 before subtracting.')], '6 + 4 = 10, 10 ÷ 2 = 5, 15 − 5 = 10.'),
 ],
 'connections': {'real_world': 'Every spreadsheet, video game and calculator app follows these same rules. When you work out 3 packs of 6 cookies plus 4 extra, you write 3 × 6 + 4, and the order of operations tells the computer to multiply first.', 'think': 'Write a number sentence for “2 pizzas with 8 slices each, plus 3 loose slices.” What order do you need?'},
 'activities': [
  {'type': 'video', 'provider': 'Math with Mr. J', 'title': 'Order of Operations: A Step-By-Step Guide', 'url': 'https://www.youtube.com/watch?v=x41BCrYh8Kc', 'desc': 'A step-by-step 8-minute walk-through with more examples. The video uses PEMDAS, which is BEDMAS with parentheses.'},
  {'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up expression, evaluate and other math words.'}],
 'challenge': {'title': 'Four fours', 'text': 'Use exactly four 4s, any of + − × ÷ and brackets, to make every number from 1 to 10. For example (4 + 4) ÷ (4 + 4) = 1. How many can you find?'},
 'grownups': 'Ask your child to explain why 3 + 4 × 2 is 11 and not 14. Try putting brackets in different places and see how the answer changes.',
 'big_picture': {'hook': 'The same numbers can give different answers, unless everyone follows the same order.', 'question': 'What order should I follow when a sentence has more than one operation?', 'outcome': 'Evaluate expressions with brackets, multiplication, division, addition and subtraction.'},
 'builds': 'Order of operations',
 'dig_deeper': [{'title': 'Why does multiplication come first?', 'text': 'Multiplication is repeated addition. 3 + 4 × 2 means 3 plus two groups of 4. Writers of algebra in the 1600s settled on multiplication before addition because it fits how we split numbers into groups.'}],
 'video': {'provider': 'youtube', 'id': 'OdFXImly2-I', 'title': 'Order of Operations | PEMDAS | 5th Grade Math (Part 1)', 'channel': 'Math with Mr. J', 'minutes': 7, 'notice': 'This video says PEMDAS. In Canada we often say BEDMAS: Brackets are the same as Parentheses. Watch how each step shrinks the sentence.'},
 'wow_facts': {'title': 'Wait, really?', 'items': [['BEDMAS', 'is common in Canada and New Zealand. The United States and France often use PEMDAS, and the United Kingdom uses BODMAS.'], ['Germany', 'teaches the idea as “dot before line”: × and ÷ (dot signs) before + and − (line signs).'], ['1920s', 'Even then, a math historian wrote that people still did not all agree about multiplication and division order.']]},
 'story': {'kicker': 'A true story', 'title': 'The calculator that said 9', 'label': 'A real math puzzle that people argued about for centuries.', 'no_hero': True,
  'panels': [
   {'img': f'assets/units/{UID}/story/operations-1.svg', 'alt': 'A scribe at a wooden desk writing on a scroll by lantern light', 'title': 'Before there was a rule', 'text': 'For a long time, writers of mathematics did not all follow the same order. Multiplication before addition became part of algebra writing in the 1600s. Even in the 1920s, a math historian noted that people still disagreed about whether multiplication should come before division.'},
   {'img': f'assets/units/{UID}/story/operations-2.svg', 'alt': 'Groups of coloured blocks inside purple curved brackets next to other groups', 'title': 'Brackets change the plan', 'text': 'Brackets gave writers a way to say “do this part first” on purpose. The names BEDMAS and PEMDAS were formalized only in the late 19th or early 20th century. Canada mostly says BEDMAS.'},
   {'img': f'assets/units/{UID}/story/operations-3.svg', 'alt': 'Two calculators side by side, one with a pink screen and one with a green screen', 'title': 'Two calculators, two answers', 'text': 'Type 1 + 2 × 3 into a simple calculator that works in button-press order and you get 9. A scientific calculator that follows the order of operations gives 7. The rules exist so that the same sentence always means the same thing.'}],
  'wonder': {'title': 'Try it', 'text': 'Pick any sentence with + and × in it. Work it out two ways, adding first and multiplying first. Then use the Order lab to see which one matches the rule.'},
  'source': 'Wikipedia, Order of operations (history, mnemonics, calculators)'},
}
if __name__ == '__main__':
    p = ROOT / f'content/units/{UID}.json'; u = json.loads(p.read_text())
    ls = [l for l in u['lessons'] if l['slug'] != KEY]
    i = next(i for i, l in enumerate(ls) if l['slug'] == 'divisibility-and-factors') + 1
    ls.insert(i, L); u['lessons'] = ls
    p.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n'); print('lessons', len(ls))
