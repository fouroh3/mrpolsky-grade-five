import sys,os;from PIL import Image
D='/home/user/mrpolsky-grade-five/site/assets/games/3d/ground/';os.makedirs(D,exist_ok=True)
for a in sys.argv[1:]:
    n,o=(a.split(':')+[a])[:2];i=Image.open(f'/tmp/v/ph/{n}/diff.jpg').convert('RGB').resize((1024,1024),Image.LANCZOS);i.save(D+o+'.webp',quality=76,method=6);j=Image.open(f'/tmp/v/ph/{n}/nor.jpg').convert('RGB').resize((512,512),Image.LANCZOS);j.save(D+o+'-n.webp',quality=78,method=6);import numpy as np;print(o,[int(x) for x in np.asarray(i).mean((0,1))],os.path.getsize(D+o+'.webp')//1024,os.path.getsize(D+o+'-n.webp')//1024)
