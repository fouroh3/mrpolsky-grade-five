# Parity audit: Stories of Canada

Old pages (content/old-site/inventory.csv, unit = stories-of-canada): socialstudies-cpr.html (722 words), socialstudies-nwmp-links.html (158 words, links), socialstudies-newcomerslinks.html (371 words, links), social-studies-famousfive.html (440 words). Old page text could not be fetched in this build (old site blocked), so the audit is from the inventory rows and PDF names. A text-level check against the live pages is still open.

| Old item | Now lives at |
|---|---|
| CPR page (history of the railway, Craigellachie, coat of arms) | /socialstudies-cpr.html: Learn It, route interactive, worker voice, practice |
| Understanding A Coat of Arms.jpg | CPR lesson, Activities |
| Ch 8 Building Canada.pdf, Vocabulary-1.pdf | CPR lesson, Activities |
| NWMP links page, NWMP Brief History.pdf, Vocabulary-2.pdf | /socialstudies-nwmp-links.html, Activities |
| Sergeant Preston comic jpgs (2) | Not linked yet (copyright check, per inventory) |
| Newcomers links page, Promoting Settlement, Newcomers Diary, Where in the World, Ch 9, 7 Alberta bios | /socialstudies-newcomerslinks.html, Activities (11 files) |
| Famous Five page, 5 bios, 2 "About" PDFs, Milestones for Canadian Women | /social-studies-famousfive.html, Activities (8 PDFs + 3 links) |
| Ch 10, Ch 12, Stories of Canada Task, Rubric | Unit hub or votes lesson, Activities |
| Ch 11 We are a Country | New lesson 1, Activities |
| EN_TimelinePoster.pdf | Not linked: third-party source to check |

Count: old pages had about 30 PDFs/links; the unit links 31 printables and links, so M >= N.

Experiences chosen: Canada grows (scrub the map, quiz), railway ride (route with real map), March West (decision stops), homestead game (3-year sim), Persons Case court walk-through and voting timeline. Three things the old site could not do: real-map interactives, a playable homestead, imagined voices with sources. Gaps: no verified embeddable video yet (Heritage Minutes linked in Activities); old page text audit still to do.

## Round 1 (hiStories of Canada, Dec 2026)
- Unit renamed "hiStories of Canada" (same URLs).
- Growth map rebuilt on the Atlas of Canada Territorial Evolution layers: the North-West Territories now appears as a purple layer that shrinks (1870, 1898, 1905, 1999). Known limit: Ontario, Quebec and Manitoba are drawn at today's size.
- New lessons: Almost Not Canada (close calls: BC, Nova Scotia, PEI, Red River, Newfoundland) and The Pig War, each with a new interactive. Confederation and CPR lessons enriched (three reasons to join, conferences, Fathers of Confederation; CPR scandal, Van Horne, 1885 rebellion, time zones).
- Links added: Canadian Encyclopedia (Charlottetown, Cartier, Pacific Scandal, CPR, Pig War), Canada's History Pig War, Atlas of Canada, Heritage Minutes. All checked to load.
- Not source-verified (from general knowledge): BC terms, Nova Scotia 1867 seat counts, Newfoundland 1948 percentages, CPR track-laying figures. Still open: old-page link floor items (Canada Time Series maps, John A. Macdonald video, Historica Minutes for Macdonald/Cartier/Responsible Government, CBC Kids, John A: Birth of a Country) need exact URLs from Daniel's old page; shared-template items (lesson selector position, banner text legibility) are with the other thread.

## Round 2 (March West / Mounties and Newcomers)
- Old links page socialstudies-nwmp-links.html: all 40 links now in the March West and Mounties Then and Now lessons (general info, interactive history, videos, stories, 12 forts). YouTube links with the typo "yout-ube" on the old page were corrected. The old Historica Sam Steele URL is dead, so the Heritage Minutes index is linked instead.
- Old Newcomers links page: Advertising the West, 150 Years of Immigration, Promoting Settlement PDF, Letters from Settlers, Railways and Immigration, Settlement of the Western Plains video, Newcomers Diary PDF, Pier 21 Culture Trunks, What's in a Name links, and all Glenbow Mavericks themes are in the Newcomers lesson.
- Sources used for new content: Galt Museum A Tradition in Scarlet (March West, Canadian West prior to 1873, Treaties, Legacy chapters), Canadian Encyclopedia. The NWMP Brief History PDF and Vocabulary-2 PDF could not be read in the browser pane (blank viewer); both remain linked as printables. Not source-verified: Sam Steele ton-of-supplies rule, 1904 "Royal" title, place-name stories.
- New interactives: march-fix (Fix the March West plan), mountie-eras (then and now). Trail game march-west-lab remains as an Activity.

## Round 3 (World Wars, Remembrance, Famous Five)
- New lessons: Canada in the World Wars (political, economic, social change, with a lens interactive), Remembrance (poppy, In Flanders Fields, Calgary regiments, Bugle and the Passing Bell, with a short interactive), The Famous Five (five profiles, causes, firsts, Who am I? game), and The Persons Case (cause, disappointment, victory, reactions). The old URL social-studies-famousfive.html is the Famous Five lesson; the court walk-through now lives in The Persons Case.
- All 43 Famous Five links from the old page are in The Famous Five lesson (5 bios, 2 About PDFs, 5 per-person encyclopedia sets, 4 videos, context and achievement pages from the archived Alberta Heritage site, Milestones). The old "Reactions and Effects" link goes to everwebapp.com and may be dead.
- All old World Wars and Remembrance links (Veterans Affairs, Canadian War Museum, BBC, Canadian Letters, Over the Top, CBC Bugle and the Passing Bell and iTunes) are in the two war lessons. The CBC page returned Access Denied from our browser, so those links are unchecked.
- Not source-verified (general knowledge): Canadian service and casualty totals, Halifax Explosion toll, internment numbers, Calgary regiment details, McKinney, Parlby and Edwards biography details. Videos are linked, not embedded.

## Round 4 (story-first lessons, Dec 8 2026)
- New shared opt-in components: lesson `true_story` ("The true story": dated beats read aloud with Learn It, a "What if / think about it" close and named sources) and `wow_facts` ("Wait, really?" four-fact strip). CSS at the end of grade5.css; builders in extras.py and unit_pages.py.
- All 12 lessons now open with a true, checked story: the circus at Charlottetown, Newfoundland's 6,989-vote result, the pig war, the bent last spike, the police who could not find Fort Whoop-Up, the one-tonne Klondike rule, Winnie the bear, Private Price's last two minutes, the Barr colony and Lloydminster, Judge Murphy's first day, the Senate seat that was not theirs, and the 1914 Women's Parliament.
- Sources checked this round: Canadian Encyclopedia, Heritage Newfoundland, US National Park Service, Veterans Affairs Canada, Galt Museum NWMP site, CBC. Content is in tools/stories/add_true_stories.py (re-runnable).
- Dropped as unconfirmed: locust swarms on the March West, a Chilkoot Maxim gun, the "living tree" quote.


## Round 5 (videos, Dec 8 2026)
- 10 of 12 lessons now embed a video verified in the browser (oembed OK, playableInEmbed true, description read): Heritage Minutes for Macdonald, Nitro (Chinese CPR workers), Sam Steele, Vimy Ridge, John McCrae, Soddie, Emily Murphy and Nellie McClung; Cascade PBS on the Pig War; Famous 5 Foundation on the tea story. Each has "watch for" jobs and an after-video question. Winnie (Heritage Minute) is an extra link in the war lesson.
- The two Famous Five Heritage Minutes carry an honest-history note about the Alberta sterilization law.
- None yet for Almost Not Canada or the March West. Tools: tools/stories/add_videos.py.
- Photos still open (Wikimedia is blocked from the build container).

## Round 6 (fact and reading-level pass on the older lesson text, Dec 8 2026)
- Checked every number in the Learn It ideas against what we had verified. Fixed: 1871 population (3.7 million, was 3.5), Cypress Hills deaths now "about 20 to more than 30", an unsourced "31 recruits quit" removed, "that court said yes" now names the Privy Council, and Asian Canadian voting dates now read 1947 (Chinese, South Asian) and 1948 (Japanese).
- Split five over-long sentences (26 to 50 words) into short ones.
- Still not source-verified: Pig War British ship and sailor counts, "about 11 days" for the 1885 troop movement, Halifax Explosion and internment totals, Calgary regiment details (all standard figures, but not re-checked against a cited page this round).
- Photos: four public-domain Commons images were identified (Charlottetown delegates 1864, Ross's last-spike photo, Chilkoot packers, Harry Colebourn and Winnie) but not added; saving files from the browser to the computer was blocked.

## Round 7 (photos, Dec 8 2026)
- Four public-domain Wikimedia Commons photos, linked directly with credit and licence (shared `photo` field; self-host at the GoDaddy publish): Charlottetown delegates 1864 (Roberts, LAC), the last spike 1885 (Ross, LAC), packers on the Chilkoot Pass about 1898 (Hegg, MOHAI), Harry Colebourn and Winnie 1914 (Manitoba Provincial Archives). Each URL was loaded in the browser (all returned images). Not rendered in the build container, which cannot reach Commons.

## Round 8 (figures re-checked against cited pages, Dec 8 2026)
- Pig War: CE says peak was more than 400 American soldiers and five British warships with more than 1,000 men (text fixed; was 460 and 2,000). The "100 each" joint-occupation figure is unsourced, so it now says "a small force".
- Internment: CE gives 8,579 men interned (5,954 of Austro-Hungarian origin, mostly Ukrainian) and about 80,000 registered as enemy aliens (text fixed).
- Halifax Explosion about 2,000 deaths confirmed (CE: 1,946 by 2004). Troop movement in 1885: CE gives mobilization Mar 25 and arrival at Qu'Appelle by Apr 10, so "about two weeks" replaces "about 11 days".
- Still not re-checked: Calgary regiment details and the 22,000 Japanese Canadian figure (standard figures).

## Round 9 (interactive openings, Dec 8 2026)
- Persons Case lab: opens on a drawn journey scene (Edmonton, Ottawa, London) where the five women's tokens travel stop to stop, YES/NO stamps drop in, with Back/Next. "Who could vote?" is now a timeline of six bars that fill as you drag the year; tap a bar for its story.
- Mounties lab: each of the seven eras has a drawn scene (lone rider on a huge prairie, the marching column, Treaty 7 camps, the 1885 train, Chilkoot packers, the badge, the Musical Ride) with Back/Next.
- Both checked at 375 and 1000 px, light and dark, no JS errors or sideways scroll.
