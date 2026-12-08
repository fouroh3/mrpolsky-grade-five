"""Shared helpers for Math round 3 (true stories, wow facts, verified videos, extra checks).
Each unit file defines DATA = {lesson_key: {...}} and calls apply(unit_id, DATA). Idempotent: overwrites these keys,
and only adds quick checks / activities / dig_deeper entries that are not already there (matched by text)."""
import json, pathlib, zlib
ROOT = pathlib.Path(__file__).resolve().parents[2]

def mc(q, right, wrong, pos, explain):
    """wrong = [(text, feedback)]. The right answer goes at index pos."""
    pos = zlib.crc32(q.encode()) % (len(wrong) + 1)  # spread correct answers across positions, deterministically
    ch = [w[0] for w in wrong]; fb = [w[1] for w in wrong]
    ch.insert(pos, right); fb.insert(pos, '')
    return {'q': q, 'choices': ch, 'answer': pos, 'explain': explain, 'feedback': fb}

def video(id, title, channel, minutes, notice, watch_for, after=None):
    return {'provider': 'youtube', 'id': id, 'title': title, 'channel': channel, 'minutes': minutes, 'notice': notice, 'watch_for': watch_for, **({'after': after} if after else {})}

def story(title, dek, beats, whatif=None, sources=None):
    s = {'title': title, 'dek': dek, 'beats': [dict(zip(('when', 'title', 'text', 'where'), b)) if len(b) == 4 else dict(zip(('when', 'title', 'text'), b)) for b in beats]}
    if whatif: s['whatif'] = {'title': whatif[0], 'text': whatif[1]}
    if sources: s['sources'] = sources
    return s

def wow(*items, title='Wait, really?'):
    return {'title': title, 'items': [list(i) for i in items]}

def act(t, prov, title, url, desc):
    return {'type': t, 'provider': prov, 'title': title, 'url': url, 'desc': desc}

def apply(unit_id, data):
    p = ROOT / f'content/units/{unit_id}.json'
    u = json.loads(p.read_text())
    hub = data.get('_hub', {})
    for k, v in hub.items():
        u[k] = v
    n = 0
    for l in u['lessons']:
        key = pathlib.PurePosixPath(l['path']).stem
        d = data.get(key)
        if not d: continue
        n += 1
        for k in ('video', 'true_story', 'wow_facts', 'wow'):
            if k in d: l[k] = d[k]
        def merge(old, new, key):
            m = {key(x): x for x in old}
            for x in new: m[key(x)] = x
            return list(m.values())
        l['quick_check'] = merge(l.get('quick_check', []), d.get('quick_check', []), lambda x: x['q'])
        l['activities'] = merge(l.get('activities', []), d.get('activities', []), lambda x: x['url'])
        l['dig_deeper'] = merge(l.get('dig_deeper', []), d.get('dig_deeper', []), lambda x: x['title'])
    missing = [k for k in data if k != '_hub' and k not in {pathlib.PurePosixPath(l['path']).stem for l in u['lessons']}]
    assert not missing, missing
    p.write_text(json.dumps(u, ensure_ascii=False, indent=2) + '\n')
    print(unit_id, 'patched', n, 'lessons')
