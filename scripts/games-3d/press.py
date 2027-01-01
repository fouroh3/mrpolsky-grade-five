import time;T0=time.time()
"""The press hall for Stop the Press. Units here are game units (2.25 to a metre)."""
import sys;sys.path.insert(0,'/tmp/v')
from kit import *
DRAFT='--draft' in sys.argv;wipe();random.seed(3);M=2.25
wall=pbr('wall','painted_worn_brick',tint='#8fa39a',rough=.85,nor=1.2);fl=pbr('floor','old_wooden_floor_02',mult=.85,rough=.6);green=pbr('green',tint='#0f4a3e',rough=.32);green2=pbr('green2',tint='#0a2f29',rough=.4);brass=pbr('brass',tint='#c8923a',rough=.25,metal=1);steel=pbr('steel',tint='#b9c0c6',rough=.2,metal=1);dark=pbr('dark','rusty_metal_02',tint='#2c3134',rough=.45,metal=.6,nor=.5);wood=pbr('wood','brown_planks_03',mult=.8,rough=.65);paper=pbr('paper',tint='#e6e3d8',rough=.9);papere=pbr('papere',tint='#cfcabb',rough=.95);red=pbr('red',tint='#a3241c',rough=.35);ink=pbr('ink',tint='#0b0b0c',rough=.15);rubber=pbr('rubber',tint='#1b1c1e',rough=.5);leadm=pbr('lead',tint='#7f868c',rough=.4,metal=.8)
R=[];P=[];LO=[]
def gp(x,y,z):return(x,-z,y)            # game place -> Blender place
def bx(w,h,d,x,y,z,m,b=.04,uv=2.2,seg=2,**k):o=box(w,d,h,x,-z,y,m,b,uv,seg,**k);return o
def cyl(r,L,x,y,z,m,axis='z',n=40,b=.03,uv=1.5):
    """a round bar lying along the game's z (default), x or y"""
    q=[(0,-L/2),(r-b,-L/2),(r,-L/2+b),(r,L/2-b),(r-b,L/2),(0,L/2)];o=lathe(q,m,0,0,0,n,uv=uv);o.rotation_euler={'z':(math.pi/2,0,0),'x':(0,math.pi/2,0),'y':(0,0,0)}[axis];o.location=gp(x,y,z);bpy.context.view_layer.update();return o
# hall
wz=-13
W0=(-42,44);wins=[-26,-13,0,13,26]
xs=[W0[0]]+[v for w in wins for v in(w-3,w+3)]+[W0[1]]
for a,b in zip(xs[::2],xs[1::2]):R.append(plane(b-a,17,gp((a+b)/2,8.5,wz),(math.pi/2,0,0),wall,4.2))
for w in wins:
    R.append(plane(6,6.1,gp(w,3.05,wz),(math.pi/2,0,0),wall,4.2));R.append(plane(6,4.3,gp(w,14.85,wz),(math.pi/2,0,0),wall,4.2))
    for s in(-1,1):P.append(bx(.4,6.8,.9,w+s*3.05,9.4,wz-.1,green2))
    P.append(bx(6.7,.45,1.2,w,6.0,wz,green2));P.append(bx(6.7,.45,1,w,12.8,wz,green2))
    for k in range(1,5):P.append(bx(.11,6.6,.14,w-3+k*1.2,9.4,wz-.1,dark,.01))
    for k in range(1,5):P.append(bx(6,.11,.14,w,6.2+k*1.3,wz-.1,dark,.01))
R.append(plane(86,34,gp(1,0,3),(0,0,0),fl,5));R.append(plane(86,34,gp(1,17,3),(math.pi,0,0),wood,4))
for x in(-32.5,-19.5,-6.5,6.5,19.5,32.5):P.append(bx(.9,17,.9,x,8.5,wz+.5,green2,.06,2,2));P.append(bx(1.5,.6,1.4,x,.3,wz+.6,green2));P.append(bx(1.3,1.1,30,x,16.2,2,green2,.05))
P.append(cyl(.28,84,1,13.9,wz+1.2,dark,'x',24));P.append(cyl(.18,84,1,13.1,wz+1.1,brass,'x',20))
def hull(pts,d,x,y,z,m,b=.05):
    o=prism(pts,d,m,2.2,b);o.location=gp(x,y,z);bpy.context.view_layer.update();return o
def frame(x,z,s):
    """a cast-iron side: a slab with two arched openings cut out"""
    o=bx(5.4,7.1,.55,x,3.75,z,green,.07,2.4,3)
    for cx,cy,w,h in((-1.25,1.75,1.75,1.5),(1.25,1.75,1.75,1.5)):
        V=[(-w/2,-h/2)]+[(w/2,-h/2)]+[(math.cos(a)*w/2,h*.1+math.sin(a)*w/2) for a in np.linspace(0,math.pi,15)];c=prism(V,2,green,2.2,0);c.location=gp(x+cx,cy,z);bpy.context.view_layer.update();sel(o);m=o.modifiers.new('b','BOOLEAN');m.operation='DIFFERENCE';m.object=c;m.solver='FLOAT';bpy.ops.object.modifier_apply(modifier='b');bpy.data.objects.remove(c)
    autosmooth(o,35);boxuv(o,2.4);P.append(o)
    P.append(bx(5.9,.7,1.0,x,.35,z,green2,.08));P.append(bx(5.7,.2,.8,x,7.35,z,brass,.05))
    f=z+s*.3
    for yy in(3.5,6.95):P.append(bx(5.0,.1,.1,x,yy,f,brass,.02))
    for k in range(10):
        for yy in(.95,7.1):P.append(cyl(.085,.12,x-2.45+k*.545,yy,f,brass,'z',12,.02))
    return f
def unit(x):
    for s in(-1,1):f=frame(x,s*2.6,s)
    P.append(bx(5.1,.45,5.5,x,7.75,0,green2,.08));P.append(bx(3.2,.9,3.8,x,8.35,0,green,.12,seg=3))
    for k in range(4):P.append(cyl(.14,.5,x-1.2+k*.8,9.05,0,brass,'y',16))
    P.append(bx(2.3,.62,.1,x,6.25,2.95,brass,.03));P.append(bx(2.1,.46,.1,x,6.25,2.98,green2,.02))
    for s in(-1,1):P.append(cyl(.1,5.6,x+s*2.2,4.6,0,steel,'z',16))
    P.append(bx(.62,1.3,.4,x+2.2,4.6,3.0,green2,.06));P.append(cyl(.16,.2,x+2.2,4.9,3.25,red,'z',20,.05));P.append(cyl(.16,.2,x+2.2,4.45,3.25,pbr('go',tint='#1f7a3c',rough=.35),'z',20,.05))
    for s,y in((-1,4.6),(1,2.0)):P.append(tube([gp(x+s*2.5,y,2.95),gp(x+s*2.72,y-.5,3.0),gp(x+s*2.72,y-1.2,3.0),gp(x+s*2.5,y-1.6,2.95)],.055,brass,10))
for x in(-9,-1.6):unit(x)
print('T',round(time.time()-T0),flush=True)
# a walkway with a rail behind the presses, and a ladder up to it
P.append(bx(17,.22,2.2,-5.3,7.6,-4.6,dark,.03));
for k in range(9):P.append(cyl(.07,2.1,-13.5+k*2.05,8.7,-5.5,green2,'y',12))
for y in(9.75,8.75):P.append(cyl(.08,17,-5.3,y,-5.5,brass if y>9 else green2,'x',14))
for x in(-13.2,2.6):P.append(bx(.35,7.5,.35,x,3.75,-5.3,green2))
# the web of paper between the machines
def web(pts,w=4):
    V=[];F=[]
    for i,(x,y) in enumerate(pts):V+=[gp(x,y,-w/2),gp(x,y,w/2)]
    for i in range(len(pts)-1):F.append((i*2,i*2+1,i*2+3,i*2+2))
    o=mesh('web',V,F,paper,True);sel(o);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.03;bpy.ops.object.modifier_apply(modifier='s');m=o.modifiers.new('v','SUBSURF');m.subdivision_type='SIMPLE';m.levels=2;bpy.ops.object.modifier_apply(modifier='v');boxuv(o,2);P.append(o)
def sag(a,b,s,n=8):return [(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t-math.sin(math.pi*t)*s) for t in np.linspace(0,1,n)]
web(sag((-15.6,4.62),(-10.15,6.5),.12));web(sag((-7.85,1.66),(-2.75,6.5),.1));web(sag((-.45,1.66),(2.4,5.6),.1))
for z in(-2.6,2.6):
    P.append(hull([(-.9,0),(.9,0),(.45,2.9),(-.45,2.9)],.45,-15.6,0,z,green,.05));P.append(cyl(.42,.5,-15.6,2.5,z*1.05,brass,'z',28))
print('T',round(time.time()-T0),flush=True)
# folder: the former turns a flat sheet into a folded one
P.append(bx(2.9,3.5,5.3,3.9,1.95,0,green,.1,seg=3));P.append(bx(3.1,.18,5.5,3.9,3.75,0,brass,.05))
for s in(-1,1):P.append(bx(.34,3.0,.4,3.9+.9,5.2,s*2.35,green2,.05))
V=[gp(3.0,6.5,-2),gp(3.0,6.5,2),gp(4.3,3.7,0),gp(4.5,6.4,-2),gp(4.5,6.4,2)];o=mesh('form',V,[(0,1,2),(3,0,2),(1,4,2),(3,4,1,0)],steel);fixn(o);bev(o,.06,3);P.append(o);P.append(cyl(.25,4.6,3.0,6.55,0,steel,'z',28))
P.append(bx(2.0,1.5,.08,3.9,2.1,2.68,green2,.03));P.append(cyl(.55,.16,3.9,2.15,2.78,brass,'z',36));P.append(cyl(.45,.18,3.9,2.15,2.8,paper,'z',36))
# conveyor
for s in(-1,1):P.append(bx(11.6,.42,.16,10.9,1.55,s*1.75,green,.05));P.append(bx(11.6,.08,.24,10.9,1.8,s*1.75,brass,.02))
for x in(6,9,12,15.6):
    for s in(-1,1):P.append(bx(.28,1.4,.28,x,.7,s*1.6,green2,.04));P.append(bx(.6,.12,.6,x,.06,s*1.6,green2,.02))
for i in range(22):P.append(cyl(.19,3.35,5.5+i*.53,1.6,0,steel,'z',20,.03))
P.append(bx(7.4,.3,4.4,19.6,.16,0,wood,.03))
print('T',round(time.time()-T0),flush=True)
# spare reels, work table with trays of type, tools, crates
def reel(x,y,z,ax='z',L=3.4,r=1.15):
    P.append(cyl(r,L,x,y,z,paper,ax,48,.03))
    for s in(-1,1):
        for q in(.95,.75,.55):pass
        o=cyl(.28,.1,x,y,z+s*(L/2),wood,ax,20,.01);P.append(o)
for o in((-15.6,1.15,-8.4),(-13.2,1.15,-8.2),(-14.4,3.2,-8.3),(-20.4,1.15,-8.6),(-22.8,1.15,-8.4)):reel(*o)
P.append(bx(8.2,.3,3.2,20,2.6,-9,wood,.05))
for x in(16.5,23.5):
    for z in(-10.2,-7.8):P.append(bx(.4,2.5,.4,x,1.25,z,wood,.04))
P.append(bx(7.4,.25,2.6,20,1,-9,wood,.04))
for r in range(3):
    for c in range(4):
        cx=17.3+c*1.8;cy=2.95+r*.32;cz=-8.4-r*.72;P.append(bx(1.7,.12,.7,cx,cy-.1,cz,wood,.02))
        for i in range(9):P.append(bx(.13,random.uniform(.14,.24),.5,cx-.68+i*.17,cy+.06,cz,leadm,.01,seg=1))
P.append(bx(7.6,.9,.2,20,3.3,-10.3,wood,.03))
def mo(n,x,y,z,rot,s,r=1):
    o=model(n,gp(x,y,z),rot,s,ratio=r);P.append(o);return o
mo('wooden_crate_01',28,0,-9,12,M*1.3);mo('wooden_crate_01',30.8,0,-9.6,-8,M*1.3);mo('hand_truck',-27,0,-10.6,10,M*1.1);mo('metal_toolbox',6.2,0,-6.4,20,M*1.3);mo('oil_tin',.6,0,-7.2,20,M*1.4);mo('small_oil_can_01',12.5,0,-7.6,30,M*1.6);mo('worn_metal_rack',9.3,0,-11.2,0,M*1.15,.6);mo('wooden_broom',5.0,0,-12,0,M);mo('wooden_ladder_02',33,0,-11.2,0,M*1.2);mo('wooden_stool_02',14.9,0,-7.6,10,M*1.25)
ck=model('wall_clock',gp(6.5,11.2,wz+1),0,M*2.4);P.append(ck)
# bundles of finished papers against the wall
for i,(x,z) in enumerate(((11.6,-10.4),(13.4,-10.8),(-30,-9),(26.5,-6))):
    for k in range(3+i%2):P.append(bx(1.5,.62,1.9,x+random.uniform(-.06,.06),.33+k*.64,z+random.uniform(-.06,.06),papere,.03,rot=False,r=(0,0,random.uniform(-.06,.06))));P.append(bx(1.54,.64,.05,x,.33+k*.64,z,red,.0))
print('T',round(time.time()-T0),flush=True)
# lamps
for x in(-9,-1.6,8,18,-22,29):
    P.append(cyl(.035,5.4,x,14.2,1.5,dark,'y',8,.005));pr=[(.16,.95),(.2,.72),(.34,.55),(1.0,.18),(1.32,0),(1.36,-.02),(1.3,.02),(.98,.2),(.3,.6)];o=lathe(pr,green,x,-1.5,10.85,40);P.append(o);P.append(lathe([(0,-.12),(.16,-.08),(.24,.08),(.22,.26),(.1,.4),(.1,.55)],pbr('bulb',tint='#fff3d0',emit=('#ffe0a0',9)),x,-1.5,10.8,24))
print('T',round(time.time()-T0),flush=True)
# moving parts: rollers, gears, the big reel
def roller(name,r,m,bars=True):
    L=[cyl(r,4.6,0,0,0,m,'z',48,.05)];L.append(cyl(r*.3,5.2,0,0,0,steel,'z',20))
    if bars:
        for a in range(4):
            t=a*math.pi/2;o=bx(.5,.05,4.1,math.cos(t)*r,math.sin(t)*r,0,leadm,.02);o.rotation_euler=(0,-(t+math.pi/2),0);o.location=gp(math.cos(t)*r,math.sin(t)*r,0);L.append(o)
    o=join(L,name);LO.append(o)
roller('rollA',.95,steel);roller('rollB',1.02,leadm);roller('rollC',.52,ink,False)
def gear(name,r,n,m,d=.3):
    q=[];h=.11
    for i in range(n):
        for f,rr in((-.3,r-h),(-.18,r+h),(.18,r+h),(.3,r-h)):
            a=(i+f)/n*2*math.pi;q.append((math.cos(a)*rr,math.sin(a)*rr))
    L=[];o=prism(q,d,m,1.5,.015);c=prism([(math.cos(a)*r*.74,math.sin(a)*r*.74) for a in np.linspace(0,2*math.pi,40,False)],2,m,1.5,0);sel(o);k=o.modifiers.new('b','BOOLEAN');k.operation='DIFFERENCE';k.object=c;k.solver='FLOAT';bpy.ops.object.modifier_apply(modifier='b');bpy.data.objects.remove(c);autosmooth(o,35);boxuv(o,1.5);L.append(o)
    L.append(cyl(r*.26,d*1.5,0,0,0,m,'z',28));L.append(cyl(r*.1,d*2,0,0,0,steel,'z',18))
    for i in range(5):
        a=i/5*2*math.pi;o=bx(r*.56,r*.15,d*.55,math.cos(a)*r*.5,math.sin(a)*r*.5,0,m,.02);o.rotation_euler=(0,-a,0);L.append(o)
    LO.append(join(L,name))
gear('gearA',1.15,26,brass);gear('gearB',.98,22,steel);gear('gearC',1.3,30,brass)
L=[cyl(2.1,4.2,0,0,0,paper,'z',64,.03),cyl(.45,4.6,0,0,0,wood,'z',28)]
for s in(-1,1):
    for q in range(1,9):L.append(cyl(.5+q*.19,.012,0,0,s*(2.1+.002*(9-q)),papere if q%2 else paper,'z',48,.002))
L.append(bx(.8,.02,4.21,0,2.1,0,papere,.005));LO.append(join(L,'reel'))
print('T',round(time.time()-T0),flush=True)
# light
world('#3a4458',.5);Z=M*M
for x in(-9,-1.6,8,18,-22,29):
    spot(gp(x,10.6,1.5),gp(x,0,1.5),620*Z*.9,'#ffd79a',115,.5,.25) if 'spot' in globals() else None
for w in wins:area(gp(w,10,wz-1.5),gp(w,1,2),6,6,90*Z*.5,'#8fb0ff')
area(gp(0,15,15),gp(0,3,0),30,6,420*Z*.62,'#ffe3bd');area(gp(0,9,-8.5),gp(0,4,0),30,1,60*Z*.6,'#ffdca8')
f=hdrcrop('modern_buildings_night',0,6,70,'/tmp/v/tmp/city.jpg',1600,700,-1.5)
if DRAFT:
    bpy.context.view_layer.update()
    def inst(n,x,y,z=0):
        s=next(o for o in LO if o.name==n);o=s.copy();bpy.context.scene.collection.objects.link(o);o.location=gp(x,y,z)
    for x in(-9,-1.6):
        for n,a,b in(('rollA',-1.15,5.55),('rollA',1.15,5.55),('rollB',-1.15,2.7),('rollB',1.15,2.7),('rollC',0,4.12)):inst(n,x+a,b)
        for n,a,b in(('gearA',-1.15,2.7),('gearB',1.05,2.7),('gearC',0,5.4)):inst(n,x+a,b,3.2)
    inst('reel',-15.6,2.5)
    for o in LO:o.hide_render=True
    quad([gp(-45,2,-20),gp(45,2,-20),gp(45,20,-20),gp(-45,20,-20)],picmat('city',f,1.2));cycles(24,(1200,600));snap('/tmp/v/pr.png',gp(3,6.2,21),gp(1.2,5.2,0),26,.5)
else:
    big=join(R,'room');pr=join(P,'things');print('tris',len(big.data.polygons),sum(len(p.vertices)-2 for p in pr.data.polygons))
    bakeset('press',[(big,1536)],[pr],LO,gp(1,5,6),int(sys.argv[sys.argv.index('--')+1]))
