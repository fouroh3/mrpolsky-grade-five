"""Builds site/interactives/whose-land/index.html from template.html + mapdata.js.
mapdata.js: Alberta outline (Natural Earth, public domain) and treaty-area polygons
(Government of Alberta open data 'Treaty Boundary', Open Government Licence - Alberta), simplified."""
import pathlib
h = pathlib.Path(__file__).parent
out = pathlib.Path(__file__).resolve().parents[2] / 'site/interactives/whose-land/index.html'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text((h / 'template.html').read_text().replace('/*MAPDATA*/', (h / 'mapdata.js').read_text()))
print('wrote', out)
