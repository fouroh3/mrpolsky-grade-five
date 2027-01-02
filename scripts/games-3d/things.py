import sys;sys.path.insert(0,'/tmp/v')
from kit import *
wipe();rnd=random.Random(3)
brass=pbr('brass',tint='#c99a45',rough=.24,metal=1);iron=pbr('iron',tint='#54585d',rough=.42,metal=.85);goldm=pbr('coin',tint='#e0a93c',rough=.26,metal=1);wax=pbr('wax',tint='#a3182b',rough=.32);wood=pbr('ros2','rosewood_veneer1',mult=.8,rough=.25,nor=.3);glass=pbr('inkglass',tint='#0c1422',rough=.06);sack=pbr('sack','hessian_230',tint='#b8935a',rough=.95);cord=pbr('cord',tint='#7a1f33',rough=.7);feath=pbr('feather',tint='#efe9dc',rough=.75);paper=pbr('letter',tint='#e9dcbb',rough=.85)
def nm(o,n):o.name=n;o.data.name=n;return o
k=1/4.4
# base
b=[lathe([(0,0),(.52,0),(.53,.03),(.5,.07),(.47,.08),(.46,.1),(.0,.1)],wood,uv=.4,n=64),lathe([(.3,.1),(.31,.125),(.22,.15),(.12,.19),(.09,.26),(.12,.3),(.09,.34),(.06,.42),(.055,.7),(.085,.78),(.1,.82),(.085,.86),(.055,.94),(.048,1.28),(.075,1.33),(.095,1.37),(.07,1.42),(.045,1.46),(.06,1.5),(.075,1.55),(.06,1.6),(.03,1.64),(0,1.66)],brass,n=40)]
base=nm(join(b,'scaleBase'),'scaleBase')
# beam, curved like a swan's neck
def tube(P,r,m,n=12,name='tube'):
    V=[];F=[];P=[Vector(p) for p in P]
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();a=t.orthogonal() if abs(t.y)>.95 else t.cross(Vector((0,1,0))).normalized();c=t.cross(a);rr=r(i/(len(P)-1)) if callable(r) else r
        for q in range(n):w=q/n*2*math.pi;V.append(p+a*math.cos(w)*rr+c*math.sin(w)*rr)
    for i in range(len(P)-1):
        for q in range(n):z=(q+1)%n;F.append((i*n+q,i*n+z,(i+1)*n+z,(i+1)*n+q))
    F+=[tuple(range(n))[::-1],tuple((len(P)-1)*n+q for q in range(n))];o=mesh(name,V,F,m,True);sel(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT');boxuv(o,.5);return o
bm=[]
for s in(-1,1):bm.append(tube([(s*x,0,.11*math.sin(x*math.pi)*(1-x*.3)) for x in np.linspace(0,1,22)],lambda f:.052-.026*f,brass,14))
bm.append(lathe([(0,-.05),(.085,-.05),(.1,-.03),(.1,.03),(.085,.05),(0,.05)],brass,n=32));bm[-1].rotation_euler=(math.pi/2,0,0)
for s in(-1,1):
    o=lathe([(0,-.03),(.035,-.03),(.045,0),(.035,.03),(0,.03)],brass,s,0,0,20);o.rotation_euler=(math.pi/2,0,0);bm.append(o)
bm.append(tube([(0,-.06,0),(0,-.06,-.42)],lambda f:.018-.014*f,brass,8))
beam=nm(join(bm,'beam'),'beam')
# pan on three chains
pn=[lathe([(0,-.865),(.2,-.86),(.34,-.84),(.44,-.795),(.475,-.76),(.487,-.758),(.48,-.772),(.45,-.81),(.35,-.855),(.2,-.877),(0,-.882)],brass,n=56)]
def link_(p,t,r,m,w=.011):
    V=[];F=[];t=Vector(t).normalized();a=t.orthogonal().normalized();c=t.cross(a)
    if r:a,c=c,a
    N=12;M=5
    for i in range(N):
        q=i/N*2*math.pi;ce=t*math.cos(q)*.032+a*math.sin(q)*.017;d=ce.normalized();z=t.cross(a)
        for j in range(M):g=j/M*2*math.pi;V.append(Vector(p)+ce+(d*math.cos(g)+z*math.sin(g))*w*.5)
    for i in range(N):
        for j in range(M):F.append((i*M+j,((i+1)%N)*M+j,((i+1)%N)*M+(j+1)%M,i*M+(j+1)%M))
    return mesh('l',V,F,m,True)
for a in(.5,.5+2.094,.5+4.189):
    e=Vector((math.cos(a)*.462,math.sin(a)*.462,-.765));n=18
    for i in range(n):f=(i+.5)/n;pn.append(link_(e*f,e,i%2,brass))
pn.append(tube([(.05*math.cos(q),0,.03+.05*math.sin(q)) for q in np.linspace(0,2*math.pi,18)],.013,brass,8))
for o in pn:boxuv(o,.5)
pan=nm(join(pn,'pan'),'pan')
# coin with a raised rim and a leaf stamped on both sides
co=[lathe([(0,.033),(.155,.033),(.16,.0395),(.19,.0395),(.198,.03),(.2,.02),(.2,-.02),(.198,-.03),(.19,-.0395),(.16,-.0395),(.155,-.033),(0,-.033)],goldm,n=56,ang=30)]
LEAF=[(0,1),(.12,.72),(.27,.8),(.2,.38),(.42,.6),(.47,.47),(.74,.52),(.64,.26),(.76,.16),(.34,-.2),(.4,-.36),(.05,-.3),(.06,-.72),(-.06,-.72),(-.05,-.3),(-.4,-.36),(-.34,-.2),(-.76,.16),(-.64,.26),(-.74,.52),(-.47,.47),(-.42,.6),(-.2,.38),(-.27,.8),(-.12,.72)]
def leaf(r,z,h,m,dn=1):
    n=len(LEAF);V=[(x*r,y*r,z) for x,y in LEAF]+[(x*r*.86,y*r*.86,z+h) for x,y in LEAF];o=mesh('leaf',V,[tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m);sel(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.mesh.quads_convert_to_tris();bpy.ops.object.mode_set(mode='OBJECT')
    me=o.data
    if (me.polygons[0].normal.z<0)!=(dn<0):me.flip_normals()
    boxuv(o,.5);return o
co.append(leaf(.13,.033,.006,goldm));nm(join(co,'coin'),'coin')
ir=[lathe([(0,0),(.19,0),(.205,.012),(.208,.03),(.208,.14),(.2,.16),(.18,.172),(.09,.185),(.062,.2),(.055,.222),(.07,.24),(.082,.262),(.078,.29),(.05,.308),(0,.313)],iron,n=48,ang=30)];nm(join(ir,'iron'),'iron')
# money bag: gathered cloth
def bag():
    P=[(0,0),(.2,.005),(.3,.03),(.355,.1),(.365,.19),(.34,.29),(.28,.39),(.19,.47),(.125,.52),(.1,.555),(.115,.585),(.16,.63),(.2,.69),(.21,.71)];n=96;V=[];F=[]
    import mathutils
    fine=[]
    for a,b in zip(P,P[1:]):
        for t in(0,.33,.66):fine.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    fine.append(P[-1])
    for r,z in fine:
        g=max(0,min(1,(z-.28)/.22));
        for i in range(n):
            a=i/n*2*math.pi;nz=mathutils.noise.noise((math.cos(a)*2.2,math.sin(a)*2.2,z*5));f=math.sin(a*13+nz*3)*.5+math.sin(a*21+1)*.3
            rr=r*(1+.07*nz*(1-g)+.13*g*f);V.append((rr*math.cos(a),rr*math.sin(a),z+(.02*f*(z>.6))+.015*nz*(1-g)*(z>.05)))
    for j in range(len(fine)-1):
        for i in range(n):q=(i+1)%n;F.append((j*n+i,j*n+q,(j+1)*n+q,(j+1)*n+i))
    o=mesh('bag',V,F,sack,True);u=o.data.uv_layers.new(name='UVMap')
    for p in o.data.polygons:
        j,i=divmod(p.index,n)
        for li,(a,b) in zip(p.loop_indices,((i,j),(i+1,j),(i+1,j+1),(i,j+1))):u.data[li].uv=(a/n*3,b/len(fine)*1.4)
    return o
bg=[bag()]
for z in(.545,.563):bg.append(tube([(math.cos(q)*.108,math.sin(q)*.108,z) for q in np.linspace(0,2*math.pi,40)],.013,cord,8))
for s in(-1,1):bg.append(tube([(s*.02,-.11,.555),(s*.05,-.15,.53),(s*.07,-.18,.45),(s*.06,-.24,.36)],.011,cord,8))
nm(join(bg,'bag'),'bag')
# wax seal
V=[];F=[];n=72;R=[(0,.05),(.2,.05),(.235,.058),(.262,.085),(.3,.092),(.35,.075),(.39,.035),(.4,0)]
for r,z in R:
    for i in range(n):
        a=i/n*2*math.pi;w=1+(.05*math.sin(a*3+1)+.035*math.sin(a*5)+.02*math.sin(a*9+2))*(r/.4)**3;V.append((r*w*math.cos(a),r*w*math.sin(a),z))
for j in range(len(R)-1):
    for i in range(n):q=(i+1)%n;F.append((j*n+i,(j+1)*n+i,(j+1)*n+q,j*n+q))
o=mesh('seal',V,F,wax,True);autosmooth(o,60);boxuv(o,.5);nm(join([o,leaf(.19,.05,.02,wax)],'seal'),'seal')
# ink and a quill made of barbs
ik=[lathe([(0,.03),(.2,.03),(.235,.045),(.24,.08),(.235,.2),(.2,.26),(.1,.29),(.09,.31),(.095,.36),(.115,.37),(.115,.39),(.085,.395),(.08,.34),(0,.33)],glass,n=48),lathe([(0,0),(.36,0),(.4,.03),(.42,.05),(.43,.045),(.41,.02),(.37,-.005),(0,-.005)],brass,n=56)]
nm(join(ik,'ink'),'ink')
def quill():
    V=[];F=[];n=150;L=1.75
    ax=lambda f:Vector((.1*math.sin(f*2.2),0,f*L))
    q=[tube([ax(f) for f in np.linspace(0,1,24)],lambda f:.019*(1-f*.9)+.002,feath,8)]
    for s in(-1,1):
        for i in range(n):
            f=.3+.7*i/n;w=(.17 if s>0 else .11)*math.sin(min(1,(f-.28)/.25)*math.pi/2)*(1-max(0,(f-.72)/.28)**2)**.5;gap=rnd.random()<.03
            if gap:continue
            p=ax(f);d=Vector((s*1,0,.95)).normalized();st=len(V);h=.0088
            for e in range(4):
                t=e/3;c=p+d*w*t*1.25+Vector((0,.03*t*t*(1+.2*rnd.random()),.03*t));V+=[c-Vector((0,0,h*(1-.5*t))),c+Vector((0,0,h*(1-.5*t)))]
                if e<3:F.append((st+e*2,st+e*2+1,st+e*2+3,st+e*2+2))
    q.append(mesh('barb',V,F,feath,True));
    for o in q:boxuv(o,.5)
    return join(q,'quill')
nm(quill(),'quill')
# writing slope
def slope():
    w,d=4.4,3.05;a=.42;L=[]
    S=mesh('s',[(-w/2,-d*math.cos(a)/2,0),(w/2,-d*math.cos(a)/2,0),(w/2,d*math.cos(a)/2,0),(-w/2,d*math.cos(a)/2,0),(-w/2,-d*math.cos(a)/2,.12),(w/2,-d*math.cos(a)/2,.12),(w/2,d*math.cos(a)/2,.12+d*math.sin(a)),(-w/2,d*math.cos(a)/2,.12+d*math.sin(a))],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],wood);bev(S,.035,3);boxuv(S,1.6);L.append(S)
    r=lathe([(0,-w/2+.15),(.035,-w/2+.15),(.05,-w/2+.2),(.035,-w/2+.25),(.035,w/2-.25),(.05,w/2-.2),(.035,w/2-.15),(0,w/2-.15)],brass,0,-d*math.cos(a)/2+.02,.19,16);r.rotation_euler=(0,math.pi/2,0);L.append(r);return join(L,'slope')
nm(slope(),'slope')
# folded letters
def letter():
    V=[];F=[];nx,ny=10,8
    for j in range(ny+1):
        for i in range(nx+1):x=i/nx-.5;y=j/ny-.5;V.append((x*1.05,y*.78,.012+.05*max(0,abs(x)*2-.55)**2+.03*max(0,y*2-.5)**2+.004*math.sin(i*3+j)))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+1,a+nx+2,a+nx+1))
    o=mesh('letter',V,F,paper,True);boxuv(o,1);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.012;sel(o);bpy.ops.object.modifier_apply(modifier='s');return o
nm(letter(),'letter')
obs=[o for o in bpy.data.objects if o.type=='MESH']
for i,o in enumerate(obs):o.location=(i*1.6,0,0)
world('#ffffff',1);cycles(64)
MM=[brass,iron,goldm]
for m in MM:m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=0
for o in obs:bakevc(o,64)
for m,v in zip(MM,(1,.85,1)):m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=v
for o in obs:o.location=(0,0,0)
glb('/tmp/v/rt/conf/raw-things.glb',obs,82)
for i,o in enumerate(obs):o.location=((i%6)*1.5-3.6,(i//6)*-2.4,0)
print([o.name for o in obs]);world('#ffffff',.2);area((-3,-6,7),(0,0,0),4,4,900);area((5,-2,5),(0,0,0),1,4,400,'#ffe0b0')
cycles(32,(1200,620));snap('/tmp/v/th.png',(0,-11,5),(0,-1,.4),42)
