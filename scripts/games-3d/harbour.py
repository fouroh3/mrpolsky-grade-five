"""Lighthouse Keeper: the lighthouse, harbour pieces, six ships, buoys, rocks and sea creatures"""
import sys;sys.path.insert(0,'/tmp/v')
from fur import *
DR='--draft' in sys.argv;wipe();random.seed(5);bx=bxt
team=pbr('team',None,'#c93526',.35);wht=pbr('white',None,'#ece7da',.4);red=pbr('redh',None,'#7d2418',.6);deck=pbr('deck','weathered_planks',tint='#a98a62',rough=.8);wood=pbr('wood','wood_planks_grey',tint='#7d6248',rough=.85);drk=pbr('dark',None,'#20262c',.5);stl=pbr('steel',None,'#a5acb5',.35,1);rub=pbr('rubber',None,'#17181b',.85);win=em('win','#ffcf7e',2.2);brs=pbr('brass',None,'#c9993f',.28,1);yel=pbr('yel',None,'#d9a52e',.5);net=pbr('net','hessian_230',tint='#3d7f72',rough=.95);org=pbr('org',None,'#e8622a',.5);sail=pbr('sail','rough_linen',tint='#efe6d0',rough=.8);sail.use_backface_culling=False;rop=pbr('rope','rough_linen',tint='#b99a68',rough=.95);cor={c:pbr('cor'+c[1:],'corrugated_iron_02',tint=c,rough=.5) for c in('#b4532f','#3a738f','#c9982c','#4b7d5a','#a33a2e','#c9c3b2')}
plas=pbr('plas','painted_concrete_02',tint='#f0ebde',rough=.7);plr=pbr('plr','painted_concrete_02',tint='#b92d1f',rough=.55);stone=pbr('stone','castle_brick_07',tint='#9c9a94',rough=.9);gld=pbr('gold',None,'#d9a545',.25,1);met=pbr('met',None,'#1d2c31',.45,.4);cop=pbr('cop',None,'#a82a1e',.35,.2)
# ---- lighthouse: lamp centre at y 7.4
r=lambda y:1.3-(y-1.1)*.083;L=[]
for i in range(5):
    a,b=1.12+i*1.05,1.12+(i+1)*1.05;L.append(lathe([(r(a)*1.0,a)]+[(r(a+(b-a)*t),a+(b-a)*t) for t in(.25,.5,.75)]+[(r(b),b)],plr if i%2 else plas,0,0,0,72))
L+=[lathe([(0,.2),(1.95,.2),(1.95,.62),(1.88,.68),(1.55,.68),(1.55,1.06),(1.48,1.12),(1.28,1.14)],stone,0,0,0,72,uv=1),lathe([(r(6.3),6.12),(r(6.3)+.05,6.16),(1.05,6.3),(1.36,6.42),(1.4,6.44),(1.4,6.54),(1.34,6.56),(.8,6.56)],met,0,0,0,72)]
for i in range(16):a=i/16*6.2832;L.append(tube([gp(math.cos(a)*.93,5.85,math.sin(a)*.93),gp(math.cos(a)*1.0,6.2,math.sin(a)*1.0),gp(math.cos(a)*1.3,6.4,math.sin(a)*1.3)],.03,met,8))
for i in range(24):a=i/24*6.2832;L.append(tube([gp(math.cos(a)*1.33,6.55,math.sin(a)*1.33),gp(math.cos(a)*1.33,7.05,math.sin(a)*1.33)],.014,met,6))
for y in(6.72,6.88,7.05):L.append(tube([gp(math.cos(a)*1.33,y,math.sin(a)*1.33) for a in np.linspace(0,6.2832,49)],.016 if y<7 else .024,met,8))
L+=[lathe([(.84,6.56),(.9,6.56),(.9,6.82),(.86,6.84),(.84,6.84)],plr,0,0,0,48),lathe([(.84,8.02),(.92,8.0),(.98,8.04),(1.0,8.12),(.96,8.18),(.86,8.38),(.66,8.62),(.4,8.78),(.2,8.85),(.16,8.98),(.1,9.0)],cop,0,0,0,48),ball(.15,0,9.12,0,gld),tube([gp(0,9.2,0),gp(0,9.95,0)],.014,met,6)]
for i in range(12):
    a=i/12*6.2832;c,s=math.cos(a),math.sin(a);L.append(tube([gp(c*.87,6.82,s*.87),gp(c*.87,8.04,s*.87)],.022,met,6));L.append(tube([gp(c*.95,8.16,s*.95),gp(c*.72,8.56,s*.72),gp(c*.3,8.84,s*.3)],.014,cop,6))
L.append(tube([gp(math.cos(a)*.87,7.42,math.sin(a)*.87) for a in np.linspace(0,6.2832,37)],.012,met,6))
for y,f in((2.9,0),(4.5,0),(3.7,math.pi),(5.2,math.pi)):
    R=r(y);q=[bx(.3,.48,.06,0,y,R+.0,win,.01),bx(.42,.07,.12,0,y-.29,R+.03,stone,.015),bx(.42,.08,.1,0,y+.29,R+.02,stone,.015),bx(.06,.56,.1,-.19,y,R+.01,stone,.01),bx(.06,.56,.1,.19,y,R+.01,stone,.01),bx(.02,.48,.03,0,y,R+.035,wht,.004,1),bx(.3,.02,.03,0,y,R+.035,wht,.004,1)];put(q,0,0,0,f);L+=q
L+=[bx(.56,1.02,.1,0,1.62,1.25,wood,.02),bx(.74,.1,.2,0,2.2,1.26,stone,.02),bx(.1,1.1,.2,-.34,1.66,1.26,stone,.02),bx(.1,1.1,.2,.34,1.66,1.26,stone,.02),ball(.03,.2,1.6,1.32,brs)]+[bx(.95-.0*i,.14,.26,0,1.03-i*.14,1.62+i*.24,stone,.02) for i in range(4)]
for s in(-1,1):L.append(tube([gp(s*.44,1.9,1.42),gp(s*.44,1.35,2.3),gp(s*.44,.6,2.3)],.016,met,6))
done(L,'tower')
gl=pbr('lensg',None,'#fff2cc',.1);b=lathe([(.1,-.52)]+sum([[(.36+.1*math.cos(t/9*3.1416*1.0-1.5708)**1+.02,-.5+t/9+.005),(.3+.12*math.cos((t+.9)/9*3.1416-1.5708),-.5+(t+.95)/9)] for t in range(9)],[])+[(.1,.52)],gl,0,0,0,48);done([b]+[tube([gp(math.cos(a)*.43,y,math.sin(a)*.43) for a in np.linspace(0,6.2832,33)],.016,brs,6) for y in(-.5,0,.5)]+[tube([gp(math.cos(a)*.45,-.5,math.sin(a)*.45),gp(math.cos(a)*.45,.5,math.sin(a)*.45)],.012,brs,6) for a in np.linspace(0,5.5,8)]+[cyl(.3,.1,0,-.57,0,brs)],'lens')
# ---- harbour: pier (along z), wall, rocks, crab traps
L=[bx(1.25+random.uniform(-.03,.03),.05,.145,0,.62+random.uniform(-.008,.008),-1.7+i*.155,deck,.008,1.4) for i in range(23)]+[bx(.1,.12,3.5,s*.45,.53,0,wood,.01) for s in(-1,1)]
for z in(-1.5,0,1.5):
    for s in(-1,1):L+=[cyl(.085,2.4,s*.58,-.2,z,wood,'y',16,.02),cyl(.095,.03,s*.58,1.0,z,wht,'y',16,.01)]
L+=[tyre(s*.69,.35,-.7,.15,rub) for s in(-1,1)];[setattr(o,'rotation_euler',(0,math.pi/2,0)) for o in L[-2:]];done(L,'pier')
L=[]
for i in range(3):
    x=-2.45
    while x<2.45:w=min(random.uniform(.5,.95),2.5-x);w=w if 2.5-x-w>.3 else 2.5-x;L.append(bx(w-.02,.27,.66+random.uniform(-.04,.04),x+w/2,-.02+i*.28,0,stone,.035,1));x+=w
L.append(bx(5,.1,.82,0,.74,0,pbr('cap','concrete_block_wall_02',tint='#a6a69f',rough=.9),.02,1));done(L,'wall')
for i,(m,t) in enumerate((('boulder_01',900),('namaqualand_boulder_02',900),('namaqualand_boulder_04',900))):
    o=model(m,(0,0,0),0,1);dec(o,t);V=[v.co.copy() for v in o.data.vertices];mn=[min(v[k] for v in V) for k in range(3)];mx=[max(v[k] for v in V) for k in range(3)];s=2/max(mx[0]-mn[0],mx[1]-mn[1])
    for v in o.data.vertices:v.co=Vector(((v.co.x-(mn[0]+mx[0])/2)*s,(v.co.y-(mn[1]+mx[1])/2)*s,(v.co.z-mn[2])*s-.25))
    done([o],'rock%d'%i)
def trap(x,y,z,w=.42,h=.24,d=.4,m=None,t=.011):
    m=m or yel;L=[]
    for a in(-1,1):
        for b in(-1,1):L+=[bx(w,t*2,t*2,x,y+a*h/2,z+b*d/2,m,.002,1),bx(t*2,h,t*2,x+a*w/2,y,z+b*d/2,m,.002,1),bx(t*2,t*2,d,x+a*w/2,y+b*h/2,z,m,.002,1)]
    L+=[bx(w*.97,h*.95,d*.97,x,y,z,net,.01,.3)];return L
done(sum([trap(x,y,z,.6,.34,.55,[yel,org][k%2],.014) for k,(x,y,z) in enumerate(((0,.17,0),(.68,.17,.05),(.3,.52,0)))],[])+[ball(.1,.1,.75,.35,org),ball(.1,-.45,.1,.3,org)],'traps')
done([lathe([(0,-.3),(.3,-.3),(.46,-.12),(.5,.05),(.44,.2),(.16,.26),(.0,.26)],team,0,0,0,40),lathe([(.49,-.03),(.52,0),(.49,.06)],rub,0,0,0,40),lathe([(.0,1.28),(.17,1.28),(.17,1.32),(0,1.32)],team,0,0,0,24),ball(.1,0,1.44,0,em('blamp','#fff2cc',2.5)),cyl(.03,.12,0,1.36,0,drk)]+[tube([gp(math.cos(a)*.3,.22,math.sin(a)*.3),gp(math.cos(a)*.13,1.3,math.sin(a)*.13)],.022,team,8) for a in(0,1.57,3.14,4.71)]+[tube([gp(math.cos(a)*R,y,math.sin(a)*R) for a in np.linspace(0,6.2832,20)],.012,team,6) for y,R in((.6,.235),(.95,.18))]+[lathe([(0,.72),(.13,.72),(.11,.8),(.07,.86),(0,.88)],brs,0,0,0,20)],'buoy')
# ---- ships: 3.1 long, waterline near y 0
def wins(L,x0,x1,n,y,z,w,h,ax='z'):
    for i in range(n):
        t=x0+(x1-x0)*(i/(n-1) if n>1 else .5)
        for s in((-1,1) if ax=='z' else(1,)):
            if ax=='z':L+=[bx(w,h,.014,t,y,s*z,win,.004),bx(w+.035,h+.035,.01,t,y,s*(z-.002),stl,.004)]
            else:L+=[bx(.014,h,w,z,y,t,win,.004),bx(.01,h+.035,w+.035,z-.002,y,t,stl,.004)]
def mast(x,y0,y1,z=0,t=.02,m=None):return tube([gp(x,y0,z),gp(x,y1,z)],t,m or stl,8)
def ring(x,y,z):t=lathe([(.07+.02*math.cos(a),.02*math.sin(a)) for a in np.linspace(0,6.2832,10)],org,0,0,0,18);t.rotation_euler=(math.pi/2,0,0);t.location=gp(x,y,z);return t
def lower(L,d=.3):
    for o in L:o.location.z-=d
    bpy.context.view_layer.update()
def ship(i,f,W=1.15,H=.95,yd=.62,**k):
    L,R=hull(3.1,W,H,yd,deck,[team,wht,red,wht],N=34,sheer=1.1,**k);f(L,R);bpy.context.view_layer.update();lower(L);done(L,'ship%d'%i)
def s0(L,R):
    L+=[bx(.85,.8,.74,.3,1.02,0,wht,.03),bx(1.02,.05,.88,.32,1.45,0,team,.02),bx(.86,.06,.75,.3,.72,0,team,.01),mast(-.55,.6,2.5,0,.028,wood),tube([gp(-.55,1.1,0),gp(-1.4,2.0,0)],.022,wood,8),tube([gp(-.55,2.45,0),gp(-1.4,2.0,0)],.006,drk,5),tube([gp(-.55,2.45,0),gp(1.45,1.3,0)],.006,drk,5),mast(.3,1.45,1.95,0,.012),bx(.03,.03,.5,.3,1.85,0,stl,.004)]
    wins(L,.08,.52,2,1.14,.37,.28,.26);wins(L,-.2,.2,2,1.14,.726,.28,.26,'x');n=blobs([(-1.0,.74,0,.3,.14,.24),(-.85,.82,.1,.2,.12,.16),(-1.15,.8,-.1,.18,.12,.15)],net,.05,'net');L+=[n]+[ball(.055,-1.2+.12*i,.9+.03*(i%2),.16-.08*i,org,n=12) for i in range(5)]+[ring(.3,1.0,s*.385) for s in(1,-1)]+railing(R,.66,.97,.16,.007,stl,8);L+=[cyl(.1,.3,-.05,.9,.3,drk),cyl(.09,.5,-.62,.72,0,stl,'z')]
def s1(L,R):
    L+=[bx(1.15,.5,.8,.1,.87,0,wht,.03),bx(.72,.5,.66,.28,1.36,0,wht,.03),bx(.88,.05,.8,.3,1.64,0,team,.02),cyl(.17,.75,-.32,1.45,0,yel,'y',28,.02),cyl(.175,.16,-.32,1.78,0,drk,'y',28,.02),cyl(.172,.08,-.32,1.6,0,team,'y',28,.01),mast(.25,1.64,2.35,0,.016),bx(.02,.02,.4,.25,2.1,0,stl,.004),cyl(.1,.24,-1.05,.74,0,drk),cyl(.16,.03,-1.05,.87,0,drk)]
    wins(L,.1,.46,2,1.42,.33,.24,.22);wins(L,-.2,.2,3,1.42,.646,.17,.22,'x');L+=[ring(x,.9,s*.41) for x in(-.1,) for s in(1,-1)]
    for q in np.linspace(.12,.95,9):
        for s in(-1,1):p=R(q,s);L.append(tyre(p[0],p[2]-.18,-p[1]+s*.03,.115,rub))
    p=R(.995,1);L.append(blobs([(1.58,.98,0,.1,.12,.2)],rub,.05,'bow'));L+=railing(R,.05,.5,.17,.008,stl,8)
def s2(L,R):
    L+=[bx(1.05,.2,.56,-.25,.72,0,wood,.05),mast(.15,.6,4.1,0,.03,wood),tube([gp(.12,1.05,0),gp(-1.35,1.1,.05)],.022,wood,8),tube([gp(1.55,1.18,0),gp(.15,4.05,0)],.005,drk,4),tube([gp(-1.5,.95,0),gp(.15,4.08,0)],.005,drk,4)]
    for s in(1,-1):L.append(tube([gp(.1,1.0,s*.52),gp(.15,3.4,0)],.005,drk,4))
    wins(L,-.55,.0,3,.74,.285,.15,.09)
    def m(u,v):y=1.14+2.85*v;c=1.42*(1-v)**.85+.03;return gp(.1-c*u,y,.28*math.sin(u*math.pi*.9)*(1-v*.7)*(.3+v)**.4)
    def j(u,v):x0,x1=1.48-1.28*v,.25-.08*v;return gp(x0+(x1-x0)*u,1.25+2.55*v,.26*math.sin(u*math.pi*.95)*(1-v)**.6)
    for f in(m,j):
        g=grid(14,20,f,sail);boxuv(g,1);L.append(g)
    for y in(1.7,2.3,2.9,3.4):v=(y-1.14)/2.85;L.append(tube([Vector(m(u,v))+Vector((0,-.004,0)) for u in np.linspace(0,1,10)],.006,rop,5))
def s3(L,R):
    L+=[bx(2.3,.44,.96,-.2,.84,0,wht,.03),bx(2.34,.03,1.02,-.2,1.07,0,team,.01),bx(1.75,.36,.82,-.18,1.26,0,wht,.03),bx(1.8,.03,.9,-.18,1.45,0,team,.01),bx(.5,.3,.7,.42,1.6,0,wht,.03),bx(.58,.035,.8,.42,1.77,0,wht,.01),cyl(.14,.5,-.45,1.68,0,team,'y',24,.02),cyl(.145,.1,-.45,1.9,0,drk,'y',24,.01),mast(.35,1.77,2.3,0,.014)]
    wins(L,-1.2,.8,11,.9,.482,.12,.13);wins(L,-.92,.52,8,1.3,.412,.13,.14);wins(L,-.22,.22,3,1.63,.672,.18,.16,'x')
    for s in(-1,1):
        for x in(-.75,-.15):L+=[ball(.1,x,1.56,s*.4,org,2.0,.7,.8,14)]
    L+=railing(R,.05,.97,.14,.006,stl,16)
def s4(L,R):
    L+=[bx(.5,1.1,.86,-1.1,1.15,0,wht,.03),bx(.6,.05,1.05,-1.08,1.72,0,team,.01),cyl(.11,.45,-1.22,1.95,0,drk,'y',20,.01),cyl(.114,.1,-1.22,1.95,0,team,'y',20,.01),mast(-.95,1.72,2.25,0,.014)];wins(L,-.3,.3,4,1.52,-.848,.13,.17,'x');wins(L,-1.2,-1.0,2,1.1,.432,.1,.12);wins(L,-1.2,-1.0,2,1.5,.432,.1,.12)
    K=list(cor.values())
    for l in range(3):
        for i in range(3):
            for s in(-1,1):
                if l==2 and i==2:continue
                L.append(bx(.6,.25,.38,-.42+i*.63,.76+l*.262,s*.2,K[(i*2+l*3+(s>0))%6],.01,1))
    L+=railing(R,.72,.97,.13,.007,stl,8)
def s5(L,R):
    L+=[bx(.72,.78,.78,.62,1.02,0,wht,.03),bx(.88,.05,.92,.6,1.44,0,team,.02),mast(.45,1.44,2.2,0,.015),bx(.02,.02,.5,.45,1.95,0,stl,.004),tube([gp(-1.3,.9,-.42),gp(-1.2,2.0,-.2),gp(-.5,2.15,0)],.025,yel,8)];wins(L,.45,.8,2,1.12,.392,.24,.25);wins(L,-.22,.22,2,1.12,.986,.3,.25,'x')
    for i in range(3):
        for l in range(2):
            for s in(-1,1):
                if l and i==2:continue
                L+=trap(-1.05+i*.46,.75+l*.26,s*.22,.42,.24,.4,[yel,org,yel][(i+l)%3])
    L+=[ball(.07,.1,.72,.3,org,n=12),ball(.07,.12,.72,-.3,org,n=12),ring(.62,1.0,.4),ring(.62,1.0,-.4)]+railing(R,.7,.97,.15,.007,stl,8)
for i,f in enumerate((s0,s1,s2,s3,s4,s5)):ship(i,f,*((.95,.9,.6) if i==2 else(1.15,.95,.62)))
# ---- sea creatures
skn=furmat('paint',.22);eye=pbr('eye',None,'#0b0705',.05)
def L2(c):return c if not isinstance(c,str) else lin(c)[:3]
def mx(a,b,t):return tuple(Vector(L2(a)).lerp(Vector(L2(b)),max(0,min(1,t))))
def nz(x,y,z,s):return noise.noise(Vector((x*s,y*s,z*s)))*.5+.5
def body(B,res,n,f,name='b',sm=3):o=blobs(B,skn,res,name,sm);dec(o,n);paint(o,lambda *a:L2(f(*a)));return o
B=[(0,-.1,0,.38,.5,.34),(0,.4,0,.29,.5,.24),(0,.85,0,.2,.4,.14),(0,1.15,0,.24,.24,.09)]
for s in(-1,1):
    for i in range(9):t=i/8;B.append((s*(.12+1.18*t),1.28+.34*math.sin(t*2.1)-.06*t,0,.2*(1-t)+.07,.3*(1-t)**.7+.05,.075*(1-t)+.028))
done([body(B,.055,4200,lambda x,y,z,a,b,c:mx('#3c5260','#7e97a3',(nz(x,y,z,4)-.55)*3+(.25 if y>1.2 and c>0 else 0)+(1.2 if nz(x,y,z,9)>.72 and y>1.1 else 0)))],'sea0')
B=[(-1.5+i*.2,.15+.0*i,0,.24,.52*math.sin(min(1,(i+1.3)/9)*1.5708)*(1 if i<12 else .93-.16*(i-11)),.5*math.sin(min(1,(i+1)/9)*1.5708)*(1 if i<12 else .93-.17*(i-11))) for i in range(15)]+[(-.02-.1*i,.62+.16*i,0,.3-.035*i,.14,.06-.006*i) for i in range(6)]+[(.55-.06*i,.0-.08*i,s*(.42+.1*i),.22,.07,.12) for i in range(4) for s in(-1,1)]
def orca(x,y,z,a,b,c):
    if ((x-1.0)/.24)**2+((y-.4-(x-1)*-.1)/.095)**2<1 and abs(z)>.15:return '#f4f6f4'
    if y<-.02-.12*math.sin(x*2.2) and x>-1.1:return '#eef1ef'
    if -.55<x<-.1 and .36<y<.6 and abs(z)>.12 and y<.62-(x+.1)*-.2:return '#9aa6ab'
    return '#10171b'
o=body(B,.06,6500,orca);done([o]+[stick(o,1.2,.26,s,.03,eye) for s in(-1,1)],'sea1')
B=[(-1.5+i*.2,.08,0,.24,.42*math.sin(min(1,(i+1.3)/8)*1.5708)*(1 if i<12 else .95-.14*(i-11)),.48*math.sin(min(1,(i+1)/8)*1.5708)*(1 if i<12 else .95-.14*(i-11))) for i in range(15)]+[(1.25,.24,0,.24,.22,.26),(-.3,.46,0,.7,.05,.06)]
T=[lathe([(.055*(1-t)+.004,t*2.1) for t in np.linspace(0,1,24)],pbr('tusk',None,'#efe3c4',.5),0,0,0,12)]+[tube([((.06*(1-t)+.006)*math.cos(t*44+k),(.06*(1-t)+.006)*math.sin(t*44+k),t*2.05) for t in np.linspace(0,1,120)],.009,pbr('tusk2',None,'#cdb98c',.6),4) for k in(0,3.14)]
for o in T:o.rotation_euler=(0,1.3,0);o.location=gp(1.3,.12,.06)
o=body(B,.06,5000,lambda x,y,z,a,b,c:mx('#d5dcdc','#4d5c64',.15+max(0,b)*.55+(.7 if nz(x,y,z,8)>.56 else 0)-(.5 if b<-.2 else 0)));done([o]+T+[stick(o,1.2,.2,s,.028,eye) for s in(-1,1)],'sea2')
ice=pbr('ice',None,'#d5eef5',.22);import bmesh
def berg(n,sd,sx,sy,sz):
    me=bpy.data.meshes.new('i');b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=5,radius=1);R=random.Random(sd);cuts=[(Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(.3,.7))).normalized(),R.uniform(.5,.85)) for _ in range(16)]
    for v in b.verts:
        for q,d in cuts:
            e=v.co.dot(q)
            if e>d:v.co-=q*(e-d)*.94
        v.co+=v.co.normalized()*(noise.noise(v.co*3+Vector((sd,0,0)))*.07+noise.noise(v.co*9)*.02);v.co=Vector((v.co.x*sx,v.co.y*sz,v.co.z*sy))
    b.to_mesh(me);b.free();o=link(bpy.data.objects.new('i',me));me.materials.append(ice);autosmooth(o,30);boxuv(o,1);dec(o,n);return o
done([berg(2600,3,1.5,2.0,1.1)]+put([berg(1400,8,.9,1.1,.9)],1.3,-.1,.5),'sea3')
sl=furmat('paint',.5);B=[(0,.3,0,.7,.36,.4),(.55,.5,0,.32,.34,.3),(.85,.75,0,.25,.24,.23),(1.07,.69,0,.13,.11,.13),(-.6,.25,0,.5,.24,.28),(-1.05,.27,0,.34,.15,.17),(-1.3,.31,.0,.2,.1,.12),(-1.5,.36,.1,.24,.07,.14),(-1.5,.36,-.1,.24,.07,.14)]+[(.35,.1,s*.42,.14,.05,.22) for s in(-1,1)]
sc=lambda x,y,z,a,b,c:mx('#8d8a80','#2e3236',max(0,b)*.45+(.8 if nz(x,y,z,10)>.6 else 0));o=body(B,.05,4200,sc);rk=LO[[q.name for q in LO].index('rock0')].copy();rk.data=rk.data.copy();link(rk);rk.scale=(1.35,.9,.42);rk.location=gp(-.1,-.12,0)
W_=[tube([gp(1.13,.66+.02*k,s*.07),gp(1.2,.66+.03*k,s*.2),gp(1.17,.6+.04*k,s*.32)],.005,pbr('whk',None,'#e8e4d8',.6),4) for k in range(4) for s in(-1,1)];q=[o,fur(o,5000,.035,.004,sc,.85),ball(.045,1.15,.73,0,eye,.7,.7,1,12)]+[stick(o,.99,.82,s,.045,eye) for s in(-1,1)]+W_;done(put(q,0,.16,0)+[rk],'sea4')
def puff(x,z,ry,s):
    f=lambda x,y,z,a,b,c:'#f4f2ea' if x>.05 and y<.62 and abs(z)<.24 else '#16191c';h=lambda x,y,z,a,b,c:'#dcdcd6' if abs(z)>.055 and x>-.02 and .78<y<.98 else '#15181b'
    o=body([(0,.42,0,.25,.34,.25),(.02,.25,0,.24,.22,.24),(-.25,.22,0,.16,.1,.1)],.045,1500,f);e=body([(.07,.84,0,.17,.18,.15),(.03,.68,0,.15,.14,.14)],.035,1100,h);L=[o,e,fur(o,2200,.06,.01,f,.88,lambda *a:(-.5,-1,0)),fur(e,1100,.035,.007,h,.9,lambda *a:(-1,-.2,0))]
    bk=lathe([(.085,0),(.095,.03),(.088,.1),(.06,.18),(.02,.25),(0,.27)],org,0,0,0,20);bk.data.materials.append(pbr('bkb',None,'#3d4d5c',.4));bk.data.materials.append(pbr('bky',None,'#efc04a',.4));
    for p in bk.data.polygons:zc=sum(bk.data.vertices[i].co.z for i in p.vertices)/len(p.vertices);p.material_index=1 if zc<.065 else 2 if zc<.1 and 0 else 0
    bk.scale=(.72,.34,.66);bk.rotation_euler=(0,1.75,0);bk.location=gp(.17,.84,0);L.append(bk)
    for q in(-1,1):
        L+=[stick(e,.11,.88,q,.022,eye),blobs([(.02,-.02,q*.1,.13,.02,.08)],org,.03,'ft',1),tube([gp(-.02,.14,q*.09),gp(-.02,0,q*.1)],.022,org,6)];w=body([(-.06,.42,q*.25,.16,.27,.05),(-.18,.25,q*.2,.14,.12,.05)],.04,500,lambda *a:'#121518');L+=[w,fur(w,900,.07,.012,lambda *a:'#1b2024',.92,lambda *a:(-.5,-1,0))]
    return put(L,x,.24,z,ry,s)
rk=LO[[q.name for q in LO].index('rock1')].copy();rk.data=rk.data.copy();link(rk);rk.scale=(1.3,1.05,.3);rk.location=gp(0,-.04,.35);done(puff(0,0,-.5,1)+puff(.75,.5,-2.2,.95)+puff(-.75,.45,-.9,.92)+[rk],'sea5')
def shell(x,y,z,a,b,c):
    if b<.05:return '#c9b984'
    v=Vector((x*2.6,z*2.9,0));d=sorted((v-Vector((i+(.5 if j%2 else 0),j*.87,0))).length for i in range(-4,5) for j in range(-4,5));e=d[1]-d[0];return mx('#2d4430','#6f8f4a',e*1.6) if e>.07 else '#c2b276'
sk2=lambda x,y,z,a,b,c:'#cdbf8c' if nz(x,y,z,14)<.43 else '#4a6a42'
o=blobs([(0,.1,0,1.0,.34,.8),(.2,.2,0,.7,.3,.6)],skn,.06,'sh',3);sel(o);m=o.modifiers.new('s','SUBSURF');m.levels=1;bpy.ops.object.modifier_apply(modifier='s');paint(o,lambda *a:L2(shell(*a)));dec(o,7000);L=[o,body([(1.05,.16,0,.28,.17,.18),(1.32,.22,0,.22,.18,.18)],.05,900,sk2)]
for s in(-1,1):L+=[body([(.62+.09*i,.06-.03*i,s*(.7+.17*i),.24-.03*i,.07,.17) for i in range(6)],.05,800,sk2),body([(-.85-.1*i,.02,s*(.45+.1*i),.2,.05,.12) for i in range(3)],.05,400,sk2),stick(L[1],1.4,.27,s,.03,eye)]
done(L,'sea6')
o=model('dutch_ship_medium',(0,0,0),0,1);dec(o,16000);V=[v.co.copy() for v in o.data.vertices];mn=[min(v[k] for v in V) for k in range(3)];mxx=[max(v[k] for v in V) for k in range(3)];print('SHIP',mn,mxx);a=0 if mxx[0]-mn[0]>mxx[1]-mn[1] else 1;s=3.9/(mxx[a]-mn[a])
for v in o.data.vertices:
    c=[(v.co[k]-(mn[k]+mxx[k])/2)*s for k in(0,1)];v.co=Vector((c[a],c[1-a],(v.co.z-mn[2])*s-.35))
done([o],'sea7')
world('#7fa9b8',.5)
for o in LO:o.hide_render=True
T_={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO};print(T_,sum(T_.values()))
if DR:
    plane(90,90,(0,0,0),(0,0,0),pbr('water',None,'#16414e',.12),5);area((-8,-16,14),(0,0,1),5,5,2600,'#fff0d8')
    def at(n,x,y,z,ry=0,s=1):o=next(o for o in LO if o.name==n);c=o.copy();c.hide_render=False;link(c);c.location=gp(x,y,z);c.rotation_euler=(0,0,ry);c.scale=(s,)*3
    at('tower',-7.5,0,-3,0);at('lens',-7.5,7.4,-3)
    for i in range(6):at('ship%d'%i,-3+(i%3)*4,0,-3+(i//3)*3.4,-.3)
    for i in range(8):at('sea%d'%i,-8+(i%4)*4.6,0,4+(i//4)*3.5,-.4)
    at('buoy',-5.5,0,1);at('pier',8.5,0,-2,.4);at('wall',8,0,-5);at('traps',8.5,.64,-2,0);at('rock2',-8,0,2)
    cycles(24,(1900,1100));snap('/tmp/v/r1.png',gp(1,8,20),gp(-.3,.8,0),34,.2)
else:bakeset('harbour',[],[],LO,None,20)
