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
  Practice     practice questions, writing, a game that uses the same skill
  Connections  real world, go further, missions
  Activities   activities and extra help, grown-ups note
"""

import re

# (key, step) in the one true order. Anything not listed here is a bug: assemble() raises.
ORDER = [
    ('big_picture', 'start'), ('story', 'start'),
    ('learn', 'learn'),
    ('video', 'video'), ('video2', 'video'), ('check', 'video'), ('ad_early', 'video'),
    ('stories', 'explore'), ('meet', 'explore'), ('geo', 'explore'), ('explore', 'explore'), ('visit', 'explore'), ('lab', 'explore'), ('map', 'explore'),
    ('examples', 'examples'), ('misconception', 'examples'),
    ('guided', 'guided'), ('ad_break', 'guided'),
    ('practice', 'practice'), ('adaptive', 'practice'), ('write', 'practice'), ('game', 'practice'),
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
    # The rail label and the section it jumps to must say the same thing: if neither the small kicker nor the heading
    # carries the label, the kicker becomes the label.
    by_rank = dict(enumerate(ordered))
    fixed = {}
    for r, sid, lab in entries:
        k, bsid, html = by_rank[r]
        kick = re.search(r'<div class="section-kicker">([^<]*)</div>', html)
        head = re.search(r'<h2[^>]*>([^<]*)</h2>', html)
        text = ((kick.group(1) if kick else '') + ' | ' + (head.group(1) if head else '')).lower()
        if lab.lower() not in text and kick:
            fixed[r] = re.sub(r'(<div class="section-kicker">)[^<]*(</div>)', lambda m: m.group(1) + lab + m.group(2), html)
    ordered = [(k, sid, fixed.get(r, html)) for r, (k, sid, html) in enumerate(ordered)]
    return ''.join(b[2] for b in ordered), nav


def sync_kickers(html, secs):
    """For a page built from one string (unit hubs): make each "On this page" label appear in its section's kicker or heading."""
    for sid, lab in secs:
        m = re.search(r'id="%s"' % re.escape(sid), html)
        if not m:
            continue
        end = html.find('<section', m.end())
        seg_end = end if end != -1 else len(html)
        seg = html[m.start():seg_end]
        kick = re.search(r'(<(?:div|span) class="section-kicker">)([^<]*)(</)', seg)
        head = re.search(r'<h2[^>]*>([^<]*)</h2>', seg)
        text = ((kick.group(2) if kick else '') + ' | ' + (head.group(1) if head else '')).lower()
        if kick and lab.lower() not in text:
            seg = seg[:kick.start(2)] + lab + seg[kick.end(2):]
            html = html[:m.start()] + seg + html[seg_end:]
    return html
