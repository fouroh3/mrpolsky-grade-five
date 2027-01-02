import sys;sys.path.insert(0,'/tmp/v')
from hair import *
import bmesh,json
from mathutils.kdtree import KDTree
EXP={'blink':{'eye-left-closure':1,'eye-right-closure':1},'smile':{'mouth-corner-puller':.75,'eye-left-slit':.25,'eye-right-slit':.25},'open':{'mouth-open':.55},'brow':{'eyebrows-left-up':.8,'eyebrows-right-up':.8},'frown':{'mouth-depression':.7,'eyebrows-left-down':.7,'eyebrows-right-down':.7}}
def deltas(o):
    b=o['body'];me=b.data;n=len(me.vertices);kb=me.shape_keys.key_blocks;B=np.empty(n*3);kb[0].data.foreach_get('co',B);out={}
    for k,q in EXP.items():
        D=np.zeros(n*3)
        for t,w in q.items():
            f=SRC+'targets/expression/units/caucasian/'+t+'.target.gz';s=TS.load_target(b,f,weight=0,name='x_'+t);a=np.empty(n*3);s.data.foreach_get('co',a);D+=(a-B)*w;b.shape_key_remove(s)
        out[k]=D.reshape(-1,3)
    return out
def freeze(ob,co=None,D=None):
    """drop the shape keys, keep the final shape, then add the face movements"""
    me=ob.data
    if me.shape_keys:ob.shape_key_clear()
    if co is not None:me.vertices.foreach_set('co',co.ravel())
    if D:
        ob.shape_key_add(name='Basis')
        for k,d in D.items():
            if np.abs(d).max()<1e-5:continue
            s=ob.shape_key_add(name=k);c=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',c);s.data.foreach_set('co',c+d.ravel());s.value=0
    me.update()
def near(ob,cur,D,k=3):
    t=KDTree(13380)
    for i in range(13380):t.insert(Vector(cur[i]),i)
    t.balance();R={a:np.zeros((len(ob.data.vertices),3)) for a in D}
    for v in ob.data.vertices:
        h=t.find_n(v.co,k);w=np.array([1/(x[2]+1e-4) for x in h]);w/=w.sum()
        for a in D:R[a][v.index]=sum(D[a][h[j][1]]*w[j] for j in range(len(h)))
    return R
def parts(ob):
    bm=bmesh.new();bm.from_mesh(ob.data);bm.verts.ensure_lookup_table();lab=[-1]*len(bm.verts);P=[]
    for v in bm.verts:
        if lab[v.index]>=0:continue
        st=[v];lab[v.index]=len(P);g=[]
        while st:
            x=st.pop();g.append(x.index)
            for e in x.link_edges:
                y=e.other_vert(x)
                if lab[y.index]<0:lab[y.index]=len(P);st.append(y)
        P.append(g)
    bm.free();return P,lab
def flat(name,color,rough=.8,metal=0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*hexlin(color),1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
def assign(ob,fn):
    """fn(part vertices array)->material"""
    P,lab=parts(ob);me=ob.data;co=np.array([v.co[:] for v in me.vertices]);M=[];me.materials.clear();idx={}
    for g in P:
        m=fn(co[g],len(g));
        if m.name not in idx:idx[m.name]=len(me.materials);me.materials.append(m)
        M.append(idx[m.name])
    for p in me.polygons:p.material_index=M[lab[p.vertices[0]]]
def decimate(ob,r):
    if r>=1:return
    bpy.context.view_layer.objects.active=ob;m=ob.modifiers.new('d','DECIMATE');m.ratio=r
    while ob.modifiers[0]!=m:bpy.ops.object.modifier_move_up(modifier='d')
    bpy.ops.object.modifier_apply(modifier='d')
def sel(*obs):
    bpy.ops.object.select_all(action='DESELECT')
    for x in obs:x.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
def skin_atlas(o,size,keep,c={}):
    """keep only the skin that shows, give it its own picture, and paint the hair shadow in"""
    b=o['body'];me=b.data;gi={g.name:g.index for g in b.vertex_groups};dele=set()
    bones={gi[n] for n in gi if n in('head','neck_01') or n.startswith(('hand_','index_','middle_','ring_','pinky_','thumb_'))}
    nz=o['rig'].data.bones['neck_01'].head_local.z
    for v in me.vertices:
        w=1 if v.co.z>nz-.045 and abs(v.co.x)<.1 else sum(g.weight for g in v.groups if g.group in bones)
        if v.index>=13380 or w<keep:dele.add(v.index)
    for md in list(b.modifiers):
        if md.type=='MASK':b.modifiers.remove(md)
    sel(b);me.vertices.foreach_set('select',np.array([i in dele for i in range(len(me.vertices))]));me.edges.foreach_set('select',np.zeros(len(me.edges),bool));me.polygons.foreach_set('select',np.zeros(len(me.polygons),bool))
    bpy.ops.object.mode_set(mode='EDIT');bpy.context.tool_settings.mesh_select_mode=(True,False,False);bpy.ops.mesh.delete(type='VERT');bpy.ops.object.mode_set(mode='OBJECT')
    old=me.uv_layers[0].name;nu=me.uv_layers.new(name='atlas');me.uv_layers.active=nu;nu.active_render=False
    sel(b);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale()
    bpy.ops.object.mode_set(mode='OBJECT')
    # the face gets more of the picture than the hands
    me=b.data;U=me.uv_layers['atlas'].uv;n=len(me.loops);a=np.empty(n*2,np.float32);U.foreach_get('vector',a);a=a.reshape(-1,2);li=np.empty(n,np.int32);me.loops.foreach_get('vertex_index',li);zz=np.array([v.co.z for v in me.vertices]);a[zz[li]>1.3]*=2.4;U.foreach_set('vector',a.ravel())
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(margin=.008);bpy.ops.object.mode_set(mode='OBJECT')
    me=b.data;im=bpy.data.images.new('skin',size,size);m=me.materials[0];t=m.node_tree;p=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0]
    u=t.nodes.new('ShaderNodeUVMap');u.uv_map=old
    for n in t.nodes:
        if n.type=='TEX_IMAGE':t.links.new(u.outputs[0],n.inputs[0])
    e=t.nodes.new('ShaderNodeEmission');src=p.inputs['Base Color'].links[0].from_socket;t.links.new(src,e.inputs[0]);out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];t.links.new(e.outputs[0],out.inputs[0])
    ti=t.nodes.new('ShaderNodeTexImage');ti.image=im;t.nodes.active=ti
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=4;s.render.bake.margin=12
    bpy.ops.object.bake(type='EMIT')
    a=np.empty(size*size*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(-1,4);tn=c.get('tone',(.95,.87,.81))
    if tn:a[:,:3]*=np.array(tn)
    im.pixels.foreach_set(a.ravel());im.update();im.pack()
    nm=bpy.data.materials.new('skin');nm.use_nodes=True;t=nm.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.52;ti=t.nodes.new('ShaderNodeTexImage');ti.image=im;t.links.new(ti.outputs[0],p.inputs['Base Color'])
    me.materials.clear();me.materials.append(nm);me.uv_layers.remove(me.uv_layers[old])
    for c in list(me.color_attributes):me.color_attributes.remove(c)
    me.shade_smooth()
def suit(o,w,c):
    ob=o[w]
    def f(co,n):
        z0,z1=co[:,2].min(),co[:,2].max()
        if n>3000:return flat('coat',c['coat'],.9)
        if z0<.3:return flat('trousers',c.get('trousers',c['coat']),.9)
        if n>700 and z1>1.4:return flat('shirt',c.get('shirt','#ece6d8'),.8)
        if z0>1.4:return flat('tie',c.get('tie','#1c1c22'),.5)
        return flat('button',c.get('button','#3a2c20'),.35)
    assign(ob,f)
def vest(ob,c):
    me=ob.data;v=flat('vest',c['vest'],.7);me.materials.append(v);vi=len(me.materials)-1;si=[i for i,m in enumerate(me.materials) if m.name=='shirt'][0];zn=c.get('vneck',1.3)
    sel(ob);bpy.ops.object.mode_set(mode='EDIT');bpy.context.tool_settings.mesh_select_mode=(False,False,True)
    for s in(-1,1):
        bpy.ops.mesh.select_all(action='DESELECT');ob.active_material_index=si;bpy.ops.object.material_slot_select()
        bpy.ops.mesh.bisect(plane_co=(0,0,zn),plane_no=Vector((-s*1.25,0,1)).normalized())
    bpy.ops.object.mode_set(mode='OBJECT');me=ob.data
    for p in me.polygons:
        if p.material_index==si and p.center.z<zn+abs(p.center.x)*1.25:p.material_index=vi
def build(c,out,hairN=2900,beardN=2100):
    clear()
    for m in list(bpy.data.materials):bpy.data.materials.remove(m)
    c=dict(c)
    if c.get('glasses'):c['wear']=c['wear']+[c['glasses']]
    o=human(c);b=o['body'];cur=mixed(b);D=deltas(o)
    made=[]
    WARM=D['smile']*c.get('warm',.35)+D['brow']*c.get('lift',.35)
    if c.get('beard'):made.append(beard(o,c['beard'],c['haircol'],n=beardN,width=.00095 if beardN<4000 else .00045,length=c.get('blen',.03),grey=c.get('grey',.08)))
    sf=None
    if c.get('comb'):
        h,sf=combed(o,c['haircol'],c['comb'],n=hairN,width=.0014 if hairN<6000 else .0006,bald=c.get('bald',0),grey=c.get('grey',.05));made.append(h)
    if c.get('comb') in('bun','plaits'):made.append(coil(o,c['haircol'],c['comb']))
    tint(o,c.get('beard'),c['haircol'],hair=bool(c.get('comb')),scalp=sf)
    for s in made:
        src=STR[s.name];DD={k:np.array([(D[k][i]*q[:,None]).sum(0) for i,q in src]) for k in D} if 'scalp' not in s else None
        if DD:
            a=np.array([v.co[:] for v in s.data.vertices])+np.array([(WARM[i]*q[:,None]).sum(0) for i,q in src]);freeze(s,a,DD)
    for k in('lash','brow'):
        R=near(o[k],cur,dict(D,rest=WARM));w=R.pop('rest');freeze(o[k],np.array([v.co[:] for v in o[k].data.vertices])+w,R)
    for k in('lash','brow'):
        o[k].data.materials[0].name=k
    if c.get('suit'):suit(o,c['suit'],c)
    rest=D['smile']*c.get('warm',.35)+D['brow']*c.get('lift',.35)
    cur=cur+rest;freeze(b,cur,D);skin_atlas(o,1024,.35,c)
    if c.get('sweater'):
        ob=o[c['sweater']];ob.data.materials.clear();ob.data.materials.append(flat('knit',c['sweatcol'],.95));decimate(ob,1)
        if 'toigo_wool_pants' in o:ob=o['toigo_wool_pants'];ob.data.materials.clear();ob.data.materials.append(flat('trousers',c.get('trousers','#2b2a2c'),.9));decimate(ob,.5)
    if c.get('glasses'):
        g=o[c['glasses']]
    for w in('shoes03',):
        if w in o:ob=o[w];ob.data.materials.clear();ob.data.materials.append(flat('shoe','#17120f',.35));decimate(ob,.3)
    if 'after' in c:c['after'](o)
    decimate(o['teeth'],.25)
    if c.get('suit'):
        decimate(o[c['suit']],.55)
        if c.get('vest'):vest(o[c['suit']],c)
    o['hairs']=made;return o
def pose(rig,P):
    """P: bone -> direction (armature space) and optional roll direction for the bone's own x axis"""
    bpy.context.view_layer.update()
    relax(rig)
    for bn in [x.name for x in rig.data.bones]:
        if bn not in P:continue
        pb=rig.pose.bones[bn];d=P[bn];M=pb.matrix.copy();R=M.to_3x3()
        if isinstance(d,dict):# turn in armature axes, degrees
            q=Quaternion((0,0,1),math.radians(d.get('z',0)))@Quaternion((0,1,0),math.radians(d.get('y',0)))@Quaternion((1,0,0),math.radians(d.get('x',0)));R=q.to_matrix()@R
        else:
            y=R@Vector((0,1,0));q=y.rotation_difference(Vector(d[:3]).normalized());R=q.to_matrix()@R
            if len(d)>3:R=Quaternion(Vector(d[:3]).normalized(),math.radians(d[3])).to_matrix()@R
        N=R.to_4x4();N.translation=M.translation;pb.matrix=N;bpy.context.view_layer.update()
def relax(rig,a=.3):
    for b in rig.pose.bones:
        if b.name.startswith(('index','middle','ring','pinky')):b.rotation_quaternion=Quaternion((1,0,0),a*(.5 if '_01_' in b.name else 1)*(1.25 if b.name.startswith(('ring','pinky')) else 1))
def readpose(rig):bpy.context.view_layer.update();return {b.name:[round(x,4) for x in b.matrix_basis.to_quaternion()] for b in rig.pose.bones if abs(b.matrix_basis.to_quaternion().w)<.99999}
def resetpose(rig):
    for b in rig.pose.bones:b.matrix_basis.identity()
    bpy.context.view_layer.update()

def export(o,path,poses):
    r=o['rig'];resetpose(r);b=o['body'];Q={}
    for k,P in poses.items():resetpose(r);pose(r,P);Q[k]=readpose(r)
    resetpose(r)
    for n,ob in o.items():
        if getattr(ob,'type',None)=='MESH':ob.name=n
    for ob in o['hairs']:
        ob.name='hair' if 'scalp' in ob else 'beard'
    for x in bpy.data.objects:
        for k in list(x.keys()):
            try:del x[k]
            except Exception:pass
    for im in bpy.data.images:
        if im.name!='skin' and im.size[0]>300:
            w=512 if 'eye' in im.name.lower() and 'brow' not in im.name.lower() and 'lash' not in im.name.lower() else 256;im.scale(w,max(1,int(im.size[1]*w/im.size[0])))
    r['poses']=json.dumps(Q)
    sel(r,*[x for x in bpy.data.objects if x.type=='MESH'])
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_animations=False,export_morph=True,export_morph_normal=False,export_skins=True,export_extras=True,export_vertex_color='ACTIVE',export_image_format='WEBP',export_image_quality=82,export_tangents=False)
