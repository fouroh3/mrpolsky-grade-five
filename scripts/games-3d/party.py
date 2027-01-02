"""The school gym for Party Planner. Game units, 1.5 to a metre."""
import sys;sys.path.insert(0,'/tmp/v')
from kit import *
DRAFT='--draft' in sys.argv;wipe();random.seed(5);M=1.5
block=pbr('block','white_bricks',tint='#ead9ba',rough=.75,nor=.8);fl=pbr('floor','wood_floor',tint='#d9a566',rough=.22,nor=.35);teal=pbr('teal',tint='#1d6e78',rough=.5);gold=pbr('gold',tint='#e0a72e',rough=.5);wood=pbr('wood','wood_floor',tint='#8a5230',rough=.4,nor=.4);white=pbr('white',tint='#eeeeea',rough=.35);red=pbr('red',tint='#b02a20',rough=.5);steel=pbr('steel',tint='#aab0b6',rough=.3,metal=1);cur=pbr('curtain','rough_linen',tint='#9c1638',rough=.85);cur2=pbr('curtain2','rough_linen',tint='#c02a4e',rough=.85);dark=pbr('dark',tint='#1c1a20',rough=.6);orange=pbr('orange',tint='#e85a18',rough=.35,metal=.3);glass=pbr('glassy',tint='#a9c9d6',rough=.08);net=pbr('net',tint='#f4f2ea',rough=.9)
R=[];P=[]
def gp(x,y,z):return(x,-z,y)
def bx(w,h,d,x,y,z,m,b=.03,uv=1.6,seg=2,**k):return box(w,d,h,x,-z,y,m,b,uv,seg,**k)
def cyl(r,L,x,y,z,m,axis='y',n=28,b=.01,uv=1.5):
    q=[(0,-L/2),(r-b,-L/2),(r,-L/2+b),(r,L/2-b),(r-b,L/2),(0,L/2)];o=lathe(q,m,0,0,0,n,uv=uv);o.rotation_euler={'z':(math.pi/2,0,0),'x':(0,math.pi/2,0),'y':(0,0,0)}[axis];o.location=gp(x,y,z);bpy.context.view_layer.update();return o
H=15
# walls: two high windows each side of the stage
R.append(plane(42,48,gp(0,0,11),(0,0,0),fl,4.2));R.append(plane(42,48,gp(0,H,11),(math.pi,0,0),white,4))
wins=[(-15,9.4,6,3),(15.2,11.6,5,2)]
xs=[-21,-18,-12,12.7,17.7,21]
R.append(plane(3,H,gp(-19.5,H/2,-13),(math.pi/2,0,0),block,3));R.append(plane(24.7,H,gp(.35,H/2,-13),(math.pi/2,0,0),block,3));R.append(plane(3.3,H,gp(19.35,H/2,-13),(math.pi/2,0,0),block,3))
R.append(plane(6,7.9,gp(-15,3.95,-13),(math.pi/2,0,0),block,3));R.append(plane(6,H-10.9,gp(-15,(H+10.9)/2,-13),(math.pi/2,0,0),block,3))
R.append(plane(5,10.6,gp(15.2,5.3,-13),(math.pi/2,0,0),block,3));R.append(plane(5,H-12.6,gp(15.2,(H+12.6)/2,-13),(math.pi/2,0,0),block,3))
for s in(-1,1):R.append(plane(48,H,gp(s*21,H/2,11),(math.pi/2,0,-s*math.pi/2),block,3))
for x,y,w,h in wins:
    for a in(-1,1):P.append(bx(.2,h+.3,.5,x+a*w/2,y,-13.05,teal));P.append(bx(w+.3,.2,.5,x,y+a*h/2,-13.05,teal))
    for k in range(1,5):P.append(bx(.08,h,.1,x-w/2+k*w/5,y,-13.05,white,.01))
    P.append(bx(w,.08,.1,x,y,-13.05,white,.01))
# padded walls and a stripe
for i in range(21):
    x=-20+i*2
    if -6.6<x<7.9 or -19.7<x<-14:continue
    P.append(bx(1.94,3.1,.28,x,1.7,-12.85,teal,.1,2,3))
for s in(-1,1):
    for i in range(20):P.append(bx(.28,3.1,1.94,s*20.85,1.7,-11.6+i*2,teal,.1,2,3))
    P.append(bx(.1,.22,46,s*20.93,3.6,11,gold,.02))
P.append(bx(26,.22,.1,-8,3.6,-12.92,gold,.02)) if 0 else None
P.append(bx(13.2,.22,.1,14.4,3.6,-12.93,gold,.02));P.append(bx(7.2,.22,.1,-10.2,3.6,-12.93,gold,.02))
# painted lines on the floor, a hair above it
def arc(x,z,r0,r1,a0,a1,m,y=.006,n=60):
    V=[];F=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for r in(r0,r1):V.append(gp(x+math.cos(a)*r,y,z+math.sin(a)*r))
    for i in range(n):F.append((i*2,i*2+2,i*2+3,i*2+1))
    o=mesh('ln',V,F,m);fixn(o);
    if o.data.polygons[0].normal.z<0:o.data.flip_normals()
    boxuv(o,2);P.append(o)
def strip(x0,z0,x1,z1,w,m,y=.006):
    d=Vector((x1-x0,z1-z0)).normalized();n=Vector((-d.y,d.x))*w/2;k=max(2,int(math.hypot(x1-x0,z1-z0)));V=[];
    for i in range(k+1):
        t=i/k;x=x0+(x1-x0)*t;z=z0+(z1-z0)*t;V+=[gp(x-n.x,y,z-n.y),gp(x+n.x,y,z+n.y)]
    o=mesh('ln',V,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(k)],m)
    if o.data.polygons[0].normal.z<0:o.data.flip_normals()
    boxuv(o,2);P.append(o)
lr=pbr('line',tint='#b5281c',rough=.25);lb=pbr('lineb',tint='#1f4f9c',rough=.25)
arc(0,8,5.2,5.4,0,2*math.pi,lr);strip(-20,8,20,8,.22,lr);arc(14.5,-9,8.6,8.8,0,math.pi,lb);strip(-19.4,-11.6,-19.4,34,.2,lb);strip(19.4,-11.6,19.4,34,.2,lb)
# stage
P.append(bx(13.2,1.06,5.6,.6,.53,-10.0,wood,.03,2));P.append(bx(13.5,.14,5.9,.6,1.13,-9.95,wood,.03,2))
for i in range(3):P.append(bx(1.8,.36,.5,-4.4,.18+i*.0+(.36*i if 0 else 0),-6.9+0*i,wood,.02)) if i==0 else None
P.append(bx(1.8,.72,.5,-4.4,.36,-7.3+.25,wood,.02))
for x in(-6.5,7.7):P.append(bx(1.0,9.3,.9,x,4.65,-12.5,wood,.05))
P.append(bx(15.4,1.4,1.0,.6,9.6,-12.5,wood,.06));P.append(bx(15.9,.25,1.3,.6,10.35,-12.45,gold,.05))
def cloth(x0,x1,y0,y1,z,m,f,a,ny=10,gather=0,name='cl'):
    n=int((x1-x0)*f*12);V=[];F=[]
    for j in range(ny+1):
        v=j/ny
        for i in range(n+1):
            u=i/n;ph=u*(x1-x0)*f*2*math.pi;k=.75+.35*math.sin(u*37);amp=a*(.6+.4*(1-v))*k;xx=x0+(x1-x0)*u;
            if gather:xx=gather+(xx-gather)*(1-.45*math.exp(-((v-.38)/.2)**2))
            V.append(gp(xx+.06*math.cos(ph),y0+(y1-y0)*v,z+math.sin(ph)*amp+.05*math.sin(u*9+v*3)))
    for j in range(ny):
        for i in range(n):q=j*(n+1)+i;F.append((q,q+1,q+n+2,q+n+1))
    o=mesh(name,V,F,m,True);boxuv(o,1.4);P.append(o);return o
cloth(-5.9,7.1,1.2,9.1,-12.55,cur,1.1,.16,8);cloth(-6.0,-2.2,1.2,8.9,-11.95,cur2,1.5,.2,12,-6.0);cloth(3.4,7.2,1.2,8.9,-11.95,cur2,1.5,.2,12,7.2);cloth(-6.0,7.2,7.9,9.2,-11.7,cur2,1.3,.18,4)
P.append(bx(13.2,.1,.06,.6,7.95,-11.5,gold,.01))
# doors
for x in(-18.2,-15.4):
    P.append(bx(2.6,5.1,.16,x,2.58,-12.85,wood,.03,1.3,rot=True));P.append(bx(.7,2.2,.2,x+(.6 if x<-16 else -.6),3.5,-12.83,glass,.02));P.append(cyl(.06,1.3,x+(1.0 if x<-16 else -1.0),2.5,-12.55,steel,'y',14))
for a,b in((-19.65,.3),(-13.95,.3)):P.append(bx(b,5.4,.5,a,2.7,-12.85,teal))
P.append(bx(6.0,.3,.5,-16.8,5.45,-12.85,teal));P.append(bx(2.3,.75,.25,-16.8,6.35,-12.8,white,.05))
# hoop
bb=pbr('board',tint='#f6f7f7',rough=.12);P.append(bx(3.9,2.6,.12,14.6,8.1,-11.9,bb,.05,seg=3))
for w,h,y in((1.35,1.0,7.75),):
    for s in(-1,1):P.append(bx(.1,h,.03,14.6+s*w/2,y,-11.82,red,.0));P.append(bx(w+.1,.1,.03,14.6,y+s*h/2,-11.82,red,.0))
for s in(-1,1):P.append(bx(.12,2.6,.05,14.6+s*1.9,8.1,-11.83,red,0));P.append(bx(3.9,.12,.05,14.6,8.1+s*1.25,-11.83,red,0));P.append(tube([gp(14.6+s*.9,8.6,-12),gp(14.6+s*.9,9.2,-12.9)],.07,steel));P.append(tube([gp(14.6+s*.9,7.4,-12),gp(14.6+s*.9,7.0,-12.9)],.07,steel))
rc=(14.6,7.05,-11.05);P.append(tube([gp(rc[0]+math.cos(a)*.58,rc[1],rc[2]+math.sin(a)*.58) for a in np.linspace(0,2*math.pi,37)],.045,orange,8));P.append(bx(.5,.12,.4,14.6,7.05,-11.72,orange,.02))
for s in(-1,1):
    for k in range(12):
        q=[]
        for i in range(7):t=i/6;a=(k+s*t*2.2)/12*2*math.pi;r=.57*(1-.42*math.sin(t*1.35));q.append(gp(rc[0]+math.cos(a)*r,rc[1]-t*1.15,rc[2]+math.sin(a)*r))
        P.append(tube(q,.013,net,4))
# climbing bars on the side wall, benches, ball rack
for zz in(-9,-6.4,-3.8,-1.2):P.append(bx(.3,7.2,.16,20.45,3.9,zz,wood,.03))
for i in range(12):P.append(cyl(.07,7.8,20.35,.9+i*.58,-5.1,wood,'z',14))
for z in(3,9):P.append(bx(1.0,.14,5,-19.6,1.0,z,wood,.03));[P.append(bx(.8,.95,.16,-19.6,.48,z+s*2,steel,.02)) for s in(-1,1)]
ck=model('wall_clock',gp(-10,7.6,-12.8),0,M*2.6);P.append(ck)
for x in(-10.5,-3.5,3.5,10.5):
    for y in(13.2,14.4):P.append(bx(.16,.16,20,x,y,-4,steel,.02))
for z in(-11,-6,-1,4):
    P.append(bx(40,.18,.18,0,13.3,z,steel,.02));P.append(bx(40,.18,.18,0,14.5,z,steel,.02))
    for i in range(20):P.append(tube([gp(-20+i*2,13.3,z),gp(-19+i*2,14.5,z),gp(-18+i*2,13.3,z)],.06,steel,6))
lamp=pbr('lamp',tint='#ffffff',emit=('#fff2dc',6))
for x in(-14,-7,0,7,14):
    for z in(-8,-2):P.append(lathe([(.1,.7),(.25,.6),(.7,.12),(.78,0),(.74,0),(.6,.15)],steel,x,-z,12.1,28));P.append(lathe([(0,-.02),(.6,.02),(.55,.1),(0,.12)],lamp,x,-z,12.1,24))
world('#aebbd6',.55);Z=M*M
area(gp(-2,13,2),gp(0,0,-1),26,14,2600,'#fff0d8');area(gp(-14,11,16),gp(0,2,-6),10,6,900,'#ffe2b8')
for x,y,w,h in wins:area(gp(x,y+.5,-14),gp(x*.3,0,2),w,h,420,'#cfe0ff')
for x in(-3,4):spot(gp(x,12,-2),gp(x*.8+.3,1,-10.5),900,'#ffc98a',55,.6,.3)
if DRAFT:cycles(24,(1200,680));snap('/tmp/v/pa.png',gp(0,13,27),gp(0,3.2,-1),38,.3)
else:
    big=join(R,'room');pr=join(P,'things');print('tris',sum(len(p.vertices)-2 for p in pr.data.polygons))
    bakeset('party',[(big,1536)],[pr],[],gp(0,3,2),int(sys.argv[sys.argv.index('--')+1]))
