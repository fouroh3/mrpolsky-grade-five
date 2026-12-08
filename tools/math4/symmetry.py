"""Adds 'Symmetry' to Geometry and Measurement (Alberta Gr5: reflection lines, rotation symmetry and its order, regular polygons). Idempotent."""
import json, pathlib, sys, zlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scenes_sym
ROOT = pathlib.Path(__file__).resolve().parents[2]
UID, KEY = 'geometry-measurement', 'symmetry'
art = ROOT / f'site/assets/units/{UID}/story'; cards = ROOT / f'site/assets/units/{UID}/cards'
for i in (1, 2, 3): (art / f'sym-{i}.svg').write_text(scenes_sym.S[f'sym-{i}'])
(cards / f'{KEY}.svg').write_text(scenes_sym.S['sym-1'])
def mc(text, right, wrong, explain):
    choices = [right] + [w[0] for w in wrong]; fb = [''] + [w[1] for w in wrong]
    k = zlib.crc32(text.encode()) % len(choices); choices.insert(k, choices.pop(0)); fb.insert(k, fb.pop(0))
    return {'q': text, 'choices': choices, 'answer': k, 'explain': explain, 'feedback': fb}
S = lambda n: f'assets/units/{UID}/story/{n}.svg'
L = {
 'slug': KEY, 'path': f'math/{UID}/{KEY}.html', 'card': f'assets/units/{UID}/cards/{KEY}.svg',
 'title': 'Symmetry',
 'seo_title': 'Symmetry for Grade 5: Lines of Symmetry and Rotational Symmetry',
 'intro': 'Fold it, flip it, turn it. Find the lines of symmetry in shapes, count how many times a shape turns into itself, and spot symmetry in nature and art.',
 'description': 'Grade 5 math lesson on symmetry: lines of symmetry (reflection), rotational symmetry and its order, and regular polygons, with an interactive mirror lab.',
 'teaches': 'Find lines of symmetry and the order of rotational symmetry for 2-D shapes, including regular polygons.',
 'learn_heading': 'When does a shape match itself?',
 'learn': [
  {'title': 'Symmetry means matching', 'body': 'A shape has symmetry when part of it matches another part exactly. Symmetry is everywhere: butterflies, snowflakes, buildings, letters and logos. In math we look for two kinds: line symmetry and rotational symmetry.',
   'say': 'A shape has symmetry when part of it matches another part exactly. We look for line symmetry and rotational symmetry.'},
  {'title': 'Line symmetry: fold it', 'body': 'A shape has line symmetry if you can fold it along a line and the two halves match exactly. That fold line is the line of symmetry, or reflection line. One half is the mirror image of the other half. A rectangle has 2 lines of symmetry. An isosceles triangle has 1.'},
  {'title': 'Some shapes have none', 'body': 'A scalene triangle has no line of symmetry. Neither does a parallelogram that is not a rectangle or rhombus. If you fold along any line, the halves do not match. Zero is a real answer!'},
  {'title': 'Regular polygons: lots of lines', 'body': 'A regular polygon has all sides and all angles equal. It has as many lines of symmetry as it has sides. An equilateral triangle has 3. A square has 4. A regular pentagon has 5. A regular hexagon has 6.'},
  {'title': 'Rotational symmetry: turn it', 'body': 'A shape has rotational symmetry if you can turn it less than a full turn about its centre and it looks the same. The order of rotation is how many times it fits in one full turn. A square fits 4 times (every 90 degrees), so its order is 4. An equilateral triangle has order 3. A shape that only matches after a full turn has order 1, which means no rotational symmetry.'},
  {'title': 'Both kinds, or just one', 'body': 'A regular polygon with n sides has n lines of symmetry and order n. A pinwheel with 3 blades has rotational symmetry of order 3, but no lines of symmetry: if you fold it, the blades do not match. So the two kinds are different ideas.'},
 ],
 'vocab': [['Symmetry', 'When one part of a shape matches another part exactly.'], ['Line of symmetry', 'A fold line that makes the two halves match. Also called a reflection line.'], ['Reflection', 'A flip across a line, making a mirror image.'], ['Rotational symmetry', 'A shape looks the same after a turn of less than a full turn about its centre.'],
           ['Order of rotation', 'How many times a shape fits onto itself in one full turn.'], ['Regular polygon', 'A polygon with all sides equal and all angles equal.']],
 'quick_check': [
  mc('How many lines of symmetry does a square have?', '4', [('2', 'Two go through the middle of opposite sides, but two more go corner to corner.'), ('1', 'A square can be folded many ways so the halves match.')], 'A square has 4 lines: 2 through side midpoints and 2 along diagonals.'),
  mc('What is the order of rotational symmetry of an equilateral triangle?', '3', [('1', 'It looks the same after 120 degrees, so it has more than 1.'), ('6', 'A full turn is 360 degrees and it matches every 120 degrees: 3 times.')], '360 ÷ 120 = 3. The order is 3.'),
  mc('Which shape has NO line of symmetry?', 'Scalene triangle', [('Rectangle', 'A rectangle has 2 lines of symmetry.'), ('Isosceles triangle', 'It has 1 line, down the middle.')], 'A scalene triangle has 3 different sides, so no fold makes the halves match.'),
 ],
 'explore': {'heading': 'Mirror lab', 'text': 'Find lines of symmetry on shapes, finish a mirror image on a grid, and spin shapes to count their order of rotation.', 'type': 'interactive', 'name': 'mirror-lab', 'title': 'Mirror lab', 'height': 660, 'description': 'Fold, mirror and turn shapes to explore line and rotational symmetry.'},
 'examples': [
  {'title': 'A regular hexagon', 'steps': ['It has 6 equal sides, so it has 6 lines of symmetry.', 'It fits onto itself every 360 ÷ 6 = 60 degrees.', 'So its order of rotation is 6.']},
  {'title': 'The letter H', 'steps': ['Fold it down the middle: the halves match. That is 1 line.', 'Fold it across the middle: the halves match. That is a second line.', 'Turn it half way (180 degrees): it looks the same, so its order is 2.']},
 ],
 'misconception': {'claim': '“Every shape with rotational symmetry also has lines of symmetry.”', 'why': 'Not true. A pinwheel with 3 curved blades turns onto itself 3 times in a full turn, but there is no fold line that makes both halves match. A parallelogram has order 2 but no lines of symmetry.'},
 'guided': {'problem': 'Describe the symmetry of a regular pentagon.', 'steps': [
  {'q': 'How many lines of symmetry does it have?', 'answers': ['5'], 'hint': 'A regular polygon has as many lines as sides.', 'explain': 'A pentagon has 5 sides, so 5 lines of symmetry.'},
  {'q': 'What is its order of rotation?', 'answers': ['5'], 'hint': 'The order equals the number of sides.', 'explain': 'A regular polygon with n sides has order n. Here, 5.'},
  {'q': 'How many degrees is each turn? (360 ÷ 5)', 'answers': ['72'], 'hint': '360 divided by 5.', 'explain': '360 ÷ 5 = 72, so it matches every 72 degrees.'}]},
 'practice': [
  mc('How many lines of symmetry does a rectangle (not a square) have?', '2', [('4', 'Only a square has the diagonal lines too.'), ('1', 'Fold it both ways: lengthwise and widthwise.')], 'One line joins the midpoints of the long sides and one joins the short sides.'),
  mc('How many lines of symmetry does a regular octagon have?', '8', [('4', 'A regular polygon has as many lines as sides.'), ('16', 'It has 8 lines, one for each side.')], 'A regular octagon has 8 sides, so 8 lines.'),
  mc('A shape fits onto itself 5 times in a full turn. What is its order of rotation?', '5', [('1', 'Order 1 means it matches only after the full turn.'), ('360', '360 is the number of degrees in a full turn, not the order.')], 'The order is the number of matches in a full turn: 5.'),
  mc('Which shape has rotational symmetry but no line of symmetry?', 'A parallelogram', [('A square', 'A square has 4 lines of symmetry.'), ('An isosceles triangle', 'It has 1 line and no rotational symmetry.')], 'A parallelogram turns onto itself after a half turn but cannot be folded to match.'),
  mc('A mirror line is drawn down a picture. The left side has a flower 2 squares from the line. Where is its mirror image?', '2 squares from the line, on the right', [('2 squares from the line, on the left', 'The mirror image goes to the other side.'), ('4 squares from the line, on the right', 'It is the same distance from the line.')], 'A reflection is the same distance from the mirror line, on the opposite side.'),
  mc('What is the order of rotation of a rectangle (not a square)?', '2', [('4', 'A square fits 4 times. A rectangle fits when turned half way.'), ('1', 'Turn it 180 degrees and it looks the same.')], 'It matches itself every 180 degrees, so order 2.'),
 ],
 'connections': {'real_world': 'Designers use symmetry in logos, flags, quilts, floor tiles and buildings. Scientists look for it in nature: it helps them sort animals and plants. Look for symmetry in the designs, beadwork and patterns made by artists in your community, and ask which lines and turns you can find.', 'think': 'Which capital letters have a line of symmetry? Which have rotational symmetry? Which have both?'},
 'activities': [
  {'type': 'video', 'provider': 'Minity Maths', 'title': 'How To Find The Order Of Rotational Symmetry', 'url': 'https://www.youtube.com/watch?v=nt43FJQppCQ', 'desc': 'A 3-minute video about counting how many times a shape matches in a full turn.'},
  {'type': 'video', 'provider': 'Math Antics', 'title': 'Symmetry', 'url': 'https://www.youtube.com/watch?v=QHq3CSoal0I', 'desc': 'A 12-minute fun introduction to symmetry.'},
  {'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up symmetry and other math words.'}],
 'challenge': {'title': 'Design a symmetric badge', 'text': 'Design a badge that has 4 lines of symmetry and rotational symmetry of order 4. Then design one with rotational symmetry of order 3 but no lines of symmetry. Trade with a partner and check each other’s badges.'},
 'grownups': 'Go on a symmetry walk at home. Look at windows, signs and leaves. For each one ask: could you fold it so the halves match? Could you turn it and see the same picture?',
 'big_picture': {'hook': 'Symmetry is how nature and designers make things that look balanced.', 'question': 'How can I tell if a shape is symmetric, and how many ways?', 'outcome': 'Find lines of symmetry and the order of rotation for 2-D shapes, including regular polygons.'},
 'builds': 'Symmetry',
 'dig_deeper': [{'title': 'Is anything perfectly symmetric?', 'text': 'Real things are almost never perfect. A human face has a plane of symmetry down its centre, but the two sides are never exactly the same. Snowflakes are never perfectly symmetrical either. Math shapes can be perfect because they are ideas.'}],
 'video': {'provider': 'youtube', 'id': 'dAqDwuHOi4g', 'title': 'Intro to Symmetry (Part 1) | Math with Mr. J', 'channel': 'Math with Mr. J', 'minutes': 3.6, 'notice': 'This video is about lines of symmetry. Watch how the fold line makes two matching halves.'},
 'wow_facts': {'title': 'Wait, really?', 'items': [['1885', 'is when Wilson Bentley began photographing snowflakes through a microscope. Most flakes grow six arms because of the hexagonal crystal structure of ice.'], ['5 arms', 'is how many arms many adult sea stars have, arranged around the mouth in a five-part pattern. Sea urchins and sea lilies share that pattern.'], ['Sponges', 'are animals, and many of them have no symmetry at all.']]},
 'story': {'kicker': 'A true story', 'title': 'Six arms, five arms, two sides', 'label': 'Symmetry in snowflakes, sea stars and faces.', 'no_hero': True,
  'panels': [
   {'img': S('sym-1'), 'alt': 'A camera on legs facing a large six-armed snowflake while a person in a dark coat stands beside it', 'title': 'Six-armed snow', 'text': 'In 1885, Wilson Bentley started photographing snowflakes through a microscope. Most flakes have six arms because of the hexagonal structure of ice. A snowflake starts as a tiny hexagon and its arms grow from the corners. Real flakes are never perfectly symmetrical.'},
   {'img': S('sym-2'), 'alt': 'Orange and red sea stars on rocks beside a tide pool', 'title': 'Five arms around a mouth', 'text': 'Sea stars, sea urchins and sea lilies share a five-part pattern as adults, with five arms or sections around the mouth. Young sea stars begin life with mirror symmetry and gain the five-part pattern later. Many sponges have no symmetry at all.'},
   {'img': S('sym-3'), 'alt': 'A face with a red dashed line down the middle and a mirror beside it', 'title': 'The mirror down your face', 'text': 'A human face has a line of symmetry down its centre, so the left side roughly mirrors the right. Roughly is the key word: no real face has two perfectly matching sides. Math shapes can be perfect, but nature loves to be almost symmetric.'}],
  'wonder': {'title': 'Try it', 'text': 'Take a close-up photo of your face or draw it. Fold a copy in half. How close do the two halves match? Where do they differ?'},
  'source': 'Wikipedia: Snowflake; Symmetry in biology; Rotational symmetry'},
}
if __name__ == '__main__':
    p = ROOT / f'content/units/{UID}.json'; u = json.loads(p.read_text())
    ls = [l for l in u['lessons'] if l['slug'] != KEY]
    i = next(i for i, l in enumerate(ls) if l['slug'] == 'transformations'); ls.insert(i, L); u['lessons'] = ls
    for g in u['lesson_groups']:
        if 'transformations' in g['lessons']:
            g['title'] = 'Grids, symmetry and moving shapes'; g['text'] = 'Locate points, find symmetry, then slide, flip and turn.'
            g['lessons'] = [x for x in g['lessons'] if x != KEY]; g['lessons'].insert(g['lessons'].index('transformations'), KEY)
    goal = 'I can find lines of symmetry and the order of rotational symmetry in 2-D shapes.'
    if goal not in u['goals']: u['goals'].append(goal)
    p.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n'); print('lessons', len(ls))
