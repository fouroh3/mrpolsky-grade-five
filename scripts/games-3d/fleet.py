"""Sky Fleet: bush plane parts, supply boats, crates, balloons, dock, hangar and ice. Planes and boats face +x"""
import sys;sys.path.insert(0,'/tmp/v')
from kit2 import *
DR='--draft' in sys.argv;wipe();random.seed(5);bx=bxt
team=pbr('team',None,'#d8372b',.28);wht=pbr('white',None,'#f1ede2',.3);gls=pbr('glass',None,'#16222c',.04);blk=pbr('blk',None,'#16181c',.5);rub=pbr('rubber',None,'#1b1c1f',.85);stl=pbr('steel',None,'#a5acb5',.3,1);alu=pbr('alu',None,'#c9ced4',.35,1);drk=pbr('dark',None,'#22262e',.45);deck=pbr('deck','weathered_planks',tint='#a98a62',rough=.8,nor=1.1);red=pbr('redh','rough_plaster_brick_02' if 0 else None,'#8f2a1e',.55);brs=pbr('brass',None,'#c49a4a',.3,1);rop=pbr('rope','rough_linen',tint='#b99a68',rough=.95);corr=pbr('corr','corrugated_iron_02',tint='#b9c3cc',rough=.4,metal=.6);corr2=pbr('corr2','corrugated_iron_02',tint='#b0382a',rough=.5,metal=.2);conc=pbr('conc','concrete_block_wall_02',tint='#aeb0b0',rough=.85);wood=pbr('wood','wood_planks_grey',tint='#8a6a4c',rough=.85);yel=pbr('yel',None,'#f5bd1f',.45);rd=pbr('bred',None,'#d33b28',.45);wick=pbr('wick','hessian_230',tint='#a9743c',rough=.9,nor=1.6);ora=pbr('sock',None,'#f0661c',.7)
def se(c,s,p):return (abs(c)**(2/p))*(1 if c>=0 else -1),(abs(s)**(2/p))*(1 if s>=0 else -1)
def loft(S,mat,n=36,name='loft',cap=True,pick=None,mats=None):
    """S: (x, centre y, half width, half height, squareness)"""
    V=[];F=[];I=[]
    for x,yc,w,h,p in S:
        for k in range(n):
            a=k/n*2*math.pi;c,s=se(math.cos(a),math.sin(a),p);V.append(gp(x,yc+s*h,c*w))
    for j in range(len(S)-1):
        for k in range(n):
            f=(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k);F.append(f);q=[V[i] for i in f];I.append(pick(sum(a[0] for a in q)/4,sum(a[2] for a in q)/4,-sum(a[1] for a in q)/4,math.sin((k+.5)/n*2*math.pi)) if pick else 0)
    if cap:F+=[tuple(range(n))[::-1],tuple((len(S)-1)*n+k for k in range(n))];I+=[0,0]
    o=mesh(name,V,F,mat,True);[o.data.materials.append(m) for m in (mats or [])]
    for p,i in zip(o.data.polygons,I):p.material_index=i
    fixn(o);autosmooth(o,38);boxuv(o,1);return o
def interp(S,step):
    O=[];xs=[s[0] for s in S];x=xs[0];
    while x>xs[-1]-1e-6:
        i=max(j for j in range(len(S)) if xs[j]>=x-1e-9);i=min(i,len(S)-2);t=(xs[i]-x)/(xs[i]-xs[i+1]);t2=t;O.append(tuple([x]+[S[i][k]*(1-t2)+S[i+1][k]*t2 for k in range(1,5)]));x-=step
    return O
def smooth(O,n=1):
    for _ in range(n):O=[O[0]]+[(O[i][0],)+tuple(.25*O[i-1][k]+.5*O[i][k]+.25*O[i+1][k] for k in range(1,5)) for i in range(1,len(O)-1)]+[O[-1]]
    return O
FU=[(1.45,0,.56,.56,2.6),(1.05,.02,.62,.62,2.8),(.95,.05,.62,.66,3),(.45,.2,.62,.82,3.4),(-.7,.2,.6,.82,3.4),(-1.3,.16,.52,.7,3),(-2.4,.1,.33,.44,2.6),(-3.5,.1,.16,.27,2.4),(-4.05,.12,.05,.2,2)]
def pk(x,y,z,s):
    if .5<x<1.03 and s>.12 and abs(z)<.57:return 2
    if .05<s<.62 and(-.02<x<.46 or -.6<x<-.08 or -1.02<x<-.68):return 2
    return 1 if -.42<s<-.2 or s<-.66 or -1.35<x<-1.25 and 0 else 0
L=[loft(smooth(interp(FU,.045),2),team,64,'f',True,pk,[wht,gls])]
for z in(-1,1):
    for x in(-.05,-.64):L.append(bx(.018,.95,.012,x,.12,z*.615,drk,.004,1))
    L+=[tube([gp(.45,-.38,z*.58),gp(.42,.94,z*1.95)],.035,alu,12),tube([gp(-.15,-.34,z*.56),gp(.2,.94,z*1.9)],.026,alu,12),bx(.12,.03,.03,-.12,.12,z*.63,stl,.01)]
def foil(ch,th,n=22):return [(ch*(.5-.5*math.cos(t)),.6*th*(1.4845*math.sqrt(.5-.5*math.cos(t))-.63*(.5-.5*math.cos(t))-1.758*(.5-.5*math.cos(t))**2+1.4215*(.5-.5*math.cos(t))**3-.518*(.5-.5*math.cos(t))**4)*5*(1 if s>0 else -.45)) for s in(1,-1) for t in(np.linspace(0,math.pi,n) if s>0 else np.linspace(math.pi,0,n))]
def wing(span,ch,th,x,y,dih=.16,taper=.18,sweep=0,tip=None,pick=None,mats=None,mat=None,vert=False,nz=40):
    V=[];F=[];I=[];P=foil(1,th/ch);n=len(P)
    for j in range(nz+1):
        u=j/nz*2-1;a=abs(u);c=ch*(1-a*taper)*(math.sqrt(max(.0,1-max(0,(a-.94)/.061)**2)) if a>.94 else 1);c=max(c,.05)
        for px,py in P:
            X=x+ch/2-(ch-c)*.45-px*c-sweep*a;Y=y+py*c+a*dih;Z=u*span/2;V.append(gp(X,Y,Z) if not vert else gp(X,y+(u+1)/2*span,py*c))
    for j in range(nz):
        for k in range(n-1):F.append((j*n+k,j*n+k+1,(j+1)*n+k+1,(j+1)*n+k));I.append(pick((j+.5)/nz*2-1,P[k][0]) if pick else 0)
    o=mesh('wing',V,F,mat or wht,True);[o.data.materials.append(m) for m in (mats or [])]
    for p,i in zip(o.data.polygons,I):p.material_index=i
    fixn(o);autosmooth(o,50);boxuv(o,1);return o
L+=[wing(2.7,.95,.1,-3.6,.22,0,.3,.1)];f=wing(1.25,1.05,.1,-3.68,.16,0,.35,.0,mat=team,vert=True,nz=16,pick=lambda u,c:1 if .25<u<.45 else 0,mats=[wht]);L.append(f);L+=[cyl(.02,.35,-1.5,1.0,0,blk),cyl(.05,.05,-3.95,.2,1.2,rd,'x',16),cyl(.05,.05,-3.95,.2,-1.2,rd,'x',16)];done(L,'fus')
L=[]
for z in(-1,1):L+=[lathe([(.1,-.09),(.2,-.1),(.28,-.07),(.305,0),(.28,.07),(.2,.1),(.1,.09)],rub,0,0,0,36),lathe([(0,-.085),(.13,-.085),(.15,-.05),(.15,.05),(.13,.085),(0,.085)],alu,0,0,0,24)];[setattr(o,'rotation_euler',(math.pi/2,0,0)) or setattr(o,'location',gp(.9,-1.02,z*.74)) for o in L[-2:]];L+=[tube([gp(.75,-.5,z*.4),gp(.88,-1.0,z*.62)],.05,team,12),tube([gp(.2,-.52,z*.35),gp(.86,-1.0,z*.62)],.03,alu,10)]
L+=[tube([gp(-3.4,-.08,0),gp(-3.55,-.45,0)],.03,alu,10),cyl(.13,.1,-3.55,-.52,0,rub,'z',24,.03)];bpy.context.view_layer.update();done(L,'wheels')
# three noses
done([loft([(1.44,0,.57,.57,2.8),(1.5,0,.7,.72,5),(1.95,0,.72,.73,6),(2.0,0,.68,.69,6),(2.0,0,.01,.01,6)],team,48),bx(.03,1.1,1.1,2.0,0,0,drk,.02)]+[bx(.03,.035,1.06,2.025,-.5+i*.1,0,alu,.008,1) for i in range(11)]+bolts([(1.75,.6,z*.735,'z') for z in(-1,1)],.03),'nose0')
done([loft([(1.44,0,.56,.56,2.6),(1.6,0,.66,.67,2.2),(1.95,0,.68,.69,2),(2.1,0,.6,.61,2),(2.16,0,.48,.49,2),(2.1,0,.42,.43,2),(1.9,0,.4,.4,2)],team,48,cap=False),cyl(.44,.05,1.98,0,0,drk,'x',40)]+[cyl(.07,.34,2.02,math.sin(a)*.27,math.cos(a)*.27,stl,'x',16) for a in np.linspace(0,5.6,9)],'nose1')
done([loft([(1.44,0,.56,.56,2.6),(1.75,0,.53,.54,2.2),(2.15,-.0,.42,.43,2),(2.45,0,.3,.31,2),(2.52,0,.24,.24,2),(2.52,0,.01,.01,2)],team,48)]+[bx(.3,.05,.04,1.85,.12-.1*i,z*.515,drk,.012) for i in range(3) for z in(-1,1)],'nose2')
for i,er in enumerate((.4,.52,.68)):
    done([cyl(er*.55,.5,0,0,0,drk,'x',36,.02),lathe([(er*.62,-.1),(er*.72,-.08),(er*.74,0),(er*.72,.1),(er*.62,.12)],alu,0,0,0,40)]+[tube([gp(-.1,-er*.6,z*er*.5),gp(-.35,-er*.95,z*er*.62),gp(-.75,-er*1.05,z*er*.62)],.05+.012*i,stl,14) for z in((-1,1) if i else(1,))],'eng%d'%i);LO[-1].data
for o in LO[-3:]:pass
def blade(u,v):
    r=.06+v*.94;c=.1*(math.sin(min(1,v*1.6+.25)*math.pi/2))*(1 if v<.9 else math.sqrt(max(0,1-((v-.9)/.101)**2)));tw=1.0-.75*v;t=u*2*math.pi;z=math.cos(t)*c;x=math.sin(t)*.018*(1.5-v);return gp(x*math.cos(tw)+z*math.sin(tw)*.6,r,z*math.cos(tw)-x*math.sin(tw))
b=grid(16,20,blade,drk);b2=grid(16,2,lambda u,v:Vector(blade(u,.86+v*.05))*1.004,yel);done([b,b2],'blade');done([lathe([(0,.3),(.07,.26),(.14,.12),(.16,-.02),(.16,-.1),(0,-.1)],yel,0,0,0,32)],'spin');LO[-1].rotation_euler=(0,math.pi/2,0);bpy.context.view_layer.update()
sel(LO[-1]);bpy.ops.object.transform_apply(rotation=True)
for i,(sp,ch) in enumerate(((5.4,1.15),(7.8,1.35),(10.6,1.6))):
    e=1-1.0/(sp/2);w=wing(sp,ch,.19,.35,1.06,.16,.18,0,pick=lambda u,c,e=e:1 if abs(u)>e else 2 if (.735<c<.765 and .12<abs(u)<e+.0) else 0,mats=[team,drk]);L=[w,cyl(.045,.07,.3,1.24,sp/2-.03,pbr('navg',None,'#1fb35a',.2),'z',16,.02),cyl(.045,.07,.3,1.24,-sp/2+.03,rd,'z',16,.02)]
    for z in np.arange(.5,sp/2-.5,.55):
        for s in(-1,1):L.append(bx(ch*.68,.012,.02,.35+ch*.13,1.06+.19*.56+.16*z/(sp/2),s*z,wht,.004,1))
    done(L,'wing%d'%i)
for i,fs in enumerate((.3,.38,.48)):
    L=[]
    for z in(-.95,.95):L+=[put([loft([(2.75,.16,.03,.05,2),(2.5,.1,.5*fs,.5*fs,2.2),(2.0,.02,.9*fs,.85*fs,2.6),(.6,0,fs,fs*.95,2.8),(-.6,0,fs*.95,fs*.9,2.8),(-.62,.03,fs*.94,fs*.8,2.8),(-1.5,.08,fs*.7,fs*.6,2.5),(-2.1,.16,fs*.3,fs*.3,2)],alu,40)],0,-1.35,z)[0],bx(1.9,.03,.24,.1,-1.35+fs*.97,z,rub,.01),tube([gp(.85,-.5,z*.45),gp(.95,-1.35+fs*.9,z)],.04,alu,12),tube([gp(-.6,-.5,z*.42),gp(-.75,-1.35+fs*.85,z)],.04,alu,12),tube([gp(.9,-.5,z*.45),gp(-.7,-1.35+fs*.85,z)],.022,alu,10)]
    L+=[tube([gp(x,-1.25,-.95),gp(x,-1.25,.95)],.035,alu,12) for x in(.95,-.75)];done(L,'float%d'%i)
c=model('wooden_crate_01',(0,0,0),0,1);d=c.dimensions;sel(c);k=c.data.vertices;mn=[min(v.co[i] for v in k) for i in range(3)];mx=[max(v.co[i] for v in k) for i in range(3)]
for v in k:v.co=Vector([(v.co[i]-(mn[i]+mx[i])/2)/(mx[i]-mn[i]) for i in range(3)])
dec(c,900);done([c],'crate')
# boats
BU=.8;LB=14*BU*.8
for wi,w0 in enumerate((3,4.4,6)):
    for si,h0 in enumerate((1.2,1.8,2.5)):
        W,H=w0*BU,h0*BU;V=[];F=[];I=[];prof=[(0,0),(.55,.02),(.8,.1),(.9,.28),(.95,.5),(.975,.62),(.985,.68),(.99,.86),(1,.9),(1.03,.91),(1.03,1),(.96,1),(.95,.9),(.94,.55)];n=len(prof);N=44
        for i in range(N+1):
            u=i/N;k=1 if u<.58 else math.sqrt(max(0,1-((u-.58)/.42)**2.1));k*=.93+.07*min(1,u*5);sh=H+max(0,u-.55)**1.6*1.5+.12*(1-min(1,u*4));x=-LB/2+LB*u
            for a,b in prof:
                rk=(1-b)*.7*max(0,(u-.8)/.2)**1.5;hh=b*(H+(sh-H)*min(1,b/.6)**2);V.append(gp(x+.45*max(0,(u-.85)/.15)-rk,hh,a*max(k,.012)*W/2))
        half=len(V);V+=[(v[0],-v[1],v[2]) for v in V]
        for i in range(N):
            for j in range(n-1):
                f=(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1);m=2 if j<5 else 1 if j<6 else 0 if j<8 else 1 if j<11 else 3;F+=[f,tuple(half+q for q in f[::-1])];I+=[m,m]
        F+=[tuple(range(n))+tuple(half+q for q in range(n-1,-1,-1))];I+=[0]
        o=mesh('hull',V,F,team,True);[o.data.materials.append(m) for m in(wht,red,wht)]
        for p,i in zip(o.data.polygons,I):p.material_index=i
        bm_=__import__('bmesh').new();bm_.from_mesh(o.data);__import__('bmesh').ops.remove_doubles(bm_,verts=bm_.verts,dist=.0005);bm_.to_mesh(o.data);bm_.free();autosmooth(o,35);boxuv(o,1);L=[o];yd=H*.55
        dk=mesh('deck',[],[],deck);V=[];F=[]
        for i in range(N+1):
            u=i/N;k=1 if u<.58 else math.sqrt(max(0,1-((u-.58)/.42)**2.1));x=-LB/2+.04+LB*.985*u
            V+=[gp(x,yd,max(k,.01)*W/2*.945),gp(x,yd,-max(k,.01)*W/2*.945)]
        F=[(i*2,i*2+1,i*2+3,i*2+2) for i in range(N)];bpy.data.objects.remove(dk);dk=mesh('deck',V,F,deck);boxuv(dk,1.4)
        if dk.data.polygons[3].normal.z<0:dk.data.flip_normals()
        L.append(dk);cw=min(W*.74,2.6);cx=-LB/2+1.3
        L+=[bx(1.7,1.75,cw,cx,yd+.87,0,wht,.06,4),bx(2.1,.1,cw+.3,cx+.05,yd+1.8,0,team,.045,4),bx(1.72,.1,cw+.02,cx,yd+.35,0,team,.02),cyl(.24,1.0,cx-.45,yd+2.3,0,rd,'y',36,.02),cyl(.25,.2,cx-.45,yd+2.75,0,blk,'y',36,.02),cyl(.245,.12,cx-.45,yd+2.45,0,wht,'y',36,.01),tube([gp(cx+.5,yd+1.8,0),gp(cx+.5,yd+3.1,0)],.03,stl,12),bx(.05,.05,.7,cx+.5,yd+2.75,0,stl,.01),cyl(.06,.09,cx+.5,yd+3.15,0,pbr('navw',None,'#fff6d8',.1),'y',16)]
        nw=3 if cw>2 else 2
        for i in range(nw):
            z=(i-(nw-1)/2)*cw/nw;L+=[bx(.03,.5,cw/nw-.14,cx+.85,yd+1.3,z,gls,.01),bx(.02,.58,cw/nw-.06,cx+.842,yd+1.3,z,alu,.008)]
        for s in(-1,1):
            for i in range(2):L+=[bx(.55,.46,.03,cx-.38+i*.72,yd+1.3,s*cw/2,gls,.01),bx(.63,.54,.02,cx-.38+i*.72,yd+1.3,s*(cw/2-.002),alu,.008)]
        for s in(-1,1):
            for i in range(4):
                x=-LB*.33+i*LB*.17;t=lathe([(.1+.09*(1-math.cos(a)),.07*math.sin(a)) for a in np.linspace(0,6.2832,14)],rub,0,0,0,24);t.rotation_euler=(math.pi/2,0,0);t.location=gp(x,H*.72,s*(W/2*1.02+.03));L+=[t,tube([gp(x,H*.72+.25,s*W/2*1.03),gp(x,H*1.01,s*W/2*1.03)],.012,rop,6)]
        xb=LB/2-.9;L+=[cyl(.07,.35,xb,yd+.3+.2,0,drk),cyl(.1,.05,xb,yd+.68,0,drk),tube([gp(LB/2-1.3,H+.05,0),gp(LB/2-1.3,H+1.7,0)],.035,wood,12),cyl(.05,.08,LB/2-1.3,H+1.75,0,pbr('navw',None,'#fff6d8',.1))]
        for a in range(3):L.append(tube([gp(-LB/2+2.9+math.cos(q)*(.26-.03*a),yd+.05+a*.06,.0+math.sin(q)*(.26-.03*a)) for q in np.linspace(0,6.2832,22)],.03,rop,8))
        for s in(-1,1):
            P=[]
            for i in range(0,N-4,1):
                u=.3+i/N*.7
                if u>.985:break
                k=1 if u<.58 else math.sqrt(max(0,1-((u-.58)/.42)**2.1));sh=H+max(0,u-.55)**1.6*1.5;P.append(gp(-LB/2+LB*u+.45*max(0,(u-.85)/.15),sh+.42,s*k*W/2*.97))
            L.append(tube(P,.018,stl,8))
            for q in P[::5]:L.append(tube([(q[0],q[1],q[2]-.44),q],.015,stl,6))
        bpy.context.view_layer.update();done(L,'boat%d%d'%(wi,si))
# balloon with basket
V=[];F=[];I=[];nn=96;mm=30
for j in range(mm+1):
    t=j/mm;a=t*math.pi*.93;r=math.sin(a)*1.02*(1-.12*max(0,t-.55));y=math.cos(a)*1.0-.12*max(0,t-.5)**1.5*2
    for k in range(nn):b=k/nn*6.2832;q=r*(1-.035*(1-abs(math.sin(k/nn*math.pi*16))**.6));V.append(gp(math.cos(b)*q,y,math.sin(b)*q))
for j in range(mm):
    for k in range(nn):F.append((j*nn+k,j*nn+(k+1)%nn,(j+1)*nn+(k+1)%nn,(j+1)*nn+k));g=int((k+.5)/6)%2;I.append(1 if (g and not 12<j<16) or 13<=j<=14 else 0)
o=mesh('env',V,F,yel,True);o.data.materials.append(rd)
for p,i in zip(o.data.polygons,I):p.material_index=i
fixn(o);L=[o,bx(.5,.34,.5,0,-2.0,0,wick,.05,.35),bx(.55,.06,.55,0,-1.82,0,pbr('lea',None,'#5a3a22',.6),.028)]
for i in range(8):a=i/8*6.2832;L.append(tube([gp(math.cos(a)*.24,-1.22,math.sin(a)*.24),gp(.24*(1 if math.cos(a)>0 else -1),-1.8,.24*(1 if math.sin(a)>=0 else -1))],.008,rop,5))
L.append(cyl(.06,.12,0,-1.5,0,stl));done(L,'balloon')
# dock, hangar, windsock, ice
L=[bx(.29,.09,3.4+random.uniform(-.1,.1),-3.85+i*.31,1.33+random.uniform(-.012,.012),0,deck,.015,1.4) for i in range(26)]+[bx(8,.22,.16,0,1.18,s*1.3,wood,.02,1.4) for s in(-1,1)]
for i in range(4):
    for s in(-1,1):x=-3.4+i*2.25;L+=[cyl(.15,5.2,x,-.7,s*1.45,wood,'y',20,.03),cyl(.17,.06,x,1.93,s*1.45,wht,'y',20,.02)]
for s in(1,):
    for i in range(3):L.append(tube([gp(-3.4+i*2.25+t*2.25,1.75-.35*math.sin(t*math.pi),s*1.45+.12) for t in np.linspace(0,1,12)],.035,rop,8))
done(L,'dock')
def arc(u,v):a=math.pi*(1-u);return gp((v-.5)*8,.0+math.sin(a)*3.7+.6,math.cos(a)*3.3)
g=grid(40,2,arc,corr);so=g.modifiers.new('s','SOLIDIFY');so.thickness=.08;sel(g);bpy.ops.object.modifier_apply(modifier='s');g.data.materials.clear();g.data.materials.append(corr);boxuv(g,2);L=[g]
# the open side faces +z so the door is seen from the front: turn the arch
put(L,0,0,0,math.pi/2);L+=[bx(8.4*.8,.6,8.0,0,.3,0,conc,.03,2)]
for s in(-1,1):L+=[bx(1.5,3.0,.1,s*2.35,2.0,4.0,corr2,.02,2),bx(.1,3.1,.16,s*1.6,2.0,4.05,stl,.02),bx(.5,.5,.04,s*2.4,2.5,4.06,gls,.01)]
V=[gp(0,3.45,4.0)]+[gp(math.cos(a)*3.3,max(3.45,.6+math.sin(a)*3.7),4.0) for a in np.linspace(.0,math.pi,30) if .6+math.sin(a)*3.7>=3.4];o=mesh('front',V,[(0,i+1,i+2) for i in range(len(V)-2)],corr2);boxuv(o,2);L+=[o,mesh('back',[gp(-3.2,.6,-3.9),gp(3.2,.6,-3.9),gp(3.2,2.4,-3.9),gp(0,4.2,-3.9),gp(-3.2,2.4,-3.9)],[(0,1,2,3,4)],corr)]+[cyl(.3,.85,-1.1,1.03,2.4,pbr('drum',None,'#2f5f9a',.4,.4),'y',28),cyl(.3,.85,-.4,1.03,2.1,pbr('drum2',None,'#c8862a',.4,.4),'y',28),bx(1,.9,.6,1.1,1.05,2.2,wood,.02)];boxuv(L[-4],2);fixn(L[-4]);done(L,'hangar')
done([cyl(.06,4.6,0,2.3,0,wht,'y',20),cyl(.14,.1,0,.05,0,conc),tube([gp(math.cos(a)*.34*0,4.35+math.cos(a)*.34,math.sin(a)*.34) for a in np.linspace(0,6.2832,24)],.02,stl,8)],'sockpole')
def sk(u,v):r=.34-.14*v;a=u*6.2832;return gp(v*1.9,math.cos(a)*r-.1*v*v+.03*math.sin(v*9),math.sin(a)*r)
g=grid(28,20,sk,ora);g.data.materials.append(wht)
for p in g.data.polygons:p.material_index=int((p.index//28)/4)%2
L=[g];done(L,'sock')
snow=pbr('snow','snowc',rough=.7,nor=.7);ic=pbr('icew',None,'#a9d3e2',.15)
for q in range(3):
    random.seed(q+3);n=13;R=[random.uniform(.8,1.15) for _ in range(n)];V=[];F=[]
    for y,k in((.28,.0),(.3,.55),(.27,.93),(.2,1.0),(.0,1.03),(-.35,.9)):
        for i in range(n*3):a=i/(n*3)*6.2832;t=i/3;r=R[int(t)%n]*(1-t%1)+R[(int(t)+1)%n]*(t%1);V.append(gp(math.cos(a)*r*k,y+(.05*noise.noise(Vector((math.cos(a)*3*k,math.sin(a)*3*k,q*3))) if y>.1 else 0),math.sin(a)*r*k))
    m=n*3
    for j in range(5):
        for i in range(m):F.append((j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i))
    o=mesh('floe',V,F,snow,True);o.data.materials.append(ic)
    for p in o.data.polygons:p.material_index=1 if p.index>=m*3 else 0
    fixn(o);autosmooth(o,40);boxuv(o,1);done([o],'floe%d'%q)
world('#a9c8e8',.9)
for o in LO:o.hide_render=True
T_={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO};print(T_,sum(T_.values()))
if DR:
    wt=pbr('water',None,'#1d5570',.08);plane(90,90,(0,0,-.5),(0,0,0),wt,5);area((10,-20,24),(0,0,0),5,5,9000,'#fff0d8')
    def at(n,x,y,z,ry=0,s=1):
        o=next(o for o in LO if o.name==n);c=o.copy();c.hide_render=False;link(c);c.location=gp(x,y,z);c.rotation_euler=(0,0,ry);c.scale=(s,)*3
    for px,py,pz,w,n,e,f in((-5,3,4,1,1,1,None),(4,6.5,-1,2,2,2,1),(-7,7.5,-3,0,0,0,None)):
        for k in('fus','wing%d'%w,'nose%d'%n)+(('wheels',) if f is None else('float%d'%f,)):at(k,px,py,pz,.35)
        ex=1.45+(.6,.72,.7)[n];c,s=math.cos(.35),math.sin(.35);at('eng%d'%e,px+c*(ex-.05),py,pz-s*(ex-.05),.35);at('spin',px+c*(ex+.3),py,pz-s*(ex+.3),.35);at('blade',px+c*(ex+.3),py,pz-s*(ex+.3),.35)
    at('boat11',5,-.9,7);at('boat22',-9,-1.2,-9,.3);at('dock',10,0,-3);at('hangar',-15,0,-14,.3);at('balloon',1,8,-4);at('floe0',-1,-.4,8);at('floe1',-3.5,-.4,7,0,1.5);at('crate',6,.9,7);at('crate',7,.9,7)
    cycles(24,(1700,1000));snap('/tmp/v/r2.png',gp(4,7,26),gp(-1,3.2,0),36,-.2)
else:bakeset('fleet',[],[],LO,None,20)
