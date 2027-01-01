import bpy,math,os,sys,random,json
import numpy as np
from mathutils import Vector,Matrix,Euler
PH='/tmp/v/ph/'
bpy.ops.preferences.addon_enable(module='cycles')
def lin(h):
    h=h.lstrip('#');r=[int(h[i:i+2],16)/255 for i in(0,2,4)];return [(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in r]
def wipe():
    for c in(bpy.data.objects,bpy.data.meshes,bpy.data.materials,bpy.data.images):
        for o in list(c):
            try:c.remove(o)
            except Exception:pass
def link(o):bpy.context.scene.collection.objects.link(o);return o
def img(f,data=False):
    i=bpy.data.images.load(f,check_existing=True)
    if data:i.colorspace_settings.name='Non-Color'
    return i
def pbr(name,tex=None,tint=None,rough=.6,metal=0,nor=1,roughmap=False,mult=1,emit=None,gray=False):
    """a material from a Poly Haven texture set, tinted if asked. Picture textures are prepared with PIL so they export as they are."""
    m=bpy.data.materials.get(name)
    if m:return m
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    if tint and not tex:p.inputs['Base Color'].default_value=(*lin(tint),1)
    if emit:p.inputs['Emission Color'].default_value=(*lin(emit[0]),1);p.inputs['Emission Strength'].default_value=emit[1]
    if tex:
        d=PH+tex+'/' if '/' not in tex else tex;f=d+'diff.jpg'
        if tint or gray or mult!=1:f=retint(f,tint,name,mult)
        u=t.nodes.new('ShaderNodeUVMap');u.uv_map='UVMap'
        a=t.nodes.new('ShaderNodeTexImage');a.image=img(f);t.links.new(u.outputs[0],a.inputs[0]);t.links.new(a.outputs[0],p.inputs['Base Color'])
        if nor and os.path.exists(d+'nor.jpg'):
            n=t.nodes.new('ShaderNodeTexImage');n.image=img(d+'nor.jpg',1);t.links.new(u.outputs[0],n.inputs[0]);k=t.nodes.new('ShaderNodeNormalMap');k.inputs[0].default_value=nor;k.uv_map='UVMap';t.links.new(n.outputs[0],k.inputs[1]);t.links.new(k.outputs[0],p.inputs['Normal'])
        if roughmap and os.path.exists(d+'rough.jpg'):
            n=t.nodes.new('ShaderNodeTexImage');n.image=img(d+'rough.jpg',1);t.links.new(u.outputs[0],n.inputs[0]);t.links.new(n.outputs[0],p.inputs['Roughness'])
    return m
def retint(f,tint,name,mult=1):
    from PIL import Image
    a=np.asarray(Image.open(f).convert('RGB')).astype(float)/255;l=a@np.array([.3,.59,.11]);
    if tint:
        c=np.array([int(tint.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)]);k=(l/l.mean())[...,None]**.9;a=np.clip(c*k*mult,0,1)
    else:a=np.clip(a*mult,0,1)
    o='/tmp/v/tmp/';os.makedirs(o,exist_ok=True);o+=name+'_diff.jpg';Image.fromarray((a*255).astype('uint8')).save(o,quality=93);return o
def sel(*obs):
    bpy.ops.object.select_all(action='DESELECT')
    for x in obs:x.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
def boxuv(ob,size=1,rot=False):
    """metres per repeat, mapped from the side each face looks to"""
    me=ob.data;u=me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap');M=ob.matrix_world;R=M.to_3x3()
    for p in me.polygons:
        n=R@p.normal;a=max(range(3),key=lambda i:abs(n[i]))
        for li in p.loop_indices:
            c=M@me.vertices[me.loops[li].vertex_index].co;q=(c.y,c.z) if a==0 else (c.x,c.z) if a==1 else (c.x,c.y)
            if rot:q=(q[1],q[0])
            u.data[li].uv=(q[0]/size,q[1]/size)
def mesh(name,V,F,m=None,smooth=False):
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.update();o=link(bpy.data.objects.new(name,me))
    if m:me.materials.append(m)
    if smooth:me.shade_smooth()
    return o
def box(w,d,h,x,y,z,m,bevel=.004,uv=1,seg=2,rot=False,r=(0,0,0),name='box'):
    """centre at x,y; z is the centre height"""
    X,Y,Z=w/2,d/2,h/2;o=mesh(name,[(-X,-Y,-Z),(X,-Y,-Z),(X,Y,-Z),(-X,Y,-Z),(-X,-Y,Z),(X,-Y,Z),(X,Y,Z),(-X,Y,Z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m);o.location=(x,y,z);o.rotation_euler=r
    bpy.context.view_layer.update()
    if bevel:bev(o,bevel,seg)
    boxuv(o,uv,rot);return o
def bev(o,w,seg=2,ang=40):
    sel(o);b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=math.radians(ang);b.harden_normals=True;o.data.shade_smooth();bpy.ops.object.modifier_apply(modifier='b')
def lathe(P,m,x=0,y=0,z=0,n=48,sx=1,sy=1,uv=.5,name='lathe',ang=35):
    V=[];F=[]
    for r,h in P:
        for i in range(n):a=i/n*2*math.pi;V.append((r*math.cos(a)*sx,r*math.sin(a)*sy,h))
    for j in range(len(P)-1):
        for i in range(n):k=(i+1)%n;F.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    o=mesh(name,V,F,m);o.location=(x,y,z);me=o.data;u=me.uv_layers.new(name='UVMap');L=[0]
    for a,b in zip(P,P[1:]):L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    R=max(p[0] for p in P)*max(sx,sy)
    for pi,p in enumerate(me.polygons):
        j,i=divmod(pi,n)
        for li,(a,b) in zip(p.loop_indices,((i,j),(i+1,j),(i+1,j+1),(i,j+1))):u.data[li].uv=(a/n*2*math.pi*R/uv,L[b]/uv)
    me.shade_smooth();autosmooth(o,ang);return o
def autosmooth(o,ang=35):
    sel(o);bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang))
def sweep(profile,path,m,uv=.5,closed=False,name='mould'):
    """profile [(out,up)], path [(x,y,nx,ny)] with the outward side"""
    V=[];F=[];n=len(profile)
    for(x,y,a,b)in path:
        for(o,u)in profile:V.append((x+a*o,y+b*o,u))
    k=len(path)
    for j in range(k if closed else k-1):
        for i in range(n-1):q=(j+1)%k;F.append((j*n+i,q*n+i,q*n+i+1,j*n+i+1))
    o=mesh(name,V,F,m);sel(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT');autosmooth(o,30);boxuv(o,uv);return o
def model(n,loc=(0,0,0),rot=0,scale=1,keep=None,ratio=1,name=None):
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=PH+n+'/'+n+'.gltf');new=[o for o in bpy.data.objects if o not in before];M=[o for o in new if o.type=='MESH']
    if keep:
        for o in M:
            if not keep(o):bpy.data.objects.remove(o)
        M=[o for o in new if o.name in bpy.data.objects and o.type=='MESH'] if False else [o for o in bpy.data.objects if o not in before and o.type=='MESH']
    for o in M:
        mw=o.matrix_world.copy();o.parent=None;o.matrix_world=mw
    for o in [o for o in bpy.data.objects if o not in before and o.type!='MESH']:bpy.data.objects.remove(o)
    sel(*M);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if len(M)>1:bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active;o.name=name or n
    if ratio<1:
        d=o.modifiers.new('d','DECIMATE');d.ratio=ratio;bpy.ops.object.modifier_apply(modifier='d')
    u=o.data.uv_layers
    if u:u[0].name='UVMap'
    o.location=loc;o.rotation_euler=(0,0,math.radians(rot));o.scale=(scale,)*3 if not isinstance(scale,tuple) else scale;bpy.context.view_layer.update();return o
def join(L,name):
    for o in L:
        if o.data.users>1:o.data=o.data.copy()
    sel(*L);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.join();o=bpy.context.view_layer.objects.active;o.name=name;o.data.name=name;return o
def area(loc,to,w,h,e,col='#ffffff'):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=lin(col);o=link(bpy.data.objects.new('a',l));o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def point(loc,e,col='#ffb26a',r=.05):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(col);l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=loc;return o
def spot(loc,to,e,col,ang=60,blend=.7,r=.2):
    l=bpy.data.lights.new('s','SPOT');l.energy=e;l.color=lin(col);l.spot_size=math.radians(ang);l.spot_blend=blend;l.shadow_soft_size=r;o=link(bpy.data.objects.new('s',l));o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def world(col='#8090a8',s=.3,hdr=None,rot=0):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[1].default_value=s;b.inputs[0].default_value=(*lin(col),1)
    if hdr:
        t=w.node_tree;e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(PH+hdr+'/'+hdr+'.hdr');t.links.new(e.outputs[0],b.inputs[0]);c=t.nodes.new('ShaderNodeTexCoord');m=t.nodes.new('ShaderNodeMapping');m.inputs[2].default_value[2]=math.radians(rot);t.links.new(c.outputs[0],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0])
def cycles(n=64,res=(960,540)):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=n;s.cycles.use_denoising=True;s.render.resolution_x,s.render.resolution_y=res;s.view_settings.view_transform='Standard';s.cycles.max_bounces=6;s.render.image_settings.file_format='PNG';return s
def snap(f,loc,to,lens=40,ev=0):
    s=bpy.context.scene;c=s.camera or link(bpy.data.objects.new('cam',bpy.data.cameras.new('cam')));s.camera=c;c.data.type='PERSP';c.data.lens=lens;c.location=loc;c.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.view_settings.exposure=ev;s.render.filepath=f;bpy.ops.render.render(write_still=True)
def pano(f,loc,w=512,n=64):
    """an all-round picture of the finished room, used for reflections and soft light on everything that moves"""
    s=bpy.context.scene;c=s.camera or link(bpy.data.objects.new('cam',bpy.data.cameras.new('cam')));s.camera=c;c.data.type='PANO';c.data.panorama_type='EQUIRECTANGULAR';c.location=loc;c.rotation_euler=(math.pi/2,0,0);s.cycles.samples=n;s.render.resolution_x,s.render.resolution_y=w,w//2;s.render.image_settings.file_format='HDR';s.view_settings.exposure=0;s.render.filepath=f;bpy.ops.render.render(write_still=True);s.render.image_settings.file_format='PNG';c.data.type='PERSP'
def lmuv(o,margin=.003,angle=66):
    u=o.data.uv_layers.get('lm') or o.data.uv_layers.new(name='lm');o.data.uv_layers.active=u;sel(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(angle),island_margin=margin);bpy.ops.object.mode_set(mode='OBJECT')
def bakelm(o,f,size=1024,n=96,scale=.5):
    """soft light on a big surface, saved as a picture. scale keeps bright spots from clipping"""
    im=bpy.data.images.new('lm_'+o.name,size,size,float_buffer=True);im.colorspace_settings.name='Linear Rec.709'
    for m in o.data.materials:
        t=m.node_tree;k=t.nodes.get('BAKE') or t.nodes.new('ShaderNodeTexImage');k.name='BAKE';k.image=im;t.nodes.active=k
        for q in t.nodes:q.select=q==k
    o.data.uv_layers.active=o.data.uv_layers['lm'];s=bpy.context.scene;s.cycles.samples=n;s.render.bake.use_pass_color=False;s.render.bake.use_pass_direct=True;s.render.bake.use_pass_indirect=True;s.render.bake.margin=6;sel(o);bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'})
    a=np.empty(size*size*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(size,size,4)[::-1,:,:3]
    from PIL import Image,ImageFilter
    a=np.clip(a*scale,0,1);a=np.where(a<=.0031308,a*12.92,1.055*np.power(np.maximum(a,1e-6),1/2.4)-.055)
    Image.fromarray((a*255+.5).astype('uint8')).save(f,quality=92)
    for m in o.data.materials:m.node_tree.nodes.remove(m.node_tree.nodes['BAKE'])
def bakevc(o,n=64):
    """light on each point of a detailed object"""
    me=o.data;c=me.color_attributes.get('Light') or me.color_attributes.new('Light','FLOAT_COLOR','POINT');me.color_attributes.active_color=c;me.color_attributes.render_color_index=list(me.color_attributes).index(c)
    s=bpy.context.scene;s.cycles.samples=n;s.render.bake.target='VERTEX_COLORS';sel(o);bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'});s.render.bake.target='IMAGE_TEXTURES'
def glb(path,obs,webp=80,size=None,vc=True):
    sel(*obs);bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_apply=True,export_animations=False,export_extras=True,export_image_format='WEBP',export_image_quality=webp,export_vertex_color='ACTIVE' if vc else 'NONE',export_all_vertex_colors=False)
