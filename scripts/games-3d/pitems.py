"""Food, games, music and crafts for Party Planner. Same footprint as before, realistic shapes."""
import sys;sys.path.insert(0,'/tmp/v')
from kit import *
import mathutils
wipe();random.seed(8)
def c(n,t,r=.5,m=0,**k):return pbr(n,tint=t,rough=r,metal=m,**k)
card=c('card','#c9a878',.9);crust=c('crust','#c0782e',.75);crust2=c('crust2','#8f4f1b',.8);cheese=c('cheese','#f3c04a',.42);cheese2=c('cheese2','#f8dc8c',.4);sauce=c('sauce','#a8281a',.35);pep=c('pep','#9c2a1c',.38);basil=c('basil','#2f6b2a',.5);bread=c('bread','#e9cf9c',.85);lett=c('lett','#6aa33a',.5);ham=c('ham','#e08f88',.45);tom=c('tom','#c9331f',.25);white=c('white','#f2f0ea',.35);black=c('black','#17161b',.45);rubber=c('rub','#26252b',.8);silver=c('silver','#c9ced4',.22,1);gold=c('gold','#e3b23c',.3,1);pattyM=c('patty','#4b2a19',.8);woodm=pbr('pwood','wood_floor',tint='#c08a50',rough=.45,nor=.4);felt=c('felt','#e9e5db',.95)
red=c('red','#c92a2a',.35);blue=c('blue','#2b78c5',.35);yel=c('yel','#f2b632',.35);grn=c('grn','#3a9a5b',.35);pur=c('pur','#7a46c4',.35);pink=c('pink','#e0558a',.35);tea=c('tea','#2aa7ad',.35);ora=c('ora','#ee7d2b',.35)
IT={}
def gp(x,y,z):return(x,-z,y)
def bx(w,h,d,x,y,z,m,b=.02,seg=3,r=(0,0,0)):return box(w,d,h,x,-z,y,m,min(b,w/2.1,h/2.1,d/2.1),1.0,seg,r=r,rot=True if 0 else False)
def cyl(r,L,x,y,z,m,ax='y',n=32,b=.01,r2=None):
    r2=r if r2 is None else r2;b=min(b,L/2.2,r/2);q=[(0,-L/2),(r-b,-L/2),(r,-L/2+b),(r2,L/2-b),(r2-b,L/2),(0,L/2)];o=lathe(q,m,0,0,0,n,uv=1);o.rotation_euler={'z':(math.pi/2,0,0),'x':(0,math.pi/2,0),'y':(0,0,0)}[ax];o.location=gp(x,y,z);bpy.context.view_layer.update();return o
def ball(r,x,y,z,m,s=(1,1,1),sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=gp(x,y,z));o=bpy.context.object;o.scale=(s[0],s[2],s[1]);bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m);o.data.shade_smooth();boxuv(o,1);return o
def ring(r,t,x,y,z,m,ax='y',n=36):
    P=[]
    for a in np.linspace(0,2*math.pi,n+1):
        u,v=math.cos(a)*r,math.sin(a)*r;P.append(gp(*( (x+u,y,z+v) if ax=='y' else (x+u,y+v,z) if ax=='z' else (x,y+u,z+v))))
    return tube(P,t,m,10)
def nz(o,a,s):
    M=o.matrix_world
    for v in o.data.vertices:v.co+=v.normal*mathutils.noise.noise((M@v.co)*s)*a
    o.data.update();return o
def item(n,L):IT[n]=join([o for o in L if o],n)
def pizza(k):
    L=[bx(2.2,.07,2.2,0,.035,0,card,.01),bx(2.2,.3,.03,0,.17,1.09,card,.005),bx(.03,.3,2.2,1.09,.17,0,card,.005),bx(.03,.3,2.2,-1.09,.17,0,card,.005)]
    lid=box(2.2,.03,2.2,0,0,0,card,.005,1,2);lid.rotation_euler=(-.32,0,0);lid.location=gp(0,1.13,-1.42);L.append(lid)
    b=lathe([(0,.08),(.86,.08),(.97,.1),(1.0,.16),(.97,.225),(.9,.235),(.86,.2),(.84,.175),(0,.175)],crust,0,0,0,72,uv=1);nz(b,.045,4);L.append(b)
    top=lathe([(0,.2),(.3,.2),(.55,.2),(.75,.197),(.845,.18)],cheese if k else cheese2,0,0,0,64,uv=1);sel(top);q=top.modifiers.new('s','SUBSURF');q.subdivision_type='SIMPLE';q.levels=2;bpy.ops.object.modifier_apply(modifier='s');nz(top,.03,9);L.append(top);L.append(lathe([(.82,.18),(.875,.196)],sauce,0,0,0,60))
    for i in range(16 if k else 9):
        a=i*2.4;r=.19*math.sqrt(i+.5);x,z=math.cos(a)*r,math.sin(a)*r
        if k:L.append(lathe([(0,.212),(.08,.212),(.1,.222),(.108,.215),(.105,.2)],pep,x,-z,0.0,22))
        else:
            L.append(nz(ball(.13,x,.2,z,white,(1,.28,1),3),.05,9))
            o=ball(.1,math.cos(a+.8)*r*1.05,.235,math.sin(a+.8)*r*1.05,basil,(1.2,.14,.65),2);o.rotation_euler.z=a;L.append(o)
    for i in range(26):a=random.random()*6.28;r=random.random()**.5*.8;L.append(bx(.035,.01,.02,math.cos(a)*r,.222,math.sin(a)*r,basil if i%3 else crust2,.003,1,r=(0,0,a)))
    for i in range(4):
        o=box(1.76,.012,.02,0,0,.208,crust2,.002,1,1);o.rotation_euler.z=i*math.pi/4;L.append(o)
    return L
item('pizzaV',pizza(0));item('pizzaM',pizza(1))
def tri(r,h,x,y,z,a,m,b=.03):
    P=[(math.cos(a+i*2.094)*r,math.sin(a+i*2.094)*r) for i in range(3)];o=prism(P,h,m,1,b);o.rotation_euler=(math.pi/2,0,0);o.location=gp(x,y,z);bpy.context.view_layer.update();return o
L=[lathe([(0,.03),(.95,.03),(1.08,.075),(1.1,.1),(1.05,.09),(.93,.055),(0,.055)],white,0,0,0,64)]
for i in range(6):
    a=i*1.047;x,z=math.cos(a)*.66,math.sin(a)*.66
    for m,y,h,r in((bread,.15,.13,.33),(lett,.235,.035,.36),(ham,.275,.04,.335),(cheese,.31,.02,.35),(tom,.335,.03,.31),(bread,.42,.13,.33)):
        o=tri(r,h,x,y,z,-a,m,.022)
        if m is lett:nz(o,.03,11)
        L.append(o)
    L.append(cyl(.012,.4,x,.66,z,woodm,n=8));L.append(ball(.05,x,.86,z,(red,grn,yel)[i%3],sub=2))
item('sand',L)
# fruit bowl from scanned fruit
L=[lathe([(0,.02),(.45,.02),(.5,.06),(.85,.3),(1.06,.55),(1.1,.57),(1.04,.55),(.8,.33),(.45,.12),(0,.1)],white,0,0,0,64)]
F=['food_apple_01','lemon','food_kiwi_01','food_pears_asian_01','food_lime_01'];tp={}
for n in F:o=model(n,(0,0,-50),0,1,ratio=.1);k=max(o.dimensions);tp[n]=(o,k)
for i in range(19):
    n=F[i%5];o,k=tp[n];q=o.copy();q.data=o.data.copy();bpy.context.scene.collection.objects.link(q);s=(.43,.4,.33,.46,.33)[i%5]/k;q.scale=(s,)*3
    ly=0 if i<9 else 1 if i<16 else 2;c_=(9,7,3)[ly];j=i-(0,9,16)[ly];R=(.62,.42,.17)[ly];a=j/c_*6.28+ly*.5;bpy.context.view_layer.update();cc=sum((q.matrix_world.to_3x3()@Vector(v) for v in q.bound_box),Vector())/8;q.rotation_euler=(random.random()*.7,random.random()*.7,random.random()*6);bpy.context.view_layer.update();cc=q.matrix_world.to_3x3()@(sum((Vector(v) for v in q.bound_box),Vector())/8);q.location=Vector(gp(math.cos(a)*R,(.44,.68,.9)[ly],math.sin(a)*R))-cc;L.append(q)
b=model('bananas',(0,0,0),30,1,ratio=.15);s=1.0/max(b.dimensions);b.scale=(s,)*3;bpy.context.view_layer.update();b.location=gp(.1,.95,0);L.append(b)
for o,k in tp.values():bpy.data.objects.remove(o)
item('fruit',L)
# burgers
L=[bx(2.2,.1,1.5,0,.05,0,red,.04),bx(2.1,.02,1.4,0,.105,0,white,.005)]
for x,z in((-.64,-.1),(.06,.22),(.76,-.1)):
    L.append(nz(lathe([(0,.12),(.33,.12),(.37,.17),(.36,.24),(0,.25)],c('bun','#c98a42',.5),x,-z,0,36),.01,5))
    o=lathe([(0,.26),(.34,.26),(.44,.255),(.45,.27),(.34,.285),(0,.285)],lett,x,-z,0,60);
    for v in o.data.vertices:
        r=math.hypot(v.co.x,v.co.y)
        if r>.3:v.co.z+=.035*math.sin(math.atan2(v.co.y,v.co.x)*9)
    L.append(o);L.append(nz(lathe([(0,.285),(.37,.285),(.4,.33),(.38,.385),(0,.39)],pattyM,x,-z,0,40),.03,12))
    o=box(.68,.68,.018,x,-z,.398,cheese,.006,1,2);o.rotation_euler.z=.5;L.append(o);L.append(lathe([(0,.41),(.33,.41),(.34,.425),(.33,.44),(0,.44)],tom,x,-z,0,32))
    L.append(nz(lathe([(0,.445),(.37,.445),(.4,.49),(.37,.6),(.27,.69),(.14,.735),(0,.745)],c('bun','#c98a42',.5),x,-z,0,44),.012,5))
    for i in range(26):
        a=i*2.4;r=.055*math.sqrt(i);h=.745-.9*r*r;L.append(ball(.016,x+math.cos(a)*r,h+.002,z+math.sin(a)*r,bread,(1.5,.6,.8),1))
for i in range(22):L.append(bx(.045,.045,random.uniform(.35,.55),-.9+random.random()*.5+(i%2)*1.3,.16+.045*(i%4),.55+random.uniform(-.06,.06),c('fry','#e8b04a',.5),.008,1,r=(0,0,random.uniform(-1.2,1.2))))
item('burger',L)
# juice boxes with a printed front
from PIL import Image,ImageDraw,ImageFont
def label(f,bg,fruit,txt):
    im=Image.new('RGB',(256,420),bg);d=ImageDraw.Draw(im);d.rectangle((0,300,256,420),fill='#ffffff')
    for i in range(7):d.ellipse((60+(i%3)*50,90+(i//3)*48,126+(i%3)*50,156+(i//3)*48),fill=fruit,outline='#ffffff',width=3)
    try:ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',50)
    except Exception:ft=None
    w=d.textlength(txt,font=ft);d.text((128-w/2,328),txt,fill='#22303a',font=ft);p='/tmp/v/tmp/'+f+'.png';im.save(p);return p
J=[('juO','#f28a1e','#ffb648','Orange'),('juA','#5aa02c','#b8dc5a','Apple'),('juB','#b3264a','#e25a7a','Berry')]
JM={j[0]:picmat(j[0],label(*j),0,.35) for j in J}
L=[]
for i in range(6):
    x=-.62+(i%3)*.62;z=-.28 if i<3 else .34;j=J[i%3];side=c(j[0]+'s',j[1],.35);L.append(bx(.48,.86,.4,x,.43,z,side,.02));L.append(quad([gp(x-.235,.01,z+.202),gp(x+.235,.01,z+.202),gp(x+.235,.85,z+.202),gp(x-.235,.85,z+.202)],JM[j[0]]));L.append(tube([gp(x+.12,.84,z-.05),gp(x+.13,1.06,z-.05),gp(x+.24,1.16,z-.05)],.022,white,8))
item('juice',L)
glassm=c('glass','#dfeaf0',.06);lem=c('lemonade','#f4dd6e',.15)
L=[lathe([(0,.06),(.45,.06),(.52,.1),(.6,.5),(.58,.95),(.52,1.02),(0,1.02)],lem,0,0,0,56),lathe([(.53,1.0),(.56,1.15),(.62,1.34),(.6,1.35),(.54,1.15),(.5,1.0)],glassm,0,0,0,56),lathe([(0,0),(.48,0),(.55,.05),(.54,.09),(0,.07)],glassm,0,0,0,56),tube([gp(.52,1.12,0),gp(.85,1.1,0),gp(.98,.85,0),gp(.9,.5,0),gp(.58,.35,0)],.055,glassm,14)]
for x,z,a in((.2,.25,.4),(-.25,.05,-.3),(.05,-.28,.2)):L.append(cyl(.2,.05,x,1.03,z,c('rind','#f0c419',.4),n=32));L.append(cyl(.165,.056,x,1.032,z,cheese2,n=32))
for i in range(5):o=bx(.17,.17,.17,-.3+i*.15,1.0,.1*((i*7)%5-2),glassm,.03);o.rotation_euler=(.3*i,.5,.4*i);L.append(o)
for x,z in((-1.05,-.2),(-.95,.45)):L.append(lathe([(0,.02),(.15,.02),(.2,.5),(.21,.52),(.19,.5),(.15,.38),(0,.38)],c('cup','#ffffff',.3),x,-z,0,32));L.append(cyl(.172,.01,x,.39,z,lem,n=28))
item('jug',L)
L=[]
for i in range(5):
    x=-.76+(i%3)*.74+(.37 if i>2 else 0);z=.42 if i>2 else -.26;m=(pur,pink)[i%2];L.append(lathe([(0,.02),(.24,.02),(.29,.08),(.3,.12),(.3,.86),(.29,.9),(.235,.97)],m,x,-z,0,44));L.append(lathe([(.235,.965),(.245,.985),(.23,.995),(.215,.965),(0,.965)],silver,x,-z,0,44));L.append(lathe([(0,0),(.22,.0),(.25,.03),(.24,.05)],silver,x,-z,0,36));o=ring(.06,.012,x,.98,z+.07,silver);L.append(o);L.append(bx(.07,.01,.16,x,.975,z+.02,silver,.004))
    for k in range(9):L.append(ball(.018+.014*(k%3),x+math.sin(k*1.1)*.297,.25+.07*k,z+math.cos(k*1.1-.0)*.297 if math.cos(k*1.1)>0 else z+.297,white,(1,1,.3),1))
item('fizz',L)
def speaker(x=0):
    L=[bx(1.3,2.6,1.1,x,1.3,0,black,.07),bx(1.16,2.44,.04,x,1.3,.555,rubber,.02)]
    for y,r in((.8,.47),(1.86,.3)):
        q=lathe([(r*1.04,.0),(r*1.02,.05),(r*.94,.055),(r*.9,.02),(r*.78,.015),(r*.35,-.09),(r*.3,-.06),(r*.15,-.02),(0,-.01)],silver if 0 else rubber,0,0,0,44);q.rotation_euler=(math.pi/2,0,0);q.location=gp(x,y,.575);L.append(q);L.append(ring(r*1.0,.02,x,y,.62,silver,'z',48))
        for k in range(8):a=k/8*6.28;L.append(ball(.022,x+math.cos(a)*r*1.0,y+math.sin(a)*r*1.0,.64,silver,(1,1,.5),1))
    L.append(bx(.5,.09,.02,x,2.38,.58,pur,.005));[L.append(bx(.06,.34,.5,x+s*.66,1.9,0,rubber,.02)) for s in(-1,1)];return L
item('speaker',speaker())
L=[bx(4.3,1.5,1.3,0,.75,0,black,.06),bx(4.6,.12,1.7,0,1.58,0,c('lam','#2b2540',.25),.04)]
for i in range(18):
    h=.25+.8*abs(math.sin(i*1.7)*math.cos(i*.6));L.append(bx(.17,h,.04,-1.95+i*.23,.15+h/2,.67,pbr('led%d'%(i%3),tint='#201020',emit=(('#ff4f8f','#ffc93a','#35d0d8')[i%3],2.2)),.01,1))
for x in(-1.25,1.25):
    L+=[bx(1.5,.12,1.35,x,1.7,0,c('deck','#3a3c44',.3,.6),.04),cyl(.58,.07,x,1.79,0,silver,n=56),cyl(.55,.03,x,1.835,0,black,n=56),cyl(.18,.035,x,1.84,0,pink,n=32),cyl(.02,.07,x,1.87,0,silver,n=12),tube([gp(x+.62,1.86,-.5),gp(x+.62,1.9,.1),gp(x+.45,1.87,.38)],.022,silver,10),cyl(.1,.1,x+.62,1.82,-.5,silver,n=20)]
    for r in(.26,.34,.42,.5):L.append(ring(r,.003,x,1.852,0,rubber,'y',48))
L.append(bx(.85,.14,1.35,0,1.71,0,c('deck','#3a3c44',.3,.6),.03))
for i in range(4):
    L.append(bx(.02,.01,.45,-.27+i*.18,1.785,.3,black,.002,1));L.append(bx(.1,.06,.07,-.27+i*.18,1.81,.18+.07*((i*3)%4),silver,.01))
    for j in range(3):L.append(cyl(.035,.06,-.27+i*.18,1.81,-.45+j*.15,(pink,yel,tea)[j],n=14))
for x in(-2.9,2.9):L+=speaker(x)
item('dj',L)
# bean bag toss
def board(m):
    o=box(1.7,2.5,.12,0,0,0,m,.02,1,2);h=cyl(.3,1,0,0,0,m,n=40,b=0);h.location=(0,.75,0);bpy.context.view_layer.update();sel(o);q=o.modifiers.new('b','BOOLEAN');q.operation='DIFFERENCE';q.object=h;q.solver='FLOAT';bpy.ops.object.modifier_apply(modifier='b');bpy.data.objects.remove(h);autosmooth(o,35);o.data.materials.clear();o.data.materials.append(m);boxuv(o,1.6);t=ring(.31,.022,0,.07,0,white,'y',44);t.location=(0,.75,0) if 0 else t.location
    for v in t.data.vertices:v.co.y+=.75
    st=[box(1.72,.14,.13,0,y,.002,white,.01,1,1) for y in(-1.17,1.17)]+[box(.12,2.46,.13,x,0,.002,white,.01,1,1) for x in(-.79,.79)]
    o=join([o,t]+st,'b');o.rotation_euler=(.5,0,0);o.location=gp(0,.72,-.9);return o
L=[board(pbr('bluew','wood_floor',tint='#2a7fc0',rough=.4,nor=.4))];
for s in(-1,1):L.append(bx(.1,1.28,.1,s*.72,.62,-1.9,woodm,.01))
L.append(bx(1.5,.1,.08,0,.5,-1.9,woodm,.01))
for x,z,m in((-.4,.5,red),(.35,.85,yel),(-.1,1.5,red),(.55,1.6,yel)):
    o=box(.44,.44,.16,x,-z,.1,felt,.07,1,4);o.data.materials.clear();o.data.materials.append(c('bag'+m.name,{'red':'#b82c33','yel':'#e0a62c'}[m.name],.95));sel(o);q=o.modifiers.new('s','SUBSURF');q.levels=1;bpy.ops.object.modifier_apply(modifier='s');nz(o,.06,5);o.data.shade_smooth();o.rotation_euler.z=z*3;L.append(o)
item('toss',L)
L=[lathe([(0,0),(1.15,0),(1.2,.05),(1.18,.16),(1.1,.2),(0,.2)],woodm,0,.3,0,64)];cs=[pink,yel,tea,pur,ora]
for i in range(5):
    a=i*1.257;x=math.cos(a)*.68 if i else 0;z=(math.sin(a)*.68 if i else 0)-.3;h=.8 if i else 1.3;L.append(lathe([(0,.2),(.13,.2),(.14,.24),(.085,.3),(.075,h+.12),(.1,h+.16),(.1,h+.2),(0,h+.2)],white,x,-z,0,28));L.append(ball(.13,x,h+.28,z,cs[i],sub=3))
    if i%2==0:L.append(ring(.31,.055,x+.03,.27,z+.02,cs[(i+1)%5]))
L.append(ring(.31,.055,.35,.06,1.4,pink));L.append(ring(.31,.055,-.35,.06,1.25,tea));item('ring',L)
# bouncy castle: fat air tubes with seams
def air(w,h,d,x,y,z,m,b=.3):
    o=box(w,d,h,x,-z,y,m,min(b,w*.45,h*.45,d*.45),1,5);return o
V1,V2,V3,V4=c('vin1','#d8405f',.28),c('vin2','#f0b32e',.28),c('vin3','#2b9fb0',.28),c('vin4','#7d4bc2',.28)
L=[]
for i in range(7):L.append(air(.92,1.0,5.0,-2.7+i*.9,.5,0,V1,.34))
for s in(-1,1):
    for k in range(3):L.append(tube([gp(s*2.75,1.2+k*.5,-2.1),gp(s*2.75,1.16+k*.5,0),gp(s*2.75,1.2+k*.5,2.1)],.29,(V3,V2,V3)[k],18))
for k in range(6):L.append(tube([gp(-2.5,1.25+k*.5,-2.3),gp(0,1.25+k*.5,-2.42),gp(2.5,1.25+k*.5,-2.3)],.3,(V2,V1)[k%2],18))
for x in(-2.7,2.7):
    for z in(-2.25,2.25):
        q=[(.0,.1),(.5,.12)]
        for k in range(5):q+=[(.56,.3+k*.78),(.6,.5+k*.78),(.56,.78+k*.78),(.5,.86+k*.78)]
        q.append((.0,4.1));L.append(lathe(q,V4,x,-z,0,36));L.append(lathe([(0,3.9),(.72,3.95),(.78,4.1),(.6,4.4),(.34,4.95),(.12,5.5),(0,5.6)],V2,x,-z,0,36));L.append(ball(.19,x,5.68,z,V1))
for i in range(4):L.append(air(.75,.8,.7,-1.8+i*1.2,4.35,-2.35,V2,.25))
for i in range(4):L.append(air(.66,.55,1.2,-1+i*.66,.28,3.0,V3,.24))
L.append(tube([gp(-2.7,3.9,2.25),gp(-1.5,4.7,2.25),gp(0,5.0,2.25),gp(1.5,4.7,2.25),gp(2.7,3.9,2.25)],.36,V1,20));item('castle',L)
# beads
L=[bx(1.7,.05,1.2,0,.03,0,woodm,.01)];cs=[yel,tea,ora,white,pur,grn]
for x in(-.83,-.28,.28,.83):L.append(bx(.05,.24,1.2,x,.12,0,woodm,.01))
for z in(-.58,0,.58):L.append(bx(1.7,.24,.05,0,.12,z,woodm,.01))
for i in range(6):
    for j in range(26):L.append(ball(.055,-.555+(i%3)*.555+random.uniform(-.19,.19),.09+random.random()*.1,(-.29 if i<3 else .29)+random.uniform(-.2,.2),cs[i],sub=2))
for i in range(18):a=i/18*6.28;L.append(ball(.062,1.25+math.cos(a)*.34,.062,.1+math.sin(a)*.3,cs[i%6],sub=2))
item('beads',L)
paper=c('sheet','#fbfaf5',.95);o=quad([gp(-.85,.012,.55),gp(.35,.012,.55),gp(.35,.012,-.45),gp(-.85,.012,-.45)],None);
im=Image.new('RGB',(600,500),'#fbfaf5');d=ImageDraw.Draw(im);d.ellipse((380,50,500,170),fill='#f5b52e');d.rectangle((0,360,600,500),fill='#5da24a');d.polygon([(130,230),(260,110),(390,230)],fill='#b0382e');d.rectangle((160,230,360,390),fill='#e9c48a');d.rectangle((235,300,290,390),fill='#6b4426');[d.line((440,110,440+120*math.cos(a),110+120*math.sin(a)),fill='#f5b52e',width=7) for a in np.linspace(0,6.28,12)]
from PIL import ImageFilter
im=im.filter(ImageFilter.GaussianBlur(1.5));im.save('/tmp/v/tmp/kidart.png');o.data.materials.clear();o.data.materials.append(picmat('kidart','/tmp/v/tmp/kidart.png',0,.9));L=[o]
for i,m in enumerate((red,yel,blue,grn)):
    z=-.7+i*.46;L.append(lathe([(0,0),(.17,0),(.18,.02),(.18,.33),(.17,.35),(.155,.33),(.155,.27),(0,.27)],white,.75,-z,0,32));L.append(cyl(.153,.02,.75,.275,z,m,n=28));L.append(lathe([(.181,.07),(.184,.08),(.184,.25),(.181,.26)],m,.75,-z,0,32))
L.append(lathe([(0,0),(.2,0),(.22,.3),(.25,.55),(.235,.55),(.2,.3),(0,.05)],glassm,-.98,.5,0,32))
for i,(x,m) in enumerate(((-.1,red),(.05,blue),(.16,yel))):L.append(tube([gp(-.98+x*.3,.1,-.5),gp(-.98+x*1.6,1.1,-.5-i*.05)],.022,woodm,8));L.append(ball(.05,-.98+x*1.75,1.2,-.5-i*.055,m,(.8,1.8,.8),2));L.append(cyl(.03,.1,-.98+x*1.62,1.11,-.5-i*.05,silver,n=10))
item('paint',L)
# pictures for the shop
import os;os.makedirs('/tmp/v/rt/pitems',exist_ok=True)
names=list(IT);print({n:sum(len(p.vertices)-2 for p in IT[n].data.polygons) for n in names})
if '--pic' in sys.argv or 1:
    world('#f2e9f7',.5);a=area((-5,-7,9),(0,0,1),5,5,520,'#fff4e4');b=area((6,-3,5),(0,0,1),4,4,160,'#dfe8ff');fl=plane(80,80,(0,0,-.002),(0,0,0),c('sweep','#d9c8e6',.9),4)
    for n in names:IT[n].hide_render=True
    only=[q[5:] for q in sys.argv if q.startswith('only=')];
    for n in names:
        if only and n not in only[0].split(','):continue
        o=IT[n];o.hide_render=False;bb=[o.matrix_world@Vector(q) for q in o.bound_box];ce=sum(bb,Vector())/8;r=max((q-ce).length for q in bb);d=r*2.9;cycles(20,(360,288));snap('/tmp/v/rt/pitems/%s.png'%n,ce+Vector((d*.32,-d*.82,d*.5)),ce,45,0);o.hide_render=True
if '--bake' in sys.argv:
    for o in(a,b,fl):o.hide_render=True
    bakeset('pitems',[],[],[IT[n] for n in names],None,24)
