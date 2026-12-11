"""Build the site search index (dist/search-index.json) by reading the finished HTML pages.

One record per page, plus one per vocabulary word, per "Meet the people" character and per embedded
interactive, so students can find a word like "surplus" or a person like "Kushim" directly.
Free, static and client-side: no service, no cost. Runs at the end of the build.
"""
import json, re
from html import unescape
from html.parser import HTMLParser

SKIP = {'script', 'style', 'svg', 'noscript', 'nav', 'aside', 'dialog', 'footer', 'header', 'template'}
SKIP_CLASS = ('ad-slot', 'ad-label', 'adsbygoogle', 'unit-companion', 'skip', 'breadcrumb', 'unit-section-nav', 'lesson-steps',
              'lesson-pager', 'quiz-', 'word-panel')
VOID = {'br', 'img', 'hr', 'input', 'meta', 'link', 'source', 'area', 'col', 'wbr', 'path', 'circle', 'rect', 'use', 'line'}
MAX_TEXT = 3000


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []        # (tag, skipping?)
        self.skip = 0
        self.in_main = False
        self.text = []
        self.heads = []        # [section_id, heading text]
        self.words = []        # (term, definition)
        self.people = []       # (name, role)
        self.acts = []         # interactive titles
        self.section = ''
        self.cur = None        # (kind, buffer) heading being read
        self.person = None
        self.asks = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get('class') or ''
        if tag == 'main':
            self.in_main = True
        if tag == 'iframe' and a.get('title') and self.in_main:
            self.acts.append(a['title'])
        if tag == 'button' and 'word-pill' in cls and a.get('data-term'):
            self.words.append((a['data-term'], a.get('data-def', '')))
        if tag in VOID:
            return
        skipping = tag in SKIP or any(c in cls for c in SKIP_CLASS) or 'hidden' in a and tag not in ('details',)
        self.stack.append((tag, skipping))
        if skipping:
            self.skip += 1
        if a.get('id') and tag in ('section', 'div', 'details', 'article') and self.in_main:
            self.section = a['id']
        if self.in_main and tag == 'article' and 'meet-card' in cls:
            self.person = {'name': '', 'role': ''}
            try:
                self.asks += [x['q'] for x in json.loads(a.get('data-meet', '[]')) if x.get('q')]
            except ValueError:
                pass
        if self.in_main and self.person is not None and tag == 'h3':
            self.cur = ['pname', []]
        elif self.in_main and self.person is not None and 'meet-role' in cls:
            self.cur = ['prole', []]
        elif self.in_main and not self.skip and tag in ('h2', 'h3') and 'quiz-question' not in cls:
            self.cur = [tag, []]

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.stack:
            t, sk = self.stack.pop()
            if sk:
                self.skip -= 1
            if t == tag:
                break
        if self.cur and tag in ('h2', 'h3', 'p', 'span', 'div'):
            kind, buf = self.cur
            s = re.sub(r'\s+', ' ', ''.join(buf)).strip()
            if kind in ('h2', 'h3') and tag == kind:
                if s:
                    self.heads.append([self.section, s])
                self.cur = None
            elif kind == 'pname' and tag == 'h3':
                if self.person is not None:
                    self.person['name'] = s
                self.cur = None
            elif kind == 'prole' and tag in ('p', 'span', 'div'):
                if self.person is not None:
                    self.person['role'] = s
                    if self.person['name']:
                        self.people.append((self.person['name'], s))
                    self.person = None
                self.cur = None
        if tag == 'main':
            self.in_main = False

    def handle_data(self, data):
        if self.in_main and self.cur:
            self.cur[1].append(data)
        if self.in_main and not self.skip:
            self.text.append(data)


def squash(s, n=None):
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:n] if n else s


def build(dist, pages, meta):
    """pages: [{'path','title','description'}]; meta: path -> {subject, unit, kind}. Returns the index list."""
    out, texts, seen_words = [], {}, set()
    order = sorted(pages, key=lambda p: meta.get(p['path'], {}).get('kind') == 'Unit')   # lessons first, so a word links to its lesson
    for p in order:
        if p['path'] in ('404.html', 'offline.html'):
            continue
        m = meta.get(p['path'], {'kind': 'Page'})
        rec = {'p': p['path'], 't': p['title'], 'd': p['description'], 'k': m['kind']}
        if m.get('subject'):
            rec['s'] = m['subject']
        if m.get('unit'):
            rec['u'] = m['unit']
        f = dist / p['path']
        if f.exists() and m['kind'] != 'Subject':
            pg = Page()
            pg.feed(f.read_text())
            body = squash(' '.join(pg.text) + ' ' + ' '.join(pg.asks))
            texts[p['path']] = body[:MAX_TEXT]
            heads = [h for h in pg.heads if h[1] and h[1].lower() != p['title'].lower()][:30]
            if heads:
                rec['h'] = heads
            for term, d in pg.words:
                key = (m.get('unit', ''), term.lower())
                if key in seen_words:
                    continue
                seen_words.add(key)
                out.append({'p': p['path'] + '#learn', 't': term, 'd': squash(unescape(d), 160), 'k': 'Word', 's': m.get('subject', ''),
                            'u': m.get('unit', ''), 'pt': p['title']})
            for name, role in pg.people:
                out.append({'p': p['path'] + '#meet', 't': name, 'd': role, 'k': 'Person', 's': m.get('subject', ''), 'u': m.get('unit', ''), 'pt': p['title']})
            for title in dict.fromkeys(pg.acts):
                out.append({'p': p['path'] + '#explore', 't': title, 'd': 'Interactive on ' + p['title'], 'k': 'Activity', 's': m.get('subject', ''),
                            'u': m.get('unit', ''), 'pt': p['title']})
        out.append(rec)
    return out, texts


def write(dist, pages, meta):
    idx, texts = build(dist, pages, meta)
    (dist / 'search-index.json').write_text(json.dumps(idx, ensure_ascii=False, separators=(',', ':')))
    (dist / 'search-text.json').write_text(json.dumps(texts, ensure_ascii=False, separators=(',', ':')))
    return len(idx)
