"""Clothes and hats for everyone outside the Confederation room. Everything here sits on top of person.py."""
import sys;sys.path.insert(0,'/tmp/v')
from cast import *
import bmesh
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
def F(n,c,r=.9,m=0):
    k=bpy.data.materials.get(n+'|'+c)
    if k:return k
    k=flat(n+'|'+c,c,r,m);return k
def pts(ob):
    d=bpy.context.evaluated_depsgraph_get();e=ob.evaluated_get(d).to_mesh();return [ob.matrix_world@v.co for v in e.vertices],[tuple(p.vertices) for p in e.polygons]
def skinto(o,ob,src=None,bone=None):
    """make a new piece move with the body: follow one bone, or copy the nearest cloth"""
    rig=o['rig']
    if bone:
        g=ob.vertex_groups.new(name=bone);g.add(range(len(ob.data.vertices)),1,'REPLACE')
    else:
        K=[];N=0
        for s in src:N+=len(s.data.vertices)
        kd=KDTree(N);i=0
        for s in src:
            for v in s.data.vertices:kd.insert(s.matrix_world@v.co,i);K.append((s,v));i+=1
        kd.balance()
        for v in ob.data.vertices:
            W={}
            for co,i,d in kd.find_n(ob.matrix_world@v.co,6):
                s,q=K[i];w=1/(d+.004)
                for g in q.groups:n=s.vertex_groups[g.group].name;W[n]=W.get(n,0)+g.weight*w
            W={n:w for n,w in W.items() if n in rig.data.bones};t=sum(W.values()) or 1
            for n,w in sorted(W.items(),key=lambda a:-a[1])[:4]:(ob.vertex_groups.get(n) or ob.vertex_groups.new(name=n)).add([v.index],w/t,'REPLACE')
    ob.parent=rig;m=ob.modifiers.new('arm','ARMATURE');m.object=rig;return ob
def drape(o,src,z0,z1,a0,a1,off,mat,name='drape',na=28,nz=26,flare=0,width=None,shape=None,smooth=6):
    """a sheet of cloth hung on the outside of what the person wears. angles in degrees, 0 = front"""
    V=[];P=[]
    for s in src:
        v,f=pts(s);n=len(V);V+=v;arm={g.index for g in s.vertex_groups if g.name.startswith(('upperarm','lowerarm','hand','index','thumb'))}
        bad={q.index for q in s.data.vertices if sum(g.weight for g in q.groups if g.group in arm)>.45} if len(v)==len(s.data.vertices) else set()
        P+=[tuple(i+n for i in q) for q in f if not any(i in bad for i in q)]
    B=BVHTree.FromPolygons(V,P);R=np.zeros((nz,na));cy=np.mean([v.y for v in V if z0<v.z<z1 and abs(v.x)<.3])
    mid=math.radians((a0+a1)/2);Z=np.linspace(z0,z1,nz);A=np.radians(np.linspace(a0,a1,na));wf=(lambda z:width((z-z0)/(z1-z0))) if width else (lambda z:1)
    def scale(A,z):return mid+(A-mid)*wf(z)
    for i,z in enumerate(Z):
        for j,a in enumerate(scale(A,Z[i])):
            d=Vector((math.sin(a),-math.cos(a),0));h=B.ray_cast(Vector((0,cy,z))+d*1.2,-d);R[i,j]=(1.2-h[3]) if h[0] and h[3]<1.19 else np.nan
    for i in range(nz):
        r=R[i];ok=~np.isnan(r);R[i]=np.interp(range(na),np.where(ok)[0],r[ok]) if ok.sum()>2 else (R[i-1] if i else .12)
    R=np.minimum(R,np.median(R)*1.9)
    for _ in range(smooth):
        Q=np.pad(R,1,mode='edge');R=np.maximum(R,(Q[:-2,1:-1]+Q[2:,1:-1]+Q[1:-1,:-2]+Q[1:-1,2:])/4)
    for i in range(nz-2,-1,-1):R[i]=np.maximum(R[i],R[i+1]-.012)# cloth falls, it does not tuck in
    vs=[];ks=[]
    for i,z in enumerate(Z):
        for j,a in enumerate(scale(A,z)):
            f=(1-i/(nz-1));r=R[i,j]+off+flare*f*f*(1+.35*math.sin(a*11+1))+.004*math.sin(a*17)*f;vs.append((math.sin(a)*r,cy-math.cos(a)*r,z));ks.append(True if not shape else shape(j/(na-1)*2-1,i/(nz-1)))
    fs=[(i*na+j,i*na+j+1,(i+1)*na+j+1,(i+1)*na+j) for i in range(nz-1) for j in range(na-1) if all(ks[q] for q in(i*na+j,i*na+j+1,(i+1)*na+j+1,(i+1)*na+j))]
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);ob=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(ob);me.materials.append(mat);u=me.uv_layers.new(name='UVMap')
    for l in me.loops:v=me.vertices[l.vertex_index].co;u.data[l.index].uv=(math.atan2(v.x,-v.y+cy)*.35,v.z)
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bm.to_mesh(me);bm.free();me.shade_smooth()
    sel(ob);m=ob.modifiers.new('t','SOLIDIFY');m.thickness=.006;m.offset=1;bpy.ops.object.modifier_apply(modifier='t')
    skinto(o,ob,src);o[name]=ob;return ob
def skull(o):
    """where the top of the head is"""
    b=o['body'];g=b.vertex_groups['head'].index;V=np.array([v.co[:] for v in b.data.vertices if any(q.group==g and q.weight>.6 for q in v.groups)]);return V
def ring(o,z,pad=.012,hair=True):
    """centre and half sizes of the head at a height measured down from the top"""
    V=skull(o);t=V[:,2].max();W=V
    if hair:
        for h in o.get('hairs',[]):
            if 'scalp' in h:W=np.vstack([W,np.array([v.co[:] for v in h.data.vertices])])
    q=W[abs(W[:,2]-(t-z))<.02];x=np.percentile(abs(q[:,0]),97)+pad;a,b=np.percentile(q[:,1],2)-pad,np.percentile(q[:,1],98)+pad;return t,(a+b)/2,x,(b-a)/2
def hat(o,prof,z,mat,tilt=0,pad=.012,name='hat',n=48,uv=.3,wob=None,parts=None):
    """spin a hat profile [(radius ratio, height)] round the real head. ratio 1 = head size at the brim"""
    t,cy,rx,ry=ring(o,z,pad);V=[];F_=[]
    for r,h in prof:
        for k in range(n):
            a=k/n*2*math.pi;q=r if r<=1 else None;dx,dy=(rx*r,ry*r) if r<=1 else (rx+(r-1)*.1,ry+(r-1)*.1);hh=h+(wob(a,r,h) if wob else 0);V.append((math.cos(a)*dx,math.sin(a)*dy,hh))
    for j in range(len(prof)-1):
        for k in range(n):F_.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F_);ob=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(ob);me.materials.append(mat);u=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for l in p.loop_indices:i=me.loops[l].vertex_index;k=i%n;k=n if k==0 and any(me.loops[q].vertex_index%n==n-1 for q in p.loop_indices) else k;u.data[l].uv=(k/n*2*math.pi*rx/uv,(V[i][2]+abs(prof[i//n][0])*.1)/uv)
    M=Matrix.Translation((0,cy,t-z))@Matrix.Rotation(math.radians(tilt),4,'X');me.transform(M);me.shade_smooth();fixn2(ob);skinto(o,ob,bone='head');o[name]=ob;return ob
def fixn2(o):
    sel(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
def onhead(o,V,P,mat,name,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],P);ob=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(ob);me.materials.append(mat);u=me.uv_layers.new(name='UVMap')
    for l in me.loops:v=me.vertices[l.vertex_index].co;u.data[l.index].uv=(v.x*3,v.z*3)
    if smooth:me.shade_smooth()
    fixn2(ob);skinto(o,ob,bone='head');o[name]=ob;return ob
def straw(o,col='#d9b36a',band='#8d3a32',brim=2.3,tilt=-6):
    hat(o,[(brim,-.012),(brim+.02,-.006),(1.9,.006),(1.25,.012),(1.0,.014),(.99,.05),(.95,.095),(.82,.115),(.5,.122),(.0,.124)],.085,F('straw',col,.9),tilt,.014,wob=lambda a,r,h:(math.sin(a*2)*.012*(r-1) if r>1 else 0));hat(o,[(1.015,.014),(1.02,.018),(1.015,.045),(1.0,.047)],.085,F('tie',band),tilt,.014,'hatband')
def chef(o):
    hat(o,[(1.0,-.005),(1.02,-.002),(1.02,.065),(1.0,.068)],.06,F('linen','#f3efe6'),-6,.01)
    hat(o,[(1.0,.062),(1.45,.085),(1.75,.12),(1.65,.165),(1.05,.19),(.6,.196),(0,.197)],.06,F('linen','#f3efe6'),-6,.01,'puff',96,wob=lambda a,r,h:.006*math.sin(a*14)+.01*math.sin(a*3+1)*(h>.1))
def sailorcap(o,white='#eeece4',navy='#1c2740'):
    hat(o,[(1.0,-.002),(1.02,.0),(1.02,.04),(1.0,.042)],.07,F('felt',navy),-8,.01,'band');hat(o,[(1.0,.038),(1.3,.05),(1.42,.062),(1.3,.074),(.8,.082),(0,.085)],.07,F('linen',white),-8,.01,'top')
    t,cy,rx,ry=ring(o,.07,.01);V=[];P=[];n=20
    for i in range(n+1):
        a=math.radians(-62+124*i/n)
        for k,(e,h) in enumerate(((0,.002),(.055*math.cos(a*1.35),-.016),(.055*math.cos(a*1.35),-.02),(0,-.003))):V.append((math.sin(a)*(rx+e*.6),cy-math.cos(a)*(ry+e),t-.07+h-.004))
    for i in range(n):
        for k in range(4):q=(k+1)%4;P.append((i*4+k,i*4+q,i*4+4+q,i*4+4+k))
    onhead(o,V,P,F('leather','#12141a',.3),'peak')
def helm(o,c='#a7b0b8'):
    hat(o,[(1.0,-.012),(1.05,-.01),(1.05,.0),(1.02,.03),(.97,.07),(.82,.115),(.55,.15),(.22,.175),(0,.183)],.085,F('metal',c,.35,1),-4,.012)
    hat(o,[(1.05,-.014),(1.11,-.012),(1.11,.018),(1.04,.02)],.085,F('metal','#7c6a3c',.35,1),-4,.012,'rim')
    t,cy,rx,ry=ring(o,.1,.016)
    V=[];P=[];n=40
    for k in range(n+1):# a crest of feathers
        a=k/n*math.pi*.92+.1;y=cy+math.cos(math.pi-a)*ry*.98;z=t-.085+.02+math.sin(a)*.165;h=.055+.03*math.sin(a)+.006*math.sin(k*2.3)
        V+=[(-.011,y,z),(.011,y,z),(.004,y+math.cos(math.pi-a)*h,z+math.sin(a)*h),(-.004,y+math.cos(math.pi-a)*h,z+math.sin(a)*h)]
        if k:b=(k-1)*4;P+=[(b+q,b+(q+1)%4,b+4+(q+1)%4,b+4+q) for q in range(4)]
    onhead(o,V,P,F('plume','#a8231f'),'crest')
def crown(o):
    t,cy,rx,ry=ring(o,.055,.006);n=96;V=[];P=[]
    for s in(1,.955):
        for k in range(n):
            a=k/n*2*math.pi;u=abs(((k/n*8)%1)-.5)*2;h=.03+.05*(1-u)**1.5*(1);V+=[(math.cos(a)*rx*s,math.sin(a)*ry*s,t-.055),(math.cos(a)*rx*s*1.06,math.sin(a)*ry*s*1.06,t-.055+h)]
    for k in range(n):
        q=(k+1)%n;P+=[(2*k,2*q,2*q+1,2*k+1),(2*n+2*k,2*n+2*k+1,2*n+2*q+1,2*n+2*q),(2*k+1,2*q+1,2*n+2*q+1,2*n+2*k+1),(2*k,2*n+2*k,2*n+2*q,2*q)]
    onhead(o,V,P,F('gold','#d8a53a',.25,1),'crown',False)
    for m,c,off,N,z,r in(('gem','#b3203a',0,8,.016,.009),('pearl','#f2ece0',0,8,.084,.0075)):
        V=[];P=[]
        for k in range(N):
            a=(k+.5)/N*2*math.pi;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r);s=1.0 if m=='gem' else 1.05;i0=len(V);V+=[(math.cos(a)*rx*s+v.co.x,cy*0+math.sin(a)*ry*s+v.co.y,t-.055+z+v.co.z) for v in bm.verts];P+=[tuple(i0+v.index for v in f.verts) for f in bm.faces];bm.free()
        onhead(o,V,P,F(m,c,.12),m)
    for k in('crown','gem','pearl'):o[k].data.transform(Matrix.Translation((0,cy,0)))
def paint(o,D):
    """clothes -> (kind of cloth, colour, keep)"""
    for w,(n,c,r) in D.items():
        ob=o[w];ob.data.materials.clear();ob.data.materials.append(F(n,c,.35 if n in('leather','shoe') else .9))
        for p in ob.data.polygons:p.material_index=0
        if r<1:decimate(ob,r)
def tuck(o):
    """trousers stop under the sweater, so they never show through it"""
    a,b=o.get('toigo_fisherman_sweater'),o.get('toigo_wool_pants')
    if not a or not b:return
    z=min((a.matrix_world@v.co).z for v in a.data.vertices)+.012;bm=bmesh.new();bm.from_mesh(b.data);M=b.matrix_world;bmesh.ops.delete(bm,geom=[f for f in bm.faces if all((M@v.co).z>z for v in f.verts)],context='FACES');bm.to_mesh(b.data);bm.free()
def dress(c):
    def go(o):
        paint(o,c['paint']);tuck(o)
        if c.get('extra'):c['extra'](o)
    c=dict(c);c['wear']=list(c['paint']);c['after']=go;c['suit']=None;c['sweater']=None;return c
STAND={'thigh_l':(.045,0,-1),'thigh_r':(-.045,0,-1),'calf_l':(.0,.03,-1),'calf_r':(.0,.03,-1),'foot_l':(.2,-1,-.45),'foot_r':(-.2,-1,-.45),'upperarm_l':(.2,.05,-1),'upperarm_r':(-.2,.05,-1),'lowerarm_l':(.1,-.3,-1),'lowerarm_r':(-.1,-.3,-1),'hand_l':(.0,-.3,-1),'hand_r':(0,-.3,-1)}
def S(**k):d=dict(STAND);d.update(k);return d
def step(s,swing=.42):
    a,b=('l','r') if s>0 else('r','l');q=1 if s>0 else -1;return S(**{'thigh_'+a:(.05*q,-swing,-1),'calf_'+a:(.02*q,-.05,-1),'thigh_'+b:(-.05*q,swing*.55,-1),'calf_'+b:(-.02*q,swing*1.25,-1),'foot_'+b:(-.1*q,-.55,-.9),'upperarm_'+a:(.2*q,swing*.8,-1),'lowerarm_'+a:(.1*q,.05,-1),'upperarm_'+b:(-.2*q,-swing*.6,-1),'lowerarm_'+b:(-.05*q,-swing*1.3,-1)})
STANDS={'sit':S(),'ask':S(upperarm_r=(-.35,-.35,-.85),lowerarm_r=(-.25,-1,.25),hand_r=(-.3,-1,.3,50),spine_01={'x':-2}),
'joy':S(upperarm_l=(.62,-.25,.55),lowerarm_l=(.1,-.25,1),hand_l=(.05,-.1,1),upperarm_r=(-.62,-.25,.55),lowerarm_r=(-.1,-.25,1),hand_r=(-.05,-.1,1),spine_01={'x':4}),
'no':S(upperarm_l=(.3,-.25,-.9),upperarm_r=(-.3,-.25,-.9),lowerarm_l=(-.9,-.5,.14),lowerarm_r=(.9,-.44,.04),hand_l=(-.95,-.12,.1),hand_r=(.95,-.1,0),spine_01={'x':4}),
'wa':step(1),'wb':step(-1)}
