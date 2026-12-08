"""Adds 'Ordered Pairs on a Coordinate Grid' to Geometry and Measurement (Alberta Gr5 coordinate geometry, first quadrant). Idempotent."""
import json, pathlib, sys, zlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scenes_grid
ROOT = pathlib.Path(__file__).resolve().parents[2]
UID, KEY = 'geometry-measurement', 'ordered-pairs'
art = ROOT / f'site/assets/units/{UID}/story'; cards = ROOT / f'site/assets/units/{UID}/cards'
art.mkdir(parents=True, exist_ok=True); cards.mkdir(parents=True, exist_ok=True)
for i in (1, 2, 3): (art / f'grid-{i}.svg').write_text(scenes_grid.S[f'grid-{i}'])
(cards / f'{KEY}.svg').write_text(scenes_grid.S['grid-1'])
def mc(text, right, wrong, explain):
    choices = [right] + [w[0] for w in wrong]; fb = [''] + [w[1] for w in wrong]
    k = zlib.crc32(text.encode()) % len(choices); choices.insert(k, choices.pop(0)); fb.insert(k, fb.pop(0))
    return {'q': text, 'choices': choices, 'answer': k, 'explain': explain, 'feedback': fb}
S = lambda n: f'assets/units/{UID}/story/{n}.svg'
L = {
 'slug': KEY, 'path': f'math/{UID}/{KEY}.html', 'card': f'assets/units/{UID}/cards/{KEY}.svg',
 'title': 'Ordered Pairs on a Coordinate Grid',
 'seo_title': 'Ordered Pairs and the Coordinate Grid: Grade 5 Math',
 'intro': 'Two numbers can name any spot on a map. Learn how to read and plot ordered pairs, and use them to describe the corners of shapes.',
 'description': 'Grade 5 math lesson on ordered pairs and the first quadrant of the coordinate grid: plot and name points and build polygons from their vertices, with an interactive treasure-map lab.',
 'teaches': 'Plot and name points using ordered pairs in the first quadrant, and describe the vertices of a polygon.',
 'learn_heading': 'How do two numbers name a spot?',
 'learn': [
  {'title': 'A grid gives every point an address', 'body': 'A coordinate grid is made of two number lines that cross at right angles. The horizontal line is the x-axis. The vertical line is the y-axis. They meet at the origin, which is 0 on both lines. Every point on the grid has its own address.',
   'say': 'A coordinate grid has an x-axis across and a y-axis up. They meet at the origin. Every point has its own address.'},
  {'title': 'An ordered pair is the address', 'body': 'An ordered pair has two numbers in brackets, like (4, 3). The first number is the x-coordinate: how far to go across. The second is the y-coordinate: how far to go up. Order matters: (4, 3) and (3, 4) are different points.'},
  {'title': 'Run before you jump', 'body': 'To plot (4, 3), start at the origin. Go across 4 to the right, then up 3. Mark the point. A handy way to remember: run (across) before you jump (up). Alphabetical order helps too: x comes before y.'},
  {'title': 'Reading a point', 'body': 'To name a point, do the reverse. Look straight down to the x-axis to read how far across. Look straight across to the y-axis to read how far up. Write the pair in order: (across, up).'},
  {'title': 'Shapes have vertices with addresses', 'body': 'The corners of a shape are called vertices. Each vertex has an ordered pair. A rectangle with vertices (1, 1), (5, 1), (5, 3) has a fourth vertex at (1, 3): its x matches one corner and its y matches another. Connect the points with straight lines to draw the shape.'},
  {'title': 'Special points on the axes', 'body': 'Points on the x-axis have y = 0, like (5, 0). Points on the y-axis have x = 0, like (0, 5). The origin is (0, 0). In Grade 5 we use the first quadrant, where both numbers are 0 or more.'},
 ],
 'vocab': [['Coordinate grid', 'A grid made from two number lines, the x-axis and y-axis, used to locate points.'], ['x-axis', 'The horizontal number line, going across.'], ['y-axis', 'The vertical number line, going up.'], ['Origin', 'The point (0, 0) where the axes cross.'],
           ['Ordered pair', 'Two numbers (x, y) that name a point: across, then up.'], ['Coordinate', 'One number of an ordered pair.'], ['Vertex', 'A corner of a shape. Plural: vertices.']],
 'quick_check': [
  mc('Which point is 5 across and 2 up?', '(5, 2)', [('(2, 5)', 'The numbers are swapped. Across (x) comes first.'), ('(5, 5)', 'The second number is how far up: 2.')], 'Across 5, up 2 is (5, 2).'),
  mc('What are the coordinates of the origin?', '(0, 0)', [('(1, 1)', 'The axes cross at 0 on both lines.'), ('(0, 1)', 'The origin is 0 across and 0 up.')], 'The origin is (0, 0).'),
  mc('A point is at (6, 0). Where is it?', 'On the x-axis', [('On the y-axis', 'The y-coordinate is 0, so it is not up at all. It sits on the x-axis.'), ('At the origin', 'The origin is (0, 0). This point is 6 across.')], 'It is 6 across and 0 up, so it sits on the x-axis.'),
 ],
 'explore': {'heading': 'Grid lab', 'text': 'Find the treasure by its ordered pair, name a point on the map, and rebuild a rectangle from its vertices.', 'type': 'interactive', 'name': 'grid-lab', 'title': 'Grid lab', 'height': 660, 'description': 'Tap ordered pairs on a treasure map, name points and find a missing vertex.'},
 'examples': [
  {'title': 'Plot (3, 5)', 'steps': ['Start at the origin (0, 0).', 'Go across to 3 on the x-axis.', 'Go up 5 and mark the point.']},
  {'title': 'The missing corner of a rectangle', 'steps': ['The vertices are (2, 1), (6, 1) and (6, 4).', 'The bottom side runs from x = 2 to x = 6, so the left side is at x = 2.', 'The fourth vertex is at x = 2 and y = 4: (2, 4).']},
 ],
 'misconception': {'claim': '“(3, 5) and (5, 3) are the same point.”', 'why': 'They are different. (3, 5) is 3 across and 5 up. (5, 3) is 5 across and 3 up. The order tells you which number is across.'},
 'guided': {'problem': 'A rectangle has vertices at (2, 2), (7, 2) and (7, 5). Find the fourth vertex.', 'steps': [
  {'q': 'What is the x-coordinate of the fourth vertex?', 'answers': ['2'], 'hint': 'It is straight above (2, 2).', 'explain': 'The left side lines up with (2, 2), so x = 2.'},
  {'q': 'What is the y-coordinate of the fourth vertex?', 'answers': ['5'], 'hint': 'It is level with (7, 5).', 'explain': 'The top side lines up with (7, 5), so y = 5.'},
  {'q': 'What is the width of the rectangle, 7 − 2?', 'answers': ['5'], 'hint': 'Count along the bottom.', 'explain': '7 − 2 = 5 units wide.'}]},
 'practice': [
  mc('Which ordered pair names a point 4 across and 7 up?', '(4, 7)', [('(7, 4)', 'Across first: 4. Then up: 7.'), ('(4, 4)', 'The second number is 7.')], 'Across 4, up 7 is (4, 7).'),
  mc('A point is at (8, 3). How far up is it?', '3', [('8', 'The first number is across. The second is up.'), ('11', 'You added. Each number is a distance in its own direction.')], 'The second number, 3, tells how far up.'),
  mc('Which point is on the y-axis?', '(0, 6)', [('(6, 0)', 'That one is on the x-axis because y = 0.'), ('(6, 6)', 'It is 6 across, so it is off the axis.')], 'On the y-axis the x-coordinate is 0: (0, 6).'),
  mc('Three vertices of a rectangle are (1, 2), (5, 2) and (5, 6). What is the fourth?', '(1, 6)', [('(5, 1)', 'The missing corner has x = 1 and y = 6.'), ('(6, 1)', 'Match one x and one y from the others: (1, 6).')], 'Its x matches (1, 2) and its y matches (5, 6): (1, 6).'),
  mc('Which pair has the same numbers as (2, 9) but names a different point?', '(9, 2)', [('(2, 9)', 'That is the same pair.'), ('(2, 10)', 'That is also a different point, but the question asks for the pair that looks like a swap.')], '(9, 2) is 9 across and 2 up, a different point.'),
  mc('You walk from (2, 3) to (2, 7). Which way did you move?', 'Straight up 4', [('Across 4', 'The x stayed 2, so you did not move across.'), ('Up 5', '7 − 3 = 4, not 5.')], 'The y changed from 3 to 7, so you moved up 4.'),
 ],
 'connections': {'real_world': 'Maps use grids to give places an address, like B4. Video games use coordinates to place characters on the screen. Ships and planes use latitude and longitude, which are coordinates for the whole Earth. Even a seat in a theatre is an ordered pair: row and seat number.', 'think': 'Draw a map of your classroom on a grid. Give the ordered pair for your desk and for the door.'},
 'activities': [
  {'type': 'video', 'provider': 'Math with Mr. J', 'title': 'How to Plot Points on a Coordinate Plane (Quadrant 1)', 'url': 'https://www.youtube.com/watch?v=bZQkSjEzIEo', 'desc': 'A 5-minute walk-through of plotting points with positive coordinates.'},
  {'type': 'reference', 'provider': 'Mr. Polsky', 'title': 'Math Glossary', 'url': '/math/glossary.html', 'desc': 'Look up ordered pair, vertex and other math words.'}],
 'challenge': {'title': 'Coordinate pictures', 'text': 'Plot these points in order and connect them: (2, 1), (2, 5), (5, 8), (8, 5), (8, 1), (2, 1). What shape do you get? Now design your own picture and write its list of ordered pairs for a partner to plot.'},
 'grownups': 'Play a battleship-style game on graph paper, calling out ordered pairs. Remind your child: across first, then up.',
 'big_picture': {'hook': 'Two numbers can name any spot on a map, a screen or even the whole Earth.', 'question': 'How do I use an ordered pair to find and describe a point?', 'outcome': 'Plot and name points in the first quadrant, and describe the vertices of a shape.'},
 'builds': 'Ordered pairs',
 'dig_deeper': [{'title': 'Why is it called Cartesian?', 'text': 'The coordinate grid is often called the Cartesian plane, after René Descartes, who published the idea in 1637 while living in the Netherlands. Pierre de Fermat found it independently.'}],
 'video': {'provider': 'youtube', 'id': 'qcb-mcREIi0', 'title': 'Introduction to Coordinate Planes + Vocabulary | Math with Mr. J', 'channel': 'Math with Mr. J', 'minutes': 6.4, 'notice': 'This video also shows all four quadrants. In Grade 5 we only use the first one, where both numbers are zero or more.'},
 'wow_facts': {'title': 'Wait, really?', 'items': [['3rd century BC', 'is when Eratosthenes, working at the Library of Alexandria, is generally credited with inventing a system of latitude and longitude.'], ['1637', 'is when René Descartes published the idea of a coordinate grid while living in the Netherlands.'], ['1884', 'is when 25 nations met in Washington. Twenty-two agreed that Greenwich, England, would mark zero degrees of longitude.']]},
 'story': {'kicker': 'A true story', 'title': 'Addresses for the whole world', 'label': 'How people learned to give every place two numbers.', 'no_hero': True,
  'panels': [
   {'img': S('grid-1'), 'alt': 'A large map with a grid of lines hung between columns, with a red marker on a coast and two people beside it', 'title': 'Lines on a map', 'text': 'In the 3rd century BC, Eratosthenes worked at the Library of Alexandria. He is generally credited with inventing a system of latitude and longitude, lines across and up and down a map. His book on geography is lost, but later mapmakers kept the idea. About 100 years later, Hipparchus made it more exact.'},
   {'img': S('grid-2'), 'alt': 'A scholar by a window onto a canal, with a sheet of paper dotted like a grid on a desk with two coloured points', 'title': 'Descartes and the grid', 'text': 'In 1637, René Descartes, living in the Netherlands, published the idea of locating a point with two numbers measured from lines that cross. Pierre de Fermat found the idea on his own but did not publish. Today we call the grid the Cartesian plane.'},
   {'img': S('grid-3'), 'alt': 'A globe with lines of latitude and longitude next to an observatory dome and two people', 'title': 'Zero at Greenwich', 'text': 'By the 1800s, countries used different zero lines for longitude. In 1884, 25 nations sent delegates to a conference in Washington. Twenty-two agreed that the Royal Observatory at Greenwich, England, would mark zero. The Equator, 0 degrees latitude, splits Earth into north and south.'}],
  'wonder': {'title': 'Try it', 'text': 'Pick a spot on your school’s playground map, or draw one. Give its ordered pair. Can a partner find it using only your two numbers?'},
  'source': 'Wikipedia: Cartesian coordinate system; Geographic coordinate system'},
}
if __name__ == '__main__':
    p = ROOT / f'content/units/{UID}.json'; u = json.loads(p.read_text())
    ls = [l for l in u['lessons'] if l['slug'] != KEY]
    i = next(i for i, l in enumerate(ls) if l['slug'] == 'transformations'); ls.insert(i, L); u['lessons'] = ls
    for g in u['lesson_groups']:
        if 'transformations' in g['lessons']:
            g['title'] = 'Grids and moving shapes'; g['text'] = 'Locate points, then slide, flip and turn.'
            g['lessons'] = [x for x in g['lessons'] if x != KEY]; g['lessons'].insert(0, KEY)
    goal = 'I can plot and name points with ordered pairs in the first quadrant.'
    if goal not in u['goals']: u['goals'].append(goal)
    p.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n'); print('lessons', len(ls))
