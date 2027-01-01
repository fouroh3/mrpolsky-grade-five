import sys;sys.path.insert(0,'/tmp/v')
from fur import *
DR='--draft' in sys.argv;wipe();random.seed(5)
sk=furmat('paint',.8);blk=pbr('eye',None,'#0b0705',.05)
B=[(0,.32,0,.25,.2,.17),(-.2,.32,0,.24,.23,.19),(.2,.36,0,.19,.19,.15),(.36,.46,0,.14,.13,.11),(.5,.54,0,.15,.135,.125),(.62,.5,0,.1,.085,.08),(.69,.475,0,.055,.05,.05)]
for s in(-1,1):B+=[(.56,.47,s*.07,.07,.06,.05),(-.26,.2,s*.13,.17,.14,.08),(-.16,.08,s*.15,.15,.05,.05),(-.02,.05,s*.16,.08,.035,.04),(.24,.2,s*.1,.07,.13,.05),(.29,.07,s*.1,.05,.09,.035),(.35,.03,s*.1,.07,.03,.035)]
o=blobs(B,sk,.035,'sq',3);dec(o,5000)
def col(x,y,z,nx,ny,nz):
    if ny<-.35 and -.3<x<.5 and abs(z)<.14 or (x>.57 and y<.47) :return '#efe2cc'
    if y<.1:return '#8a4a20'
    k=noise.noise(Vector((x*6,y*6,z*6)))*.5+.5;t=max(0,ny);return mixh('#b8602a','#8f4a22',t*.7+k*.25)
def mixh(a,b,t):A=Vector(lin(a)[:3]);return tuple(A.lerp(Vector(lin(b)[:3]),max(0,min(1,t))))
def C(*a):c=col(*a);return c
import fur as Fm
def L2(c):return c if not isinstance(c,str) else lin(c)[:3]
Fm.lin_=lin
paint(o,lambda *a:L2(col(*a)))
L=[o,fur(o,9000,lambda x,y,z:.028 if x>.45 or y<.1 else .055,.0045,col,.72)]
for s in(-1,1):
    e=blobs([(.46,.68,s*.075,.035,.06,.018),(.45,.73,s*.078,.02,.05,.01)],sk,.02,'ear',1);paint(e,lambda *a:L2('#9a5228'));L+=[e,fur(e,500,.05,.004,lambda *a:'#a85a2b',.55,lambda *a:(-.3,1,0))]
    b=lathe([(math.sin(t)*.026,-math.cos(t)*.026) for t in np.linspace(0,math.pi,14)],blk,0,0,0,18);b.location=gp(.575,.56,s*.098);L.append(b)
    for i in range(5):L.append(tube([gp(.68,.48+i*.006,s*.03),gp(.72,.5+i*.02-.03,s*.12),gp(.7,.49+i*.03-.05,s*.2)],.0022,blk,4))
n=blobs([(.735,.485,0,.018,.015,.02)],blk,.012,'nose',1);L.append(n)
# tail: a bushy curve
P=[Vector((-.38,.3,0)),Vector((-.6,.36,0)),Vector((-.72,.62,0)),Vector((-.62,.92,0)),Vector((-.72,1.12,0)),Vector((-.9,1.14,0))]
def cr(t):
    f=t*(len(P)-1);i=min(len(P)-2,int(f));u=f-i;p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)];return .5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3)
t=tube([gp(*cr(i/20)) for i in range(21)],.045,sk,10);paint(t,lambda *a:L2('#8f4a22'));fixn(t)
def tf(x,y,z):
    b=min(range(21),key=lambda i:(cr(i/20)-Vector((x,y,z))).length);d=cr(min(1,b/20+.05))-cr(max(0,b/20-.05));return tuple(d)
L+=[t,fur(t,7000,.21,.005,lambda x,y,z,a,b,c:mixh('#c87a3c','#8f4a22',noise.noise(Vector((x*9,y*9,z*9)))*.5+.5),.5,tf)]
bpy.context.view_layer.update();done(L,'squirrel')
if DR:
    plane(9,9,(0,0,0),(0,0,0),pbr('g',None,'#dfe5ee',.8),1);world('#8090b0',.6);area((2,-4,5),(0,0,.4),2,2,260,'#fff0dd');cycles(32,(1000,640));snap('/tmp/v/r1.png',(2.2,-3,1.2),(-.08,0,.52),62,0);print(sum(len(p.vertices)-2 for p in LO[0].data.polygons))
else:bakeset('squirrel',[],[],LO,None,32)
