"""Adds the Static Electricity lesson (lesson 2) to the Energy Resources unit and renumbers the rest.
Run: python3 tools/science/static_lesson.py   (idempotent)"""
import json, re, random
U = 'content/units/energy-resources.json'
d = json.load(open(U))
if any(l['slug'] == 'static-electricity' for l in d['lessons']):
    raise SystemExit('already added')

# ---- card art (dark 480x220 scene, code-drawn) ----
random.seed(7)
stars = ''.join(f'<circle cx="{random.uniform(5,475):.1f}" cy="{random.uniform(5,120):.1f}" r="{random.uniform(.6,1.6):.2f}" fill="#fff" fill-opacity="{random.uniform(.3,.9):.2f}"/>' for _ in range(40))
def minus(x, y, r=7):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3b82f6" stroke="#fff" stroke-width="1.5"/><rect x="{x-r/2}" y="{y-1.2}" width="{r}" height="2.4" fill="#fff"/>'
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs>'
 '<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07162b"/><stop offset="1" stop-color="#16335c"/></linearGradient>'
 '<radialGradient id="g" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#a78bfa" stop-opacity=".4"/><stop offset="1" stop-color="#a78bfa" stop-opacity="0"/></radialGradient></defs>'
 '<rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>' + stars +
 '<rect x="300" y="0" width="180" height="220" fill="#1e3a66"/><rect x="0" y="190" width="480" height="30" fill="#0b1f3a"/>'
 + ''.join(f'<circle cx="{328+(k%2)*22}" cy="{40+k*34}" r="11" fill="#27466f" stroke="#5b7fb0" stroke-width="2"/><circle cx="{328+(k%2)*22}" cy="{40+k*34}" r="3.5" fill="#f87171"/><circle cx="{346+(k%2)*22}" cy="{40+k*34}" r="3.5" fill="#60a5fa"/>' for k in range(5))
 + '<ellipse cx="262" cy="104" rx="52" ry="66" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/><ellipse cx="246" cy="76" rx="11" ry="18" fill="#fff" fill-opacity=".3"/><path d="M256 169l6 11l6-11z" fill="#ef4444"/>'
 + minus(236, 104) + minus(266, 78) + minus(282, 112) + minus(250, 134) + minus(274, 142) + minus(240, 80)
 + '<rect x="40" y="96" width="92" height="94" rx="18" fill="#f59e0b"/><rect x="40" y="124" width="92" height="10" fill="#d97706"/><rect x="40" y="152" width="92" height="10" fill="#d97706"/>'
 + ''.join(f'<circle cx="{58+i*26}" cy="{110+j*28}" r="6" fill="#ef4444" stroke="#fff" stroke-width="1.3"/><rect x="{58+i*26-3}" y="{110+j*28-1}" width="6" height="2" fill="#fff"/><rect x="{58+i*26-1}" y="{110+j*28-3}" width="2" height="6" fill="#fff"/>' for i in range(3) for j in range(2))
 + '<path d="M188 40l-14 24h12l-10 26" fill="none" stroke="#fde047" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
open('site/assets/units/energy-resources/lesson-static.svg', 'w').write(svg)

NEG = '<b style="color:#2563eb">−</b>'
POS = '<b style="color:#dc2626">+</b>'
atom_svg = ('<svg viewBox="0 0 620 230" width="620" role="img" aria-label="Rubbing a balloon on wool moves electrons to the balloon. The balloon ends up with extra negative charges and the wool with extra positive charges. A neutral wall is attracted because its charges shift." font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif" xmlns="http://www.w3.org/2000/svg">'
 '<rect width="620" height="230" rx="14" fill="#f1f6fc"/>'
 '<text x="100" y="28" text-anchor="middle" font-size="14" font-weight="800" fill="#0f1f33">1. Before: neutral</text>'
 '<rect x="30" y="50" width="70" height="120" rx="12" fill="#f59e0b"/><ellipse cx="150" cy="105" rx="30" ry="40" fill="#fca5a5" stroke="#b91c1c" stroke-width="2"/>'
 '<text x="65" y="115" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">wool</text>'
 '<text x="310" y="28" text-anchor="middle" font-size="14" font-weight="800" fill="#0f1f33">2. Rub: electrons move</text>'
 '<rect x="240" y="50" width="70" height="120" rx="12" fill="#f59e0b"/><ellipse cx="370" cy="105" rx="34" ry="44" fill="#fca5a5" stroke="#b91c1c" stroke-width="2"/>'
 '<path d="M312 90h18" stroke="#2563eb" stroke-width="3" marker-end="url(#a)"/><path d="M312 110h18M312 130h18" stroke="#2563eb" stroke-width="3"/>'
 '<text x="310" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="#2563eb">electrons →</text>'
 '<text x="520" y="28" text-anchor="middle" font-size="14" font-weight="800" fill="#0f1f33">3. After: charged</text>'
 '<rect x="440" y="50" width="70" height="120" rx="12" fill="#f59e0b"/><ellipse cx="570" cy="105" rx="30" ry="40" fill="#fca5a5" stroke="#b91c1c" stroke-width="2"/>'
 '<text x="475" y="116" text-anchor="middle" font-size="22" font-weight="800" fill="#fff">+ +</text><text x="570" y="112" text-anchor="middle" font-size="22" font-weight="800" fill="#1d4ed8">− −</text>'
 '<text x="475" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#dc2626">extra +</text><text x="570" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#2563eb">extra −</text></svg>')

lesson = {
 "slug": "static-electricity",
 "card": "assets/units/energy-resources/lesson-static.svg",
 "title": "Static Electricity",
 "nav_title": "Static electricity",
 "intro": "Why does a balloon stick to the wall, and why does your hair stand up? Rub, charge and find out what the charges are doing.",
 "description": "Grade 5 science: static electricity, electric charge, how rubbing moves electrons, why like charges repel and opposite charges attract, and lightning, with a static electricity lab.",
 "teaches": "Explain how rubbing makes static charge, use the rule that like charges repel and opposite charges attract, and explain static sparks and lightning.",
 "learn_heading": "What makes static electricity?",
 "learn": [
  {"title": "Everything is made of tiny charges", "body": "Atoms hold tiny positive charges and tiny negative charges called electrons. Usually the two kinds are balanced, so an object is neutral. Static electricity means the charges got out of balance, so there is extra charge sitting still on an object. That is why it is called static: it stays in one place."},
  {"title": "Rubbing moves electrons", "body": "When you rub a balloon on wool, electrons jump from the wool to the balloon. The balloon ends up with extra negative charge. The wool is missing electrons, so it ends up with extra positive charge. Nothing new is made. The charges only moved.", "visual": atom_svg},
  {"title": "Push or pull?", "body": "Charges follow one big rule. Like charges repel: two negatives push apart, and two positives push apart. Opposite charges attract: a negative and a positive pull together. A charged object can even pull on a neutral one, because the neutral object's charges shift a little. That is why a charged balloon sticks to a wall."},
  {"title": "Sparks and lightning", "body": "Charge can build up until it jumps through the air as a spark. That is the little shock from a doorknob on a dry winter day. Dry air lets charge build up more than damp air does. Lightning is the same thing on a giant scale: a huge spark between a cloud and the ground, or between clouds. It heats the air around it to about 30,000 °C."},
  {"title": "Staying safe", "body": "A tiny static shock is harmless, but lightning is dangerous. When thunder roars, go indoors. Never fly kites or play near power lines. Static is different from the electricity in wall outlets, which is never safe to touch."}
 ],
 "quick_check": [
  {"q": "Rubbing a balloon on wool gives the balloon a…", "choices": ["negative charge", "positive charge", "no charge"], "answer": 0, "explain": "Electrons move onto the balloon, so it gets extra negative charge.", "feedback": [None, "The wool is left with extra positive charge. The balloon gains electrons.", "Rubbing moves charge, so the balloon is no longer neutral."]},
  {"q": "Two balloons with the same kind of charge will…", "choices": ["push apart", "pull together", "do nothing"], "answer": 0, "explain": "Like charges repel.", "feedback": [None, "Opposite charges attract. These are the same.", "Charges push or pull whenever they are close enough."]}
 ],
 "vocab": [
  ["Static electricity", "Extra electric charge that stays on an object instead of flowing."],
  ["Electric charge", "A property of tiny particles. It can be positive or negative."],
  ["Electron", "A tiny particle with negative charge. Electrons can move from one object to another.", "ee-LEK-tron"],
  ["Neutral", "Having equal amounts of positive and negative charge."],
  ["Repel", "To push apart."],
  ["Attract", "To pull together."],
  ["Friction", "Rubbing between two things that touch."],
  ["Lightning", "A huge static spark between a cloud and the ground or between clouds."]
 ],
 "explore": {"heading": "Static Electricity Lab", "type": "interactive", "name": "static-lab", "title": "Static Electricity Lab: rub, stick, push and pull", "height": 600,
   "text": "Rub a balloon on a sweater and watch the charges. See why it sticks to the wall, test two balloons for push or pull, and make paper bits jump to a comb.",
   "description": "Three short experiments. Each one shows what the charges are doing."},
 "examples": [
  {"title": "Why does a balloon stick to a wall?", "steps": ["Rubbing gives the balloon extra negative charge.", "The negative charges push the wall's electrons away a tiny bit, so the wall's surface near the balloon is positive.", "Opposite charges attract, and the pull is stronger than the balloon's weight, so it sticks."]},
  {"title": "Why do I get a shock from a doorknob?", "steps": ["Walking on carpet rubs electrons onto you, so you build up extra charge.", "The metal doorknob lets that charge move.", "The charge jumps across the gap as a tiny spark. You feel it as a zap."]}
 ],
 "misconception": {"claim": "\"Rubbing makes electricity out of nothing.\"", "why": "Rubbing does not create charge. It moves electrons from one material to the other. One object gains extra negative charge, and the other is left with extra positive charge."},
 "guided": {"problem": "You rub a plastic comb on wool. The comb picks up electrons.", "steps": [
  {"q": "What charge does the comb have now? (positive or negative)", "answers": ["negative"], "hint": "Electrons are negative.", "explain": "The comb gained electrons, so it is negative."},
  {"q": "What charge does the wool have now? (positive or negative)", "answers": ["positive"], "hint": "The wool lost electrons.", "explain": "Losing electrons leaves the wool positive."},
  {"q": "Will the comb and the wool attract or repel? (attract or repel)", "answers": ["attract"], "hint": "They have opposite charges.", "explain": "Opposite charges attract."}]},
 "practice": [
  {"q": "What moves when you rub a balloon on your hair?", "choices": ["Electrons", "Whole atoms", "Light", "Magnets"], "answer": 0, "explain": "Electrons are the tiny charges that move.", "feedback": [None, "Atoms stay in place. Only electrons move.", "Light is not involved.", "Magnets are a different thing."]},
  {"q": "Two positive objects are brought close together. They…", "choices": ["repel", "attract", "become neutral", "make light"], "answer": 0, "explain": "Like charges repel.", "feedback": [None, "Opposite charges attract.", "They keep their charge.", "Nothing lights up."]},
  {"q": "Why is it called static electricity?", "choices": ["The charge stays in one place", "It makes a loud sound", "It only works on wool", "It is very slow"], "answer": 0, "explain": "Static means staying still.", "feedback": [None, "The name is about staying still, not sound.", "Many materials can be charged.", "Speed is not the reason."]},
  {"q": "A charged comb picks up bits of neutral paper because…", "choices": ["the paper's charges shift, so it is pulled", "paper is magnetic", "the comb is sticky", "paper has no charges"], "answer": 0, "explain": "A neutral object's charges can shift, so a charged object can pull on it.", "feedback": [None, "Paper is not magnetic.", "It is not glue. Charge does the pulling.", "Paper has charges. They are just balanced."]},
  {"q": "Lightning is…", "choices": ["a giant static spark", "a kind of battery", "a magnet in the sky", "only heat"], "answer": 0, "explain": "Charge builds up in the clouds and jumps as a spark.", "feedback": [None, "A battery is a different way to push charge.", "It is not a magnet.", "It makes light, heat and sound."]},
  {"q": "Which day is best for a static shock from a doorknob?", "choices": ["A cold, dry day", "A rainy day", "A foggy day", "A humid day"], "answer": 0, "explain": "Dry air lets charge build up.", "feedback": [None, "Damp air lets charge leak away.", "Fog means damp air.", "Humid air lets charge leak away."]}
 ],
 "connections": {"real_world": "Alberta winters are cold and dry, so doorknob zaps are common. Lightning storms happen on warm summer afternoons. Airplane and fuel-truck crews use ground wires to carry extra charge safely away so that no spark jumps near fuel.", "think": "Why might touching a metal object first, instead of the carpet, help drain static charge safely?"},
 "challenge": {"title": "Go further: the static detective", "text": "With an adult, test which materials charge best.", "steps": ["Rub a balloon on three different materials: wool, cotton and plastic bag.", "Hold it near tiny paper bits each time.", "Count how many bits jump. Record your results in a table.", "Which material gave the most charge? Fair test tip: rub the same number of times each time."]},
 "activities": [
  {"type": "interactive", "provider": "PhET Interactive Simulations", "title": "PhET: Balloons and Static Electricity", "url": "https://phet.colorado.edu/", "desc": "Search for \"Balloons and Static Electricity\" to rub a virtual balloon on a sweater and watch the charges move. Free, from the University of Colorado."},
  {"type": "website", "provider": "NASA Science for Kids", "title": "NASA Science for Kids", "url": "https://science.nasa.gov/kids/", "desc": "Kid-friendly articles and videos about Earth, energy and space."}
 ],
 "grownups": "This lesson is about static charge. A balloon, a plastic comb and a wool sweater are all you need. Try it on a dry day. Ask: what is moving when you rub the balloon, and why does it stick to the wall?",
 "path": "science/energy-resources/static-electricity.html",
 "big_picture": {"hook": "Rub a balloon on your hair and it sticks to the wall. Nothing glues it. Tiny invisible charges are doing the work.", "question": "What is static electricity and what do the charges do?", "outcome": "Explain how rubbing makes static charge and use the rule that like charges repel and opposite charges attract.", "know": ["Everything is made of tiny particles (Matter & Particles unit).", "Energy can change from one form to another (lesson 1)."], "fits": "Lesson 2 of 6. It starts with charge that stays still, before lesson 3 shows charge that flows."},
 "builds": "Rubbing moves electrons, and charges push or pull",
 "dig_deeper": [{"title": "Why does the word electric come from amber?", "text": "The ancient Greek word for amber was elektron. Rubbed amber picks up feathers and bits of cloth, and that is where our words electric and electricity come from."}],
 "true_story": {"title": "The stone that picked up feathers", "dek": "The word electricity comes from a rubbed gemstone.", "beats": [
   {"when": "About 600 BCE", "title": "A strange gemstone", "text": "In ancient Greece, thinkers noticed that amber, the hard golden resin from trees, could pick up light things like feathers after it was rubbed. Thales of Miletus is one of the thinkers linked to these observations.", "where": "Miletus, Greece"},
   {"when": "Long ago", "title": "A name from amber", "text": "The Greek word for amber was elektron. Much later, scholars used a new Latin word, electricus, meaning like amber, for this power to attract after rubbing. English words electric and electricity grew from it."},
   {"when": "Today", "title": "Same idea, bigger scale", "text": "Rubbing moves electrons, and charged objects push or pull. When charge builds up in a storm cloud, it jumps as lightning, a giant static spark that heats the air to about 30,000 °C."}
 ], "whatif": {"title": "Test it yourself", "text": "Rub a plastic comb on wool and hold it above tiny paper bits. How is a comb like amber? Why do you think it is harder to do on a damp day?"}, "sources": ["Wikipedia, \"Electricity\" and \"Static electricity\"", "Wikipedia, \"Lightning\""]},
 "wow_facts": {"items": [["30,000 °C", "is how hot the air around a lightning bolt gets, more than five times hotter than the surface of the Sun."], ["Elektron", "is the ancient Greek word for amber. Our word electricity comes from it."], ["3,000 V", "is about the smallest static charge a person can feel. Walking on carpet can build up thousands of volts."], ["Electrons", "move when you rub. Nothing new is made. Charges only change places."]]}
}
# videos: none verified yet, so no video key.

for i, l in enumerate(d['lessons']):
    bp = l.get('big_picture')
    if bp and 'fits' in bp:
        n = i + 1
        bp['fits'] = re.sub(r'Lesson \d of 5', f'Lesson {n if n==1 else n+1} of 6', bp['fits'])
d['lessons'].insert(1, lesson)
d['description'] = d['description'].replace('electric circuits', 'static electricity, electric circuits').replace('Five interactive labs', 'Six interactive labs')
d['intro'] = d['intro'].replace('Five hands-on labs', 'Six hands-on labs').replace('build circuits', 'rub balloons, build circuits')
d['keywords'] = d['keywords'] + ['static electricity for kids', 'why does a balloon stick to the wall']
d['goals'].insert(1, 'I can explain static electricity and use the rule that like charges repel and opposite charges attract.')
json.dump(d, open(U, "w"), indent=1)
open(U, 'a').write('\n')
