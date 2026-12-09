"""Give every 'Meet the people' card a voice profile {sex, age} used by the Hear button.
The browser picks a matching installed voice and shifts pitch/speed (child higher, elder lower and slower).
Run: python3 tools/meet/voice_profiles.py"""
import json, pathlib, glob
R = pathlib.Path(__file__).resolve().parents[2]
F, M = 'f', 'm'
T = {  # name -> (sex, age)
 'Dani': (F, 'adult'), 'Sam': (M, 'adult'), 'Jordan': (M, 'adult'), 'Kiona': (F, 'adult'), 'Crowfoot': (M, 'elder'),
 'Marc': (M, 'adult'), 'Ines': (F, 'adult'), 'Étienne': (M, 'adult'), 'Jacques Cartier': (M, 'adult'), 'Donnacona': (M, 'elder'),
 'Mel': (F, 'adult'), 'Jules': (M, 'adult'), 'Elisapee': (F, 'adult'), 'Mathew': (M, 'adult'),
 'A railway worker': (M, 'adult'), 'Jerry Potts': (M, 'adult'), 'John Ware': (M, 'adult'), 'Stephan G.': (M, 'elder'),
 'Charles Ora Card': (M, 'elder'), 'George Pocaterra': (M, 'adult'), 'Jimmie Condon': (M, 'adult'), 'Josef and Endre': (M, 'adult'), 'Wong Yet': (M, 'elder'),
 'Emily Murphy': (F, 'adult'), 'Nellie McClung': (F, 'adult'), 'Louise McKinney': (F, 'adult'), 'Irene Parlby': (F, 'adult'), 'Henrietta Muir Edwards': (F, 'elder'),
 'An Egyptian farmer': (M, 'adult'), 'An Egyptian scribe': (M, 'adult'), "A Roman soldier": (M, 'adult'), 'A Sumerian schoolchild': (F, 'child'),
 'Roberta Bondar': (F, 'adult'), 'Mary Jackson': (F, 'adult'), 'Brian Robeson': (M, 'child'), 'Nellie Bly': (F, 'adult'), 'Terry Fox': (M, 'adult'),
 'Viola Desmond': (F, 'adult'), 'Marie Tharp': (F, 'adult'), 'Rosalind Franklin': (F, 'adult'), 'Ada Lovelace': (F, 'adult'), 'Mae Jemison': (F, 'adult'),
 'Winnie Foster': (F, 'child'), 'Jesse Tuck': (M, 'adult'), 'Auggie Pullman': (M, 'child'),
}
def look(name):
    for k, v in T.items():
        if name.startswith(k): return v
miss = []
for f in sorted(glob.glob(str(R / 'content/units/*.json'))):
    s = open(f, encoding='utf-8').read(); d = json.loads(s); n = 0
    for l in d.get('lessons', []):
        for c in l.get('meet') or []:
            if isinstance(c, dict) and 'qa' in c:
                v = look(c['name'])
                if not v: miss.append(c['name']); continue
                c['voice'] = {'sex': v[0], 'age': v[1]}; n += 1
    if not n: continue
    fmt = None
    for ind in (1, 2):
        for nl in ('', '\n'):
            for ea in (False, True):   # some unit files keep \\u escapes, so match the file's own style
                if json.dumps(json.loads(s), indent=ind, ensure_ascii=ea) + nl == s: fmt = (ind, nl, ea)
    assert fmt, f
    open(f, 'w', encoding='utf-8').write(json.dumps(d, indent=fmt[0], ensure_ascii=fmt[2]) + fmt[1]); print(pathlib.Path(f).name, n)
print('missing', miss)
