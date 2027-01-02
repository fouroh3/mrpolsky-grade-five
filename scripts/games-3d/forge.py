import sys;sys.path.insert(0,'/tmp/v')
from kit import *
DRAFT='--draft' in sys.argv;wipe();random.seed(7);U=3.4
WY=1.47;W=10.6
brick=pbr('brick','castle_brick_07',mult=.72,rough=.9,nor=1.2);stone=pbr('stone','medieval_blocks_05',tint='#7d736a',rough=.92,nor=1.5);fl=pbr('flags','monastery_stone_floor',mult=1.15,rough=.75,nor=1.3)
beam=pbr('beam','rough_wood',tint='#4b3222',rough=.85);plank=pbr('plank','brown_planks_03',mult=.75,rough=.7);iron=pbr('iron','rusty_metal_02',tint='#43454a',rough=.48,metal=.9,nor=.5);steel=pbr('steel',tint='#9aa0a6',rough=.28,metal=1);coalm=pbr('coal',tint='#15110f',rough=.9);soot=pbr('soot',tint='#120c09',rough=1);water=pbr('water',tint='#0d1b20',rough=.03);leath=pbr('leather',tint='#4a2a1a',rough=.6)
R=[];P=[]
# walls round one window, floor, roof boards
WX=2.28;WW=1.3;WB=1.0;WT=2.5;H=3.75
for a,b,c,d in((-W/2,WX-WW/2,0,H),(WX+WW/2,W/2,0,H),(WX-WW/2,WX+WW/2,0,WB),(WX-WW/2,WX+WW/2,WT,H)):R.append(plane(b-a,d-c,((a+b)/2,WY,(c+d)/2),(math.pi/2,0,0),brick,1.7))
for s in(-1,1):R.append(plane(7,H,(s*W/2,WY-3.5,H/2),(math.pi/2,0,-s*math.pi/2),brick,1.7))
R.append(plane(W,7,(0,WY-3.5,0),(0,0,0),fl,1.9));R.append(plane(W,7,(0,WY-3.5,H),(math.pi,0,0),plank,1.4))
for a,z,w in((WX-WW/2,(WB+WT)/2,WT-WB),(WX+WW/2,(WB+WT)/2,WT-WB)):R.append(plane(.45,w,(a,WY+.225,z),(math.pi/2,0,math.pi/2*(1 if a<WX else -1)),brick,1.7))
R.append(plane(WW,.45,(WX,WY+.225,WB),(0,0,0),stone,1.2));R.append(plane(WW,.45,(WX,WY+.225,WT),(math.pi,0,0),brick,1.7))
def B(w,d,h,x,y,z,m=beam,r=(0,0,0),rot=True,a=.012):o=box(w,d,h,x,y,z,m,.012,.9,2,rot=rot,r=r);rough(o,a,6,3,.12);autosmooth(o,40);return o
for x in(-3.3,-.72,1.3,3.4):R.append(B(.19,.2,H,x,WY-.09,H/2));R.append(B(.17,7,.2,x,WY-3.5,H-.12,rot=False))
R.append(B(W,.22,.24,0,WY-.11,2.95,rot=False));R.append(B(WW+.3,.16,.12,WX,WY-.06,WT+.06,rot=False));R.append(B(WW+.34,.26,.09,WX,WY-.05,WB-.04,rot=False))
for s in(-1,1):R.append(B(.1,.14,WT-WB,WX+s*WW/2,WY+.04,(WB+WT)/2))
# leaded panes
for i in range(1,6):P.append(box(.012,.015,WT-WB,WX-WW/2+i*WW/6,WY+.1,(WB+WT)/2,iron,0))
for i in range(1,8):P.append(box(WW,.015,.012,WX,WY+.1,WB+i*(WT-WB)/8,iron,0))
P.append(B(.05,.05,WT-WB,WX,WY+.08,(WB+WT)/2));P.append(B(WW,.05,.05,WX,WY+.08,(WB+WT)/2,rot=False))
# the forge: a stone hearth with an arched mouth and a hood
FX=-1.93;FY=.95
def S(w,d,h,x,y,z,a=.03,uv=1.1):o=box(w,d,h,x,y,z,stone,.02,uv);rough(o,a,3.2,4,.055);autosmooth(o,60);boxuv(o,uv);return o
R.append(S(1.75,1.1,.28,FX,FY,.14));
for s in(-1,1):R.append(S(.34,1.05,1.3,FX+s*.72,FY,.85))
n=9
for i in range(n):
    a=math.pi*(i+.5)/n;r=.64;R.append(S(.275,.34,.27,FX+math.cos(a)*r,FY-.39,1.12+math.sin(a)*r*.62,.012,.9));R[-1].rotation_euler=(0,-(a-math.pi/2)*-1*-1,0)
V=[];hp=[(.98,.6,1.47),(.96,.58,1.72),(.62,.42,2.25),(.46,.36,2.7),(.44,.35,3.8)]
for w,d,z in hp:V+=[(FX-w,FY-d-.02,z),(FX+w,FY-d-.02,z),(FX+w,WY,z),(FX-w,WY,z)]
o=mesh('hood',V,[(j*4+i,j*4+(i+1)%4,(j+1)*4+(i+1)%4,(j+1)*4+i) for j in range(4) for i in range(4)]+[(3,2,1,0)],stone);rough(o,.03,3,5,1);boxuv(o,1.1);autosmooth(o,50);R.append(o)
R.append(box(1.96,.06,.1,FX,FY-.63,1.52,iron,.01,.5));R.append(S(1.5,.1,.5,FX,FY-.47,1.66,.02))
bk=box(1.12,.9,1.5,FX,FY+.02,1.0,soot,0);bk.data.flip_normals()
import bmesh
bm=bmesh.new();bm.from_mesh(bk.data);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.y>.9 and f.calc_center_median().y<0],context='FACES');bm.to_mesh(bk.data);bm.free();R.append(bk)
def lump(r,x,y,z,m):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=(x,y,z));o=bpy.context.object;o.scale=(1,random.uniform(.7,1.1),random.uniform(.6,.9));o.rotation_euler=(random.random()*6,random.random()*6,0);bpy.ops.object.transform_apply(scale=True,rotation=True);rough(o,r*.9,2.2/r,0,1);o.data.materials.append(m);o.data.shade_smooth();autosmooth(o,28);boxuv(o,.3);return o
for i in range(54):P.append(lump(random.uniform(.045,.085),FX+random.uniform(-.5,.5),FY+random.uniform(-.42,.35),.33+random.uniform(0,.11),coalm))
# bellows beside the forge, leather folds between boards
def bellows(x,y,z):
    L=[];out=lambda k:[(-.42,0),(-.3,.16*k),(0,.24*k),(.3,.17*k),(.46,.05*k),(.5,0),(.46,-.05*k),(.3,-.17*k),(0,-.24*k),(-.3,-.16*k)]
    for zz,t in((0,0),(.28,.28)):
        q=out(1);V=[(a,b,zz+(t*(.5-a)/1 -t*.5 if t else 0)-.02) for a,b in q]+[(a,b,zz+(t*(.5-a)-t*.5 if t else 0)+.02) for a,b in q];n=len(q);o=mesh('bb',V,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],plank);fixn(o);bev(o,.008);boxuv(o,.8);L.append(o)
    V=[];m=9
    for j in range(m):
        f=j/(m-1);k=1 if j%2==0 else .84
        for a,b in out(k):V.append((a*(.98 if k==1 else .93),b,.02+f*(.26+.28*(.5-a)-.14-.04)))
    n=10;o=mesh('fold',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m-1) for i in range(n)],leath,False);fixn(o);boxuv(o,.5);L.append(o)
    L.append(tube([(.48,0,.05),(.9,0,.05)],lambda f:.045-.025*f,iron));L.append(tube([(-.4,0,.3),(-.85,0,.5)],.022,beam));o=join(L,'bellows');o.location=(x,y,z);return o
b=bellows(-3.25,.75,.86);P.append(b)
for x in(-3.5,-3.0):
    for y in(.58,.92):P.append(B(.07,.07,.84,x,y,.42))
P.append(B(.8,.5,.06,-3.25,.75,.84,rot=False))
# anvil on a stump
bark=pbr('bark','bark_brown_02',mult=.9,rough=.95,nor=1.6);cut=pbr('cut','rough_wood',tint='#8a6a45',rough=.85)
st=lathe([(.47,0),(.45,.05),(.43,.2),(.425,.4),(.415,.475),(.4,.497),(0,.5)],bark,0,0,0,64,uv=.9);rough(st,.035,4,1,1);P.append(st);P.append(lathe([(.402,.5),(0,.503)],cut,0,0,0,48,uv=.6))
def anvil():
    L=[];sec=[(-.3,0,.17,.0),(-.28,.035,.16,0)]
    # body: cross sections along height: (z, half length, half width)
    prof=[(0,.30,.165),(.035,.30,.165),(.055,.27,.15),(.10,.175,.095),(.15,.135,.075),(.20,.145,.08),(.235,.22,.1),(.25,.27,.115),(.262,.28,.118)]
    V=[];n=32
    for z,a,b in prof:
        for i in range(n):
            t=i/n*2*math.pi;c,s=math.cos(t),math.sin(t);p=5;r=(abs(c)**p+abs(s)**p)**(-1/p);V.append((a*c*r,b*s*r,z))
    o=mesh('ab',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]+[tuple(range(n))[::-1]],iron,True);autosmooth(o,40);boxuv(o,.5);L.append(o)
    L.append(box(.96,.27,.1,.16,0,.31,iron,.012,.5,3));L.append(box(.9,.272,.014,.19,0,.364,steel,.004,.5))
    L.append(box(.14,.25,.06,-.38,0,.325,iron,.012,.5,3))
    P=[];h=18
    V=[];m=24
    for i in range(h+1):
        f=i/h;x=-.43-f*.44;r=.118*math.sqrt(max(0,1-f**1.7));zc=.352-r*.72+.022*f
        for k in range(m):t=k/m*2*math.pi;V.append((x,r*math.cos(t)*.95,zc+r*.72*math.sin(t)))
    o=mesh('horn',V,[(i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k) for i in range(h) for k in range(m)],iron,True);fixn(o);boxuv(o,.5);L.append(o);a=join(L,'anvil');return a
a=anvil();a.scale=(1.18,1.35,1);a.location=(0,0,.5);P.append(a)
P.append(lathe([(.445,.34),(.455,.34),(.455,.4),(.445,.4)],iron,0,0,0,40))
# quench tub
tb=model('wooden_bucket_01',(-1.05,-.78,0),20,1);d=tb.dimensions;print('bucket',d[:]);k=.56/d.z;tb.scale=(k,k,k);P.append(tb);P.append(lathe([(0,.3),(.5*d.x*k*.66,.3)],water,-1.05,-.78,0,40))
# counter
ct=[B(1.75,.5,.07,2.28,.06,.92,plank,rot=False)]
for s in(-1,1):ct+=[B(.1,.44,.88,2.28+s*.78,.06,.44),]
for i in range(7):ct.append(B(.215,.03,.8,1.63+i*.217,-.12,.45,plank,a=.004))
P+=ct
P.append(model('brass_pot_01',(2.95,.1,.955),0,.75));P.append(model('wooden_lantern_01',(1.62,.1,.955),20,.62,ratio=.5))
# tools and wares on the wall
P.append(B(1.15,.05,.09,-.13,WY-.05,2.74,rot=False))
def hang(n,x,z,s,r=(0,0,0),y=WY-.08,ratio=1):
    o=model(n,(x,y,z),0,1,ratio=ratio);d=max(o.dimensions);k=s/d;o.scale=(k,k,k);o.rotation_euler=r;bpy.context.view_layer.update();c=sum((o.matrix_world@Vector(q) for q in o.bound_box),Vector())/8;o.location+=Vector((x,y,z))-c;P.append(o);return o
for i,(n,r) in enumerate((('cross_pein_hammer',(math.pi/2,math.pi/2,0)),('hatchet',(math.pi/2,0,0)),('ornate_medieval_mace',(0,0,0)))):
    o=hang(n,-.55+i*.36,2.5,.42,r,ratio=.35);print(n,[round(v,2) for v in o.dimensions])
o=hang('kite_shield',3.55,1.95,.9,(0,0,0),ratio=.6);print('shield',[round(v,2) for v in o.dimensions])
def shoe(x,z):
    L=[(math.sin(a)*.065*(1+.1*math.cos(a)),0,-math.cos(a)*.078) for a in np.linspace(.55,2*math.pi-.55,24)];V=[]
    o=tube([(x+p[0],WY-.03,z-p[2]) for p in L],.013,iron,8);P.append(o)
for i in range(4):shoe(.55+i*.2,2.82-.0*i)
hang('antique_estoc',-2.9,2.35,1.15,(0,0,0),ratio=.35)
P.append(model('wine_barrel_01',(4.1,.75,0),30,1,ratio=.35));P.append(model('wine_barrel_01',(4.75,.35,0),140,1,ratio=.35));print('barrel',P[-1].dimensions[:])
lad=model('wooden_ladder',(-4.3,WY-.3,0),0,1,ratio=.5);print('ladder',lad.dimensions[:]);P.append(lad)
sh=B(.7,.26,.05,-3.9,WY-.15,1.75,rot=False);P.append(sh);P.append(model('brass_vase_02',(-3.75,WY-.15,1.775),0,.8));P.append(model('metal_jug',(-4.05,WY-.15,1.775),0,.9))
st2=model('wooden_stool_01',(1.15,-.55,0),15,1,ratio=.5);P.append(st2)
# the hammer in the game
hm=model('sledgehammer_01',(0,0,0),0,1);print('hammer',hm.dimensions[:],[tuple(round(v,2) for v in c) for c in hm.bound_box]);hm.name='hammer'
# light: fire, moon and a lantern
world('#1a2440',.25)
L=[area((FX,FY-.1,.62),(FX,-3,.9),.9,.5,95,'#ff7a2a'),point((FX,FY-.25,.8),34,'#ff8a3a',.15),area((WX+1.2,WY+1.6,3.2),(WX-.8,-.8,.4),.8,.8,130,'#8fabf0'),point((1.27,.12,2.2),42,'#ffbf73',.06),area((.3,-3.4,3.3),(0,.4,.9),2.4,1.2,110,'#ffd9ae')]
nt=quad([(WX-2,WY+.9,WB-1),(WX+2,WY+.9,WB-1),(WX+2,WY+.9,WT+1),(WX-2,WY+.9,WT+1)],picmat('night',hdrcrop('moonlit_golf',0,15,58,'/tmp/v/tmp/night.jpg',768,900,1.2),1.3),'night')
bpy.context.view_layer.update()
if DRAFT:
    hm.hide_render=True;cycles(40,(1120,560));snap('/tmp/v/fg.png',(.1,-5.0,1.5),(.05,.3,1.12),30,.5)
else:
    flat_=[o for o in R if len(o.data.polygons)==1];big=join(flat_,'room');pr=join(P+[o for o in R if o not in flat_],'things');print('tris',len(big.data.polygons),sum(len(p.vertices)-2 for p in pr.data.polygons));hm.location=(0,0,0)
    nt.name='night'
    bakeset('forge',[(big,1536)],[pr],[hm],(0,-.9,1.3),int(sys.argv[sys.argv.index('--')+1]))
