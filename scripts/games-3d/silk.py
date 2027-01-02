"""Silk Road: two-humped camel in moving pieces, horse, loads, stall, pots. Animals face +x, feet at 0"""
import sys;sys.path.insert(0,'/tmp/v')
from fur import *
import fur as F_;F_.FK=.5
DR='--draft' in sys.argv;wipe();random.seed(5);bx=bxt
skn=furmat('paint',.8);fr=skn;eye=pbr('eye',None,'#0a0604',.05)
rug=pbr('team','hessian_230','#efe8dc',.95);rug.name='team';gold=pbr('gold','hessian_230','#d9a83c',.9);rope=pbr('rope','hessian_230','#b79a6a',.95);crate=pbr('crate','wood_planks_grey','#9a6a3e',.8);leath=pbr('leath',None,'#6b4528',.5);clay=pbr('clay',None,'#a8603a',.8);dwood=pbr('dwood','rough_wood','#6f4e33',.9)
def L2(c):return c if not isinstance(c,str) else lin(c)[:3]
def mx(a,b,t):return tuple(Vector(L2(a)).lerp(Vector(L2(b)),max(0,min(1,t))))
def nz(x,y,z,s):return noise.noise(Vector((x*s,y*s,z*s)))*.5+.5
def sst(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def body(B,res,n,f,sm=3,m=skn):o=blobs(B,m,res,'b',sm);dec(o,n);paint(o,lambda *a:L2(f(*a)));return o
def tl(o,x,y,z):
    """move a finished piece so its turning point is at 0"""
    o.data.transform(Matrix.Translation(-Vector(gp(x,y,z))));return o
def line(a,b,r0,r1,n):return [tuple(a[k]+(b[k]-a[k])*i/(n-1) for k in range(3))+(r0+(r1-r0)*i/(n-1),) for i in range(n)]
def puff(B,res,n,cc,N,*a,**k):
    b=body(B,res,n,cc);o=fur(b,N,*a,**k);bpy.data.objects.remove(b);return o
# ---- camel
LT,MD,DK_='#a5794a','#82572f','#482b17'
def cf(x,y,z,a,b,c):
    v=nz(x,y,z,2.2);k=mx(MD,LT,v*.9+.12*b)
    k=mx(k,DK_,.75*sst(3.15,3.55,y)*(x<1.2)+.8*sst(2.45,2.1,y+.35*abs(z))*sst(1.3,2.0,x)*(x<2.45));return mx(k,'#6e4a2a',.5*sst(1.75,1.5,y)*(x<1.4))
hump=lambda x:[(x,2.72,0,.5,.36,.34),(x-.02,3.02,0,.34,.3,.25),(x-.05,3.28,0,.21,.24,.17),(x-.1,3.5,0,.13,.15,.12)]
B=[(0,2.18,0,.95,.56,.52),(.62,2.2,0,.62,.6,.5),(-.72,2.24,0,.62,.56,.5),(0,1.98,0,.7,.45,.5),(1.15,2.2,0,.42,.5,.36),(-1.12,2.14,0,.34,.44,.38)]+hump(.6)+hump(-.68)
for s in(-1,1):B+=[(.93,1.9,s*.27,.3,.5,.2),(-.93,1.95,s*.3,.38,.52,.24)]
N=[(1.35,2.15,0,.3,.36,.26),(1.62,2.16,0,.27,.3,.22),(1.86,2.28,0,.23,.26,.19),(2.05,2.48,0,.2,.25,.17),(2.16,2.72,0,.17,.25,.155),(2.22,2.96,0,.155,.24,.145),(2.28,3.2,0,.155,.22,.14),(2.36,3.42,0,.19,.19,.155)]
H=[(2.5,3.56,0,.22,.17,.15),(2.68,3.54,0,.2,.14,.125),(2.86,3.47,0,.17,.115,.105),(3.0,3.42,0,.12,.1,.1),(2.98,3.33,0,.12,.07,.085),(2.7,3.42,0,.2,.1,.1)]
o=body(B,.085,5200,cf);nk=body(N,.06,1500,cf)
def hf(x,y,z,a,b,c):
    k=cf(x,y,z,a,b,c);k=mx('#94693c','#b08a5c',sst(2.5,2.95,x));k=mx(k,DK_,.8*sst(3.66,3.74,y)*(x<2.62));k=mx(k,'#4a2f20',.85*sst(.045,.02,abs(y-3.385+.1*(x-2.98)))*(x>2.86));return mx(k,'#3a2418',.9*sst(.05,.02,math.hypot(x-3.08,(y-3.475)*1.3))*(abs(z)<.085)*(abs(z)>.02))
hd=body(H,.042,2600,hf,sm=2);L=[o,nk,hd]
for s in(-1,1):
    L+=[stick(hd,2.63,3.6,s,.036,eye,.3)]
    lid=body([(2.63,3.645,s*.118,.07,.022,.035),(2.64,3.56,s*.118,.055,.014,.028)],.02,260,lambda *a:mx('#9a6c40','#6b4528',.5),sm=1);L.append(lid)
    e=blobs([(2.37,3.74,s*.15,.05,.085,.03),(2.35,3.82,s*.165,.035,.06,.022)],skn,.025,'ear',1);dec(e,200);L.append(paint(e,lambda *a:L2('#a87a4a')))
fl=lambda x,y,z:(-.5,-1,0) if x<1.5 else(-.25,-1,0)
body_keep=lambda x,y,z,*n:not(abs(x+.05)<.72 and 2.1<y<2.85 and abs(z)>.1)
L.append(fur(o,5200,lambda x,y,z:.1+.07*(y>3.1)+.05*(y<1.7),.017,cf,.86,fl,mat=fr,keep=lambda x,y,z,*n:body_keep(x,y,z) and y>1.45))
L.append(fur(nk,3400,lambda x,y,z:.09+.17*sst(2.5,2.15,y+.35*(z*z>0)*0)*(x>1.3)+.1*(z*z<.01 and x<2.1 and y>2.5),.017,cf,.8,lambda x,y,z:(-.1,-1,0),mat=fr))
L.append(fur(hd,1300,lambda x,y,z:.045+.13*(y>3.66 and x<2.55),.011,hf,.85,lambda x,y,z:(-1,-.1,0),mat=fr,keep=lambda x,y,z,*n:x<2.86))
for hx in(.55,-.76):L.append(puff([(hx,3.3,0,.14,.3,.12)],.05,300,cf,1000,.2,.018,lambda *a:mx('#6b4526','#4a2c18',nz(*a[:3],6)),.55,lambda x,y,z:(-.35,-1,0),mat=fr,seed=3))
tail=tube([gp(-1.4,2.35,0),gp(-1.52,2.1,.01),gp(-1.55,1.75,.02)],.045,skn,8);paint(tail,lambda *a:L2(MD));L+=[tail,puff([(-1.55,1.65,.02,.035,.2,.035)],.03,120,cf,420,.24,.015,lambda *a:mx('#4a2c18','#2c1a10',nz(*a[:3],6)),.7,lambda *a:(-.06,-1,0),mat=fr)]
# halter and bell
def rg(cx,cy_,rx,ry,tilt,m,r=.014,n=20):return tube([gp(cx+math.sin(t)*ry*math.sin(tilt),cy_+math.sin(t)*ry*math.cos(tilt),math.cos(t)*rx) for t in np.linspace(0,6.2832,n)],r,m,6)
L+=[rg(2.83,3.45,.112,.135,-.15,rug,.017),rg(2.4,3.52,.165,.2,-.35,rug,.017)]+[tube([gp(2.84,3.5,s*.113),gp(2.62,3.47,s*.135),gp(2.42,3.5,s*.163)],.014,rug,6) for s in(-1,1)]
L+=[rg(1.95,2.42,.215,.3,.75,rug,.022),lathe([(.0,-.16),(.075,-.16),(.07,-.1),(.045,-.02),(0,0)],pbr('brass',None,'#c9983a',.3,1),0,0,0,16)];L[-1].location=gp(2.18,2.14,0)
tl(done(L,'cbody'),0,0,0)
def leg(f):
    s=1;X=.95 if f else -.95;L=[]
    if f:up=body(line((X,1.75,0),(X+.02,1.02,0),.2,.105,7)+[(X,1.5,0,.24,.34,.17),(X+.03,.97,0,.115,.12,.11)],.05,900,lambda x,y,z,*a:mx(MD,LT,sst(1.7,1,y)*.5+nz(x,y,z,3)*.4))
    else:up=body(line((X,1.8,0),(X-.12,1.02,0),.24,.1,7)+[(X-.02,1.55,0,.31,.36,.19),(X-.15,1.0,0,.11,.14,.09)],.05,900,lambda x,y,z,*a:mx(MD,LT,sst(1.7,1,y)*.5+nz(x,y,z,3)*.4))
    kx=X+.02 if f else X-.13;fx=X+.02 if f else X-.02
    tl(done([up,fur(up,1100,.1,.016,lambda x,y,z,*a:mx(MD,LT,nz(x,y,z,3)),.88,lambda *a:(0,-1,0),mat=fr,keep=lambda x,y,z,*n:y<1.7)],'cup%d'%f),X,1.66,0)
    lo=body(line((kx,1.0,0),(fx,.28,0),.085,.068,8)+[(kx,1.0,0,.1,.1,.095),(fx,.24,0,.085,.09,.085),(fx+.04,.12,0,.13,.09,.12),(fx+.11,.06,.06,.13,.06,.075),(fx+.11,.06,-.06,.13,.06,.075)],.035,1100,lambda x,y,z,*a:mx('#94693c','#5f4026',sst(.3,.05,y)*.7+nz(x,y,z,4)*.3),sm=2)
    tl(done([lo,fur(lo,500,.04,.011,lambda x,y,z,*a:L2('#8c6236'),.92,lambda *a:(0,-1,0),mat=fr,keep=lambda x,y,z,*n:y>.3)],'clo%d'%f),kx,1.0,0)
leg(1);leg(0)
# ---- saddle rug in the team colour
def ty_(z):return 2.86-.0*z
L=[]
def rp(u,v,o=0):
    a=(u-.5)*2;z=a*1.0;w=abs(a);zz=math.copysign(min(.64,w*1.35*.64),a) if a else 0;y=2.84-.06*min(1,w*1.35)**2 if w<.74 else 2.78-(w-.74)*4.2
    if w>=.74:zz=math.copysign(.64+.05*math.sin((w-.74)*9),a)
    return gp(-.05+(v-.5)*1.34+.02*math.sin(u*25)*(w>.74),y+o+.05*(abs(v-.5)*2)**2*(w<.6),zz*(1+o*.4))
import itertools
g_=grid(40,18,lambda u,v:rp(u,v),rug);g_.data.materials.append(gold);g_.data.materials.append(pbr('cream','hessian_230','#f0e2c0',.9))
for i,p in enumerate(g_.data.polygons):
    c=p.center;v=(c.x+.05)/1.34+.5;h=c.z
    if h<1.84 or v<.1 or v>.9:p.material_index=1
    elif h<2.0 or v<.16 or v>.84:p.material_index=0
    elif h<2.7 and abs(((v*6)%1)-.5)+abs(((h*4.5)%1)-.5)<.33:p.material_index=2
q=g_.modifiers.new('t','SOLIDIFY');q.thickness=.045;q.offset=1;sel(g_);bpy.ops.object.modifier_apply(modifier='t');boxuv(g_,1.2);L=[g_]
for s in(-1,1):
    for i in range(22):L.append(tube([gp(-.69+i*.0615,1.7,s*.68),gp(-.69+i*.0615+random.uniform(-.01,.01),1.52,s*.69)],.014,gold,4))
L+=[cyl(.045,1.5,-.05,2.98,s*.34,dwood,'x',10) for s in(-1,1)]+[tube([gp(x,2.9,-.66),gp(x,3.02,-.34),gp(x,3.02,.34),gp(x,2.9,.66)],.028,dwood,8) for x in(-.45,.35)];done(L,'rug')
# ---- loads: hang on the side facing +z, middle at 0
def roll(x,y,z,r,l,m,m2=None):
    L=[lathe([(0,-l/2),(r*.3,-l/2),(r*.3,-l/2+.012),(r*.55,-l/2+.0),(r*.55,-l/2+.014),(r*.8,-l/2),(r*.97,-l/2+.01),(r,-l/2+.03),(r*1.01,0),(r,l/2-.03),(r*.97,l/2-.01),(r*.8,l/2),(r*.55,l/2-.014),(r*.55,l/2),(r*.3,l/2-.012),(r*.3,l/2),(0,l/2)],m,0,0,0,24)];L[0].rotation_euler=(0,math.pi/2,0);L[0].location=gp(x,y,z)
    for t in(-.28,.28):
        k=lathe([(r*1.01,-.03),(r*1.05,-.025),(r*1.05,.025),(r*1.01,.03)],m2 or rope,0,0,0,24);k.rotation_euler=(0,math.pi/2,0);k.location=gp(x+t*l,y,z);L.append(k)
    return L
def cord(x,z=.46):return tube([gp(x,.75,-.2),gp(x,.5,.25),gp(x,.1,z),gp(x,-.35,z),gp(x,-.5,.2)],.018,rope,6)
slk=lambda n,c:pbr('silk'+n,'hessian_230',c,.3);cols=[slk('a','#c9264c'),slk('b','#e8a13a'),slk('c','#3b6fb5'),slk('d','#8a3a92')]
done(roll(0,.3,.12,.25,1.45,cols[0],gold)+roll(0,-.22,.14,.25,1.45,cols[1],cols[0])+roll(0,.05,.5,.22,1.35,cols[2],gold)+[cord(-.4,.74),cord(.4,.74)],'g_silk')
RG=[pbr('ruga','hessian_230','#b5532a',.95),pbr('rugb','hessian_230','#7a2338',.95),pbr('rugc','hessian_230','#c98f35',.95)]
L=[]
for i in range(3):L+=roll(0,.34-i*.4,.12+(i%2)*.16,.24,1.55,RG[i],RG[(i+1)%3])
for i in range(3):
    for s in(-1,1):
        for j in range(12):a=j/12*6.28;L.append(tube([gp(s*.77,.34-i*.4+math.sin(a)*.18,.12+(i%2)*.16+math.cos(a)*.18),gp(s*.9,.34-i*.4+math.sin(a)*.2-.02,.12+(i%2)*.16+math.cos(a)*.2)],.01,pbr('fringe',None,'#efe0c0',.9),4))
done(L+[cord(-.45,.58),cord(.45,.58)],'g_rugs')
def sack(x,c,m,top):
    s=blobs([(x,-.12,.1,.3,.34,.24),(x,.12,.1,.27,.28,.22),(x,-.3,.1,.3,.16,.24)],m,.06,'s',2,1.2);snowy(s,.02,5);ring_=lathe([(.17,0),(.23,.03),(.26,.07),(.235,.1),(.19,.08)],m,0,0,0,24);ring_.location=gp(x,.36,.1);return [s,ring_,top]
def grains(x,c1,c2,r=.03,n=42):
    L=[ball(.19,x,.38,.1,pbr('gr'+c1,None,c1,.8),1,.5,1,16)]
    for i in range(n):
        a=random.random()*6.28;q=.19*random.random()**.5;L.append(ball(r*random.uniform(.8,1.2),x+math.cos(a)*q,.38+.095*math.sqrt(max(0,1-(q/.19)**2)),.1+math.sin(a)*q,pbr('gr'+(c1 if i%2 else c2),None,c1 if i%2 else c2,.7),1,random.uniform(.7,1),1,6))
    return join(L,'grains')
sk1=pbr('sack1','hessian_230','#cdb07e',.95)
done(sack(-.36,0,sk1,grains(-.36,'#3a2c22','#6b5038'))+sack(.36,0,sk1,grains(.36,'#4a3626','#2a1f18'))+[cord(-.36,.38),cord(.36,.38)],'g_pepper')
done(sack(-.36,0,pbr('sack2','hessian_230','#e6d8b8',.95),grains(-.36,'#e0a83c','#f2cf7a',.042,34))+sack(.36,0,pbr('sack2','hessian_230','#e6d8b8',.95),grains(.36,'#d99a30','#f5dca0',.042,34))+[cord(-.36,.38),cord(.36,.38)],'g_incense')
def chest(m=crate):
    L=[bx(1.4,.06,.62,0,-.44,.1,m,.01,1.4)]
    for i in range(3):L+=[bx(1.4,.2,.04,0,-.32+i*.215,.1+s*.3,m,.012,1.4,2) for s in(-1,1)]+[bx(.04,.2,.56,s*.68,-.32+i*.215,.1,m,.012,1.4,2) for s in(-1,1)]
    return L+[bx(.07,.7,.05,x,-.1,.1+.325,dwood,.01) for x in(-.62,.62)]+[bx(1.32,.1,.54,0,.12,.1,pbr('straw','hessian_230','#d8b866',1),.03,3),cord(-.3,.45),cord(.3,.45)]
def glas(n,c):m=pbr('gl'+n,None,c,.04,0);return m
gl_=[glas('a','#3fb0c8'),glas('b','#5cc79a'),glas('c','#3a78c8')];vp=[(0,0),(.1,0),(.135,.06),(.14,.14),(.1,.22),(.045,.27),(.04,.36),(.07,.39),(.06,.395),(.03,.36)]
L=chest()
for i,x in enumerate((-.44,-.15,.15,.44)):
    o=lathe([(r*(1 if i%2 else 1.1),h*(1 if i%2 else .85)) for r,h in vp],gl_[i%3],0,0,0,24);o.location=gp(x,.16,.1+(i%2)*.06);L+=[o,tube([gp(x+.045,.46,.1+(i%2)*.06),gp(x+.13,.42,.1+(i%2)*.06),gp(x+.12,.32,.1+(i%2)*.06)],.012,gl_[i%3],6)]
done(L,'g_glass')
lr,lb=pbr('lacr',None,'#8a1712',.12),pbr('lacb',None,'#15100f',.1);L=chest()
def bowl(r,h,x,y,z,a,b):
    o=lathe([(0,0),(r*.5,0),(r*.52,.02),(r*.85,h*.55),(r,h),(r*.97,h+.006),(r*.8,h*.55),(r*.4,.04),(0,.04)],a,0,0,0,28);o.location=gp(x,y,z);k=lathe([(r*.88,h*.58),(r*.97,h*.86),(r*.99,h*.88)],b,0,0,0,28);k.location=gp(x,y,z);k.scale=(1.01,1.01,1);return [o,k]
for i,x in enumerate((-.42,0,.42)):
    for j in range(3):L+=bowl(.19-.0*j,.13,x,.17+j*.065,.1,(lr,lb)[(i+j)%2],gold)
done(L,'g_lacquer')
jd=[pbr('jd'+c,None,c,.18) for c in('#3f9c78','#77c29f','#2f8263','#a9dcc0')];L=chest()
for i in range(9):
    o=ball(1,0,0,0,jd[i%4],1,1,1,12);o.scale=(random.uniform(.11,.17),random.uniform(.1,.15),random.uniform(.08,.12));o.location=gp(-.52+(i%5)*.26,.23+.03*(i//5),.0+(i//5)*.22);o.rotation_euler=(i,i*2,i);snowy(o,.02,9);L.append(o)
d=lathe([(.07,-.02),(.2,-.02),(.21,0),(.2,.02),(.07,.02),(.06,0),(.07,-.02)],jd[1],0,0,0,32);d.rotation_euler=(1.25,0,.2);d.location=gp(0,.4,.25);L.append(d);done(L,'g_jade')
L=[]
for x,c in((-.36,'#6b4a2e'),(.36,'#7a5636')):
    m=pbr('skin'+c,None,c,.55);s=blobs([(x,-.15,.1,.3,.34,.22),(x,.15,.1,.25,.28,.18),(x+.03,.42,.1,.09,.14,.08),(x-.2,-.42,.1,.08,.12,.06),(x+.2,-.42,.1,.08,.12,.06)],m,.05,'s',2);snowy(s,.018,4);L+=[s,tube([gp(x+.03,.5,.1),gp(x+.04,.66,.12)],.05,leath,10),lathe([(.075,-.02),(.085,0),(.075,.02)],rope,0,0,0,14),tube([gp(x+.05,.55,.16),gp(x+.12,.2,.34),gp(x,-.2,.36),gp(x-.15,-.4,.2)],.014,rope,5)];L[-2].location=gp(x+.03,.52,.1)
done(L,'g_water')
# ---- horse, coat 'team' so it can be bay, black or dun
hc=furmat('paint',.5)
def horse(k,c,d,c2):
    f=lambda x,y,z,a,b,e:mx(mx(c,c2,sst(.3,-.9,b)*.6+nz(x,y,z,1.5)*.25),d,.9*sst(.75,.35,y)+.6*sst(1.98,2.06,x)*(y>2.2))
    B=[(0,1.62,0,.85,.47,.4),(.55,1.7,0,.46,.5,.37),(-.6,1.74,0,.5,.49,.41),(-.95,1.74,0,.24,.34,.29),(.86,1.92,0,.36,.44,.26),(1.02,2.16,0,.3,.38,.21),(1.18,2.42,0,.25,.32,.17),(1.33,2.66,0,.21,.25,.15),(1.46,2.74,0,.2,.2,.145),(1.6,2.69,0,.19,.17,.135),(1.72,2.59,0,.17,.15,.115),(1.84,2.49,0,.15,.125,.1),(1.95,2.4,0,.135,.11,.095),(2.03,2.34,0,.1,.09,.085)]
    for s in(-1,1):
        B+=[(.68,1.35,s*.17,.23,.36,.17),(-.75,1.4,s*.19,.3,.42,.19)]+line((.7,1.2,s*.17),(.7,.72,s*.17),.13,.085,6)+[(.71,.72,s*.17,.08,.09,.075)]+line((.7,.65,s*.17),(.7,.2,s*.17),.055,.05,7)+[(.72,.16,s*.17,.065,.06,.06)]+line((-.82,1.2,s*.19),(-.98,.85,s*.19),.155,.085,6)+[(-.99,.8,s*.19,.085,.1,.065)]+line((-.97,.72,s*.19),(-.93,.2,s*.19),.056,.05,7)+[(-.91,.16,s*.19,.065,.06,.06)]
        B+=[(1.4,2.93,s*.075,.035,.085,.025)]
    o=body(B,.05,5200,f,3);L=[o]+[stick(o,1.63,2.77,s,.028,eye,.3) for s in(-1,1)]+[tube([gp(x+.02,.13,s*z),gp(x+.05,0,s*z)],lambda u:.07+.03*u,pbr('hoof',None,'#2b2018',.5),12) for s in(-1,1) for x,z in((.72,.17),(-.91,.19))]
    L.append(puff(line((.92,2.34,0),(1.38,2.9,0),.07,.05,8)+[(1.5,2.92,0,.07,.05,.05)],.045,500,f,1100,.3,.014,lambda *a:mx(d,c,nz(*a[:3],9)*.35),.75,lambda x,y,z:(-.35,-1,.75 if z>-.02 else -.5),mat=fr))
    L.append(puff(line((-1.14,1.9,0),(-1.3,1.45,0),.05,.045,6),.04,200,f,800,.7,.015,lambda *a:mx(d,c,nz(*a[:3],9)*.3),.85,lambda *a:(-.12,-1,0),mat=fr))
    L+=[rg(1.9,2.44,.098,.125,-.75,leath,.012,16),rg(1.5,2.74,.13,.2,-.4,leath,.012,16)]+[tube([gp(1.88,2.5,s*.1),gp(1.55,2.72,s*.125)],.01,leath,5) for s in(-1,1)]
    done(L,'horse%d'%k)
horse(0,'#7a4522','#1d120c','#a5683a');horse(1,'#2c211c','#0f0b09','#4a372d');horse(2,'#94703f','#2c1c10','#b08c5a')
# ---- pots, well, stall, fence
cl2=pbr('clay2',None,'#8d4a2c',.75)
def pot(s,m,x,z,k=0):
    P=[(0,0),(.16,0),(.2,.03),(.34,.28),(.36,.46),(.3,.64),(.17,.76),(.15,.84),(.21,.9),(.2,.92),(.12,.84),(.1,.7)];o=lathe([(r*s,h*s*(1.15 if k else 1)) for r,h in P],m,0,0,0,28);o.location=gp(x,0,z);b=lathe([(.363*s,.44*s*(1.15 if k else 1)),(.366*s,.5*s*(1.15 if k else 1)),(.35*s,.55*s*(1.15 if k else 1))],pbr('slip',None,'#e2c79a',.8),0,0,0,28);b.location=gp(x,0,z);return [o,b]
done(pot(1,clay,0,0)+pot(.8,cl2,.68,.2,1)+pot(.66,clay,.2,.66),'pots')
st=pbr('stone','painted_concrete_02','#b99a74',.95)
L=[]
for j in range(4):
    for i in range(14):a=(i+j*.5)/14*6.2832;L.append(bx(.4,.2,.26,math.cos(a)*.86,.1+j*.205,math.sin(a)*.86,st,.05,1.2,2,(0,0,-a+math.pi/2)))
wm=pbr('wellw',None,'#1b3a42',.05);L+=[lathe([(0,.55),(.76,.55)],wm,0,0,0,24)]+[bx(.12,2.1,.12,s*.98,1.05,0,dwood,.02) for s in(-1,1)]+[cyl(.07,2.2,0,2.0,0,dwood,'x',12),tube([gp(.1,1.95,.07),gp(.1,1.1,.07)],.018,rope,6),lathe([(0,0),(.13,0),(.17,.26),(.16,.26),(.12,.03)],crate,0,0,0,18)];L[-1].location=gp(.1,.85,.07);done(L,'well')
awn=pbr('team2','hessian_230','#efe8dc',.95);cream=pbr('cream','hessian_230','#f0e2c0',.9);L=[]
for s in(-1,1):L+=[cyl(.055,2.75,s*1.35,1.37,-.62,dwood,'y',10),cyl(.055,2.3,s*1.35,1.15,.78,dwood,'y',10)]
L+=[bx(2.7,.08,1.15,0,.82,.05,crate,.015,1.2)]+[bx(.1,.8,.1,x,.4,z,dwood,.015) for x in(-1.2,1.2) for z in(-.4,.5)]+[bx(2.7,.08,.7,0,.3,0,crate,.015,1.2)]
aw=grid(36,10,lambda u,v:gp((u-.5)*3.1,2.72-v*.5-.14*math.sin(v*math.pi)*(1-.4*abs(u-.5))-.03*abs(math.sin(u*9*math.pi/1.0)),-.75+v*1.85),awn);aw.data.materials.append(cream)
for p in aw.data.polygons:p.material_index=int((p.center.x+1.55)/3.1*9)%2
va=grid(72,3,lambda u,v:gp((u-.5)*3.1,2.22-v*.2*(.55+.45*abs(math.sin(u*9*math.pi))),1.1+.015*math.sin(u*40)),awn);va.data.materials.append(cream)
for p in va.data.polygons:p.material_index=int((p.center.x+1.55)/3.1*9)%2
for q_ in(aw,va):
    q=q_.modifiers.new('t','SOLIDIFY');q.thickness=.03;sel(q_);bpy.ops.object.modifier_apply(modifier='t');boxuv(q_,1)
L+=[aw,va]
for i,c in enumerate(('#b8452f','#d9a23a','#5d7f3a')):
    bk=lathe([(0,0),(.24,0),(.31,.16),(.33,.17),(.3,.18),(.24,.06)],pbr('straw','hessian_230','#d8b866',1),0,0,0,20);bk.location=gp(-.9+i*.72,.86,.25);L.append(bk)
    for j in range(11):a=j*2.4;r=.072*math.sqrt(j);L.append(ball(.072,-.9+i*.72+math.cos(a)*r,1.0+.05*(1-j/16),.25+math.sin(a)*r,pbr('fr'+c,None,c,.5),1,.95,1,7))
for i in range(4):L+=roll(-.75+i*.5,.98,-.28,.11,.46,cols[i],gold)
o=lathe([(r*.5,h*.5) for r,h in((0,0),(.16,0),(.34,.28),(.36,.46),(.17,.76),(.21,.9),(.12,.84))],clay,0,0,0,20);o.location=gp(1.12,.86,.15);L.append(o);L+=roll(-.5,.5,.1,.15,1.1,RG[0])+roll(-.5,.5,.42,.15,1.1,RG[1])+[x for x in sack(.7,0,sk1,ball(.01,.7,0,0,sk1))[:2]]
for o in L[-2:]:o.location=Vector(o.location)+Vector(gp(0,.62,0));o.scale=(.8,.8,.7)
done(L,'stall')
L=[]
for i in range(5):L.append(cyl(.08,1.35,i*1.5,.62,0,dwood,'y',10))
L+=[cyl(.055,6.2,3,y,.07,dwood,'x',10) for y in(.55,1.05)];done(L,'fence')
world('#9fc0d8',.9)
for o in LO:o.hide_render=True
print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO})
if DR:
    plane(90,90,(0,0,0),(0,0,-.02),pbr('fl',None,'#b99a6c',.9),5);area((-8,-20,18),(0,0,3),5,5,6000,'#fff0d8')
    def sh(n,x,y,z,r=0):
        o=next(o for o in LO if o.name==n);o=o.copy();bpy.context.scene.collection.objects.link(o);o.hide_render=False;o.location=gp(x,y,z);o.rotation_euler=(0,0,r);return o
    for n in('cbody','rug'):sh(n,-4,0,0)
    for x,f in((.95,1),(-.95,0)):
        for s in(-1,1):sh('cup%d'%f,-4+x,1.66,s*.28);sh('clo%d'%f,-4+(x+.02 if f else x-.13),1.0,s*.28)
    for k in range(3):sh('horse%d'%k,1.2+k*3,0,-1-k*.6,-.3)
    sh('g_silk',-4.05,2.2,.72);sh('stall',-9,0,-3,.2);sh('well',-6.8,0,-3.5);sh('pots',-1,0,1.5);sh('fence',0,0,-4)
    for i,g in enumerate(('silk','rugs','pepper','incense','glass','lacquer','jade','water')):sh('g_'+g,-7.5+i*1.95,.55,4.2)
    cycles(20,(1700,1000));snap('/tmp/v/r1.png',gp(-1.5,4,17),gp(-1.3,1.7,0),40,0)
elif '--pics' in sys.argv:
    area((-3,-4,5),(0,0,0),2.5,2.5,330,'#fff0d8');area((4,-3,2),(0,0,0),3,3,70,'#cfe0ff')
    bg=dict(silk='#f0d9a8',lacquer='#e9cfa4',jade='#e8d3b2',horses='#a9c08a',pepper='#8a4038',rugs='#d8c5a0',incense='#5b3f7a',glass='#efe0c6',water='#d9b57e')
    for g,c in bg.items():
        ho=g=='horses';o=next(o for o in LO if o.name==('horse0' if ho else 'g_'+g));o.hide_render=False;o.rotation_euler=(0,0,-.45);b=plane(60,60,(0,0,0),(0,0,0),pbr('bg'+g,None,c,.9),5);b.location=(0,0,0 if ho else -.52)
        cycles(40,(468,360));snap('/tmp/v/gp_%s.png'%g,gp(.4,2.6,8.2) if ho else gp(0,1.5,3.7),gp(.25,1.55,0) if ho else gp(0,.03,.1),58 if ho else 64,0);bpy.data.objects.remove(b);o.hide_render=True
else:bakeset('silk0',[],[],LO,None,20)
