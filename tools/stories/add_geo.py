#!/usr/bin/env python3
"""Add angles, nets and capacity lessons to content/units/geometry-measurement.json (idempotent). Rebuilds base first."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content_lib import *
import make_geo as G  # noqa  (rebuilds base JSON)
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
P = ROOT / 'content/units/geometry-measurement.json'; u = json.loads(P.read_text())
gstep, ex, L = G.gstep, G.ex, G.L
ang = L('angles', 'angles.svg', 'Angles and the Protractor', 'Measuring Angles with a Protractor for Grade 5: Acute, Right, Obtuse and Straight',
 'An angle measures a turn. Learn to name angles, estimate them, and measure them with a protractor.', 'Learn to measure and draw angles with a protractor, and to name acute, right, obtuse, straight and reflex angles. Interactive protractor lab for Grade 5.',
 'Measure and draw angles with a protractor and name them by size.', 'How wide is the turn?',
 [{'title': 'An angle is made by two arms', 'body': 'Two rays that share an endpoint (the vertex) make an angle. We measure how far one arm turns from the other. The unit is the degree (°).', 'visual': steps_vis('Kinds of angles', [('Acute', 'less than 90°'), ('Right', 'exactly 90°'), ('Obtuse', 'more than 90° and less than 180°'), ('Straight', 'exactly 180°')], '#7c3aed')},
  {'title': 'Use benchmarks to estimate', 'body': 'A square corner is 90°. A straight line is 180°. Half of a right angle is 45°. Before you measure, ask: is it smaller or bigger than a square corner?'},
  {'title': 'Line up the protractor', 'body': 'Put the centre of the protractor on the vertex. Line up one arm with the 0 line. Read the scale that starts at 0 on that arm. The other number on the ray is the angle on the other side.'},
  {'title': 'Check with your estimate', 'body': 'An obtuse angle must be more than 90. If your answer is 40, you read the wrong scale. Use 180 − your reading to switch.'}],
 [['Angle', 'The space between two rays that meet at a point.'], ['Vertex', 'The point where the two arms meet.'], ['Degree (°)', 'The unit for measuring angles.'], ['Protractor', 'A tool for measuring angles.'], ['Acute angle', 'An angle smaller than 90°.'], ['Obtuse angle', 'An angle bigger than 90° and smaller than 180°.']],
 [mc('Which angle is obtuse?', ['120°', '60°', '90°'], 0, 'Obtuse is more than 90° and less than 180°.', {1: '60° is acute.', 2: '90° is a right angle.'})],
 ex('Protractor lab', 'Read the angle that the green ray makes with the orange arm. Then make angles yourself.', 'protractor-lab', 'Protractor lab', 'Read it and Make it modes. Watch out for the two scales.'),
 [{'title': 'Read 125° or 55°?', 'steps': ['The orange arm is on the left, and the angle opens wide.', 'It is bigger than a square corner, so it is obtuse.', 'The obtuse reading is 125°. The 55° is the other scale.']}, {'title': 'Draw a 40° angle', 'steps': ['Draw a straight arm. Put the protractor centre on its end.', 'Line the arm up with 0 and make a mark at 40 on the same scale.', 'Join the vertex to the mark.']}],
 {'claim': '“A bigger-looking angle has longer arms, so it is bigger.”', 'why': 'The size of an angle is the amount of turn, not the length of the arms. You can draw the arms as long as you like and the angle stays the same.'},
 {'problem': 'You measure an angle. One scale says 30 and the other says 150. The angle is wider than a square corner.', 'steps': [gstep('Is the angle acute or obtuse?', ['obtuse'], 'Wider than 90°.', 'Obtuse.'), gstep('Which reading is bigger than 90°?', ['150'], 'Compare 30 and 150.', '150.'), gstep('What is the angle?', ['150', '150°'], 'It must be obtuse.', '150°.'), gstep('What do 30 and 150 add to?', ['180'], '30 + 150.', '180°: a straight line.')]},
 [mc('An angle of exactly 90° is called…', ['A right angle', 'An acute angle', 'A straight angle'], 0, 'A square corner is 90°.', {1: 'Acute is less than 90°.', 2: 'Straight is 180°.'}),
  mc('A protractor shows 35 and 145. The angle is acute. What is it?', ['35°', '145°', '180°'], 0, 'Acute means less than 90°.', {1: '145° is obtuse.', 2: 'That is a straight line.'}),
  mc('Which is the best estimate for the corner of a page?', ['90°', '45°', '180°'], 0, 'A page corner is a right angle.', {1: 'That is half a right angle.', 2: 'That is a straight line.'}),
  mc('How much more than 70° makes a straight angle?', ['110°', '20°', '90°'], 0, '180 − 70 = 110.', {1: 'That would make a right angle (90 − 70).', 2: 'That is not 180 − 70.'}),
  mc('The hands of a clock at 3:00 make an angle of…', ['90°', '30°', '180°'], 0, 'The hands form a square corner.', {1: 'That is 1 o’clock.', 2: 'That is 6:00.'}),
  mc('Think harder: why does the protractor have two scales?', ['So you can measure from either arm', 'To make it look busy', 'One scale is wrong'], 0, 'Start counting from 0 on the arm that lies on the zero line.', {1: 'Each has a purpose.', 2: 'Both are right.'})],
 {'real_world': 'Ramps, roof slopes, skateboard tricks (a 180) and clock hands all use angles. A skateboarder who turns 360° has made a full turn.', 'think': 'What angle do the hands of a clock make at 2:00? Use a protractor or the 30° per hour rule.'},
 [],
 {'title': 'Angle scavenger hunt', 'text': 'Find 6 angles at home or at school. Estimate each one first, then measure with a protractor. Sort them: acute, right or obtuse.'}, 'Angles measure a turn. Ask your child to estimate the angle between the clock hands and then check with a protractor.')
net = L('nets-of-3d-objects', 'nets-of-3d-objects.svg', 'Nets of 3-D Objects', 'Nets of 3-D Objects for Grade 5: Cubes, Prisms and Pyramids',
 'A net is a 3-D object laid out flat. Learn which flat shapes fold into a cube, a prism or a pyramid.', 'Learn faces, edges and vertices and which nets fold into cubes, prisms and pyramids. Interactive net lab for Grade 5.',
 'Describe 3-D objects by faces, edges and vertices and match nets to objects.', 'Unfold it flat',
 [{'title': 'Faces, edges and vertices', 'body': 'A face is a flat surface. An edge is where two faces meet. A vertex is a corner. A cube has 6 faces, 12 edges and 8 vertices.', 'visual': cards_vis('Cube facts', [('Faces', '6 squares'), ('Edges', '12'), ('Vertices', '8')], '#0f766e')},
  {'title': 'A net unfolds a solid', 'body': 'Cut along some edges of a box and lay it flat. The flat pattern is a net. It must stay in one piece.'},
  {'title': 'Cubes have 11 different nets', 'body': 'Some patterns of 6 squares fold into a cube. Others do not, because two squares would land on the same face.'},
  {'title': 'Look at the face shapes', 'body': 'A pyramid has triangle faces that meet at a point. A prism has two matching faces (the bases) and rectangles joining them.', 'visual': steps_vis('Solids', [('Rectangular prism', '6 rectangles'), ('Triangular prism', '2 triangles, 3 rectangles'), ('Square pyramid', '1 square, 4 triangles'), ('Triangular pyramid', '4 triangles')], '#c2410c')}],
 [['Net', 'A flat pattern that folds into a 3-D object.'], ['Face', 'A flat surface of a solid.'], ['Edge', 'Where two faces meet.'], ['Vertex', 'A corner where edges meet.'], ['Prism', 'A solid with two matching bases and rectangle sides.'], ['Pyramid', 'A solid with a base and triangle faces that meet at a point.']],
 [mc('How many faces does a cube have?', ['6', '8', '12'], 0, '6 squares.', {1: 'That is the number of vertices.', 2: 'That is the number of edges.'})],
 ex('Net lab', 'Decide if a net folds into a cube, then match nets to solids.', 'net-lab', 'Net lab', 'Cube nets and Name the solid.'),
 [{'title': 'A triangular prism', 'steps': ['2 triangles and 3 rectangles.', '5 faces, 9 edges, 6 vertices.', 'The rectangles fold around the triangle ends.']}, {'title': 'Why 5 squares in a row fail', 'steps': ['4 squares fold into a loop around the cube.', 'The 5th square lands on the 1st.', 'So the net cannot make a cube.']}],
 {'claim': '“Any 6 squares joined together make a cube net.”', 'why': 'Only 11 arrangements work. A 2 by 3 block, for example, would stack squares on top of each other when folded.'},
 {'problem': 'A net has 1 square and 4 triangles.', 'steps': [gstep('How many faces in all?', ['5'], '1 + 4.', '5.'), gstep('What kind of solid is it?', ['square pyramid', 'pyramid'], 'The triangles meet at a point.', 'A square pyramid.'), gstep('How many vertices?', ['5'], '4 on the base and 1 on top.', '5.'), gstep('How many edges?', ['8'], '4 on the base and 4 up the sides.', '8.')]},
 [mc('A net with 2 triangles and 3 rectangles folds into a…', ['Triangular prism', 'Square pyramid', 'Cube'], 0, 'Two triangle bases joined by 3 rectangles.', {1: 'A square pyramid has a square and 4 triangles.', 2: 'A cube has 6 squares.'}),
  mc('How many vertices does a rectangular prism have?', ['8', '6', '12'], 0, 'A rectangular prism has 8 corners.', {1: 'That is the number of faces.', 2: 'That is the number of edges.'}),
  mc('How many edges does a square pyramid have?', ['8', '5', '4'], 0, '4 on the base and 4 sloping up.', {1: 'That is the number of faces or vertices.', 2: 'That is just the base.'}),
  mc('Which solid has 4 triangle faces only?', ['Triangular pyramid', 'Square pyramid', 'Triangular prism'], 0, 'All four faces are triangles.', {1: 'It has a square base.', 2: 'It has rectangles.'}),
  mc('A net with 6 squares in a 2 by 3 block…', ['Cannot fold into a cube', 'Folds into a cube', 'Folds into a pyramid'], 0, 'Squares would overlap.', {1: 'Try folding it in your mind.', 2: 'Pyramids have triangles.'}),
  mc('Think harder: why do packaging designers use nets?', ['To cut one flat sheet that folds into a box', 'To make boxes harder to open', 'There is no reason'], 0, 'One flat sheet is cheap and easy to make.', {1: 'It is the opposite.', 2: 'Nets make shipping cheaper.'})],
 {'real_world': 'Cereal boxes, tents and gift boxes are all made from nets. A pizza box is a net with flaps that folds into a rectangular prism.', 'think': 'Open a cereal box flat. What shapes are the faces? How many?'},
 [],
 {'title': 'Build a box', 'text': 'Draw a net for a box on card. Cut, fold and tape it. Count the faces, edges and vertices.'}, 'Take an empty cereal box and cut it along the edges to see a net. Count the faces before and after.')
cap = L('capacity', 'capacity.svg', 'Capacity: Millilitres and Litres', 'Capacity for Grade 5: Millilitres, Litres and How They Relate to Volume',
 'Capacity is how much a container holds. Learn mL and L, and see how they connect to cubic centimetres.', 'Learn capacity in millilitres and litres, converting between them, and how 1 mL equals 1 cm³. Interactive capacity lab for Grade 5.',
 'Measure capacity in mL and L, convert between them and relate to volume.', 'How much does it hold?',
 [{'title': 'Capacity is how much a container holds', 'body': 'It is the amount of liquid (or space) a container can hold. We measure it in millilitres (mL) and litres (L).', 'visual': cards_vis('Benchmarks', [('1 mL', 'a few drops'), ('250 mL', 'a cup'), ('1 L', 'a big water bottle'), ('4 L', 'a jug of milk')], '#1464ed')},
  {'title': '1 L is 1000 mL', 'body': 'To change litres to millilitres, multiply by 1000. To change millilitres to litres, divide by 1000. 2.5 L = 2500 mL.'},
  {'title': 'Capacity and volume are partners', 'body': 'A cube that is 1 cm on every side has a volume of 1 cm³ and holds 1 mL. A cube that is 10 cm on every side has a volume of 1000 cm³ and holds 1 L.'},
  {'title': 'Find the capacity of a box', 'body': 'Volume = length × width × height, in cm³. Then 1 cm³ = 1 mL. A 10 cm by 10 cm by 5 cm container holds 500 mL, which is 0.5 L.'}],
 [['Capacity', 'How much a container can hold.'], ['Millilitre (mL)', 'A small unit of capacity. 1000 mL = 1 L.'], ['Litre (L)', 'A bigger unit of capacity.'], ['Volume', 'The space inside a solid.'], ['Cubic centimetre (cm³)', 'The volume of a 1 cm cube. Holds 1 mL.'], ['Convert', 'Change from one unit to another.']],
 [mc('How many mL are in 1 L?', ['1000', '100', '10'], 0, 'Milli means thousandth.', {1: 'That is centi.', 2: 'Too small.'})],
 ex('Capacity lab', 'Fill a tank and read the volume as cm³, mL and L. Then practise converting.', 'capacity-lab', 'Capacity lab', 'Fill and Convert modes.'),
 [{'title': 'A fish tank 40 cm by 25 cm by 20 cm', 'steps': ['Volume: 40 × 25 × 20 = 20 000 cm³.', '20 000 cm³ = 20 000 mL.', '20 000 mL ÷ 1000 = 20 L.']}, {'title': '3500 mL to L', 'steps': ['Divide by 1000.', '3500 ÷ 1000 = 3.5.', '3500 mL = 3.5 L.']}],
 {'claim': '“A litre is the same as a metre.”', 'why': 'A metre measures length. A litre measures how much a container holds (capacity). They measure different things.'},
 {'problem': 'A juice box is 6 cm long, 4 cm wide and 10 cm tall.', 'steps': [gstep('What is its volume in cm³?', ['240'], '6 × 4 × 10.', '240.'), gstep('How many mL does it hold?', ['240'], '1 cm³ = 1 mL.', '240 mL.'), gstep('How many boxes make about 1 L?', ['4'], '1000 ÷ 240 is about 4.', 'About 4 boxes.'), gstep('Is that 0.24 L?', ['yes'], '240 ÷ 1000.', 'Yes, 0.24 L.')]},
 [mc('3 L = ? mL', ['3000', '300', '30'], 0, '3 × 1000.', {1: 'That is × 100.', 2: 'That is × 10.'}),
  mc('4500 mL = ? L', ['4.5', '45', '450'], 0, '4500 ÷ 1000.', {1: 'You divided by 100.', 2: 'You divided by 10.'}),
  mc('A container has a volume of 750 cm³. How much does it hold?', ['750 mL', '75 mL', '7.5 L'], 0, '1 cm³ = 1 mL.', {1: 'That is too small by a factor of 10.', 2: 'That is too large.'}),
  mc('Which is the best estimate for a bathtub?', ['150 L', '150 mL', '15 mL'], 0, 'A bathtub holds many litres.', {1: 'That is less than a small cup.', 2: 'That is a spoon.'}),
  mc('A tank is 20 cm by 10 cm by 10 cm. Capacity in mL?', ['2000', '200', '40'], 0, '20 × 10 × 10.', {1: 'You may have used 20 × 10.', 2: 'You added the numbers.'}),
  mc('Think harder: why is 1 cm³ equal to 1 mL?', ['It is how the units were designed to fit together', 'It is a coincidence', 'It is not true'], 0, 'The litre was defined as 10 cm × 10 cm × 10 cm.', {1: 'It was designed that way.', 2: 'It is true.'})],
 {'real_world': 'Cooks use mL and L for liquids. A sports bottle holds about 750 mL. A swimming pool holds thousands of litres.', 'think': 'Find three containers at home. Which would hold more than 1 L? How could you check?'},
 [],
 {'title': 'Water bottle test', 'text': 'Measure the volume of a bottle in cm³ by measuring its sides if it is a box shape, or fill it with a measuring cup. Compare the two answers.'}, 'Capacity is how much a container holds. Use a measuring jug to compare cups, bottles and jars.')
sl = [l['slug'] for l in u['lessons']]
if 'angles' not in sl:
    i = sl.index('exploring-triangles') + 1
    u['lessons'][i:i] = [ang, net]
    j = [l['slug'] for l in u['lessons']].index('volume') + 1
    u['lessons'].insert(j, cap)
    for g in u['lesson_groups']:
        if g['title'] == 'Shapes': g['lessons'] += ['angles', 'nets-of-3d-objects']
        if g['title'] == 'Measuring': g['lessons'] += ['capacity']
    u['goals'] += ['I can measure and draw angles with a protractor.', 'I can match nets to 3-D objects.', 'I can measure capacity in mL and L.']
    u['keywords'] += ['protractor', 'angles', 'nets', 'capacity']
    u['curriculum_note'] += ' Also angles, nets of 3-D objects and capacity.'
P.write_text(json.dumps(u, ensure_ascii=False, indent=1)); print(len(u['lessons']))
