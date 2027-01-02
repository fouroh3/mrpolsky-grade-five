import sys;sys.path.insert(0,'/tmp/v')
from kit import *
import time;T0=time.time();WALL=2.05;TH=.68
bpy.ops.wm.open_mainfile(filepath='/tmp/v/room1.blend')
O=bpy.data.objects
def top(o):return max((o.matrix_world@Vector(c)).z for c in o.bound_box)
cab=O['GothicCabinet_01'];print('cab',[(round(v[0],2),round(v[1],2)) for v in cab.bound_box])
for n in('book_encyclopedia_set_01','marble_bust_01','vintage_oil_lamp'):O[n].location.z=top(cab)
# the frame turned on its side and opened out to fit the map
fr=O['fancy_picture_frame_02'];me=fr.data;ci=[i for i,m in enumerate(me.materials) if 'canvas' in m.name][0]
cv=[me.vertices[i].co for p in me.polygons if p.material_index==ci for i in p.vertices];cw=max(v.x for v in cv)-min(v.x for v in cv);chh=max(v.z for v in cv)-min(v.z for v in cv);yf=sum(v.y for v in cv)/len(cv);print('canvas',cw,chh,yf)
sel(fr);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='DESELECT');fr.active_material_index=ci;bpy.ops.object.material_slot_select();bpy.ops.mesh.delete(type='FACE');bpy.ops.object.mode_set(mode='OBJECT')
MW,MH=2.55,1.76
# keep the corners whole, stretch only the straight sides
k=2.1
for v in fr.data.vertices:
    x,y,z=v.co;X,Z=z*k,-x*k;ex=MW/2-chh*k/2;ez=MH/2-cw*k/2
    fx=min(1,max(-1,X/(chh*k*.28)));fz=min(1,max(-1,Z/(cw*k*.28)));v.co=(X+ex*fx,y*k,Z+ez*fz)
fr.data.update();fr.data.shade_smooth();fr.location=(0,WALL-.01,2.36);fr.name='frame'
mp=mesh('map',[(-MW/2-.02,0,-MH/2-.02),(MW/2+.02,0,-MH/2-.02),(MW/2+.02,0,MH/2+.02),(-MW/2-.02,0,MH/2+.02)],[(0,1,2,3)],pbr('mapm',tint='#e9d9b2',rough=.7));mp.location=(0,WALL-.05,2.36)
u=mp.data.uv_layers.new(name='UVMap')
for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[i].uv=c
# candlesticks: two of the three-armed ones on the table
cn=O['brass_candleholders']
import bmesh
def island(o,x0,x1,name):
    n=o.copy();n.data=o.data.copy();link(n);n.name=name;sel(n);me=n.data
    me.polygons.foreach_set('select',np.zeros(len(me.polygons),bool));me.edges.foreach_set('select',np.zeros(len(me.edges),bool));me.vertices.foreach_set('select',np.array([not(x0<=v.co.x<x1) for v in me.vertices]));bpy.ops.object.mode_set(mode='EDIT');bpy.context.tool_settings.mesh_select_mode=(True,False,False);bpy.ops.mesh.delete(type='VERT');bpy.ops.object.mode_set(mode='OBJECT')
    c=np.array([v.co[:] for v in n.data.vertices]);m=(c.min(0)+c.max(0))/2
    for v in n.data.vertices:v.co.x-=m[0];v.co.y-=m[1];v.co.z-=c[:,2].min()
    print(name,c.max(0)-c.min(0),len(n.data.polygons));return n
xs=np.sort(np.array([v.co.x for v in cn.data.vertices]));g=np.diff(xs);ii=np.argsort(-g)[:3];print('gaps',[(round(xs[i],3),round(xs[i+1],3)) for i in sorted(ii)])
cuts=[-.24,.163];A=island(cn,-9,cuts[0],'c1');B=island(cn,cuts[0],cuts[1],'c3');C=island(cn,cuts[1],9,'c9');bpy.data.objects.remove(cn)
L=sorted([A,B,C],key=lambda o:o.dimensions.z);bpy.context.view_layer.update();L=sorted([A,B,C],key=lambda o:o.dimensions.z)
s1,s3,s9=L;s1.name='stick1';s3.name='stick3';s9.name='stick9'
s1.location=(-.24,.02,TH);d=s1.copy();link(d);d.location=(.24,.02,TH);d.name='stick1b'
bpy.data.objects.remove(s9);s3.location=(1.98-.1,WALL-.27,top(cab));bpy.data.objects.remove(O['book_encyclopedia_set_01'].id_data) if 0 else None
gc=O['vintage_grandfather_clock_01'];print('clock',[(m.name,m.surface_render_method if hasattr(m,'surface_render_method') else '') for m in gc.data.materials])
def dropmat(o,w):
    i=[k for k,m in enumerate(o.data.materials) if w in m.name]
    if not i:return
    sel(o);me=o.data;me.vertices.foreach_set('select',np.zeros(len(me.vertices),bool));me.edges.foreach_set('select',np.zeros(len(me.edges),bool));o.data.polygons.foreach_set('select',np.array([p.material_index in i for p in o.data.polygons]));bpy.ops.object.mode_set(mode='EDIT');bpy.context.tool_settings.mesh_select_mode=(False,False,True);bpy.ops.mesh.delete(type='FACE');bpy.ops.object.mode_set(mode='OBJECT')
dropmat(gc,'glass')
# lights
world('#8ea0b8',.25)
for s in(-1,1):area((s*2.95,WALL-.28,2.2),(s*1.2,-1.2,.4),1.0,2.3,120,'#e3ebff')
area((0,-2.5,4.1),(0,0,.6),4.5,2.5,150,'#ffe2c0')
for o in(d,s1):point((o.location.x,o.location.y,TH+o.dimensions.z+.02),5,'#ff9d4a',.02)
point((2.28,WALL-.3,top(cab)+.35),7,'#ffb060',.06)
ch=O['GreenChair_01'];ch.location=(1.95,-.9,0);ch.rotation_euler=(0,0,math.radians(-120))
bpy.ops.wm.save_as_mainfile(filepath='/tmp/v/room2.blend')
if "--draft" in sys.argv:cycles(24,(1200,675));snap('/tmp/v/r1.png',(0,-4.3,2.0),(0,.3,1.15),32);print(time.time()-T0)
