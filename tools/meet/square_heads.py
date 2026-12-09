"""Make a square, head-centred copy of each chat portrait (so the chat circle and the card both show the whole head, centred).
Head = [cx, top, chin] as fractions of the source image (hair/hat top to chin). Sources are kept in /tmp/src while this runs."""
import json, glob, sys
import numpy as np
from PIL import Image, ImageFilter
HEAD = {  # key in photos.json: (source stem, cx, top, chin)
 'Marie Tharp': ('tharp', .62, .02, .38), 'Mae Jemison': ('mae', .58, .03, .29), 'Roberta Bondar': ('bondar', .345, .15, .41),
 'Rosalind Franklin': ('franklin', .39, .10, .50), 'Ada Lovelace': ('lovelace', .57, .08, .32), 'Mary Jackson': ('jackson', .58, .06, .54),
 'Nellie Bly': ('bly', .50, .05, .60), 'Terry Fox': ('fox', .68, .03, .20), 'Viola Desmond': ('viola', .46, .03, .57),
 'Jacques Cartier': ('cartier', .42, .04, .50), 'Donnacona': ('donnacona', .55, .11, .49), 'Crowfoot': ('crowfoot', .50, .33, .54),
 'An Egyptian farmer': ('farmer', .52, .015, .52), 'An Egyptian scribe': ('scribe', .50, .105, .29), 'A Sumerian schoolchild': ('schoolchild', .48, .02, .41),
 'A Roman soldier': ('soldier', .49, .17, .50), 'Brian Robeson': ('brian', .53, .01, .55), 'Auggie Pullman': ('auggie', .50, .05, .62),
 'Jerry Potts': ('potts', .52, .01, .48), 'Jimmie Condon': ('condon', .49, .12, .66), 'Josef and Endre Csavossy': ('josef', .49, .12, .60), 'Mathew': ('mathew', .51, .12, .64), 'Elisapee': ('elisapee', .45, .07, .37), 'Jules': ('jules', .50, .03, .15), 'Mel': ('mel', .50, .04, .20), 'Wong Yet': ('wongyet', .44, .058, .368), 'A railway worker': ('railway', .52, .03, .25), 'George Pocaterra': ('pocaterra', .44, .06, .25), 'Marc': ('marc', .54, .0, .53), 'Charles Ora Card': ('card', .47, .03, .58), 'Étienne': ('etienne', .51, .01, .49), 'Ines': ('ines', .50, .09, .47), 'Kiona': ('kiona', .50, .02, .42), 'Jordan': ('jordan', .545, .03, .50), 'Sam': ('sam', .53, .03, .45), 'Dani': ('dani', .50, .09, .47), 'Winnie Foster': ('winnie', .50, .03, .62), 'Jesse Tuck': ('jesse', .50, .02, .52)}
FILL = .60  # head fills this share of the circle
def square(path, cx, top, chin, out=512):
    im = Image.open(path).convert('RGB'); W, H = im.size
    hh = (chin - top) * H; S = hh / FILL
    x0 = cx * W - S / 2; y0 = (top + chin) / 2 * H - S / 2
    x0, y0, S = int(round(x0)), int(round(y0)), int(round(S))
    pl, pt = max(0, -x0), max(0, -y0); pr, pb = max(0, x0 + S - W), max(0, y0 + S - H)
    a = np.asarray(im)
    if pl or pt or pr or pb:
        p = np.pad(a, ((pt, pb), (pl, pr), (0, 0)), 'edge'); pim = Image.fromarray(p)
        blur = pim.filter(ImageFilter.GaussianBlur(max(6, S // 25)))
        mask = Image.new('L', pim.size, 255); mask.paste(0, (pl, pt, pl + W, pt + H))
        mask = mask.filter(ImageFilter.GaussianBlur(3))
        pim = Image.composite(blur, pim, mask) if False else Image.composite(blur, Image.fromarray(p), mask)
        # keep original pixels sharp inside
        pim.paste(im, (pl, pt)) if False else None
        im2 = pim
    else: im2 = im
    box = (x0 + pl, y0 + pt, x0 + pl + S, y0 + pt + S)
    return im2.crop(box).resize((min(out, S) if S < out else out,) * 2, Image.LANCZOS)
if __name__ == '__main__':
    ph = json.load(open('tools/meet/photos.json'))
    for k, (stem, cx, t, c) in HEAD.items():
        f = glob.glob(f'/tmp/src/{stem}.*')[0]
        sq = square(f, cx, t, c); name = stem + '.jpg'
        sq.save('site/assets/units/la/meet/sq/' + name, quality=90)
        e = ph[k]; e['src'] = 'assets/units/la/meet/sq/' + name; e.pop('box', None); e.pop('pos', None)
    json.dump(ph, open('tools/meet/photos.json', 'w'), indent=1, ensure_ascii=False); open('tools/meet/photos.json', 'a').write('\n')
