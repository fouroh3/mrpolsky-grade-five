import sys;sys.path.insert(0,'/tmp/v')
from kit import *
import random
from mathutils import noise
W=sys.argv[sys.argv.index('--')+1];random.seed(3);wipe();out='/tmp/v/news/r-%s.png'%W
def grid(n,w,d,f,m,uv=2,cx=0,cy=0):
    V=[];F=[]
    for j in range(n+1):
        for i in range(n+1):
            x=cx+(i/n-.5)*w;y=cy+(j/n-.5)*d;V.append((x,y,f(x,y)))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;F.append((a,a+1,a+n+2,a+n+1))
    o=mesh('g',V,F,m,True);boxuv(o,uv);return o
def nz(x,y,s,seed=0):return noise.noise(Vector((x/s,y/s,seed)))
flat=lambda n,c,r=.5,me=0:pbr(n,None,c,r,me)
if W=='bone':
    bn=pbr('bone','rough_plaster_brick' if 0 else None,'#cfc0a0',.75)
    P=[(.0,-1.02),(.16,-1),(.24,-.9),(.25,-.78),(.17,-.62),(.12,-.45),(.105,-.2),(.1,.1),(.115,.4),(.15,.6),(.23,.76),(.27,.88),(.24,1),(.1,1.06),(0,1.07)]
    o=lathe(P,bn,n=64)
    for v in o.data.vertices:
        z=v.co.z;k=max(0,abs(z)-.55)/.5;v.co.x*=1+k*.75;v.co.y*=1-k*.15
        g=abs(v.co.x)<.11 and k>.3
        if k>.25:v.co.z-=math.copysign(.16*math.exp(-(v.co.x/.1)**2)*k,z)
        v.co+=v.co.normalized()*.018*nz(v.co.x*6+z,v.co.y*6+z*3,1);v.co.x+=.07*(z*z)
    o.rotation_euler=(math.pi/2-.1,0,1.15);o.location=(0,0,.1)
    def g(x,y):return -.02+.05*nz(x,y,.5)+.16*math.exp(-((abs(math.hypot(x,y*1.5)-.95))/.22)**2)*(1+.4*nz(x,y,.15))-.10*(math.hypot(x,y)<.8)
    G=grid(150,4,4,g,pbr('sand','farm_soil','#a08a68',.95),.8);world('#ffffff',1,'farm_field',0);cycles(64,(960,676));bpy.context.scene.render.film_transparent=True;l=spot((6,3,5),(0,0,0),1800,'#ffe8c8',40);snap(out,(-.2,-4.2,2.1),(0,0,.1),60)
elif W=='library':
    wd=pbr('wd','dark_wood','#7a5233',.5);S=[]
    for z in(0,.42,.84,1.26):box(5,.34,.035,0,0,z,wd,.004,.8)
    for x in(-2.5,-1.25,0,1.25,2.5):box(.04,.34,1.7,x,0,.6,wd,.004,.8)
    cols=[pbr('b%d'%i,'brown_leather',c,.6) for i,c in enumerate(('#7a2a24','#274a6e','#3d5a3a','#a87f35','#4c3560','#c9b68c','#1e2b38','#8a4a22'))];pg=flat('pg','#e9dfc6',.9)
    for z in(0,.42,.84):
        x=-2.44
        while x<2.44:
            w=random.uniform(.025,.06);h=random.uniform(.22,.33)
            if random.random()>.06:box(w*.94,random.uniform(.18,.24),h,x+w/2,-.02,z+.018+h/2,random.choice(cols),.003,.4,1)
            x+=w
    world('#8a7a60',.35);area((0,-3,3.4),(0,0,.6),3,1,130,'#ffdcae');area((-3,-2,1),(0,0,.5),1,2,30,'#bcd4ff');cycles(48,(960,676));snap(out,(.0,-2.6,.72),(0,0,.66),42,.5)
elif W=='pumpkin':
    om=pbr('pk','rough_plaster_brick_02' if 0 else None,'#d9701c',.42);V=[];F=[];n,k=180,70
    for j in range(k+1):
        t=j/k*math.pi;r=math.sin(t)**.72;z=math.cos(t)
        for i in range(n):
            a=i/n*2*math.pi;rib=abs(math.sin(a*8+.3*math.sin(a*3)))**.45;R=r*(1.0+.16*rib*(r**.5))*(1+.06*math.sin(a+1));dz=.34*math.exp(-(r/.36)**2)*(1 if z>0 else .5)
            V.append((R*math.cos(a)*1.22,R*math.sin(a)*1.05,(z*.78-math.copysign(dz,z))*(1+.08*math.cos(a))+.012*nz(a*9,t*9,1)))
    for j in range(k):
        for i in range(n):q=(i+1)%n;F.append((j*n+i,(j+1)*n+i,(j+1)*n+q,j*n+q))
    o=mesh('p',V,F,om,True);o.location=(0,0,.98);nt=om.node_tree;p=nt.nodes['Principled BSDF'];N=nt.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=7;C=nt.nodes.new('ShaderNodeValToRGB');C.color_ramp.elements[0].color=(*lin('#b8500e'),1);C.color_ramp.elements[1].color=(*lin('#f09a3a'),1);C.color_ramp.elements[0].position=.3;C.color_ramp.elements[1].position=.72;nt.links.new(N.outputs[0],C.inputs[0]);nt.links.new(C.outputs[0],p.inputs['Base Color'])
    s=sweep if 0 else None;tube([(0,0,1.36),(.02,0,1.55),(.1,.02,1.72),(.24,.04,1.84)],.075,pbr('st','bark_brown_02','#7d8a4a',.9),16)
    wd=pbr('pw','brown_planks_03','#b09068',.85)
    for i in range(9):box(.27,2.3,.03,-1.28+i*.32,0,.185,wd,.004,1,1)
    for y in(-1,0,1):box(2.85,.12,.13,0,y,.1,wd,.006,1)
    G=grid(160,40,40,lambda x,y:.06*nz(x,y,2)+.02*nz(x,y,.3),pbr('gr','grass_path_2',None,.95),2.2)
    for x,y,r in((-2.6,1.6,20),(2.9,1.9,-15),(3.0,1.7,40)):model('wooden_crate_01',(x,y,0 if r!=40 else .0),r,1)
    for i in range(7):
        c=o.copy();bpy.context.scene.collection.objects.link(c);q=random.uniform(.14,.24);c.scale=(q,q,q*1.1);c.location=((-2.5,-2.0,-2.9,2.2,2.6,2.0,-2.3)[i],(.1,.5,.4,.3,.0,.7,1.0)[i],q*.9);c.rotation_euler=(0,0,i*1.3)
    world('#ffffff',1.0,'autumn_park',120);spot((-9,-9,10),(0,0,1),9000,'#ffe9cc',30,.5,.6);cycles(64,(960,676));snap(out,(.5,-6.6,1.55),(0,0,.95),42,.1)
elif W=='balloon':
    br=pbr('br','red_brick',None,.9);st=flat('stn','#cfc8b8',.8);gl=flat('gl','#26323c',.06,.0);wf=flat('wf','#eeeae0',.5)
    box(30,14,7,0,7,-3.5,br,.02,2.2);box(30.6,.5,.45,0,-.02,.1,st,.03,2);box(.5,14,.45,-15,7,.1,st,.03);box(.5,14,.45,15,7,.1,st,.03);box(30.1,.1,.3,0,-.03,-3.4,st,.02)
    for x in range(-12,13,4):
        for z in(-1.8,-5.2):
            box(2.2,.1,1.9,x,-.03,z,wf,.02);box(.95,.04,1.66,x-.52,-.08,z,gl,.004);box(.95,.04,1.66,x+.52,-.08,z,gl,.004);box(2.5,.25,.14,x,-.1,z-1.02,st,.02)
    V=[];F=[];n,k=240,90;H=9.5;BZ=2.9
    def rad(t):return 4.5*math.sin(min(1,(t/.0001 if t<.0001 else 1))*math.acos(max(-1,min(1,1-2*(.05+.95*t**.92)))))**(1.15-.25*t)
    for j in range(k+1):
        t=j/k;r=max(.55,rad(t)) if t<.9 else rad(t)
        for i in range(n):
            a=i/n*2*math.pi;g=abs(math.sin(a*12));R=r*(.955+.06*g**.6);V.append((R*math.cos(a),R*math.sin(a),BZ+t*H-.12*(1-g)*t))
    R1=pbr('red','rough_linen','#c3201a',.55);Y1=pbr('yel','rough_linen','#f0b21c',.55)
    for j in range(k):
        for i in range(n):q=(i+1)%n;F.append((j*n+i,j*n+q,(j+1)*n+q,(j+1)*n+i))
    b=mesh('bal',V,F,R1,True);b.data.materials.append(Y1);boxuv(b,1.2)
    for pi,p in enumerate(b.data.polygons):
        j,i=divmod(pi,n);p.material_index=(i//10)%2 if not 52<j<60 else 1-(i//10)%2
    for mm in(R1,Y1):
        pp=mm.node_tree.nodes['Principled BSDF'];pp.inputs['Transmission Weight'].default_value=0
    wk=pbr('wk','straw' if 0 else 'rough_linen','#8a5a2c',.9);box(1.5,1.2,1.1,0,0,.58,wk,.08,.3);box(1.66,1.36,.12,0,0,1.14,pbr('lr','brown_leather','#5a3218',.5),.05)
    for a in range(8):t=a/8*2*math.pi+.39;tube([(.72*math.cos(t),.58*math.sin(t),1.15),(.62*math.cos(t),.62*math.sin(t),BZ+.1)],.014,flat('rp%d'%a,'#d8cfb8',.8),6)
    box(.5,.35,.3,0,0,2.1,flat('bu','#9aa3a8',.3,1),.04)
    for o in list(bpy.data.objects):
        if o.type=='MESH' and (o==b or o.location.y<0.01 and o.location.z>=0.3 or o.name.startswith('tube')):o.location.x+=-2;o.location.y+=5.5
    tube([(9,3,0),(9,3,7)],.06,wf,12);box(1.6,1.6,1.4,7,8,.7,flat('vent','#a8aeb0',.5,.6),.04)
    G=grid(10,200,200,lambda x,y:-7.1,pbr('gr','grass_path_2',None,.95),4);world('#ffffff',1.0,'belfast_open_field',40);spot((-30,-40,40),(0,5,4),90000,'#fff0d8',40,.5,1);cycles(64,(960,676));snap(out,(5,-25,-3.6),(-.8,4,2.9),34,.1)
elif W=='robot':
    wh=pbr('wh',None,'#e4e6e3',.32);gn=pbr('gn',None,'#23744c',.35);dk=pbr('dk',None,'#1c2023',.6);mt=pbr('mt',None,'#9ba3a8',.3,1);rb=pbr('rb',None,'#17191a',.9)
    box(1.5,.95,.5,0,0,.78,gn,.07,1,4);box(1.3,.84,.34,-.02,0,1.18,wh,.08,1,4);box(1.52,.97,.05,0,0,.62,mt,.01)
    for x in(-.5,-.2,.1,.4):box(.18,.02,.26,x,-.476,.8,dk,.01);
    for s in(-1,1):
        for x in(-.52,.52):
            o=lathe([(.10,-.13),(.17,-.13),(.19,-.09),(.25,-.1),(.35,-.13),(.385,-.1),(.395,0),(.385,.1),(.35,.13),(.25,.1),(.19,.09),(.17,.13),(.1,.13),(.1,-.13)],rb,n=60);o.rotation_euler=(math.pi/2,0,0);o.location=(x,s*.62,.38)
            o=lathe([(0,-.1),(.15,-.1),(.185,-.06),(.185,.06),(.15,.1),(0,.1)],mt,n=36);o.rotation_euler=(math.pi/2,0,0);o.location=(x,s*.62,.38)
            for a in range(18):
                t=a/18*2*math.pi;box(.05,.27,.045,x+.395*math.cos(t),s*.62,.38+.395*math.sin(t),rb,.01,1,2,r=(0,-t,0))
            box(.09,.2,.09,x,s*.46,.42,mt,.02)
    tube([(.1,0,1.3),(.1,0,1.62)],.05,mt,20);box(.42,.62,.34,.12,0,1.78,wh,.1,1,5);box(.03,.5,.22,.335,0,1.78,dk,.012,1,3)
    em=pbr('em',None,'#8ff0d0',.3,emit=('#8ff0d0',3) if 0 else None);em.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(*lin('#8ff0d0'),1);em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.5
    for y in(-.13,.13):o=lathe([(0,0),(.055,0),(.055,.02),(0,.02)],em,n=28);o.rotation_euler=(0,math.pi/2,0);o.location=(.345,y,1.79)
    tube([(.1,.2,1.95),(.1,.2,2.3)],.008,mt,8);o=lathe([(0,-.03),(.03,0),(0,.03)],pbr('rd',None,'#c8231b',.4),n=20);o.location=(.1,.2,2.32)
    tube([(.72,-.3,.9),(1.05,-.3,1.25),(1.45,-.3,.95),(1.55,-.3,.42)],.045,mt,18)
    for p in((1.05,-.3,1.25),(1.45,-.3,.95)):o=lathe([(0,-.09),(.09,-.09),(.09,.09),(0,.09)],gn,n=28);o.rotation_euler=(math.pi/2,0,0);o.location=p
    V=[];F=[]
    for j in range(13):
        for i in range(13):u=(i/12-.5);v=j/12;V.append((1.5+.12*math.cos(u*3)+.05*v,-.3+u*.3,.45-v*.36))
    for j in range(12):
        for i in range(12):a=j*13+i;F.append((a,a+1,a+14,a+13))
    sc=mesh('sc',V,F,mt,True);q=sc.modifiers.new('s','SOLIDIFY');q.thickness=.012
    for i in range(5):model('pine_sapling_small',(-.45+i*.2,(-.15,.16)[i%2],1.34),i*50,.42)
    def soil(x,y):return .05*nz(x,y,1.2)+.05*math.sin(y*4.2)*(1+.5*nz(x,y,.5))+.03*nz(x,y,.2)-.02
    grid(260,26,26,soil,pbr('so','farm_soil',None,.95),1.6)
    for i in range(16):model('pine_sapling_small',(-1.9-i%8*1.15,-1.1+(i//8)*2.6+random.uniform(-.1,.1),0),i*77,random.uniform(.8,1.1))
    world('#ffffff',1.0,'farm_field',200);spot((6,-9,9),(0,0,.7),6500,'#ffeed2',30,.5,.5);cycles(64,(960,676));snap(out,(3.0,-4.6,1.75),(-.15,0,.92),42,.1)
elif W=='slide':
    sn=pbr('sn','snow_02','#f4f7fc',.7);
    def line(y):return 1.6*math.sin(y/9)
    def hill(y):t=max(0,min(1,(y+6)/46));return 15*t*t*(3-2*t)
    def H(x,y):
        d=x-line(y);w=1.15;h=hill(y)+.5*nz(x,y,7)*(min(1,abs(d)/6))+.05*nz(x,y,.6)
        if abs(d)<4.2:
            e=abs(d);h=hill(y)+( -.15+.5*(e/w)**2 if e<w else .35+.45*math.exp(-((e-w-.28)/.34)**2) if e<2.1 else .35*max(0,(4.2-e)/2.1))+.03*nz(x,y,.3)
        return h
    grid(420,44,64,H,sn,2.5,0,18)
    wd=pbr('tb','brown_planks_03','#b5803e',.45);y0=1.5;x0=line(y0)
    sl=math.atan2(H(line(y0+1),y0+1)-H(line(y0-1),y0-1),2);g=[]
    for i in range(6):
        V=[];F=[];x=-.3+i*.12
        P=[(1.1-j*.11,0) for j in range(20)]+[(-1.1-.17*math.sin(a),.17-.17*math.cos(a)) for a in [q/10*3.9 for q in range(1,11)]]
        for a,b in P:V+=[(x-.055,a,b),(x+.055,a,b)]
        for j in range(len(P)-1):F.append((j*2,j*2+1,j*2+3,j*2+2))
        o=mesh('t%d'%i,V,F,wd,True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.016;boxuv(o,1,1);g.append(o)
    for y in(-.8,-.2,.4,1.0):g.append(box(.8,.05,.03,0,y,.03,wd,.006))
    g.append(box(.5,1.5,.07,0,.15,.07,pbr('cu','rough_linen','#b3241c',.9),.03))
    for o in g:
        o.rotation_euler=(sl,0,-math.atan(1.6/9*math.cos(y0/9)));v=Vector(o.location);v.rotate(o.rotation_euler);o.location=v+Vector((x0,y0,H(x0,y0)+.12))
    tr=model('fir_sapling_medium',(-50,-50,0),0,1);hh=tr.dimensions.z
    for i in range(70):
        y=random.uniform(4,46);sd=random.choice((-1,1));x=line(y)+sd*random.uniform(5.5,17);o=tr.copy();bpy.context.scene.collection.objects.link(o);q=random.uniform(3.5,7)/hh;o.scale=(q,q,q);o.location=(x,y,H(x,y)-.1);o.rotation_euler=(0,0,i)
    fl=[pbr('f%d'%i,'rough_linen',c,.8) for i,c in enumerate(('#c3201a','#f0b21c','#1c62c4'))]
    for i in range(16):
        for sd in(-1,1):
            y=-2+i*2.6;x=line(y)+sd*2.3;z=H(x,y);tube([(x,y,z-.2),(x,y,z+1.3)],.025,wd,8);o=mesh('fl',[(0,0,0),(0,0,.34),(.5,0.05,.2)],[(0,1,2)],fl[i%3]);o.location=(x,y,z+.95);o.data.materials[0].use_backface_culling=False
    world('#ffffff',1.0,'snowy_field',60);spot((-25,-20,26),(0,8,3),60000,'#ffe8cc',50,.5,1);cycles(64,(960,676));snap(out,(-.6,-5.6,2.3),(1.0,8,3.4),30,-.1)
