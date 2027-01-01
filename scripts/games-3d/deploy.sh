# deploy.sh name [texsize] [blur]  pack a baked room into the site
cd /tmp/v; N=$1; O=$PWD/rt/$N; D=/home/user/mrpolsky-grade-five/site/assets/games/3d/$N; mkdir -p $D
for k in big props loose; do [ -f $O/raw-$k.glb ] && bash pack.sh $O/raw-$k.glb $D/$k.glb ${2:-1024} 80 14 >/dev/null & done; wait
python3 - $O $D <<'P'
import sys,glob,os
from PIL import Image,ImageFilter
for f in glob.glob(sys.argv[1]+'/lm-*.jpg'):Image.open(f).filter(ImageFilter.MedianFilter(5)).save(sys.argv[2]+'/'+os.path.basename(f)[:-4]+'.webp',quality=86,method=6)
P
[ -f $O/env.hdr ] && cp $O/env.hdr $D/; ls -la $D | awk '{print $5,$9}'
