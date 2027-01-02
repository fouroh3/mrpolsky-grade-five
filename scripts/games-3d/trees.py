"""pictures of real tree models from four sides, used for forests. python trees.py -- key model w h [elev]"""
import sys,re;sys.path.insert(0,'/tmp/v')
from kit import *
key,name,W,H=sys.argv[sys.argv.index('--')+1:][:4];W=int(W);H=int(H);el=14.0
wipe();import os
before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=PH+name+'/'+name+'.gltf');M=[o for o in bpy.data.objects if o not in before and o.type=='MESH']
R=[]
for o in M:R.append((o,len(o.data.polygons),[round(x,1) for x in o.dimensions],[round(x,1) for x in o.matrix_world.translation]))
print('PARTS',[(r[0].name,r[1],r[2],r[3]) for r in R][:12])
if len(M)>1 and max(r[1] for r in R)>200:
    # files with several separate plants: keep the one named first unless the parts overlap
    pass
import math
e=math.radians(el);groups=[M] if len(M)==1 or '--one' in sys.argv else [[o] for o in M]
only=[x[7:] for x in sys.argv if x.startswith('--keep=')]
if only:groups=[g for g in groups if re.search(only[0],g[0].name)]
def size(g):
    lo=Vector((1e9,)*3);hi=-lo
    for o in g:
        for c in o.bound_box:
            p=o.matrix_world@Vector(c);lo=Vector(map(min,lo,p));hi=Vector(map(max,hi,p))
    return lo,hi
if '--thick' in sys.argv:
    for g in groups:
        for o in g[:]:
            for a,z in((1.1,.97),(2.5,.9)):
                c=o.copy();link(c);c.rotation_euler.z+=a;c.scale=[v*z for v in c.scale];g.append(c)
if '--tuft' in sys.argv:
    random.seed(3);G2=[]
    for k in range(4):
        g=[]
        for i in range(46):
            o=random.choice(M).copy();link(o);r=random.random()**.7*.42;a=random.random()*6.28;o.location=(k*3+math.cos(a)*r,math.sin(a)*r*.6,0);o.rotation_euler.z=random.random()*6.28;o.scale=[v*random.uniform(.8,1.35)*(1.1-r) for v in o.scale];g.append(o)
        G2.append(g)
    for o in M:o.hide_render=True
    groups=G2
bpy.context.view_layer.update()
B=[size(g) for g in groups];h=max(b[1].z-b[0].z for b in B);r=max(max(b[1].x-b[0].x,b[1].y-b[0].y) for b in B)*.53
s=cycles(40,(W,H));s.render.film_transparent=True;bpy.context.view_layer.use_pass_normal=True;world('#ffffff',1);s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=24
ph=h*math.cos(e)+2*r*math.sin(e);asp=W/H;oh=max(ph*1.02,2*r/asp);print('SIZE',key,'h',h,'r',r,'ortho',oh,'w',oh*asp)
c=link(bpy.data.objects.new('cam',bpy.data.cameras.new('cam')));s.camera=c;c.data.type='ORTHO';c.data.sensor_fit='VERTICAL';c.data.ortho_scale=oh;c.data.clip_end=500
# save both passes as exr, then to pictures
s.render.image_settings.media_type='MULTI_LAYER_IMAGE';s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.cycles.use_denoising=False;s.cycles.samples=64
D='/tmp/v/rt/trees';os.makedirs(D,exist_ok=True)
import OpenEXR;from PIL import Image,ImageFilter
CO=[];NO=[]
for k in range(4):
    gi=k%len(groups);lo,hi=B[gi];T=Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z+h/2))
    for j,g in enumerate(groups):
        for o in g:o.hide_render=j!=gi
    a=k*math.pi/2+.3;d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));c.location=T+d*120;c.rotation_euler=d.to_track_quat('Z','Y').to_euler();f=f'{D}/{key}-{k}.exr';s.render.filepath=f;bpy.ops.render.render(write_still=True)
    X={};[X.update(p.channels) for p in OpenEXR.File(f).parts];kk=list(X);
    def get(w):
        v=[q for q in kk if w in q][0];p=X[v].pixels;return p
    if k==0:print('CH',kk)
    q=[x for x in kk if 'Combined' in x];im=X[q[0]].pixels if len(q)==1 else np.stack([X[[x for x in q if x.endswith('.'+ch)][0]].pixels for ch in 'RGBA'],2)
    q=[x for x in kk if 'Normal' in x];nn=X[q[0]].pixels if len(q)==1 else np.stack([X[[x for x in q if x.endswith('.'+ch)][0]].pixels for ch in 'XYZ'],2)
    al=np.clip(im[...,3],0,1);rgb=im[...,:3]/np.maximum(al,1e-3)[...,None]
    R3=np.array(c.matrix_world.to_3x3());nc=nn@R3;nc/=np.maximum(np.linalg.norm(nc,axis=2),1e-4)[...,None];nc[nc[...,2]<0]*=-1
    # leaf colour spread past the edge so there is no dark rim
    def spread(z,al):
        m=(al>.3).astype(np.float32);acc=z*m[...,None];w=m.copy();out=z.copy();done=m>0
        for rad in(1,2,4,8,16,40):
            A=np.stack([np.asarray(Image.fromarray(acc[...,i].astype(np.float32)).filter(ImageFilter.BoxBlur(rad))) for i in range(3)],2) if 0 else np.stack([box(acc[...,i],rad) for i in range(3)],2);ww=box(w,rad);n=(~done)&(ww>1e-4);out[n]=(A/np.maximum(ww,1e-6)[...,None])[n];done|=n
        return out
    def box(a,r):
        a=np.pad(a,((r+1,r),(r+1,r)));q=a.cumsum(0).cumsum(1);n=2*r+1;return (q[n:,n:]-q[:-n,n:]-q[n:,:-n]+q[:-n,:-n])/n/n
    rgb=spread(np.clip(rgb,0,4),al);nc=spread(nc,al)
    sr=np.where(rgb<.0031308,rgb*12.92,1.055*np.maximum(rgb,1e-6)**(1/2.4)-.055);CO.append(np.dstack([np.clip(sr,0,1),al]));NO.append(np.clip(nc*.5+.5,0,1))
C=(np.hstack(CO)*255).astype('uint8');N=(np.hstack(NO)*255).astype('uint8');O='/home/user/mrpolsky-grade-five/site/assets/games/3d/trees/';os.makedirs(O,exist_ok=True)
Image.fromarray(C).save(O+key+'.webp',quality=78,alpha_quality=80,method=6);Image.fromarray(N).resize((C.shape[1]//2,C.shape[0]//2),Image.LANCZOS).save(O+key+'-n.webp',quality=72,method=6)
print('FILE',key,os.path.getsize(O+key+'.webp')//1024,os.path.getsize(O+key+'-n.webp')//1024,'aspect',round(W/H,4),'size',round(h,2),round(oh,3),'elev',el)
