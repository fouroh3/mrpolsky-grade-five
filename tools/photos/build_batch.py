"""Turn a short picks file into a merge_photos batch (adds the 960px upload.wikimedia.org src, size and page URL).

Usage: python3 tools/photos/build_batch.py picks/<unit>.json > tools/photos/batches/<unit>.json
picks = {"<unit-id>": {"<lesson>": [{file, w0, h0, credit, license, alt, caption, notice?, pos?}]}}
`file` is the Commons file name without "File:". w0/h0 = original pixel size from the Commons API.
"""
import hashlib, json, sys
from urllib.parse import quote

def build(picks):
    out = {}
    for unit, lessons in picks.items():
        for slug, items in lessons.items():
            res = []
            for p in items:
                name = p['file'].replace(' ', '_')
                h = hashlib.md5(name.encode()).hexdigest()
                w = min(960, p['w0'])
                hh = round(p['h0'] * w / p['w0'])
                q = quote(name, safe="(),!-_.~'")
                base = f'https://upload.wikimedia.org/wikipedia/commons/{"thumb/" if p["w0"] > 960 else ""}{h[0]}/{h[:2]}/{q}'
                src = f'{base}/{w}px-{q}' if p['w0'] > 960 else base
                d = {'src': src, 'w': w, 'h': hh, 'alt': p['alt'], 'caption': p['caption'], 'credit': p['credit'],
                     'license': p['license'], 'page': 'https://commons.wikimedia.org/wiki/File:' + quote(name, safe="(),!-_.~':"),
                     'pos': p.get('pos', '50% 50%')}
                if p.get('notice'): d['notice'] = p['notice']
                res.append(d)
            out.setdefault(unit, {})[slug] = res
    return out

if __name__ == '__main__':
    json.dump(build(json.load(open(sys.argv[1]))), sys.stdout, indent=1, ensure_ascii=False)
