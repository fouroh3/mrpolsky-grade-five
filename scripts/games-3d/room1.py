import sys;sys.path.insert(0,'/tmp/v')
from kit import *
import time;T0=time.time();DRAFT='--draft' in sys.argv
wipe();random.seed(4)
WALL=2.05;TH=.68
def damask():
    from PIL import Image,ImageDraw,ImageFilter
    w,h=1024,1024;S=2;m=Image.new('L',(w*S,h*S),0);d=ImageDraw.Draw(m)
    def bez(P,n=26):
        o=[];i=0
        while i+3<len(P):
            a,b,c,e=P[i:i+4]
            for k in range(n):t=k/n;o.append(tuple((1-t)**3*a[j]+3*(1-t)**2*t*b[j]+3*(1-t)*t*t*c[j]+t**3*e[j] for j in(0,1)))
            i+=3
        return o
    def leaf(cx,cy,x,y,L,W,ang,bend,f):
        P=[]
        for s in(1,-1):
            R=range(0,21) if s>0 else range(20,-1,-1)
            for k in R:
                t=k/20;a=ang+bend*t;q=(L*t*math.cos(ang+bend*t*.5),L*t*math.sin(ang+bend*t*.5));ww=W*math.sin(math.pi*t**.8)*(1+.22*math.sin(t*22));P.append((x+q[0]-math.sin(a)*ww*s,y+q[1]+math.cos(a)*ww*s))
        for mx in(1,-1):d.polygon([((cx+mx*p[0])*S,(cy+p[1])*S) for p in P],fill=f)
    def motif(cx,cy):
        for a,L,W,b,f in((-1.5708,190,34,0,255),(-1.15,180,30,.9,255),(-.72,160,28,1.1,255),(-.2,150,26,1.15,255),(.35,120,22,1.2,255),(1.05,150,22,-1,255),(1.35,170,18,-.5,255)):leaf(cx,cy,0,0,L,W,a,b,f)
        for a,L,W,b in((-1.5708,140,9,0),(-1.1,130,7,.9),(-.68,115,7,1.1),(-.18,105,6,1.1)):leaf(cx,cy,0,0,L,W,a,b,60)
        d.ellipse([(cx-26)*S,(cy-26)*S,(cx+26)*S,(cy+26)*S],fill=60);d.ellipse([(cx-15)*S,(cy-15)*S,(cx+15)*S,(cy+15)*S],fill=255)
        for k in range(1,9):
            for mx in(1,-1):x=cx+mx*(60+k*22);y=cy+190-abs(k-4.5)*3-k*18;d.ellipse([(x-6)*S,(y-6)*S,(x+6)*S,(y+6)*S],fill=255)
    for cx,cy in((256,300),(768,812),(256,1324),(768,-212),(1280,300),(-256,812)):motif(cx,cy)
    m=m.resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7));k=np.asarray(m).astype(float)[...,None]/255
    b=np.asarray(Image.open(PH+'quatrefoil_jacquard_fabric/diff.jpg').convert('L').resize((w,h))).astype(float);b=(b/b.mean())[...,None]
    a=(np.array([96,26,42])*(1-k)+np.array([124,44,56])*k)*(.72+.28*b);os.makedirs('/tmp/v/tmp/damask',exist_ok=True);Image.fromarray(np.clip(a,0,255).astype('uint8')).save('/tmp/v/tmp/damask/diff.jpg',quality=92)
    import shutil;shutil.copy(PH+'quatrefoil_jacquard_fabric/nor.jpg','/tmp/v/tmp/damask/nor.jpg')
wal=pbr('walnut','rosewood_veneer1',mult=.62,rough=.3,nor=.5);ros=pbr('rosewood','rosewood_veneer1',mult=.8,rough=.2,nor=.3)
damask();pap=pbr('paper','/tmp/v/tmp/damask/',rough=.7,nor=.6);par=pbr('parquet','herringbone_parquet',mult=.8,rough=.3,nor=.8)
gold=pbr('gold',tint='#c8963e',rough=.3,metal=1);plas=pbr('plaster',tint='#e9dfca',rough=.8);vel=pbr('drape','velour_velvet',tint='#5c1a26',rough=.8);baize=pbr('baize','velour_velvet',tint='#1f5a41',rough=.95)
R=[]
# wall, floor, ceiling
def plane(w,h,loc,rot,m,uv):
    o=mesh('pl',[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],m);o.location=loc;o.rotation_euler=rot;bpy.context.view_layer.update();boxuv(o,uv);return o
W=7.4
# the wall is built around two tall windows
WX=2.95;WW=1.1;WB=.95;WT=3.35
for a,b,c,d in((-W/2,-WX-WW/2,0,4.3),(-WX+WW/2,WX-WW/2,0,4.3),(WX+WW/2,W/2,0,4.3),(-WX-WW/2,-WX+WW/2,0,WB),(WX-WW/2,WX+WW/2,0,WB),(-WX-WW/2,-WX+WW/2,WT,4.3),(WX-WW/2,WX+WW/2,WT,4.3)):
    R.append(plane(b-a,d-c,((a+b)/2,WALL,(c+d)/2),(math.pi/2,0,0),pap,.6))
for s in(-1,1):R.append(plane(7,4.3,(s*W/2,WALL-3.5,2.15),(math.pi/2,0,-s*math.pi/2),pap,.6))
R.append(plane(W,7,(0,WALL-3.5,0),(0,0,0),par,1.15));R.append(plane(W,7,(0,WALL-3.5,4.3),(math.pi,0,0),plas,1))
# wainscot
def panel(x,w,y=WALL,zc=.42,h=.56):
    L=[]
    L.append(box(w,.018,h,x,y-.036,zc,wal,.006,.7,rot=True))
    fr=.05
    for zz in(zc-h/2-.01,zc+h/2+.01):L.append(box(w+fr,.03,.022,x,y-.05,zz,wal,.007,.7))
    for xx in(x-w/2-.01,x+w/2+.01):L.append(box(.022,.03,h+.04,xx,y-.05,zc,wal,.007,.7,rot=True))
    L.append(box(w-.11,.03,h-.11,x,y-.05,zc,wal,.016,.7,3,rot=True));return L
R.append(box(W,.05,.84,0,WALL-.005,.42,wal,.002,.7))
n=9
for i in range(n):R+=panel((i-(n-1)/2)*.8,.62)
prof=lambda z,s:[(0,z),(.045*s,z),(.05*s,z+.012),(.035*s,z+.025),(.055*s,z+.045),(.06*s,z+.06),(.03*s,z+.072),(0,z+.075)]
R.append(sweep(prof(.83,1),[(-W/2,WALL,0,-1),(W/2,WALL,0,-1)],wal,.7));R.append(sweep([(0,0),(.05,0),(.05,.13),(.035,.15),(.03,.17),(0,.18)],[(-W/2,WALL,0,-1),(W/2,WALL,0,-1)],wal,.7))
R.append(sweep([(0,3.98),(.03,3.98),(.035,4.02),(.06,4.05),(.07,4.1),(.13,4.17),(.15,4.22),(.2,4.25),(.2,4.3)],[(-W/2,WALL,0,-1),(W/2,WALL,0,-1)],plas,1))
R.append(sweep([(0,3.74),(.018,3.74),(.025,3.755),(.018,3.77),(0,3.77)],[(-W/2,WALL,0,-1),(W/2,WALL,0,-1)],gold,1))
for s in(-1,1):
    for z,h in((.42,.84),):R.append(box(.05,7,h,s*(W/2-.005),WALL-3.5,z,wal,.002,.7))
    R.append(sweep(prof(.83,1),[(s*W/2,WALL,-s,0),(s*W/2,WALL-7,-s,0)],wal,.7))
# windows with deep frames, glazing bars and velvet drapes
sky=pbr('sky',tint='#dfe9f5',emit=('#cfe0f4',1.0));white=pbr('sash',tint='#e6dfd0',rough=.45)
for s in(-1,1):
    x=s*WX
    for xx in(x-WW/2-.045,x+WW/2+.045):R.append(box(.09,.07,WT-WB+.18,xx,WALL-.02,(WT+WB)/2,wal,.01,.7,rot=True))
    R.append(box(WW+.3,.11,.12,x,WALL-.03,WT+.09,wal,.014,.7));R.append(box(WW+.3,.15,.05,x,WALL-.05,WB-.03,wal,.01,.7))
    R.append(box(WW,.05,.06,x,WALL+.06,(WB+WT)/2,white,.006,1))
    for i in range(4):R.append(box(.03 if i%3 else .06,.04,WT-WB,x-WW/2+.03+i*(WW-.06)/3,WALL+.07,(WB+WT)/2,white,.005,1))
    for j in range(7):R.append(box(WW,.035,.026 if j%6 else .06,x,WALL+.07,WB+.03+j*(WT-WB-.06)/6,white,.005,1))
    R.append(plane(WW+1.6,WT-WB+1.2,(x,WALL+.5,(WB+WT)/2),(math.pi/2,0,0),sky,2))
    for a,b in((x-WW/2,WALL),(x+WW/2,WALL)):R.append(plane(.5,WT-WB,(a,WALL+.25,(WB+WT)/2),(math.pi/2,0,math.pi/2*(1 if a<x else -1)),white,1))
    R.append(plane(WW,.5,(x,WALL+.25,WB),(0,0,0),white,1));R.append(plane(WW,.5,(x,WALL+.25,WT),(math.pi,0,0),white,1))
def drape(x0,w,side,gather=.5):
    """velvet hanging from a rail, drawn in to one side at hand height"""
    nx,nz=90,46;V=[];F=[];zt=3.55;zb=.05
    for j in range(nz+1):
        f=j/nz;z=zt-(zt-zb)*f;tie=math.exp(-((z-1.45)/.55)**2);ww=w*(1-.58*tie)*(1-.12*(1-f)*0);
        for i in range(nx+1):
            u=i/nx;ph=u*math.pi*2*7.5;am=(.032+.02*f)*(1-.35*tie);xx=(u*ww if side<0 else w-ww+u*ww)+x0
            V.append((xx+math.sin(ph*.5+j*.05)*.008,WALL-.14+math.sin(ph+math.sin(f*3+u*5)*.5)*am+math.sin(ph*2.1+1)*.006-.02*tie,z-.02*tie*abs(u-.5)))
    for j in range(nz):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+nx+1,a+nx+2,a+1))
    o=mesh('drape',V,F,vel,True);u=o.data.uv_layers.new(name='UVMap')
    for p in o.data.polygons:
        for li in p.loop_indices:vi=o.data.loops[li].vertex_index;j,i=divmod(vi,nx+1);u.data[li].uv=(i/nx*w*2.2/.6,j/nz*3.5/.6)
    return o
DR=[]
for s in(-1,1):
    x=s*WX;DR.append(drape(x-WW/2-.26,.56,-1));DR.append(drape(x+WW/2-.3,.56,1))
    rod=lathe([(.02,-.85),(.02,.85)],gold,x,WALL-.14,3.6,16);rod.rotation_euler=(0,math.pi/2,0);R.append(rod)
    for q in(-.87,.87):R.append(lathe([(0,-.05),(.03,-.04),(.045,0),(.03,.04),(0,.05)],gold,x+q,WALL-.14,3.6,20))
    R.append(box(WW+.75,.16,.3,x,WALL-.13,3.66,wal,.02,.7));R.append(sweep([(0,3.8),(.03,3.8),(.05,3.83),(.05,3.86),(0,3.86)],[(x-.93,WALL-.21,0,-1),(x+.93,WALL-.21,0,-1)],gold,1))
# table
RX,RY=1.727,.84
def oval(P,m,uv,n=128,name='tb'):
    V=[];F=[]
    for o,z in P:
        for i in range(n):a=i/n*2*math.pi;V.append(((RX+o)*math.cos(a),(RY+o)*math.sin(a),z))
    for j in range(len(P)-1):
        for i in range(n):k=(i+1)%n;F.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    return mesh(name,V,F,m)
TB=[]
rim=oval([(-.1,TH-.12),(-.03,TH-.12),(-.02,TH-.1),(-.03,TH-.09),(-.005,TH-.05),(0,TH-.035),(.004,TH-.018),(0,TH-.006),(-.012,TH),(-.115,TH),(-.12,TH-.003)],ros,.5);autosmooth(rim,50);boxuv(rim,.6);TB.append(rim)
V=[((RX-.12)*math.cos(i/128*2*math.pi)*r,(RY-.12)*math.sin(i/128*2*math.pi)*r,TH-.003) for r in(.01,.25,.5,.75,1) for i in range(128)];F=[(j*128+i,j*128+(i+1)%128,(j+1)*128+(i+1)%128,(j+1)*128+i) for j in range(4) for i in range(128)];F.append(tuple(range(127,-1,-1))[::-1])
top=mesh('top',V,F,baize);boxuv(top,.5);TB.append(top)
tr=mesh('trim',[((RX-.155-o)*math.cos(i/128*2*math.pi),(RY-.155-o)*math.sin(i/128*2*math.pi),TH-.0015) for o in(0,.012) for i in range(128)],[(i,(i+1)%128,128+(i+1)%128,128+i) for i in range(128)],gold);sel(tr);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
if tr.data.polygons[0].normal.z<0:
    tr.data.flip_normals()
boxuv(tr,1);TB.append(tr)
leg=[(0,.02),(.1,.02),(.12,.05),(.09,.08),(.06,.1),(.055,.14),(.1,.2),(.115,.27),(.09,.34),(.055,.37),(.065,.385),(.05,.4),(.07,.47),(.13,.53),(.15,.57)]
for x in(-.8,.8):
    TB.append(lathe(leg,ros,x,0,0,40,uv=.6))
    for a in range(4):
        q=a*math.pi/2+math.pi/4;TB.append(box(.34,.07,.06,x+math.cos(q)*.18,math.sin(q)*.18,.07,ros,.02,.6,3,r=(0,.16,q)))
# rug
def rugtex():
    from PIL import Image,ImageDraw
    w,h=1600,1000;im=Image.new('RGB',(w,h),'#1b2f45');d=ImageDraw.Draw(im);rc=lambda m,c,wd=0:d.rectangle([m,m,w-m,h-m],fill=c if not wd else None,outline=c if wd else None,width=wd or 1)
    rc(40,'#6e1f2a');rc(52,'#c9a25a',7);rc(150,'#c9a25a',7);rc(160,'#1b2f45');rc(176,'#a8863f',3);rc(190,'#6a1d28')
    def flower(x,y,r,a='#c9a25a',b='#22405a',c='#e6d3a0'):
        for k in range(8):
            q=k*math.pi/4;d.ellipse([x+math.cos(q)*r*.62-r*.34,y+math.sin(q)*r*.62-r*.34,x+math.cos(q)*r*.62+r*.34,y+math.sin(q)*r*.62+r*.34],fill=a if k%2 else '#d9bd7c',outline=b,width=2)
        d.ellipse([x-r*.36,y-r*.36,x+r*.36,y+r*.36],fill=c);d.ellipse([x-r*.18,y-r*.18,x+r*.18,y+r*.18],fill='#6e1f2a')
    for i in range(17):
        for y in(101,h-101):flower(100+i*87.5,y,30)
    for j in range(1,10):
        for x in(101,w-101):flower(x,101+j*80,30)
    for i in range(12):
        for j in range(7):
            x=250+i*100+(j%2)*50;y=245+j*85
            if x<w-230:
                flower(x,y,24,'#a8863f','#31506b') if (i+j)%2 else d.polygon([(x,y-22),(x+15,y),(x,y+22),(x-15,y)],fill='#27465f',outline='#c9a25a')
    for r,c in((1,'#c9a25a'),(.96,'#1b2f45'),(.8,'#8c2d36'),(.6,'#c9a25a'),(.56,'#22405a')):d.ellipse([w/2-330*r,h/2-210*r,w/2+330*r,h/2+210*r],fill=c)
    for k in range(20):q=k*math.pi/10;flower(w/2+math.cos(q)*288,h/2+math.sin(q)*184,22)
    flower(w/2,h/2,110)
    b=np.asarray(Image.open(PH+'dirty_carpet/diff.jpg').convert('L').resize((800,800))).astype(float);b=np.tile(b/b.mean(),(2,2))[:h,:w,None];a=np.asarray(im).astype(float)*(.55+.45*b);os.makedirs('/tmp/v/tmp',exist_ok=True);Image.fromarray(np.clip(a,0,255).astype('uint8')).save('/tmp/v/tmp/rug.jpg',quality=92)
rugtex();rm=pbr('rug',tint='#ffffff',rough=.95);t=rm.node_tree;a=t.nodes.new('ShaderNodeTexImage');a.image=img('/tmp/v/tmp/rug.jpg');t.links.new(a.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
RG=box(5.2,3.3,.012,0,-.15,.006,rm,0);u=RG.data.uv_layers['UVMap']
for l in RG.data.loops:
    c=RG.data.vertices[l.vertex_index].co;u.data[l.index].uv=(c.x/5.2+.5,c.y/3.3+.5)
# furniture from the open library
P=[]
P.append(model('vintage_grandfather_clock_01',(-1.98,WALL-.2,0),0,1.12));P.append(model('GothicCabinet_01',(1.98,WALL-.27,0),0,.74,ratio=.8))
P.append(model('book_encyclopedia_set_01',(1.98,WALL-.25,0),0,1,ratio=.3));P.append(model('marble_bust_01',(1.75,WALL-.27,0),-20,.9,ratio=.6));P.append(model('vintage_oil_lamp',(2.28,WALL-.27,0),0,1,ratio=.9))
for o in P:print(o.name,[round(x,2) for x in o.dimensions],[round(x,2) for x in o.location],len(o.data.polygons))
fr=model('fancy_picture_frame_02',(0,0,0),0,1);print('frame',[round(x,3) for x in fr.dimensions],[m.name for m in fr.data.materials],[tuple(round(c,2) for c in v) for v in fr.bound_box][::7])
cn=model('brass_candleholders',(0,0,0),0,1);print('cand',[round(x,3) for x in cn.dimensions]);ch=model('GreenChair_01',(0,0,0),0,1);print('chair',[round(x,3) for x in ch.dimensions])
bpy.ops.wm.save_as_mainfile(filepath='/tmp/v/room1.blend');print(time.time()-T0)
