"""River Race: canoe, paddle, lane buoys, finish posts, start dock. Canoes point to +x"""
import sys;sys.path.insert(0,'/tmp/v')
from fur import *
DR='--draft' in sys.argv;wipe();random.seed(5);bx=bxt
team=pbr('team',None,'#b02a1c',.22);ced=pbr('ced','wood_planks_grey','#c98a4e',.55);ash=pbr('ash','rough_wood','#d9b07a',.5);wht=pbr('wht',None,'#f2efe6',.3);wd=pbr('wd','rough_wood','#8a6746',.9);wd2=pbr('wd2','wood_planks_grey','#a5866a',.9);rp=pbr('rp','hessian_230','#c9b48c',.95);org=pbr('org',None,'#f2a019',.28);rd=pbr('rd',None,'#c8321d',.3);stl=pbr('steel',None,'#9aa3ad',.3,1)
LN,BM=4.1,1.0
def wd_(u):return BM*max(.0,1-u*u*.998)**.6
def rise(u):return .62*abs(u)**4.5
def sec(u,t,ins=0):
    """t 0..1 from one gunwale round the bottom to the other"""
    a=t*math.pi;w=wd_(u)-ins*.05;s=math.sin(a);c=math.cos(a);h=.92+rise(u);p=.72;y=.92+rise(u)-(abs(s)**p)*(h-.02-ins*.05*0)+ins*.05*abs(s);z=-math.copysign(abs(c)**.62,c)*max(w,.0)
    x=u*LN*(1+.045*(1-abs(s))*abs(u)**6);return x,y,z
N=56;K=22
def skin(ins,m):
    o=grid(N,K,lambda i,j:gp(*sec((i*2-1)*(1-.012*ins),j,ins)),m);fixn(o)
    return o
out=skin(0,team);out.data.materials.append(wht)
for p in out.data.polygons:
    c=[out.data.vertices[i].co for i in p.vertices];y=sum(v.z for v in c)/4;x=sum(v.x for v in c)/4;h=.92+rise(x/LN);p.material_index=1 if h-.2<y<h-.11 else 0
inn=skin(1,ced);boxuv(inn,1.1)
for o,s in((out,1),(inn,-1)):
    n=sum((p.normal.z if abs(p.center.x)<1 and abs(p.center.y)<.3 else 0) for p in o.data.polygons)
    if n*s>0:o.data.flip_normals()
L=[out,inn]
for s in(0,1):
    P=[sec(u,s) for u in np.linspace(-1,1,50)];L+=[tube([gp(x,y+.015,z+(.03 if z>0 else -.03)) for x,y,z in P],.045,ash,8),tube([gp(x*.985,y+.01,z*.94) for x,y,z in P[1:-1]],.035,ash,6)]
for i in range(25):
    u=-.86+i*.0717;P=[sec(u,t,1) for t in np.linspace(.02,.98,16)];L.append(tube([gp(x,y+.02,z) for x,y,z in P],.028,ash,5))
for s in(-1,1):
    P=[sec(s*.88,t,1) for t in(0,1)];L.append(mesh('deck',[gp(s*LN*1.03,.95+rise(1),0)]+[gp(x,y+.045,z) for x,y,z in P],[(0,1,2)] if s>0 else [(0,2,1)],ash));boxuv(L[-1],.6)
for x,w in((-1.75,.5),(1.55,.5)):
    z=wd_(x/LN)*.93;L+=[bx(.09,.06,z*2,x-.22,.74,0,ash,.02),bx(.09,.06,z*2,x+.22,.74,0,ash,.02),bx(.4,.03,z*1.5,x,.765,0,rp,.01)]
L.append(bx(.11,.06,wd_(0)*1.9,0,.86,0,ash,.02));L+=[bx(.62,.34,.5,-.55,.32,.1,pbr('bag','hessian_230','#8d8058',.95),.12,.5)]
L.append(tube([gp(3.5,1.2,.1),gp(3.0,.5,.2),gp(2.7,.25,-.1),gp(2.9,.2,.2),gp(3.1,.3,0)],.025,rp,6));done(L,'canoe')
# paddle: top grip at the origin, blade down the -y axis
bl=grid(10,16,lambda u,v:gp((u-.5)*.46*(math.sin(min(1,v*1.25+.12)*math.pi/2)**.8)*(1 if v<.86 else math.sqrt(max(0,1-((v-.86)/.142)**2))),-1.85-v*1.0,0),team);q=bl.modifiers.new('s','SOLIDIFY');q.thickness=.035;q.offset=0;sel(bl);bpy.ops.object.modifier_apply(modifier='s');autosmooth(bl,40);boxuv(bl,1)
done([bl,tube([gp(0,-.02,0),gp(0,-2.1,0)],.042,ash,10),tube([gp(-.15,0,0),gp(0,.02,0),gp(.15,0,0)],.05,ash,8),tube([gp(0,-2.1,.0),gp(0,-2.6,0)],.03,ash,8)],'paddle')
done([lathe([(0,-.35),(.45,-.32),(.66,-.1),(.72,.2),(.66,.5),(.45,.72),(.2,.82),(.14,.86),(0,.86)],org,0,0,0,28),lathe([(.735,.05),(.75,.2),(.735,.35)],wht,0,0,0,28),lathe([(0,.84),(.16,.84),(.17,.9),(.3,.94),(.3,1.0),(.02,1.9),(0,1.9)],rd,0,0,0,24)],'rbuoy')
def log(r,L,x,y,z,ax='y'):
    o=cyl(r,L,x,y,z,wd,ax,14,.05,r*.9);return o
L=[log(.5,16,0,5,0)]+[lathe([(.54,-.1),(.58,0),(.54,.1)],rp,0,0,0,18) for _ in range(5)];
for i,o in enumerate(L[1:]):o.location=gp(0,8.6+i*.16,0)
L+=[ball(.42,0,13.1,0,rd)];done(L,'fpole')
L=[bx(.62,.14,7.2,-1.9+i*.66,.9,0,wd2,.03,1.3) for i in range(7)]+[bx(4.7,.34,.3,.1,.66,z,wd,.03) for z in(-3,0,3)]+[log(.2,3.6,x,-.3,z) for x in(-1.9,2.2) for z in(-3.2,3.2)]+[tube([gp(2.2,1.5,-3.2),gp(2.2,1.05,0),gp(2.2,1.5,3.2)],.04,rp,6)];done(L,'sdock')
world('#9fc0d8',.9)
for o in LO:o.hide_render=True
print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO})
if DR:
    plane(90,90,(0,0,0),(0,0,-.02),pbr('fl',None,'#3d6a72',.3),5);area((-8,-20,18),(0,0,3),5,5,6000,'#fff0d8')
    for n,x,z,r in(('canoe',-1,0,-.35),('paddle',4.6,1,.3),('rbuoy',6,1,0),('sdock',-7,-4,.4),('fpole',8,-5,0)):o=next(o for o in LO if o.name==n);o.hide_render=False;o.location=gp(x,3 if n=='paddle' else 0,z);o.rotation_euler=(0,0,r)
    cycles(20,(1500,800));snap('/tmp/v/r1.png',gp(0,7.5,17),gp(0,1.5,0),38,0)
else:bakeset('river0',[],[],LO,None,20)
