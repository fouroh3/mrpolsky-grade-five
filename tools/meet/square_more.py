"""Head-centred square crops for the Science/Math/LA/IC chat characters (same method as square_heads.py).
Sources were downloaded from Commons into /tmp/src (see photos_more.py for files, authors, licences).
Run from repo root: python3 tools/meet/square_more.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from square_heads import square
HEAD = {  # stem: (cx, top, chin) as fractions of the source image
 'hopper': (.53, .057, .563), 'carson': (.504, .011, .613), 'bfranklin': (.46, .131, .505), 'pascal': (.49, .114, .466),
 'douglass': (.54, .092, .492), 'stevin': (.47, .181, .634), 'kjohnson': (.46, .082, .506), 'nightingale': (.49, .088, .534),
 'webster': (.55, .151, .401), 'pjohnson': (.52, .14, .49), 'montgomery': (.49, .057, .375), 'fibonacci': (.494, .073, .313)}
out = pathlib.Path('site/assets/units/la/meet/sq'); out.mkdir(parents=True, exist_ok=True)
for stem, (cx, t, c) in HEAD.items():
    square(f'/tmp/src/{stem.lstrip("b") if stem=="bfranklin" else stem}.jpg', cx, t, c).save(out / f'{stem}.jpg', quality=90)
from PIL import Image
sheet = Image.new('RGB', (6 * 260, 2 * 260), 'white')
for i, stem in enumerate(HEAD):
    im = Image.open(out / f'{stem}.jpg').resize((250, 250)); m = Image.new('L', (250, 250), 0)
    from PIL import ImageDraw; ImageDraw.Draw(m).ellipse((0, 0, 249, 249), fill=255)
    sheet.paste(im, ((i % 6) * 260 + 5, (i // 6) * 260 + 5), m)
sheet.save('/tmp/sheet.png')
