import json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
def B(when, title, text, where=None):
    d = {'when': when, 'title': title, 'text': text}
    if where: d['where'] = where
    return d
def merge(unit, S):
    p = os.path.join(ROOT, 'content', 'units', unit + '.json')
    d = json.load(open(p, encoding='utf-8'))
    by = {l['slug']: l for l in d['lessons']}
    bad = [k for k in S if k not in by]
    if bad: sys.exit('unknown slugs %s' % bad)
    for slug, (story, wow) in S.items():
        by[slug]['true_story'] = story
        by[slug]['wow_facts'] = {'items': [list(x) for x in wow]}
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=True, indent=1)
    open(p, 'a').write('\n')
    print(unit, 'ok', len(S))
