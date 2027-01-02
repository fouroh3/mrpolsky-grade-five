"""Rescue Robot: the crystal cave, the robot, tiles, rocks, gate, button and lift. Game units (1 tile = 2.3). Game y = Blender z, game z = -y."""
import sys;sys.path.insert(0,'/tmp/v')
from kit import *
from mathutils import noise
DRAFT='--draft' in sys.argv;wipe();random.seed(9);TS=2.3
def gp(x,y,z):return(x,-z,y)
rock=pbr('rock','rock_face_03',tint='#6f6486',rough=.85,nor=1.5);rock2=pbr('rock2','dark_rock_02',tint='#5b5070',rough=.8,nor=1.4);sl=pbr('slabA','slate_floor_03',tint='#a79cb4',rough=.7,nor=1.1);sl2=pbr('slabB','slate_floor_03',tint='#857a98',rough=.72,nor=1.1)
ora=pbr('paint','painted_metal_shutter' if 0 else None,'#e8641c',.32);wht=pbr('paintw',None,'#ece6da',.35);drk=pbr('dark',None,'#1b1f26',.55);rub=pbr('rubber',None,'#14161a',.85);stl=pbr('steel',None,'#9aa3ad',.3,1);stl2=pbr('steel2',None,'#5b636e',.4,1);yel=pbr('haz',None,'#f0b91c',.4);red=pbr('lampr',None,'#e02c2c',.25);rope=pbr('rope','rough_linen','#b99b6a',.95);lampm=pbr('lampw',None,'#fff2cc',.2)
def em(n,col,e,a=1):m=pbr(n,None,col,.12);p=m.node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=(*lin(col),1);p.inputs['Emission Strength'].default_value=e;return m
cc=em('cryC','#35d6c8',.5);cp=em('cryP','#e6559c',.5)
def fb(v,s):return noise.noise(v*s)*.6+noise.noise(v*s*2.3)*.28+noise.noise(v*s*5.1)*.12
# crystal cluster: six-sided points
def cluster(m,n=9,seed=1,name='cry'):
    r=random.Random(seed);V=[];F=[]
    for k in range(n):
        h=1.35 if k==0 else r.uniform(.4,1.0);w=.17*(.8+h*.35)*r.uniform(.8,1.1);a=k*2.4;d=0 if k==0 else r.uniform(.15,.34);t=(0 if k==0 else r.uniform(.25,.7));B=Vector((math.cos(a)*d,math.sin(a)*d,-.12));ax=Vector((math.cos(a)*t,math.sin(a)*t,1)).normalized();u=ax.orthogonal().normalized();v=ax.cross(u);b=len(V);q=[r.uniform(.85,1.15) for _ in range(6)];tip=ax*h*1.0+(u*r.uniform(-.3,.3)+v*r.uniform(-.3,.3))*w
        for z,s in((0,.82),(h*.72,1)):
            for i in range(6):p=i/6*2*math.pi;V.append(B+ax*(z+(0 if z==0 else r.uniform(-.06,.06)*h))+(u*math.cos(p)+v*math.sin(p))*w*s*q[i])
        V.append(B+tip)
        for i in range(6):j=(i+1)%6;F+=[(b+i,b+j,b+6+j,b+6+i),(b+6+i,b+6+j,b+12)]
    o=mesh(name,V,F,m);fixn(o);bev(o,.008,1,20);o.data.shade_flat();boxuv(o,.5);return o
def rockify(o,amp,s,keep=1):
    M=o.matrix_world
    for v in o.data.vertices:w=M@v.co;v.co+=v.normal*fb(w,s)*amp
    o.data.update()
    if keep<1:sel(o);d=o.modifiers.new('d','DECIMATE');d.ratio=keep;bpy.ops.object.modifier_apply(modifier='d')
    o.data.shade_smooth();autosmooth(o,42);return o
def grid(nu,nv,f,m,uv):
    V=[f(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];F=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)];o=mesh('shell',V,F,m,True);return o
# --- cave shell, seen from inside
def shell(u,v):
    a=u*2*math.pi;R=29-9*max(0,v-.35)**1.5*1.9;y=-10+v*34;p=Vector((math.cos(a)*R*1.25,math.sin(a)*R,y));d=Vector((-math.cos(a),-math.sin(a),-.12));k=fb(p+Vector((3,1,5)),.11)*9+abs(fb(p,.3))*3.2+fb(p,.9)*.9;return p+d*(k-1.0)
W=grid(230,64,shell,rock,5);W.data.flip_normals()
if W.data.polygons[2000].normal.dot(-W.data.polygons[2000].center)<0:W.data.flip_normals()
boxuv(W,6);autosmooth(W,50)
top=grid(50,50,lambda u,v:Vector(((u-.5)*66,(v-.5)*56,22+fb(Vector((u*9,v*9,1)),.6)*7)),rock,6);boxuv(top,6)
if top.data.polygons[9].normal.z>0:top.data.flip_normals()
P=[W,top]
def spike(x,z,y,h,r,up):
    n=14;V=[];F=[];k=16
    for j in range(k+1):
        t=j/k;q=r*(1-t)**1.15*(1+.35*noise.noise(Vector((x,z,j*.7))))+.03
        for i in range(n):a=i/n*6.2832;V.append(gp(x+math.cos(a)*q*(1+.2*noise.noise(Vector((x+i,z,j*.3)))),y+(h*t if up else -h*t),z+math.sin(a)*q))
    for j in range(k):
        for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    o=mesh('sp',V,F,rock2,True);fixn(o);boxuv(o,2.4);P.append(o)
for i in range(58):
    a=random.uniform(0,6.28);d=random.uniform(.55,.92);x,z=math.cos(a)*30*d*1.15,math.sin(a)*25*d;h=random.uniform(3,9)
    if i%2 and z>-2:continue
    if i%2:spike(x,z,20.5+random.uniform(0,2),h,random.uniform(.5,1.3),False)
    elif abs(x)>19 or z<-16:spike(x,z,-10,h*1.1,random.uniform(.8,1.9),True)
bo=[]
for n_ in('namaqualand_boulder_04','rock_09','moon_rock_01'):
    o=model(n_,(0,0,-80),0,1);t=sum(len(p.vertices)-2 for p in o.data.polygons);sel(o);d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,900/t);bpy.ops.object.modifier_apply(modifier='d');o.data.materials.clear();o.data.materials.append(rock if len(bo)%2 else rock2)
    c=sum((Vector(v.co) for v in o.data.vertices),Vector())/len(o.data.vertices);k=1/max(o.dimensions)
    for v in o.data.vertices:v.co=(v.co-c)*k
    o.data.update();o.data.shade_smooth();autosmooth(o,50);bo.append(o)
def boulder(i,x,y,z,s,ry,name=None):
    o=bo[i%3].copy();o.data=bo[i%3].data.copy();bpy.context.scene.collection.objects.link(o);o.location=gp(x,y,z);o.scale=(s,s*random.uniform(.8,1.1),s*random.uniform(.7,1.05));o.rotation_euler=(0,0,ry);bpy.context.view_layer.update();sel(o);bpy.ops.object.transform_apply(location=False,rotation=True,scale=True);boxuv(o,2.2);return o
for i in range(46):
    a=i/46*6.28+random.uniform(-.05,.05);r=random.uniform(.78,.9);P.append(boulder(i,math.cos(a)*31*r*1.1,-9.6,math.sin(a)*26*r,random.uniform(3,7),random.random()*6))
Cw=[]
for i in range(34):
    a=random.uniform(0,6.28);h=random.uniform(-9,11);h=random.uniform(-9,-5) if math.sin(a)>.15 else h;rr=23.5-max(0,h)*.35;o=cluster(cc if i%3 else cp,8,i+40);s=random.uniform(1.6,4.2);D=Vector((math.cos(a)*1.25,math.sin(a),0)).normalized();ok,hit,nn,_=W.ray_cast(Vector((0,0,h)),D);hit=hit-D*.05*s if ok else D*24;x,z=hit.x,-hit.y;o.scale=(s,)*3;o.location=gp(x,h,z);o.rotation_euler=(Vector(gp(-math.cos(a),.55,-math.sin(a)))).to_track_quat('Z','Y').to_euler();bpy.context.view_layer.update();sel(o);bpy.ops.object.transform_apply(scale=True,rotation=True,location=True);Cw.append(o)
    point(gp(x*.86,h+1,z*.86),520*s,'#5fe9dc' if i%3 else '#ff7ab8',.8).visible_camera=False
P+=Cw
# --- things that move or repeat
LO=[]
def done(L,name,at=None):o=join(L,name);LO.append(o);return o
def slab(k,m):
    w=TS*.965/2;o=box(w*2,w*2,.36,0,0,-.18,m,.05,2.3,3);sel(o);q=o.modifiers.new('s','SUBSURF');q.subdivision_type='SIMPLE';q.levels=3;bpy.ops.object.modifier_apply(modifier='s')
    for v in o.data.vertices:
        e=max(abs(v.co.x),abs(v.co.y))/w;n=fb(Vector((v.co.x+k*7,v.co.y,v.co.z)),1.6);top=v.co.z>.17
        v.co.z+=n*(.035 if top else .1)*(1 if not top else .9)
        if e>.93:c=1-.035*(1+noise.noise(Vector((v.co.x*3+k*5,v.co.y*3,1)))*1.6);v.co.x*=c;v.co.y*=c
    o.data.update();sel(o);d=o.modifiers.new('d','DECIMATE');d.ratio=.16;bpy.ops.object.modifier_apply(modifier='d');o.data.shade_smooth();autosmooth(o,40);boxuv(o,2.3)
    V=[];F=[];n=18;K=14
    for j in range(K+1):
        t=j/K;r=1.0*(1-t)**.8*(1-.25*math.sin(t*3.1))+.12+(.15 if t>.85 else 0)*(t-.85)*6
        for i in range(n):a=i/n*6.2832;q=r*(1+.3*noise.noise(Vector((math.cos(a)*1.5+k*3,math.sin(a)*1.5,t*4))));V.append((math.cos(a)*q,math.sin(a)*q,-.3-t*9.2))
    for j in range(K):
        for i in range(n):F.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    c=mesh('st',V,F,rock2,True);fixn(c);boxuv(c,2);return done([o,c],'tile%d'%k)
for k in range(3):slab(k,sl)
slab(3,sl2)
for k in range(4):
    w=TS*1.0;o=box(w,w,9.4,0,0,-4.0,rock if k%2 else rock2,.1,2.5,2);sel(o)
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane
    for z in np.linspace(-8,.4,12):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z+4.0),plane_no=(0,0,1))
    for ax in((1,0,0),(0,1,0)):
        for c in np.linspace(-.9,.9,7):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=tuple(c*q for q in ax),plane_no=ax)
    bm.to_mesh(o.data);bm.free()
    for v in o.data.vertices:
        q=Vector((v.co.x+k*9,v.co.y,v.co.z));s=1+.10*fb(q,.9)*2;v.co.x*=s;v.co.y*=s
        if v.co.z>4:v.co.z+=fb(q,1.0)*.9+.25*(1-max(abs(v.co.x),abs(v.co.y)))
    o.data.update();o.data.shade_smooth();autosmooth(o,38);boxuv(o,2.4);L=[o]
    L.append(boulder(k,(-.2,.25,0,-.1)[k],.95,(.1,-.2,.15,0)[k],(2.2,1.9,2.3,2.0)[k],k*1.3));L.append(boulder(k+1,(.62,-.6,.65,.55)[k],.75,(.6,.55,-.5,-.6)[k],1.15,k*2.1));done(L,'wall%d'%k)
done([cluster(cc,9,3)],'cryA');done([cluster(cp,9,5)],'cryB')
def bx(w,h,d,x,y,z,m,b=.03,seg=3,r=None):o=box(w,d,h,x,-z,y,m,min(b,w/2.2,h/2.2,d/2.2),1,seg,r=r or(0,0,0));return o
def cyl(r,L,x,y,z,m,ax='y',n=32,b=.012,r2=None):
    r2=r2 or r;b=min(b,L/2.2,r/2);o=lathe([(0,-L/2),(r-b,-L/2),(r,-L/2+b),(r2,L/2-b),(r2-b,L/2),(0,L/2)],m,0,0,0,n);o.rotation_euler={'z':(math.pi/2,0,0),'x':(0,math.pi/2,0),'y':(0,0,0)}[ax];o.location=gp(x,y,z);bpy.context.view_layer.update();return o
def bolts(P_,r=.022):return [cyl(r,.02,x,y,z,stl,ax,10,.005) for x,y,z,ax in P_]
# robot body, facing +x
L=[bx(1.3,.34,.74,0,.66,0,ora,.07,5),bx(1.34,.05,.78,0,.5,0,drk,.015),bx(.5,.05,.66,.38,.855,0,wht,.02)]
for s in(-1,1):L+=[bx(.62,.3,.05,-.42,1.0,s*.43,ora,.02),bx(1.0,.1,.02,.02,.68,s*.378,wht,.008),bx(.3,.03,.02,-.42,1.05,s*.46,drk,.006)]
L+=[bx(.05,.36,.9,-.74,1.02,0,ora,.02),bx(.05,.2,.9,-.1,.95,0,ora,.02),bx(.6,.03,.8,-.42,.86,0,rub,.01)]
L+=bolts([(x,.78,s*.372,'z') for x in(-.55,-.2,.2,.55) for s in(-1,1)])+[bx(.06,.24,.5,.66,.66,0,drk,.02)]
for s in(-1,1):L+=[cyl(.075,.06,.685,.68,s*.17,stl2,'x'),cyl(.06,.065,.69,.68,s*.17,lampm,'x')]
for s in(-1,1):L.append(tube([gp(-.72,.85,s*.4),gp(-.72,1.34,s*.4),gp(-.68,1.4,s*.36),gp(-.68,1.4,0)],.022,stl,10))
L+=[cyl(.022,.5,-.55,1.5,.34,drk,n=12),cyl(.05,.07,-.55,1.76,.34,red,n=20),cyl(.1,.28,.22,.98,0,stl2),cyl(.13,.05,.22,.9,0,drk)]
L+=[bx(.16,.05,.5,.72,.52,0,stl2,.012)]
done(L,'body')
# one track unit without links
L=[bx(.98,.1,.1,0,.3,0,stl2,.02),bx(.7,.2,.06,0,.36,.0,drk,.02)]
for x in(-.53,.53):
    L+=[cyl(.19,.24,x,.27,0,drk,'z',36,.02),cyl(.1,.27,x,.27,0,stl,'z',28)]
    for i in range(6):a=i/6*6.28;L.append(cyl(.02,.28,x+math.cos(a)*.145,.27+math.sin(a)*.145,0,stl2,'z',10))
for x in(-.27,0,.27):L+=[cyl(.12,.24,x,.15,0,rub,'z',28,.02),cyl(.05,.27,x,.15,0,stl,'z',20)]
done(L,'track')
L=[bx(.1,.035,.33,0,0,0,rub,.01,2),bx(.035,.06,.33,0,.03,0,rub,.01,2)];done(L,'link')
# head: a rounded box with a screen (face picture is added in the game)
L=[bx(.62,.54,.82,0,0,0,wht,.13,7),bx(.05,.45,.72,.3,.02,0,drk,.03,4),bx(.3,.05,.5,-.02,.28,0,ora,.02),cyl(.035,.16,0,.35,0,stl2),cyl(.06,.07,0,.44,0,red,n=24)]
for s in(-1,1):L+=[cyl(.13,.1,0,.0,s*.44,ora,'z',36,.02),cyl(.07,.13,0,0,s*.44,stl2,'z',28),bx(.18,.05,.05,.33,.285,s*.0,ora,.01)]
done(L,'head')
# arm: origin at the shoulder, reaching +x
L=[tube([gp(0,0,0),gp(.62,0,0)],.055,stl,18),tube([gp(.05,.09,0),gp(.5,.06,0)],.025,stl2,12),cyl(.1,.2,0,0,0,ora,'z'),cyl(.085,.18,.62,0,0,ora,'z'),bx(.1,.12,.5,.72,0,0,ora,.03)]
for s in(-1,1):L+=[bx(.34,.07,.09,.92,-.05,s*.2,stl2,.02),bx(.05,.06,.16,1.06,-.03,s*.15,rub,.015)]
done(L,'arm')
# gate
L=[]
for s in(-1,1):L+=[bx(.26,2.15,.24,0,1.07,s*TS*.44,stl2,.03),bx(.36,.12,.34,0,.06,s*TS*.44,stl2,.02)]+bolts([(s2*.135,y,s*TS*.44,'x') for y in(.3,.8,1.3,1.8) for s2 in(-1,1)],.03)
L+=[bx(.34,.34,TS*1.02,0,2.2,0,yel,.04)]+[bx(.35,.345,.16,0,2.2,-.95+i*.38,drk,.03,2) for i in range(6)];done(L,'gate')
L=[cyl(.05,1.9,0,.98,j*.3,stl,'y',20) for j in(-3,-2,-1,0,1,2,3)]+[bx(.07,.11,TS*.82,0,y,0,stl2,.02) for y in(.35,1.1,1.75)];done(L,'bars')
done([cyl(.82,.12,0,.06,0,stl2,'y',56,.03),cyl(.66,.04,0,.13,0,drk,'y',56)]+[bx(.18,.02,.1,math.cos(a)*.74,.125,math.sin(a)*.74,yel,.005,1,(0,0,-a)) for a in np.linspace(0,5.5,8)],'plate');done([lathe([(0,-.1),(.53,-.1),(.55,-.06),(.55,.04),(.5,.1),(.3,.125),(0,.135)],em('btn','#ffb81c',.6),0,0,0,48)],'knob')
# lift: a steel deck on four ropes
w=TS*.46;L=[bx(w*2,.1,w*2,0,.08,0,stl2,.03),bx(w*1.72,.03,w*1.72,0,.142,0,em('deck','#2fbfa9',.35),.01)]
for s in(-1,1):L+=[bx(w*2,.1,.1,0,.16,s*w,yel,.02),bx(.1,.1,w*2,s*w,.16,0,yel,.02)]
for a in(-1,1):
    for b in(-1,1):
        x,z=a*w*.93,b*w*.93;L+=[cyl(.08,.5,x,.4,z,stl,'y',20),ring_(x,z) if 0 else cyl(.12,.1,x,.65,z,stl2,'y',20),tube([gp(x+.03*math.cos(q*1.2)*0,.65+q*1.1,z) for q in range(20)],.04,rope,10,uv=.25)]
done(L,'lift')
# light
world('#20305a',.25);area(gp(0,21,-2),gp(0,0,0),12,12,5200,'#fff0cf');area(gp(0,-8.5,0),gp(0,5,0),44,36,3300,'#2fd0d8');area(gp(-10,15,20),gp(0,0,-6),18,8,3600,'#d9b6ff')
for o in LO:o.hide_render=True
for o in bo:bpy.data.objects.remove(o)
if DRAFT:
    wt=pbr('water',None,'#0c5a66',.05);plane(90,90,gp(0,-9,0),(0,0,0),wt,5);x=0
    for n,a in(('tile0',(-TS,0,0)),('tile1',(0,0,0)),('tile2',(TS,0,0)),('tile0',(0,0,TS)),('tile3',(TS,0,TS)),('wall0',(-TS,0,-TS)),('wall1',(0,0,-TS)),('wall2',(TS,0,-TS)),('wall3',(2*TS,0,-TS)),('cryA',(0,1.4,-TS+.7)),('cryB',(2*TS,1.3,-TS+.6)),('body',(0,0,0)),('track',(0,0,.52)),('track',(0,0,-.52)),('head',(.22,1.32,0)),('arm',(.45,.66,0)),('gate',(TS,0,0)),('bars',(TS,0,0)),('plate',(-TS,0,0)),('knob',(-TS,.2,0)),('tile0',(2*TS,0,0)),('lift',(2*TS,0,0))):
        s=next(o for o in LO if o.name==n);c=s.copy();c.hide_render=False;bpy.context.scene.collection.objects.link(c);c.location=gp(*a)
    spot(gp(-13,20,11),gp(0,0,0),9000,'#ffe3c0',60)
    cycles(20,(1000,620));snap('/tmp/v/r1.png',gp(6,4.6,11),gp(0,1,0),38,.3);snap('/tmp/v/r2.png',gp(-3,17,13),gp(1,0,0),38,.3);print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO},sum(len(p.vertices)-2 for o in P for p in o.data.polygons))
else:
    pr=join(P,'things');bakeset('robot',[],[pr],LO,gp(0,2.5,0),int(sys.argv[sys.argv.index('--')+1]))
