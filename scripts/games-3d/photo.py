from PIL import Image,ImageFilter,ImageOps,ImageDraw,ImageChops
import numpy as np,os
N='/tmp/v/news/';A='/home/user/mrpolsky-grade-five/site/assets/games/3d/press/'
def fit(im,cx=.5,cy=.5):return ImageOps.fit(im.convert('RGB'),(960,676),Image.LANCZOS,centering=(cx,cy))
def save(im,n):im=ImageOps.autocontrast(im,cutoff=.5);im.save(A+n+'.webp',quality=82)
g=Image.open(N+'goat.jpg');w,h=g.size;c=g.crop((int(w*.1),int(h*.13),int(w*.95),int(h*.98)));save(fit(c,.3),'goat')
m=Image.open(N+'moose.jpg');w,h=m.size;save(fit(m.crop((int(w*.17),int(h*.16),int(w*.87),int(h*.92)))),'moose')
# owl from the sky to the library shelf
o=Image.open(N+'owl.jpg').convert('RGB');w,h=o.size;a=np.asarray(o).astype(float);sky=(a[...,2]-a[...,0]);M=np.clip((62-sky)/28,0,1);M=Image.fromarray((M*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
dr=ImageDraw.Draw(M);dr.rectangle((0,0,int(w*.45),int(h*.71)),fill=0) if 0 else None
box=(int(w*.48),int(h*.18),int(w*.82),int(h*.775));cut=o.crop(box);cm=M.crop(box)
lib=Image.open(N+'r-library.png').convert('RGB').crop((0,20,470,351)).resize((960,676),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3.5))
H=560;q=H/cut.height;cut=cut.resize((int(cut.width*q),H),Image.LANCZOS);cm=cm.resize(cut.size,Image.LANCZOS)
# keep the owl only: fade out the post under its feet
bg=lib.copy();pl=Image.open(N+'owl.jpg').convert('RGB');beam=pl.crop((int(w*.0),int(h*.77),w,int(h*.94))).rotate(-2.6,Image.BICUBIC,expand=False);beam=beam.crop((60,int(beam.height*.2),beam.width-60,int(beam.height*.82))).resize((960,118),Image.LANCZOS)
bg.paste(beam,(0,560));bg.paste(cut,(380,22),cm);save(bg,'owl')
p=Image.open(N+'r-pumpkin.png');save(fit(p),'pumpkin')
b=Image.open(N+'r-balloon.png').crop((120,50,860,571));save(fit(b),'balloon')
# the dog and its find
d=Image.open(N+'dog.jpg').convert('RGB');w,h=d.size;c=fit(d.crop((int(w*.12),int(h*.12),int(w*.92),h)),.4)
bn=Image.open(N+'r-bone.png');al=np.zeros((676,960),np.float32);yy,xx=np.mgrid[0:676,0:960];r=np.hypot((xx-470)/455,(yy-330)/215);al=np.clip((1-r)/.22,0,1)*np.clip((yy-165)/70,0,1);rgb=np.asarray(bn.convert('RGB')).astype(float);t=np.asarray(c)[520:640,640:900].reshape(-1,3).mean(0);s=rgb[520:600,300:700].reshape(-1,3).mean(0);rgb=np.clip(rgb*(t/s)*.8,0,255)
bn=Image.fromarray(rgb.astype('uint8')).resize((400,282),Image.LANCZOS);ma=Image.fromarray((al*255).astype('uint8')).resize((400,282),Image.LANCZOS);p=c.crop((455,205,515,255)).filter(ImageFilter.GaussianBlur(14));p=p.point(lambda v:v*.75);mm=Image.new('L',p.size,0);ImageDraw.Draw(mm).ellipse((10,8,50,42),fill=255);c.paste(p,(455,205),mm.filter(ImageFilter.GaussianBlur(6)));c.paste(bn,(560,400),ma);save(c,'fossil')
for k in('robot','slide'):
    if os.path.exists(N+'r-%s.png'%k):save(fit(Image.open(N+'r-%s.png'%k)),k)
