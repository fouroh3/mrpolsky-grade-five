"""Inject topic skins (tools/skins/<name>.css) into site/interactives/<name>/index.html.
Idempotent: replaces any earlier <style id="topic-skin"> block. Skins change look only, not behaviour."""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
names = sys.argv[1:] or [p.stem for p in sorted((ROOT/'tools/skins').glob('*.css'))]
for n in names:
    css = (ROOT/'tools/skins'/f'{n}.css').read_text()
    f = ROOT/'site/interactives'/n/'index.html'
    s = f.read_text()
    s = re.sub(r'<link id="topic-font"[^>]*>\n?', '', s)
    s = re.sub(r'<style id="topic-skin">.*?</style>\n?', '', s, flags=re.S)
    fonts = re.findall(r"@import url\('([^']+)'\);\n?", css)
    css = re.sub(r"@import url\('[^']+'\);\n?", '', css)
    links = ''.join(f'<link id="topic-font" rel="stylesheet" href="{u}">\n' for u in fonts)
    s = s.replace('</head>', f'{links}<style id="topic-skin">\n{css}</style>\n</head>', 1)
    f.write_text(s); print('skinned', n)
