"""The lesson backbone: one fixed order and one set of labels for every lesson on the site.

Every lesson builder hands its finished blocks to assemble(). A block is (key, section_id, html).
assemble() puts them in the same order on every page, and returns the "On this page" list
using the same step names everywhere. Extras (true stories, people, labs, maps, writing,
challenges...) live inside the step they belong to instead of becoming a section of their own.

  Start here   big picture + the story
  Learn It     the ideas, words, photos
  Video        the video, then the quick check ("Did it click?")
  Explore      true stories, people, labs, maps, interactives (the phone chat has its own rail entry, "Talk to someone")
  Examples     worked examples (Look closer in Social and Language Arts)
  Guided       guided practice
  Practice     practice questions, writing
  Connections  real world, go further, missions
  Activities   activities and extra help, grown-ups note
"""

# (key, step) in the one true order. Anything not listed here is a bug: assemble() raises.
ORDER = [
    ('big_picture', 'start'), ('story', 'start'),
    ('learn', 'learn'),
    ('video', 'video'), ('video2', 'video'), ('check', 'video'), ('ad_early', 'video'),
    ('stories', 'explore'), ('meet', 'explore'), ('geo', 'explore'), ('explore', 'explore'), ('visit', 'explore'), ('lab', 'explore'), ('map', 'explore'),
    ('examples', 'examples'), ('misconception', 'examples'),
    ('guided', 'guided'), ('ad_break', 'guided'),
    ('practice', 'practice'), ('write', 'practice'),
    ('connections', 'connections'), ('challenge', 'connections'), ('missions', 'connections'),
    ('research', 'activities'), ('activities', 'activities'), ('grownups', 'activities'),
]
RANK = {k: i for i, (k, _) in enumerate(ORDER)}
STEP_OF = dict(ORDER)

def label(step, humanities):
    return {'start': 'Start here', 'learn': 'Learn It', 'video': 'Video', 'explore': 'Explore',
            'examples': 'Look closer' if humanities else 'Examples', 'guided': 'Guided practice',
            'practice': 'Practice', 'connections': 'Connections', 'activities': 'Activities & extra help'}[step]

def assemble(blocks, humanities=False):
    """blocks: [(key, section_id, html)] -> (html_in_backbone_order, [(anchor_id, label)])."""
    for k, _, _ in blocks:
        if k not in RANK:
            raise KeyError(f'backbone: unknown block {k!r}')
    ordered = sorted((b for b in blocks if b[2]), key=lambda b: RANK[b[0]])
    # One rail entry per step (anchored at the first block of that step that is not the phone chat),
    # plus its own "Talk to someone" entry, so students can see at a glance that a chat is on the page.
    entries, seen = [], set()
    for r, (k, sid, _) in enumerate(ordered):
        st = STEP_OF[k]
        if k == 'meet':
            if sid:
                entries.append((r, sid, 'Talk to someone'))
            continue
        if st not in seen and sid:
            seen.add(st)
            # a lesson with a quick check but no video: the step is just "Quick check"
            entries.append((r, sid, 'Quick check' if (st == 'video' and k == 'check') else label(st, humanities)))
    nav = [(sid, lab) for _, sid, lab in sorted(entries)]
    return ''.join(b[2] for b in ordered), nav
