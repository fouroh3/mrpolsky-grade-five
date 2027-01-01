"""python sky.py name out [ev] [w]: an all-round sky picture for the game, a small soft one for light, and where its sun is"""
import sys,numpy as np;sys.path.insert(0,'/tmp/v')
import bpy,os
from PIL import Image
n,out=sys.argv[1:3];ev=float(sys.argv[3]) if len(sys.argv)>3 else 0;w=int(sys.argv[4]) if len(sys.argv)>4 else 4096
res='4k';f=f'/tmp/v/ph/{n}-4k.hdr' if os.path.exists(f'/tmp/v/ph/{n}-4k.hdr') else f'/tmp/v/ph/{n}/{n}.hdr'
i=bpy.data.images.load(f);W,H=i.size;a=np.empty(W*H*4,np.float32);i.pixels.foreach_get(a);a=a.reshape(H,W,4)[::-1,:,:3].copy()
L=a@[.3,.6,.1];k=np.unravel_index(L[:H*55//100].argmax(),L[:H*55//100].shape);el=90-(k[0]+.5)/H*180;u=(k[1]+.5)/W;az=(u-.5)*2*np.pi
print('SUN',out,'u',round(u,4),'elev',round(el,1),'dir',[round(float(x),3) for x in(np.cos(az)*np.cos(np.radians(el)),np.sin(np.radians(el)),np.sin(az)*np.cos(np.radians(el)))],'max',L.max(),'mean',a[:H//2].mean((0,1)),'size',W)
c=a*2**ev;x=c*.6;t=np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1);s=np.where(t<.0031308,t*12.92,1.055*np.maximum(t,1e-6)**(1/2.4)-.055)
D='/home/user/mrpolsky-grade-five/site/assets/games/3d/sky/';os.makedirs(D,exist_ok=True);im=Image.fromarray((np.clip(s,0,1)*255+np.random.uniform(0,.99,s.shape)).astype('uint8'));im.resize((w,w//2),Image.LANCZOS).save(D+out+'.webp',quality=84,method=6)
b=np.minimum(a,a.mean()*14);h,ww=128,256;b=b[:H//h*h,:W//ww*ww].reshape(h,H//h,ww,W//ww,3).mean((1,3));e=bpy.data.images.new('e',ww,h,float_buffer=True);q=np.ones((h,ww,4),np.float32);q[...,:3]=b[::-1];e.pixels.foreach_set(q.ravel());e.file_format='HDR';e.filepath_raw=D+out+'.hdr';e.save();print(os.path.getsize(D+out+'.webp')//1024,os.path.getsize(D+out+'.hdr')//1024)
