"""Adds the 'Whose Land Is This?' treaty map (site/interactives/whose-land) to the Explore slot of the
Indigenous and settlement lessons. Safe to re-run."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
FRAME = dict(type='interactive', name='whose-land', title='Whose Land Is This? Treaty map of Alberta', height=640)
PLAN = {
 'informed-citizenship': {
  'indigenous-voices': ('explore', dict(heading='Whose land are you on?', text='Alberta sits on the homelands of many Indigenous peoples, and most of it is covered by treaties. Tap a town to find its treaty area, then try the quiz.', description='Treaty areas and Métis Settlement locations come from Government of Alberta open data. It is a simplified teaching map, not an official one.')),
  'metis-nation': ('explore', dict(heading='Find the eight Métis Settlements', text='Look for the pink diamonds. They are Alberta’s eight Métis Settlements, the only recognized Métis land base in Canada. Tap one to learn more, then tap a treaty area to see how they fit together.', description='Treaty areas and Métis Settlement locations come from Government of Alberta open data. It is a simplified teaching map, not an official one.', query='metis=Kikino')),
  'truth-and-reconciliation': ('explore', dict(heading='Learn whose land you live on', text='Truth and reconciliation starts with knowing the truth about the land. Explore the treaty areas of Alberta and read two ways of remembering each treaty.', description='Treaty areas and Métis Settlement locations come from Government of Alberta open data. It is a simplified teaching map, not an official one.')),
 },
 'stories-of-canada': {
  'settling-the-west': ('geo', dict(heading='Before the homesteads: whose land was it?', text='Before newcomers could farm the prairies, treaties were made with First Nations. Tap the map to see which treaty covers the land where homesteaders settled.', description='Treaty areas come from Government of Alberta open data. It is a simplified teaching map, not an official one.', query='focus=6')),
  'the-march-west': ('geo', dict(heading='Where the Mounties rode: treaty land', text='The North-West Mounted Police rode into land that First Nations already called home, just as the numbered treaties were being signed. Tap the map to see Treaty 7 and its neighbours.', description='Treaty areas come from Government of Alberta open data. It is a simplified teaching map, not an official one.', query='focus=7')),
 },
}
for unit, lessons in PLAN.items():
    f = root / f'content/units/{unit}.json'
    d = json.loads(f.read_text())
    for l in d['lessons']:
        if l['slug'] in lessons:
            key, extra = lessons[l['slug']]
            l[key] = {**FRAME, **extra}
            print(unit, l['slug'], '->', key)
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
