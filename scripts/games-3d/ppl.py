import bpy,os,glob,math
from mathutils import Vector,Quaternion,Matrix
bpy.ops.preferences.addon_enable(module='cycles');bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS
from bl_ext.user_default.mpfb.services.objectservice import ObjectService as OS
D='/root/.config/blender/5.3/extensions/.user/user_default/mpfb/data/'
SRC='/tmp/v/mpfb/mpfb2-master/src/mpfb/data/'
def asset(kind,name):
    f=glob.glob(D+kind+'/'+name+'*/*.mhclo')
    if not f: raise Exception('no '+kind+' '+name)
    return sorted(f)[0]
def clear():
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
def human(c):
    """c: gender 0..1, age 0..1, weight, muscle, height, race, skin, hair, brows, wear[], targets{}"""
    m=TS.get_default_macro_info_dict()
    for k in('gender','age','weight','muscle','height','proportions'):
        if k in c:m[k]=c[k]
    r=c.get('race','caucasian')
    for k in m['race']:m['race'][k]=1.0 if k==r else 0.0
    if isinstance(r,dict):
        for k in r:m['race'][k]=r[k]
    b=H.create_human(macro_detail_dict=m)
    for t,v in c.get('targets',{}).items():
        p=glob.glob(SRC+'targets/'+t+'.target.gz') or glob.glob(D+'targets/'+t+'.target*')
        if not p: print('NO TARGET',t);continue
        TS.load_target(b,p[0],weight=v,name=os.path.basename(t))
    rig=H.add_builtin_rig(b,'game_engine')
    sk=glob.glob(D+'skins/'+c['skin']+'*/*.mhmat')[0]
    H.set_character_skin(sk,b,skin_type='GAMEENGINE')
    objs={'body':b,'rig':rig}
    objs['eyes']=H.add_mhclo_asset(D+'eyes/high-poly/high-poly.mhclo',b,asset_type='Eyes',subdiv_levels=0,material_type='MAKESKIN')
    for n in objs['eyes'].data.materials[0].node_tree.nodes:
        if n.type=='TEX_IMAGE':n.image=bpy.data.images.load(D+'eyes/materials/'+c.get('eye','brownlight')+'_eye.png')
    objs['teeth']=H.add_mhclo_asset(asset('teeth','teeth_base'),b,asset_type='Teeth',subdiv_levels=0)
    objs['lash']=H.add_mhclo_asset(asset('eyelashes',c.get('lash','eyelashes01')),b,asset_type='Eyelashes',subdiv_levels=0)
    objs['brow']=H.add_mhclo_asset(asset('eyebrows',c.get('brow','eyebrow001')),b,asset_type='Eyebrows',subdiv_levels=0)
    if c.get('hair'):objs['hair']=H.add_mhclo_asset(asset('hair',c['hair']),b,asset_type='Hair',subdiv_levels=0)
    for w in c.get('wear',[]):objs[w]=H.add_mhclo_asset(asset('clothes',w),b,asset_type='Clothes',subdiv_levels=0)
    return objs
def look(cam,t):cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler()
def studio(res=(700,900),n=48,world=.5):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=n;s.cycles.use_denoising=True;s.render.resolution_x,s.render.resolution_y=res;s.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.65,1);w.node_tree.nodes['Background'].inputs[1].default_value=world
    for p,e,z,c in(((-1.5,-2.5,2.6),70,1,(1,.85,.7)),((2.2,-1,2),25,1.5,(.7,.8,1)),((.5,2,2.6),60,1,(1,1,1))):
        l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=z;l.color=c;o=bpy.data.objects.new('a',l);o.location=p;s.collection.objects.link(o);look(o,(0,0,1.4))
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(cam);s.camera=cam;cam.data.lens=70;return cam
def shot(cam,p,t,f):
    cam.location=p;look(cam,t);bpy.context.scene.render.filepath=f;bpy.ops.render.render(write_still=True)
import numpy as np,random
def smooth(a,b,x):
    t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
LIPZ=1.480
def dens(style,p):
    """how thick the beard is at a point of the plain head (base mesh coordinates, metres)"""
    x,y,z=abs(p[0]),p[1],p[2]
    if z>1.56 or z<1.395 or y>-.03:return 0
    front=y<-.115
    lip=(x/.0265)**2+((z-LIPZ)/.0125)**2
    if lip<1:return 0
    stache=x<.036 and z>LIPZ and z<1.503-x*.28 and y<-.13
    # the cheek line runs from the sideburn to the corner of the mouth
    line=1.492+.045*smooth(.03,.078,x)
    jaw=z<line and not stache and z>1.418+max(0,(.1+y))*.05
    under=z<1.432
    side=x>.058 and y>-.088 and y<-.045 and z>1.478
    if y>-.052 and z>1.5:side=False
    if style=='stache':return 1.25 if stache else 0
    if style=='full':
        if stache:return 1.2
        if side or jaw:return 1*(1-.0*under)
    if style=='chops':
        if side:return 1
        return 1 if jaw and x>.036 and z>1.432 else 0
    if style=='curtain':
        if side:return 1
        return 1 if jaw and (x>.052 or z<1.452) else 0
    if style=='goatee':
        if stache:return 1.2
        return 1 if jaw and x<.032 else 0
    if style=='side':return 1 if side and z>1.49 else 0
    return 0
def strands(o,style,color,n=2600,length=.022,grey=.1,seed=1,width=.00085,wave=.3,name='Beard'):
    """real hair strands on the face, as thin tapered ribbons that follow the skin"""
    b=o['body'];me=b.data;rnd=random.Random(seed);kb=me.shape_keys.key_blocks
    base=np.array([k.co[:] for k in kb[0].data]);
    b.data.update();cur=mixed(b)
    me.calc_loop_triangles();B=[]
    vi=set()
    tri=[];w=[]
    for t in me.loop_triangles:
        i=t.vertices[:]
        if max(i)>=13380:continue
        c=base[list(i)].mean(0)
        if c[2]<1.39:continue
        d=dens(style,c)
        if d<=0:continue
        p=cur[list(i)];a=np.linalg.norm(np.cross(p[1]-p[0],p[2]-p[0]))/2
        if a<=0:continue
        tri.append(i);w.append(a*d)
    if not tri:return None
    w=np.cumsum(w);V=[];F=[];C=[];src=[];col0=np.array(hexlin(color));g0=np.array(hexlin('#b9b4ac'))
    nr=normals(cur,me)
    for s in range(n):
        k=int(np.searchsorted(w,rnd.random()*w[-1]));k=min(k,len(tri)-1);i=tri[k]
        u,v=rnd.random(),rnd.random()
        if u+v>1:u,v=1-u,1-v
        q=(1-u-v,u,v);p=sum(cur[i[j]]*q[j] for j in range(3));nn=sum(nr[i[j]]*q[j] for j in range(3));nn=nn/np.linalg.norm(nn)
        bp=sum(base[i[j]]*q[j] for j in range(3))
        x=p[0];top=bp[2]>LIPZ and bp[1]<-.13 and abs(bp[0])<.036
        L=length*(.65+rnd.random()*.6)
        if top:
            L=min(L,.02)*(.55+rnd.random()*.35);flow=np.array([np.sign(x+1e-6)*(.55+abs(bp[0])*12),-.05,-.75]);lift=.28
        else:
            flow=np.array([x*-1.2,-.12,-1]);lift=.34
            L*=.45+.55*smooth(1.53,1.45,bp[2])
        flow=flow+np.array([rnd.gauss(0,.17) for _ in range(3)])
        flow-=nn*flow.dot(nn)*.95;flow/=np.linalg.norm(flow)
        d=flow+nn*lift*(.6+rnd.random()*.8);d/=np.linalg.norm(d)
        side=np.cross(d,nn);side/=np.linalg.norm(side)+1e-9;ph=rnd.random()*6.28
        seg=3;st=len(V);h=np.clip(col0*(.62+rnd.random()*.75),0,1)
        if rnd.random()<grey:h=g0*(.7+rnd.random()*.4)
        pt=p-nn*.0008
        for e in range(seg+1):
            f=e/seg;ww=width*(1-.8*f*f);off=side*math.sin(ph+f*4)*wave*L*.16*f
            V.append(pt+off-side*ww);V.append(pt+off+side*ww)
            for _ in(0,1):C.append(h*(.55+.45*f));src.append((i,q))
            dd=d+np.array([0,0,-.35])*f*(0 if top else 1);dd/=np.linalg.norm(dd);pt=pt+dd*L/seg
            if e<seg:a=st+e*2;F.append((a,a+1,a+3,a+2))
    m=bpy.data.meshes.new(name);m.from_pydata([tuple(v) for v in V],[],F);ob=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(ob)
    ca=m.color_attributes.new('Color','FLOAT_COLOR','POINT')
    for i,c in enumerate(C):ca.data[i].color=(*c,1)
    ob.data.materials.append(strandmat());m.shade_smooth()
    # normals point away from the face so the beard shades as one soft mass
    nn=np.array([sum(nr[i[j]]*q[j] for j in range(3)) for i,q in src]);m.normals_split_custom_set_from_vertices([tuple(x/np.linalg.norm(x)) for x in nn])
    gs={};names={g.index:g.name for g in b.vertex_groups};bones=set(x.name for x in o['rig'].data.bones)
    for idx,(i,q) in enumerate(src):
        for j in range(3):
            for g in me.vertices[i[j]].groups:
                nm=names[g.group]
                if nm in bones and g.weight*q[j]>.01:
                    vg=gs.get(nm) or gs.setdefault(nm,ob.vertex_groups.new(name=nm));vg.add([idx],g.weight*q[j],'ADD')
    ob.parent=o['rig'];md=ob.modifiers.new('Armature','ARMATURE');md.object=o['rig']
    ob['src']=0;STR[ob.name]=src;return ob
STR={}
def hexlin(h):
    h=h.lstrip('#');r=[int(h[i:i+2],16)/255 for i in(0,2,4)];return [(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in r]
def mixed(b):
    kb=b.data.shape_keys.key_blocks;n=len(b.data.vertices);a=np.empty(n*3);kb[0].data.foreach_get('co',a);r=a.copy();t=np.empty(n*3)
    for k in kb[1:]:
        if k.value and not k.mute:k.data.foreach_get('co',t);r+=(t-a)*k.value
    return r.reshape(-1,3)
def normals(co,me):
    n=np.zeros_like(co)
    T=np.array([t.vertices[:] for t in me.loop_triangles]);c=np.cross(co[T[:,1]]-co[T[:,0]],co[T[:,2]]-co[T[:,0]])
    for j in range(3):np.add.at(n,T[:,j],c)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def strandmat():
    m=bpy.data.materials.get('strand')
    if m:return m
    m=bpy.data.materials.new('strand');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Color';t.links.new(a.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.55;return m
