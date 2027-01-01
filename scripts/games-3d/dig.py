"""Badlands Dig: an Albertosaurus lying on its side, the small finds, the rocks on top, hoodoos and camp"""
import sys;sys.path.insert(0,'/tmp/v')
from fur import *
DR='--draft' in sys.argv;wipe();random.seed(7);bx=bxt
def tinted(m):
    nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');i=b.inputs['Base Color'];src=i.links[0].from_socket;a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='_col';x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;nt.links.new(src,x.inputs[6]);nt.links.new(a.outputs[0],x.inputs[7]);nt.links.new(x.outputs[2],i);return m
bn=tinted(pbr('paintbone','rock_face_03','#ffffff',.62,0,.55));pl_=pbr('plaster','painted_concrete_02','#dcd7c9',.9);dw=pbr('dwood','rough_wood','#8a6746',.9);pk=pbr('plank','wood_planks_grey','#a8824f',.85);can=pbr('canvas','hessian_230','#cfc3a2',.95);stl=pbr('steel',None,'#8f979c',.35,1);rope=pbr('rope','hessian_230','#c9b48c',.95)
def L2(c):return c if not isinstance(c,str) else lin(c)[:3]
def mx(a,b,t):return tuple(Vector(L2(a)).lerp(Vector(L2(b)),max(0,min(1,t))))
def nz(x,y,z,s):return noise.noise(Vector((x*s,y*s,z*s)))*.5+.5
def sst(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def bc(x,y,z,*n):
    k=mx('#c9a873','#a07a4a',nz(x,y,z,.9)*1.1);k=mx(k,'#e3cda0',sst(.55,.8,nz(x+7,y,z,2.6))*.7);k=mx(k,'#5f4128',sst(.09,.0,abs(nz(x,y,z,1.7)-.5))*.55);return mx(k,'#7a5734',sst(-.55,-1.0,y)*.6)
def bone_(B,res,n,c=bc,sm=2):
    o=blobs(B,bn,res,'b',sm);dec(o,n)
    for v in o.data.vertices:w=o.matrix_world@v.co;v.co+=v.normal*(noise.noise(w*3.1)*.018+noise.noise(w*9)*.007)
    o.data.update();o.data.shade_smooth();return paint(o,lambda *a:L2(c(*a)))
def stroke(P,r,y=-.5,f=.8,st=.22):
    """balls along a path [(x,z),...]; r = [radius at each point]; f = how thick compared with wide"""
    O=[];P=[p if len(p)>2 else (p[0],p[1],y) for p in P];r=r if isinstance(r,(list,tuple)) else [r]*len(P)
    for (a,b,ra,rb) in zip(P,P[1:],r,r[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1]);n=max(1,int(d/(min(ra,rb)*st*2.4)))
        for i in range(n+1):t=i/n;q=ra+(rb-ra)*t;O.append((a[0]+(b[0]-a[0])*t,a[2]+(b[2]-a[2])*t,a[1]+(b[1]-a[1])*t,q,q*f,q))
    return O
def shaft(a,b,r,k=1,y=-.5,n=420):
    dx,dz=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dz);ux,uz=dx/L,dz/L;px,pz=-uz,ux;B=[];m=max(8,int(L/(r*.42)))
    for i in range(m+1):t=i/m;w=r*(.6+.5*abs(t*2-1)**3);B.append((a[0]+dx*t+px*r*.25*math.sin(t*3.14),y,a[1]+dz*t+pz*r*.25*math.sin(t*3.14),w,w*.9,w))
    if k:
        for e,(q,s) in enumerate(((a,1),(b,-1))):
            for o in(-1,1):B.append((q[0]+ux*s*r*.35+px*o*r*.62,y+.05*o,q[1]+uz*s*r*.35+pz*o*r*.62,r*.72,r*.72,r*.72))
    return bone_(B,max(.07,r*.26),n)
def rod(P,r,n=8,f=1):
    """a rib: a bent bone that is flat and gets thin. P = game points, r = function of 0..1"""
    import mathutils;C=[Vector(gp(*p)) for p in P];Q=[]
    for i in range(len(C)-1):
        a,b,c,d=C[max(0,i-1)],C[i],C[i+1],C[min(len(C)-1,i+2)]
        for t in np.linspace(0,1,5)[:-1]:Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    Q.append(C[-1]);o=tube(Q,r,bn,n);return paint(o,lambda *a:L2(bc(*a)))
def tooth(x,z,l,s,w=.17,y=-.42,lean=0):
    """s=1 points to +z"""
    V=[];F=[];n=10
    for j in range(7):
        t=j/6;r=w*(1-t)**.75+.006;cx=x-.3*l*t*t+lean*t
        for k in range(n):a=k/n*6.2832;V.append(gp(cx+math.cos(a)*r*1.15,y+math.sin(a)*r*.75,z+s*l*(t-.12)))
        if j:F+=[((j-1)*n+k,(j-1)*n+(k+1)%n,j*n+(k+1)%n,j*n+k) for k in range(n)]
    F.append(tuple(range((6)*n,7*n)));o=mesh('tooth',V,F,bn,True);fixn(o);return paint(o,lambda X,Y,Z,*a:mx('#4a2f1c','#8f6a42',abs(Z-z)/l*.9+nz(X,Y,Z,5)*.25))
L=[]
# ---- skull: real openings are left between the bones
SX,SZ=12.35,-7.0
def sk(P,r,**k):return stroke([(SX+p[0],SZ-p[1]+.06*(p[0]-3)) for p in P],r,**k)
B=sk([(.25,1.75),(1.4,2.35),(3.3,2.65),(5.0,2.5),(6.2,2.0),(6.85,1.35)],[.3,.34,.34,.3,.27,.26])+sk([(6.75,1.3),(7.02,.85),(6.85,.45)],[.3,.36,.34])+sk([(6.6,.72),(5.7,.72),(4.9,.5),(3.9,.38),(3.2,.4)],[.5,.56,.5,.42,.38])+sk([(5.75,1.0),(5.5,1.5),(5.1,2.2)],[.5,.44,.36])+sk([(4.9,.9),(5.3,1.15)],[.4,.4],f=.6)+sk([(3.45,2.5),(3.35,1.5),(3.2,.6)],[.36,.31,.36])
B+=sk([(3.3,.45),(2.4,.3),(1.4,.1),(.65,-.15)],[.38,.36,.31,.3])+sk([(1.85,2.3),(1.8,1.5),(2.1,.5)],[.4,.33,.34])+sk([(.3,1.8),(.38,.8),(.5,-.25)],[.34,.25,.34])+sk([(.45,1.15),(1.0,1.25)],[.24,.14])+[(SX+3.35,-.3,SZ-2.92,.3,.3,.2),(SX+2.0,-.3,SZ-2.55,.28,.3,.2),(SX+.5,-.45,SZ+.28,.34,.34,.26)]
L.append(bone_(B,.09,6500,lambda x,y,z,*a:bc(x,y,z)))
L.append(paint(grid(8,8,lambda u,v:gp(SX+.3+u*6.4,-.86,SZ-2.4+v*2.3),bn),lambda *a:lin('#4a3220')[:3]))
for i in range(13):L.append(tooth(SX+2.95+i*.315,SZ-.1+.02*i+.06*(i*.315),[.45,.6,.75,.9,.8,.98,.85,1.0,.82,.9,.7,.62,.5][i],1,.15))
JX,JZ=12.6,-4.45
B=stroke([(JX+p[0],JZ-p[1]) for p in((6.35,.1),(5.2,-.12),(3.8,-.22),(2.7,-.25))],[.3,.34,.4,.44])+stroke([(JX+p[0],JZ-p[1]) for p in((2.9,.1),(1.9,.28),(.9,.25),(.2,.02))],[.26,.27,.25,.3])+stroke([(JX+p[0],JZ-p[1]) for p in((2.9,-.5),(1.9,-.72),(1.0,-.6),(.3,-.25))],[.25,.22,.22,.28])
L.append(bone_(B,.085,3000))
for i in range(11):L.append(tooth(JX+2.6+i*.345,JZ-.06-.02*i,[.4,.5,.62,.55,.68,.58,.66,.52,.56,.45,.36][i],-1,.13))
# ---- back bone
PT=[(12.4,-8.4),(10.6,-7.9),(8.4,-6.5),(5.6,-6.2),(2,-7.1),(-2.4,-7.1),(-6.6,-6.7),(-11,-7.4),(-15.4,-9.2),(-18.8,-11.2)]
def crv(t):
    t=min(.99999,max(0,t))*(len(PT)-1);i=int(t);t-=i;g=lambda k:Vector(PT[max(0,min(len(PT)-1,k))]);a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
S_=[crv(i/400) for i in range(401)];cl=[0]
for a,b in zip(S_,S_[1:]):cl.append(cl[-1]+(b-a).length)
def at(u):i=int(np.searchsorted(cl,u*cl[-1]));i=max(1,min(400,i));return S_[i],(S_[i]-S_[i-1]).normalized()
n=44
def vert(s,sp,ch,tr):
    """one back bone piece: x along the back, +z up the spine"""
    B=[(x,0,0,.14*s,(.36+.1*abs(x/.24)**2)*s,(.36+.1*abs(x/.24)**2)*s) for x in np.linspace(-.25*s,.25*s,7)]+[(.0,.05,-.42*s,.2*s,.24*s,.22*s)]
    m=max(4,int(sp/(.13*s)));B+=[(-.05*s-.12*s*t,.05,-(.5*s+sp*t),(.15+.07*t)*s,.1*s,.13*s) for t in np.linspace(0,1,m)]
    B+=[(q*.28*s,.12,-.52*s,.15*s,.12*s,.1*s) for q in(-1,1)]
    if tr:B+=[(-.05,.1+.16*s*k,-.35*s-.1*s*k,.13*s,.1*s,.1*s) for k in(1,2)]
    if ch:B+=[(-.1*s-.1*s*t,-.02,.42*s+ch*t,.1*s,.08*s,.11*s) for t in np.linspace(0,1,5)]
    o=blobs(B,bn,.075*s,'v',1);dec(o,330);return o
for i in range(n+1):
    t=i/n;p,d=at(t);s=.78 if t<.2 else 1 if t<.55 else max(.27,1-(t-.55)*1.62);o=vert(s*1.02,(.62 if t<.16 else 1.15 if t<.6 else max(.1,1.0-(t-.6)*2.6))*s,0 if t<.58 or t>.95 else .75*s,1)
    a=math.atan2(d.y,d.x);R=Matrix.Rotation(math.pi-a if 0 else -(a+math.pi),4,'Z');o.data.transform(Matrix.Translation(Vector(gp(p.x,-.5+.03*math.sin(i*2.1),p.y)))@R);L.append(paint(o,lambda *a:L2(bc(*a))))
# ---- ribs, belly ribs
for i in range(12):
    x=7.1-i*.84;k=math.sin((i+1.7)/13.4*math.pi);l=8.3*k;L.append(rod([(x-.1,-.35,-6.55),(x+.55,-.2,-5.5),(x+.6,.06,-6+l*.55),(x-.35,-.1,-6+l*.86),(x-1.4,-.55,-6+l)],lambda t:.2*(1-.5*t)*(1.35-.35*min(1,t*7)),8));L.append(bone_([(x-.1,-.38,-6.5,.27,.24,.27),(x+.3,-.35,-5.95,.2,.2,.24)],.09,160))
for i in range(8):q=1.9+math.sin(i/7*3)*.55;L.append(rod([(5.5-i*.95,-.62,q),(5.0-i*.95,-.5,q+.5),(4.2-i*.95,-.6,q+.3),(3.7-i*.95,-.7,q-.1)],lambda t:.11*(1-.4*abs(t*2-1)),6))
# ---- shoulder blade, hips
def fan(P,r,f,res,n):return bone_(stroke(P,r,-.45,f),res,n)
L.append(fan([(6.0,-5.6),(5.5,-4.2),(5.35,-3.2),(5.7,-2.3),(6.4,-1.7)],[.42,.26,.25,.34,.5],.5,.09,900))
L.append(bone_([( -3.7+x,-.5,-5.9-.42*math.cos(x/2.3*1.3)+.1*abs(x),.55,.2,.62+.28*math.cos(x/2.3*1.45)) for x in np.linspace(-2.1,2.0,12)]+stroke([(-3.1,-5.2),(-2.7,-3.9),(-2.2,-2.5)],[.42,.26,.3],-.5,.7)+stroke([(-2.9,-2.05),(-2.2,-2.2),(-1.2,-2.4)],[.26,.34,.28],-.5,.7)+stroke([(-4.3,-5.2),(-5.0,-3.9),(-5.5,-2.6)],[.4,.22,.2],-.5,.7),.1,2600))
# ---- legs
L+=[shaft((-3.2,-4.8),(.2,1.6),.66,1,-.35,1000),shaft((.2,2.0),(-3.2,7.3),.54,1,-.45,850),rod([(.75,-.6,2.3),(-.85,-.55,4.8),(-2.6,-.65,7.2)],lambda t:.24-.13*t,8),shaft((-4.4,-4.6),(-7,2.2),.62,1,-.6,900),shaft((-7.1,2.6),(-10.6,6.9),.5,1,-.6,800),bone_([(-3.3,-.5,7.55,.5,.3,.34),(-2.8,-.5,7.75,.3,.28,.26)],.1,260),bone_([(-10.7,-.6,7.2,.48,.3,.34),(-10.2,-.6,7.45,.3,.28,.26)],.1,260)]
def claw(x,z,l,w,a,y=-.55):
    """a curved claw starting at x,z and pointing along angle a"""
    c,s=math.cos(a),math.sin(a);P=[(x+c*l*t-s*l*.28*math.sin(t*2.4),y+.1*math.sin(t*3),z+s*l*t+c*l*.28*math.sin(t*2.4)) for t in np.linspace(0,1,8)];o=tube([gp(*p) for p in P],lambda t:w*(1-t)**.7+.01,bn,9);return paint(o,lambda X,Y,Z,*q:mx('#3f291a','#8a663e',nz(X,Y,Z,3)))
def foot(x,z,d):
    for i,o in enumerate((-.42,0,.42)):
        L.append(shaft((x+o*.8,z+.25),(x+d*1.1+o*1.05,z+2.7),.25,1,-.55,220));tx,tz=x+d*1.1+o*1.05,z+2.95;q=((1.9,-.5),(2.5,.2),(2,.95))[i]
        for j in range(3):L.append(shaft((tx+d*q[0]*j/3,tz+q[1]*j/3),(tx+d*q[0]*(j+.84)/3,tz+q[1]*(j+.84)/3),.23-.03*j,1,-.6,170))
        L.append(claw(tx+d*q[0]*1.0,tz+q[1],.8,.17,math.atan2(q[1]*.6,d*q[0])))
foot(-3.3,7.6,1);foot(-10.8,7.3,1)
L+=[shaft((7,-1.55),(8.7,-.35),.26,1,-.5,300),shaft((8.8,-.35),(9.9,-1.25),.17,1,-.5,220)]
for q in((1.15,.05),(.95,.6)):L+=[shaft((10,-1.3),(10+q[0]*.5,-1.3+q[1]*.5),.12,1,-.55,120),shaft((10+q[0]*.55,-1.3+q[1]*.55),(10+q[0],-1.3+q[1]),.1,1,-.55,110),claw(10+q[0]*1.02,-1.3+q[1]*1.05,.5,.1,math.atan2(q[1],q[0]))]
# ---- small finds
o=vert(1.9,1.9,0,1);o.data.transform(Matrix.Translation(Vector(gp(-16,-.35,-2.6)))@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(.25,4,'X'));L.append(paint(o,lambda *a:L2(bc(*a))))
V=[];F=[];m=18
for j in range(20):
    t=j/19;r=.78*(1-t)**.62*(1-.12*(1-t)**6)+.01;cx,cz=-17.2+2.9*t+.1*math.sin(t*3),3.7-.9*t-.9*math.sin(t*1.7)+.2
    for k in range(m):a=k/m*6.2832;e=1+.02*(k%(m//2)==0)*(j%2);V.append(gp(cx-.35*math.cos(a)*r*e,-.45+math.sin(a)*r*.66*e,cz+math.cos(a)*r*e))
    if j:F+=[((j-1)*m+k,(j-1)*m+(k+1)%m,j*m+(k+1)%m,j*m+k) for k in range(m)]
F+=[tuple(range(m))];o=mesh('bigtooth',V,F,bn,True);fixn(o);L.append(paint(o,lambda x,y,z,*a:mx(mx('#b08a58','#5b3a22',sst(-17.2,-15.3,x)*.85),'#33200f',sst(.12,.0,abs(nz(x*2,y,z*.5,2.2)-.5))*.5)))
L+=[claw(6.9,3.9,2.9,.46,-.25,-.5),bone_([(6.9,-.5,3.9,.55,.45,.6),(6.6,-.5,4.2,.4,.36,.4)],.11,260),claw(6.6,9.9,3.6,.6,-.25,-.45),bone_([(6.5,-.45,9.9,.7,.6,.78),(6.2,-.45,10.4,.5,.44,.5)],.13,320)]
# turtle: shell plates with grooves between
import mathutils
pts_=[(i*.95+(j%2)*.47-2.1,j*.82-1.7) for i in range(6) for j in range(5)];NV=46
def tur(u,v):
    a=u*6.2832;r=v;x,z=math.cos(a)*r*2.5,math.sin(a)*r*2.0;h=1.25*math.sqrt(max(0,1-r**2.6));ds=sorted(math.hypot(x-p[0],z-p[1]) for p in pts_);g=sst(.0,.13,ds[1]-ds[0]);rim=.14*sst(.75,.95,r);ra=abs(((a/6.2832*22)%1)-.5)*2;h+=-.09*(1-g)*(r<.8)+rim*(.6+.4*sst(0,.25,1-ra));return gp(-16+x,-1+h,9.4+z)
o=grid(96,NV,tur,bn);fixn(o)
def tc(x,y,z,*a):
    X,Z=x+16,z-9.4;r=math.hypot(X/2.5,Z/2);ds=sorted((math.hypot(X-p[0],Z-p[1]),i) for i,p in enumerate(pts_));return mx(mx('#8a6d42','#b3945c',nz(x,y,z,1.6)),'#33230f',(1-sst(.0,.16,ds[1][0]-ds[0][0]))*.8*(r<.82)+.2*math.sin(ds[0][0]*26)**2)
L.append(paint(o,tc))
B=stroke([(13.9+p[0]*.62,3.4-p[1]*.62) for p in((6.3,.1),(5,-.12),(3.6,-.22),(2.6,-.25))],[.2,.22,.26,.29])+stroke([(13.9+p[0]*.62,3.4-p[1]*.62) for p in((2.8,.1),(1.8,.28),(.8,.22),(.1,.0))],[.17,.18,.17,.2])+stroke([(13.9+p[0]*.62,3.4-p[1]*.62) for p in((2.8,-.5),(1.8,-.72),(.9,-.55),(.2,-.25))],[.17,.15,.15,.19]);L.append(bone_(B,.065,1500))
for i in range(9):L.append(tooth(15.5+i*.235,3.28-.015*i,.36-.01*abs(i-4),-1,.09))
# plaster jacket with a bone inside
o=blobs([(15.2,-.75,9.5,1.5,.75,1.25),(16.7,-.7,9.3,1.5,.85,1.35),(14.2,-.85,9.8,.8,.55,.8),(17.8,-.85,9.2,.7,.5,.9)],pl_,.16,'jk',2,.5);snowy(o,.05,2.2);dec(o,2200);L.append(o)
for i in range(9):
    a=i*.7;c=bx(2.6,.05,.5,15.9+random.uniform(-.9,.9),0,9.4+random.uniform(-.7,.7),pl_,.02,1,3,(0,0,a));sel(c);q=c.modifiers.new('s','SUBSURF');q.subdivision_type='SIMPLE';q.levels=2;bpy.ops.object.modifier_apply(modifier='s');q=c.modifiers.new('w','SHRINKWRAP');q.target=o;q.wrap_method='PROJECT';q.use_project_z=True;q.use_negative_direction=True;q.use_positive_direction=True;q.offset=.03;bpy.ops.object.modifier_apply(modifier='w');dec(c,180);L.append(c)
L+=[bx(4.6,.16,.34,16,.14,8.95,pk,.03,1.2,2,(0,.06,.03)),bx(4.6,.16,.34,15.9,.08,10.0,pk,.03,1.2,2,(0,.04,-.05))]+[tube([gp(x,-.95,8.0),gp(x,-.2,8.15),gp(x+.03,.22,8.9),gp(x,.2,10),gp(x,-.3,10.7),gp(x,-.95,10.85)],.06,rope,7) for x in(14.7,16,17.3)]
[boxuv(o,2.6) for o in L if o.data.materials[0]==bn];done(L,'bones')
# ---- rock blocks. 7.84 by 6.14, tops at h - 1
TW,TD=7.84,6.14
side=pbr('rside','cliff_side','#b07a50',.95,0,1.5);toprk=pbr('rtop','rock_face_03','#b98a63',.95,0,1.4);HH=[3.9,3.1,2.4,1.7]
def block(h,sd):
    N0=Vector((sd*7.3,sd*3.1,0));nx,nz_,ny=22,18,max(5,int(h/.2));V=[];F=[];I=[];hx,hz=TW/2,TD/2;PR=2*(nx+nz_)
    def per(k):
        k%=PR
        if k<nx:return -hx+TW*k/nx,hz
        k-=nx
        if k<nz_:return hx,hz-TD*k/nz_
        k-=nz_
        if k<nx:return hx-TW*k/nx,-hz
        k-=nx;return -hx,-hz+TD*k/nz_
    def disp(x,z,y):
        lay=math.floor(y/.55+.35*noise.noise(Vector((x*.3,z*.3,sd))));o=(.5+.5*noise.noise(Vector((lay*3.7,sd*2,0))))*.3+.14*noise.noise(Vector((x,z,y*2))*1.1+N0)+.09*abs(noise.noise(Vector((x,z,y))*2.7+N0));f=(y/.55)%1;return o+.07*sst(.16,.0,min(f,1-f))+.05
    for j in range(ny+1):
        y=h*j/ny
        for k in range(PR):
            x,z=per(k);c=min(1,min(hx-abs(x),hz-abs(z)) if 0 else 1);d=disp(x,z,y)*(1 if y<h-.05 else .9)+.09*sst(h-.3,h,y);r=math.hypot(x/hx,z/hz);co=max(0,abs(x)/hx+abs(z)/hz-1.72)*1.6;k2=1-(d+co)/math.hypot(x,z);V.append(gp(x*k2,-1+y+(.06*noise.noise(Vector((x,z,0))*1.3+N0) if j==ny else 0),z*k2))
        if j:F+=[((j-1)*PR+k,(j-1)*PR+(k+1)%PR,j*PR+(k+1)%PR,j*PR+k) for k in range(PR)];I+=[0]*PR
    b=(ny)*PR;rings=6
    for q in range(1,rings):
        s=1-q/rings
        for k in range(PR):
            p=V[b+k];x,z=p[0]*s,-p[1]*s;cr=noise.noise(Vector((x*.55,z*.55,sd*4)));V.append(gp(x,-1+h+.07*noise.noise(Vector((x,z,0))*.9+N0)-.13*sst(.055,.0,abs(cr))*sst(0,.15,1-s+.1)+.05*noise.noise(Vector((x,z,0))*3.2),z))
        o=b+(q-1)*PR;F+=[(o+k,o+(k+1)%PR,o+PR+(k+1)%PR,o+PR+k) for k in range(PR)];I+=[1]*PR
    o=b+(rings-1)*PR;F.append(tuple(o+k for k in range(PR)));I.append(1)
    m=mesh('blk',V,F,side,True);m.data.materials.append(toprk);fixn(m)
    for p,i in zip(m.data.polygons,I):p.material_index=i
    autosmooth(m,38);boxuv(m,4);return m
for r in range(4):
    for v in(0,1):done([block(HH[r],r*2+v+1)],'k%d%d'%(r,v))
for i in range(3):
    c=ball(.55,0,0,0,(side,toprk,side)[i],1,.75,.85,9)
    for p in c.data.vertices:p.co+=p.co.normalized()*noise.noise(p.co*2.3+Vector((i*5,0,0)))*.42
    autosmooth(c,25);boxuv(c,1.6);done([c],'chip%d'%i)
# ---- hoodoos: soft stone under a hard cap
s1=tinted(pbr('painthoo','rock_face_03','#ffffff',.95,0,1.6));s2=pbr('hs2','rock_face_03','#cdb189',.95,0,1.3);s3=pbr('hs3','rock_face_03','#8f5f45',.95,0,1.3);cap=pbr('hcap','rock_face_03','#6b5244',.95,0,1.6)
for i in range(3):
    h=(8.2,6.6,9.4)[i];n=44;m=52;V=[];F=[];I=[];lx,lz=random.uniform(-.5,.5),random.uniform(-.4,.4)
    for j in range(m+1):
        t=j/m;y=h*t;R=(2.5*(1-t)**1.7+1.05+.16*math.sin(y*2.1+i)+.13*math.sin(y*5.3))*(1 if i!=1 else .9)-.12*sst(.8,1,t)
        for k in range(n):a=k/n*6.2832;q=R*(1+.16*noise.noise(Vector((math.cos(a)*1.3,math.sin(a)*1.3,y*.32+i*9)))+.1*noise.noise(Vector((math.cos(a)*3.6,math.sin(a)*3.6,y*1.2+i*9)))-.1*abs(noise.noise(Vector((math.cos(a)*4.5,math.sin(a)*4.5,y*.2+i*3)))));V.append(gp(math.cos(a)*q+lx*t*t,y-.6,math.sin(a)*q+lz*t*t))
        if j:
            F+=[((j-1)*n+k,(j-1)*n+(k+1)%n,j*n+(k+1)%n,j*n+k) for k in range(n)]
            for k in range(n):yy=y+.25*noise.noise(Vector((math.cos(k/n*6.28),math.sin(k/n*6.28),y)))*1.6;I.append([0,1,0,2,1,2][int(yy/1.15)%6])
    o=mesh('hoo',V,F,s1,True);fixn(o)
    BD=['#b98a5e','#d9c6a2','#9a6852','#cdb088','#a9775a','#c4a27c','#866052','#d6c4a4']
    def hc(x,y,z,*a,i=i):
        q=(y+.5*noise.noise(Vector((x*.45,z*.45,y*.3)))+.12*noise.noise(Vector((x*2,z*2,y*2))))/1.05+i*2+20;k=int(q);f=q-k;c=mx(BD[k%8],BD[(k+1)%8],sst(.84,1,f));return mx(c,'#70483a',.45*sst(.07,0,abs(f-.5))*(k%2))
    paint(o,hc)
    boxuv(o,4.2);c=ball(1.75,lx+.15,h-.25,lz,cap,1.05,.5,.95,26);M=c.matrix_world
    for p in c.data.vertices:p.co+=p.co.normalized()*(noise.noise(p.co*1.1+Vector((i*4,0,0)))*.55+noise.noise(p.co*3)*.14)
    boxuv(c,3);c.data.shade_smooth();done([o,c],'hoo%d'%i)
# ---- camp
L=[];W=4.3;D=3.6
def tn(u,v):
    z=(v-.5)*2*D;e=abs(v-.5)*2;y=5.3-2.9*e;s=.16*math.sin(u*math.pi)*math.sin(min(1,e*1.1)*math.pi);return gp((u-.5)*2*W,y-s-.05*abs(math.sin(u*12.56))*e,z)
def wl(s):
    def f(u,v):return gp((u-.5)*2*W,2.4-v*2.45,s*(D+.08*math.sin(u*25)*v+.12*v))
    return f
def gb(s,op):
    def f(u,v):
        z=(u-.5)*2*D;t=5.3-2.9*abs(u-.5)*2;y=t*(1-v)+(-.05)*v;k=0
        return gp(s*W+(.07*math.sin(z*6)*v),y,z if not op or abs(z)>1.5 else math.copysign(1.5-.0*v,z) if v>.25 else z)
    return f
for g_ in(grid(20,20,tn,can),grid(40,6,wl(1),can),grid(40,6,wl(-1),can),grid(36,10,gb(-1,0),can)):L.append(g_)
for s in(-1,1):L.append(grid(12,10,lambda u,v,s=s:gp(W+.1*math.sin(u*14)*(.3+v)+.25*(1-u)*v,(5.3-2.9*((.12+.88*u)))*(1-v)-.05*v,s*(.45+.15*v+(D-.45-.15*v)*u)),can))
for g_ in L:
    q=g_.modifiers.new('t','SOLIDIFY');q.thickness=.05;sel(g_);bpy.ops.object.modifier_apply(modifier='t');boxuv(g_,1.6)
L+=[cyl(.09,9.6,0,5.38,0,dw,'x',10),cyl(.09,5.4,W+.25,2.65,0,dw,'y',10),cyl(.09,5.4,-W-.25,2.65,0,dw,'y',10)]+[tube([gp(x*W,2.45,s*D),gp(x*(W+.3),0,s*(D+2.2))],.025,rope,5) for x in(-.95,-.3,.35,.95) for s in(-1,1)]+[cyl(.05,.7,x*(W+.3),.15,s*(D+2.25),dw,'y',6) for x in(-.95,-.3,.35,.95) for s in(-1,1)]
L+=[bx(3,.18,1.6,-1.5,1.1,0,pbr('cot','hessian_230','#7c8a5a',.95),.06,1)]+[bx(3.1,.1,.1,-1.5,1.0,s*.8,dw,.02) for s in(-1,1)];done(L,'tent')
def crate(w,h,d,x,y,z,r=0):
    L=[bx(w-.1,h-.1,d-.1,0,h/2,0,pbr('dkin',None,'#3a2a1c',1),.01)];k=max(2,int(h/.42))
    for i in range(k):L+=[bx(w,h/k-.05,.08,0,(i+.5)*h/k,s*d/2,pk,.015,1) for s in(-1,1)]+[bx(.08,h/k-.05,d,s*w/2,(i+.5)*h/k,0,pk,.015,1) for s in(-1,1)]
    L+=[bx(.16,h,.06,a*(w/2-.12),h/2,b*(d/2+.05),pk,.015,1) for a in(-1,1) for b in(-1,1)]+[bx(w/5-.04,.08,d+.1,-w/2+(i+.5)*w/5,h+.03,0,pk,.015,1) for i in range(5)];o=join(L,'cr');o.data.transform(o.matrix_world);o.matrix_world=Matrix.Identity(4);o.data.transform(Matrix.Translation(Vector(gp(x,y,z)))@Matrix.Rotation(r,4,'Z'));return o
L=[crate(3,2,2.2,0,0,0,.1),crate(2.2,1.6,2,.4,2.1,.1,-.2),crate(2.6,1.6,2,1,0,4,.35)];j_=blobs([(1.0,1.95,4,.9,.35,.6)],pl_,.1,'j',2,.8);snowy(j_,.04,3);L+=[j_]+[tube([gp(1+x,1.65,3.4),gp(1+x,2.35,4),gp(1+x,1.65,4.6)],.04,rope,6) for x in(-.4,.35)];done(L,'crates')
def turn(o,x,y,z,rx,ry,rz):o.data.transform(o.matrix_world);o.matrix_world=Matrix.Identity(4);o.data.transform(Matrix.Translation(Vector(gp(x,y,z)))@Euler((rx,ry,rz)).to_matrix().to_4x4());return o
def shovel():
    b=grid(12,14,lambda u,v:gp((u-.5)*1.15*(1 if v<.55 else math.sqrt(max(.02,1-((v-.55)/.46)**2))),.2+1.5*(1-v)-.3,.16*(1-(2*u-1)**2)*(1-v*.5)),stl);q=b.modifiers.new('t','SOLIDIFY');q.thickness=.04;sel(b);bpy.ops.object.modifier_apply(modifier='t')
    return join([b,cyl(.09,4.0,0,3.2,.1,dw,'y',12),tube([gp(-.32,5.35,.1),gp(0,5.1,.1),gp(.32,5.35,.1)],.07,dw,8),tube([gp(-.34,5.38,.1),gp(.34,5.38,.1)],.08,dw,8)],'sh')
def pick():return join([tube([gp(-1.25,3.5,0),gp(-.6,3.95,0),gp(0,4.05,0),gp(.6,3.95,0),gp(1.25,3.45,0)],lambda t:.05+.13*math.sin(t*math.pi),stl,8),cyl(.09,4.1,0,2.1,0,dw,'y',12)],'pi')
done([turn(shovel(),0,0,0,.25,.1,0),turn(pick(),1.7,0,.2,.3,-.12,.3)],'tools')
bk=lathe([(0,.04),(.5,.04),(.62,1.05),(.66,1.08),(.63,1.1),(.58,1.03),(.47,.1),(0,.1)],pbr('bucket',None,'#6f8f9c',.4,.7),0,0,0,28);L=[bk,tube([gp(math.cos(a)*.64,1.02+.62*math.sin(a),.12) for a in np.linspace(0,3.14,12)],.025,stl,6)]
L+=[bx(1.7,.14,.22,1.4,.12,.5,dw,.04,1,2,(0,0,.4)),bx(.5,.3,.3,2.35,.14,.9,pbr('bris',None,'#d8c69a',1),.06,1,2,(0,0,.4)),cyl(.06,.9,1.6,.1,-.5,dw,'x',8),bx(.5,.07,.26,2.25,.1,-.5,stl,.02)];done(L,'bucket')
L=[bx(4,.14,2,0,2.3,0,pk,.03,.8)]+[bx(.13,2.3,.13,a*1.8,1.15,b*.85,dw,.02) for a in(-1,1) for b in(-1,1)]+[bx(3.6,.1,.1,0,.7,s*.85,dw,.02) for s in(-1,1)]
L+=[bx(1.3,.03,.9,-1.1,2.39,.2,pbr('map',None,'#efe6cd',.9),.005,1,2,(0,0,.15)),claw(.2,.3,.8,.14,.3,2.5),shaft((.4,-.5),(1.7,-.35),.16,1,2.5,260),tooth(1.3,.3,.7,1,.16,2.48)];lg=lathe([(0,0),(.3,0),(.3,.1),(.2,.16),(.2,.2)],stl,0,0,0,20);lg.location=gp(-1.5,2.37,-.5);gl_=lathe([(.19,0),(.24,.2),(.19,.42)],em('lglow','#ffd58a',3),0,0,0,20);gl_.location=gp(-1.5,2.57,-.5);tp=lathe([(.22,0),(.26,.03),(.1,.22),(0,.24)],stl,0,0,0,20);tp.location=gp(-1.5,2.98,-.5);L+=[lg,gl_,tp,tube([gp(-1.72,3.0,-.5),gp(-1.5,3.55,-.5),gp(-1.28,3.0,-.5)],.02,stl,5)];done(L,'table')
done([cyl(.09,1.9,0,.7,0,dw,'y',8),lathe([(.1,-.05),(.13,0),(.1,.05)],rope,0,0,0,10)],'stake')
world('#9fc0d8',.9)
for o in LO:o.hide_render=True
print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO})
if DR:
    def sh(n,x,y,z,r=0):
        o=next(o for o in LO if o.name==n);o=o.copy();bpy.context.scene.collection.objects.link(o);o.hide_render=False;o.location=gp(x,y,z);o.rotation_euler=(0,0,r);return o
    plane(190,190,(0,0,-1),(0,0,0),pbr('fl',None,'#a8845a',.9),5);area((-20,-15,34),(0,0,0),12,12,22000,'#ffe9c8')
    if 'v=b' in sys.argv or 'v=s' in sys.argv:
        sh('bones',0,0,0);cycles(20,(1700,1060));snap('/tmp/v/r3.png',gp(13,15,1),gp(15,-1,-5.2),42,0) if 'v=s' in sys.argv else snap('/tmp/v/r1.png',gp(0,37,13),gp(0,0,.3),62,0)
    else:
        sh('k00',-16,0,0);sh('k31',-7.5,0,1);sh('hoo0',-16,0,-14);sh('hoo1',-9,0,-15);sh('hoo2',-2,0,-15);sh('tent',8,-1,-9,-.5);sh('crates',18,-1,-6);sh('tools',2,-1,-1);sh('bucket',5,-1,2);sh('table',11,-1,0);sh('stake',0,-1,3);[sh('chip%d'%i,-1+i*1.5,-.6,6) for i in range(3)]
        cycles(18,(1700,900));snap('/tmp/v/r2.png',gp(0,13,30),gp(0,1.5,-3),38,0)
else:
    import kit;b0=kit.bakevc
    def nb(o,n=64):
        b0(o,n)
        if o.name.startswith('hoo'):
            for d in o.data.color_attributes['Light'].data:d.color=[.42+.58*min(1,c) for c in d.color[:3]]+[1]
    kit.bakevc=nb;bakeset('dig',[],[],LO,None,20)
