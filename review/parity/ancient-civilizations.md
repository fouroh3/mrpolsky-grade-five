# Parity check: Ancient Civilizations

The old site had no Ancient Civilizations unit. It covered Canada (Regions of Canada, Stories of Canada) under Alberta's old curriculum. Parity is therefore measured two ways:

1. against the depth of the old `social-studies.html` hub and its Regions lessons (the site's quality bar), and
2. against the old Grade 6 site's Ancient Athens material (gradesix.mrpolsky.com/socialstudies.html), which Daniel allowed us to reuse on Dec 1 2026.

## 1. Against the old Social Studies hub and Regions lessons

| Old site had | Ancient Civilizations now has |
|---|---|
| One long page of links per topic | A hub plus 12 lesson pages, each with 4–5 "Learn it" ideas in Grade 5 language |
| Few or no pictures in lesson text | At least 2 accurate visuals per lesson (diagrams, charts, comparison cards), drawn in code; no AI images |
| Videos linked out to YouTube | A checked, embeddable video in every lesson, directly below Learn it, with 3 "jobs while you watch" and a question after |
| Textbook chapter PDFs | Original lesson text; no textbook pages reused |
| Map PDFs (Maps & Atlas) | Real maps from Natural Earth data: an interactive explorer with rivers, coasts and latitude/longitude |
| No self-checking practice | Quick check (2 questions), 6 practice questions and a 10-question unit review, with feedback for every wrong answer |
| Projects as PDFs (postcard, song) | A "Go further" challenge in every lesson and a unit museum-exhibit project |
| Web links list | "Activities & extra help" in every lesson, each card saying what it is and where it opens |
| No vocabulary support | "Words worth knowing" in every lesson, with pronunciations for hard words |
| No notes for families | "For grown-ups" in every lesson, plus a parents and teachers section on the hub |
| No interactives | 8 hands-on interactives: ancient world map, timeline, trade routes, market day, social pyramid, evidence lab, aqueduct and environment lab, legacies finder |

## 2. Against the old Grade 6 Ancient Athens material

| Grade 6 item | Where it lives now |
|---|---|
| Who could vote in Athens | Lesson 10 (Social classes): idea, comparison visual and practice |
| Ekklesia, Boule, Dikasteria | Lesson 12: new idea "How democracy worked in Athens" with a visual |
| Birth of Democracy video (HISTORY) | Lesson 12 Activities (checked: embeddable, about 3 minutes) |
| Ducksters Athens pages (government, daily life, women, slavery, alphabet, architecture, Olympics) | Lessons 9, 10 and 12 Activities (all checked, Dec 1 2026) |
| BBC Bitesize Greece articles | Hub and lesson 12 Activities |
| Chapter textbook PDFs | Not reused: these are a publisher's textbook |
| Iroquois Confederacy and Canadian government | Belong to the Informed Citizenship unit, not this one |

## Still open

- BBC Bitesize links could not be machine-checked from here. They should be clicked once by a person.
- Dates are approximate and written as "about". Where historians disagree, the text says so.
- Black Gold's Grade 5 Google Sites (CC BY-NC-SA): nothing was copied.

## Experience chosen for each lesson (text-light, one idea per device)

| Lesson | Main experience |
|---|---|
| 1 What makes a civilization | Scrub a real BCE/CE timeline |
| 2 History detectives | Investigate: sort and compare sources, match experts, new evidence |
| 3 Rivers and coasts | Explore a real map layer by layer |
| 4 Latitude and longitude | Find ancient cities by coordinates on a real map |
| 5 When nature changes everything | Build a Roman aqueduct (slope), then decide: adapt or move |
| 6 Farms to cities | Play a village into a town |
| 7 Markets, money and taxes | Play market day: barter, money, taxes |
| 8 Trade routes | Travel the Silk Road, Royal Road, Sahara and sea routes on a map |
| 9 Rulers and power | Compare how rulers got and kept power |
| 10 Social classes | Build and compare social pyramids |
| 11 Rise and fall of empires | Scrub empires on a timeline |
| 12 Ancient ideas we still use | Hunt for legacies in a Canadian town; watch ideas evolve |
| Meet the people (12) | Talk to a person, walk through their building, see their mindset and dilemma, find them on a map |

Learn It text was cut by more than half (about 2,500 to 1,000 words) and no two text-only ideas sit side by side.

People are real where evidence exists (Enheduanna, Hammurabi, Hatshepsut, Qin Shi Huang, Ashoka, Pericles, Terentius Neo, Claudia Severa, Cyrus, Amanirenas, Mansa Musa). The bead-maker is imagined from evidence and labelled so. All spoken answers are labelled "Imagined from evidence" and carry a "How we know" line. Facts were first written from memory, then checked against Wikipedia and its cited sources on Dec 1 2026. Corrections made: the stamped loaf (Celer, slave of Quintus Granius Verus) is from Herculaneum, not Pompeii; Pompeii victims found are about 1,150; Claudia Severa's fort is not known; al-Umari is a secondary source; Mansa Musa's link to the Djinguereber mosque and al-Sahili is debated; the Ur ziggurat was built about 200 years after Enheduanna. Still worth a teacher's glance: Terentius Neo's name is "believed" (the baker claim rests on his house having a bakery), Ashoka's Kalinga numbers (Rock Edict 13), and that scene art is stylized because no true portraits survive.

## Round 2 additions (Dec 8 2026, "Make Ancient Civilizations lessons incredible")
- **A true, illustrated story opens every lesson** (12 stories, 48 code-drawn scenes in `site/assets/units/ancient-civilizations/story/`, built by `tools/make_ancient_story_art.py`). Swipeable storybook, read-aloud per part, a closing "Your turn" question, and named sources. The hub gets a "True stories" picture strip.
- **"Did you know?" cards**: 4 per lesson (48 facts), tap to reveal.
- **If you're curious**: 2 more optional extensions per lesson (now 4 each), text-only, no links to rot.
- **Civilization files** on the hub: 12 reference cards (Mesopotamia, Egypt, Indus and India, China, Greece, Rome, Persia, Arabia, Kush, Axum, Ghana/Mali/Songhai, Ife and Benin) covering every civilization the Grade 5 outcomes name, each linking to the lessons and Meet pages that use it.
- Each lesson banner now shows its own story scene instead of the shared Nile scene.
- Experiences chosen: story (all), plus existing interactives and Meet pages. Astonishment moments: Rosetta Stone in a fort wall, Eratosthenes measuring the Earth with a stick, Kush burying Augustus's head under a temple step, Antikythera gears.
- **Real photos (Dec 8, round 3)**: 23 credited photographs from Wikimedia Commons (CC0, public domain, CC BY, CC BY-SA; 1-2 per lesson in a "See the real thing" row right after the Learn It ideas, each with a "Notice" prompt and a credit link). Source list and licences: `tools/ancient_photos.py`. Hot-linked at 960 px; self-host at the GoDaddy publish.
- **Story videos**: 6 short embeddable clips (TED-Ed x5, Business Insider x1) shown as one small "Want to see more?" card under the story; each verified playable in embeds on Dec 8. Lessons keep their existing main video.
