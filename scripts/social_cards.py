#!/usr/bin/env python3
"""Make the share images for every published page: 1200x630 (Facebook, X, LinkedIn, Discover) and 800x1200 Pinterest pins.

Each card shows the page's own hero picture and its own title, in one shared layout; the colours follow the subject
(Math blue, Social orange, Science teal, Language Arts amber) and the unit's accent colour.

    python3 scripts/build.py --production --launch     # builds dist/ (pages, search-index.json)
    python3 scripts/social_cards.py                    # needs node + the playwright package; writes site/assets/social/
    python3 scripts/build.py --production --launch     # pages now point at the new cards

Cards are committed, so the GitHub build needs no extra tools. Re-run after titles or hero art change.
"""
import html, json, os, re, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST, OUT = ROOT / 'dist', ROOT / 'site/assets/social'
THEME = {  # dark panel, footer band, accent text
    'Math': ('#0d2a63', '#0a1f4a', '#9cc1ff'), 'Social Studies': ('#5c230b', '#431808', '#ffc08a'),
    'Science': ('#06403b', '#042f2b', '#7ee8d8'), 'Language Arts': ('#4d2a06', '#391e04', '#ffd27a')}
DEFAULT = ('#102640', '#0a1a2e', '#9cc1ff')

ABBR = ('Mr.', 'Mrs.', 'Ms.', 'Dr.', 'St.', 'No.', 'vs.', 'e.g.', 'i.e.')

def sentences(d):
    """Split on sentence ends, but never after an abbreviation such as 'Mr.'."""
    out, cur = [], ''
    for w in d.split(' '):
        cur = (cur + ' ' + w).strip()
        if re.search(r'[.?!]$', w) and w not in ABBR and not re.search(r'\b\d\.$', w):
            out.append(cur)
            cur = ''
    return out + ([cur] if cur else [])

def blurb(desc, limit):
    """A short plain blurb: drop the 'Grade 5 lesson:' lead-in, keep whole sentences, never end on 'Mr.' or cut a word in half."""
    d = re.sub(r'^(Grade 5 [a-z ]*?(lesson|guide|unit)?:\s*)', '', desc.strip(), flags=re.I)
    d = re.sub(r'\s*(for )?Grade 5( [A-Za-z ]+)?\.$', '', d).strip() or d      # trailing "Grade 5 Social Studies." label adds nothing
    d = re.sub(r'\s*Grade 5 (Social Studies|Math|Science|Language Arts)\b[^.]*\.?\s*$', '', d).strip() or d   # closing "Grade 5 Social Studies lesson with a map..." label
    d = d.rstrip(' ,;:')
    d = d[:1].upper() + d[1:]
    d = d if re.search(r'[.?!)]$', d) else d + '.'
    if len(d) <= limit:
        return d
    out = ''
    for sent in sentences(d):
        if len((out + ' ' + sent).strip()) > limit:
            break
        out = (out + ' ' + sent).strip()
    if len(out) >= 40:
        return out
    cut = d[:limit].rsplit(' ', 1)[0].rstrip(' ,;:')
    for sep in (', ', ': ', '; '):
        if sep in cut[40:]:
            return cut[:cut.rfind(sep)].rstrip(' ,;:') + '.'
    return cut + '\u2026'

FOCUS = {  # art files whose subject sits in one corner: (css size, css position) so the card shows the subject, not empty sky
    'canada-regions.svg': ('auto 80%', '100% 50%'),
}

def slug(path):
    return re.sub(r'[^a-z0-9]+', '-', path.lower().replace('.html', '')).strip('-') or 'home'

def home_arts():
    out = []
    for uid in ('place-value', 'ancient-civilizations', 'flight-floating', 'hatchet'):
        p = ROOT / 'content/units' / f'{uid}.json'
        a = json.loads(p.read_text()).get('art') if p.exists() else None
        pa = next((q for q in (ROOT / 'site' / a, DIST / a) if a and q.exists()), None) if a else None
        if pa:
            out.append(pa)
    return out

def unit_arts(subject_id):
    """Pictures for pages that have no hero of their own: a subject page gets its units' art, the home page one per subject."""
    site = json.loads((ROOT / 'content/site.json').read_text())
    arts = []
    for s in site['subjects']:
        if subject_id and s['id'] != subject_id:
            continue
        for u in s['units']:
            p = ROOT / 'content/units' / f'{u["id"]}.json'
            a = json.loads(p.read_text()).get('art') if p.exists() else None
            pa = next((q for q in (ROOT / 'site' / a, DIST / a) if a and q.exists()), None) if a else None
            if pa and pa not in arts:
                arts.append(pa)
                if not subject_id:
                    break
    return arts

PHOTO_CACHE = Path(tempfile.gettempdir()) / 'g5-pin-photos'

def lesson_photos():
    """page path -> the first open-licensed photo of that lesson (downloaded once to a temp cache), for photo-led pins."""
    import urllib.request
    PHOTO_CACHE.mkdir(exist_ok=True)
    out = {}
    skip = set(json.loads((ROOT / 'content/pinterest-photo-skip.json').read_text())['skip'])
    for f in sorted((ROOT / 'content/units').glob('*.json')):
        for l in json.loads(f.read_text()).get('lessons', []):
            ph = next((p for p in (l.get('photos') or []) if p.get('w', 0) >= 600 and p.get('license')), None)
            if not ph or not l.get('path') or l['path'] in skip:
                continue
            dest = PHOTO_CACHE / re.sub(r'[^A-Za-z0-9._-]+', '_', ph['src'].rsplit('/', 1)[-1])[-120:]
            if not dest.exists() or dest.stat().st_size < 2000:
                ex = None
                for attempt in range(5):   # Wikimedia rate-limits bursts: go gently and back off on 429
                    try:
                        req = urllib.request.Request(ph['src'], headers={'User-Agent': 'Grade5SiteCardBot/1.0 (educational site pin images; one download per photo, cached)'})
                        dest.write_bytes(urllib.request.urlopen(req, timeout=30).read())
                        time.sleep(1.5)
                        break
                    except Exception as e_:
                        ex = e_
                        time.sleep(8 * (attempt + 1))
                else:
                    print('  photo skipped', l['path'], ex)
                    continue
            credit = ph['credit'] if ph.get('credit') != ph['license'] else ''
            out[l['path']] = {'file': str(dest), 'pos': ph.get('pos', '50% 50%'), 'credit': 'Photo: ' + (credit + ' \u00b7 ' if credit else '') + ph['license']}
    return out

def lesson_terms():
    """page path -> up to 4 of the lesson's own key words, for pins that have no photo (each pin then shows its own topic)."""
    out = {}
    for f in sorted((ROOT / 'content/units').glob('*.json')):
        for l in json.loads(f.read_text()).get('lessons', []):
            words = [v[0] for v in (l.get('vocab') or []) if isinstance(v, (list, tuple)) and v and 3 <= len(v[0]) <= 22]
            if l.get('path') and len(words) >= 3:
                pick = words[:4]
                while len(pick) > 3 and sum(map(len, pick)) > 38:   # long words: three tiles, so nothing is squeezed
                    pick.pop()
                out[l['path']] = pick
    return out

def main():
    photos = lesson_photos()
    terms = lesson_terms()
    idx = {e['p']: e for e in json.loads((DIST / 'search-index.json').read_text()) if '#' not in e['p']}
    site = json.loads((ROOT / 'content/site.json').read_text())
    by_path = {s['path']: s['id'] for s in site['subjects']}
    cards = []
    for f in sorted(DIST.rglob('*.html')):
        rel = str(f.relative_to(DIST))
        if rel.startswith('interactives/') or rel in ('404.html', 'offline.html'):
            continue
        t = f.read_text(errors='ignore')
        ent = idx.get(rel, {})
        m = re.search(r'--unit-art:url\(([^)]+)\);--unit-accent:(#[0-9a-fA-F]{3,8})', t)
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
        title = html.unescape(re.sub(r'<[^>]+>', '', h1.group(1))).strip() if h1 else ent.get('t', 'Grade 5')
        chips = None
        is_home = rel == 'index.html'
        if rel == 'index.html':
            chips = [('Math', '#6aa6ff'), ('Science', '#3fd9c4'), ('Social Studies', '#ff9a4d'), ('Language Arts', '#ffcf5a')]
            title = 'Grade 5'
        subject = ent.get('s') or next((s['title'] for s in site['subjects'] if s['path'] == rel), None)
        sid = next((s['id'] for s in site['subjects'] if s['title'] == subject), None)
        if m:
            arts = [DIST / 'assets' / m.group(1)]
            arts = [(DIST / 'assets' / m.group(1)).resolve()]
            accent = m.group(2)
        else:
            arts = home_arts() if rel == 'index.html' else unit_arts(sid)[:4]
            accent = None
        dark, band, acc2 = THEME.get(subject, DEFAULT)
        arts = [a for a in arts if a.exists()]
        if not arts:
            continue
        kicker = 'Grade 5 / ' + subject.upper() if subject else 'Grade 5'
        unit = ent.get('u') if ent.get('k') == 'Lesson' else None
        desc = ent.get('d', '')
        if rel == 'index.html':
            desc = 'Free lessons, videos, games and practice.'
        cards.append({'slug': slug(rel), 'title': title, 'kicker': '' if is_home else kicker, 'unit': unit, 'chips': chips,
                      'desc_wide': blurb(desc, 88), 'desc': blurb(desc, 185), 'kind': ent.get('k'), 'photo': photos.get(rel), 'terms': None if photos.get(rel) else terms.get(rel), 'arts': [str(a) for a in arts],
                      'accent': accent or acc2, 'dark': dark, 'band': band, 'accent2': acc2,
                      'fit': next((v for k, v in FOCUS.items() if str(arts[0]).endswith(k)), None) if len(arts) == 1 else None,
                      'vertical': ent.get('k') in ('Lesson', 'Unit', 'Subject') or rel == 'index.html'})
    OUT.mkdir(parents=True, exist_ok=True)
    for old in ([] if os.environ.get('ONLY') else OUT.iterdir()):
        old.unlink()
    with tempfile.TemporaryDirectory() as td:
        lst = Path(td) / 'cards.json'
        lst.write_text(json.dumps(cards))
        env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
        subprocess.run(['node', str(ROOT / 'scripts/social_cards_render.js'), str(lst), str(OUT)], check=True, env=env)

if __name__ == '__main__':
    main()
