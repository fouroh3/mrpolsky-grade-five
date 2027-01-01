"""Blackout: houses, power plants, poles and yard things for a prairie town in an ice storm"""
import sys;sys.path.insert(0,'/tmp/v')
from kit2 import *
DR='--draft' in sys.argv;SU='--summer' in sys.argv;wipe();random.seed(5)
def bx(w,h,d,x,y,z,m,b=.03,uv=1,n=3,r=None):
    if isinstance(n,tuple):n,r=3,n
    o=box(w,d,h,0,0,0,m,min(b,w/2.2,h/2.2,d/2.2),uv,1 if b<=.012 else 2 if n<3 else 3,r=(0,0,0))
    if m.name=='snow':
        sel(o);q=o.modifiers.new('s','SUBSURF');q.subdivision_type='SIMPLE';q.levels=2;bpy.ops.object.modifier_apply(modifier='s')
    if r:o.rotation_euler=r
    o.location=gp(x,y,z);bpy.context.view_layer.update();return o
snow=pbr('snow','snowc',rough=.75,nor=.7);brick=pbr('brick','red_brick',rough=.85,nor=1.2);brick2=pbr('brick2','factory_brick',rough=.85,nor=1.2);wbrick=pbr('wbrick','white_bricks',rough=.8,nor=1);log=pbr('log','bark_brown_02',tint='#9a6b43',rough=.8,nor=1.4);redw=pbr('redw','worn_planks',tint='#a1372a',rough=.75,nor=1.2);wht=pbr('trim',None,'#eeeae0',.5);ston=pbr('stone','medieval_blocks_05',tint='#b9bcc4',rough=.85,nor=1.2);plas=pbr('plas','painted_concrete_02',tint='#dfe2e6',rough=.8);pink=pbr('pink','beige_wall_001',tint='#dca79c',rough=.8);corr=pbr('corr','corrugated_iron_02',tint='#8fa3bd',rough=.45,metal=.6);corb=pbr('corb','corrugated_iron_02',tint='#3c6fae',rough=.45,metal=.3);conc=pbr('conc','concrete_block_wall_02',tint='#a9aeb6',rough=.85);wood=pbr('wood','wood_planks_grey',tint='#7a5a42',rough=.85,nor=1.2);door=pbr('door','dark_wood',tint='#5a2f22',rough=.5);grn=pbr('doorg','dark_wood',tint='#254a3c',rough=.5);ice=pbr('ice',None,'#cfe3f2',.06);stl=pbr('steel',None,'#9aa3ad',.3,1);drk=pbr('dark',None,'#22262e',.5);redp=pbr('redp',None,'#c8342a',.35);yel=pbr('yel',None,'#f0b91c',.4);cer=pbr('cer',None,'#e6ece9',.12);cop=pbr('copper',None,'#c4703c',.28,1);rub=pbr('rubber',None,'#16181c',.6);pvc=pbr('pvc',None,'#e9edf0',.35);blu=pbr('cell',None,'#12265a',.1,.3)
for i,(h,y,p) in enumerate((('wooden_lounge',20,-4),('lythwood_lounge',160,-4),('wooden_lounge',200,-4))):hdrcrop(h,y,p,70,'/tmp/v/rt/win%d.jpg'%i,256,256,.6)
shin=pbr('shingle','grey_roof_tiles_02',tint='#6d7076',rough=.85,nor=1.2);shin2=pbr('shingle2','grey_roof_tiles_02',tint='#7d4a3a',rough=.85,nor=1.2)
if SU:
    _done=done
    def done(L,name):
        K=[o for o in L if not(o.data.materials and o.data.materials[0].name in('snow','ice'))]
        for o in L:
            if K and o not in K:bpy.data.objects.remove(o)
        return _done(K or L,name)
W_=[picmat('win%d'%i,'/tmp/v/rt/win%d.jpg'%i,1) for i in range(3)];wi=[0]
def win(x,y,z,w,h,side=0,nx=2,ny=2,arch=0,sill=1):
    """window on the front (side=0, facing +z) or the right/left wall (side=+-1)"""
    wi[0]+=1;L=[];q=mesh('w',[gp(-w/2,-h/2,.012),gp(w/2,-h/2,.012),gp(w/2,h/2,.012),gp(-w/2,h/2,.012)],[(0,1,2,3)],W_[wi[0]%3]);u=q.data.uv_layers.new(name='UVMap') if not q.data.uv_layers else q.data.uv_layers[0]
    for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))):l.uv=c
    L.append(q);f=.045
    for s in(-1,1):L+=[bx(f,h+f*2,.07,s*(w/2+f/2),0,.03,wht,.008),bx(w+f*2,f,.07,0,s*(h/2+f/2),.03,wht,.008)]
    for i in range(1,nx):L.append(bx(.018,h,.035,-w/2+w*i/nx,0,.022,wht,.004,1))
    for i in range(1,ny):L.append(bx(w,.018,.035,0,-h/2+h*i/ny,.022,wht,.004,1))
    if sill:L+=[bx(w+.16,.04,.13,0,-h/2-f-.01,.06,wht,.008),snowy(bx(w+.13,.06,.12,0,-h/2-f+.035,.065,snow,.028,1,4),.008,6)]
    return put(L,x,y,z,side*math.pi/2 if side>=0 else -math.pi/2)
def doorp(x,z,w=.42,h=.8,m=None,y=0):
    L=[bx(w,h,.05,x,y+h/2,z+.01,m or door,.01)];f=.05
    for s in(-1,1):L.append(bx(f,h+f,.09,x+s*(w/2+f/2),y+h/2+f/2,z+.02,wht,.01))
    L+=[bx(w+f*2,f,.09,x,y+h+f/2,z+.02,wht,.01),cyl(.018,.05,x+w*.34,y+h*.47,z+.05,stl,'z',12,.004),bx(w*.62,h*.3,.02,x,y+h*.7,z+.035,W_[1],.004,1),bx(w*.62,h*.3,.02,x,y+h*.27,z+.035,m or door,.01),bx(w+.3,.07,.3,x,y+.035,z+.15,conc,.01),snowy(bx(w+.3,.05,.16,x,y+.08,z+.24,snow,.02,1,4),.01,5)]
    return L
def icic(x0,x1,y,z,n=14,side=0):
    L=[]
    for i in range(n):
        h=random.uniform(.06,.24)*(1 if random.random()>.25 else .4);r=random.uniform(.009,.02);t=(i+random.random()*.7)/n;p=(x0+(x1-x0)*t,y,z) if not side else (z,y,x0+(x1-x0)*t);L.append(lathe([(0,0),(r,-.005),(r*.7,-h*.4),(r*.3,-h*.8),(0,-h)],ice,0,0,0,7));L[-1].location=gp(*p)
    bpy.context.view_layer.update();return [join(L,'ic')]
def gable_(w,h,d,y,m,over=.2,th=.16,axis=0,z=0,x=0,eave=1):
    """gable walls, the roof boards and a thick layer of snow. The ridge runs front to back"""
    L=[];tri=mesh('g',[gp(-w/2,y,d/2),gp(w/2,y,d/2),gp(0,y+h,d/2),gp(-w/2,y,-d/2),gp(w/2,y,-d/2),gp(0,y+h,-d/2)],[(0,1,2),(4,3,5),(0,2,5,3),(1,4,5,2)],m);fixn(tri);boxuv(tri,1);L.append(tri)
    W=w/2+over;H=h*W/(w/2);D=d/2+over;y0=y-(H-h)
    def sheet(t0,t1,mat,ex,nn,amp):
        N=22;M=12;pr=[]
        for i in range(N+1):
            u=i/N*2-1;yy=y0+H*(1-abs(u))**1.0;
            if mat is snow:yy-=.05*math.exp(-(u*9)**2)
            pr.append((u*W*ex,yy))
        V=[];F=[]
        for j in range(M+1):
            zz=(j/M*2-1)*D*ex
            for i,(a,b) in enumerate(pr):
                e=min(1,min(1-abs(i/N*2-1),1-abs(j/M*2-1))*9);r=math.sqrt(max(0,1-(1-e)**2)) if mat is snow else 1
                V.append(gp(a,b+t0+(t1-t0)*(.25+.75*r)+(fb(Vector((a*1.3,zz*1.3,y)),1.4)*amp if mat is snow else 0),zz))
        n=len(V)
        for j in range(M+1):
            zz=(j/M*2-1)*D*ex
            for a,b in pr:V.append(gp(a,b+t0,zz))
        q=N+1
        for j in range(M):
            for i in range(N):F+=[(j*q+i,j*q+i+1,(j+1)*q+i+1,(j+1)*q+i),(n+j*q+i+1,n+j*q+i,n+(j+1)*q+i,n+(j+1)*q+i+1)]
        for i in range(N):F+=[(i+1,i,n+i,n+i+1),(M*q+i,M*q+i+1,n+M*q+i+1,n+M*q+i)]
        for j in range(M):F+=[(j*q,(j+1)*q,n+(j+1)*q,n+j*q),((j+1)*q+N,j*q+N,n+j*q+N,n+(j+1)*q+N)]
        o=mesh('roof',V,F,mat,mat is snow);fixn(o);boxuv(o,1);autosmooth(o,60) if mat is snow else None;return o
    L+=[sheet(0,.05,wood,1,0,0),sheet(.05,.05+th,snow,.985,0,.09)] if not SU else [sheet(0,.04,wood,1,0,0),sheet(.04,.085,shin2 if m.name in('brick','wood') else shin,1.02,0,0)]
    if eave:L+=icic(-D+.1,D-.1,y0+.02,-W+.03,int(D*13),1)+icic(-D+.1,D-.1,y0+.02,W-.03,int(D*13),1)
    for o in L:o.location=Vector(o.location)+Vector(gp(x,0,z))
    bpy.context.view_layer.update();return L
def flat(w,d,y,x=0,z=0,th=.2,over=.08,ic=1):
    L=[bx(w+over*2,.1,d+over*2,x,y+.05,z,wht,.015),snowy(bx(w+over*2-.03,th,d+over*2-.03,x,y+.1+th/2,z,snow,min(.09,th*.48),1,6),.02,2)]
    o=L[1]
    return L+(icic(x-w/2,x+w/2,y+.01,z+d/2+over-.02,int(w*11)) if ic else [])
def chim(x,z,y0,y1,m=None,w=.28):return [bx(w,y1-y0,w,x,(y0+y1)/2,z,m or brick,.012,1),bx(w+.07,.07,w+.07,x,y1,z,conc,.012),snowy(bx(w+.05,.09,w+.05,x,y1+.07,z,snow,.04,1,4),.01,4)]
def skirt(w,d,x=0,z=0):
    """snow banked against the walls"""
    def f(u,v):
        a=u*2*math.pi;c,s=math.cos(a),math.sin(a);k=1/max(abs(c),abs(s));r=1;nn=1+.55*noise.noise(Vector((c*3+w,s*3,d)));v=v*nn;X=c*k*(w/2*.985+v*.42);Z=s*k*(d/2*.985+v*.42);return gp(x+X,.2*max(0,1-v)**1.5*(1+.9*noise.noise(Vector((c*2.5,s*2.5,w))))-.09*v,z+Z)
    return [grid(64,5,f,snow)]
wall=lambda w,h,d,m,x=0,z=0,y=0:bx(w,h,d,x,y+h/2,z,m,.012,1)
def corners(w,h,d,y=0):return [bx(.07,h,.07,a*w/2,y+h/2,b*d/2,wht,.01) for a in(-1,1) for b in(-1,1)]
B={}
def bld(name,L):B[name]=done(L,'b_'+name)
bld('house',[wall(2,1.3,1.8,brick)]+gable_(2,.95,1.8,1.3,redw)+chim(.6,.3,1.3,2.55)+doorp(-.55,.9)+win(.35,.78,.9,.5,.5)+win(1,.78,.4,.44,.5,1)+win(1,.78,-.4,.44,.5,1)+win(0,1.65,.9,.34,.34)+skirt(2,1.8))
L=[]
for i in range(7):
    y=.08+i*.155
    for s in(-1,1):L+=[cyl(.088,2.4,0,y,s*.76,log,'x',14,.01),cyl(.088,1.86,s*1.0,y+.075,0,log,'z',14,.01)]
bld('cabin',L+[wall(1.95,1.1,1.48,wood)]+gable_(2.1,1.05,1.6,1.12,wood,.22)+chim(-.8,.1,.0,2.35,ston,.36)+doorp(.5,.78,.4,.75,grn)+win(-.3,.62,.84,.56,.42)+win(1.08,.62,0,.56,.42,1)+win(0,1.5,.8,.34,.32)+skirt(2.2,1.7))
L=[wall(2.4,1.5,2,redw)]+gable_(2.4,1.15,2,1.5,redw,.2)+corners(2.42,1.5,2.02)+skirt(2.4,2)
for s in(-1,1):
    L+=[bx(.42,1.02,.05,s*.22,.54,1.02,redw,.008)]
    for a,b,c,d_ in((0,.06,.42,.05),(0,1.02,.42,.05),(-.185,.54,.05,1),(.185,.54,.05,1)):L.append(bx(c,d_,.03,s*.22+a,b,1.055,wht,.006))
    L.append(bx(.05,1.02,.025,s*.22,.54,1.05,wht,.005,1,(0,math.radians(21)*s,0)))
L+=win(-.82,.9,1.0,.36,.4)+win(.82,.9,1.0,.36,.4)+win(0,2.0,1.0,.42,.4)+win(-1.2,.85,.4,.46,.4,-1)+[cyl(.5,2.6,1.72,1.3,-.5,corr,'y',40,.01),lathe([(.53,0),(.53,.05),(.45,.24),(.28,.4),(0,.48)],snow,1.72,.5,2.6,32)]+[lathe([(.507,-.02),(.52,0),(.507,.02)],stl,1.72,.5,y,40) for y in(.5,1.1,1.7,2.3)];bld('barn',L)
L=[wall(3,1.35,1.7,brick2),wall(.9,2,1.8,brick2,0,.05)]+flat(3,1.7,1.35,0,0)+gable_(.9,.55,1.8,2.0,brick2,.13,.13,z=.05)+skirt(3,1.7)+doorp(0,.95,.5,.8,redp and door)+[cyl(.025,2.6,1.9,1.3,.85,stl,'y',14),lathe([(0,0),(.05,.02),(.05,.06),(0,.1)],stl,1.9,-.85,2.6,16)]
L.append(grid(14,8,lambda u,v:gp(1.92+u*.62,2.2+v*.34-.04*u,.85+math.sin(u*6)*.05*u),redp))
for x in(-1.15,-.72,.72,1.15):L+=win(x,.82,.85,.3,.52,0,2,3)
L+=win(0,1.5,.95,.46,.42)+win(1.5,.82,.35,.5,.5,1,2,3)+win(1.5,.82,-.35,.5,.5,1,2,3);bld('school',L)
L=[wall(2.3,1.6,1.7,pink)]+flat(2.3,1.7,1.6)+doorp(.75,.85,.42,.85,grn)+win(-.28,.72,.85,1.3,.68,0,3,1)+win(1.15,.85,0,.8,.5,1)+corners(2.31,1.6,1.71)+skirt(2.3,1.7)
for i in range(11):L.append(grid(1,8,lambda u,v,i=i:gp(-1.12+(i+u)*2.24/11,1.36-.06*v-.16*v*v-(.05 if v>.95 else 0),.87+v*.5),redp if i%2 else wht))
L+=[snowy(bx(2.2,.05,.34,0,1.36,1.02,snow,.02,1,5,(-.38*0,0,0)),.012,4),bx(.95,.3,.05,0,1.98,.82,door,.02)]
def tor(R,r,m,x,y,z,sc=1):
    o=lathe([(R+math.cos(a)*r,math.sin(a)*r) for a in np.linspace(0,6.2832,18)],m,0,0,0,36);o.rotation_euler=(math.pi/2,0,0);o.location=gp(x,y,z);bpy.context.view_layer.update();return o
L+=[tor(.27,.13,pbr('dough',None,'#c9853a',.5),0,2.32,.72),cyl(.03,.35,-.2,2.0,.72,stl),cyl(.03,.35,.2,2.0,.72,stl)];bld('bakery',L)
L=[wall(2.8,2,1.7,plas),wall(1.1,2.7,1.8,wbrick,0,.05)]+flat(2.8,1.7,2)+flat(1.1,1.8,2.7,0,.05)+doorp(0,.95,.6,.72,drk)+skirt(2.8,1.7)
for x in(-1,1):
    for y in(.68,1.4):L+=win(x,y,.85,.52,.38,0,3,1)
L+=win(0,1.42,.95,.62,.38,0,3,1)+win(1.4,.68,0,1,.38,1,4,1)+win(1.4,1.4,0,1,.38,1,4,1)+[bx(.2,.58,.07,0,2.28,.98,redp,.02),bx(.58,.2,.07,0,2.28,.98,redp,.02),bx(1.1,.08,.5,0,.84,1.2,wht,.02),snowy(bx(1.08,.1,.48,0,.93,1.2,snow,.045,1,5),.01,4),cyl(.03,.84,-.48,.42,1.4,stl),cyl(.03,.84,.48,.42,1.4,stl)];bld('hospital',L)
L=[wall(2.7,1.5,1.6,ston)]+[bx(3+.1*i,.07,2.0+.16*i,0,.16-.07*i+.0,.12+.02*i,ston,.01) for i in range(2)]
# the front of the library: gable facing the street
def side_gable():
    G=gable_(2.9,.62,1.75,1.6,ston,.12,.15,eave=0);return G
L+=side_gable()+[bx(3.05,.12,.55,0,1.56,.95,ston,.015)]+skirt(3.1,2.2,0,.1)
for x in(-1.15,-.42,.42,1.15):L+=[lathe([(0,.16),(.14,.16),(.14,.2),(.11,.24),(.1,.8),(.085,1.36),(.13,1.42),(.14,1.5),(0,1.5)],plas,x,-1.03,0,24)]
L+=win(-.78,.88,.8,.4,.8,0,2,4)+win(.78,.88,.8,.4,.8,0,2,4)+doorp(0,.8,.5,1.0,grn,.18)+win(1.35,.88,.0,.8,.6,1,3,2)+icic(-1.5,1.5,1.5,1.2,30);bld('library',L)
L=[wall(3,1,2.1,corb)]
def arc(u,v,o=0,zz=2.3):a=math.pi*(1-u);return gp(math.cos(a)*(1.5+o),1+math.sin(a)*(1.08+o),(v-.5)*zz)
for z in(-1.05,1.05):
    V=[gp(0,1,z)]+[gp(math.cos(math.pi*i/24)*1.49,1+math.sin(math.pi*i/24)*1.07,z) for i in range(25)];o=mesh('e',V,[(0,i+1,i+2) for i in range(24)],corb);boxuv(o,1);L.append(o)
L.append(grid(40,2,lambda u,v:arc(u,v,.0,2.3),corr))
L.append(grid(48,14,lambda u,v:arc(u,v,.03+.13*math.sqrt(max(0,1-max(abs(u*2-1),abs(v*2-1))**6))+.05*noise.noise(Vector((u*9,v*6,2))),2.34),snow));L[-1].data.flip_normals()
L+=flat(.9,.5,.95,0,1.25,.1,.05)+doorp(0,1.05,.7,.76,drk)+win(-1,.6,1.05,.55,.36,0,3,1)+win(1,.6,1.05,.55,.36,0,3,1)+win(0,1.5,1.05,1.3,.36,0,5,1)+win(1.5,.6,0,1.4,.36,1,5,1)+skirt(3,2.1);bld('rink',L)
# power sources
L=[wall(2.4,1.4,2,corr)]+flat(2.4,2,1.4)+[lathe([(0,0),(.32,0),(.25,3.2),(.25,3.3),(.18,3.3),(.18,3.1)],plas,-.6,.4,1.4,32)]+[lathe([(.27,0),(.272,.3),(.262,.3)],redp,-.6,.4,y,32) for y in(3.6,4.15)]+[cyl(.52,1.0,.66,1.98,-.3,corr,'y',40),lathe([(.5,0),(.5,.05),(.3,.18),(0,.22)],snow,.66,.3,2.48,28)]+[bx(.72,.92,.05,.45,.52,1.01,yel,.02),bx(.7,.02,.03,.45,.35,1.04,drk,.004),bx(.7,.02,.03,.45,.65,1.04,drk,.004)]+[tube([gp(1.2,.5,.4+i*.3),gp(1.45,.5,.4+i*.3),gp(1.45,0,.4+i*.3)],.06,yel,12) for i in range(2)]+[bx(.5,.35,.04,-.5,.95,1.01,stl,.01)]+[bx(.46,.025,.05,-.5,.8+i*.06,1.03,drk,.004) for i in range(6)]+skirt(2.4,2);done(L,'p_gas')
L=[lathe([(0,0),(.25,0),(.24,.05),(.1,5),(0,5)],cer,0,0,0,40),lathe([(0,0),(.5,0),(.5,.15),(0,.18)],conc,0,0,0,32),wall(1.3,.8,.9,corr,.0,.9)]+flat(1.3,.9,.8,0,.9)+[bx(.34,.36,.95,0,5.05,.05,cer,.09,1,5),bx(.3,.5,.05,0,.3,.24,drk,.01)];done(L,'p_wind')
R=[lathe([(0,0),(.17,.02),(.17,.15),(.1,.3),(0,.34)],cer,0,0,0,32)];R[0].rotation_euler=(math.pi/2,0,0);R[0].location=gp(0,0,-.1)
for i in range(3):
    a=i*2*math.pi/3
    def f(u,v,a=a):
        r=.1+v*2.1;c=(.2-.14*v)*(1 if v>.06 else .5+v*8);tw=.5*(1-v);th=u*2*math.pi;x=math.cos(th)*c*.55+(.03 if v>.06 else 0);z=math.sin(th)*c*.12*(1-v*.5);x,z=x*math.cos(tw)-z*math.sin(tw),x*math.sin(tw)+z*math.cos(tw);return gp(x*math.cos(a)-r*math.sin(a),x*math.sin(a)+r*math.cos(a),z)
    b=grid(14,16,f,cer);R.append(b)
bpy.context.view_layer.update();done(R,'p_rot')
L=wall(1.2,.8,.8,corr,.2,-.85),;L=list(L)+flat(1.2,.8,.8,.2,-.85)
for z in(-.9,.45):
    for x in(-1,.45):
        X,Z=x+.25,z+.45;P=[bx(1.3,.05,1.1,0,0,0,stl,.012),bx(1.25,.012,1.05,0,.03,0,blu,.004,1)]+[bx(.012,.006,1.05,-.625+i*.208,.037,0,stl,.002,1) for i in range(1,6)]+[bx(1.25,.006,.012,0,.037,-.52+i*.21,stl,.002,1) for i in range(1,5)]
        for o in P:o.matrix_world=mathutils.Matrix.Translation(gp(X,.82,Z))@mathutils.Matrix.Rotation(.6,4,'X')@o.matrix_world
        bpy.context.view_layer.update();L+=P+[cyl(.05,.8,X,.4,Z,stl),bx(.7,.05,.5,X,.03,Z,conc,.01)]
done(L,'p_solar')
L=[]
for i in range(9):
    x=-1.5+i*.375;L.append(mesh('dam',[gp(x,0,-1.0),gp(x+.37,0,-1.0),gp(x+.37,2,-1.0),gp(x,2,-1.0),gp(x,0,.1),gp(x+.37,0,.1),gp(x+.37,2,-.5),gp(x,2,-.5)],[(0,3,2,1),(4,5,6,7),(0,4,7,3),(1,2,6,5),(3,7,6,2)],conc));fixn(L[-1]);boxuv(L[-1],1)
fal=pbr('fall',None,'#dbe9f2',.25)
def fl(u,v):
    zz=-.48+.62*v+.05*math.sin(u*22+v*3)*v+.04*noise.noise(Vector((u*9,v*3,1)));return gp(-1.3+u*.85,2.0-1.98*v**1.25+.03*noise.noise(Vector((u*12,v*5,2))),zz+.05)
L+=[grid(40,24,fl,fal)]+[bx(3.1,.1,.62,0,2.05,-.75,plas,.015),snowy(bx(3.08,.13,.3,0,2.16,-.88,snow,.06,1,5),.02,3)]+[cyl(.014,.3,-1.5+i*.3,2.25,-.47,stl) for i in range(11)]+[bx(3.0,.025,.025,0,2.4,-.47,stl,.006)]+[wall(1.5,.95,1,brick2,.6,.45)]+flat(1.5,1,.95,.6,.45)+win(.3,.5,.95,.3,.4)+win(.9,.5,.95,.3,.4)+[tube([gp(.2+i*.55,1.3,-.3),gp(.2+i*.55,1.1,.1),gp(.2+i*.55,.9,.3)],.11,stl,16) for i in range(2)];done(L,'p_hydro')
# pole with cross arms, glass insulators and ice
L=[lathe([(0,0),(.12,0),(.1,1.0),(.085,2.2),(.06,2.26),(0,2.27)],wood,0,0,0,18,uv=.4),bx(.86,.09,.09,0,1.95,.07,wood,.015),bx(.09,.09,.86,.07,1.85,0,wood,.015)]
for a,b,y in((-.38,.07,2),(.38,.07,2),(.07,-.38,1.9),(.07,.38,1.9)):L.append(lathe([(0,0),(.03,0),(.03,.03),(.055,.05),(.055,.075),(.035,.09),(.05,.11),(.045,.14),(0,.16)],cer,a,-b,y,16))
L+=[snowy(bx(.84,.05,.1,0,2.02,.07,snow,.024,1,4),.01,6),lathe([(.09,0),(.095,.04),(.05,.1),(0,.11)],snow,0,0,2.25,14),lathe([(.5,-.02),(.3,.06),(.14,.17),(.1,.18)],snow,0,0,0,24)]+icic(-.4,.4,1.91,.1,8)+icic(-.4,.4,1.81,.06,7,1);done(L,'pole')
# yard
for c,(nm,tint) in enumerate((('car','#8f9db0'),)):
    o=model('covered_car',(0,0,0),0,1);d=o.dimensions;k=1.7/max(d);sel(o);o.scale=(k,)*3;
    if d.y>d.x:o.rotation_euler.z=math.pi/2
    bpy.ops.object.transform_apply(scale=True,rotation=True);z=min(v.co.z for v in o.data.vertices);cx=sum((v.co for v in o.data.vertices),Vector())/len(o.data.vertices)
    for v in o.data.vertices:v.co-=Vector((cx.x,cx.y,z))
    dec(o,7000);c2=o.copy();c2.data=o.data.copy();link(c2);c2.data.materials.clear();c2.data.materials.append(snow)
    import bmesh
    bm=bmesh.new();bm.from_mesh(c2.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z<.55],context='FACES');bm.to_mesh(c2.data);bm.free()
    for v in c2.data.vertices:v.co.z+=.03+.05*max(0,noise.noise(v.co*3)+.4)
    c2.data.shade_smooth();boxuv(c2,1);done([o,c2],'car')
def ball(r,x,y,z,m=None):
    o=lathe([(math.sin(t)*r,-math.cos(t)*r) for t in np.linspace(0,math.pi,20)],m or snow,0,0,0,30);snowy(o,.02,5);boxuv(o,1);o.location=gp(x,y,z);bpy.context.view_layer.update();return o
coal=pbr('coal',None,'#15161a',.5);scar=pbr('scarf','rough_linen',tint='#c8322c',rough=.95);car_=pbr('carrot',None,'#e8741c',.55);tw=pbr('twig','bark_brown_02',rough=.9)
L=[ball(.43,0,.36,0),ball(.31,0,.96,0),ball(.215,0,1.4,0),lathe([(0,0),(.27,0),(.27,.02),(.175,.03),(.165,.25),(0,.26)],coal,0,0,1.55,30),lathe([(.178,.03),(.18,.07),(.176,.08)],redp,0,0,1.55,30),tor(.19,.055,scar,0,0,0)]
L[-1].rotation_euler=(0,0,0);L[-1].location=gp(0,1.2,0);L+=[bx(.11,.42,.04,.1,1.02,.27,scar,.015,.4,3,(.12,0,.1)),lathe([(0,0),(.035,0),(.025,.14),(0,.27)],car_,0,0,0,14)];L[-1].rotation_euler=(math.pi/2,0,0);L[-1].location=gp(0,1.4,.2)
for a in(-.08,.08):L.append(ball(.024,a,1.47,.195,coal))
for i in range(5):a=(i-2)*.3;L.append(ball(.016,math.sin(a)*.11,1.31+.02*a*a-.01,.2-.01*a*a,coal))
for y in(.86,.99,1.1):L.append(ball(.026,0,y,.3,coal))
for s in(-1,1):L+=[tube([gp(s*.25,1.0,0),gp(s*.5,1.15,.05),gp(s*.72,1.32,.08)],.016,tw,8),tube([gp(s*.6,1.22,.06),gp(s*.66,1.4,.06)],.009,tw,6)]
bpy.context.view_layer.update();done(L,'man')
def dr(u,v):a=u*6.2832;r=v*1.3;return gp(math.cos(a)*r*1.1,.5*(1-v*v)**2*(1+.5*noise.noise(Vector((math.cos(a)*r,math.sin(a)*r,3))*1.6))-.03,math.sin(a)*r*.75)
done([grid(40,14,dr,snow)],'drift')
# switch box, gap pieces
L=[bx(.14,1.5,.14,-.55,.75,0,wood,.015),bx(.14,1.5,.14,.55,.75,0,wood,.015),bx(1.5,.34,.5,0,1.48,0,pbr('boxg',None,'#3f5f57',.4,.3),.03),bx(1.3,.03,.35,0,1.66,0,cer,.01),cyl(.06,.1,-.6,1.72,0,cop),bx(.16,.14,.05,.6,1.72,.07,cop,.01),bx(.16,.14,.05,.6,1.72,-.07,cop,.01),snowy(bx(1.5,.06,.1,0,1.68,-.22,snow,.028,1,5),.01,5)]+icic(-.7,.7,1.31,.24,14);done(L,'switch')
done([bx(1.25,.07,.05,.6,0,0,cop,.01),cyl(.05,.3,1.1,.12,0,redp),cyl(.055,.12,0,0,0,stl,'z')],'lever')
def xr(o):o.rotation_euler=(0,0,0);return o
done([cyl(.1,3.9,0,0,0,cop,'x',28,.01)]+[cyl(.13,.16,s*1.85,0,0,cop,'x',28,.02) for s in(-1,1)],'g_copper');done([cyl(.1,3.9,0,0,0,pvc,'x',28,.01)]+[cyl(.13,.2,s*1.8,0,0,pvc,'x',28,.02) for s in(-1,1)],'g_plastic')
done([tube([gp(-1.95+i*.13,-.16*math.sin(i/30*math.pi)+.03*math.sin(i*1.3),.05*math.sin(i*.9)) for i in range(31)],.1,rub,16)]+[cyl(.12,.16,s*1.9,0,0,cop,'x',24,.02) for s in(-1,1)],'g_rubber')
hs=pbr('ash','wood_floor',tint='#d8b27c',rough=.45);tape=pbr('tape','rough_linen',tint='#26282c',rough=.95)
done([bx(3.3,.13,.1,-.2,0,0,hs,.03,.6),bx(.5,.16,.09,1.62,-.07,0,hs,.03,.6,3,(0,.35,0)),bx(.5,.22,.1,1.95,-.2,0,tape,.03,.5),bx(.5,.145,.115,-1.6,0,0,tape,.03,.5)],'g_wood')
done([bx(3.9,.11,.05,0,0,s*.22,stl,.012) for s in(-1,1)]+[cyl(.035,.46,-1.8+i*.36,0,0,stl,'z',14,.005) for i in range(11)]+[bx(.1,.13,.07,s*1.93,0,t*.22,redp,.02) for s in(-1,1) for t in(-1,1)],'g_alum')
world('#33456e',.6)
for o in LO:o.hide_render=True
if DR:
    plane(60,60,(0,0,0),(0,0,0),snow,4);area((8,-14,16),(0,0,0),6,6,2500,'#dfe8ff')
    N=[o for o in LO];k=0
    for o in N:
        c=o.copy();c.hide_render=False;link(c);r,q=divmod(k,7);c.location=(q*3.6-10.8,r*-4+6,0 if o.name[0]!='g' and o.name not in('lever','p_rot') else 1.3);k+=1
    cycles(24,(1700,1150));snap('/tmp/v/r1.png',(5,-24,15),(0,-1.2,0),38,.6);print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO})
else:
    if SU:
        for o in LO[:]:
            if o.name in('car','man','drift','switch','lever','p_gas','p_solar') or o.name[:2]=='g_':LO.remove(o)
    bakeset('town' if SU else 'grid',[],[],LO,None,24)
