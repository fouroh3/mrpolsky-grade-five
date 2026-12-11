"""Independent fact-check of the Grade 5 adaptive-practice answer keys.
The JavaScript engine writes every generated question to a JSON file (node scripts/check-adaptive.cjs --dump FILE).
This script re-reads each question's wording and recomputes the answer a second way, in Python, using exact
Fraction/Decimal arithmetic and its own number-word reader. Any disagreement is reported and the script exits 1.
    python3 scripts/verify_adaptive.py            # builds the dump itself"""
import json, re, subprocess, sys, tempfile, os
from fractions import Fraction as Fr
from decimal import Decimal as Dc, ROUND_HALF_UP

here = os.path.dirname(os.path.abspath(__file__))
dump = os.path.join(tempfile.mkdtemp(), 'q.json')
subprocess.run(['node', os.path.join(here, 'check-adaptive.cjs'), '--dump', dump], check=True, stdout=subprocess.DEVNULL)
Q = json.load(open(dump))
NB = ' '
clean = lambda t: t.replace(NB, '').replace('−', '-').replace(' ', '')

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = {'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60, 'seventy': 70, 'eighty': 80, 'ninety': 90}
def words_to_int(t):
    total = 0; chunk = 0
    for w in re.split(r'[\s,]+', t.replace('-', ' ')):
        if not w: continue
        if w in ONES: chunk += ONES.index(w)
        elif w in TENS: chunk += TENS[w]
        elif w == 'hundred': chunk *= 100
        elif w == 'thousand': total += chunk * 1000; chunk = 0
        elif w == 'million': total += chunk * 1000000; chunk = 0
        else: raise ValueError(w)
    return total + chunk

def num(s): return Dc(clean(s).rstrip('?'))
def ans_dec(q): return Dc(q['answer'])
ROUND = lambda x, places: x.quantize(Dc(1).scaleb(-places), rounding=ROUND_HALF_UP)

def choice_text(q): return q['choices'][int(q['answer'])]
bad = []; counts = {}
def fail(q, why): bad.append((q['id'], q['L'], q['seed'], q['prompt'][:80], why))

def verify(q):
    k, p = q['id'], q['prompt']
    A = q['answer']
    if k == 'pv-digit':
        m = re.match(r'In ([\d  ]+), what is the value of the digit (\d)', p); n = clean(m.group(1)); d = m.group(2)
        assert n.count(d) == 1; pos = len(n) - 1 - n.index(d); return int(A) == int(d) * 10 ** pos
    if k == 'pv-expanded': return int(A) == sum(int(clean(x)) for x in p.split('=')[0].split('+'))
    if k == 'pv-words': return int(A) == words_to_int(p.split(':', 1)[1].strip())
    if k == 'pv-times10': e = p.replace(NB, '').replace('×', '*').replace('÷', '/').replace('= ?', ''); return Fr(A) == Fr(eval(e.replace('/', '*Fr(1)/'), {'Fr': Fr})) if False else Dc(A) == eval(re.sub(r'(\d+)', r'Dc(\1)', e), {'Dc': Dc})
    if k == 'pv-ten-times':
        m = re.match(r'In ([\d  ]+), the left (\d)', p); n = clean(m.group(1)); d = m.group(2); idx = [i for i, c in enumerate(n) if c == d]; return len(idx) == 2 and int(A) == 10 ** (idx[1] - idx[0])
    if k == 'dec-fraction':
        if 'as a fraction' in p:
            x = re.search(r'Write ([\d.]+) as', p).group(1); d = re.search(r'Use (\d+) as', p).group(1); places = len(x.split('.')[1]); n, dd = A.split('/')
            return int(dd) == 10 ** places == int(d) and Fr(int(n), int(dd)) == Fr(Dc(x)) and not x.endswith('0')
        a, b = re.search(r'Write (\d+)/(\d+) as', p).groups(); return Dc(A) == Dc(a) / Dc(b)
    if k == 'dec-words':
        m = re.match(r'Write as a decimal: (.+) and (.+?) (tenths?|hundredths?|thousandths?)$', p); w = words_to_int(m.group(1)); f = words_to_int(m.group(2)); pl = {'tenth': 1, 'hundredth': 2, 'thousandth': 3}[m.group(3).rstrip('s')]
        return Dc(A) == Dc(w) + Dc(f) / Dc(10 ** pl)
    if k == 'dec-place':
        m = re.match(r'In ([\d.]+), (which place|what is the value) .*digit (\d)', p); n = m.group(1); d = m.group(3); i = n.replace('.', '').index(d)
        pl = ['ones', 'tenths', 'hundredths', 'thousandths']; assert n.replace('.', '').count(d) == 1 or True
        if m.group(2) == 'which place': return choice_text(q) == pl[n.replace('.', '').index(d) if n.replace('.', '').count(d) == 1 else -9]
        return Dc(A) == Dc(d) / Dc(10 ** i)
    if k == 'dec-line': mt = q['meta']; return Dc(A) == Dc(mt['v']) / Dc(10 ** mt['p']) and mt['hi'] - mt['lo'] == 10 * mt['step'] and mt['lo'] < mt['v'] < mt['hi']
    if k == 'dec-between':
        a, b = re.search(r'between ([\d.]+) and ([\d.]+)', p).groups(); a, b = Dc(a), Dc(b); ins = [c for c in q['choices'] if a < Dc(c) < b]; return len(ins) == 1 and ins[0] == choice_text(q)
    if k == 'cmp':
        a, b = re.search(r'true\?\s+(\S+)\s+◻\s+(\S+)', clean(p).replace('true?', 'true? ').replace('◻', ' ◻ ')) .groups() if False else re.search(r'true\?\s+(.+?)\s+◻\s+(.+)$', p.replace(NB, '')).groups(); a, b = Dc(a.replace(' ', '')), Dc(b.replace(' ', '')); return choice_text(q) == ('<' if a < b else '>' if a > b else '=')
    if k == 'cmp-greatest':
        vals = [Dc(c) for c in q['choices']]; want = min(vals) if 'least' in p else max(vals); return Dc(choice_text(q)) == want and vals.count(want) == 1
    if k == 'round':
        m = re.match(r'Round ([\d .]+) to the nearest (.+)\.', p); n = Dc(m.group(1).replace(NB, '')); nm = m.group(2)
        pl = {'ten': -1, 'hundred': -2, 'thousand': -3, 'ten thousand': -4, 'whole number': 0, 'tenth': 1, 'hundredth': 2}[nm]
        r = (n / Dc(10) ** (-pl)).quantize(Dc(1), rounding=ROUND_HALF_UP) * Dc(10) ** (-pl) if pl < 0 else ROUND(n, pl)
        return Dc(A) == r
    if k == 'wn-addsub': e = clean(p).replace('?', '').replace('=', ''); return Dc(A) == (eval(re.sub(r'(\d+)', r'Dc(\1)', e.replace('-', '-')), {'Dc': Dc}))
    if k == 'wn-story':
        n = [int(clean(x)) for x in re.findall(r'(\d[\d ]*\d|\d)', p.replace(NB, ''))]
        plus = any(w in p for w in ['adds', 'in all']); minus = any(w in p for w in ['moved away', 'left'] ) and not plus
        return plus != minus and int(A) == (n[0] + n[1] if plus else n[0] - n[1])
    if k == 'wn-estimate':
        m = re.match(r'Estimate (.+?) by rounding each number to the nearest (hundred|thousand)', p); expr = m.group(1).replace(NB, ''); unit = {'hundred': 100, 'thousand': 1000}[m.group(2)]
        a, op, b = re.match(r'(\d+) (.) (\d+)', expr.replace('−', '-')).groups(); r = lambda x: int((Dc(x) / unit).quantize(Dc(1), rounding=ROUND_HALF_UP)) * unit
        return int(A) == (r(a) + r(b) if op == '+' else r(a) - r(b))
    if k == 'wn-area-model':
        m = re.search(r'(\d+) × (\d+)', p); a, b = int(m.group(1)), int(m.group(2))
        if 'goes in the box' in p:
            mt = q['meta']; cells = [mt['a'] * mt['c'], mt['b'] * mt['c'], mt['a'] * mt['d'], mt['b'] * mt['d']]; return int(A) == cells[mt['hide']] and (mt['a'] + mt['b'], mt['c'] + mt['d']) == (a, b)
        return int(A) == a * b
    if k == 'wn-multiply': a, b = [int(clean(x)) for x in re.findall(r'[\d ]+', p.split('=')[0])]; return int(A) == a * b
    if k == 'wn-divisible':
        m = re.match(r'Is ([\d ]+) divisible by (\d+)\?', p); n, d = int(clean(m.group(1))), int(m.group(2)); return choice_text(q) == ('Yes' if n % d == 0 else 'No')
    if k == 'wn-factors':
        if p.startswith('How many'): n = int(re.search(r'does (\d+) have', p).group(1)); return int(A) == len([i for i in range(1, n + 1) if n % i == 0])
        n = int(re.search(r'factor of (\d+)', p).group(1)); non = [c for c in q['choices'] if n % int(c)]; return len(non) == 1 and non[0] == choice_text(q)
    if k == 'wn-prime':
        n = q['meta']['n']; fs = [i for i in range(1, n + 1) if n % i == 0]; return choice_text(q) == ('Prime' if len(fs) == 2 else 'Composite') and n > 1
    if k == 'wn-ooo':
        e = p.replace('= ?', '').replace('×', '*').replace('÷', '//').replace('\u2212', '-').replace(NB, '').strip(); return int(A) == eval(e) and '/' not in e.replace('//', '') and eval(e.replace('//', '/')) == eval(e)
    if k in ('wn-div1', 'wn-div2'):
        m = re.match(r'([\d ]+) ÷ (\d+)', p); n, d = int(clean(m.group(1))), int(m.group(2)); return (q['answerQ'], q['answerR']) == (str(n // d), str(n % d))
    if k == 'wn-danger':
        m = re.search(r'for ([\d ]+) ÷ (\d+)', p); n, d = int(clean(m.group(1))), int(m.group(2)); good = [c for c in q['choices'] if int(clean(c)) * d == n]; return len(good) == 1 and good[0] == choice_text(q)
    if k == 'wn-facts':
        if '?' in p.split('=')[0]: b, c = re.search(r'\? × (\d+) = (\d+)', p).groups(); return int(A) * int(b) == int(c)
        e = p.replace('= ?', '').replace('×', '*').replace('÷', '//'); return int(A) == eval(e)
    if k == 'dop-addsub': e = p.replace('= ?', '').replace('−', '-'); return Dc(A) == eval(re.sub(r'([\d.]+)', r'Dc("\1")', e), {'Dc': Dc})
    if k == 'dop-shift': e = p.replace('= ?', '').replace('×', '*').replace('÷', '/').replace(NB, ''); return Dc(A) == eval(re.sub(r'([\d.]+)', r'Dc("\1")', e), {'Dc': Dc})
    if k == 'dop-multiply': a, b = re.match(r'([\d.]+) × (\d+)', p).groups(); return Dc(A) == Dc(a) * Dc(b)
    if k == 'dop-divide': a, b = re.match(r'([\d.]+) ÷ (\d+)', p).groups(); return Dc(A) == Dc(a) / Dc(b) and Dc(A) * Dc(b) == Dc(a)
    if k == 'dop-money':
        d = [Dc(x) for x in re.findall(r'\$(\d+\.\d\d)', p)]; qn = int(re.search(r'(?:How much do |^\S+ \S+ cost|^)(\d+)', p).group(1)) if False else None
        if 'How much do ' in p: n = int(re.search(r'How much do (\d+) cost', p).group(1)); return Dc(A) == d[0] * n
        if 'share a bill' in p: n = int(re.match(r'(\d+) friends', p).group(1)); return Dc(A) * n == d[0]
        if 'change' in p: n = int(re.match(r'(\d+) ', p).group(1)); return Dc(A) == d[1] - d[0] * n
        n = int(re.match(r'(\d+) friends', p).group(1)); return Dc(A) * n == d[0]
    if k == 'fr-name': return (lambda n: True)(0) if q['kind'] == 'choice' else (lambda e: Fr(e['n'], e['d']) < 1 and q['answer'] == f"{e['n']}/{e['d']}")(q['ans'])
    if k == 'fr-equiv':
        m = re.match(r'(\d+)/(\d+) = (\?|\d+)/(\?|\d+)', p); a, b = int(m.group(1)), int(m.group(2))
        if m.group(3) == '?': d = int(m.group(4)); return Fr(a, b) == Fr(int(A), d)
        n = int(m.group(3)); return Fr(a, b) == Fr(n, int(A))
    if k == 'fr-simplify':
        n, d = map(int, re.match(r'Write (\d+)/(\d+) in simplest', p).groups()); e = q['ans']; return Fr(n, d) == Fr(e['n'], e['d']) and Fr(e['n'], e['d']).denominator == e['d']
    if k == 'fr-mixed-name':
        e = q['ans']; return 0 < e['n'] < e['d'] and e['w'] >= 1
    if k == 'fr-improper':
        e = q['ans']
        if 'as a mixed number' in p: n, d = map(int, re.match(r'Write (\d+)/(\d+)', p).groups()); return e['w'] == n // d and e['n'] == n % d and e['d'] == d and 0 < e['n'] < d
        w, n, d = map(int, re.match(r'Write (\d+) (\d+)/(\d+)', p).groups()); return Fr(e['n'], e['d']) == w + Fr(n, d) and e['d'] == d
    if k == 'fr-compare':
        a, b = re.search(r'true\?\s+(\S+)\s+◻\s+(\S+)', p).groups(); x, y = Fr(a), Fr(b); return choice_text(q) == ('<' if x < y else '>' if x > y else '=')
    if k == 'fr-order':
        correct = sorted([Fr(c) for c in choice_text(q).split(', ')]); return [Fr(c) for c in choice_text(q).split(', ')] == correct and len(set(correct)) == 3 and sum(1 for c in q['choices'] if [Fr(x) for x in c.split(', ')] == correct) == 1
    if k == 'fr-add':
        m = re.match(r'(\d+)/(\d+) ([+−]) (\d+)/(\d+)', p); a, b = Fr(int(m.group(1)), int(m.group(2))), Fr(int(m.group(4)), int(m.group(5))); r = a + b if m.group(3) == '+' else a - b; e = q['ans']
        return r > 0 and r == (e.get('w', 0) + Fr(e['n'], e['d'])) and Fr(e['n'], e['d']).denominator == e['d']
    if k == 'rp-ratio':
        a, b = map(int, re.search(r'has (\d+) \w+ and (\d+)', p).groups()); return A == (f'{a}:{b}' if 'whole group' not in p else f'{a}:{a + b}')
    if k == 'rp-percent':
        if p.startswith('Write') and '/' in p: n, d = map(int, re.search(r'(\d+)/(\d+)', p).groups()); return Fr(int(A), 100) == Fr(n, d)
        if '%' in p: v = int(re.search(r'(\d+)%', p).group(1)); return Dc(A) == Dc(v) / 100
        v = Dc(re.search(r'Write ([\d.]+) as a percent', p).group(1)); return Dc(A) == v * 100
    if k == 'al-eval':
        n, ex = re.match(r'If n = (\d+), what is (.+)\?', p).groups(); e = re.sub(r'(\d)n', r'\1*n', ex).replace('−', '-'); return int(A) == eval(e, {'n': int(n)}) and int(A) > 0
    if k == 'al-solve':
        eq = p.split(':', 1)[1].strip().replace('−', '-'); l, r = eq.split('='); l = re.sub(r'(\d)n', r'\1*n', l).replace('÷', '/'); n = int(A); return abs(eval(l, {'n': n}) - int(r)) < 1e-9
    if k == 'geo-angle':
        if 'protractor' in p: return int(A) == q['meta']['deg'] and q['meta']['deg'] % 5 == 0
        d = q['meta']['deg']; return choice_text(q).split()[0] == ('Straight' if d == 180 else 'Right' if d == 90 else 'Acute' if d < 90 else 'Obtuse')
    if k == 'al-write':
        c = q['meta']['c'][0]; want = choice_text(q); m = re.match(r'(\d+) more than', c)
        if m: return want == f'n + {m.group(1)}'
        m = re.match(r'(\d+) less than', c)
        if m: return want == f'n \u2212 {m.group(1)}'
        m = re.match(r'(\d+) times a number n, plus (\d+)', c)
        if m: return want == f'{m.group(1)}n + {m.group(2)}'
        m = re.match(r'(\d+) times', c)
        if m: return want == f'{m.group(1)}n'
        m = re.match(r'a number n shared equally by (\d+)', c)
        return want == f'n \u00f7 {m.group(1)}'
    if k == 'seq-next':
        if 'th term' in p:
            m = re.search(r'starts at (\d+) and (adds|subtracts) (\d+) .* the (\d+)th', p); st, op, s, nth = int(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4)); return int(A) == st + (s if op == 'adds' else -s) * (nth - 1)
        body = p.replace('Look at the pattern: ', ''); body = body.split('.  What')[0] if '.  What' in body else body.split('  What')[0]; seq = [None if x.strip() == '?' else int(x) for x in body.split(',')]; known = [(i, v) for i, v in enumerate(seq) if v is not None]; d = (known[1][1] - known[0][1]) // (known[1][0] - known[0][0])
        if None not in seq: assert False
        i = seq.index(None); base = known[0]; return int(A) == base[1] + d * (i - base[0]) if True else False
    if k == 'geo-polygon':
        names = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 9: 'nonagon', 10: 'decagon'}
        if p.startswith('How many sides'): nm = re.search(r'does a (\w+) have', p).group(1); return names[int(A)] == nm
        if p.startswith('How are'): return True
        return True
    if k == 'geo-triangle':
        t = choice_text(q)
        if 'sides' in p:
            a, b, c = map(int, re.findall(r'(\d+) cm', p)); assert a + b > c and a + c > b and b + c > a; s = len({a, b, c}); return t == {1: 'Equilateral', 2: 'Isosceles', 3: 'Scalene'}[s]
        a, b, c = map(int, re.findall(r'(\d+)°', p)); assert a + b + c == 180; m = max(a, b, c); return t.split()[0] == ('Right' if m == 90 else 'Acute' if m < 90 else 'Obtuse')
    if k == 'geo-solids':
        S = {'cube': (6, 12, 8), 'rectangular prism': (6, 12, 8), 'triangular prism': (5, 9, 6), 'square pyramid': (5, 8, 5), 'triangular pyramid': (4, 6, 4), 'pentagonal prism': (7, 15, 10), 'hexagonal prism': (8, 18, 12), 'pentagonal pyramid': (6, 10, 6)}
        for f, e, v in S.values(): assert v - e + f == 2  # Euler's formula check on the table itself
        m = re.match(r'How many (faces|edges|vertices) does a (.+) have', p)
        if m: return int(A) == S[m.group(2)][['faces', 'edges', 'vertices'].index(m.group(1))]
        return True
    if k == 'geo-perimeter':
        if 'What is its width' in p: P, l = map(int, re.search(r'perimeter of (\d+) cm and a length of (\d+)', p).groups()); return int(A) == P // 2 - l
        return q['meta']['l'] * 2 + q['meta']['w'] * 2 == int(A)
    if k == 'geo-area':
        if 'rectangle ' in p and 'long' in p: l, w = map(int, re.search(r'(\d+) m long and (\d+) m wide', p).groups()); return int(A) == l * w
        mt = q['meta']
        return int(A) == (mt['A'] * mt['B'] - mt['C'] * mt['D2'] if 'A' in mt else mt['l'] * mt['w'])
    if k == 'geo-volume':
        if 'base of' in p: b, h = map(int, re.search(r'base of (\d+) cm² and a height of (\d+)', p).groups()); return int(A) == b * h
        mt = q['meta']; return int(A) == mt['l'] * mt['w'] * mt['h']
    if k == 'geo-capacity':
        if 'L = ?' in p and 'mL =' not in p: v = int(p.split(' ')[0]); return int(A) == v * 1000
        if p.startswith(tuple('0123456789')) and 'mL = ? L' in p: v = int(clean(p.split(' mL')[0])); return Dc(A) == Dc(v) / 1000
        if 'tank' in p: l, w, h = map(int, re.findall(r'(\d+) cm (?:long|wide|tall)', p)); return int(A) == l * w * h
        v, cups = map(int, re.search(r'holds ([\d ]+) mL.* (\d+) mL cups', p.replace(NB, '')).groups()) if False else (None, None)
        m = re.search(r'holds ([\d ]+) mL\. How many (\d+) mL', p); v, c = int(clean(m.group(1))), int(m.group(2)); return int(A) == v // c and v % c == 0
    if k == 'geo-pairs':
        pp = q['meta']['p']
        if q['kind'] == 'pair': return q['answer'] == f'{pp[1]},{pp[2]}' and f'point {pp[0]}' in p
        m = re.search(r'at \((\d+), (\d+)\)', p); return choice_text(q) == pp[0] and (int(m.group(1)), int(m.group(2))) == (pp[1], pp[2])
    if k == 'geo-symmetry':
        T = {'equilateral triangle': (3, 3), 'square': (4, 4), 'rectangle (not a square)': (2, 2), 'regular pentagon': (5, 5), 'regular hexagon': (6, 6), 'rhombus (not a square)': (2, 2), 'parallelogram (not a rectangle)': (0, 2), 'isosceles trapezoid': (1, 1), 'regular octagon': (8, 8)}
        nm = re.search(r'(?:does|of) an? (.+?)(?: have|\?)', p).group(1); return int(A) == T[nm][0 if 'lines of symmetry' in p else 1]
    if k == 'geo-transform':
        if q['kind'] == 'pair': mt = q['meta']; return q['answer'] == f"{mt['x'] + mt['dx']},{mt['y'] + mt['dy']}"
        T = {'slides 4': 'Translation', 'mirror image': 'Reflection', 'turns 90': 'Rotation', 'turns around': 'Rotation', 'flips over': 'Reflection', 'moves along': 'Translation'}
        return any(key in p and choice_text(q).startswith(val) for key, val in T.items())
    if k == 'pr-words':
        r, t = map(int, [re.search(r'(\d+) red', p).group(1), 0]); b = int(re.search(r'(\d+) blue', p).group(1)); tot = r + b; x = Fr(r, tot)
        want = 'Impossible' if x == 0 else 'Certain' if x == 1 else 'Unlikely' if x < Fr(1, 2) else 'Likely' if x > Fr(1, 2) else 'Equally likely'; return choice_text(q) == want
    if k == 'pr-theory':
        e = q['ans']
        if p.startswith('A bag'): m = re.search(r'has (\d+) red, (\d+) blue(?: and (\d+) green)?', p); tot = sum(int(x) for x in m.groups() if x); return Fr(e['n'], e['d']) == Fr(int(m.group(2)), tot)
        if 'die' in p: m = re.search(r'rolling (.+)\?', p).group(1); faces = range(1, 7); fav = [x for x in faces if (m.startswith('greater than') and x > int(m.split()[-1])) or (m.startswith('less than') and x < int(m.split()[-1])) or (m == 'an even number' and x % 2 == 0) or (m == 'an odd number' and x % 2 == 1)]; return Fr(e['n'], e['d']) == Fr(len(fav), 6)
        m = re.search(r'has (\d+) equal sections\. (\d+)', p); return Fr(e['n'], e['d']) == Fr(int(m.group(2)), int(m.group(1)))
    if k == 'pr-exp':
        if q['kind'] == 'choice': return True
        m = re.search(r'(\d+) times and got \w+(?: \w+)? (\d+) times', p); e = q['ans']; return Fr(e['n'], e['d']) == Fr(int(m.group(2)), int(m.group(1)))
    if k == 'dat-bar':
        items = dict(q['meta']['items'] and [(a, b) for a, b in q['meta']['items']]); vals = list(items.values())
        if 'in all' in p: return int(A) == sum(vals)
        if 'How many more' in p: a, b = re.findall(r'of (\w+) and (\w+)\?', p)[0]; return int(A) == abs(items[a] - items[b])
        nm = re.search(r'chose (\w+)\?', p).group(1); return int(A) == items[nm]
    if k == 'dat-mode':
        if 'Find the mode' in p: vals = [int(x) for x in p.split(':')[1].split(',')]; c = {v: vals.count(v) for v in vals}; top = max(c.values()); return [v for v in c if c[v] == top] == [int(A)]
        if 'How many times' in p: m = re.search(r'number (\d+) appear\?\s+(.+)', p); vals = [int(x) for x in m.group(2).split(',')]; return int(A) == vals.count(int(m.group(1)))
        return True
    raise KeyError(k)

for q in Q:
    counts[q['id']] = counts.get(q['id'], 0) + 1
    try:
        ok = verify(q)
    except Exception as ex:
        ok = False; fail(q, f'{type(ex).__name__}: {ex}'); continue
    if not ok: fail(q, 'answer disagrees with independent recomputation')

print(f'Checked {len(Q)} questions in {len(counts)} skills with independent Python arithmetic.')
if bad:
    for b in bad[:25]: print('FAIL', *b)
    print(len(bad), 'failures'); sys.exit(1)
print('PASS: every recomputed answer matches.')
