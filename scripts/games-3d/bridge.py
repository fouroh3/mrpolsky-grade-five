"""Bridge Crew: steam engine, mine carts, trestle pieces, tunnel mouth, headframe, crane. Track runs along x, rail top y .21"""
import sys;sys.path.insert(0,'/tmp/v')
from kit2 import *
DR='--draft' in sys.argv;wipe();random.seed(5);bx=bxt
grn=pbr('green',None,'#17493a',.3);blk=pbr('blk',None,'#1b1d22',.42,.3);brs=pbr('brass',None,'#d9a545',.24,1);red=pbr('red',None,'#a92c1c',.38);stl=pbr('steel',None,'#aeb4bb',.3,1);irn=pbr('iron','rust_coarse_01',tint='#6a5f5a',rough=.7,metal=.5);wd=pbr('wd','rough_wood',tint='#8a6746',rough=.9,nor=1.3);wd2=pbr('wd2','rough_wood',tint='#6c4d36',rough=.9,nor=1.3);wdr=pbr('wdr','rough_wood',tint='#7d3a28',rough=.85,nor=1.2);pl=pbr('pl','wood_planks_grey',tint='#8f6f52',rough=.85);snow=pbr('snow','snowc',rough=.7,nor=.7);win=em('win','#ffcf7e',2.2);lam=em('lampg','#fff0c4',4);team=pbr('team',None,'#a8452c',.45,.2);coal=pbr('coal',None,'#1c1c20',.6);gold=pbr('gold',None,'#f2b532',.3,1);rope=pbr('rope','rough_linen',tint='#a98c60',rough=.95);rdp=pbr('rdp',None,'#b3341f',.42,.2);drk=pbr('hole',None,'#0b0a0d',1)
def sn(w,h,d,x,y,z,r=None):return dec(snowy(bx(w,h,d,x,y,z,snow,min(h*.48,.12),1,3,r),.022,2.6),170)
def riv(P,ax,r=.018,m=None):return [cyl(r,.016,x,y,z,m or brs,ax,8,.005) for x,y,z in P]
def lx(P,m,x0=0,y=2.1,z=0,n=48):o=lathe([(r,-x) for x,r in P][::-1],m,0,0,0,n,uv=1);o.rotation_euler=(0,-math.pi/2,0);o.location=gp(x0,y,z);return o
# ---- engine
L=[lx([(-4.25,1.0),(-.62,1.0)],grn),lx([(-.72,1.02),(-.7,1.06),(-.14,1.06),(-.1,1.04),(-.1,0)],blk),lx([(-.1,.78),(-.05,.77),(-.02,.7),(.02,.4),(.03,0)],blk),cyl(.07,.12,.05,2.1,0,brs,'x',20)]
for x in(-.72,-1.5,-2.3,-3.1,-4.05):L.append(lx([(x-.05,1.0),(x-.045,1.035),(x+.045,1.035),(x+.05,1.0)],brs))
L+=[tube([gp(.07,2.1,0),gp(.1,2.1+.3*s,.3*t)],.022,brs,8) for s,t in((.7,.7),(-.7,.7))]+riv([(-.02+.0,2.1+math.cos(a)*.9,math.sin(a)*.9) for a in np.linspace(0,6.02,20)],'x',.026,blk)+riv([(-.42,2.1+math.cos(a)*1.06,math.sin(a)*1.06) for a in np.linspace(0,6.02,22)],'x',.024,blk)
# chimney: balloon stack
L+=[lathe([(.42,2.95),(.36,3.05),(.27,3.14),(.24,3.3),(.25,3.75),(.34,3.95),(.56,4.28),(.6,4.42),(.5,4.62),(.4,4.72),(.34,4.72),(.34,4.5)],blk,-.85,0,0,48),lathe([(.58,4.34),(.625,4.4),(.58,4.46)],brs,-.85,0,0,48),lathe([(.5,2.9),(.47,3.08),(.42,3.12),(.42,3.34),(.4,3.52),(.3,3.68),(.14,3.76),(0,3.78)],brs,-2.05,0,0,40),lathe([(.5,2.9),(.47,3.05),(.42,3.08),(.42,3.3),(.36,3.42),(0,3.44)],grn,-3.3,0,0,40),lathe([(.43,3.26),(.45,3.3),(.43,3.34)],brs,-3.3,0,0,40),cyl(.05,.3,-3.3,3.55,.12,brs),cyl(.05,.3,-3.3,3.55,-.12,brs)]
L+=[lathe([(.0,.14),(.05,.14),(.08,.06),(.17,-.1),(.2,-.14)],brs,-2.7,3.42*0,0,32)];L[-1].location=gp(-2.7,3.45,0);L+=[tube([gp(-2.7,3.05,s*.24),gp(-2.7,3.55,s*.24),gp(-2.7,3.62,0)],.022,blk,8) for s in(-1,1)]
# headlamp
L+=[bx(.42,.5,.5,-.34,3.42,0,blk,.05),bx(.5,.06,.58,-.34,3.7,0,red,.03),lx([(-.14,.2),(-.08,.235),(-.06,.235),(-.06,.2)],brs,0,3.42),lx([(-.1,.2),(-.07,.12),(-.05,0)],lam,0,3.42),bx(.3,.1,.4,-.34,3.13,0,blk,.03)]
# frame, running boards, pilot
L+=[bx(5.9,.34,1.5,-3.2,1.0,0,red,.04),bx(4.5,.07,2.5,-2.55,1.48,0,blk,.02),bx(4.5,.05,.05,-2.55,1.5,1.26,brs,.01),bx(4.5,.05,.05,-2.55,1.5,-1.26,brs,.01),bx(.3,.5,2.3,-.02,1.0,0,red,.05)]
for s in(-1,1):
    L+=[cyl(.34,1.0,-.95,.95,s*1.22,grn,'x',36,.03),cyl(.37,.09,-.46,.95,s*1.22,brs,'x',36,.02),cyl(.37,.09,-1.44,.95,s*1.22,brs,'x',36,.02),cyl(.13,.1,-.38,.95,s*1.22,stl,'x',24,.02),cyl(.05,.9,-1.85,.95,s*1.22,stl,'x',16,.01),tube([gp(-.3,3.0,s*.7),gp(-3.9,3.0,s*.75)],.022,brs,8),tube([gp(-.95,1.3,s*1.15),gp(-.9,1.9,s*1.02)],.07,grn,14)]+[cyl(.03,.16,x,2.92,s*.74,brs,'y',10,.01) for x in(-.9,-1.9,-2.9,-3.8)]
for i in range(9):
    t=(i-4)/4;L.append(tube([gp(.1,.78,t*1.0),gp(1.0-abs(t)*.62,.34,t*.95)],.035,red,8))
L+=[bx(.12,.1,2.1,.12,.8,0,red,.02),tube([gp(.42,.32,1.0),gp(.72,.3,.5),gp(1.06,.3,0),gp(.72,.3,-.5),gp(.42,.32,-1.0)],.045,red,8),bx(.5,.1,.14,.55,.98,0,blk,.03)]
# cab
c0,c1=-6.15,-4.15
for s in(-1,1):
    z=s*1.14;L+=[bx(2.0,1.05,.07,-5.15,1.75,z,grn,.015),bx(.16,1.3,.07,c1-.08,2.9,z,grn,.01),bx(.16,1.3,.07,c0+.08,2.9,z,grn,.01),bx(2.0,.2,.07,-5.15,3.62,z,grn,.01),bx(.12,1.2,.07,-5.15,2.9,z,grn,.01),bx(1.6,.05,.1,-5.15,2.3,z,brs,.01),bx(1.66,1.1,.02,-5.15,2.95,z-s*.03,win,.004)]+[bx(1.5,.03,.02,-5.15,y,s*1.18,brs,.004) for y in(1.4,2.08)]+[bx(.03,.7,.02,x,1.74,s*1.18,brs,.004) for x in(-5.9,-4.4)]
L+=[bx(.07,2.5,2.3,c1-.03,2.48,0,grn,.01),bx(.07,1.1,2.3,c0+.03,1.75,0,grn,.01),bx(.04,.5,.45,c1+.02,3.2,.78,win,.01),bx(.04,.5,.45,c1+.02,3.2,-.78,win,.01),bx(2.1,.1,2.3,-5.15,1.24,0,pl,.01)]
L.append(grid(16,2,lambda u,v:gp(-6.45+v*2.6,3.68+.36*math.sin(u*math.pi),-1.45+u*2.9),blk));q=L[-1].modifiers.new('s','SOLIDIFY');q.thickness=.07;sel(L[-1]);bpy.ops.object.modifier_apply(modifier='s');boxuv(L[-1],1)
L.append(grid(20,8,lambda u,v:gp(-6.36+v*2.4,3.76+.4*math.sin(u*math.pi)+.05*noise.noise(Vector((v*6,u*7,3)))-(.08 if u in(0,1) or v in(0,1) else 0),-1.38+u*2.76),snow));boxuv(L[-1],1);fixn(L[-1]);done(L,'loco')
def wheel(r,m,n,name,cw=True):
    w=.16;L=[lathe([(r*.86,-w/2),(r,-w/2),(r*1.0,w*.3),(r*1.08,w*.34),(r*1.08,w/2),(r*.86,w/2)],stl,0,0,0,40),lathe([(r*.76,-w*.4),(r*.87,-w*.42),(r*.87,w*.42),(r*.76,w*.4)],m,0,0,0,40),lathe([(0,-w*.75),(r*.18,-w*.75),(r*.24,-w*.4),(r*.24,w*.4),(0,w*.4)],m,0,0,0,24),lathe([(0,-w*.95),(r*.1,-w*.9),(r*.1,-w*.7)],brs,0,0,0,16)]
    for i in range(n):a=i/n*6.2832;L.append(tube([(math.cos(a)*r*.2,math.sin(a)*r*.2,0),(math.cos(a)*r*.8,math.sin(a)*r*.8,0)],r*.055,m,8))
    if cw:L.append(prism([(math.cos(a)*r*.8,math.sin(a)*r*.8) for a in np.linspace(-.6,.6,10)]+[(r*.5,.3*r),(r*.5,-.3*r)],.1,m));L[-1].location.z=-.05;
    for o in L:o.rotation_euler=(math.pi/2,0,0)
    bpy.context.view_layer.update();M=mathutils.Matrix.Rotation(math.pi/2,4,'X')
    done(L,name)
wheel(.62,red,10,'wheelL');wheel(.4,blk,6,'wheelS',False)
L=[bx(3.9,.14,.07,0,0,0,stl,.02)]+[cyl(.12,.1,x,0,0,stl,'z',20,.02) for x in(-1.85,-.1,1.7)]+[cyl(.045,.13,x,0,0,brs,'z',12,.01) for x in(-1.85,-.1,1.7)];done(L,'rod')
# mine cart: top 2.67 x 2.03
def tub(w0,d0,w1,d1,y0,y1,m,t=.05):
    R=lambda w,d,y,n=8,r=.16:[gp(sx*(w/2-r)+r*math.cos(a),y,sz*(d/2-r)+r*math.sin(a)) for sx,sz,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for a in[math.radians(a0+90*i/n) for i in range(n+1)]];S=[R(w0,d0,y0),R(w1,d1,y1),R(w1+.06,d1+.06,y1),R(w1+.06,d1+.06,y1+.06),R(w1-t,d1-t,y1+.06),R(w0-t,d0-t,y0+.05)];k=len(S[0]);V=sum(S,[]);F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(5) for i in range(k)]+[tuple(range(k))[::-1],tuple(5*k+i for i in range(k))];o=mesh('tub',V,F,m,True);fixn(o);autosmooth(o,35);boxuv(o,1);return o
L=[tub(1.75,1.35,2.6,2.0,1.02,2.5,team),bx(2.5,.2,.2,0,.9,.55,wd2,.02),bx(2.5,.2,.2,0,.9,-.55,wd2,.02),bx(.18,.16,1.5,.75,.82,0,irn,.02),bx(.18,.16,1.5,-.75,.82,0,irn,.02),bx(.9,.09,.12,1.6,.92,0,irn,.02),cyl(.05,1.9,.75,.63,0,stl,'z'),cyl(.05,1.9,-.75,.63,0,stl,'z')]
for s in(-1,1):
    for x in(-.72,0,.72):f=lambda y:(1.35+(y-1.02)/1.48*.65)/2;L.append(tube([gp(x*(.92+.0),1.06,s*(f(1.06)+.012)),gp(x*1.2,2.48,s*(f(2.48)+.012))],.03,irn,6));L+=riv([(x*(.92+.28*t)+d,1.06+1.42*t,s*(f(1.06+1.42*t)+.012)) for t in(.12,.37,.62,.87) for d in(-.06,.06)],'z',.022,irn)
done(L,'cart')
o=model('boulder_01',(0,0,0),0,1);dec(o,260);V=[v.co.copy() for v in o.data.vertices];c=sum(V,Vector())/len(V);m=max((v-c).length for v in V)
for v in o.data.vertices:v.co=(v.co-c)/m;v.co.z*=1.35
o.data.materials.clear();o.data.materials.append(gold);autosmooth(o,50);done([o],'nug')
# ---- track pieces
for i in range(4):
    L=[bx(.5,.28,3.4+random.uniform(-.12,.12),0,-.18,0,[wd,wd2,wd,wd2][i],.035,.9)]
    for s in(-1,1):L+=[bx(.34,.025,.42,0,-.03,s*.98,irn,.005)]+[bx(.05,.05,.07,x,.0,s*.98+z,irn,.012) for x,z in((-.09,.14),(.09,-.14))]
    if i>1:L+=[dec(snowy(bx(.48,.15,.72,0,.01,(1.34 if i==2 else -1.32),snow,.07,1),.05,3),150),dec(snowy(bx(.4,.1,.6,.02,.0,(.2 if i==2 else -.3),snow,.048,1),.04,3),120)]
    done(L,'tie%d'%i)
def bar(a,b,m,t,d=None):
    A=Vector(gp(*a));B=Vector(gp(*b));o=box(t,d or t,(B-A).length,0,0,0,m,.02 if t<.3 else .035,.9,1);o.rotation_mode='QUATERNION';o.rotation_quaternion=(B-A).to_track_quat('Z','Y');o.location=(A+B)/2;bpy.context.view_layer.update();return o
def bent(a,b,c,name,w):
    L=[bx(w*1.25,.58,4.4,0,-1.45,0,a,.05,.9),sn(w*1.15,.14,.9,0,-1.16,1.75),sn(w*1.15,.14,.9,0,-1.16,-1.7)];H=20
    def beam(z0,y0,z1,y1,m,t,x=0,d=None):return bar((x,y0,z0),(x,y1,z1),m,t,d)
    zi=lambda y:.75+(-1.7-y)/17.5*.9;zo=lambda y:1.9+(-1.7-y)/17.5*3
    for s in(-1,1):L+=[beam(s*zi(-1.7),-1.7,s*zi(-1.7-H),-1.7-H,b,w*.78),beam(s*zo(-1.7),-1.7,s*zo(-1.7-H),-1.7-H,b,w*.84)]
    for i in range(4):
        y0=-1.9-i*4.8;y1=y0-4.5
        for s,x in((1,w*.52),(-1,-w*.52)):L+=[beam(-s*zo(y0),y0,s*zo(y1),y1,c,.13,x,.34)]
        y=y1-.15;
        for x in(-1,1):L.append(bx(.16,.4,zo(y)*2+.9,x*w*.55,y,0,c,.02,.9))
        L+=[sn(.2,.11,zo(y)*2*.4,w*.55,y+.24,zo(y)*.35),sn(.2,.1,zo(y)*.5,w*.55,y+.24,-zo(y)*.6)]+riv([(w*.66,y,s*zo(y)) for s in(-1,1)]+[(w*.64,y,s*zi(y)) for s in(-1,1)],'x',.05,irn)
    done(L,name)
bent(wd2,wd,wd2,'bent',.62);bent(wdr,wdr,wd2,'bentB',.9)
L=[]
for s in(-1,1):L+=[bx(.5,1.35,.28,0,-.42,s*1.75,rdp,.03),bx(.62,.1,.4,0,.29,s*1.75,rdp,.02),bx(.56,.9,.06,0,-.4,s*1.91,rdp,.01)]+riv([(x,y,s*1.95) for x in(-.2,.2) for y in(-.75,-.5,-.25,0)],'z',.035,stl)+[sn(.56,.1,.34,0,.37,s*1.75)]
done(L,'post')
# ---- tunnel mouth, face at x 0 looking +x, opening 6 wide 7 high
L=[]
for x,w in((0,.95),(-3,.95)):
    L+=[bx(w,7.4,w,x,2.6,s*3.05,wd2,.06,.9) for s in(-1,1)]+[bx(w*1.1,w*1.05,8.4,x,6.35,0,wd,.06,.9)]
L+=[bx(.5,3.4,.5,.05,5.0,s*2.1,wd,.04,.9,3,(s*.8,0,0)) for s in(-1,1)]+[bx(4,.3,.62,-1.6,6.75+.0*i,-3.7+i*.68,wd2,.03,.9) for i in range(12)]
for s in(-1,1):L+=[bx(3.6,.62,.22,-1.6,-.6+i*.66,s*3.5,wd,.03,.9) for i in range(11)]
L+=[snowy(bx(4.5,.6,8.7,-1.6,7.2,0,snow,.28,1),.1,1.2),bx(.2,7,6.4,-3.6,2.6,0,drk,.01),bx(4,.1,6,-1.6,-.85,0,drk,.01)]
for s in(-1,1):L+=[tube([gp(.5,5.3,s*2.9),gp(.9,5.35,s*2.9),gp(.9,5.1,s*2.9)],.03,irn,8),bx(.3,.06,.3,.9,5.08,s*2.9,irn,.02),bx(.22,.36,.22,.9,4.85,s*2.9,lam,.03),bx(.3,.05,.3,.9,4.64,s*2.9,irn,.02)]+[bx(.03,.4,.03,.9+a*.12,4.85,s*2.9+b*.12,irn,.005,1) for a in(-1,1) for b in(-1,1)]
done(L,'portal')
# ---- headframe 17 tall
L=[];P0=lambda sx,sz,y:(sx*(2.3-.085*y),y,sz*(2.3-.085*y))
for sx in(-1,1):
    for sz in(-1,1):L.append(bar(P0(sx,sz,-1.5),P0(sx,sz,15),wd,.42))
for k in range(5):
    y=.2+k*3.3
    for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
        L.append(bar(P0(*a,y),P0(*b,y),wd2,.26))
        if k<4:L+=[bar(P0(*a,y),P0(*b,y+3.3),wd2,.2)]
    L.append(sn(3.6-.5*k,.12,.3,0,y+.18,P0(1,1,y)[2]))
L+=[bx(4.6,.25,4.2,0,13.4,0,pl,.02),bx(4.9,.18,2.7,0,16.95,1.15,rdp,.02,1,3,(.5,0,0)),bx(4.9,.18,2.7,0,16.95,-1.15,rdp,.02,1,3,(-.5,0,0)),snowy(bx(5.0,.3,2.7,0,17.2,1.15,snow,.14,1,3,(.5,0,0)),.06,1.4),snowy(bx(5.0,.3,2.7,0,17.2,-1.15,snow,.14,1,3,(-.5,0,0)),.06,1.4),bar((3.6,-1,.8),(1.0,13.3,.8),wd,.4),bar((3.6,-1,-.8),(1.0,13.3,-.8),wd,.4)]
for s in(-1,1):
    w=[lathe([(1.08,-.1),(1.2,-.1),(1.13,0),(1.2,.1),(1.08,.1)],irn,0,0,0,40),cyl(.16,.3,0,0,0,irn)]+[tube([(0,0,0),(math.cos(a)*1.1,math.sin(a)*1.1,0)],.035,irn,6) for a in np.linspace(0,5.5,8)]
    for o in w:o.matrix_world=mathutils.Matrix.Translation(gp(.3,14.9,s*.7))@mathutils.Matrix.Rotation(math.pi/2,4,'X')@o.matrix_world
    bpy.context.view_layer.update();L+=w+[tube([gp(-.85,14.8,s*.7),gp(-.85,0,s*.7)],.03,irn,6)]
done(L,'headframe')
L=[bx(.30,.14,3.0,-5.9+i*.31,-.38+random.uniform(-.01,.01),0,pl,.015,1) for i in range(39)]+[bx(12,.5,.2,0,-.65,1.45,wd2,.03,.9)]+[snowy(bx(3.9,.16,1.7,-4+i*4,-.25,-.55,snow,.075,1),.06,1.3) for i in range(3)]
L+=[cyl(.3,.85,-4.6,.12,-.7,pl,'y',24),bx(.9,.7,.7,-3.7,.04,-.8,pl,.03),bx(.7,.5,.6,-3.65,.64,-.8,wd,.03),bx(1.0,.12,.8,-3.7,.95,-.8,snow,.05)];done(L,'platform')
L=[cyl(.07,3.9,0,1.0,0,irn,'y',16),cyl(.13,.5,0,-.7,0,irn,'y',16),bx(.5,.06,.5,0,3.0,0,irn,.02),bx(.34,.55,.34,0,3.32,0,lam,.03),bx(.56,.07,.56,0,3.64,0,irn,.03),sn(.56,.12,.56,0,3.74,0)]+[bx(.035,.6,.035,a*.19,3.32,b*.19,irn,.006,1) for a in(-1,1) for b in(-1,1)];done(L,'lamp')
L=[bx(.8,19,.8,0,7,-3.4,wd2,.06,.9),bx(.7,.7,4.6,0,16.3,-1.6,wd,.05,.9),bar((0,12.6,-3.2),(0,16.0,-.9),wd,.45),sn(.72,.16,4.4,0,16.74,-1.6),cyl(.28,.5,0,16.45,0,irn,'x')]+[bx(.95,.14,.95,0,y,-3.4,irn,.02) for y in(3,9,15)];done(L,'mast')
L=[bx(2.5,.34,.16,0,16.02,s*.3,rdp,.03) for s in(-1,1)]+[bx(.3,.6,.5,x,15.85,0,rdp,.03) for x in(-1.1,0,1.1)]+[cyl(.34,.14,x,16.45,0,irn,'z',28,.02) for x in(-.85,.85)]+[cyl(.08,.66,x,16.45,0,stl,'z',12) for x in(-.85,.85)]+riv([(x,16.02,.39) for x in(-1.1,-.4,.4,1.1)],'z',.05,stl)+[sn(.7,.1,.5,0,16.25,0)];done(L,'trolley')
o=model('wooden_barrels_01',(0,0,0),0,1);print('BAR',o.dimensions[:])
B=[lathe([(.0,-.74),(.58,-.74),(.6,-.76),(.63,-.74),(.69,-.4),(.72,0),(.69,.4),(.63,.74),(.6,.76),(.58,.74),(0,.74)],pl,0,0,0,40,uv=1)]+[lathe([(r,y-.05),(r+.022,y-.045),(r+.022,y+.045),(r,y+.05)],irn,0,0,0,40) for y,r in((-.62,.655),(-.32,.702),(.32,.702),(.62,.655))];bpy.data.objects.remove(o)
for o in B:o.rotation_euler=(math.pi/2,0,0)
bpy.context.view_layer.update();done(B,'barrel')
for o in LO:o.hide_render=True
T_={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO};print(T_,sum(T_.values()));world('#b9b4d8',.7)
if DR:
    plane(200,200,(0,0,-6),(0,0,0),snow,4);area((-14,-18,16),(0,0,1),5,5,7000,'#ffd2a0')
    def at(n,x,y,z,ry=0,s=1):o=next(o for o in LO if o.name==n);c=o.copy();c.hide_render=False;link(c);c.location=gp(x,y,z);c.rotation_euler=(0,0,ry);c.scale=(s,)*3
    at('loco',2,0,0)
    for x in(-1.2,-2.9,-4.7):at('wheelL',2+x,.85,1.02);
    at('rod',2-2.95,.85,1.16)
    for k in range(2):
        at('cart',-5.9-k*3.4,0,0)
        for q in(-.75,.75):at('wheelS',-5.9-k*3.4+q,.63,.98)
        for i in range(14):at('nug',-5.9-k*3.4+math.cos(i*2.4)*.3*math.sqrt(i%9),2.5+i//9*.4,math.sin(i*2.4)*.22*math.sqrt(i%9),i,.36)
    for i in range(24):at('tie%d'%(i*7%4),-14+i*1.05,0,0)
    for x in(-10,-5,0):at('bent',x,0,0)
    at('bentB',5,0,0);at('post',6.2,0,0);at('portal',-15,0,0);at('headframe',14,-3,-14);at('platform',10,0,-4);at('lamp',7,0,-3);at('mast',9,-2,-1);at('trolley',4,-8,-1);at('barrel',7,.95,0)
    cycles(24,(1900,1000));snap('/tmp/v/r1.png',gp(6,4.5,24),gp(-.5,2.2,0),34,.1)
else:bakeset('bridge',[],[],LO,None,20)
