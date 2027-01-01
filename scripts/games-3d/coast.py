"""Coast to Coast: a silver-roofed church, round bales and a wooden wharf house (planes, boats, houses come from the other sets)"""
import sys;sys.path.insert(0,'/tmp/v')
from fur import *
DR='--draft' in sys.argv;wipe();random.seed(5);bx=bxt
wht=pbr('wht','weathered_planks','#f4f1e8',.7);tin=pbr('tin','corrugated_iron_02','#c6d0d6',.3,.8);stn=pbr('stn','medieval_blocks_05','#a8a196',.9);dr=pbr('dr','wood_shutter','#7a2f22',.6);gls=em('gls','#ffcf86',.55);drk=pbr('drk',None,'#262c34',.5);gold=pbr('gold',None,'#e6b54a',.25,1);hay=furmat('paint',.9)
def prism(w,h,d,x,y,z,m):
    v=[gp(x+a*w/2,y+b*h,z+c*d/2) for c in(-1,1) for a,b in((-1,0),(1,0),(0,1))];o=mesh('pr',v,[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],m);fixn(o);boxuv(o,2.2);return o
def roof(w,h,d,x,y,z,m,t=.12,ov=.35):
    L=[];a=math.atan2(h,w/2);l=math.hypot(w/2,h)+ov
    for s in(-1,1):o=box(l,d+ov*2,t,0,0,0,m,.02,2);o.rotation_euler=(0,s*a,0);o.location=gp(x+s*(l/2)*math.cos(a),y+h-(l/2)*math.sin(a)+t*.5,z);L.append(o)
    bpy.context.view_layer.update();return L
def arch(x,y,z,w,h,ry=0,L=None,m=None):
    """a round-topped window in the plane z (or x if ry)"""
    P=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(a),h-w/2+w/2*math.sin(a)) for a in np.linspace(0,math.pi,10)]
    f=lambda q,d:gp(x+q[0],y+q[1],z+d) if not ry else gp(x+d*ry,y+q[1],z+q[0]);o=mesh('ar',[f(p,.03) for p in P],[tuple(range(len(P)))],m or gls);boxuv(o,1)
    if (o.data.polygons[0].normal.y>0 and not ry) or (ry and o.data.polygons[0].normal.x*ry<0):o.data.flip_normals()
    R=[f(p,.05) for p in P];return [o,tube(R+[R[0]],.05,wht,6),tube([f((0,0),.05),f((0,h),.05)],.025,wht,5)]+[tube([f((-w/2,y_),.05),f((w/2,y_),.05)],.02,wht,5) for y_ in(h*.33,h*.62)]
L=[bx(4.4,5,9.4,0,2.9,0,wht,.03,2),bx(4.7,.8,9.7,0,.4,0,stn,.04,1.4),prism(4.4,2.9,9.4,0,5.4,0,wht)]+roof(4.4,2.9,9.4,0,5.4,0,tin)
L+=[bx(2.9,8.6,2.9,0,4.7,5.4,wht,.03,2),bx(3.1,.8,3.1,0,.4,5.4,stn,.04,1.4),bx(3.3,.28,3.3,0,9.0,5.4,wht,.06),bx(2.2,2.1,2.2,0,10.1,5.4,wht,.03,2),bx(2.6,.22,2.6,0,11.2,5.4,wht,.05)]
L+=[lathe([(1.45,0),(1.2,.35),(.95,1.1),(.5,3.6),(.12,6.0),(0,6.1)],tin,0,0,0,8)];L[-1].rotation_euler=(0,0,math.pi/8);L[-1].location=gp(0,11.3,5.4);L+=[ball(.16,0,17.5,5.4,gold),bx(.09,1.3,.09,0,18.2,5.4,gold,.01),bx(.7,.09,.09,0,18.4,5.4,gold,.01)]
for z in(-3.4,-1.1,1.2):
    for s in(-1,1):L+=arch(s*2.2,2.2,z,1,2.5,s)
L+=arch(0,5.3,6.85,1,2)+arch(0,9.5,6.5,1,1.4,0,None,drk)+arch(0,.85,6.86,1.5,2.9,0,None,dr)+[bx(2.4,.22,1.1,0,.7,7.3,stn,.03),bx(2.9,.22,1.7,0,.45,7.5,stn,.03),bx(3.3,.24,2.3,0,.2,7.7,stn,.03)]
for s in(-1,1):L+=arch(s*1.1,9.5,5.4,1,1.4,s,None,drk)
done(L,'church')
o=lathe([(0,-.8),(.3,-.81),(.6,-.79),(.85,-.81),(1.05,-.77),(1.12,-.66),(1.13,0),(1.12,.66),(1.05,.77),(.85,.81),(.6,.79),(.3,.81),(0,.8)],hay,0,0,0,40);sel(o);q=o.modifiers.new('s','SUBSURF');q.levels=1;q.subdivision_type='SIMPLE';bpy.ops.object.modifier_apply(modifier='s');o.rotation_euler=(0,math.pi/2,0);o.location=gp(0,1.08,0);bpy.context.view_layer.update()
hc=lambda x,y,z,a,b,c:tuple(Vector(lin('#c9a04e')[:3])*(.6+.5*(math.sin(math.hypot(y-1.08,z)*38+math.atan2(z,y-1.08))*.5+.5) if abs(x)>.76 else .7+.5*(noise.noise(Vector((x*9,y*3,z*3)))*.5+.5)));paint(o,hc)
done([o,fur(o,900,.16,.016,lambda *a:'#d8b462',.72,lambda x,y,z:(0,z,-(y-1.08)))],'bale')
pbr('shg','grey_roof_01','#6c7074',.85);L=[bx(5,2.6,3.6,0,2.5,0,pbr('red','weathered_planks','#a5382a',.8),.03,2)];g=[prism(3.6,1.6,5,0,3.8,0,pbr('red'))]+roof(3.6,1.6,5,0,3.8,0,pbr('shg'))
for o in g:o.matrix_world=mathutils.Matrix.Rotation(math.pi/2,4,'Z')@o.matrix_world
L+=g+[bx(7.4,.24,5.6,.2,1.1,.3,pbr('wd','wood_planks_grey','#9a7a5a',.9),.03,1.5)]+[cyl(.13,4.6,x,-.9,z,pbr('wd'),'y',10,.03) for x in(-3.2,-1,1.4,3.6) for z in(-2.2,2.8)]+[bx(.9,1.9,.1,-1,2.2,1.84,wht,.02),bx(.9,.8,.1,1.1,2.7,1.84,gls,.02),bx(1.1,.1,.14,1.1,3.15,1.86,wht,.01),bx(1.1,.1,.14,1.1,2.25,1.86,wht,.01)]
done(L,'wharf')
world('#9fc0d8',.9)
for o in LO:o.hide_render=True
print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO})
if DR:
    plane(90,90,(0,0,0),(0,0,0),pbr('fl',None,'#7f9a5a',.9),5);area((-8,-20,18),(0,0,3),5,5,6000,'#fff0d8')
    for n,x,r in(('church',-5,-.5),('bale',1.2,-.6),('wharf',6,-.3)):o=next(o for o in LO if o.name==n);o.hide_render=False;o.location=gp(x,1.6 if n=='wharf' else 0,0);o.rotation_euler=(0,0,r)
    cycles(20,(1500,900));snap('/tmp/v/r1.png',gp(0,7,26),gp(0,6,0),36,0)
else:bakeset('coast0',[],[],LO,None,20)
