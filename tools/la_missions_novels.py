"""Missions (apply / extend / investigate / explore / create) for the Hatchet, Wonder and Tuck Everlasting lessons. Merged by tools/add_la_missions.py."""
def M(kind, level, title, text, *steps): return {"kind": kind, "level": level, "title": title, "text": text, "steps": list(steps)}

HATCHET = {
"chapters-1-5": [
 M("apply", 1, "Write a setting that sets a mood", "Describe a place you know well in five sentences. Use sight, sound and smell. Make a reader feel calm, or nervous, without saying so.", "Pick your place.", "Write down two things you see, two you hear and one you smell.", "Turn them into five sentences.", "Ask a friend: what mood did you feel?"),
 M("investigate", 2, "How does a floatplane land on a lake?", "Bush planes can land on water because of floats. Find out how floats work and why pilots pick lakes.", "Look up a floatplane in a library book or a kid-safe site.", "Draw it and label the floats, wings and propeller.", "Write two sentences: why is a lake a good runway in the north?"),
 M("explore", 2, "Find the north on a map", "Brian's lake is never named. Use a map of Canada to find three giant northern lakes and the bush planes that fly there.", "Find Great Slave Lake, Great Bear Lake and Lake Athabasca.", "Measure how far each is from Edmonton with the map scale.", "Decide which one would be hardest to be found on, and why."),
 M("create", 2, "Cause-and-effect comic", "Show how one event leads to the next in chapters 1 to 5, in six comic panels.", "List six events in order.", "Draw one panel for each. Write one sentence under each.", "Add a word like because or so between panels."),
 M("extend", 1, "Interview a grown-up", "Ask a grown-up about a time they were scared or lost. What did they do first? What did they learn?", "Write three questions.", "Record or write the answers.", "Compare their choices with Brian's."),
],
"chapters-6-10": [
 M("apply", 1, "Design a shelter on paper", "Brian needs shelter. Draw a simple shelter you could build with branches and rocks, and label how it keeps out wind and rain.", "Sketch the shape.", "Label three parts and what each one does.", "Say which part took the most thinking."),
 M("investigate", 2, "Fire triangle test", "A fire needs fuel, heat and oxygen. With a grown-up and a safe, supervised candle, see what happens when one side of the triangle is taken away.", "With a grown-up, light a tea light on a heat-safe plate. Tie back long hair and clear everything flammable away.", "Cover it with a jar. What happens, and which side did you take away?", "Write what you learned in one sentence."),
 M("explore", 1, "Berry safety hunt", "Many wild berries look the same but are not safe. Find out which berries are safe in your area and who knows for sure.", "Ask a grown-up or librarian for a local plant guide.", "Find two safe berries and two to avoid.", "Write the golden rule: never eat a wild plant unless an adult who knows for sure says it is safe."),
 M("create", 2, "Survival cartoon: the porcupine problem", "Make a short comic that explains how to stay safe around wild animals like porcupines and bears.", "Pick one animal.", "Show 3 safe steps.", "Share it with a younger student."),
],
"chapters-11-15": [
 M("apply", 1, "STOP, Think, Observe, Plan", "Use the S.T.O.P. method on a made-up problem, such as being lost at the mall or in a park.", "Write the situation.", "Fill in Stop, Think, Observe, Plan.", "Trade with a partner and add one idea."),
 M("investigate", 2, "Why fish are not where they seem", "Fish look closer to the surface than they really are. Test the bending of light yourself with a pencil in a glass of water.", "Put a pencil in a clear glass of water. Look from the side.", "Draw what you see.", "Write why a fisher would aim lower than where the fish seems to be."),
 M("extend", 3, "Compare two survivors", "Compare Brian with Juliane Koepcke, a real teenager who survived in the Amazon. Make a chart of what each did to stay alive.", "Read the true story on this page.", "Make a two-column chart: the same, different.", "Write a paragraph: what helped each one most?"),
 M("create", 2, "Write a diary entry as Brian", "Write a short diary entry for one day in chapters 11 to 15. Use your own words, not the book's. Show how his thinking is changing.", "Pick the day.", "Write 5 to 7 sentences.", "Underline one sentence that shows he has changed."),
],
"chapters-16-19": [
 M("apply", 1, "Tornado safety plan", "Make a tornado safety plan for your home or school. Where is the safest place?", "Walk through your building with a grown-up.", "Pick the safest room.", "Write three steps for a tornado warning."),
 M("investigate", 2, "Edmonton, 1987", "Find out more about the Edmonton tornado of July 31, 1987, from a library or a trusted site.", "Write three questions.", "Find three facts that answer them.", "Compare with Brian's storm: which is more dangerous?"),
 M("explore", 1, "Rescue radio", "Search and rescue teams use satellites to find beacons. Find out how a beacon works.", "Read about Cospas-Sarsat or a personal locator beacon.", "Draw a diagram: beacon, satellite, rescue centre.", "Explain it to a partner in 30 seconds."),
 M("create", 3, "Story mountain poster", "Plot the whole book on a story mountain poster with a drawing for each part.", "Draw the mountain.", "Place six major events.", "Circle the climax. Write why it is the highest point."),
],
"themes-and-final-project": [
 M("apply", 2, "Prove a theme", "Choose a theme, like \"people can change\". Prove it with three pieces of evidence from the book.", "Write your theme as one sentence.", "Find three events that prove it.", "Explain each in one sentence."),
 M("extend", 3, "A new chapter: what if?", "Brian's Winter imagines a different ending. Write your own \"what if\" opening for a sequel.", "Choose your what-if.", "Write the first paragraph.", "Share it with a friend and ask what they expect next."),
 M("investigate", 3, "Real survival kit", "Research what a real kit for a wilderness trip should hold, then compare it with Brian's hatchet.", "Find a trusted outdoor-safety list.", "Make your top ten.", "Say what Brian had and did not have."),
 M("explore", 1, "Iditarod facts", "Find out how the Iditarod race works: the route, the dogs, the checkpoints.", "Find a map of the trail.", "Learn two facts about the dogs.", "Make a fact card."),
 M("create", 3, "Final project: your survival story", "Write and illustrate a short survival story with a clear setting, a problem, a hero who changes and a theme.", "Plan on a story mountain.", "Draft in sections.", "Revise with the checklist.", "Present it."),
],
}

WONDER = {
"part-1-august": [
 M("apply", 1, "Write about a first day", "Write about a time you started something new. Describe how you felt, then what happened.", "Pick the day.", "Write 6 sentences.", "Underline two feelings."),
 M("investigate", 2, "What is Treacher Collins syndrome?", "Learn the facts about the condition Auggie has. Where do facts come from? Use a kid-safe, trusted source.", "Write two questions.", "Find the answers.", "Share one fact kindly with a partner."),
 M("explore", 1, "Walk in Auggie's shoes", "Imagine walking down a school hallway and everyone is looking. What would help you feel okay?", "Write three things that would help.", "Draw yourself with a helper.", "Choose one thing you can do for someone else."),
 M("create", 2, "Design a helmet", "Auggie has an astronaut helmet. Design one for a character in your own story.", "Sketch it.", "Label three details.", "Write what the helmet means for the character."),
],
"parts-2-3-via-summer": [
 M("apply", 2, "Retell it from another view", "Pick a scene and retell it from a different narrator's eyes in one paragraph.", "Pick the scene.", "Choose a new narrator.", "Write it with their thoughts and feelings."),
 M("investigate", 2, "Point-of-view detective", "Look through any short story for pronouns: I, we, he, she. Decide whose eyes you are seeing through.", "Pick a story.", "Highlight every pronoun.", "State the point of view and show your evidence."),
 M("extend", 2, "Compare the narrators", "Make a chart of how Via and Summer each see Auggie.", "Make two columns.", "Write three details from each.", "Write one thing that is the same and one that is different."),
 M("create", 3, "Two-voice poem", "Write a poem for two voices about one event, with each voice seeing it differently.", "Pick an event.", "Write a left column and a right column.", "Read it aloud with a partner."),
],
"parts-4-5-jack-justin": [
 M("apply", 1, "Mend a friendship", "Write a short note that says sorry and means it. What makes a good apology?", "Write who it is for and what happened.", "Say how you think they felt.", "Say what you will do now."),
 M("investigate", 2, "Why do friends fall out?", "Ask five classmates what causes friends to fight and how they make up. Make a tally chart.", "Write your question.", "Ask five people.", "Make a bar graph of the answers."),
 M("extend", 2, "The Julian Chapter", "Think about the bully's view. Write what you think he feels, without making excuses for his behaviour.", "List two feelings.", "List two better choices he could have made.", "Explain the difference between understanding and excusing."),
 M("explore", 1, "Kindness bingo", "Make a bingo card of kind actions and complete a line in a week.", "Fill in nine kind actions.", "Do them over the week.", "Share how it felt."),
],
"parts-6-7-august-miranda": [
 M("apply", 2, "Claim, evidence, explain", "Write a claim about Miranda or August and prove it with evidence.", "Write your claim.", "Find two pieces of evidence.", "Explain how they prove it."),
 M("investigate", 2, "Astronaut research", "Find out how Canadian astronauts train. Read about Roberta Bondar, Marc Garneau or Chris Hadfield.", "Pick an astronaut.", "Find three facts.", "Make an astronaut file card."),
 M("explore", 2, "Space helmets and visors", "Why does a space helmet have a gold visor? Test how a shiny surface reflects light with a flashlight and foil.", "Shine a flashlight on foil and on paper.", "Compare what happens.", "Write one sentence about why gold helps astronauts."),
 M("create", 3, "Astronaut diary", "Write a diary for one day on the Space Station and mention one thing you miss from home.", "Research one daily routine.", "Write 8 sentences.", "Add a drawing."),
],
"part-8-august": [
 M("apply", 1, "Draw the arc", "Draw Auggie's journey on a line: where does he start, where does he end up?", "Mark the start and the end.", "Add three big moments.", "Write one word that describes the change."),
 M("investigate", 2, "Small acts of courage", "Interview someone about a brave moment that was small but important.", "Write two questions.", "Record the answers.", "Write what you learned about courage."),
 M("explore", 1, "Book vs. movie", "Compare a short scene in the book with the same scene in the movie, if you have seen it.", "Pick a scene.", "List one thing the same and one different.", "Say which one you liked better and why."),
 M("create", 3, "A plan for kindness", "Design a one-week kindness plan for your class.", "Brainstorm ten ideas.", "Pick five.", "Make a poster."),
],
"themes-choose-kind": [
 M("apply", 2, "Write your own precept", "Mr. Browne's precepts are short rules to live by. Write your own.", "Think of a rule you believe.", "Write it in one sentence.", "Add a picture."),
 M("investigate", 2, "Pink Shirt Day", "Find out how Pink Shirt Day began in Nova Scotia and how your school could join in.", "Read about it.", "Make a timeline.", "Plan one action."),
 M("explore", 1, "Kindness hunt", "For one day, notice kind acts around you. Write down five.", "Carry a small notebook.", "Record who, what, when.", "Share the best one."),
 M("create", 3, "Choose Kind assembly", "Plan a three-minute assembly or video about choosing kind.", "Write the main message.", "Pick three scenes.", "Rehearse and present."),
],
}

TUCK = {
"prologue-ch-1-3": [
 M("apply", 1, "Paint a place with words", "Write a paragraph describing a place in summer, using at least four senses.", "Pick the place.", "Write 6 sentences.", "Circle your best image."),
 M("investigate", 2, "Dog days", "Find out why the hottest days of summer are called the dog days.", "Look up Sirius, the Dog Star.", "Draw the star in the sky.", "Explain it in two sentences."),
 M("explore", 2, "Ferris wheel physics", "Measure how fast a Ferris wheel goes round. Is it fast or slow?", "Find a Ferris wheel's ride time.", "Divide the distance around by the time.", "Compare it with walking."),
 M("create", 2, "A wheel of time", "Draw your own wheel, with the seasons or your life stages around it.", "Draw the circle.", "Add four spokes.", "Color it."),
],
"ch-4-8-the-tucks": [
 M("apply", 1, "Predict and prove", "Make a prediction about what happens next and cite a clue.", "Write your prediction.", "Find the clue.", "Say why it points to your prediction."),
 M("investigate", 2, "Oldest things alive", "Research the oldest living things on Earth.", "Find three living things.", "Record their ages.", "Make a bar graph."),
 M("explore", 2, "Fountain of Youth myth", "Find out how stories about a magic spring are told in different places.", "Read two versions.", "Compare them.", "Write which is most interesting."),
 M("create", 3, "Interview a Tuck", "Write an interview with a character from the family, with five questions and answers.", "Write the questions.", "Answer in character.", "Perform it."),
],
"ch-9-11-the-tuck-house": [
 M("apply", 1, "Simile and metaphor", "Write three similes and three metaphors about your own kitchen.", "List the objects.", "Write the comparisons.", "Underline the strongest one."),
 M("investigate", 2, "Poppy symbol", "Find out why the poppy became a symbol of remembrance in Canada.", "Read about John McCrae.", "Make a timeline.", "Write one sentence about what the poppy means."),
 M("explore", 1, "Symbols around you", "Find five symbols around your school or town and say what each stands for.", "Take a symbol walk.", "Make a list.", "Share your favourite."),
 M("create", 2, "Symbol story", "Write a very short story where an object stands for a feeling.", "Pick the object.", "Pick the feeling.", "Write 8 sentences."),
],
"ch-12-16-the-wheel-and-the-bargain": [
 M("apply", 2, "Water cycle wheel", "Make a wheel diagram of the water cycle with arrows and labels.", "Draw a circle.", "Add evaporation, condensation, precipitation, collection.", "Write one sentence for each."),
 M("investigate", 2, "Make a mini cloud", "Make a mini cloud in a jar with a grown-up, using warm (not boiling) water and ice.", "A grown-up pours warm water into a jar.", "Place a plate of ice on top.", "Watch the mist form and explain it using the water cycle."),
 M("explore", 1, "Pond watch", "Visit a pond, creek or puddle and record changes over a few days.", "Draw it each day.", "Note the changes.", "Write what stays the same."),
 M("create", 3, "Fair or unfair bargain?", "Write a story with a bargain. Is it fair? Why?", "Plan two characters.", "Write the deal.", "Decide the ending."),
],
"ch-17-21-would-you-drink": [
 M("apply", 1, "Pros and cons", "Make a pros and cons chart for the big choice in the story.", "Make two columns.", "Write four of each.", "Decide and explain."),
 M("investigate", 2, "Life spans", "Compare the lifespans of animals and people.", "Pick five animals.", "Find their typical lifespans.", "Make a bar graph."),
 M("explore", 2, "Class debate", "Hold a short debate: would you drink?", "Pick sides.", "Prepare two points.", "Debate politely."),
 M("create", 3, "Dilemma story", "Write your own dilemma story where a character must choose.", "Describe the choice.", "Show both paths.", "Leave readers thinking."),
],
"ch-22-25-epilogue-the-plan": [
 M("apply", 2, "Plot mountain", "Place the key events on a plot mountain and mark the climax.", "Draw the mountain.", "Add six events.", "Mark the climax."),
 M("investigate", 2, "Time capsules", "Find out about real time capsules and what they hold.", "Research the Crypt of Civilization.", "Write what it holds.", "Compare it with your list."),
 M("explore", 1, "Make a time capsule", "Plan a classroom time capsule.", "List ten items.", "Explain each.", "Choose when to open it."),
 M("create", 3, "Epilogue", "Write your own epilogue: what happens ten years later?", "Plan the jump in time.", "Write 8 sentences.", "Read to a friend."),
],
"themes-and-final-project": [
 M("apply", 2, "Theme with proof", "State a theme and give two pieces of evidence.", "Write the theme.", "Find evidence.", "Explain it."),
 M("investigate", 3, "Compare book and movie", "Compare the 2002 movie with the book if you have seen it.", "List five differences.", "Say which is stronger.", "Write a paragraph."),
 M("explore", 1, "Book trailer", "Plan a 30-second book trailer.", "Write the script.", "Draw frames.", "Record it."),
 M("create", 3, "Letter to Winnie", "Write a letter to Winnie from the Tucks or from the future.", "Pick your voice.", "Write 10 sentences.", "Add a theme sentence."),
],
}
