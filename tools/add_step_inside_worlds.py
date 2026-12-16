"""Wire the three Grade 5 Math and Science "step inside" worlds into their units and lessons.
Idempotent: run it again and it rewrites the same keys. Worlds live in site/worlds/<name>/ (see CONTRIBUTING.md).
  weather-climate  -> water-cycle         (The Water Cycle Walk)
  body-systems     -> digestion           (The Food Journey)
  place-value      -> number-line-city    (Decimal Avenue)
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
U = ROOT / 'content/units'

WORLDS = {
    'weather-climate': {
        'unit': {
            'name': 'water-cycle', 'nav': 'Walk the water cycle', 'kicker': 'Step inside it',
            'heading': 'The Water Cycle Walk: follow one drop',
            'text': 'Walk from a sunny sea to a cloud ridge, up a snowy mountain and down a river. Turn the Sun up and down, change the air temperature, and watch the snow line move. Or ride along as one drop of water around the whole cycle.',
            'facts': ['Five stops: evaporation, transpiration, condensation, precipitation and collection', 'One model: the Sun, the air temperature and the humidity decide everything you see', 'Ride a drop around the whole cycle'],
            'cta': 'Enter the Water Cycle Walk', 'image': 'assets/units/weather-climate/world/water-cycle.jpg',
            'alt': 'A 3D landscape: a snow-capped mountain under rain clouds, a river running down to a blue sea.'},
        'lessons': {
            'water-cycle': {'name': 'water-cycle', 'stop': 'evaporation', 'n': 1, 'title': 'Stop 1: The Sun heats the sea', 'text': 'Step inside the water cycle. Walk the sea, forest, cloud ridge, mountain and river, or ride along as a drop of water.'},
            'clouds': {'name': 'water-cycle', 'stop': 'condensation', 'n': 3, 'title': 'Stop 3: Rising air cools and clouds form', 'text': 'Lift an air parcel up the mountain and watch the vapour turn into a cloud at its dew point.'},
        }},
    'body-systems': {
        'unit': {
            'name': 'digestion', 'nav': 'Ride the food journey', 'kicker': 'Step inside it',
            'heading': 'The Food Journey: ride a bite through your body',
            'text': 'Shrink down and ride a bite of food from your mouth to the end of the digestive system. Chew it into smaller pieces, feel the squeeze of the food pipe, watch the stomach turn it to mush, and see nutrients move into the blood.',
            'facts': ['Five organs, with the lesson\'s own times: seconds, 10 seconds, 2 to 4 hours, 3 to 5 hours, 1 to 2 days', 'A clock shows how long since the bite was swallowed', 'Chew, swallow, churn and absorb for yourself'],
            'cta': 'Start the Food Journey', 'image': 'assets/units/body-systems/world/food-journey.jpg',
            'alt': 'Inside the small intestine: a pink tube lined with tiny fingers called villi, with glowing nutrients.'},
        'lessons': {
            'digestion': {'name': 'digestion', 'stop': 'mouth', 'n': 1, 'title': 'Stop 1: The mouth', 'text': 'Ride a bite of food through the whole digestive system and try each organ\'s job.'},
        }},
    'place-value': {
        'unit': {
            'name': 'number-line-city', 'nav': 'Walk Decimal Avenue', 'kicker': 'Step inside it',
            'heading': 'Decimal Avenue: a street where every spot is a number',
            'text': 'Walk down a street where each lamp post is a number. Zoom in by ten to turn one whole into tenths, then hundredths, then thousandths. Tap the road to drop a flag, visit the fraction buildings, and deliver parcels to decimal addresses.',
            'facts': ['Zoom in by ten with a button, the wheel or a pinch', 'Every place value has its own colour: ones, tenths, hundredths, thousandths', 'Six delivery jobs, from 0.4 to 2.355'],
            'cta': 'Walk Decimal Avenue', 'image': 'assets/units/place-value/world/decimal-avenue.jpg',
            'alt': 'A long city street with coloured lamp posts and number tags marking tenths along a painted number line.'},
        'lessons': {
            'math/place-value/decimals-on-a-number-line.html': {'name': 'number-line-city', 'stop': 'wholes', 'n': 1, 'title': 'Stop 1: Whole Plaza', 'text': 'Walk a street that is a number line. Zoom from 2 to 3, then 2.3 to 2.4, then find 2.355.'},
            'math/place-value/tenths-hundredths-thousandths.html': {'name': 'number-line-city', 'stop': 'tenths', 'n': 2, 'title': 'Stop 2: Tenths Avenue', 'text': 'Zoom in by ten and watch one whole split into tenths, hundredths and thousandths.'},
        }},
}

for unit_id, cfg in WORLDS.items():
    p = U / f'{unit_id}.json'; raw = p.read_text(); d = json.loads(raw)
    # keep each file's own JSON style (indent and escaping) so the diff stays small
    style = next((kw for kw in ({'indent': i, 'ensure_ascii': a} for i in (2, 1) for a in (False, True)) if json.dumps(d, **kw) == raw.rstrip('\n')), {'indent': 2, 'ensure_ascii': False})
    d['world'] = cfg['unit']
    for key, ws in cfg['lessons'].items():
        hit = [l for l in d['lessons'] if l.get('slug') == key or l.get('path') == key]
        assert len(hit) == 1, (unit_id, key)
        hit[0]['world_stop'] = ws
    p.write_text(json.dumps(d, **style) + ('\n' if raw.endswith('\n') else ''))
    print('wired', unit_id)
