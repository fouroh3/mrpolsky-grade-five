import sys;sys.path.insert(0,'/tmp/v')
from kit import *
import time;T0=time.time();Q=int(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else 32
bpy.ops.wm.open_mainfile(filepath='/tmp/v/room2.blend');O=bpy.data.objects
OUT='/tmp/v/rt/conf/';os.makedirs(OUT,exist_ok=True)
ch=O['GreenChair_01'];ch.hide_render=True
ms=[o for o in O if o.type=='MESH'];props=['vintage_grandfather_clock_01','GothicCabinet_01','book_encyclopedia_set_01','marble_bust_01','vintage_oil_lamp','stick1','stick1b','stick3','frame'];table=[o for o in ms if o.name.split('.')[0] in('tb','top','trim') or o.location.length<1.2 and o.name.startswith(('lathe','box')) and abs(o.location.y)<.5]
rug=[o for o in ms if o.data.materials and o.data.materials[0].name=='rug'];table=[o for o in table if o not in rug];dr=[o for o in ms if o.name.startswith('drape')];mp=O['map'];rug=[o for o in ms if o.data.materials and o.data.materials[0].name=='rug']
skip=set(props)|{o.name for o in table+dr+rug}|{'map',ch.name}
skyo=[o for o in ms if o.data.materials and o.data.materials[0].name=='sky'];skip|={o.name for o in skyo}
N=lambda L:[o.name for o in L]
G={'shell':[o.name for o in ms if o.name not in skip and not(o.data.materials and o.data.materials[0].name=='sash')],'table':N(table),'drapes':N(dr),'sky':N(skyo),'sash':[o.name for o in ms if o.data.materials and o.data.materials[0].name=='sash'],'props':props};rn=rug[0].name
J={k:join([O[n] for n in v],k) for k,v in G.items()};rg=O[rn];rg.name='rug';shell,tab,drp,sk,pr,ss=(J[k] for k in('shell','table','drapes','sky','props','sash'));mp=O['map']
sash=[o for o in []]
for m in bpy.data.materials:
    if m.use_nodes and m.node_tree.nodes.get('Principled BSDF'):
        i=m.node_tree.nodes['Principled BSDF'].inputs['Metallic'];m['mt']=i.default_value
        for l in list(i.links):m['ml']=l.from_node.name+'|'+l.from_socket.name;m.node_tree.links.remove(l)
        i.default_value=0
def metals():
    for m in bpy.data.materials:
        if 'mt' in m:
            t=m.node_tree;i=t.nodes['Principled BSDF'].inputs['Metallic'];i.default_value=m['mt']
            if 'ml' in m:a,b=m['ml'].split('|');t.links.new(t.nodes[a].outputs[b],i)
cycles(Q);s=bpy.context.scene
k=sys.argv[sys.argv.index('--')+2]
if k=='shell':lmuv(shell,.0015);bakelm(shell,OUT+'lm-shell.jpg',2048,Q)
if k=='rest':
    for o,z in((tab,1024),(rg,512)):lmuv(o,.004);bakelm(o,OUT+'lm-'+o.name+'.jpg',z,Q*2)
if k=='vc':
    for o in(drp,pr,mp,ss):bakevc(o,Q*4)
if k=='pano':pano(OUT+'env.hdr',(0,-.1,1.25),512,Q*4)
if k in('shell','rest','vc'):
    metals()
    glb('/tmp/v/rt/conf/raw-'+k+'.glb',{'shell':[shell,sk],'rest':[tab,rg],'vc':[drp,pr,mp,ss]}[k],82,vc=k=='vc')
if k=='chair':
    ch=O['GreenChair_01'];ch.hide_render=False;ch.location=(0,0,0);ch.rotation_euler=(0,0,0)
    for o in list(O):
        if o!=ch and o.type in('MESH','LIGHT'):O.remove(o)
    world('#ffffff',1);bakevc(ch,Q*4);ch.name='chair';metals();glb('/tmp/v/rt/conf/raw-chair.glb',[ch],82)
print(k,time.time()-T0)
