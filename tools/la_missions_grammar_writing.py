"""Missions for Grammar, Story Writing and the five bonus lessons."""
def M(kind, level, title, text, *steps): return {"kind": kind, "level": level, "title": title, "text": text, "steps": list(steps)}

GRAMMAR = {
"parts-of-speech": [
 M("apply", 1, "Word-job sort", "Cut up a paragraph from your own writing. Sort the words by job: noun, verb, adjective, adverb.", "Copy 3 sentences onto paper strips.", "Cut the words apart and sort them into four piles.", "Swap one word in each pile for a stronger one."),
 M("create", 2, "Mad Libs for a friend", "Write a short story with 8 blanks. Say which part of speech each blank needs.", "Write a 5-sentence story.", "Cover 8 words and label each blank.", "Have a friend fill them in and read it out."),
 M("investigate", 2, "Can one word have two jobs?", "Words like 'run', 'light' and 'watch' can be a noun or a verb. Hunt for more.", "Find 5 words that can do both jobs.", "Write one sentence for each job.", "Which word surprised you most?"),
 M("explore", 1, "Noun hunt at home", "Find 10 nouns in your kitchen. Add an adjective to each to make it more exact.", "Walk around with a notebook.", "Write 'noun + adjective' pairs.", "Pick the funniest pair and draw it."),
],
"sentences": [
 M("apply", 1, "Fix the fragments", "Find 5 fragments or run-ons in a piece of your own writing, or make some up. Fix them.", "Read each sentence out loud.", "Ask: who or what, and what did they do?", "Rewrite each as a full sentence."),
 M("create", 2, "Sentence stretch", "Start with a tiny sentence like 'Dogs bark.' Stretch it five times, adding who, where, when, why and how.", "Write the short sentence.", "Add one detail at a time.", "Read the biggest version out loud. Does it still make sense?"),
 M("investigate", 3, "How long is a good sentence?", "Count the words in 10 sentences from a book you like. Is there a pattern?", "Make a tally chart of short, medium and long.", "Find the longest and the shortest.", "Write why a writer might mix them."),
 M("extend", 2, "Edit a news report", "Take a short paragraph with mistakes and fix every fragment and run-on.", "Ask a teacher for a paragraph, or write one with 4 mistakes.", "Mark each mistake.", "Rewrite it cleanly."),
],
"verbs": [
 M("apply", 1, "Tense time machine", "Write the same sentence in past, present and future.", "Pick a sentence about your day.", "Change it to yesterday, now and tomorrow.", "Circle the verb that changed each time."),
 M("create", 2, "Verb charades", "Act out a strong verb (sprint, tiptoe, gulp). Your group guesses it.", "Write 6 strong verbs on cards.", "Act them out silently.", "Write a weaker verb that means the same and compare."),
 M("investigate", 2, "Irregular verb detective", "Some verbs break the '-ed' rule (go, went). Find 10 of them.", "List the present and past forms.", "Sort into patterns you can see.", "Make a poster to help a younger student."),
 M("explore", 1, "Subject-verb match race", "Make 10 sentences with a mix of singular and plural subjects. Race a partner to choose the right verb.", "Write each sentence with two verb choices.", "Circle the right one.", "Explain one rule you used."),
],
"punctuation": [
 M("apply", 1, "Comma rescue", "Add commas to a list, a date and a sentence with 'and' or 'but'.", "Write three sentences with no commas.", "Add the commas.", "Read them aloud to check where you paused."),
 M("create", 2, "Apostrophe comic", "Make a comic that shows the difference between 'its' and 'it's', or 'your' and 'you're'.", "Pick one pair.", "Show a funny mistake and the fix.", "Share it with the class."),
 M("investigate", 2, "Dialogue in the wild", "Open a book you like and find three conversations. Study the quotation marks and commas.", "Copy the rule you notice.", "Write your own two-line conversation.", "Check each mark."),
 M("extend", 3, "Punctuation changes meaning", "'Let's eat, Grandma!' and 'Let's eat Grandma!' are different. Find or invent two more.", "Write the pair.", "Draw both meanings.", "Explain the rule that saves the day."),
],
"confused-words": [
 M("apply", 1, "Homophone pair posters", "Pick three look-alike pairs (there/their, to/too, no/know). Make a poster for each.", "Write a clear rule.", "Add a picture clue.", "Hang them where you write."),
 M("create", 2, "Pun it!", "Homophones make great jokes. Write three.", "Pick a pair.", "Build a joke around it.", "Try it on a friend."),
 M("investigate", 2, "Which mistake do you make?", "Look through your last piece of writing. Which confused words did you mix up?", "Make a tally.", "Write a memory trick for your top one.", "Check your next piece."),
 M("explore", 1, "Dictionary dive", "Look up 5 words that sound the same. Find where each word came from.", "Use a kid-friendly dictionary.", "Write the meaning in your own words.", "Make one sentence for each."),
],
"spelling": [
 M("apply", 1, "Prefix and suffix word builder", "Pick 3 root words. Build as many new words as you can with prefixes and suffixes.", "Write each root in the middle of a page.", "Add pieces on both sides.", "Check each in a dictionary."),
 M("create", 2, "Silent letter story", "Write a short spooky story with at least 8 words that have silent letters.", "List silent-letter words (knight, wrist, gnome).", "Weave them into a story.", "Highlight them."),
 M("investigate", 3, "Why is English spelling odd?", "Find out why 'knight' has a silent k. A kid-friendly history of English helps.", "Ask a librarian for a book on the history of English.", "Write what you learned in three sentences.", "Teach someone."),
 M("extend", 2, "Plural patterns lab", "Collect 20 plurals and sort them by rule (+s, +es, y to ies, f to ves, irregular).", "Write the plurals.", "Sort them.", "Write a rule for each pile."),
],
"words-that-cost-money": [
 M("apply", 1, "One word, big difference", "Find a sign, ad or label where one word matters a lot (SALE, FREE, NOT). Explain why.", "Take a photo or copy it.", "Write what it means.", "Say what would change if the word were different."),
 M("create", 2, "Write a clear sign", "Write a sign for your classroom with one clear message and perfect punctuation.", "Pick the message.", "Draft it.", "Proofread it with a partner."),
 M("investigate", 2, "Proofreading detective", "Look for spelling or punctuation mistakes on real signs in your area and write how to fix them.", "Collect 3 examples.", "Write a fix.", "Say why it matters."),
],
}

WRITING = {
"story-mountain": [
 M("apply", 1, "Map your own mountain", "Sketch a story mountain for a story you already know, then for one you will write.", "Draw the mountain with 5 labels.", "Fill each part with one sentence.", "Compare the two."),
 M("create", 2, "Write from your mountain", "Write the rising action as three short paragraphs.", "Pick the problem.", "Make it harder in each paragraph.", "End on the highest point."),
 M("investigate", 2, "Movie mountain", "Pick a movie you love and plot its story mountain.", "List the five parts.", "Mark the climax.", "Say what made it exciting."),
 M("extend", 3, "Break the mountain", "Some stories are not a mountain. Find one with a different shape (a circle or a zigzag).", "Describe the shape.", "Draw it.", "Explain why the author chose it."),
],
"pixar-story-spine": [
 M("apply", 1, "Spine a fairy tale", "Fill in the Story Spine for a fairy tale you know.", "Use 'Once upon a time... Every day... Until one day...'", "Finish with 'Because of that' and 'Until finally'.", "Read it out to a partner."),
 M("create", 2, "Spine your own story", "Write the Story Spine for an original character who has a big problem.", "Pick a character.", "Fill the spine.", "Turn each line into a paragraph."),
 M("investigate", 2, "Spot the spine", "Find the story spine in a picture book or short film.", "Watch or read.", "Mark each part.", "Which part was hardest to find?"),
 M("explore", 1, "Spine of your day", "Use the spine to tell about something real that happened to you.", "Fill in the lines.", "Tell it aloud.", "Did the spine help?"),
],
"characters": [
 M("apply", 1, "Character profile card", "Make a profile for a new character: want, fear, secret, habit.", "Draw them.", "Fill in the four things.", "Show how each one will appear in the story."),
 M("create", 2, "Show, don't tell", "Write 3 sentences that show a feeling without naming it.", "Pick 'nervous', 'proud' and 'angry'.", "Write what the body and face do.", "Ask a friend to guess the feeling."),
 M("investigate", 3, "Interview a character", "Write 8 questions for a character from a book and answer them as that character.", "Pick the book.", "Write the questions.", "Answer in the character's voice."),
 M("extend", 2, "Change one trait", "Retell a scene with one trait changed (brave to shy). What changes?", "Pick a scene.", "Change the trait.", "Rewrite it."),
],
"great-leads": [
 M("apply", 1, "Five leads, one story", "Write five different openings for the same story: action, dialogue, question, sound, surprising fact.", "Pick one story.", "Write each in 1-2 sentences.", "Vote on the best."),
 M("investigate", 2, "Lead collector", "Copy the first lines of 8 books and sort them by type.", "Visit the library.", "Sort the leads.", "Write which type you like best."),
 M("create", 2, "Hook a stranger", "Write a lead for someone who has never heard of your story. Read it to someone new.", "Draft.", "Read it aloud.", "Revise using their reaction."),
 M("extend", 3, "Two-line story", "Write the first and last lines of a story, then fill in the middle.", "Write both lines.", "Plan the middle.", "Write it."),
],
"revise-and-edit": [
 M("apply", 1, "Revise with the rubric", "Score a piece of your writing with the story rubric and pick one thing to improve.", "Score each trait.", "Pick the lowest.", "Revise that part."),
 M("create", 2, "Publish a story", "Choose your best story, edit it, and make a little book with illustrations.", "Edit with a partner.", "Make a final copy.", "Share it with another class."),
 M("investigate", 2, "Editing marks", "Learn proofreading marks and use them on a paragraph.", "Find a list of marks.", "Practice on a messy paragraph.", "Fix your own writing."),
 M("extend", 3, "Writer's notebook", "Start a notebook for story ideas, strange facts and overheard lines. Fill it for one week.", "Pick a notebook.", "Write one idea a day.", "Choose your favourite for a story."),
],
"real-winnie-the-bear": [
 M("create", 2, "Write a letter from Winnie", "Write a short letter from the real bear to Harry Colebourn.", "Think about what Winnie would notice.", "Write 5 sentences.", "Draw a stamp."),
 M("investigate", 2, "Trace the journey", "Find Winnipeg and London on a map and the route the bear travelled.", "Mark both cities.", "Draw the route.", "Measure how far it is."),
 M("explore", 1, "Bear facts", "Find three facts about black bears in Canada.", "Use a library book or kid-safe site.", "Write them in your own words.", "Draw the bear."),
],
}

BONUS = {
"meet-gary-paulsen": [
 M("create", 2, "Be a sled-dog writer", "Write a paragraph about a time you worked as part of a team. How was it like a dog team?", "Pick the moment.", "Write 5 sentences.", "Add a simile."),
 M("investigate", 2, "How do sled dog teams work?", "Find out who leads and who pulls at the back.", "Look up lead dogs, swing dogs, team dogs and wheel dogs.", "Draw a team.", "Label each job."),
 M("explore", 1, "Map the Iditarod", "Find the Iditarod trail on a map of Alaska.", "Find Anchorage and Nome.", "Mark the route.", "Estimate how many days a team needs."),
],
"meet-rj-palacio": [
 M("apply", 1, "Choose kind", "List 5 small ways to be kind at school this week and try one.", "Write the list.", "Try one.", "Write what happened."),
 M("create", 2, "Write a precept", "Write your own precept (a rule to live by) and make a poster.", "Think of a short sentence.", "Design the poster.", "Hang it."),
 M("investigate", 2, "Facial differences", "Learn about facial differences from a trusted children's health site and write three respectful facts.", "Ask a teacher for a trusted source.", "Write your facts.", "Share them kindly."),
],
"meet-natalie-babbitt": [
 M("create", 2, "Draw the Tuck woods", "Draw a map of the woods and the spring from the story without copying the book's art.", "Think of the setting.", "Draw and label.", "Add a legend."),
 M("investigate", 3, "How long do living things live?", "Find the longest-lived tree, animal and person on record.", "Use a kids' record book.", "Make a chart.", "Say which surprised you."),
 M("explore", 1, "Wish for forever", "Would you want to live forever? Write both sides in a T-chart.", "Make the chart.", "Write 3 reasons each.", "Talk with a partner."),
],
}
