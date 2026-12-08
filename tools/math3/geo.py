import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import *
MA, MJ = 'Math Antics', 'Math with Mr. J'
MIF = lambda t, u, d: act('explanation', 'Math Is Fun', t, u, d)
DATA = {}

DATA['polygons-and-lines'] = {
 'video': video('IaoZhhx_I9s', 'Polygons', MA, 7.4,
   'Learn what makes a shape a polygon and how polygons get their names from the number of sides.',
   ['Find the rule that decides if a shape is a polygon.', 'Match the name to the number of sides: tri-, quad-, penta-, hexa-.', 'Spot the difference between regular and irregular polygons.'],
   mc('A shape has 6 straight sides. What is it called?', 'A hexagon', [('A pentagon', 'Penta- means 5. Hexa- means 6.'), ('An octagon', 'Octa- means 8, like a stop sign.')], 0, 'Hexa- means six, so a six-sided polygon is a hexagon.')),
 'true_story': story('Why do bees build hexagons?', 'For about 1,600 years, people suspected bees were brilliant mathematicians. It took until 1999 to prove it.', [
   ('About 300 CE', 'A Greek says bees “know” geometry', 'The Greek mathematician Pappus is often given credit for noticing that honeycomb cells are all six-sided. He guessed that bees choose hexagons because they hold the most honey for the least wax, with no gaps between cells.', 'Alexandria, Egypt'),
   ('The puzzle', 'Which shape wins?', 'Only three regular polygons tile a flat surface with no gaps: triangles, squares and hexagons. Of those, hexagons have the shortest total edge for the space they hold. Less wax, more honey.'),
   ('1999', 'Proved, at last', 'American mathematician Thomas Hales finally proved the “honeycomb conjecture”: no shape of equal cells uses less wall than the hexagon. Bees had it right all along.', 'University of Michigan, USA')],
   sources=['Encyclopaedia Britannica: honeycomb; Hales, T. C. (2001), “The Honeycomb Conjecture”, Discrete & Computational Geometry']),
 'wow_facts': wow(('6 sides', 'on every cell of a honeycomb. Each wall is shared by two cells.'), ('8 sides', 'make an octagon, the shape of a stop sign.'), ('5 sides', 'make a pentagon. The Pentagon building in the United States is shaped like one.')),
 'quick_check': [
   mc('Which of these is NOT a polygon?', 'A circle', [('A triangle', 'A triangle has 3 straight sides and is closed. It is a polygon.'), ('A rectangle', 'A rectangle has 4 straight sides. It is a polygon.')], 0, 'Polygons have only straight sides. A circle is curved.'),
   mc('Two lines that never meet, however far they go, are:', 'Parallel', [('Perpendicular', 'Perpendicular lines meet at a right angle.'), ('Intersecting', 'Intersecting lines cross each other.')], 0, 'Parallel lines stay the same distance apart forever, like train tracks.')],
 'activities': [MIF('Polygons', 'https://www.mathsisfun.com/geometry/polygons.html', 'Shapes with straight sides, with pictures of every kind.')],
}

DATA['exploring-triangles'] = {
 'video': video('mLeNaZcy-hE', 'Triangles', MA, 7.7,
   'Triangles come in different kinds. Watch how they are sorted by their sides and by their angles.',
   ['Find the three kinds of triangle sorted by sides.', 'Find the three kinds sorted by angles.', 'Spot what every triangle’s angles add up to.'],
   mc('A triangle has three equal sides. It is:', 'Equilateral', [('Isosceles', 'Isosceles triangles have exactly two equal sides.'), ('Scalene', 'Scalene triangles have no equal sides.')], 0, 'Equi- means equal and lateral means sides.')),
 'true_story': story('The bridge made of triangles', 'In Lethbridge, Alberta, a railway bridge nearly 100 metres tall has stood for over 110 years. The secret is the triangle.', [
   ('1907–1909', 'Building across a coulee', 'The Canadian Pacific Railway built the Lethbridge Viaduct (also called the High Level Bridge) across the Oldman River valley. Workers built it from steel in about two years.', 'Lethbridge, Alberta'),
   ('The numbers', '1,624 m long, 96 m high', 'It is about 1.6 kilometres long and 96 metres high, the largest railway structure in Canada. Trains still cross it today.'),
   ('The secret', 'Triangles do not wobble', 'Look at the steel frames: rows of triangles. A square can squash into a diamond, but a triangle cannot change shape without bending a side. That is why bridges, cranes, towers and bike frames are made of triangles.')],
   whatif=('Try it', 'Make a square and a triangle with strips and brass fasteners. Push on each. Which one stays rigid?'),
   sources=['The Canadian Encyclopedia: Lethbridge Viaduct; Wikipedia: Lethbridge Viaduct (1,624 m long, about 96 m high, built 1907 to 1909)']),
 'wow_facts': wow(('180°', 'is what the three angles of any triangle add up to, big or small.'), ('3 sides', 'is the fewest a polygon can have. There is no 2-sided polygon.'), ('4,500 years', 'ago, Egyptians built pyramids with triangular faces.')),
 'quick_check': [
   mc('Two angles in a triangle are 60° and 70°. What is the third?', '50°', [('130°', '60 + 70 = 130 is the sum of two angles. The third makes the total 180°.'), ('60°', '60 + 70 + 60 = 190, which is too much.')], 0, '180 − 60 − 70 = 50.'),
   mc('A triangle has one 90° angle. It is a:', 'Right triangle', [('Acute triangle', 'An acute triangle has all three angles less than 90°.'), ('Obtuse triangle', 'An obtuse triangle has one angle more than 90°.')], 0, '90° is a right angle, so it is a right triangle.')],
 'activities': [MIF('Triangles', 'https://www.mathsisfun.com/triangle.html', 'Every kind of triangle, with clear pictures.')],
}

DATA['angles'] = {
 'video': video('DGKwdHMiqCg', 'Angle basics', MA, 7.8,
   'Learn what an angle is and how the names acute, right, obtuse and straight describe its size.',
   ['Find the vertex and the two rays in every angle.', 'Sort the angle names by size: smallest to largest.', 'Spot where angles appear around you.'],
   mc('An angle is 130°. It is:', 'Obtuse', [('Acute', 'Acute angles are less than 90°.'), ('Right', 'A right angle is exactly 90°.')], 0, 'Between 90° and 180° is obtuse.')),
 'true_story': story('Why does a circle have 360 degrees?', 'Why not 100 or 10? The answer goes back to ancient Babylon.', [
   ('About 4,000 years ago', 'Babylon counts in 60s', 'The Babylonians used a number system based on 60. We still use it for 60 seconds in a minute and 60 minutes in an hour.', 'Babylon (now Iraq)'),
   ('The sky', 'A year is about 360 days (nearly)', 'Historians think they noticed that the Sun’s path across the sky took about 360 days to go around once. Dividing a circle into 360 parts, one for each day, made sense.'),
   ('Why it stuck', '360 divides almost evenly', '360 can be divided by 2, 3, 4, 5, 6, 8, 9, 10, 12 and many more. That makes angles easy to split. Historians are not certain about the story, but 360 stuck for thousands of years.')],
   sources=['Encyclopaedia Britannica: degree (angle); historians’ explanations differ, so the “360 days” reason is a likely guess, not a proven fact']),
 'wow_facts': wow(('about 4°', 'is how much the Leaning Tower of Pisa tilts today after engineers worked on it. It used to lean more than 5°.'), ('90°', 'is the angle at a corner of this page: a right angle.'), ('360°', 'is one full turn. If you turn all the way around, you turn 360°.')),
 'quick_check': [
   mc('How many degrees are in a straight line?', '180°', [('90°', '90° is a quarter turn, like the corner of a page.'), ('360°', '360° is a full turn.')], 0, 'A straight angle is a half turn: 180°.'),
   mc('A clock’s hands at 3:00 make an angle of:', '90°', [('30°', '30° is the angle between two hour marks, such as 12 and 1.'), ('180°', '180° is a straight line, like at 6:00.')], 0, 'At 3:00 the hands make a right angle, 90°.')],
 'activities': [MIF('Angles', 'https://www.mathsisfun.com/angles.html', 'Acute, obtuse, straight and right angles with pictures.')],
}

DATA['nets-of-3d-objects'] = {
 'video': video('s7GrS0b3FRw', 'Nets of 3D shapes explained', 'Minity Maths', 3.2,
   'See how a flat shape can fold up into a 3D object.',
   ['Count the faces in each net before it folds.', 'Find which nets fold into a cube.', 'Notice the edges that meet when the net folds.'],
   mc('A net folds into a cube. How many square faces does it have?', '6', [('4', 'A cube has top, bottom and four sides. That is 6.'), ('8', 'A cube has 8 vertices but 6 faces.')], 0, 'A cube has 6 faces, so its net has 6 squares.')),
 'true_story': story('The artist who printed early nets', 'In 1525, a famous German artist printed some of the earliest nets of 3D shapes.', [
   ('1525', 'Dürer’s book', 'Albrecht Dürer, famous for his engravings, published a book about measuring and drawing. In it he printed some of the earliest nets of 3D solids: flat shapes that fold up into polyhedrons.', 'Nuremberg, Germany'),
   ('Why a net?', 'Craftsmen needed patterns', 'A net is a pattern. Sculptors, builders and papermakers could cut it flat from a sheet and fold it up into a 3D shape.'),
   ('Today', 'Every box starts as a net', 'The cereal box in your kitchen began as a flat cut-out. Factories print it flat, then fold and glue it. Designers choose a net that wastes the least cardboard.')],
   whatif=('Design it', 'Draw a net for a cube with 3 cm sides. Cut it out and fold it. How many different cube nets can you find? (There are 11.)'),
   sources=['Wikipedia: Net (polyhedron) (Dürer, Underweysung der Messung, 1525, is an early example); a cube has exactly 11 different nets']),
 'wow_facts': wow(('11', 'different nets fold into a cube. Can you find them all?'), ('2D → 3D', 'is the trick of every flat-pack furniture box and every origami crane.'), ('6 faces', 'on a cube, a rectangular prism, and every dice you roll.')),
 'quick_check': [
   mc('Which 3D shape has a net of 4 triangles?', 'Triangular pyramid (tetrahedron)', [('Cube', 'A cube’s net has 6 squares.'), ('Cylinder', 'A cylinder’s net has 2 circles and 1 rectangle.')], 0, 'A tetrahedron has 4 triangular faces.'),
   mc('A net has 2 circles and 1 rectangle. It folds into a:', 'Cylinder', [('Cone', 'A cone’s net has 1 circle and a curved sector.'), ('Sphere', 'A sphere has no flat net. It is round everywhere.')], 0, 'The rectangle wraps around to make the side, and the circles are the ends.')],
 'activities': [MIF('Polyhedra', 'https://www.mathsisfun.com/geometry/polyhedron.html', 'Faces, edges and corners of 3D shapes.')],
}

DATA['perimeter'] = {
 'video': video('dlHyZ1Hme1s', 'Finding the perimeter', MJ, 6.8,
   'Perimeter is the distance all the way around a shape. Watch how the sides are added.',
   ['Find the sides the teacher adds, and the ones that are already given.', 'Notice the unit on the answer.', 'See how a rectangle’s perimeter can use a shortcut.'],
   mc('A rectangle is 7 cm long and 3 cm wide. What is its perimeter?', '20 cm', [('21 cm', '21 is the area (7 × 3). Perimeter adds all four sides.'), ('10 cm', 'You added only one length and one width. Add all four sides: 7 + 3 + 7 + 3.')], 0, '7 + 3 + 7 + 3 = 20 cm.')),
 'true_story': story('The longer you measure, the longer the coast gets', 'Canada has the longest coastline of any country. But how long is it? It depends on your ruler.', [
   ('200 000 km or more', 'Canada’s coastline', 'Canada has the longest coastline of any country, counting all its islands and inlets. Estimates run from about 200,000 km to more than 260,000 km, which is five or six times around the Earth. Even the experts do not agree, and the next beat shows why.', 'Canada'),
   ('The puzzle', 'A shorter ruler gives a longer coast', 'Imagine measuring a jagged coast with a 100 km ruler, then a 1 km ruler. The small ruler follows every bay and inlet, so the coast gets longer. A 1 cm ruler would make it longer still.'),
   ('The name', 'The coastline paradox', 'Scientist Lewis Fry Richardson noticed this in the 1950s. Later, Benoit Mandelbrot wrote a famous 1967 paper called “How Long Is the Coast of Britain?”. The idea led to the maths of fractals.')],
   sources=['Wikipedia: List of countries by length of coastline (World Resources Institute about 265,500 km; CIA World Factbook about 202,100 km)', 'Mandelbrot, B. (1967), Science: How Long Is the Coast of Britain?']),
 'wow_facts': wow(('4 sides', 'to add for any rectangle: or 2 × (length + width).'), ('5 to 6 times', 'around the Earth is how long Canada’s coastline is, depending on who measures.'), ('40 000 km', 'is how far it is around the Earth at the equator. That is a perimeter, too!')),
 'quick_check': [
   mc('A square has a perimeter of 24 cm. How long is each side?', '6 cm', [('12 cm', '12 × 4 = 48. Try dividing 24 by 4.'), ('8 cm', '8 × 4 = 32, which is too big.')], 0, '24 ÷ 4 = 6 cm.'),
   mc('A garden is 8 m long and 3 m wide. How much fence goes all the way round?', '22 m', [('24 m', '24 is the area. Fence goes around the edge: 8 + 3 + 8 + 3.'), ('11 m', 'That is one length plus one width. The fence goes all the way around.')], 1, '8 + 3 + 8 + 3 = 22 m.')],
 'activities': [MIF('Area of plane shapes', 'https://www.mathsisfun.com/area.html', 'Area and perimeter of many shapes, with pictures.')],
}

DATA['area'] = {
 'video': video('_ejDO6aPPzU', 'How to find the area of rectangles and squares', MJ, 7.0,
   'Area is how many squares cover a shape. Watch how multiplying length by width counts them for you.',
   ['See the square units covering a rectangle.', 'Find the multiplication shortcut.', 'Notice the unit on the answer: square centimetres, square metres.'],
   mc('A rectangle is 9 m by 4 m. What is its area?', '36 m²', [('26 m²', '26 is the perimeter (9 + 4 + 9 + 4). Area multiplies.'), ('13 m²', 'You added 9 + 4. Area is 9 × 4.')], 0, '9 × 4 = 36 square metres.')),
 'true_story': story('A national park bigger than a country', 'Wood Buffalo National Park, in northern Alberta and the Northwest Territories, is huge.', [
   ('about 44 800 km²', 'Bigger than Switzerland', 'Wood Buffalo is Canada’s largest national park. Its area is about 44,800 square kilometres. Switzerland is about 41,285 square kilometres, so the park is bigger than the whole country of Switzerland.', 'Alberta and Northwest Territories'),
   ('Why it matters', 'Home to giants', 'It has one of the world’s largest herds of free-roaming wood bison, and it is the natural nesting place of the last wild, migrating whooping cranes. In 1983 it became a World Heritage Site.'),
   ('The skill', 'Area measures covering', 'Area tells you how much space a flat shape covers. A field might be measured in square metres, a park in square kilometres. 1 square kilometre is a square 1 km on each side.')],
   whatif=('Estimate it', 'How many football fields (about 7 000 m² each) would fit in 1 km²? Estimate: 1 000 000 ÷ 7 000.'),
   sources=['The Canadian Encyclopedia: Wood Buffalo National Park (about 44,800 km², World Heritage Site 1983); Switzerland’s area: Swiss Federal Statistical Office']),
 'wow_facts': wow(('1 km²', 'is the same as 1 000 000 m².'), ('9.98 million km²', 'is Canada’s total area. It is the second-biggest country on Earth by total area.'), ('2D', 'Area is two-dimensional: length times width. Length is 1D, and volume is 3D.')),
 'quick_check': [
   mc('How many square centimetres are in a 5 cm × 5 cm square?', '25', [('20', '20 is the perimeter. Area is 5 × 5.'), ('10', '5 + 5 = 10 is not an area.')], 0, '5 × 5 = 25 square centimetres.'),
   mc('A rectangle has an area of 48 m² and a width of 6 m. How long is it?', '8 m', [('42 m', 'Do not subtract. Area ÷ width = length.'), ('288 m', '48 × 6 = 288 is multiplying. Divide instead.')], 0, '48 ÷ 6 = 8 m.')],
 'activities': [MIF('Area of plane shapes', 'https://www.mathsisfun.com/area.html', 'Area formulas for many shapes, with pictures.')],
}

DATA['volume'] = {
 'video': video('By7sVb2IhFs', 'Volume of rectangular prisms', MJ, 5.8,
   'Volume is the number of cubes that fill a box. Watch how layers of cubes make the formula.',
   ['See one layer of cubes, then count the layers.', 'Find the three numbers that are multiplied.', 'Notice the unit on the answer: cubic centimetres.'],
   mc('A box is 4 cm long, 3 cm wide and 2 cm tall. What is its volume?', '24 cm³', [('9 cm³', '4 + 3 + 2 = 9. Volume multiplies the three sides.'), ('12 cm³', '4 × 3 = 12 is one layer. Multiply by the 2 layers.')], 0, '4 × 3 × 2 = 24 cubic centimetres.')),
 'true_story': story('The king’s crown and the overflowing bath', 'A famous story says a bath gave a Greek scientist the answer to a royal puzzle.', [
   ('About 250 BCE', 'Is the crown pure gold?', 'The king of Syracuse had a new crown made. He suspected the goldsmith had mixed in cheaper silver. He asked Archimedes to find out without damaging the crown.', 'Syracuse, Sicily'),
   ('Eureka!', 'The water rose', 'The story says that Archimedes stepped into a full bath and water spilled over. He realized that the water that spilled out had the same volume as his body. He supposedly ran through the streets shouting “Eureka!” (“I have found it!”).'),
   ('The method', 'Measure by displacement', 'Gold is heavier than silver, so a gold crown of the same weight takes up less space. Compare the water a crown moves with the water a lump of pure gold moves. The story is a legend, but the idea is real and we still use it to find volumes of odd-shaped objects.')],
   whatif=('Try it', 'Drop a toy into a measuring cup of water. How much does the water level rise? That rise is the toy’s volume.'),
   sources=['Told by the Roman writer Vitruvius more than 100 years later; historians think the details are a legend. The idea (displacement) is real.']),
 'wow_facts': wow(('2 500 m³', 'is the volume of an Olympic swimming pool (50 m × 25 m × 2 m), about 2 500 000 litres.'), ('1 000 cm³', 'is 1 litre. A 10 cm cube holds exactly one litre.'), ('about 2.6 million m³', 'is the volume of the Great Pyramid of Giza.')),
 'quick_check': [
   mc('Which unit measures volume?', 'cubic centimetres (cm³)', [('square centimetres (cm²)', 'Square units measure area, covering a flat surface.'), ('centimetres (cm)', 'Centimetres measure length.')], 0, 'Volume is the space inside a 3D shape, counted in cubes.'),
   mc('A cube has sides of 5 cm. What is its volume?', '125 cm³', [('15 cm³', '5 + 5 + 5 = 15 is not volume. Multiply 5 × 5 × 5.'), ('25 cm³', '5 × 5 is one layer. There are 5 layers.')], 0, '5 × 5 × 5 = 125 cubic centimetres.')],
 'activities': [MIF('Volume', 'https://www.mathsisfun.com/geometry/volume.html', 'How much space is inside a 3D shape.')],
}

DATA['capacity'] = {
 'video': video('tUFRbPtze8A', 'Capacity: millilitres and litres', 'Amazesphere Kids', 3.9,
   'Capacity is how much a container holds. Watch the sizes of a millilitre and a litre.',
   ['Find things that hold about 1 litre.', 'Find things measured in millilitres.', 'Note how many millilitres fit in one litre.'],
   mc('How many millilitres are in 2 litres?', '2 000 mL', [('200 mL', '1 L is 1 000 mL, so 2 L is 2 000 mL.'), ('20 mL', 'A litre is much bigger than 10 millilitres.')], 0, '1 L = 1 000 mL, so 2 L = 2 000 mL.')),
 'true_story': story('The airplane that ran out of fuel, and the bad conversion', 'In 1983, a brand new Air Canada jet glided to a landing at a racetrack in Manitoba. A units mix-up put it there.', [
   ('July 23, 1983', 'Both engines stop', 'Air Canada Flight 143, a Boeing 767, was flying from Montreal to Edmonton. Over northern Ontario, both engines stopped at about 12 000 metres. The plane had run out of fuel. There were 61 passengers and 8 crew on board.', 'Over Ontario'),
   ('The mistake', 'Pounds, not kilograms', 'Fuel is measured by mass. Crews had to convert litres to kilograms, but they used a number for pounds. The plane took less than half the fuel it needed.'),
   ('The landing', 'Gliding into Gimli', 'Captain Bob Pearson was an experienced glider pilot. First Officer Maurice Quintal knew Gimli from his air force days. Together they glided the jet to the old air force base there, which was being used for a car race that day. Everyone survived. The plane became known as the Gimli Glider.', 'Gimli, Manitoba')],
   whatif=('The lesson', 'When you measure capacity, always write the unit and double-check conversions. 1 L = 1 000 mL. A mistake in units can be a really big mistake.'),
   sources=['Transportation Safety Board of Canada and The Canadian Encyclopedia: Gimli Glider']),
 'wow_facts': wow(('1 L', 'of water has a mass of 1 kg. That connects capacity and mass in the metric system.'), ('5 mL', 'is one teaspoon. 15 mL is one tablespoon.'), ('250 mL', 'is one cup, in many recipes.')),
 'quick_check': [
   mc('Which is the best estimate for the capacity of a juice box?', '250 mL', [('250 L', '250 L would fill a bathtub.'), ('2 mL', '2 mL is less than half a teaspoon.')], 0, 'A juice box holds about 200 to 250 millilitres.'),
   mc('A jug holds 3.5 L. How many millilitres is that?', '3 500 mL', [('350 mL', 'Multiply by 1 000 to change litres into millilitres.'), ('35 mL', 'That is far too small. 1 L is 1 000 mL.')], 0, '3.5 × 1 000 = 3 500 mL.')],
 'activities': [MIF('Volume', 'https://www.mathsisfun.com/geometry/volume.html', 'How much space is inside a 3D shape.')],
}

DATA['transformations'] = {
 'video': video('YD3HIMUae_4', 'Translations, reflections and rotations', 'Math Defined', 4.1,
   'Watch how a shape can slide, flip and turn without changing its size.',
   ['Find the move that is a slide, a flip and a turn.', 'Check: does the shape change size in any of them?', 'Say the direction of each translation.'],
   mc('A shape is flipped over a line. This is a:', 'Reflection', [('Translation', 'A translation slides the shape without flipping.'), ('Rotation', 'A rotation turns the shape around a point.')], 0, 'A flip over a line is a reflection.')),
 'true_story': story('The artist who copied a palace', 'M.C. Escher visited a palace in Spain twice, and the patterns changed his art forever.', [
   ('1922 and 1936', 'Escher at the Alhambra', 'Dutch artist M.C. Escher visited the Alhambra, a 14th-century palace in Granada, Spain. Its walls are covered in tiles that repeat with no gaps and no overlaps.', 'Granada, Spain'),
   ('The method', 'Slide, flip and turn', 'Escher copied the tile patterns for days. Then he began changing the shapes into lizards, birds and fish. Each animal tile can slide (translate), flip (reflect) or turn (rotate) to fit next to its neighbours.'),
   ('The result', 'Art made of transformations', 'A pattern like this is a tessellation. Escher’s tessellations are famous all over the world. Every one is built from the three moves you are learning.')],
   whatif=('Make one', 'Cut a notch from one side of a square and tape it to the opposite side. Trace the new shape again and again. You just made a tessellation.'),
   sources=['Escher Museum, The Hague; Encyclopaedia Britannica: M.C. Escher']),
 'wow_facts': wow(('3 moves', 'slide, flip and turn are enough to make any tessellation pattern.'), ('regular hexagons', 'tessellate. So do squares and equilateral triangles, but regular pentagons do not.'), ('0 changes', 'in size or shape. A slide, a flip or a turn moves a shape but does not stretch it.')),
 'quick_check': [
   mc('A shape moves 3 units right and 2 units up without turning. This is a:', 'Translation', [('Reflection', 'A reflection flips the shape.'), ('Rotation', 'A rotation turns the shape.')], 0, 'Sliding is a translation.'),
   mc('Which letter looks the same after a 180° rotation?', 'N', [('E', 'E turned upside down looks different.'), ('L', 'L turned upside down looks different.')], 0, 'N has rotational symmetry. It looks the same upside down.')],
 'activities': [MIF('Transformations', 'https://www.mathsisfun.com/geometry/transformations.html', 'Slide, flip and turn, with moving pictures.')],
}
DATA['_hub'] = {
 'hub_video': video('Ux_kLd7qAcY', 'Shapes!', 'Scratch Garden', 7.9,
   'A tour of the shapes around us, flat and solid, and the words we use to describe them.',
   ['Count how many different shapes you can name.', 'Listen for words about sides, corners and faces.', 'Spot a shape in the room around you.']),
}

if __name__ == '__main__':
    apply('geometry-measurement', DATA)
