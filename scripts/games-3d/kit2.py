"""small helpers shared by the outdoor games. Game y = Blender z, game z = -y"""
import sys
from kit import *
import mathutils
from mathutils import noise
def gp(x,y,z):return(x,-z,y)
def fb(v,s):return noise.noise(v*s)*.6+noise.noise(v*s*2.3)*.28+noise.noise(v*s*5.1)*.12
def em(n,col,e,a=1):m=pbr(n,None,col,.12);p=m.node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=(*lin(col),1);p.inputs['Emission Strength'].default_value=e;return m
def bx(w,h,d,x,y,z,m,b=.03,seg=3,r=None):o=box(w,d,h,x,-z,y,m,min(b,w/2.2,h/2.2,d/2.2),1,seg,r=r or(0,0,0));return o
def cyl(r,L,x,y,z,m,ax='y',n=32,b=.012,r2=None):
    r2=r2 or r;b=min(b,L/2.2,r/2);o=lathe([(0,-L/2),(r-b,-L/2),(r,-L/2+b),(r2,L/2-b),(r2-b,L/2),(0,L/2)],m,0,0,0,n);o.rotation_euler={'z':(math.pi/2,0,0),'x':(0,math.pi/2,0),'y':(0,0,0)}[ax];o.location=gp(x,y,z);bpy.context.view_layer.update();return o
def bolts(P_,r=.022):
    m=pbr('steel',None,'#9aa3ad',.3,1);return [cyl(r,.02,x,y,z,m,ax,10,.005) for x,y,z,ax in P_]
LO=[]
def done(L,name):o=join(L,name);LO.append(o);return o
def put(L,x=0,y=0,z=0,ry=0,s=1):
    """move a list of parts together"""
    M=mathutils.Matrix.Translation(gp(x,y,z))@mathutils.Matrix.Rotation(ry,4,'Z')@mathutils.Matrix.Scale(s,4)
    for o in L:o.matrix_world=M@o.matrix_world
    bpy.context.view_layer.update();return L
def grid(nu,nv,f,m,smooth=True):
    V=[f(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];F=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)];return mesh('grid',V,F,m,smooth)
def dec(o,n):
    t=sum(len(p.vertices)-2 for p in o.data.polygons)
    if t>n:
        import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5);b.to_mesh(o.data);b.free();sel(o);d=o.modifiers.new('d','DECIMATE');d.ratio=n/t;bpy.ops.object.modifier_apply(modifier='d')
    return o
def blobs(B,m,res=.06,name='blob',smooth=2,uv=.5):
    """a soft body from balls [(x,y,z,r) or (x,y,z,rx,ry,rz)] in game coordinates, melted together"""
    d=bpy.data.metaballs.new('mb');d.resolution=res;d.threshold=.35;ob=link(bpy.data.objects.new('mb',d))
    for b in B:
        e=d.elements.new();e.co=gp(*b[:3])
        if len(b)==4:e.radius=b[3]*1.28
        else:
            r=max(b[3:6]);e.type='ELLIPSOID';e.radius=r*1.28;e.size_x,e.size_y,e.size_z=b[3]/r,b[5]/r,b[4]/r
            if len(b)>6:e.rotation=b[6]
    bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(ob);o=link(bpy.data.objects.new(name,me));me.materials.clear();me.materials.append(m)
    if smooth:sel(o);q=o.modifiers.new('s','SMOOTH');q.iterations=smooth;bpy.ops.object.modifier_apply(modifier='s')
    me.shade_smooth();boxuv(o,uv);return o
def paint(o,f):
    """colour each point: f(x,y,z,nx,ny,nz) -> hex or (r,g,b) linear; stored in a picture-free way as vertex colour 'col'"""
    a=o.data.color_attributes.get('_col') or o.data.color_attributes.new('_col','FLOAT_COLOR','POINT')
    for i,v in enumerate(o.data.vertices):
        w=o.matrix_world@v.co;n=v.normal;c=f(w.x,w.z,-w.y,n.x,n.z,-n.y);c=lin(c) if isinstance(c,str) else c;a.data[i].color=(*c[:3],1)
    return o
def snowy(o,amp=.03,s=2.2):
    M=o.matrix_world
    for v in o.data.vertices:w=M@v.co;v.co+=v.normal*fb(w,s)*amp*2
    o.data.update();o.data.shade_smooth();return o

def bxt(w,h,d,x,y,z,m,b=.03,uv=1,n=3,r=None):
    if isinstance(n,tuple):n,r=3,n
    o=box(w,d,h,0,0,0,m,min(b,w/2.2,h/2.2,d/2.2),uv,1 if b<=.012 else 2 if n<3 else 3,r=(0,0,0))
    if m.name=='snow':
        sel(o);q=o.modifiers.new('s','SUBSURF');q.subdivision_type='SIMPLE';q.levels=2;bpy.ops.object.modifier_apply(modifier='s')
    if r:o.rotation_euler=r
    o.location=gp(x,y,z);bpy.context.view_layer.update();return o

def se(c,s,p):return (abs(c)**(2/p))*(1 if c>=0 else -1),(abs(s)**(2/p))*(1 if s>=0 else -1)
def loft(S,mat,n=36,name='loft',cap=True,pick=None,mats=None):
    """S: (x, centre y, half width, half height, squareness)"""
    V=[];F=[];I=[]
    for x,yc,w,h,p in S:
        for k in range(n):
            a=k/n*2*math.pi;c,s=se(math.cos(a),math.sin(a),p);V.append(gp(x,yc+s*h,c*w))
    for j in range(len(S)-1):
        for k in range(n):
            f=(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k);F.append(f);q=[V[i] for i in f];I.append(pick(sum(a[0] for a in q)/4,sum(a[2] for a in q)/4,-sum(a[1] for a in q)/4,math.sin((k+.5)/n*2*math.pi)) if pick else 0)
    if cap:F+=[tuple(range(n))[::-1],tuple((len(S)-1)*n+k for k in range(n))];I+=[0,0]
    o=mesh(name,V,F,mat,True);[o.data.materials.append(m) for m in (mats or [])]
    for p,i in zip(o.data.polygons,I):p.material_index=i
    fixn(o);autosmooth(o,38);boxuv(o,1);return o
def interp(S,step):
    O=[];xs=[s[0] for s in S];x=xs[0];
    while x>xs[-1]-1e-6:
        i=max(j for j in range(len(S)) if xs[j]>=x-1e-9);i=min(i,len(S)-2);t=(xs[i]-x)/(xs[i]-xs[i+1]);t2=t;O.append(tuple([x]+[S[i][k]*(1-t2)+S[i+1][k]*t2 for k in range(1,5)]));x-=step
    return O
def smooth(O,n=1):
    for _ in range(n):O=[O[0]]+[(O[i][0],)+tuple(.25*O[i-1][k]+.5*O[i][k]+.25*O[i+1][k] for k in range(1,5)) for i in range(1,len(O)-1)]+[O[-1]]
    return O
def foil(ch,th,n=22):return [(ch*(.5-.5*math.cos(t)),.6*th*(1.4845*math.sqrt(.5-.5*math.cos(t))-.63*(.5-.5*math.cos(t))-1.758*(.5-.5*math.cos(t))**2+1.4215*(.5-.5*math.cos(t))**3-.518*(.5-.5*math.cos(t))**4)*5*(1 if s>0 else -.45)) for s in(1,-1) for t in(np.linspace(0,math.pi,n) if s>0 else np.linspace(math.pi,0,n))]
def wing(span,ch,th,x,y,dih=.16,taper=.18,sweep=0,tip=None,pick=None,mats=None,mat=None,vert=False,nz=40):
    V=[];F=[];I=[];P=foil(1,th/ch);n=len(P)
    for j in range(nz+1):
        u=j/nz*2-1;a=abs(u);c=ch*(1-a*taper)*(math.sqrt(max(.0,1-max(0,(a-.94)/.061)**2)) if a>.94 else 1);c=max(c,.05)
        for px,py in P:
            X=x+ch/2-(ch-c)*.45-px*c-sweep*a;Y=y+py*c+a*dih;Z=u*span/2;V.append(gp(X,Y,Z) if not vert else gp(X,y+(u+1)/2*span,py*c))
    for j in range(nz):
        for k in range(n-1):F.append((j*n+k,j*n+k+1,(j+1)*n+k+1,(j+1)*n+k));I.append(pick((j+.5)/nz*2-1,P[k][0]) if pick else 0)
    o=mesh('wing',V,F,mat,True);[o.data.materials.append(m) for m in (mats or [])]
    for p,i in zip(o.data.polygons,I):p.material_index=i
    fixn(o);autosmooth(o,50);boxuv(o,1);return o

def hull(LB,W,H,yd,m,mats,N=40,sheer=1.5,keel=None,full=.58,aft=.93,rail=True):
    """a round-bilged boat hull, bow at +x; mats = [main, stripe, bottom, inside], keel prof scaled by depth; returns hull and deck"""
    V=[];F=[];I=[];prof=[(0,0),(.55,.02),(.8,.1),(.9,.28),(.95,.5),(.975,.62),(.985,.68),(.99,.86),(1,.9),(1.03,.91),(1.03,1),(.96,1),(.95,.9),(.94,yd/H)];n=len(prof)
    def kk(u):return (1 if u<full else math.sqrt(max(0,1-((u-full)/(1-full))**2.1)))*(aft+(1-aft)*min(1,u*5))
    def sh(u):return H+(max(0,u-.55)**1.6*sheer+.06*(1-min(1,u*4)))*H*1.1
    for i in range(N+1):
        u=i/N;k=kk(u);x=-LB/2+LB*u
        for a,b in prof:
            rk=(1-b)*.08*LB*max(0,(u-.8)/.2)**1.5;V.append(gp(x+.04*LB*max(0,(u-.85)/.15)-rk,b*(H+(sh(u)-H)*min(1,b/.6)**2),a*max(k,.012)*W/2))
    half=len(V);V+=[(v[0],-v[1],v[2]) for v in V]
    for i in range(N):
        for j in range(n-1):
            f=(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1);q=2 if j<4 else 1 if j<5 else 0 if j<8 else 1 if j<11 else 3;F+=[f,tuple(half+r for r in f[::-1])];I+=[q,q]
    F+=[tuple(range(n))+tuple(half+q for q in range(n-1,-1,-1))];I+=[0];o=mesh('hull',V,F,mats[0],True);[o.data.materials.append(m) for m in mats[1:]]
    for p,i in zip(o.data.polygons,I):p.material_index=i
    import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=.0003*LB/10);b.to_mesh(o.data);b.free();autosmooth(o,35);boxuv(o,1);V=[]
    for i in range(N+1):u=i/N;x=-LB/2+.004*LB+LB*.985*u;V+=[gp(x,yd,max(kk(u),.01)*W/2*.945),gp(x,yd,-max(kk(u),.01)*W/2*.945)]
    d=mesh('deck',V,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(N)],m);boxuv(d,1.4)
    if d.data.polygons[3].normal.z<0:d.data.flip_normals()
    return [o,d],lambda u,s=1:gp(-LB/2+LB*u+.04*LB*max(0,(u-.85)/.15),sh(u),s*kk(u)*W/2*.98)
def railing(R,u0,u1,h,r,m,n=14,s=(-1,1)):
    L=[]
    for q in s:
        P=[Vector(R(u0+(u1-u0)*i/n,q)) for i in range(n+1)];L+=[tube([tuple(p+Vector((0,0,h*f))) for p in P],r,m,6) for f in(.55,1)]+[tube([tuple(p),tuple(p+Vector((0,0,h)))],r,m,5) for p in P[::2]]
    return L
def tyre(x,y,z,r,m):t=lathe([(r*(.66+.34*(1-math.cos(a))*.5+.0),r*.3*math.sin(a)) for a in np.linspace(0,6.2832,12)],m,0,0,0,18);t.rotation_euler=(math.pi/2,0,0);t.location=gp(x,y,z);return t
def ball(r,x,y,z,m,sx=1,sy=1,sz=1,n=20):b=lathe([(math.sin(t)*r,-math.cos(t)*r) for t in np.linspace(0,math.pi,max(8,n*2//3))],m,0,0,0,n);b.scale=(sx,sz,sy);b.location=gp(x,y,z);return b

def stick(o,x,y,s,r,m,out=.25,back=(0,0)):
    """an eye set into the side (s = 1 or -1) of a body at x,y"""
    M=o.matrix_world.inverted();a=M@Vector(gp(x,y,s*5));d=(M.to_3x3()@Vector(gp(0,0,-s))).normalized();h,p,n,_=o.ray_cast(a,d);p=o.matrix_world@p if h else Vector(gp(x,y,0));return ball(r,p.x,p.z,-p.y-s*r*(1-out*2)*.5,m,n=14)
