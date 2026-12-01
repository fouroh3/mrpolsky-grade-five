#!/usr/bin/env python3
"""Assemble the Stories of Canada interactives from templates + shared kit + map data.
Run: python3 tools/stories/build_interactives.py   (writes site/interactives/<name>/index.html)"""
import json, pathlib, sys
H = pathlib.Path(__file__).parent
ROOT = H.parent.parent
kit_css = (H/'kit.css').read_text(); kit_js = (H/'kit.js').read_text()
MAP = 'var MAP=' + (H/'map.json').read_text() + ';'
names = sys.argv[1:] or [p.stem for p in (H/'templates').glob('*.html')]
for n in names:
    t = (H/'templates'/f'{n}.html').read_text()
    t = t.replace('/*KIT_CSS*/', kit_css).replace('/*KIT_JS*/', kit_js).replace('/*MAP*/', MAP)
    out = ROOT/'site/interactives'/n; out.mkdir(parents=True, exist_ok=True)
    (out/'index.html').write_text(t); print(n, len(t)//1024, 'KB')
