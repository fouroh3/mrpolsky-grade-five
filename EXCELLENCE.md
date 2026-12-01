# The Grade 5 Excellence Standard

Mr. Polsky's goal: **the most in-depth, highest-quality Grade 5 learning site on the web.** A student who lands on any page from Google should think "whoa", stay, learn something for real, and come back. A teacher should want to project it.

This page is the bar. Every unit is scored against it (see the scorecard at the end) before Mr. Polsky is told it is done. "Builds and has no errors" is the floor, not the bar.

The first Place Value version was judged "not at the level it needs to be": it read like a plain document, had no hero art, no centrepiece, and small, busy cards. Everything below exists so that never happens again.

---

## 0. The old site is the floor, not the goal

Mr. Polsky (Dec 1 2026): the depth, language, links, breadth and quality of the old gradefive.mrpolsky.com, built six years ago, is **the absolute base minimum**. Every unit must beat its old page(s) item by item, and then go far beyond.

**Parity audit (required before a unit is called done).** Each unit keeps `review/parity/<unit-id>.md`:

1. List every old page that maps to the unit (`content/old-site/inventory.csv`, columns `unit` and `new_home`).
2. Go through each old page top to bottom and list **every** concept, explanation, PDF, printable, link, game, video and activity on it.
3. For each item, give where it now lives on the new site (page + section), or what replaced it and why (dead link replaced by a better free resource; outdated fact updated). Nothing is silently dropped.
4. Count it: old page had N links/PDFs/activities, new unit has M. M must be at least N for working, worthwhile items.
5. Name three things the new unit does that the old page never could (interactives, audio, checks with feedback, etc.).

Mr. Polsky's older Grade 6 site, https://gradesix.mrpolsky.com/, is also approved source material. Where its topics overlap a unit (math, language arts, science, social), include its pages in the parity audit and reuse or update anything worthwhile.

Old PDFs and printables that are still useful stay linked (they live on GoDaddy; see CONTRIBUTING.md). Mr. Polsky's own material always comes first in Activities & extra help.

## 1a. Teach it like a great Grade 5 teacher (Daniel, 1 Dec 2026)

Daniel: "Think like a Grade 5 teacher. Scaffold the lesson with background and language, then build the content up in a clear, logical, engaging, visual, interesting way so students build understanding and connections as they work through it. Multi-modal, multiple entry points, extension built in for anyone who is interested. A big picture, then a clear progression from concept to concept, skill to skill. Find resources and combine them in a deeply authentic, meaningful way. Be the teacher students wish they had. Clear voice, a clear throughline to the core content and learning outcomes. Don't overwhelm the page. Images that support, never distract. Clear, appealing, helpful titles."

This is how **every** unit and lesson is structured. Check each lesson against it before it goes to review.

| # | Requirement | How to check |
|---|---|---|
| T1 | **Big picture first.** Each lesson opens with `big_picture`: a hook (a question, a mystery or a surprising fact, under 30 words), what you will be able to do by the end, and where this lesson fits in the unit. Each unit hub opens with a unit `big_picture` and a "Your journey" path that shows how the lessons build on each other. | The first screen under the banner answers "why am I here and where is this going?" |
| T2 | **Scaffold before you teach.** `big_picture.know` lists 2-3 things the student should already know (with a quick reminder), and the words they are about to meet are tappable word pills. Name the language before it is needed: define a term the first time it appears. | A student with no background can still start. |
| T3 | **One clear progression.** Ideas go from the concrete to the abstract, from the whole to the parts and back: see it, name it, explain it, use it, connect it. Each idea's title says what it adds and the next idea visibly builds on it. No idea needs something that comes later. | Read only the idea titles in order: they tell the story of the lesson. |
| T4 | **A throughline.** Every lesson names the question it answers (`big_picture.question`), and the practice, the quick check and the Go further all circle back to it. The unit's learning goals ("I can...") each map to a lesson. | Each lesson ends by answering its question. |
| T5 | **Multiple entry points.** The same idea is reachable by reading, listening, watching, touching an interactive and looking at a picture or map. A student who skips the reading still gets the point. | Cover the text: the visuals and interactive still teach the idea. |
| T6 | **Extension built in.** `dig_deeper` gives 1-3 optional "If you're curious" paths inside Learn It (a surprising fact, a harder question, a link to an authentic source), plus Go further at the end. Nobody has to open them; anybody who wants to can. | Open each: it adds something new, not more of the same. |
| T7 | **Don't overwhelm.** Under 40 words per idea, 3-5 ideas, one new thing at a time, space around everything. If it needs more, split the lesson. Facts that are only reference (tables, long lists) live in "At a glance", not in the flow. | Scroll at 375px: no screen is a wall of text. |
| T8 | **Images that earn their place.** Every picture, photo or map either explains something or is the thing being studied. Decoration that does not teach is cut. Each has alt text that says what to notice. | For each image, finish "this helps me understand ___". |
| T9 | **Titles that help and invite.** Lesson and idea titles are plain, specific and curious ("Why do prairie farmers love flat land?"), never labels ("Overview") or jargon. A title tells the student what they will get from the section. | Read the titles aloud as a table of contents: you'd want to click. |
| T10 | **Authentic, combined resources.** Real maps, real people, real places, real data, real video, Mr. Polsky's own material, woven into the lesson where they teach best rather than listed at the bottom. The old site's resources are kept and placed where they help. | Each resource has a job in the lesson. |

Shared components that enforce this (all optional JSON keys):

- Lesson `big_picture: {hook, question, outcome, know[], fits}` renders "The big picture" under the banner.
- Lesson `dig_deeper: [{title, text, href?, link_text?}]` renders optional "If you're curious" openers at the end of Learn It.
- Unit `big_picture: {hook, question, journey[{title?, builds}]?}` renders the hub opener and a "Your journey" list built from the lessons in order, using each lesson's `builds` line (falling back to its tagline or intro).

## 1b. Immersive, creative and text-light (the real bar)

Mr. Polsky (Dec 1 2026): "There is so much text. Social studies is filled with incredible humans. Let's meet them, talk to them, explore their worlds, cultures, mindsets, maps and buildings." And then: "It doesn't always need to be built around people. That was just an example of how to make this amazing."

So: **people are one tool among many. The bar is an immersive, creative, astonishing experience chosen to fit each topic, with as little reading as possible.** A student who reads nothing but the headings, pictures and the things they tap should still learn the big ideas and want to know more.

Ask for every lesson: *what is the most amazing way to experience this idea?* Pick from (and go beyond) this menu. Do not force one framing everywhere.

| Tool | Fits topics like | Notes |
|---|---|---|
| **Meet someone** (`meet` component) | a culture, a job, a turning point, a historical figure | Tap-a-question conversation. One option, not a rule. Use only where a person is the best way in. |
| **Walk into a place** | buildings, cities, landscapes, ecosystems, the body | Hotspot cross-sections, tappable scenes, explorable maps, then-and-now sliders. |
| **Make it move** | forces, weather, trade routes, migration, change over time | Simulations, animations, timelines you scrub, routes that draw themselves. |
| **Build or decide** | economies, systems, designs, stories, number sense | The student builds, sorts, balances, or makes a choice and sees the consequences. |
| **Investigate** | evidence, mysteries, experiments, sources | Clue boards, "what would you do", detective-style reveals. |
| **Zoom and compare** | scale, parts and wholes, before and after | Zoom to the tiny or the huge, overlays, side-by-side. |
| **Hear and watch** | languages, music, stories, processes | Audio, short video, recordings, real photos with credit. |
| **Play** | practice and recall | Games with a reason to replay, not a quiz in a costume. |

| # | Requirement | How to check |
|---|---|---|
| P1 | **Text-light.** A Learn It idea is at most ~40 words and sits beside or under a picture, map, diagram, timeline or scene. No two text-only ideas in a row. A lesson's reading (not counting questions) fits on about two phone screens. | Scroll the lesson at 375px: there is something to look at or tap every screen. |
| P2 | **Chosen to fit.** Each lesson uses the experience that suits its topic, and a unit does not repeat the same device in every lesson. Be able to say in one line why this is the most amazing way to teach it. | The unit's parity file lists the experience chosen for each lesson. |
| P3 | **Astonishment.** Each unit has at least two moments a student will tell someone about: a scale reveal, a hidden detail, a surprising comparison, a thing they can do that paper can't. | |
| P4 | **Honest voices** (when `meet` is used). Conversations are labelled imagined and evidence-based (the component adds the label); never present an invented quotation as real. Add a `source`. Handle slavery, residential schools and war with extra care and dignity. | |
| P5 | **Real material.** Maps from real data, accurate diagrams drawn in code, photos and artifacts only from open sources with credit. | |
| P6 | **Media first.** Where a good short video, recording, image or sound exists, use it ahead of a paragraph. | |

Shared components: `meet` (see `scripts/extras.py`: `{name, role, where, when, accent?, portrait?, intro, mindset, world[], qa[{q, a}], source}`, renders between Video and Explore), flagship interactives, word wall, read-aloud, quick checks.

## 1. The feel we are going for

- **A place, not a document.** Each unit hub feels like walking into a museum room or a science centre: a big, beautiful scene at the top, one irresistible thing to play with, then clear doors into the lessons.
- **Do, then read, then prove it.** Every lesson has something to *touch* that teaches the idea better than words could, then short clear text, then checks that talk back.
- **Hear it, see it, try it.** Every lesson can be read aloud, has a picture that explains, and has a video worth watching with a job to do while watching.
- **Calm and big.** Generous spacing, big type, big tap targets, one idea per card. Fewer, larger things beat many small things. If a card has more than ~40 words, split it or cut it.
- **Honest and accurate.** Real numbers, real maps, real sources. Diagrams that teach math or science are drawn in code, never AI-generated.

References: the Grade 8 site (layout, sizing, flagship-interactive bar) and mrkinch.com (Grade 6: friendly hubs, lots to do). Borrow ideas, never content. Go beyond both.

---

## 2. Unit hub: required

| # | Requirement | How to check |
|---|---|---|
| H1 | **Hero scene.** `art` points to a code-drawn SVG scene specific to this unit (not a generic gradient). Rich: layered, lit, a real subject (a river valley with a ziggurat, base-ten blocks, a bush plane over a lake). No text or digits in the art. | Hero at 1366px makes you want to scroll. Title stays readable at 320px. |
| H2 | **Signature centrepiece.** One flagship interactive on a dark stage near the top of the hub (`centrepiece` or `hub_explore`), the single most fun thing in the unit. Meets the flagship bar in CONTRIBUTING.md. | A student would play with it for 2+ minutes without being told. |
| H3 | **Picture lesson cards.** Every lesson has a `card` image (code-drawn, unit-styled). Cards are large (2 per row on desktop, 1 on phone), with title and one short line. | No text-only list of lessons. |
| H4 | **Learning goals** as "I can…" statements, student language, 5–8 max. | Read aloud at Grade 5 level. |
| H5 | **Word wall.** Built automatically from every lesson's `vocab`. Each term has a meaning, a tap-to-hear button, and (where it helps) a `say` pronunciation. 10+ terms per unit. | Section "Word wall" appears on the hub. |
| H6 | **Hub video** with "while you watch" jobs (`watch_for`). | |
| H7 | **Mixed review**, 8+ questions mixing every lesson, every wrong choice has `feedback`. | |
| H8 | **Unit challenge** (project/extension) with 4–6 steps a student can do at home. | |
| H9 | **Progress.** Lesson cards show a check when the lesson's practice is done; a progress bar and unit badge appear automatically (shared component; nothing to add). | Finish one lesson's practice, return to hub, see the check. |
| H10 | **Helping with this unit?** for parents and teachers, plain language, includes a dinner-table question and a classroom idea. | |

## 3. Lesson page: required

Sections appear in this order (CONTRIBUTING.md): Learn It, Video, Explore, Examples, Guided Practice, Practice, Connections, Activities & extra help.

| # | Requirement | How to check |
|---|---|---|
| L1 | **Learn It in 3–5 short ideas.** Each idea: a title that is a real sentence or question, 25–60 words, and a `visual` (diagram, map, photo with credit, or code-drawn SVG) on at least 2 of them. | No idea card is a wall of text. |
| L2 | **Read-aloud everywhere.** Every Learn It idea, the vocab list, and the intro get a 🔊 Listen button automatically (shared component). Add `say` text where the screen reader would mispronounce (e.g. Mesopotamia, 0.25, Tlingit). Recorded audio (`audio: "path.mp3"`) beats TTS where Mr. Polsky records it. | Press Listen on every idea; it reads the right words and highlights as it goes. |
| L3 | **Vocab, 4–8 terms**, as `[term, meaning]` or `[term, meaning, say]`. Meanings a 10-year-old understands, with an example where it helps. | |
| L4 | **Quick check right after Learn It** (`quick_check`, 2–3 questions) so students know if they got it before moving on. | |
| L5 | **Video, curated.** Real, embeddable, under ~8 minutes, from a trusted channel, Canadian where it matters. `notice` plus `watch_for` (2–3 specific jobs, e.g. "Count how many times the digit moves"), plus an `after` question. Verified to play. | |
| L6 | **At least one genuinely manipulable interactive** in Explore: the student drags, builds, slides, sorts or experiments, and the screen shows something paper cannot. Not a multiple-choice quiz in disguise. Self-contained in `site/interactives/<name>/`. | Flagship bar: touch + mouse + keyboard, no scroll, dark mode, honest numbers. |
| L7 | **Worked examples** (math/science) or **"Look closer"** examples (social/LA) revealed step by step, plus a **Spot the mistake** misconception. | |
| L8 | **Guided practice** for any skill lesson: a scaffolded problem with hints. | |
| L9 | **Practice, 5–8 questions.** Every wrong choice has its own `feedback` that names the likely mistake ("You rounded to the tens, not the hundreds"). Mix of recall, apply, and one think-harder question. | Pick each wrong answer: each says something specific. |
| L10 | **Connections**: real world (Canadian/Albertan where possible) plus a `think` question. | |
| L11 | **Go further** (`challenge`): an extension for fast finishers, one short paragraph or a few steps. | |
| L12 | **Activities & extra help**: 3–6 hand-checked free resources (Mr. Polsky's own PDFs first). All non-video resources go here. No dead links. | |
| L13 | **For grown-ups** (`grownups`): one or two sentences: what this lesson is about and one way to help. | |

## 4. Media rules

- **Hero/card art**: code-drawn SVG (see `scripts/art.py`, `tools/make_*_art.py`), consistent per unit palette, no text inside. Photos only from Wikimedia Commons/public-domain/CC sources with a visible credit.
- **Diagrams that teach**: accurate, labelled in HTML (not baked into images) so they can be read aloud and translated, readable at 320px.
- **Maps**: real geography (Natural Earth data), never a sketch.
- **Video**: youtube-nocookie, loads on click only. Check every ID plays and allows embedding. Prefer: CBC Kids, National Film Board, Canadian Geographic, SciShow Kids, Crash Course Kids, Math Antics, Numberock, Khan Academy, BBC, Smithsonian, TED-Ed.
- **Audio**: the shared read-aloud uses the browser's free built-in voices (no account, no tracking, works offline). Mr. Polsky can drop in recorded MP3s later per idea with `audio`.

## 5. Writing

- Grade 5 reading level: short sentences, everyday words, define a term where it first appears.
- Talk to the student ("you"), warm and curious, never babyish. Hook first: a question, a surprising fact, a story.
- No curriculum wording on student pages (that goes in Helping/For grown-ups).

## 6. Craft and accessibility (every page)

- Passes at 320, 375, 768, 1366px: no sideways scroll, no JS errors, nothing overlapping, tap targets ≥ 44px.
- Dark mode looks intentional (check every interactive with `.dark`).
- Keyboard: everything reachable and visible focus. Images have alt text (decorative art `alt=""`).
- Colour contrast AA. Never colour alone to show right/wrong.
- Lighthouse performance ≥ 90 on mobile for hubs and lessons (lazy iframes and images).

---

## 7. Shared components (built once, used by every unit)

These live in `site/assets/grade5.js`, `grade5.css` and the builders. Units get them by filling JSON fields; no per-unit code needed.

| Component | What a unit adds | What students get |
|---|---|---|
| Read-aloud | nothing (optional `say`, `audio`) | 🔊 Listen on intro, every idea and the vocab; sentence highlighting; slow/normal speed |
| Vocab cards + Word wall | `vocab` with optional third item `say` | Tap-to-hear word cards in lessons; hub Word wall gathering the whole unit |
| Quick-check engine | `quick_check`, `practice`, `hub_review` with `feedback[]` per choice | One question at a time, specific feedback for each wrong answer, score |
| Watch-for video | `video.watch_for[]`, `video.after{q,choices,answer,explain,feedback}` | Tickable "watch for" jobs and a question after the video |
| Progress + badges | nothing | Lessons marked done after practice, progress bar and unit badge on the hub, saved on the device only (no login, nothing sent) |
| Go further / For grown-ups | `challenge`, `grownups` | Extension card and a parent note on every lesson |
| Hero art | `art`, lesson `card` | Hero scene and picture cards |

---

## 8. Scorecard

Each unit gets one row. ✓ met, ◐ partly, ✗ missing. A unit is "exceptional" only with every H and L row at ✓.

| Unit | Parity (beats old page) | H1 Hero | H2 Centrepiece | H3 Cards | H5 Word wall | L1 Ideas+visuals | L2 Audio | L4 Quick check | L5 Video jobs | L6 Interactive/lesson | L9 Feedback | L11–13 Extras | 320px/dark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

The live scorecard is kept in `review/excellence-scorecard.md`.

## Unboxed by default (Daniel, 1 Dec 2026)

Prefer open, unboxed layouts everywhere. Content sits on the page itself and uses the full width of its column: no card inside a card, no bordered frame around an interactive, video or list. Use space, a thin divider, a heading or a colour band to separate things. Add a box only when it carries meaning (a quiz, a warning, a person's card) and never put one inside another. Shared CSS in `site/assets/grade5.css` ("Layout pass" and "Unboxed by default") already flattens lesson sections and interactive embeds.
