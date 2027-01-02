import sys
sys.path.insert(0,'/tmp/v')
from fur import *
import fur as F_;F_.FK=.55
DR='--draft' in sys.argv;wipe();random.seed(5);bx=bxt
skn=furmat('paint',.5);wet=furmat('wet',.2);pl=furmat('plant',.62);eye=pbr('eye',None,'#080504',.04)
def L2(c):return c if not isinstance(c,str) else lin(c)[:3]
def mx(a,b,t):return tuple(Vector(L2(a)).lerp(Vector(L2(b)),max(0,min(1,t))))
def nz(x,y,z,s):return noise.noise(Vector((x*s,y*s,z*s)))*.5+.5
def sst(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def body(B,res,n,f,name='b',sm=3,m=skn):o=blobs(B,m,res,name,sm);dec(o,n);paint(o,lambda *a:L2(f(*a)));return o
def raw(o,f):
    a=o.data.color_attributes.new('_col','FLOAT_COLOR','POINT')
    for i in range(len(o.data.vertices)):a.data[i].color=(*L2(f(i))[:3],1)
    return o
def V3(*a):return Vector(a)
def patch(nu,nv,P,col,m,sm=True):
    """a thin sheet; P(u,v) -> game point, col(u,v) -> colour"""
    o=grid(nu,nv,lambda u,v:gp(*P(u,v)),m,sm);return raw(o,lambda i:col((i%(nu+1))/nu,(i//(nu+1))/nv))
def strap(x,z,h,w,dr,lean,cv,c0,c1,y=0,n=7):
    """a long leaf: stands at x,z, leans the way of dr and bends over"""
    dx,dz=math.cos(dr),math.sin(dr)
    def P(u,v):
        a=lean+cv*v*v;r=h*(lean*v+cv*v**3*.6);q=(u-.5)*w*min(1,(1-v)*2.6+.02)*(.75+.5*min(1,v*3));f=abs(u-.5)*w*.35;return(x+dx*(r-f)-dz*q,y+h*v*(1-.18*(lean+cv*v*v)**2),z+dz*(r-f)+dx*q)
    k=random.random()*.3
    return patch(2,n,P,lambda u,v:mx(mx(c0,c1,v*.8+k),'#8f7a3c',max(0,(v-.86)*5))if u!=.5 else mx(mx(c0,c1,v*.8+k),'#e5edb0',.16),pl)
def leaf(p,d,L,w,c,n=3,drop=.3):
    d=Vector(d).normalized();s=d.cross(V3(0,1,0));s=s.normalized() if s.length>.01 else V3(1,0,0);p=Vector(p);k=random.uniform(.82,1.18)
    return patch(2,n,lambda u,v:tuple(p+d*L*v+s*(u-.5)*w*math.sin(math.pi*min(1,v*.92+.06))*1.0+V3(0,-drop*L*v*v+abs(u-.5)*w*.3,0)),lambda u,v:tuple(k*q for q in L2(mx(c,'#dbe7a0',.22 if u==.5 else 0))),pl)
def tb(P,r,c,n=6,m=pl,r1=None):
    """a painted stem through game points"""
    o=tube([gp(*p) for p in P],r,m,n);return paint(o,(lambda *a:L2(c)) if isinstance(c,(str,tuple)) else c)
def fin(A,B,C,D,n,c0,c1,bow=.12,nv=5,m=wet):
    """a fish fin: base A to B, outer edge C to D, n rays"""
    A,B,C,D=map(lambda q:Vector(q if len(q)==3 else (*q,0)),(A,B,C,D));
    def P(u,v):
        b=A.lerp(B,u);t=C.lerp(D,u);r=int(round(u*n*2))%2;t=b+(t-b)*(1-bow*math.sin(u*math.pi)+(.03 if r else -.02));p=b.lerp(t,v);return(p.x,p.y,p.z+(.006 if r else -.004)*v)
    return patch(n*2,nv,P,lambda u,v:mx(mx(c0,c1,v),'#2b2413',0 if int(round(u*n*2))%2 else .28),m)
def fish(S,f,step,n=32,m=wet):
    o=loft(smooth(interp(S,step),2),m,n,'fish');
    import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.triangulate(b,faces=[q for q in b.faces if len(q.verts)>4]);b.to_mesh(o.data);b.free();o.data.shade_smooth();return paint(o,lambda *a:L2(f(*a)))
def eyes(o,x,y,r,iris=None,pr=.62):
    L=[]
    for s in(-1,1):
        e=stick(o,x,y,s,r,iris and pbr('iris'+iris,None,iris,.15) or eye);L.append(e)
        if iris:p=ball(r*pr,e.location.x,e.location.z,-e.location.y+s*r*.48,eye,n=12);L.append(p)
    return L
R_=random.Random(4);rr=R_.uniform
# ---- plants
G0,G1='#3f6a24','#86a83f'
for k in(0,1):
    random.seed(k+3);L=[]
    for i in range(9 if k else 8):
        x,z=rr(-.75,.75),rr(-.7,.7);h=rr(3.6,4.9);dr=rr(0,6.28);ln=rr(.01,.06);tip=(x+math.cos(dr)*ln*h,h,z+math.sin(dr)*ln*h);mid=(x+math.cos(dr)*ln*h*.35,h*.5,z+math.sin(dr)*ln*h*.35)
        L.append(tb([(x,-.1,z),mid,tip,(tip[0]+.01,h+.75,tip[2])],.034,'#8fa650',6))
        if i<5:
            hd=lathe([(0,-.5),(.06,-.5),(.115,-.44),(.125,-.3),(.128,.3),(.11,.44),(.05,.5),(0,.5)],skn,0,0,0,14);sel(hd);q=hd.modifiers.new('s','SUBSURF');q.levels=1;bpy.ops.object.modifier_apply(modifier='s');hd.location=gp(tip[0],h-.1,tip[2]);bpy.context.view_layer.update();paint(hd,lambda x,y,z,*a:mx('#3a1d0c','#7a4620',nz(x,y,z,16)*1.1))
            L+=[hd,fur(hd,420,.05,.012,lambda x,y,z,*a:mx('#4a2510','#8a5428',nz(x,y,z,12)),.35,lambda *a:(0,1,0)),tb([(tip[0],h+.45,tip[2]),(tip[0]+.005,h+.85,tip[2])],.03,'#c9ae6a',6)]
        for b in range(4):L.append(strap(x+rr(-.1,.1),z+rr(-.1,.1),rr(2.9,4.6),rr(.1,.16),rr(0,6.28),rr(.02,.16),rr(.02,.42),G0,G1,-.1))
    done(L,'cat%d'%k)
for k in(0,1):
    random.seed(k+9);L=[]
    for i in range(7):
        x,z=rr(-.8,.8),rr(-.6,.6);h=rr(1.4,2.5);a=rr(0,6);c=lambda y:(x+.14*math.sin(y*1.7+a),y,z+.12*math.cos(y*1.4+a));L.append(tb([c(h*t/7) for t in range(8)],.02,'#7d8a3a',5));y=.25
        while y<h:
            n=3 if k else 2
            for j in range(n):b=y*5+j*6.28/n;L.append(leaf(c(y),(math.cos(b),.35,math.sin(b)),rr(.34,.5),.15 if not k else .085,mx('#2f7038','#79b04a',y/h),3,.35))
            y+=rr(.19,.27)
    done(L,'pond%d'%k)
L=[]
for i in range(46):a=rr(0,6.28);r=rr(0,.55);L.append(strap(math.cos(a)*r,math.sin(a)*r,rr(1.1,2.3),rr(.035,.06),a+rr(-.6,.6),rr(.02,.25),rr(.1,.9),G0,'#a3b552',-.05,6))
for i in range(9):
    a=rr(0,6.28);r=rr(0,.3);x,z=math.cos(a)*r,math.sin(a)*r;h=rr(1.7,2.5);t=(x*1.6,h,z*1.6);L.append(tb([(x,0,z),(x*1.2,h*.6,z*1.2),t],.014,'#8d9a4a',4))
    for j in range(3):q=ball(.05,t[0]+j*.03,h-.02-j*.16,t[2],skn,.8,2.2,.8,8);paint(q,lambda x,y,z,*b:mx('#6b3d1c','#b3803c',nz(x,y,z,30)));L.append(q)
done(L,'sedge')
L=[]
for i in range(11):
    a=rr(0,6.28);ln=rr(.1,.55);h=rr(1.6,2.9);P=lambda t,a=a,ln=ln,h=h:(math.cos(a)*ln*h*t*(.5+.5*t)*.9,h*t,math.sin(a)*ln*h*t*(.5+.5*t)*.9);L.append(tb([P(t/5) for t in range(6)],.035,lambda x,y,z,*b:mx('#4a3524','#9a6a3a',y*.6),6))
    for j in range(34):t=rr(.18,1);b=rr(0,6.28);p=P(t);L.append(leaf(p,(math.cos(b),rr(.1,1),math.sin(b)),rr(.3,.46),.085,mx('#55803a','#9ab86a',rr(0,1)),2,.25))
done(L,'willow')
L=[]
for i in range(5):
    x,z=rr(-.3,.3),rr(-.3,.3);h=rr(.55,.95);L.append(tb([(x*.6,0,z*.6),(x,h,z)],.014,'#5f8038',4))
    for j in range(6):b=rr(0,6.28);L.append(leaf((x*.8,h*rr(.3,.85),z*.8),(math.cos(b),.4,math.sin(b)),.2,.1,'#4f7c35',2))
    for j in range(5):
        b=j*1.2566+i;d=V3(math.cos(b),.45,math.sin(b));s=V3(-math.sin(b),0,math.cos(b));L.append(patch(4,3,lambda u,v,d=d,s=s:tuple(V3(x,h,z)+d*.17*v*(1-.16*(1-abs(u-.5)*2)**3*(v>.9))+s*(u-.5)*.2*math.sin(min(1,v*.75+.1)*1.6)),lambda u,v:mx('#f6d9df','#e0628f',v*1.1),skn))
    q=ball(.035,x,h+.03,z,skn,1,.7,1,8);paint(q,lambda *a:L2('#e5b53a'));L.append(q)
done(L,'rose')
# ---- small animals
sk=furmat('shell',.16)
o=body([(0,0,0,.34,.42,.2),(-.08,-.2,0,.22,.24,.16),(.1,.3,0,.2,.2,.16)],.035,2600,lambda x,y,z,a,b,c:mx(mx('#f3c9a2','#d8814a',sst(.25,.02,((x+.06)/.5)**2+((y+.05)/.7)**2)*.9),'#6d8a2e',sst(.07,.03,abs(x-.12-.22*math.cos(y*3.2)+.1))*sst(.35,.2,abs(y))*.8),m=wet)
L=[o,ball(.07,.27,.33,0,eye,n=14)]+[tb([(-.16,-.38,0),(-.3,-.66,0),(-.42,-.95,0)],.018,'#edbd92',6,wet)]
for i in range(3):q=ball(.075,-.16+.04*i,.0-.15*i+.1,.0,wet,1,1,2.2,12);paint(q,lambda *a:L2('#c9602c'));L.append(q)
for s in(-1,1):
    L.append(tb([(.14,.3,s*.12),(.1,.55,s*.34),(.02,.78,s*.5)],.024,'#eab488',6,wet))
    for j in range(7):t=j/6;b=V3(.1-.08*t,.55+.23*t,s*(.34+.16*t));L.append(tb([b,b+V3(-.28+.3*t,.2,s*.02),b+V3(-.5+.5*t,.3,s*.06)],.007,'#f0c8a0',4,wet))
    for j in range(5):L.append(tb([(.2-.04*j,-.1-.06*j,s*.07),(.34-.05*j,-.2-.06*j,s*.06)],.011,'#e8b285',4,wet))
done(L,'flea')
P=[];C=[];nT,nS=110,14
def spiral(t):a=-t*3.1*6.283+.9;g=math.exp(-t*2.7);return a,g
V=[];F=[];C=[]
for i in range(nT+1):
    a,g=spiral(i/nT);r=.36*g;rt=.225*g;ca,sa=math.cos(a),math.sin(a);zc=.12*(i/nT)
    for j in range(nS):
        b=j/nS*6.283;q=r+rt*math.cos(b);V.append(gp(-.14+q*ca,.56+q*sa,zc*0+rt*1.15*math.sin(b)));C.append(mx(mx('#8a5528','#5a3216',.5+.5*math.sin(i*1.1)),'#d8a868',(.35+.3*math.cos(b))*(.5+.5*nz(i*.3,0,0,1))))
for i in range(nT):
    for j in range(nS):F.append((i*nS+j,i*nS+(j+1)%nS,(i+1)*nS+(j+1)%nS,(i+1)*nS+j))
sh=mesh('sh',V,F,sk,True);fixn(sh);raw(sh,lambda i:C[i])
f=lambda x,y,z,a,b,c:mx('#a8875e','#5f4a30',nz(x,y,z,14)*.9+(.3 if b>.4 else 0));o=body([(.0,.1,0,.6,.1,.19),(.45,.15,0,.3,.14,.17),(.72,.26,0,.19,.17,.15),(-.5,.07,0,.3,.06,.12)],.04,1500,f,m=wet);L=[sh,o]
for s in(-1,1):L+=[tb([(.8,.36,s*.07),(.9,.52,s*.12),(.97,.66,s*.15)],.022,'#8a6f4c',7,wet),ball(.034,.97,.68,s*.15,eye,n=10),tb([(.86,.25,s*.06),(.98,.22,s*.09)],.018,'#a88860',6,wet)]
done(L,'snail')
def bug(segs,f,m=skn):return body(segs,.03,1500,f,m=m)
o=bug([(.02,.02,0,.2,.17,.16),(.31,-.03,0,.1,.1,.1)],lambda x,y,z,a,b,c:mx('#4b3a2a','#8f7a60',sst(.45,.7,nz(x*3,y*.5,z*6,3))));L=[o,fur(o,500,.07,.006,lambda *a:'#8d7c66',.3)]
ab=lathe([(0,0),(.055,.03),(.075,.15),(.08,.35),(.07,.55),(.04,.66),(0,.7)],skn,0,0,0,14);sel(ab);q=ab.modifiers.new('s','SUBSURF');q.levels=2;q.subdivision_type='SIMPLE';bpy.ops.object.modifier_apply(modifier='s');ab.rotation_euler=(0,-1.9,0);ab.location=gp(-.12,-.02,0);bpy.context.view_layer.update();paint(ab,lambda x,y,z,*a:L2('#ddd6c2') if (((x+.12)*-1.05)/.1)%1<.3 else L2('#33281e'));L+=[ab]+[ball(.055,.35,0,s*.07,eye,n=12) for s in(-1,1)]
L.append(tb([(.38,-.08,0),(.5,-.28,0),(.6,-.5,0)],.012,'#1d1611',6,skn))
for s in(-1,1):
    L.append(tb([(.36,.04,s*.04),(.5,.14,s*.13),(.62,.12,s*.2)],.006,'#40342a',4,skn));
    for j in range(8):b=V3(.38+.03*j,.06+.008*j,s*(.05+.018*j));L.append(tb([b,b+V3(.03,.06,s*.07)],.003,'#54483c',3,skn))
    for i in range(3):
        x=(i-1)*.1;P=[(x,-.1,s*.08),(x*2.4,.16,s*.36),(x*3.6,-.3,s*.62),(x*4.4,-.66,s*.68),(x*4.9,-.72,s*.76)];L.append(tb(P,.011,lambda x,y,z,*a:L2('#ded4bd') if int(y*9+50)%3==0 else L2('#2f251b'),4,skn))
done(L,'mosq')
def wingp(name,Ln,w,x0,cross,stig):
    f=lambda v:w*(math.sin(min(1,v*1.18+.05)*math.pi*.56)**.7)*(1-max(0,v-.86)*5.2)**.5 if v<1.05 else 0
    P=lambda u,v:(x0+f(v)*(.42-u),.0,v*Ln);wm=pbr('wing',None,'#dff0f2',.12);o=grid(3,14,lambda u,v:gp(*P(u,min(v,.999))),wm);L=[o];vn=furmat('paint')
    for u in(0,.22,.45,.7,1):L.append(tb([P(u,v*.999) for v in np.linspace(.0,1,12)],.011 if u==0 else .006,'#2e2a22',4,vn))
    for v in np.linspace(.08,.94,cross):L.append(tb([P(0,v),P(.5,v+.012),P(1,v)],.0035,'#4a4438',3,vn))
    if stig:L.append(tb([P(.04,.84),P(.05,.9)],.02,'#7a3a1c',5,vn))
    return done(L,name)
wingp('mwing',.85,.3,-.1,8,0);wingp('dwing',1.68,.4,0,26,1)
L=[body([(.11*math.sin(i*.275),-.06-i*.0575,0,.1+.035*(i>12)) for i in range(18)],.03,1500,lambda x,y,z,a,b,c:mx('#a98c60','#54401f',sst(.55,.95,.5+.5*math.cos((y+.1)/.115*6.283))),m=wet)]
hx=.11*math.sin(8*.55);q=ball(.13,hx,-1.16,0,wet,1,.9,1.1,14);paint(q,lambda *a:L2('#4a3820'));L+=[q,tb([(0,-.06,0),(.02,.22,0)],.028,'#4a3820',6,wet)]+[ball(.03,hx+.05,-1.15,s*.12,eye,n=8) for s in(-1,1)]
for i in range(9):
    for s in(-1,1):b=V3(.11*math.sin(i*.55),-.1-i*.115,s*.06);L.append(tb([b,b+V3(.04,.03,s*.14)],.005,'#6b5636',3,skn))
done(L,'larva')
o=bug([(.1,0,0,.28,.22,.2),(.28,.03,0,.15,.17,.17),(-.1,.02,0,.18,.15,.14)],lambda x,y,z,a,b,c:mx('#3a2a18','#8fd04a',sst(.05,.0,abs(x-.1-y*.25)-.04)+sst(.05,0,abs(x+.07-y*.25)-.025)) if abs(z)>.08 else '#4b3620',wet);L=[o,fur(o,900,.05,.006,lambda *a:'#6a5238',.35)]
h=ball(.13,.5,.02,0,wet,.8,1,1.1,14);paint(h,lambda *a:L2('#b9c84a'));em_=furmat('ceye',.06)
for s in(-1,1):e=ball(.16,.52,.09,s*.1,em_,.9,1.05,.95,20);paint(e,lambda x,y,z,*a:mx('#123a66','#4fc3d8',sst(-.02,.16,y)*.9));L.append(e)
L.append(h);N=10
for i in range(N):
    x=-.28-i*.165;r=(.095 if i<2 else .07 if i==2 else .075)*(1-.02*i);q=lathe([(0,-.085),(r*.85,-.085),(r,-.06),(r,.06),(r*.85,.085),(0,.085)],wet,0,0,0,16);sel(q);m=q.modifiers.new('s','SUBSURF');m.levels=1;m.subdivision_type='SIMPLE';bpy.ops.object.modifier_apply(modifier='s');q.rotation_euler=(0,math.pi/2,0);q.location=gp(x,-.004*i,0);bpy.context.view_layer.update();paint(q,lambda X,y,z,a,b,c,x=x:L2('#35a6e0') if y>.02 and abs(z)>.014 and X-x<.045 else L2('#7ccf5a') if y<.0 and abs(z)>.04 and X>x+.02 else L2('#22160d'));L.append(q)
for s in(-1,1):
    L.append(fin((-1.93,-.03,s*.02),(-1.93,-.05,s*.05),(-2.12,-.03,s*.03),(-2.1,-.05,s*.09),2,'#22160d','#22160d',0,2))
    for k in range(3):x=.16+k*.1;L.append(tb([(x,-.15,s*.09),(x+.06,-.24,s*.28),(x+.14,-.42,s*.2),(x+.2,-.52,s*.24)],.014,'#1d150f',5,skn))
done(L,'dragon')
f=lambda x,y,z,a,b,c:mx('#7c6a36','#3f3418',.25+nz(x,y,z,8)*.5+(.5 if (x*9)%1<.16 and x<.15 else 0)-(.3 if abs(z)<.03 else 0))
o=body([(-.5,0,0,.34,.16,.2),(-.2,.02,0,.34,.2,.25),(-.8,0,0,.2,.1,.12),(.28,.04,0,.24,.17,.19),(.66,.03,0,.15,.13,.22)],.045,3000,f,m=wet);L=[o]+eyes(o,.72,.09,.075)
for s in(-1,1):
    for k in range(3):x=.42-k*.2;L.append(tb([(x,-.02,s*.14),(x+.08-.16*k,.16,s*.42),(x+.14-.26*k,-.2,s*.64),(x+.2-.34*k,-.24,s*.72)],.026,lambda x,y,z,*a:mx('#8d7a40','#43381b',1 if int(abs(z)*14)%3==0 else .1),6,wet))
    L.append(patch(3,5,lambda u,v:(.14-.5*v,.16+.06*math.sin(u*3.1)-.05*v,s*(.03+.14*u)),lambda u,v:mx('#5e4f26','#8a7840',u),wet))
for k in(-1,0,1):L.append(tb([(-.95,0,k*.04),(-1.2,.01,k*.07)],.025*(1),'#5a4b24',5,wet))
done(L,'nymph')
# ---- fish
def mf(x,y,z,a,b,c):
    s=.5+.5*math.sin(x*60)*math.sin(y*60)
    if abs(y-.02-.02*math.sin(x*2))<.045 and x>-.66 and x<.6:return mx('#20281d','#3b4630',s)
    return mx(mx('#f3f1df','#b8c49a',sst(-.16,-.02,y)),mx('#4f6238','#7d8d58',s),sst(.03,.12,y))
o=fish([(.72,.0,.03,.03,2),(.66,.0,.09,.09,2),(.5,.0,.135,.17,2),(.2,0,.155,.235,2),(-.1,.0,.14,.225,2),(-.4,.0,.09,.14,2),(-.66,.01,.035,.085,2)],mf,.035,26)
L=[o]+eyes(o,.54,.04,.05,'#d8c98a')+[fin((.1,.21),(-.22,.18),(-.05,.46),(-.36,.3),8,'#c8bb80','#e3dcb0'),fin((-.14,-.2),(-.36,-.13),(-.28,-.38),(-.46,-.24),6,'#c8bb80','#e3dcb0')]+[fin((.3,-.06,s*.14),(.26,-.12,s*.13),(.04,-.1,s*.3),(.06,-.2,s*.24),5,'#cfc38c','#e3dcb0') for s in(-1,1)]
done(L,'minnow')
def tail(name,L,h,hp,c0,c1,n,fork=.42):done([fin((.03,hp),(.03,-hp),(-L,h),(-L,-h),n,c0,c1,fork,7)],name)
tail('minnowt',.42,.28,.075,'#b9ab6c','#e3dcb0',12)
def gf(x,y,z,a,b,c):
    r=round(y/.07);d=math.hypot(((x/.085+(r%2)*.5)%1-.5),(y/.07-r));return mx(mx('#f7c05a','#ee7414',sst(-.34,.0,y)),'#ffd27a' if d<.25 else '#c44f08',.35 if x<.42 else 0)
o=fish([(.86,-.02,.03,.03,2),(.8,-.02,.11,.11,2),(.55,.0,.22,.33,2),(.2,0,.27,.46,2),(-.15,0,.23,.42,2),(-.45,.0,.13,.25,2),(-.72,.02,.05,.14,2)],gf,.03,40)
L=[o]+eyes(o,.6,.1,.075,'#e8b545')+[fin((.3,.42),(-.4,.25),(.05,.85),(-.62,.55),14,'#e8741a','#f9a94a'),fin((-.2,-.38),(-.45,-.24),(-.4,-.66),(-.68,-.42),7,'#e8741a','#f9a94a'),fin((.2,-.44),(.02,-.44),(.02,-.72),(-.18,-.66),6,'#e8741a','#f9a94a')]+[fin((.4,-.14,s*.24),(.34,-.24,s*.22),(.08,-.2,s*.46),(.1,-.36,s*.4),6,'#e8741a','#f9a94a') for s in(-1,1)]
done(L,'gold');tail('goldt',.62,.46,.13,'#e8741a','#fbb55c',16)
def pf(x,y,z,a,b,c):
    r=round(y/.1);d=math.hypot(((x/.24+(r%2)*.5)%1-.5)*1.5,(y/.1-r)*1.3);k=sst(-.24,-.12,y);base=mx('#f1ecd0',mx('#66733a','#3c4a22',sst(.05,.34,y)),k);return mx(base,'#dfe2a4',sst(.42,.28,d)*k*(1 if x<1.5 else .25)*(y<.3))
o=fish([(2.66,.05,.1,.05,2.4),(2.55,.05,.17,.09,2.4),(2.2,.06,.19,.16,2.4),(1.8,.05,.25,.28,2.2),(1.3,0,.31,.37,2.2),(.6,0,.34,.42,2.2),(-.4,0,.33,.41,2.2),(-1.2,0,.24,.33,2.2),(-1.96,.02,.08,.15,2)],pf,.06,40)
L=[o,tb([(2.6,.0,.16),(2.2,-.03,.205),(1.95,-.06,.245)],.016,'#2c3318',5,wet),tb([(2.6,.0,-.16),(2.2,-.03,-.205),(1.95,-.06,-.245)],.016,'#2c3318',5,wet)]+eyes(o,1.86,.2,.07,'#d8b94a')+[fin((-1.05,.34),(-1.65,.22),(-1.3,.74),(-1.95,.5),12,'#8f6a30','#c9a050'),fin((-1.05,-.34),(-1.6,-.2),(-1.3,-.7),(-1.9,-.48),11,'#8f6a30','#c9a050')]+[fin((1.35,-.24,s*.27),(1.28,-.32,s*.22),(1.0,-.4,s*.46),(.95,-.5,s*.36),7,'#8f6a30','#c9a050') for s in(-1,1)]+[fin((.0,-.4,s*.12),(-.15,-.4,s*.12),(-.3,-.62,s*.26),(-.42,-.55,s*.22),6,'#8f6a30','#c9a050') for s in(-1,1)]
done(L,'pike');tail('piket',.66,.5,.15,'#8f6a30','#c9a050',16,.4)
# ---- frog
def ff(x,y,z,a,b,c):
    if b<-.25 or (y<.34 and x>-.1 and b<.15 and abs(z)<.33):return mx('#e3dab0','#c9bc84',nz(x,y,z,9)*.6)
    k=mx('#74992f','#42611a',nz(x,y,z,5)*1.1)
    sp=min(abs(z-.0-.04*math.sin(x*5)),abs(abs(z)-.2-.03*math.sin(x*6+1)));k=mx(k,'#3a3a1a',sst(.05,.03,sp)*(y>.45)*.9)
    if abs(y-.66-.22*(x-.45))<.05 and abs(z)>.15 and x>-.2:k='#33291a'
    if y<.6+.2*(x-.45) and y>.5 and x>.3:k=mx(k,'#f4ecc0',.8)
    return k
B=[(-.12,.38,0,.42,.3,.36),(.18,.48,0,.34,.27,.34),(.46,.6,0,.28,.19,.3),(.64,.57,0,.15,.12,.21),(-.4,.28,0,.22,.2,.26)]+[(.44,.78,s*.19,.12,.12,.11) for s in(-1,1)]
def lim(P,r0,r1,n=9):P=[Vector(p) for p in P];O=[];[O.append((*P[i].lerp(P[i+1],t/n),r0+(r1-r0)*((i+t/n)/(len(P)-1)))) for i in range(len(P)-1) for t in range(n)];return O
for s in(-1,1):B+=lim([(-.38,.26,s*.24),(.12,.26,s*.5)],.17,.13)+lim([(.12,.24,s*.52),(-.42,.1,s*.5)],.11,.07)+lim([(-.42,.07,s*.5),(.08,.05,s*.62)],.065,.05)+lim([(.3,.4,s*.26),(.24,.2,s*.44),(.44,.06,s*.42)],.085,.06)
o=body(B,.035,7500,ff,sm=2,m=wet);L=[o]
for s in(-1,1):
    L+=[stick(o,.5,.82,s,.078,pbr('fe',None,'#8a6420',.08),.05)];e=L[-1];L.append(ball(.06,e.location.x+.012,e.location.z,-e.location.y+s*.03,eye,1.1,.8,1,12))
    for k in(-1,0,1):L+=[tb([(.44,.05,s*.42),(.58,.03,s*(.42+k*.09))],.022,'#8a9a48',5,wet),ball(.032,.59,.03,s*(.42+k*.09),skn,n=8),tb([(.05,.05,s*.62),(.26,.025,s*(.64+k*.11))],.02,'#7d9040',5,wet)];paint(L[-2],lambda *a:L2('#9aa858'))
done(L,'frog')
# ---- ducks
orgb=pbr('billy',None,'#d8a722',.35);orgh=pbr('billh',None,'#b5713a',.45);blk=pbr('blk',None,'#16130f',.4)
def db(x,y,z,a,b,c):
    if x>.44-.1*(y-.2):return mx('#4a2413','#7a4426',nz(x,y,z,12))
    if x<-.62:return '#14161a' if y<.42 and abs(z)<.3 or x>-.8 else '#f2efe6'
    return mx('#e7e6e0','#a5a7a6',.25+nz(x*.6,y,z,30)*.7) if b<.55 or abs(z)>.3 else mx('#8d8a80','#6e6658',nz(x,y,z,10))
def hb(x,y,z,a,b,c):return mx('#c9a06a','#4f3620',sst(.4,.68,nz(x*2.4,y*4,z*3,5))) if b>-.3 else '#d4b283'
def spec(x,y,z,base):
    if -.62<x<-.34 and .3<y<.44:return '#f4f4f0' if x<-.58 or x>-.38 else '#2a52b8'
    return base
for hen in(0,1):
    f=hb if hen else db;B=[(-.1,.14,0,.75,.34,.46),(.35,.2,0,.44,.38,.4),(-.65,.28,0,.34,.2,.28),(.6,.38,0,.24,.26,.24),(-.92,.38,0,.22,.1,.18)]
    o=body(B,.055,4200,f);fl=lambda *a:(-1,.05,0);L=[o,fur(o,3600,.1,.026,f,.95,fl,curl=.1)]
    wf=(lambda x,y,z,*a:spec(x,y,z,mx('#b08a58','#4a3320',sst(.4,.65,nz(x*2,y*5,z,6))))) if hen else (lambda x,y,z,*a:spec(x,y,z,mx('#b4b3ad','#7d776c',sst(.25,.5,y)+.3*nz(x,y,z,8))))
    for s in(-1,1):w=body([(.1,.34,s*.4,.32,.2,.08),(-.25,.36,s*.42,.42,.17,.08),(-.62,.4,s*.33,.34,.1,.07),(-.9,.45,s*.22,.22,.05,.05)],.045,900,wf);L+=[w,fur(w,1500,.15,.032,wf,.97,lambda *a:(-1,.12,-s*.1),curl=.05)]
    for k in range(7):L.append(strap(0,0,.34,.1,0,0,0,'#c9ab7c' if hen else '#f4f2ea','#6a4b2c' if hen else '#dcdad0'));q=L[-1];q.rotation_euler=(0,-1.25,(k-3)*.13);q.location=gp(-.9,.38,(k-3)*.05);bpy.context.view_layer.update()
    if not hen:L+=[tb([(-.85,.46,0),(-1.02,.56,0),(-1.0,.68,0),(-.9,.66,0)],.022,'#12141a',6,skn)]
    done(L,'duck%d'%hen)
    hf=(lambda x,y,z,a,b,c:mx(mx('#c6a474','#7c5c38',nz(x,y,z,22)),'#3d2a1a',sst(.05,.03,abs(y-.58))*.8+(.7 if y>.72 else 0))) if hen else (lambda x,y,z,a,b,c:'#f4f3ec' if y<.07 and y>-.02 else '#5a2c18' if y<=-.02 else mx('#063d2c','#1c8a5a',sst(.0,.9,b*.5+.5+.2*c)+.15*nz(x,y,z,10)))
    o=body([(-.04,-.06,0,.2,.22,.2),(.0,.16,0,.155,.26,.155),(.06,.42,0,.18,.22,.17),(.12,.56,0,.24,.2,.19),(.26,.52,0,.14,.13,.13)],.035,2600,hf,m=skn);L=[o,fur(o,2600,.05,.011,hf,.94,lambda x,y,z:(-.6,-1,0))]
    bl=loft(smooth(interp([(.66,.455,.075,.016,2.5),(.6,.455,.105,.03,2.5),(.48,.47,.095,.045,2.3),(.36,.5,.08,.075,2),(.3,.52,.08,.09,2)],.02),1),orgh if hen else orgb,20);L+=[bl,tb([(.64,.44,.085),(.45,.455,.095),(.34,.47,.085)],.007,'#3c2b12',4,skn),tb([(.64,.44,-.085),(.45,.455,-.095),(.34,.47,-.085)],.007,'#3c2b12',4,skn),ball(.03,.67,.462,0,blk,.6,.5,1,8)]+eyes(o,.22,.6,.042)
    done(L,'duckh%d'%hen)
# ---- muskrat, mink
def mus(x,y,z,a,b,c):
    k=mx('#5a3519','#8d5c2f',nz(x,y,z,7)*.9+.1);k=mx(k,'#b98e5c',sst(.18,-.1,y)*.8);return mx(k,'#3a2210',sst(.45,.62,y)*.5)
B=[(-.3,.2,0,.56,.4,.44),(.2,.24,0,.5,.38,.4),(.66,.3,0,.34,.29,.31),(.98,.27,0,.22,.19,.2),(1.16,.24,0,.11,.1,.13),(-.7,.14,0,.26,.24,.28)]+[(.45,-.06,s*.24,.1,.16,.09) for s in(-1,1)]+[(-.45,-.08,s*.3,.2,.13,.12) for s in(-1,1)]
o=body(B,.05,4200,mus);fl=lambda x,y,z:(-1,-.25,z*.3);L=[o,fur(o,7500,lambda x,y,z:.05 if x>.9 else .11,.009,mus,.84,fl)]+eyes(o,.94,.41,.038)+[ball(.055,1.27,.27,0,blk,.7,.7,1,12)]
for s in(-1,1):
    e=ball(.085,.62,.56,s*.2,skn,.6,1,.4,12);paint(e,lambda *a:L2('#4a2d17'));L+=[e,body([(.56,-.17,s*.25,.12,.04,.07),(-.3,-.2,s*.34,.2,.045,.1)],.04,300,lambda *a:'#3b2a20')]
    for k in range(5):L.append(tb([(1.15,.22+.02*k,s*.1),(1.2,.2+.05*k,s*.26),(1.12,.14+.06*k,s*.42)],.005,'#efe8dc',3,skn))
for s in(-1,1):t=box(.02,.03,.07,0,0,0,pbr('tooth',None,'#e0a038',.3),.005);t.location=gp(1.24,.16,s*.018);L.append(t)
done(L,'musk')
done([fish([(0.02,0,.07,.09,2),(-.5,-.02,.045,.09,2),(-1.0,-.05,.03,.07,2),(-1.5,-.02,.008,.015,2)],lambda x,y,z,*a:mx('#3a2c22','#6b5644',.5+.5*math.sin(x*70)),.05,10)],'muskt')
def mk(x,y,z,a,b,c):
    if x>1.15 and y<.56:return '#efe6d6'
    return mx('#3b2010','#6b4022',nz(x,y,z,6)*.9)
B=lim([(-.85,.4,0),(-.3,.46,0),(.3,.42,0),(.8,.52,0),(1.1,.66,0)],.235,.17,6)+[(1.24,.68,0,.18,.15,.16),(1.4,.64,0,.11,.08,.09),(-.7,.38,0,.28,.26,.24)]
for s in(-1,1):B+=lim([(.72,.42,s*.1),(.68,.22,s*.13),(.78,.06,s*.13)],.1,.055,5)+lim([(-.7,.36,s*.13),(-.86,.2,s*.15),(-.74,.05,s*.15)],.13,.06,5)+[(.86,.04,s*.13,.1,.04,.06),(-.64,.04,s*.15,.12,.04,.06)]
o=body(B,.045,4600,mk);L=[o,fur(o,8500,lambda x,y,z:.035 if x>1.15 or y<.15 else .085,.008,mk,.86,lambda x,y,z:(-1,-.3,0))]+eyes(o,1.33,.74,.032)+[ball(.04,1.5,.66,0,blk,.7,.7,1,10)]
for s in(-1,1):
    e=ball(.07,1.14,.83,s*.12,skn,.5,1,.8,12);paint(e,lambda *a:L2('#4a2a16'));L.append(e)
    for k in range(4):L.append(tb([(1.42,.62+.015*k,s*.07),(1.46,.6+.04*k,s*.2),(1.4,.56+.05*k,s*.32)],.0045,'#e8dfd0',3,skn))
done(L,'mink')
B=lim([(.05,0,0),(-.6,-.06,0),(-1.3,.02,0)],.13,.1,8);o=body(B,.05,500,mk);done([o,fur(o,3200,.16,.009,lambda x,y,z,*a:mx(mk(0,y,z,0,0,0),'#1a0e07',sst(-.7,-1.2,x)),.68,lambda *a:(-1,0,0))],'minkt')
# ---- lodge of cattail stems, mud and sticks
o=blobs([(0,-.2,0,1.75,1.3,1.4),(.5,-.5,.2,1.5,.9,1.3)],pbr('mudl','brown_mud_leaves_01','#9a8468',.95,uv=1) if 0 else skn,.16,'ld',2);snowy(o,.09,1.7);dec(o,1600);paint(o,lambda x,y,z,*a:mx('#2f2214','#5a4428',nz(x,y,z,3)));L=[o]
import colorsys
for i in range(190):
    a=rr(0,6.28);e=rr(0,1.45);p=V3(math.cos(a)*math.cos(e)*1.78,math.sin(e)*1.25-.15,math.sin(a)*math.cos(e)*1.45);t=rr(-.9,.9);d=V3(-math.sin(a)*math.cos(t),math.sin(t)*.8*math.cos(e),math.cos(a)*math.cos(t)).normalized();ln=rr(.5,1.1);c=R_.choice(['#8d7444','#b79a5e','#6b5230','#a08a50','#5a4630'])
    if i%5<2:L.append(strap(0,0,ln*1.6,.1,0,.1,.3,c,c));q=L[-1];q.matrix_world=mathutils.Matrix.Translation(gp(*(p*1.01)))@Vector(gp(*d)).to_track_quat('Z','Y').to_matrix().to_4x4()
    else:L.append(tb([p-d*ln+p.normalized()*-.05,p*1.03,p+d*ln+p.normalized()*-.05],rr(.02,.055),c,5,skn))
done(L,'lodge')
# ---- great blue heron
def hr(x,y,z,a,b,c):
    if x>.72 and y<3.05 and abs(z)<.16:return '#e9e7df' if nz(x*6,y,z*8,3)>.45 else '#26303c'
    k=mx('#8397a8','#5b7084',nz(x,y,z,4)*.9)
    if .25<x<.7 and abs(z)>.24 and y>2.78 and y<2.98:k='#1e2833'
    if y<2.45 and x>-.35 and x<.4:k='#9a5a36'
    return mx(k,'#3a4756',sst(-.7,-1.1,x))
B=lim([(.62,2.98,0),(.1,2.78,0),(-.5,2.5,0),(-.95,2.28,0)],.37,.19,6)+[(.1,2.68,0,.55,.36,.36)]+[(.0,2.36,s*.17,.2,.3,.12) for s in(-1,1)]
o=body(B,.06,4200,hr);fl=lambda x,y,z:(-1,-.55,0);L=[o,fur(o,4200,lambda x,y,z:.16,.026,hr,.93,fl,curl=.1)]
for s in(-1,1):
    wf=lambda x,y,z,*a:mx(mx('#7e93a6','#566b7f',nz(x*2,y*4,z,4)),'#2a3542',sst(-.55,-1.0,x+.0*(y-2.3)))
    w=body(lim([(.5,2.92,s*.33),(.0,2.72,s*.36),(-.55,2.42,s*.28),(-1.1,2.12,s*.14)],.22,.1,6),.06,900,wf);w.scale=(1,.55,1);w.location.y=-s*.14;bpy.context.view_layer.update();paint(w,lambda *a:L2(wf(*a)));L+=[w,fur(w,2300,.24,.034,wf,.97,lambda *a:(-1,-.58,0),curl=.05)]
    lg=lambda x,y,z,*a:mx('#5e5a40','#8b8258',nz(x*3,y*6,z,5))
    L+=[tb([(.0,2.3,s*.17),(.07,1.75,s*.17),(.1,1.22,s*.16)],.05,lg,8,skn),ball(.075,.1,1.2,s*.16,skn,n=12),tb([(.1,1.2,s*.16),(.06,.6,s*.16),(.04,.05,s*.16)],.042,lg,8,skn)];paint(L[-2],lambda *a:L2('#6b6448'))
    for a in(-.45,0,.45,math.pi):L.append(tb([(.04,.06,s*.16),(.04+math.cos(a)*.2,.05,s*.16+math.sin(a)*.2),(.04+math.cos(a)*(.42 if a<3 else .25),.015,s*.16+math.sin(a)*(.42 if a<3 else .25))],.022,'#5e5a40',6,skn))
for k in range(9):L.append(strap(0,0,rr(.5,.8),.035,0,0,.1,'#a9b9c6','#dbe3e8'));q=L[-1];q.rotation_euler=(rr(-.3,.3),math.pi+rr(-.25,.1),0);q.location=gp(rr(.6,.85),2.95,rr(-.14,.14));bpy.context.view_layer.update()
done(L,'heron')
C_=[V3(-.05,-.15,0),V3(.16,.15,0),V3(.22,.42,0),V3(.08,.72,0),V3(-.04,1.0,0),V3(-.03,1.3,0),V3(.1,1.58,0),V3(.24,1.7,0)]
def hn(x,y,z,a,b,c):
    if y>1.52:
        if abs(y-1.79-.02*x)<.06 and x<.42 and abs(z)>.03:return '#1a232d'
        return '#f4f3ee'
    if x>.0 and abs(z)<.05 and c>-9 and a>.3:return '#2b333d' if nz(x*2,y*7,z*6,3)>.5 else '#f0eee6'
    return mx('#b9b2ae','#8b8e97',nz(x,y,z,5))
B=[(*C_[i].lerp(C_[i+1],t/6),.17-.012*(i+t/6)) for i in range(7) for t in range(6)]+[(.28,1.74,0,.21,.14,.12),(.42,1.71,0,.15,.1,.09)]
o=body(B,.04,3000,hn);L=[o,fur(o,3200,lambda x,y,z:.035 if y>1.55 else .07,.011,hn,.94,lambda x,y,z:(-.15,-1,0) if y<1.5 else (-1,-.1,0))]+eyes(o,.47,1.75,.034,'#e8c53a')
bk=loft(smooth(interp([(1.52,1.655,.006,.006,2),(1.1,1.67,.032,.035,2),(.7,1.69,.06,.062,2),(.5,1.7,.075,.075,2)],.04),1),pbr('bkh',None,'#cf9a35',.35),14);L+=[bk,tb([(1.48,1.655,.01),(.9,1.67,.05),(.55,1.68,.078)],.005,'#5a431c',4,skn),tb([(1.48,1.655,-.01),(.9,1.67,-.05),(.55,1.68,-.078)],.005,'#5a431c',4,skn)]
for s in(-1,1):L.append(tb([(.2,1.82,s*.07),(-.15,1.8,s*.06),(-.5,1.68,s*.05)],.016,'#1a232d',5,skn))
done(L,'heronh')
# ---- things people built
red=pbr('red','weathered_planks','#a8382a',.8);wd=pbr('wd','weathered_planks','#a58a6c',.85);wht=pbr('wht','weathered_planks','#f0ebdd',.7);rf=pbr('roofm','corrugated_iron_02','#8d949b',.5);stl=pbr('stl','rusty_metal_02','#8c98a0',.45,.7);rim=pbr('rim',None,'#b5271c',.35);gal=pbr('gal',None,'#c3ccd1',.38,.85);glass=pbr('glass',None,'#26323c',.1)
def prism(w,h,d,x,y,z,m,over=0):
    v=[gp(x+a*w/2,y+b*h,z+c*d/2) for c in(-1,1) for a,b in((-1,0),(1,0),(0,1))];o=mesh('pr',v,[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],m);fixn(o);boxuv(o,2.2);return o
def roof(w,h,d,x,y,z,m,t=.14):
    L=[];a=math.atan2(h,w/2);l=math.hypot(w/2,h)+.5
    for s in(-1,1):o=box(l,d+.9,t,0,0,0,m,.02,3);o.rotation_euler=(0,s*a,0);o.location=gp(x+s*(l/2)*math.cos(a),y+h-(l/2)*math.sin(a)+t*.5,z);L.append(o)
    bpy.context.view_layer.update();return L
L=[bx(9,15,8,0,7.5,0,red,.05),prism(9,3.4,8,0,15,0,red)]+roof(9,3.4,8,0,15,0,rf)+[bx(4.6,5.4,4.6,0,19,0,red,.05),prism(4.6,1.7,4.6,0,21.7,0,red)]+roof(4.6,1.7,4.6,0,21.7,0,rf)
L+=[bx(8,5,7.4,8.4,2.5,0,red,.05),prism(8,2.1,7.4,8.4,5,0,red)]+roof(8,2.1,7.4,8.4,5,0,rf)+[bx(3.4,3.8,.16,8.4,1.9,3.75,wd,.03)]
for q in(-1,1):L+=[bx(.16,15,.2,q*4.5,7.5,4.02,wht,.02),bx(.16,4,.2,8.4+q*1.75,2,3.86,wht,.02)]
L+=[bx(5.6,1.5,.14,0,12.6,4.06,wht,.03),bx(3.66,.18,.2,8.4,3.92,3.86,wht,.02)]+[bx(1,1.2,.1,x,y,4.05,glass,.02) for x,y in((-2.4,9),(2.4,9),(-2.4,5),(2.4,5))]+[bx(1.2,.14,.16,x,y+d,4.08,wht,.02) for x,y in((-2.4,9),(2.4,9),(-2.4,5),(2.4,5)) for d in(-.66,.66)]+[bx(.9,1,.1,0,19.6,2.34,glass,.02)]
done(L,'elev')
P=[(0,0)]+[(2.2+.05*math.sin(i*1.9),i*.14) for i in range(58)]+[(2.35,8.0),(.45,9.5),(.45,9.7),(0,9.75)];L=[lathe(P,gal,0,0,0,40)]+[cyl(.03,8,2.3,4,z,gal,'y',6) for z in(-.25,.25)]+[bx(.04,.04,.5,2.3,.4+i*.4,0,gal,.01,1) for i in range(19)]
done(L,'bin')
L=[bx(.5,4.2,.55,s*1.5,.5,0,wd,.03) for s in(-1,1)]+[bx(3.9,.42,.7,0,2.7,0,wd,.03),bx(3.9,.14,1.1,0,2.35,.5,wd,.02),bx(2.55,2.5,.1,0,.3,0,stl,.01)]+[bx(.1,2.5,.18,x,.3,.06,stl,.01) for x in(-1.2,-.4,.4,1.2)]+[bx(2.55,.1,.18,0,y,.06,stl,.01) for y in(-.9,.1,1.5)]+[cyl(.07,2.4,0,2.5,.1,gal,'y',16)]+bolts([(s*1.5,y,.3,'z') for s in(-1,1) for y in(.2,1.4,2.3)],.05)
done(L,'gate')
t=lathe([(.62+.06*math.cos(a),.06*math.sin(a)) for a in np.linspace(0,6.2832,12)],rim,0,0,0,36);t.rotation_euler=(math.pi/2,0,0);L=[t,cyl(.13,.2,0,0,0,rim,'z',16)]
for i in range(5):a=i*1.2566;L.append(tube([gp(0,0,0),gp(.6*math.cos(a),.6*math.sin(a),0)],.035,rim,8))
done(L,'wheel')
L=[bx(.46,7.6,.24,0,-1.5,0,wht,.02)]
for i in range(50):y=-4.9+i*.098*1;L.append(bx(.34 if i%10==0 else .2 if i%5 else .27,.022 if i%10 else .06,.02,.06 if i%10==0 else .12 if i%5 else .09,y,.13,pbr('ink',None,'#14292a',.5),.004,1))
done(L,'gauge')
done([cyl(.1,1.9,0,.9,0,wd,'y',10,.03,.08)],'fpost')
st=pbr('stone','rock_face_03','#a9a097',.9)
for k in range(3):
    o=blobs([(0,0,0,.5,.34,.4),(.2*k-.15,.08,0,.34,.3,.3)],st,.07,'st',2);snowy(o,.05,2.6+k);dec(o,420);done([o],'stone%d'%k)
world('#9fc0d8',.9)
for o in LO:o.hide_render=True
T_={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO};print(T_,sum(T_.values()))
if DR:
    plane(90,90,(0,0,0),(0,0,-.3),pbr('fl',None,'#7f9a8a',.6),5);area((-5,-16,14),(0,0,1),5,5,2600,'#fff0d8')
    G_=[('duck0+duckh0,duck1+duckh1,musk+muskt,mink+minkt'),('heron+heronh,frog,snail,flea,dragon+dwing,mosq+mwing'),('pike+piket,gold+goldt,minnow+minnowt,nymph,larva'),('cat0,pond0,pond1,willow,rose,sedge')]
    PV={'duckh0':(.68,.42),'duckh1':(.68,.42),'muskt':(-.8,.12),'minkt':(-.85,.42),'heronh':(.72,3.1),'piket':(-1.95,0),'goldt':(-.7,0),'minnowt':(-.62,0),'dwing':(.1,.2),'mwing':(0,.14)}
    cycles(16,(950,560));only=[a[2:] for a in sys.argv if a.startswith('-g')]
    for gi,g in enumerate(G_):
        if only and str(gi) not in only:continue
        for o in LO:o.hide_render=True
        x=0
        for it in g.split(','):
            ns=it.split('+');a=[next(o for o in LO if o.name==n) for n in ns];w=max(v.co.x for v in a[0].data.vertices)-(mn:=min(v.co.x for v in a[0].data.vertices));mz=min(v.co.z for v in a[0].data.vertices);k=1 if w>1.5 else 1.5 if w>1.15 else 2
            if gi==3:k=1
            x+=w*k/2+.3
            for o in a:
                p=PV.get(o.name,(0,0));o.hide_render=False;o.scale=(k,)*3;c,s_=math.cos(.5),math.sin(.5);o.rotation_euler=(0,0,-.5);px=(p[0]-mn-w/2)*k;o.location=(x+px*c,-px*s_,(p[1]-mz)*k-.25)
            x+=w*k/2+.3
        for o in bpy.data.objects:
            if o.type=='LIGHT':o.location=(x/2-3,-9,8)
        snap('/tmp/v/r%d.png'%gi,(x/2,-x*1.25,x*.42+1),(x/2,0,x*.14),32,.0)
    from PIL import Image
    im=Image.new('RGB',(1900,1120));[im.paste(Image.open('/tmp/v/r%d.png'%i).convert('RGB'),((i%2)*950,(i//2)*560)) for i in range(4)];im.save('/tmp/v/r1_.png')
else:bakeset('marsh',[],[],LO,None,20)
