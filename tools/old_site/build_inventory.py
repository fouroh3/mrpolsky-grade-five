#!/usr/bin/env python3
"""Old gradefive.mrpolsky.com inventory and redirect map.

Source of truth for every URL the old EverWeb site exposes (sitemap.xml crawled
Dec 1 2026, plus pages and files found by following its links). Run:

    python3 tools/old_site/build_inventory.py

It writes
    content/old-site/inventory.csv   one row per old URL (what it is, where it goes)
    content/redirects.json           301s for the builder's .htaccess

Edit the tables below, not the generated files.

Actions
    keep        page keeps its exact old URL and is rebuilt there by its unit thread
    keep-file   file (PDF/image) stays at its exact old URL on the server; the new
                lesson links to it from "Activities & extra help"
    redirect    URL 301s to `new_home`
    retire      not rebuilt; 301s to `new_home` (class-only or out-of-date material)
    review      Daniel decides before launch (copyright / third-party material)
    gone        already 404 on the live site and must stay gone (private material)
"""
import csv, json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
EW = 'ewExternalFiles/'

# Live status, size (KB) and Last-Modified were read with HEAD requests on Dec 1 2026.
# Every sitemap URL answered 200.

# ------------------------------------------------------------------ HTML pages
# path, subject, unit, title, words, old topic, new-curriculum fit, action, new_home, priority, notes
PAGES = [
    ('index.html', 'home', '', 'Mr. Polsky | Grade 5', 119, 'Class home', 'n/a', 'keep', 'index.html', 1,
     'New home page. Old one is a class page (Lakeshore School, IRIS/LearnAlberta links).'),
    ('math.html', 'math', 'math-hub', 'Math Resources', 1324, 'All Gr5 math (1996 PoS)', 'n/a', 'keep', 'math.html', 1,
     'Biggest math page: 229 outbound links, 33 PDFs. Becomes the Math hub; every old section maps to a unit (see PDFs).'),
    ('social-studies.html', 'social', 'social-hub', 'Social Studies Resources', 1500, 'Canada: Regions, History', 'partial', 'keep', 'social-studies.html', 1,
     'Historic traffic engine. No meta description today. Hub for Regions, Stories of Canada, Ancient Civs, Citizenship.'),
    ('science.html', 'science', 'science-hub', 'Science Resources', 742, 'Weather, Wetlands, Chemistry, Electricity', 'partial', 'keep', 'science.html', 2,
     'Science hub. Old units are 1996 topics; new units still to be defined in site.json.'),
    ('languagearts.html', 'la', 'la-hub', 'Language Arts Resources', 808, 'Grammar, narrative writing, novel studies, poetry', 'strong', 'keep', 'languagearts.html', 2,
     'LA hub: grammar, spelling, story writing, Wonder/Hatchet novel studies, reading responses, poetry forms.'),
    ('stem.html', 'science', 'coding', 'STEM Resources', 592, 'Coding apps, robots (class kit)', 'partial', 'redirect', 'science/coding-design/index.html', 3,
     'Mostly class-kit robots (Sphero, EV3, Dash) and a Tynker sign-in for @educbe.ca. Rebuild as a public "Learn to code" page; drop sign-in instructions.'),
    ('polsky.html', 'about', '', 'About Mr. Polsky', 450, 'About the teacher', 'n/a', 'redirect', 'grown-ups.html', 2,
     'Keep as About page (E-E-A-T: real teacher, real classroom). Footer currently links to Grade 8 about page instead.'),
    ('calendar.html', 'class', '', "Mr. Polsky's Classroom Calendar", 16, 'Class calendar embed', 'n/a', 'retire', 'index.html', 3,
     'Embedded Google class calendar. No public value.'),
    # Social Studies: Regions of Canada (already rebuilt at the old URLs on claude/grade5-base)
    ('regionsofcanada/regions-index.html', 'social', 'regions-of-canada', 'Regions of Canada Information', 106, 'Physical regions of Canada', 'keep-depth', 'keep', 'regionsofcanada/regions-index.html', 1, 'Unit hub. Built.'),
    ('regionsofcanada/cordillera-region.html', 'social', 'regions-of-canada', 'Cordillera', 637, 'Physical regions of Canada', 'keep-depth', 'keep', 'regionsofcanada/cordillera-region.html', 1, 'Built.'),
    ('regionsofcanada/interior-plains-regions.html', 'social', 'regions-of-canada', 'Interior Plains', 606, 'Physical regions of Canada', 'keep-depth', 'keep', 'regionsofcanada/interior-plains-regions.html', 1, 'Built.'),
    ('regionsofcanada/canadian-shield-region.html', 'social', 'regions-of-canada', 'Canadian Shield', 1005, 'Physical regions of Canada', 'keep-depth', 'keep', 'regionsofcanada/canadian-shield-region.html', 1, 'Built.'),
    ('regionsofcanada/atlantic-region.html', 'social', 'regions-of-canada', 'Atlantic Region', 1123, 'Physical regions of Canada', 'keep-depth', 'keep', 'regionsofcanada/atlantic-region.html', 1, 'Built.'),
    ('regionsofcanada/great-lakes-and-st-lawrence-region.html', 'social', 'regions-of-canada', 'Great Lakes & St. Lawrence', 863, 'Physical regions of Canada', 'keep-depth', 'keep', 'regionsofcanada/great-lakes-and-st-lawrence-region.html', 1, 'Built.'),
    ('regionsofcanada/arctic-region.html', 'social', 'regions-of-canada', 'Arctic Region', 870, 'Physical regions of Canada', 'keep-depth', 'keep', 'regionsofcanada/arctic-region.html', 1, 'Built.'),
    ('socialstudies-regionslinks.html', 'social', 'regions-of-canada', 'Regions of Canada Web Links', 213, 'Physical regions of Canada', 'keep-depth', 'redirect', 'regionsofcanada/regions-index.html', 2,
     'Link list only. Good links move into the unit hub activities; page 301s to the hub.'),
    # Social Studies: Canada's story (old curriculum 5.2 Histories and Stories of Ways of Life in Canada)
    ('socialstudies-cpr.html', 'social', 'stories-of-canada', 'The Canadian Pacific Railroad', 722, 'Building Canada: the CPR', 'keep-depth', 'keep', 'socialstudies-cpr.html', 1, 'Real lesson text. Rebuild as a full lesson at this URL.'),
    ('socialstudies-nwmp-links.html', 'social', 'stories-of-canada', 'NWMP Links', 158, 'North-West Mounted Police', 'keep-depth', 'keep', 'socialstudies-nwmp-links.html', 1, 'Mostly links; becomes the NWMP / March West lesson (with NWMP Brief History.pdf).'),
    ('socialstudies-newcomerslinks.html', 'social', 'stories-of-canada', 'Newcomers Web Links', 371, 'Settling the West, newcomers to Alberta', 'keep-depth', 'keep', 'socialstudies-newcomerslinks.html', 1, 'Becomes the Newcomers to the West lesson; 7 Alberta pioneer biographies.'),
    ('social-studies-famousfive.html', 'social', 'stories-of-canada', 'The Famous Five', 440, 'Famous Five / Persons Case', 'keep-depth', 'keep', 'social-studies-famousfive.html', 1, 'Strong evergreen search topic. Rebuild as a full lesson.'),
    ('socialstudies-currenteventssources.html', 'social', 'informed-citizenship', 'Current Events News Sources', 135, 'Current events', 'strong', 'keep', 'socialstudies-currenteventssources.html', 2, 'Fits new Informed Citizenship. Replace adult news sites with kid-safe ones (CBC Kids News, Teaching Kids News).'),
    # Science
    ('science-weatherlinks.html', 'science', 'weather', 'Weather Watch Web Links', 430, 'Weather Watch', 'partial', 'redirect', 'science/weather-climate/index.html', 2, 'Becomes Weather unit hub material; verify new Gr5 science weather/climate outcomes.'),
    ('science-weathertypesofclouds.html', 'science', 'weather', 'Types of Clouds', 168, 'Weather Watch', 'partial', 'redirect', 'science/weather-climate/clouds.html', 2, 'Real lesson text (cloud types). Good evergreen search topic.'),
    ('science-weatherinstruments.html', 'science', 'weather', 'Weather Instruments', 400, 'Weather Watch', 'partial', 'redirect', 'science/weather-climate/measuring-weather.html', 2, 'Real lesson text. Good evergreen search topic.'),
    ('science-weathersymbols.html', 'science', 'weather', 'Weather Symbols', 19, 'Weather Watch', 'partial', 'redirect', 'science/weather-climate/measuring-weather.html', 3, 'Image-only page today; needs real text.'),
    ('science-wetlandslinks.html', 'science', 'wetlands', 'Wetlands Web Links', 539, 'Wetland Ecosystems', 'partial', 'redirect', 'science/wetland-ecosystems/index.html', 2, 'Becomes Wetland Ecosystems hub material (fits ecosystems / living systems).'),
    ('science-chemistrylinks.html', 'science', 'matter', 'Classroom Chemistry Web Links', 333, 'Classroom Chemistry', 'partial', 'redirect', 'science/matter/mixtures.html', 2, 'Maps to Matter (states, mixtures, changes).'),
    ('science-electricitymagnetismlinks.html', 'science', 'electricity', 'Electricity & Magnetism Links', 419, 'Electricity & Magnetism', 'partial', 'redirect', 'science/energy-resources/electric-circuits.html', 2, 'Maps to Energy. Car-kit photos page belongs with it.'),
    # Math extras
    ('math-marchmadness.html', 'math', 'data-probability', 'March Madness Math', 247, 'Data & probability project', 'strong', 'keep', 'math-marchmadness.html', 2, 'Seasonal traffic every March. Update bracket each year.'),
    # Language Arts
    ('languagearts-pixarstoryrules.html', 'la', 'writing', 'Pixar Story Rules', 132, 'Narrative writing', 'strong', 'keep', 'languagearts-pixarstoryrules.html', 2, 'Popular evergreen topic ("Pixar story spine"). Rebuild as a full writing lesson.'),
    # Class photos and news (2017 to 2023 class newsletters)
    ('pictures/index.html', 'class', '', "Mr. Polsky's Camera", 60, 'Class photos', 'n/a', 'retire', 'index.html', 3, 'Class photo album.'),
    ('pictures/one-year-later.html', 'class', '', 'One Year Later', 66, 'Class photos', 'n/a', 'retire', 'index.html', 3,
     'PRIVACY: student photos saved under students\' first names (pictures/images/one-year-later/.../<Name>.png). Do not migrate.'),
    ('pictures/carkits.html', 'class', '', 'Car Kit Races', 96, 'Class photos (electricity project)', 'n/a', 'retire', 'science/energy-resources/electric-circuits.html', 3,
     'Student photos. Do not migrate the photos; the project idea can live in the Electricity unit.'),
    ('pictures/firstday.html', 'class', '', 'First Day', 58, 'Class photos', 'n/a', 'retire', 'index.html', 3, 'Student photos. Do not migrate.'),
    ('News/index.html', 'class', '', 'Polsky News Network', 694, 'Class newsletter', 'n/a', 'retire', 'index.html', 3, 'Class newsletter front page.'),
    ('News/archive.html', 'class', '', 'News archive', 2792, 'Class newsletter archive', 'n/a', 'retire', 'index.html', 3, 'No <title>.'),
]

NEWS = '''2022/11/welcome-to-winter---november-update.html
2022/10/great-beginnings---october-update.html
2022/5/go-flames-go---may-update.html
2022/4/where-you-at-sunshine---april-update.html
2022/3/bring-on-the-madness---march-update-1.html
2022/1/new-year-new-youish---january-update.html
2021/12/oh-so-jolly---december-update.html
2021/11/these-are-the-days---november-update.html
2021/10/party-rockin---october-update.html
2021/9/straight-outta-summer---september-update.html
2021/5/may-the-4th-be-with-you---may-update.html
2021/3/goodbye-mr-freeze---march-update.html
2021/2/awesomeness---february-update.html
2021/1/new-year-new-you---january-update.html
2020/12/merry-krismask---december-update.html
2020/11/that-november-summer---november-update.html
2020/10/cant-mask-this---october-update.html
2019/6/final-countdown---june-update.html
2019/5/time-is-flying---may-update.html
2019/4/bring-on-the-madness---april-update.html
2019/1/back-to-reality---february-update.html
2018/10/can-you-dig-it---october-update.html
2018/9/go-time---september-update.html
2018/4/finish-line-approaching---april-update.html
2018/1/feeling-the-love---february-update.html
2017/11/hold-on-tight---november-update.html
2017/9/kick-off---september-update.html
2017/6/tick-tock---june-update.html
2017/3/bring-on-the-madness---march-update.html
2017/1/19_January_Update.html'''.split()
# Posts that are live but missing from sitemap.xml
NEWS_NOT_IN_SITEMAP = '''2023/6/almost-there-come-on-summer---june-update.html
2023/4/a-may-to-remember---may-update.html
2023/3/bring-on-the-madness---march-update-2.html
2023/2/lovin-it---february-update.html
2023/1/new-year-new-you---january-update-1.html
2022/12/happy-festivus---december-update.html'''.split()

# ------------------------------------------------------------------ PDFs
# Grouped by the unit that will link them. name (decoded, as on server), kb, notes.
# Default action keep-file. Prefix with folder when not under /ewExternalFiles/.
def P(unit, subject, topic, fit, prio, items, action='keep-file'):
    return [dict(unit=unit, subject=subject, topic=topic, fit=fit, prio=prio, name=n, kb=kb, note=note, action=action)
            for n, kb, note in items]

PDFS = []
PDFS += P('home', 'home', 'Old curriculum overview', 'none', 3, [
    ('Grade5AlbertaCurriculumAtAGlance.pdf', 293, 'Old (pre-2023) curriculum summary. Replace with a link to the current Alberta curriculum.'),
    ('AlbertaCompetenciesOverviewIndicators.pdf', 2017, 'Alberta Education document; link to source instead of hosting.'),
], action='review')
PDFS += P('math-glossary', 'math', 'Math dictionary', 'strong', 1, [
    ('Math Dictionary - Part 1.pdf', 505, 'Acute angle to coordinate. Turn into an HTML math glossary (big search win).'),
    ('Math Dictionary - Part 2.pdf', 250, 'Coordinate grid to factor.'),
    ('Math Dictionary - Part 3.pdf', 265, 'Factor tree to negative integer.'),
    ('Math Dictionary - Part 4.pdf', 296, 'Number line to product.'),
    ('Math Dictionary - Part 5.pdf', 318, 'Proper fraction to standard form.'),
    ('Math Dictionary - Part 6.pdf', 290, 'Stem & leaf plot to y-axis.'),
])
PDFS += P('place-value', 'math', 'Place value & estimation', 'strong', 1, [
    ('Place Value Chart.pdf', 26, 'Printable chart. Also linked from 2017/2018 news posts.'),
    ('Rounding Notes - Front End & Compatible Numbers.pdf', 2001, 'Front-end estimation, compatible numbers.'),
    ('Front End & Compatible Numbers.pdf', 332, 'Practice sheet.'),
])
PDFS += P('whole-number-operations', 'math', 'Addition, subtraction, multiplication, long division', 'strong', 1, [
    ('2 Digit Addition 1.pdf', 25, 'Practice.'), ('2 Digit Addition 2.pdf', 25, 'Practice.'),
    ('Subtraction 1.pdf', 22, 'Practice.'), ('Subtraction 2.pdf', 22, 'Practice.'),
    ('Multiplication 2x1.pdf', 33, 'Practice.'), ('Multiplication 2x2.pdf', 22, 'Practice.'),
    ('DMSB Explanation.pdf', 167, 'Divide-Multiply-Subtract-Bring down. Signature Mr. Polsky resource; strong search term.'),
    ('Long Division Key & Notes.pdf', 2592, 'Long division notes + key.'),
    ('Division2x1.pdf', 19, 'Practice.'), ('Division2x2.pdf', 19, 'Practice.'),
])
PDFS += P('data-probability', 'math', 'Probability, data, March Madness', 'strong', 2, [
    ('1 - Probability Intro.pdf', 313, 'Notes.'),
    ('2 Theoretical Probability.pdf', 139, 'Notes.'),
    ('2 Experimental Probability.pdf', 135, 'Notes.'),
    ('March Madness - Part 1.pdf', 109, 'Project.'),
    ('Team Stats.pdf', 140, 'Project data (2022).'),
    ('Team Stats-1.pdf', 0, 'Project data (2023). Live, not in sitemap.'),
    ('The Elimination.pdf', 75, 'Project.'),
    ('Take Your Chances-1.pdf', 67, 'Project.'),
    ('2022 Bracket.pdf', 179, 'Bracket.'),
    ('2023 Bracket.pdf', 0, 'Bracket. Live, not in sitemap.'),
])
PDFS += P('geometry-measurement', 'math', 'Transformations, polygons, triangles, perimeter, area, volume', 'strong', 2, [
    ('Transformations Notes.pdf', 1400, 'Translations, reflections, rotations.'),
    ('Perimeter.pdf', 336, 'Concept review card.'), ('Polygons.pdf', 336, 'Concept review card.'),
    ('Area.pdf', 273, 'Concept review card.'), ('Volume.pdf', 274, 'Concept review card.'),
    ('Exploring Triangles.pdf', 336, 'Concept review card.'),
])
PDFS += P('fractions', 'math', 'Fractions', 'strong', 1, [
    ('1. Proper Fractions.pdf', 81, 'Notes.'), ('2. Equivalent Fractions.pdf', 98, 'Notes.'),
    ('3. Mixed Numbers.pdf', 234, 'Notes.'),
    ('4. Imroper Fractions.pdf', 404, 'Notes. Filename typo ("Imroper") must stay: it is the live URL.'),
    ('5. Compare & Order.pdf', 1529, 'Notes.'),
])
PDFS += P('weather', 'science', 'Weather Watch', 'partial', 2, [
    ('Unit SLEs-2.pdf', 48, 'Old outcomes list ("SLEs"). Replace with new outcomes; keep file.'),
    ('Weather Vocabulary.pdf', 39, 'Vocabulary.'), ('Weather Task.pdf', 2275, 'Project.'),
])
PDFS += P('wetlands', 'science', 'Wetland Ecosystems', 'partial', 2, [
    ('Unit SLEs-3.pdf', 28, 'Old outcomes list.'),
    ('Study Guide Wetland Ecosystems.pdf', 55, 'Study guide.'),
    ('Wetland Ecosystems Vocabulary.pdf', 31, 'Vocabulary.'),
    ('Food Web.pdf', 538, 'Diagram.'), ('Wetland Adaptations.pdf', 346, 'Notes.'),
    ('Ecosystem Notes Handout.pdf', 759, 'Notes.'),
    ('SaveTheWetlands - Project.pdf', 126, 'Project.'), ('Wetland Adaptations Project.pdf', 227, 'Project.'),
    ('General Wetland.pdf', 50, 'Wetland types.'), ('Swamps.pdf', 194, 'Wetland types.'),
    ('Fens.pdf', 195, 'Wetland types.'), ('Bogs.pdf', 198, 'Wetland types.'), ('Marshes.pdf', 166, 'Wetland types.'),
    ('Animal Adaptation Examples.pdf', 1577, 'Examples.'), ('Wetland Fact Sheet.pdf', 156, 'Fact sheet.'),
    ('News/ewExternalFiles/Unit SLEs-6.pdf', 28, 'Duplicate copy under News/. Keep file; link the root copy.'),
    ('News/ewExternalFiles/Wetland Ecosystems Vocabulary.pdf', 31, 'Duplicate under News/.'),
    ('News/ewExternalFiles/Wetland Adaptations.pdf', 346, 'Duplicate under News/.'),
    ('News/ewExternalFiles/Ecosystem Notes.pdf', 524, 'Older copy of Ecosystem Notes under News/.'),
])
PDFS += P('matter', 'science', 'Classroom Chemistry', 'partial', 2, [
    ('Unit SLEs-4.pdf', 32, 'Old outcomes list.'), ('Unit Review.pdf', 3363, 'Unit review.'),
    ('Vocabulary.pdf', 4943, 'Chemistry vocabulary (large; compress).'),
    ('Acids & Bases Information-1.pdf', 4974, 'Notes (linked from science.html).'),
    ('Acids & Bases Information.pdf', 4965, 'Duplicate (linked from chemistry links page).'),
    ('The PH Scale.pdf', 322, 'Notes.'), ('Mixtures Notes-1.pdf', 1874, 'Notes.'),
    ('Separating Mixtures-1.pdf', 2100, 'Notes.'), ('Study Guide-2.pdf', 431, 'Study guide.'),
    ('Scientific Method-1.pdf', 1875, 'Scientific method. Also fits new "scientific methods".'),
])
PDFS += P('electricity', 'science', 'Electricity & Magnetism', 'partial', 2, [
    ('Unit SLEs - Combined.pdf', 68, 'Old outcomes list.'),
    ('Vocabulary - w Definitions.pdf', 208, 'Vocabulary.'),
    ('All About Electricity.pdf', 1441, 'Notes.'),
    ('electricity_and_magnetism_study_guide.pdf', 737, 'Study guide (updated Feb 2023).'),
    ('Electrical Safety Kids Guide.pdf', 2421, 'Likely third-party (utility) booklet; check source/licence.'),
])
PDFS += P('coding', 'science', 'STEM / coding', 'partial', 3, [
    ('TeacherQuick-StartGuideAppleEveryoneCanCode.pdf', 1085, 'Apple document. Link to Apple instead of hosting.'),
    ('Get_Started_with_Code_Curriculum_Guide.pdf', 19319, 'Apple document (19 MB). Link to Apple instead of hosting.'),
    ('LMSUser Guide LEGO MINDSTORMS EV3 11 Tablet ENUS.pdf', 5363, 'LEGO document. Link to LEGO instead of hosting.'),
    ('Enchanting Cards v1.pdf', 3305, 'Third-party Enchanting (Scratch+EV3) cards; tool is discontinued.'),
], action='review')
PDFS += P('informed-citizenship', 'social', 'Current events', 'strong', 2, [
    ('Current Events Assignment.pdf', 190, 'Assignment.'),
])
PDFS += P('regions-of-canada', 'social', 'Canada & world geography', 'keep-depth', 1, [
    ('World - Study Guide.pdf', 1032, 'World continents/oceans study guide.'),
    ('StudyGuide.pdf', 54, 'Canada provinces/capitals study guide.'),
    ('Unit SLEs-5.pdf', 56, 'Old outcomes list.'),
    ('Postcard Project.pdf', 766, 'Project.'), ('Regions Song Project.pdf', 28, 'Project.'),
    ('Maps & Atlas.pdf', 9533, 'Mapping skills (9.5 MB; compress).'),
    ('regionsofcanada/ewExternalFiles/Roadblock & Detour.pdf', 937, 'Cordillera Roadblock & Detour game.'),
    ('regionsofcanada/ewExternalFiles/Interior Plains Roadblock & Detour-1.pdf', 944, 'Interior Plains game.'),
    ('regionsofcanada/ewExternalFiles/Roadblock & Detour-2.pdf', 1085, 'Canadian Shield game.'),
    ('regionsofcanada/ewExternalFiles/Atlantic Region Roadblock & Detour.pdf', 304, 'Atlantic game.'),
    ('regionsofcanada/ewExternalFiles/St Lawrence Roadblock & Detour.pdf', 1100, 'Great Lakes-St. Lawrence game.'),
    ('regionsofcanada/ewExternalFiles/Roadblock & Detour-1.pdf', 938, 'Arctic game.'),
])
PDFS += P('regions-of-canada', 'social', 'Voices of Canada textbook chapters 1-7', 'keep-depth', 1, [
    ('Ch 1 Exploring Canada.pdf', 3027, ''), ('Ch 2 Atlantic Region.pdf', 3686, ''), ('Ch 3 Great Lakes.pdf', 3242, ''),
    ('Ch 4 Canadian Shield.pdf', 4208, ''), ('Ch 5 Interior Plains.pdf', 3579, ''), ('Ch 6 Cordillera.pdf', 3731, ''),
    ('Ch 7 Arctic Region.pdf', 3102, ''),
])
PDFS += P('stories-of-canada', 'social', 'Voices of Canada textbook chapters 8-12', 'keep-depth', 1, [
    ('Ch 8 Building Canada.pdf', 2642, ''), ('Ch 9 Changing Ways.pdf', 1901, ''), ('Ch 10 Through Bad & Good.pdf', 2008, ''),
    ('CH 11 We are a Country.pdf', 2187, ''), ('Ch 12 Caring for Canada.pdf', 2445, ''),
])
PDFS += P('stories-of-canada', 'social', 'Canada\'s story: CPR, NWMP, newcomers, Famous Five', 'keep-depth', 1, [
    ('EN_TimelinePoster.pdf', 1659, 'Probably a government/heritage poster; check source and link instead if third-party.'),
    ('Stories of Canada Task.pdf', 881, 'Project.'), ('Rubric.pdf', 46, 'Project rubric.'),
    ('Vocabulary-1.pdf', 24, 'Unit vocabulary.'),
    ('Promoting Settlement in the West.pdf', 91, 'Newcomers lesson.'),
    ('Newcomers Diary 2016.pdf', 131, 'Newcomers diary assignment.'),
    ('NWMP Brief History.pdf', 2917, 'NWMP lesson.'),
    ('Vocabulary-2.pdf', 2745, 'Famous Five / NWMP vocabulary.'),
    ('Henrietta Muir Edwards.pdf', 276, 'Famous Five.'), ('Irene Parlby.pdf', 248, 'Famous Five.'),
    ('Emily Murphy.pdf', 278, 'Famous Five.'), ('Louise McKinney.pdf', 250, 'Famous Five.'),
    ('Nellie McClung.pdf', 292, 'Famous Five.'),
    ('LouiseMcKinneyAbout.pdf', 436, 'Famous Five.'), ('HenriettaEdwardsAbout.pdf', 435, 'Famous Five.'),
    ('Milestones For Canadian Women.pdf', 54, 'Famous Five.'),
    ('1 Barons Josef & Endre Csavossy.pdf', 3368, 'Alberta newcomer biography.'),
    ('2 Charles Ora Card.pdf', 1831, 'Alberta newcomer biography.'),
    ('3 George Pocaterra.pdf', 2276, 'Alberta newcomer biography.'),
    ('4 Jimmie Condon.pdf', 246, 'Alberta newcomer biography.'),
    ('5 John Ware.pdf', 636, 'Alberta newcomer biography. John Ware is a strong search topic.'),
    ('6 Stephan Stephansson.pdf', 1119, 'Alberta newcomer biography.'),
    ('7 Wong Yet.pdf', 224, 'Alberta newcomer biography.'),
])
PDFS += P('grammar', 'la', 'Grammar & spelling', 'strong', 2, [
    ('Gr. 5 Grammar Review Study Guide.pdf', 30, 'Study guide.'),
    ('Gr4-6 Must Know List.pdf', 50, 'Spelling list.'),
])
PDFS += P('writing', 'la', 'Narrative writing', 'strong', 2, [
    ('GraphOrg - Mountain.pdf', 26, 'Story mountain organizer.'), ('Personal Narrative Guide.pdf', 731, 'Guide.'),
    ('Character Traits.pdf', 2049, ''), ('Character Development.pdf', 2491, ''),
    ('Leads for Narratives.pdf', 126, ''), ('Ideas for Short Stories.pdf', 39, ''),
    ('Parts of a Story.pdf', 1919, ''), ('Elements of Fiction.pdf', 563, ''),
    ('Gr 5 Story Rubric Website.pdf', 74, 'Rubric.'),
    ('Pixar 6 Parts of a Story.pdf', 4231, 'Goes with Pixar Story Rules page.'),
])
PDFS += P('reading', 'la', 'Novel studies (Hatchet)', 'strong', 2, [
    ('Chapter 1-5 Questions.pdf', 38, 'Hatchet.'), ('Chapter 6-10 Questions.pdf', 41, 'Hatchet.'),
    ('Chapter 11-15 Questions.pdf', 36, 'Hatchet.'), ('Chapter 16-19 Questions.pdf', 37, 'Hatchet.'),
    ('Hatchet Final Project.pdf', 309, 'Hatchet.'), ('Novel Study Guide 2015.pdf', 68, 'Wonder/novel study guide.'),
])

TEXTBOOK_NOTE = ('Scanned Voices of Canada chapter. Daniel confirmed (Dec 1 2026) he may share it: '
                 'link it as a printable from the matching lesson.')

# Images linked as resources (not page decoration). keep-file unless noted.
IMAGES = [
    ('Expanded Form.png', 'math', 'place-value', 'Place value forms.'),
    ('Standard Form.png', 'math', 'place-value', 'Place value forms.'),
    ('Benchmark Estimation.png', 'math', 'place-value', 'Estimation.'),
    ('World Flags.png', 'social', 'regions-of-canada', '12 MB image. Compress/replace.'),
    ('Map w Capitals - Labelled.gif', 'social', 'regions-of-canada', 'Canada map.'),
    ('Map Provinces - Labelled.jpg', 'social', 'regions-of-canada', 'Canada map.'),
    ('World - Continents Labelled.jpg', 'social', 'regions-of-canada', 'World map.'),
    ('World - Oceans and Seas.png', 'social', 'regions-of-canada', 'World map.'),
    ('Understanding A Coat of Arms.jpg', 'social', 'stories-of-canada', 'CPR lesson (A Mari Usque Ad Mare).'),
    ('how-sergeant-preston-became-a-mountie.jpg', 'social', 'stories-of-canada', 'Old comic scan; check copyright.'),
    ('the-case-that-made-him-a-sergeant.jpg', 'social', 'stories-of-canada', 'Old comic scan; check copyright.'),
    ('Water Cycle.jpg', 'science', 'weather', 'Diagram.'),
    ('Alberta Wetlands.png', 'science', 'wetlands', 'Map.'),
    ('Without Wetlands.png', 'science', 'wetlands', 'Infographic.'),
    ('Magnet Types.jpg', 'science', 'electricity', 'Diagram.'),
    ('COPS Checklist.jpg', 'la', 'writing', 'Editing checklist.'),
]

# Old URLs that 404 today but appear in old links (earlier iWeb version of the site).
LEGACY = [
    ('Math.html', 'math.html'), ('Science.html', 'science.html'),
    ('Math-MarchMadness.html', 'math-marchmadness.html'),
    ('LA-PixarStoryRules.html', 'languagearts-pixarstoryrules.html'),
    ('Science-ClassroomChemistryLinks.html', 'science/matter/mixtures.html'),
    ('Pictures/Pages/NWMP_Troop_Pictures.html', 'socialstudies-nwmp-links.html'),
    ('regionsofcanada/index.html', 'regionsofcanada/regions-index.html'),  # live 200 duplicate of the hub
    ('the-case-that-made-him-a-sergeant-2.jpg', EW + 'the-case-that-made-him-a-sergeant.jpg'),
]

# Private or copyrighted files. The first group was still LIVE on Dec 1 2026 (found via Search Console)
# under News/ewExternalFiles/ and must be deleted from GoDaddy; .htaccess also answers 404 for every path here.
# Never restore, link or redirect them.
GONE_LIVE = [
    'News/ewExternalFiles/Student Names.pdf',
    'News/ewExternalFiles/Room 17 Class List.pdf',
    'News/ewExternalFiles/HS Consent 2021.pdf',
    'News/ewExternalFiles/OnlineGuide_HowtoOrder_Final.pdf',
    'News/ewExternalFiles/Terry Fox Notice 2018.pdf',
    'News/ewExternalFiles/Wonder - Book.pdf',
    'News/ewExternalFiles/Tuck Everlasting.pdf',
    'News/ewExternalFiles/Book - Full Text.pdf',
]
GONE = GONE_LIVE + [
    'News/Entries/2018/1/ewExternalFiles/Room 17 Class List.pdf',
    'News/Entries/2019/1/ewExternalFiles/Student Names.pdf',
    'News/Entries/2021/9/ewExternalFiles/HS Consent 2021.pdf',
    'News/Entries/2021/5/ewExternalFiles/HS Consent 2021.pdf',
    'News/Entries/2022/5/ewExternalFiles/HS Consent 2021.pdf',
    'News/Entries/2018/9/ewExternalFiles/Terry Fox Notice 2018.pdf',
    'News/Entries/2018/9/ewExternalFiles/OnlineGuide_HowtoOrder_Final.pdf',
    'News/Entries/2021/3/ewExternalFiles/Tuck Everlasting.pdf',
    'News/Entries/2022/5/ewExternalFiles/Tuck Everlasting.pdf',
    'News/Entries/2022/1/ewExternalFiles/Wonder - Book.pdf',
    'News/Entries/2022/4/ewExternalFiles/Book - Full Text.pdf',
]

# Live files NOT in sitemap.xml, found through Search Console and checked (HTTP 200) on Dec 1 2026.
# path, subject, unit, action, new_home, note
EXTRA_LIVE = [
    ('regionsofcanada/ewExternalFiles/Ch 5 Interior Plains Questions.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Questions for the Voices of Canada chapter.'),
    ('regionsofcanada/ewExternalFiles/Ch 6 Cordillera Questions.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Questions for the Voices of Canada chapter.'),
    ('regionsofcanada/ewExternalFiles/Ch 4 Canada Shield Questions.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Questions for the Voices of Canada chapter.'),
    ('regionsofcanada/ewExternalFiles/Ch 3 Great Lakes Questions.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Questions for the Voices of Canada chapter.'),
    ('regionsofcanada/ewExternalFiles/Ch 3 Great Lakes St Lawrence Questions.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Questions for the Voices of Canada chapter.'),
    ('regionsofcanada/ewExternalFiles/Arctic Region Review Questions.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Review questions.'),
    ('regionsofcanada/ewExternalFiles/Atlantic Region Qs.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Review questions.'),
    ('regionsofcanada/ewExternalFiles/Interior Plains Roadblock & Detour.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Older copy of the game.'),
    ('regionsofcanada/ewExternalFiles/RBlock & Detour.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Older copy of a region game.'),
    ('regionsofcanada/ewExternalFiles/CanadaPipelineMap.png', 'social', 'regions-of-canada', 'keep-file', '', 'Map image (1.7 MB).'),
    ('ewExternalFiles/World - StudyGuide.pdf', 'social', 'regions-of-canada', 'keep-file', '', 'Older world study guide.'),
    ('ewExternalFiles/Electricity Project.pdf', 'science', 'electricity', 'keep-file', '', '37 clicks. Project.'),
    ('ewExternalFiles/Electricity Project Rubric.pdf', 'science', 'electricity', 'keep-file', '', 'Rubric.'),
    ('ewExternalFiles/Series Parallel Explained.pdf', 'science', 'electricity', 'keep-file', '', 'Series vs parallel circuits.'),
    ('News/ewExternalFiles/Series Parallel Explained-2.pdf', 'science', 'electricity', 'keep-file', '', '59K impressions: "series and parallel circuits" is a lesson to build.'),
    ('ewExternalFiles/Batteries in Series & Parallel.pdf', 'science', 'electricity', 'keep-file', '', ''),
    ('ewExternalFiles/Mixtures Notes.pdf', 'science', 'matter', 'keep-file', '', 'Older copy.'),
    ('News/ewExternalFiles/Mixtures Notes.pdf', 'science', 'matter', 'keep-file', '', 'Older copy.'),
    ('ewExternalFiles/Separating Mixtures.pdf', 'science', 'matter', 'keep-file', '', 'Older copy.'),
    ('News/ewExternalFiles/Separating Mixtures.pdf', 'science', 'matter', 'keep-file', '', 'Older copy.'),
    ('News/ewExternalFiles/Scientific Method.pdf', 'science', 'matter', 'keep-file', '', 'Older copy.'),
    ('ewExternalFiles/WetlandEcosystemsStudyGuide.pdf', 'science', 'wetlands', 'keep-file', '', 'Older study guide.'),
    ('ewExternalFiles/Study Guide & Unit Review.pdf', 'science', 'matter', 'keep-file', '', 'Unit review (subject unverified).'),
    ('News/ewExternalFiles/Adaptations Project 2022.pdf', 'science', 'wetlands', 'keep-file', '', 'Project.'),
    ('News/ewExternalFiles/Transformations Notes 2017.pdf', 'math', 'geometry-measurement', 'keep-file', '', 'Older copy.'),
    ('News/ewExternalFiles/2. DMSB Danger Zones.pdf', 'math', 'whole-number-operations', 'keep-file', '', 'Long division common mistakes. Worth an HTML section.'),
    ('News/ewExternalFiles/Fact Frenzy.pdf', 'math', 'whole-number-operations', 'keep-file', '', 'Fact fluency.'),
    ('News/ewExternalFiles/Fact Fluency Explained.pdf', 'math', 'whole-number-operations', 'keep-file', '', 'Fact fluency (parent letter?).'),
    ('News/ewExternalFiles/Parts of a Graph to Label.pdf', 'math', 'data-probability', 'keep-file', '', ''),
    ('News/ewExternalFiles/Lesson 2 - Line Vocabulary.pdf', 'math', 'geometry-measurement', 'keep-file', '', ''),
    ('News/ewExternalFiles/Skip Counting.docx', 'math', 'whole-number-operations', 'keep-file', '', 'Word file.'),
    ('ewExternalFiles/Take Your Chances.pdf', 'math', 'data-probability', 'keep-file', '', 'Older copy.'),
    ('ewExternalFiles/The Elimination-1.pdf', 'math', 'data-probability', 'keep-file', '', ''),
    ('ewExternalFiles/2021 March Madness Bracket.pdf', 'math', 'data-probability', 'keep-file', '', ''),
    ('News/ewExternalFiles/Study Guide 2019.pdf', 'science', '', 'keep-file', '', 'Subject unverified.'),
    ('News/ewExternalFiles/Lesson 1 Intro Notes.pdf', 'social', '', 'keep-file', '', 'Subject unverified.'),
    ('News/ewExternalFiles/Where in the World does my Family come from.pdf', 'social', 'stories-of-canada', 'keep-file', '', 'Family heritage assignment.'),
    ('ewExternalFiles/1. Sept 12 - Regular.pdf', 'class', '', 'review', '', 'Dated class handout (spelling list?). Daniel to check.'),
    ('ewExternalFiles/2. Sept 26.pdf', 'class', '', 'review', '', 'Dated class handout. Daniel to check.'),
    ('pictures/nwmptroops.html', 'class', '', 'retire', 'socialstudies-nwmp-links.html', 'Class photo page.'),
    ('pictures/innovationweek.html', 'class', '', 'retire', 'index.html', 'Class photo page.'),
    ('pictures/photoresidencytrip.html', 'class', '', 'retire', 'index.html', 'Class photo page.'),
    ('pictures/wetlandsfieldtrip.html', 'class', '', 'retire', 'science/wetland-ecosystems/index.html', 'Class photo page.'),
    ('pictures/outdoored.html', 'class', '', 'retire', 'index.html', 'Class photo page.'),
    ('pictures/fishcreekpark.html', 'class', '', 'retire', 'index.html', 'Class photo page.'),
    ('News/Entries/2014/11/13_Its_C..._C..._Cold_-_November_Update.html', 'class', '', 'retire', 'index.html', '2014 newsletter still on server.'),
    ('News/Entries/2015/9/yall-ready-for-this---september-update.html', 'class', '', 'retire', 'index.html', '2015 newsletter still on server.'),
]

# Mistyped or extensionless URLs Google has seen (404 today, Search Console impressions).
TYPOS = [
    ('regionsofcanada/appalachian-region.html', 'regionsofcanada/atlantic-region.html'),
    ('regionsofcanada/great-lakes-st-lawrence-region.html', 'regionsofcanada/great-lakes-and-st-lawrence-region.html'),
    ('regionsofcanada/cordillera-region', 'regionsofcanada/cordillera-region.html'),
    ('regionsofcanada/interior-plains-regions', 'regionsofcanada/interior-plains-regions.html'),
    ('regionsofcanada/arctic-region', 'regionsofcanada/arctic-region.html'),
    ('regionsofcanada/arctic-region/', 'regionsofcanada/arctic-region.html'),
    ('regionsofcanada/atlantic-region', 'regionsofcanada/atlantic-region.html'),
    ('regionsofcanada/Atlantic-Region', 'regionsofcanada/atlantic-region.html'),
    ('regionsofcanada/interior-plain-regions.html', 'regionsofcanada/interior-plains-regions.html'),
    ('regionsofcanada/interior-pains-regions.html', 'regionsofcanada/interior-plains-regions.html'),
    ('regionsofcanada/interior_plains-regions.html', 'regionsofcanada/interior-plains-regions.html'),
    ('regionsofcanada/great-lakes-and-st-lawrenceregion.html', 'regionsofcanada/great-lakes-and-st-lawrence-region.html'),
    ('regionsofcanada/great-lawrence-region.html', 'regionsofcanada/great-lakes-and-st-lawrence-region.html'),
    ('regionsofcanada/regionsofcanada/cordillera-region.html', 'regionsofcanada/cordillera-region.html'),
    ('regionsofcan/cordillera-region.html', 'regionsofcanada/cordillera-region.html'),
    ('regionsofcan/interior-plains-regions.html', 'regionsofcanada/interior-plains-regions.html'),
    ('regionsofcan/canadian-shield-region.html', 'regionsofcanada/canadian-shield-region.html'),
    ('regionsofcan/great-lakes-and-st-lawrence-region.html', 'regionsofcanada/great-lakes-and-st-lawrence-region.html'),
    ('pictures/', 'index.html'),
]

# Old top-level pages that now redirect into the new unit pages (checked Dec 8 2026).
MOVED = {'stem.html': 'science/coding-design/index.html', 'polsky.html': 'grown-ups.html', 'science-weatherlinks.html': 'science/weather-climate/index.html', 'science-weathertypesofclouds.html': 'science/weather-climate/clouds.html', 'science-weatherinstruments.html': 'science/weather-climate/measuring-weather.html', 'science-weathersymbols.html': 'science/weather-climate/measuring-weather.html', 'science-wetlandslinks.html': 'science/wetland-ecosystems/index.html', 'science-chemistrylinks.html': 'science/matter/mixtures.html', 'science-electricitymagnetismlinks.html': 'science/energy-resources/electric-circuits.html'}

# Root pages that EverWeb mis-linked from inside News posts (News/Entries/<year>/<page>), all 404.
TOP_LEVEL = {'polsky.html', 'stem.html', 'math.html', 'science.html', 'social-studies.html', 'languagearts.html',
             'math-marchmadness.html', 'science-chemistrylinks.html', 'science-weathertypesofclouds.html',
             'science-weatherinstruments.html', 'science-weathersymbols.html', 'science-weatherlinks.html',
             'science-wetlandslinks.html', 'science-electricitymagnetismlinks.html', 'languagearts-pixarstoryrules.html',
             'social-studies-famousfive.html', 'socialstudies-cpr.html', 'socialstudies-newcomerslinks.html',
             'pictures/carkits.html', 'pictures/firstday.html', 'pictures/index.html'}
REGION_PAGES = [p[0].split('/')[1] for p in PAGES if p[0].startswith('regionsofcanada/')]


def load_gsc():
    gsc = {}
    for line in (Path(__file__).parent / 'gsc_pages.tsv').read_text().splitlines():
        if line and not line.startswith('#'):
            path, c, i = line.split('\t')
            gsc[path] = (int(c), int(i))
    return gsc


def enc(path):
    return quote(path, safe="/-_.~&'()")  # matches EverWeb's encoding (& kept, space -> %20)


def main():
    rows, redirects = [], []
    head = ['old_url', 'kind', 'subject', 'unit', 'title', 'old_topic', 'new_curriculum_fit', 'action',
            'new_home', 'priority', 'size_kb', 'in_sitemap', 'notes']
    for (p, subj, unit, title, words, topic, fit, action, home, prio, note) in PAGES:
        rows.append([p, 'page', subj, unit, title, topic, fit, action, home, prio, '', 'yes', f'{words} words. {note}'])
        if action in ('redirect', 'retire'):
            redirects.append({'from': p, 'to': home, 'reason': action})
    for n in NEWS + NEWS_NOT_IN_SITEMAP:
        p = 'News/Entries/' + n
        rows.append([p, 'news-post', 'class', '', n.split('/')[-1].replace('---', ' - ').replace('.html', ''), 'Class newsletter',
                     'n/a', 'retire', 'index.html', 3, '', 'no' if n in NEWS_NOT_IN_SITEMAP else 'yes',
                     'Class newsletter for parents. Retire.'])
        redirects.append({'from': p, 'to': 'index.html', 'reason': 'retire'})
    for d in PDFS:
        path = d['name'] if '/' in d['name'] else EW + d['name']
        note = d['note'] or (TEXTBOOK_NOTE if d['topic'].startswith('Voices of Canada') else '')
        in_sm = 'no' if 'Not in sitemap' in note or 'not in sitemap' in note else 'yes'
        home = 'keep (link from ' + d['unit'] + ')' if d['action'] == 'keep-file' else 'Daniel to decide'
        rows.append([enc(path), 'pdf', d['subject'], d['unit'], d['name'].split('/')[-1][:-4], d['topic'], d['fit'],
                     d['action'], home, d['prio'], d['kb'] or '', in_sm, note])
    for name, subj, unit, note in IMAGES:
        rows.append([enc(EW + name), 'image', subj, unit, name, '', '', 'keep-file', f'keep (link from {unit})', 3, '', 'no', note])
    for old, new in LEGACY:
        rows.append([old, 'legacy-url', '', '', '', '', '', 'redirect', new, 2, '', 'no', 'Old link target; 404 or duplicate today.'])
        redirects.append({'from': old, 'to': new, 'reason': 'legacy'})
    for g in GONE:
        rows.append([enc(g), 'private-or-copyright', 'class', '', g.split('/')[-1], '', '', 'gone', '', '', '', 'no',
                     'Already 404. Must stay 404/410. Never restore or redirect.'])
    # EverWeb's broken relative links inside news posts
    for year in range(2017, 2024):
        for page in sorted(TOP_LEVEL):
            redirects.append({'from': f'News/Entries/{year}/{page}', 'to': page, 'reason': 'everweb-broken-link'})
        for r in REGION_PAGES + ['index.html']:
            to = 'regionsofcanada/' + (r if r != 'index.html' else 'regions-index.html')
            redirects.append({'from': f'News/Entries/{year}/regionsofcanada/{r}', 'to': to, 'reason': 'everweb-broken-link'})
    # News-post attachment copies that 404 but exist at the root /ewExternalFiles/
    ROOT_COPIES = {
        'News/Entries/2017/9/ewExternalFiles/Place Value Chart.pdf': 'Place Value Chart.pdf',
        'News/Entries/2018/9/ewExternalFiles/Place Value Chart.pdf': 'Place Value Chart.pdf',
        'News/Entries/2021/10/ewExternalFiles/Place Value Chart.pdf': 'Place Value Chart.pdf',
        'News/Entries/2017/9/ewExternalFiles/DMSB Explanation.pdf': 'DMSB Explanation.pdf',
        'News/Entries/2018/9/ewExternalFiles/DMSB Explanation.pdf': 'DMSB Explanation.pdf',
        'News/Entries/2022/4/ewExternalFiles/DMSB Explanation.pdf': 'DMSB Explanation.pdf',
        'News/Entries/2017/9/ewExternalFiles/Long Division Key & Notes.pdf': 'Long Division Key & Notes.pdf',
        'News/Entries/2018/9/ewExternalFiles/Long Division Key & Notes.pdf': 'Long Division Key & Notes.pdf',
        'News/Entries/2022/11/ewExternalFiles/Mixtures Notes-1.pdf': 'Mixtures Notes-1.pdf',
        'News/Entries/2022/11/ewExternalFiles/Scientific Method.pdf': 'Scientific Method-1.pdf',
        'News/Entries/2018/1/ewExternalFiles/All About Electricity.pdf': 'All About Electricity.pdf',
        'News/Entries/2018/4/19_January_Update_files/NWMP Brief History.pdf': 'NWMP Brief History.pdf',
        'News/Entries/2017/1/19_January_Update_files/NWMP Brief History.pdf': 'NWMP Brief History.pdf',
        'News/Entries/2022/5/ewExternalFiles/2. Equivalent Fractions-1.pdf': '2. Equivalent Fractions.pdf',
        'News/Entries/2019/4/ewExternalFiles/Regions Song Project.pdf': 'Regions Song Project.pdf',
    }
    for frm, to in ROOT_COPIES.items():
        redirects.append({'from': enc(frm), 'to': enc(EW + to), 'reason': 'news-attachment-copy'})

    for path, subj, unit, action, home, note in EXTRA_LIVE:
        kind = 'page' if path.endswith('.html') else ('image' if path.endswith('.png') else 'file')
        if action == 'retire':
            redirects.append({'from': enc(path), 'to': home, 'reason': 'retire'})
        rows.append([enc(path), kind, subj, unit, path.split('/')[-1].rsplit('.', 1)[0], '', '', action,
                     home or (f'keep (link from {unit})' if action == 'keep-file' else 'Daniel to decide'), 3, '', 'no',
                     'Live, not in sitemap (found via Search Console). ' + note])
    for old, new in TYPOS:
        rows.append([enc(old), 'typo-url', '', '', '', '', '', 'redirect', new, 2, '', 'no', 'Seen by Google; 404 today.'])
        redirects.append({'from': enc(old), 'to': new, 'reason': 'typo'})
    for r in rows:
        if r[7] == 'gone' and r[0] in {enc(g) for g in GONE_LIVE}:
            r[12] = 'STILL LIVE on Dec 1 2026 and indexed by Google: Daniel must delete it on GoDaddy. ' + r[12]
    gsc = load_gsc()
    from urllib.parse import unquote
    seen_paths = set()
    for r in rows:
        key = unquote(r[0])
        c, i = gsc.get(key, ('', ''))
        r[11:11] = [c, i]
        seen_paths.add(key)
    head[11:11] = ['gsc_clicks_16mo', 'gsc_impressions_16mo']
    missing = [p for p in gsc if p not in seen_paths]
    if missing:
        print('Search Console paths not in inventory:', missing)

    out = ROOT / 'content' / 'old-site'
    out.mkdir(parents=True, exist_ok=True)
    with open(out / 'inventory.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)
    for r in redirects:
        r['to'] = MOVED.get(r['to'], r['to'])
    hop = {r['from']: r['to'] for r in redirects if not r['from'].startswith('News/Entries/')}
    for r in redirects:
        r['to'] = hop.get(r['to'], r['to'])
    seen, uniq = set(), []
    for r in redirects:
        if r['from'] not in seen:
            seen.add(r['from'])
            uniq.append(r)
    (ROOT / 'content' / 'redirects.json').write_text(json.dumps({
        '_comment': 'Generated by tools/old_site/build_inventory.py. 301 redirects for old gradefive.mrpolsky.com URLs. '
                    'Paths are relative to the site root, URL-encoded as on the live server. Never add redirects for '
                    'content/old-site "gone" rows.',
        'gone': [enc(g) for g in GONE],
        'redirects': uniq}, indent=1, ensure_ascii=False) + '\n')
    kinds = {}
    for r in rows:
        kinds[(r[1], r[7])] = kinds.get((r[1], r[7]), 0) + 1
    print(f'{len(rows)} inventory rows, {len(uniq)} redirects')
    for k, v in sorted(kinds.items()):
        print(' ', k, v)


if __name__ == '__main__':
    main()
