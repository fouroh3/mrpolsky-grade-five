"""Creates the unit 'Patterns and Algebra' (Alberta Gr5 Algebra + Patterns outcomes) with two lessons. Idempotent."""
import json, pathlib, sys, zlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scenes_alg
ROOT = pathlib.Path(__file__).resolve().parents[2]
UID = 'patterns-and-algebra'
A = ROOT / f'site/assets/units/{UID}'
(A / 'story').mkdir(parents=True, exist_ok=True); (A / 'cards').mkdir(exist_ok=True)
for k, v in scenes_alg.S.items(): (A / 'story' / f'{k}.svg').write_text(v)
(A / 'cards' / 'variables-expressions-equations.svg').write_text(scenes_alg.S['algebra-3'])
(A / 'cards' / 'patterns-and-sequences.svg').write_text(scenes_alg.S['pattern-2'])
# hero
tiles = ''.join(f'<rect x="{900 + c * 34}" y="{330 - j * 34}" width="30" height="30" rx="5" fill="{"#f59e0b" if c == 0 else "#14b8a6"}" fill-opacity=".92"/>' for c in range(6) for j in range(2 * c + 1 if c else 3))
scale = ('<g transform="translate(1250 70)"><rect x="-4" y="40" width="8" height="270" fill="#d4a017"/><rect x="-60" y="300" width="120" height="14" rx="7" fill="#b8860b"/><rect x="-150" y="36" width="300" height="10" rx="5" fill="#f4c542"/>'
         '<path d="M-134 46l-34 100h68z M134 46l-34 100h68z" fill="none" stroke="#f4c542" stroke-width="3"/><path d="M-176 146h86a43 15 0 0 1-86 0z M90 146h86a43 15 0 0 1-86 0z" fill="#f4c542"/>'
         '<rect x="-150" y="96" width="44" height="44" rx="6" fill="#8b5cf6"/><rect x="108" y="116" width="26" height="24" rx="4" fill="#ef4444"/><rect x="138" y="116" width="26" height="24" rx="4" fill="#ef4444"/></g>')
(A / 'hero.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 520" preserveAspectRatio="xMaxYMid slice"><defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#1c1233"/><stop offset="1" stop-color="#2b1b4d"/></linearGradient><linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="#1c1233"/><stop offset=".6" stop-color="#1c1233" stop-opacity="0"/></linearGradient></defs><rect width="1600" height="520" fill="url(#bg)"/>' + tiles + scale + '<rect width="1600" height="520" fill="url(#fd)"/></svg>')
def mc(text, right, wrong, explain):
    choices = [right] + [w[0] for w in wrong]; fb = [''] + [w[1] for w in wrong]
    k = zlib.crc32(text.encode()) % len(choices); choices.insert(k, choices.pop(0)); fb.insert(k, fb.pop(0))
    return {'q': text, 'choices': choices, 'answer': k, 'explain': explain, 'feedback': fb}
S = lambda n: f'assets/units/{UID}/story/{n}.svg'
L1 = {
 'slug': 'variables-expressions-equations', 'path': f'math/{UID}/variables-expressions-equations.html', 'card': f'assets/units/{UID}/cards/variables-expressions-equations.svg',
 'title': 'Variables, Expressions and Equations',
 'seo_title': 'Variables, Expressions and Equations: Grade 5 Algebra',
 'intro': 'Use a letter to stand for a mystery number, write number stories as expressions, and keep a balance true to solve equations.',
 'description': 'Grade 5 algebra lesson on variables, algebraic expressions and equations. Evaluate by substituting and solve one- and two-step equations with inverse operations, using a balance-scale lab.',
 'teaches': 'Write and evaluate expressions with a variable, and solve one- and two-step equations using inverse operations.',
 'learn_heading': 'What can a letter stand for?',
 'learn': [
  {'title': 'A letter can hold a number', 'body': 'A variable is a letter that stands for a number that can change or that we do not know yet. In “n + 4”, the n could be 1, 10 or 100. A variable works like a mystery box: the number is inside, and we can still write about it.',
   'say': 'A variable is a letter that stands for a number. It works like a mystery box.'},
  {'title': 'Expressions say what happens to n', 'body': 'An expression is a math phrase with numbers, operations and sometimes a variable. “3 × n + 2” says: take n three times, then add 2. The number in front of the variable, the 3, is the coefficient. The 2 on its own is the constant. Each part separated by + or − is a term.'},
  {'title': 'Evaluate by substituting', 'body': 'To evaluate an expression, put a number in place of the variable, then use the order of operations. If n = 5, then 3 × n + 2 becomes 3 × 5 + 2. Multiply first: 15. Then add: 17.'},
  {'title': 'An equation is a balance', 'body': 'An equation has an equals sign. It says two sides have the same value, like a balanced scale. In n + 4 = 10, the scale is level when n is 6. To solve an equation means to find the number that keeps it true.'},
  {'title': 'Undo it with inverse operations', 'body': 'Addition and subtraction undo each other. So do multiplication and division. To solve n + 4 = 10, subtract 4 from both sides: n = 6. Whatever you do to one side, do to the other so the scale stays level. With two steps, such as 3 × n + 2 = 17, undo the + 2 first, then undo the × 3: 17 − 2 = 15, and 15 ÷ 3 = 5, so n = 5.'},
  {'title': 'Always check your answer', 'body': 'Put your answer back into the equation. If 3 × 5 + 2 = 17 is true, then n = 5 is right. If both sides do not match, go back and look for the slip.'},
 ],
 'vocab': [['Variable', 'A letter that stands for a number that can change or is not known yet.'], ['Expression', 'A math phrase with numbers, operations and maybe a variable, like 3 × n + 2. It has no equals sign.'], ['Equation', 'A math sentence with an equals sign that says two sides are the same.'],
           ['Coefficient', 'The number multiplied by a variable. In 3 × n, the coefficient is 3.'], ['Constant', 'A number on its own that never changes, like the 2 in 3 × n + 2.'], ['Term', 'A part of an expression separated by + or −.'],
           ['Evaluate', 'To put a number in for the variable and work out the value.'], ['Inverse operation', 'An operation that undoes another: + and −, × and ÷.'], ['Solution', 'The number that makes an equation true.']],
 'quick_check': [
  mc('What is 4 × n + 3 when n = 5?', '23', [('35', 'You added first. Multiply 4 × 5 = 20, then add 3.'), ('12', 'That is 4 + 5 + 3. The expression has 4 × n.')], '4 × 5 = 20, then 20 + 3 = 23.'),
  mc('Solve: n + 9 = 15.', 'n = 6', [('n = 24', 'You added. Use the inverse: subtract 9 from both sides.'), ('n = 9', 'Check: 9 + 9 = 18, not 15.')], '15 − 9 = 6. Check: 6 + 9 = 15.'),
  mc('Solve: 3 × n + 2 = 17.', 'n = 5', [('n = 6', 'Undo the + 2 first. 17 − 2 = 15, then 15 ÷ 3.'), ('n = 19', 'That adds. Use inverse operations: subtract 2, then divide by 3.')], '17 − 2 = 15, 15 ÷ 3 = 5. Check: 3 × 5 + 2 = 17.'),
 ],
 'explore': {'heading': 'Equation lab', 'text': 'Balance the scale step by step, evaluate expressions by swapping in a number, and match stories with expressions.', 'type': 'interactive', 'name': 'equation-lab', 'title': 'Equation lab', 'height': 600, 'description': 'Solve equations on a balance, evaluate expressions and write expressions from stories.'},
 'examples': [
  {'title': 'Evaluate 2 × n + 7 when n = 4', 'steps': ['Replace n with 4: 2 × 4 + 7.', 'Multiply first: 2 × 4 = 8.', 'Then add: 8 + 7 = 15.']},
  {'title': 'Solve 4 × n − 3 = 21', 'steps': ['Undo the − 3 by adding 3 to both sides: 21 + 3 = 24.', 'Now 4 × n = 24. Undo × 4 by dividing both sides by 4: n = 6.', 'Check: 4 × 6 − 3 = 24 − 3 = 21. It balances.']},
 ],
 'misconception': {'claim': '“The letter always stands for the same number.”', 'why': 'Not always. In an expression like n + 4, n can be any number, and the value changes with n. In an equation like n + 4 = 10, n has to be one number, 6, to keep the sides equal.'},
 'guided': {'problem': 'Solve 2 × n + 5 = 19.', 'steps': [
  {'q': 'Which part do you undo first?', 'answers': ['+ 5', '+5', 'the 5', '5', 'add 5', 'the + 5', 'plus 5', 'subtract 5'], 'hint': 'Undo the last operation that was done to n.', 'explain': 'Undo + 5 first by subtracting 5 from both sides.'},
  {'q': 'What is 19 − 5?', 'answers': ['14'], 'hint': '19 take away 5.', 'explain': '19 − 5 = 14. Now 2 × n = 14.'},
  {'q': 'What is 14 ÷ 2?', 'answers': ['7'], 'hint': 'Undo × 2 by dividing.', 'explain': '14 ÷ 2 = 7, so n = 7.'},
  {'q': 'Check: what is 2 × 7 + 5?', 'answers': ['19'], 'hint': 'Multiply first, then add.', 'explain': '2 × 7 + 5 = 14 + 5 = 19. It matches, so n = 7 is correct.'}]},
 'practice': [
  mc('What is n × 6 − 4 when n = 3?', '14', [('2', 'You subtracted 4 from 6 first. Multiply 3 × 6 = 18, then subtract 4.'), ('22', 'Subtract 4, do not add it.')], '3 × 6 = 18, then 18 − 4 = 14.'),
  mc('Which expression means “7 more than n”?', 'n + 7', [('7 × n', 'That is 7 times n.'), ('n − 7', 'That is 7 less than n.')], '“More than” means add: n + 7.'),
  mc('Solve: n − 8 = 12.', 'n = 20', [('n = 4', 'You subtracted. Undo a subtraction by adding 8 to both sides.'), ('n = 96', 'That multiplies. Use the inverse: add.')], '12 + 8 = 20. Check: 20 − 8 = 12.'),
  mc('Solve: n ÷ 4 = 9.', 'n = 36', [('n = 5', 'You subtracted. Undo ÷ 4 by multiplying by 4.'), ('n = 2', 'You divided 9 by 4. Multiply instead.')], '9 × 4 = 36. Check: 36 ÷ 4 = 9.'),
  mc('Solve: 5 × n + 3 = 28.', 'n = 5', [('n = 31', 'Work backwards: subtract 3, then divide by 5.'), ('n = 6.2', 'Subtract 3 first: 28 − 3 = 25, then 25 ÷ 5.')], '28 − 3 = 25, 25 ÷ 5 = 5. Check: 5 × 5 + 3 = 28.'),
  mc('In the expression 6 × n + 9, which number is the coefficient?', '6', [('9', '9 is the constant, a number on its own.'), ('n', 'n is the variable.')], 'The coefficient is the number multiplied by the variable: 6.'),
 ],
 'connections': {'real_world': 'Games, phones and spreadsheets all use variables. A game might say “score = 10 × coins + 5”. The computer swaps in your number of coins each time and evaluates the expression. Equations help when you know the total and need to find the missing amount, like how many tickets you can buy with $34 if each costs $6 and parking is $4.', 'think': 'Make up a story that matches 5 × n + 3 = 28. What does n stand for?'},
 'activities': [
  {'type': 'video', 'provider': 'Math Antics', 'title': 'Algebra Basics: Solving Basic Equations, Part 1', 'url': 'https://www.youtube.com/watch?v=l3XzepN03KQ', 'desc': 'An 11-minute walk-through of balancing and inverse operations.'},
  {'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up variable, expression, equation and other math words.'}],
 'challenge': {'title': 'Mystery number riddles', 'text': 'Write three riddles for a partner, such as “I think of a number, multiply by 3, add 4, and get 22.” Turn each into an equation and solve it. Swap and check each other’s work.'},
 'grownups': 'Draw a balance on paper and put a mystery box on one side. Ask your child what they can do to both sides to find the box. This is the same idea as solving n + 4 = 10.',
 'big_picture': {'hook': 'Algebra is a way to talk about numbers you do not know yet.', 'question': 'How can a letter help me write a rule and find a missing number?', 'outcome': 'Evaluate expressions and solve one- and two-step equations, then check your answer.'},
 'builds': 'Variables and equations',
 'dig_deeper': [{'title': 'Why do we use n?', 'text': 'Any letter works. People often use n for “number”, but x, a or even a smiley would do. What matters is that the same letter stands for the same number in one problem.'}],
 'video': {'provider': 'youtube', 'id': 'NybHckSEQBI', 'title': 'Algebra Basics: What Is Algebra? - Math Antics', 'channel': 'mathantics', 'minutes': 12, 'notice': 'This video uses x as the variable. We often use n. Watch for the idea that a letter can stand for a number we do not know yet.'},
 'wow_facts': {'title': 'Wait, really?', 'items': [['Algorithm', 'comes from the name of al-Khwarizmi, written in Latin as “Algoritmi”.'], ['1557', 'is when Robert Recorde printed the equals sign in a book. He chose two parallel lines because “no 2 things can be more equal”.'], ['1591', 'is when François Viète published a book using letters for known and unknown amounts: vowels for unknowns and consonants for knowns.']]},
 'story': {'kicker': 'A true story', 'title': 'The man whose name gave us “algorithm”', 'label': 'How algebra got its name, its equals sign and its letters.', 'no_hero': True,
  'panels': [
   {'img': S('algebra-1'), 'alt': 'A scholar in a blue robe standing beside a brass balance scale with a purple box on one side and weights on the other', 'title': 'Completion and balancing', 'text': 'Around the year 820, a scholar named al-Khwarizmi worked at the House of Wisdom in Baghdad. He wrote a book called The Compendious Book on Calculation by Completion and Balancing. Its short title, Al-Jabr, is where the word “algebra” comes from. The word “algorithm” comes from his name.'},
   {'img': S('algebra-2'), 'alt': 'An open book on a desk with two golden parallel bars above it', 'title': 'Two lines that are equal', 'text': 'For a long time, people wrote out “is equal to” in words. In 1557, Welsh mathematician Robert Recorde printed the equals sign in a book called The Whetstone of Witte. He drew two parallel lines because, he said, no 2 things can be more equal.'},
   {'img': S('algebra-3'), 'alt': 'A balance scale with two mystery boxes on one side and three red weights on the other, and two more mystery boxes on the floor', 'title': 'Letters for mystery numbers', 'text': 'In 1591, François Viète published a book that used letters for amounts, with vowels for unknowns and consonants for knowns. Others had used letters before him, but his book spread the idea. Today a letter like n is a mystery box that can hold any number.'}],
  'wonder': {'title': 'Try it', 'text': 'Draw a balance and put a mystery box on one side with 3 small weights, and 10 small weights on the other. How many weights is the box worth? Write the equation.'},
  'source': 'Wikipedia: Equals sign; Muhammad ibn Musa al-Khwarizmi; François Viète'},
}
L2 = {
 'slug': 'patterns-and-sequences', 'path': f'math/{UID}/patterns-and-sequences.html', 'card': f'assets/units/{UID}/cards/patterns-and-sequences.svg',
 'title': 'Patterns and Sequences',
 'seo_title': 'Arithmetic Sequences and Patterns: Grade 5 Math',
 'intro': 'Patterns that grow by the same amount each step follow a rule. Find the rule, fill in a table, graph it, and predict any term.',
 'description': 'Grade 5 math lesson on arithmetic sequences: position and term, table of values, rules with variables, missing terms and straight-line graphs, with an interactive pattern lab.',
 'teaches': 'Describe arithmetic sequences with a table, a rule and a graph, and find missing terms.',
 'learn_heading': 'How does the pattern grow?',
 'learn': [
  {'title': 'A sequence is a pattern in order', 'body': 'A sequence is a list of numbers that follows a pattern. Each number is a term. In 5, 7, 9, 11, the first term is 5 and the fourth term is 11. Where a term sits in the list is its position.',
   'say': 'A sequence is a list of numbers that follows a pattern. Each number is a term.'},
  {'title': 'Arithmetic sequences add the same amount', 'body': 'In an arithmetic sequence, each term is the one before it plus the same number. 5, 7, 9, 11 adds 2 every time. We call that number the common difference. 10, 20, 30, 40 adds 10. A sequence that goes 2, 4, 8, 16 is not arithmetic, because the jumps get bigger.'},
  {'title': 'Use a table of values', 'body': 'A table pairs each position with its term. Position 1 has term 5, position 2 has term 7, and so on. Tables make the pattern easy to see: look down the term row and ask how much it goes up each time.'},
  {'title': 'Write the rule', 'body': 'A rule tells you the term for any position n. For 5, 7, 9, 11 the rule is 2 × n + 3. Check: n = 1 gives 2 + 3 = 5. n = 4 gives 8 + 3 = 11. The number multiplied by n is the common difference, 2. The constant, 3, makes the first term right.'},
  {'title': 'Predict far away', 'body': 'You do not have to list every term. To find the 20th term of 2 × n + 3, evaluate: 2 × 20 + 3 = 43. To find a missing term in a table, use the rule or add the common difference to the term before it.'},
  {'title': 'Graph it: a straight line', 'body': 'Plot each position along the bottom and each term up the side. In an arithmetic sequence, the points line up in a straight line, because they rise by the same amount each step. If one point is missing, the line shows where it belongs.'},
 ],
 'vocab': [['Sequence', 'A list of numbers that follows a pattern.'], ['Term', 'One number in a sequence.'], ['Position', 'Where a term sits in the sequence: 1st, 2nd, 3rd and so on.'], ['Arithmetic sequence', 'A sequence where the same number is added each step.'],
           ['Common difference', 'The number added each step in an arithmetic sequence.'], ['Rule', 'A statement, often with a variable, that gives any term from its position.'], ['Table of values', 'A table that pairs each position with its term.']],
 'quick_check': [
  mc('What is the common difference in 4, 9, 14, 19?', '5', [('4', 'The jump from one term to the next is 5, not the first term.'), ('19', 'That is the last term. Subtract neighbours: 9 − 4.')], '9 − 4 = 5, 14 − 9 = 5, 19 − 14 = 5.'),
  mc('The rule is 3 × n + 1. What is the 6th term?', '19', [('18', 'You left out the + 1. 3 × 6 + 1.'), ('10', 'That is 3 + 6 + 1. Multiply n by 3 first.')], '3 × 6 = 18, then 18 + 1 = 19.'),
  mc('Which is NOT an arithmetic sequence?', '2, 4, 8, 16', [('3, 6, 9, 12', 'This adds 3 every time, so it is arithmetic.'), ('20, 15, 10, 5', 'This subtracts 5 every time. It is arithmetic too.')], 'The jumps in 2, 4, 8, 16 are 2, 4, 8. They are not the same.'),
 ],
 'explore': {'heading': 'Pattern lab', 'text': 'Predict the next growing figure, match tables to rules, and find the missing point on a graph.', 'type': 'interactive', 'name': 'pattern-lab', 'title': 'Pattern lab', 'height': 600, 'description': 'Growing square patterns, rules, tables and straight-line graphs.'},
 'examples': [
  {'title': 'Find the 10th term of 6, 9, 12, 15', 'steps': ['The common difference is 3, so the rule is 3 × n + 3.', 'Check n = 1: 3 + 3 = 6. Correct.', 'For n = 10: 3 × 10 + 3 = 33.']},
  {'title': 'Fill the missing term: 8, 13, ?, 23', 'steps': ['The difference is 13 − 8 = 5.', 'Add 5 to 13: 18.', 'Check: 18 + 5 = 23. It matches.']},
 ],
 'misconception': {'claim': '“Position 6 means the term is 6 times the first term.”', 'why': 'Not quite. In an arithmetic sequence, you add the common difference again and again. For 3, 5, 7, … the 6th term is 13, not 18. Use the rule 2 × n + 1: 2 × 6 + 1 = 13.'},
 'guided': {'problem': 'Find the rule for 7, 10, 13, 16, then the 9th term.', 'steps': [
  {'q': 'What is the common difference?', 'answers': ['3'], 'hint': 'Subtract neighbours: 10 − 7.', 'explain': '10 − 7 = 3, so each term adds 3.'},
  {'q': 'The rule is 3 × n + ?. What is the constant?', 'answers': ['4'], 'hint': 'When n = 1, 3 × 1 = 3. How much more do you need to make 7?', 'explain': '3 + 4 = 7, so the rule is 3 × n + 4.'},
  {'q': 'What is the 9th term, 3 × 9 + 4?', 'answers': ['31'], 'hint': 'Multiply first: 3 × 9 = 27.', 'explain': '27 + 4 = 31.'}]},
 'practice': [
  mc('What is the next term: 12, 19, 26, 33, …?', '40', [('39', 'The difference is 7, not 6.'), ('45', 'Add 7 once to 33.')], '33 + 7 = 40.'),
  mc('A pattern uses the rule 4 × n + 2. What is the 8th term?', '34', [('40', 'You added 8, not 2 after multiplying.'), ('22', 'Evaluate 4 × 8 first: 32.')], '4 × 8 = 32, 32 + 2 = 34.'),
  mc('Which rule matches the table: n = 1, 2, 3 gives 5, 8, 11?', '3 × n + 2', [('2 × n + 3', 'Test n = 1: 2 + 3 = 5, but n = 2 gives 7, not 8.'), ('n + 4', 'Test n = 2: 6, but the table says 8.')], 'The difference is 3, so use 3 × n. For n = 1 you need 5, so add 2.'),
  mc('Fill in the missing term: 6, 11, ?, 21, 26.', '16', [('15', 'The difference is 5, so 11 + 5 = 16.'), ('17', '11 + 6 is too big. The difference is 5.')], '11 + 5 = 16, and 16 + 5 = 21.'),
  mc('Points on a graph for an arithmetic sequence are…', 'in a straight line', [('in a curve that bends up', 'Same-size jumps make a straight line.'), ('scattered with no pattern', 'There is a pattern: the rule.')], 'The same rise each step makes the points line up.'),
  mc('Which sequence has common difference 4?', '3, 7, 11, 15', [('3, 6, 9, 12', 'That one has difference 3.'), ('4, 8, 16, 32', 'The jumps get bigger, so it is not arithmetic.')], '7 − 3 = 4, 11 − 7 = 4, 15 − 11 = 4.'),
 ],
 'connections': {'real_world': 'Arithmetic sequences show up everywhere: a bus that comes every 15 minutes, a savings jar where you add $5 each week, the seats in a theatre when each row has 2 more seats than the one in front. A rule lets you predict the 30th week or the 12th row without counting.', 'think': 'You save $3 each week, starting with $10. Write a rule with n for the week and find your savings in week 12.'},
 'activities': [
  {'type': 'video', 'provider': 'Math with Mr. J', 'title': 'Input and Output Tables (Function Tables)', 'url': 'https://www.youtube.com/watch?v=z2IBSAuImyk', 'desc': 'A short video about finding the rule that turns inputs into outputs.'},
  {'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up sequence, term and other math words.'}],
 'challenge': {'title': 'Design a growing pattern', 'text': 'Draw the first three figures of your own growing square pattern. Make a table, write the rule, and predict the 15th figure. Trade with a partner and check each other.'},
 'grownups': 'Build a growing pattern with coins or blocks. Ask: how many will the next one need? What about the 10th? The jump from “next” to “any” is the heart of algebra.',
 'big_picture': {'hook': 'If you know the rule, you can see far into a pattern without counting.', 'question': 'How can a rule and a table help me predict any term?', 'outcome': 'Find common differences, rules and missing terms in arithmetic sequences, and read them on a graph.'},
 'builds': 'Arithmetic sequences',
 'dig_deeper': [{'title': 'Not every pattern is arithmetic', 'text': 'Triangular numbers (1, 3, 6, 10, 15) grow by 2, then 3, then 4, then 5. The jump gets bigger each time, so they are not arithmetic. They are still a pattern with a rule.'}],
 'video': {'provider': 'youtube', 'id': 'z2IBSAuImyk', 'title': 'Input and Output Tables (Function Tables) | Math with Mr. J', 'channel': 'Math with Mr. J', 'minutes': 5, 'notice': 'The video calls the rule “what the machine does”. Watch how each input becomes an output.'},
 'wow_facts': {'title': 'Wait, really?', 'items': [['5050', 'is the answer a famous legend says young Carl Friedrich Gauss found fast for 1 + 2 + … + 100, by pairing 1 with 100, 2 with 99 and so on. Historians treat the story as unproven.'], ['c. 1550 BC', 'is the date of the Rhind Mathematical Papyrus, written by a scribe named Ahmes. One problem divides 100 loaves among five men in an arithmetic progression.'], ['Pythagoreans', 'studied triangular numbers, and some historians think they knew the formula as early as the 5th century BC.']]},
 'story': {'kicker': 'A true story', 'title': 'Loaves, pebbles and a famous legend', 'label': 'People have been finding rules in number patterns for thousands of years.', 'no_hero': True,
  'panels': [
   {'img': S('pattern-1'), 'alt': 'A chalkboard with blue and gold squares forming a block', 'title': 'The legend of 5050', 'text': 'A famous story says a teacher asked young Carl Friedrich Gauss and his class to add 1 to 100. Gauss gave 5050 almost at once. The idea: pair 1 with 100, 2 with 99, and so on. That makes 50 pairs that each add to 101. No one is sure the story really happened, but the trick is real.'},
   {'img': S('pattern-2'), 'alt': 'Five people in a row carrying growing stacks of loaves, with a papyrus scroll above', 'title': 'Loaves on a papyrus', 'text': 'About 3,500 years ago, an Egyptian scribe named Ahmes copied the Rhind Mathematical Papyrus. One of its problems asks how to share 100 loaves among five men so that each gets the same amount more than the one before. That is an arithmetic sequence.'},
   {'img': S('pattern-3'), 'alt': 'Triangles of pebbles with one, three, six and ten pebbles', 'title': 'Pebbles that grow', 'text': 'Pebble triangles hold 1, 3, 6, 10 pebbles. Each new row adds one more than the row before. The jumps are 2, 3, 4, so the pattern is not arithmetic. Some historians think the Pythagoreans in ancient Greece studied these numbers about 2,500 years ago.'}],
  'wonder': {'title': 'Try it', 'text': 'Add 1 + 2 + 3 + … + 10 by pairing: 1 with 10, 2 with 9, and so on. How many pairs? What does each pair add to? What is the total?'},
  'source': 'Wikipedia: Carl Friedrich Gauss; Rhind Mathematical Papyrus; Triangular number'},
}
HUB = {
 'id': UID, 'subject': 'math', 'title': 'Patterns and Algebra', 'path': f'math/{UID}/index.html', 'symbol': 'n', 'mark': 'violet', 'accent': '#6d28d9', 'art': f'assets/units/{UID}/hero.svg',
 'description': 'Grade 5 patterns and algebra: variables, expressions, equations with inverse operations, arithmetic sequences, rules, tables and graphs. Interactive balance and pattern labs.',
 'intro': 'Use letters for mystery numbers, keep a balance true to solve equations, and find the rule that predicts any term in a pattern.',
 'goals': ['I can use a letter to stand for an unknown number.', 'I can evaluate an expression by substituting a number.', 'I can solve one- and two-step equations with inverse operations and check my answer.', 'I can describe an arithmetic sequence with a table, a rule and a graph.', 'I can find missing terms and predict far-away terms.'],
 'keywords': ['variables', 'expressions', 'equations', 'arithmetic sequences', 'patterns', 'Grade 5 algebra'],
 'lesson_groups': [{'title': 'Letters and balance', 'text': 'Write it, evaluate it, solve it.', 'lessons': ['variables-expressions-equations']}, {'title': 'Patterns with rules', 'text': 'Find the rule and predict any term.', 'lessons': ['patterns-and-sequences']}],
 'centrepiece': {'kicker': 'Try it', 'nav': 'Equation lab', 'heading': 'The equation lab', 'text': 'Balance the scale one step at a time. The lab tells you why each move works or does not.', 'name': 'equation-lab', 'title': 'Equation lab', 'height': 600},
 'hub_review': [mc('What is 2 × n + 5 when n = 6?', '17', [('36', 'Multiply first: 2 × 6 = 12, then add 5.'), ('13', 'That is 2 + 6 + 5.')], '2 × 6 = 12, 12 + 5 = 17.'),
                mc('Solve n + 7 = 20.', 'n = 13', [('n = 27', 'You added. Subtract 7 from both sides.'), ('n = 7', 'Check: 7 + 7 = 14.')], '20 − 7 = 13.'),
                mc('What is the next term: 3, 8, 13, 18?', '23', [('24', 'The difference is 5.'), ('21', 'Add 5 once.')], '18 + 5 = 23.')],
 'challenge': {'title': 'Pattern detective', 'text': 'Find a growing pattern at home or school, like a tile floor or a row of lockers.', 'steps': ['Count the first three figures or terms.', 'Make a table.', 'Write a rule with n.', 'Use the rule to predict the 20th term.', 'Check by counting if you can.']},
 'activities': [{'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up any Grade 5 math word in plain language.'}],
 'helping': {'parents': 'Ask your child to explain what a variable is using a mystery box. Play “I’m thinking of a number”: say what you did to it and have them find it. Look for patterns together on tile floors, stairs and calendars.', 'teachers': 'Uses a balance model for equations and growing square patterns for sequences. Classroom idea: students build a growing pattern with tiles, record a table, and write the rule for a partner to test.'},
 'curriculum_note': 'Covers algebraic expressions, one- and two-step equations, and arithmetic sequences with tables, rules and graphs.',
 'lessons': [L1, L2],
 'big_picture': {'hook': 'Algebra lets you work with numbers you do not know yet, and patterns you can predict.', 'question': 'How do letters and rules help me solve problems and see patterns?'},
 'hub_video': {'provider': 'youtube', 'id': 'Qa-MCLDrSlI', 'title': 'Variables, Expressions, and Equations | Math with Mr. J', 'channel': 'Math with Mr. J', 'minutes': 4.2, 'notice': 'See the three big words of algebra side by side.', 'watch_for': ['Notice what makes an equation different from an expression.', 'Find the variable.', 'Listen for what it means to solve an equation.']},
 'stories_heading': 'True stories behind the math',
}
if __name__ == '__main__':
    (ROOT / f'content/units/{UID}.json').write_text(json.dumps(HUB, ensure_ascii=False, indent=2) + '\n')
    p = ROOT / 'content/site.json'; s = json.loads(p.read_text())
    m = next(x for x in s['subjects'] if x['id'] == 'math') if 'subjects' in s else None
    if m and not any(u['id'] == UID for u in m['units']):
        i = next(i for i, u in enumerate(m['units']) if u['id'] == 'whole-number-operations') + 1
        m['units'].insert(i, {'id': UID, 'title': 'Patterns and Algebra', 'symbol': 'n', 'mark': 'violet', 'status': 'building'})
        p.write_text(json.dumps(s, ensure_ascii=False, indent=2) + '\n')
    print('ok')
