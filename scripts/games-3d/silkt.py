"""Silk Road towns. Each piece stands at x=0 and faces the road (+z)"""
import sys;sys.path.insert(0,'/tmp/v')
from fur import *
import fur as F_;F_.FK=.6
DR='--draft' in sys.argv;wipe();random.seed(5);bx=bxt
mud=[pbr('mud%d'%i,'clay_plaster',c,.95,0,1.3) for i,c in enumerate(('#ad8254','#9d7045','#b99265'))];ramm=pbr('rammed','clay_plaster','#927a5b',.95,0,1.4);ramf=pbr('ramf','clay_plaster','#a58055',.95,0,1.4);lime=pbr('lime','painted_concrete_02','#c9b28b',.8);ston=pbr('ston','medieval_blocks_05','#bfa67c',.85,0,1.1);brk=pbr('brk','red_brick','#a87f50',.9,0,1.1);tile=pbr('tile','grey_roof_01' if 0 else 'painted_concrete_02','#4c6468',.5);tile2=pbr('tile2','painted_concrete_02','#b5583c',.75)
red=pbr('red','dark_wood','#a8322a',.5);dw=pbr('dwood','rough_wood','#6f4e33',.9);door=pbr('door','wood_planks_grey','#6b432a',.8);dk=pbr('dark',None,'#1a120d',1);gold=pbr('gold',None,'#d9a83c',.28,1);wht=pbr('white','painted_concrete_02','#d6cbb5',.8);cream=pbr('cream','hessian_230','#f0e2c0',.9);awn=pbr('team2','hessian_230','#efe8dc',.95);grn=pbr('grn','painted_concrete_02','#2f6f6a',.5)
def wob(o,a=.05,s=.9,n=2,cap=420):
    """hand-built: walls are never quite straight"""
    sel(o);q=o.modifiers.new('s','SUBSURF');q.subdivision_type='SIMPLE';q.levels=n;bpy.ops.object.modifier_apply(modifier='s')
    for v in o.data.vertices:
        w=o.matrix_world@v.co;v.co+=Vector((noise.noise(w*s),noise.noise(w*s+Vector((9,3,1))),.5*noise.noise(w*s+Vector((3,8,5)))))*a*2
    dec(o,cap);o.data.shade_smooth();autosmooth(o,40);return o
def taper(w,h,d,x,y,z,m,t=.12,b=.12,uv=.45,n=3,a=.05):
    o=bx(w,h,d,x,y+h/2,z,m,b,uv,2);o=wob(o,a,.8,n,2600)
    for v in o.data.vertices:k=1-t*((o.matrix_world@v.co).z-y)/h;v.co.x*=k;v.co.y*=1-(1-k)*min(1.6,w/d)
    o.data.shade_smooth();autosmooth(o,40);return o
def cyl_(r,L,x,y,z,m,ax='y',n=12,b=.01,r2=None):return cyl(r,L,x,y,z,m,ax,n,b,r if r2 is None else r2)
def archdoor(x,z,w,h,y=0,m=None,fr=None,n=14):
    """a doorway with a round top set on a wall that faces +z"""
    P=[(-w/2,0)]+[(-math.cos(t)*w/2,h-w/2+math.sin(t)*w/2) for t in np.linspace(0,math.pi,n)]+[(w/2,0)]
    o=mesh('arch',[gp(x+a,y+b,z+.02) for a,b in P],[tuple(range(len(P)))],m or dk);boxuv(o,.6);L=[o]
    if fr:L.append(tube([gp(x+a*1.04,y+b*1.01,z+.04) for a,b in P],.09,fr,8))
    return L
def house(w,h,d,m,k):
    L=[taper(w,h,d,0,-.3,0,m,.05)];f=d/2
    for s,(a,b,c,e) in enumerate(((w,.34,.3,f-.12),(w,.34,.3,-f+.12))):L.append(wob(bx(a*.97,b,c,0,h-.25,e,m,.1,.45,2),.04,.9,2))
    L+=[wob(bx(.3,.34,d*.95,s*(w/2-.18)*.97,h-.25,0,m,.1,.45,2),.04,.9,2) for s in(-1,1)]
    L+=[cyl_(.085,.8,-w*.42+i*w*.84/5,h-.62+random.uniform(-.03,.03),f+.12,dw,'z',8) for i in range(6)]
    dx=(-.2 if k!=1 else .22)*w
    L+=archdoor(dx,f*.985,.95,1.95,0) if k==2 else [bx(.95,1.95,.1,dx,.95,f-.0,door,.02,1),bx(1.25,.16,.22,dx,2.0,f+.04,dw,.03)]
    for(xx,y) in((w*.26 if k!=1 else -w*.26,h*.6),)+(((-w*.3,h*.72),) if h>5 else ()):
        L+=[bx(.66,.74,.1,xx,y,f-.02,dk,.01),bx(.86,.1,.2,xx,y+.42,f+.03,dw,.02),bx(.86,.1,.24,xx,y-.42,f+.04,dw,.02)]+[bx(.045,.74,.05,xx+q*.18,y,f+.05,dw,.01) for q in(-1,0,1)]
    if k==0:
        L+=[cyl_(.05,h+.6,w*.44+q*.28,h/2,f+.55-.0,dw,'y',8) for q in(-.8,.8)];
        for j in range(8):L.append(cyl_(.035,.5,w*.44,.45+j*.5,f+.55,dw,'x',6))
    if k==1:
        s=grid(16,8,lambda u,v:gp(-.0*w+(u-.5)*2.6,2.75-v*.75-.1*math.sin(u*math.pi)*v,f+.1+v*1.7),awn);q=s.modifiers.new('t','SOLIDIFY');q.thickness=.04;sel(s);bpy.ops.object.modifier_apply(modifier='t');boxuv(s,1);s.data.materials.append(cream);L+=[s]+[cyl_(.045,2.1,q*1.25,1.0,f+1.75,dw,'y',8) for q in(-1,1)]
    if k==2:
        dm=lathe([(1.5*math.sin(t),1.25*math.cos(t)) for t in np.linspace(0,math.pi/2,12)][::-1],m,0,0,0,24);dm.location=gp(w*.12,h-.25,-.2);boxuv(dm,.45);L.append(dm)
    return L
done(house(6.5,4.2,5,mud[0],0),'t_h0');done(house(6.4,5.6,5,mud[1],1),'t_h1');done(house(6.2,4.0,5,mud[2],2),'t_h2')
# ---- curved tiled roof
def roof(w,d,h,x,y,z,m=tile,up=.5,rib=.42,flat=.0):
    a,b=w/2,d/2;c=min(a,b)
    def H(u,v):
        t=max(0,min(1,min(a-abs(u),b-abs(v))/c));return h*(t**1.45*.72+t*.28)+up*(abs(u)/a)**7*(abs(v)/b)**4
    o=grid(44,26,lambda i,j:gp(x+(i-.5)*w,y+H((i-.5)*w,(j-.5)*d),z+(j-.5)*d),m);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.14;q.offset=-1;sel(o);bpy.ops.object.modifier_apply(modifier='t');boxuv(o,.7);L=[o]
    for s in(-1,1):
        n=int(w/rib)
        for i in range(n+1):
            u=-a+.06+i*(w-.12)/n;e=max(0,b-(c-min(c,a-abs(u)))-0);r=b-(min(c,a-abs(u)));L.append(tube([gp(x+u,y+H(u,s*v)+.03,z+s*v) for v in np.linspace(b+.02,max(.02,r),6)],.062,m,5))
        n=int(d/rib)
        for i in range(n+1):
            v=-b+.06+i*(d-.12)/n;r=a-min(c,b-abs(v));L.append(tube([gp(x+s*u,y+H(u,v)+.03,z+v) for u in np.linspace(a+.02,r,6)],.062,m,5))
    for s in(-1,1):
        for t in(-1,1):L.append(tube([gp(x+s*(a-k*c),y+H(a-k*c,b-k*c)+.09,z+t*(b-k*c)) for k in np.linspace(-.02,1,10)],.12,m,8))
    r=a-c
    L.append(tube([gp(x-r-.05,y+h+.28,z),gp(x-r+.3,y+h+.1,z),gp(x,y+h+.08,z),gp(x+r-.3,y+h+.1,z),gp(x+r+.05,y+h+.28,z)] if r>.5 else [gp(x,y+h,z),gp(x,y+h+.5,z)],.15,m,8));return L
def hall(w,d,h,x,y,z,n):
    """a red timber room with posts, lattice windows and brackets"""
    L=[bx(w-.5,h,d-.5,x,y+h/2,z,wht,.03,.5),bx(w+.3,.16,d+.3,x,y+.08,z,red,.02)]
    for i in range(n+1):
        for s in(-1,1):
            X=x-w/2+.15+i*(w-.3)/n;L+=[cyl_(.13,h,X,y+h/2,z+s*(d/2-.13),red,'y',12),bx(.5,.13,.3,X,y+h-.18,z+s*(d/2),grn,.03),bx(.8,.13,.4,X,y+h-.04,z+s*(d/2),red,.03)]
    for i in range(n):
        X=x-w/2+.15+(i+.5)*(w-.3)/n;ww=(w-.3)/n-.45;L+=[bx(ww,h*.62,.06,X,y+h*.5,z+d/2-.22,em('paper','#e9c988',.35),.01)]+[bx(.045,h*.62,.05,X-ww/2+j*ww/5,y+h*.5,z+d/2-.17,red,.008) for j in range(6)]+[bx(ww,.045,.05,X,y+h*.22+j*h*.14,z+d/2-.17,red,.008) for j in range(5)]
    return L+[bx(w,.22,.2,x,y+h-.34,z+s*(d/2-.13),red,.02) for s in(-1,1)]
def cren(x0,x1,y,z,m,st=1.35,w=.8,h=.62):return [bx(w,h,.42,x,y+h/2,z,m,.05,.5,2) for x in np.arange(x0,x1+.01,st)]
L=[taper(33,5,3.4,0,-.3,-13,ramm,.06,.1,.4,4,.07),bx(32.6,.2,3.3,0,4.75,-13,brk,.03,.6)]+cren(-15.6,15.6,4.85,-11.55,brk)+[taper(8.4,5.6,4.6,0,-.3,-12.9,ramm,.08,.1,.4,4),bx(8,.24,4.4,0,5.35,-12.9,brk,.03,.6)]
L+=archdoor(0,-10.58,2.9,3.9,0,dk,brk)+[bx(1.22,2.7,.12,s*1.15,1.35,-10.3,red,.02,1,2,(0,0,s*1.0)) for s in(-1,1)]
L+=hall(7,3,1.9,0,5.45,-12.9,5)+roof(9.4,5.2,1.5,0,7.25,-12.9)+hall(4.9,2.2,1.5,0,8.5,-12.9,3)+roof(7,4.2,1.5,0,9.9,-12.9)
done(L,'t_chinam')
L=[taper(5.2,6.6,5,0,-.3,0,ramm,.1,.1,.4,4),bx(4.9,.22,4.7,0,6.2,0,brk,.03,.6)]+hall(3.5,3.2,1.6,0,6.3,0,2)+roof(5.6,5.2,1.7,0,7.8,0);done(L,'t_chtow')
# ---- desert fort
L=[taper(27,4.9,2.8,0,-.3,-12.6,ramf,.08,.12,.4,4,.08)]+[wob(o,.03,.9,1) for o in cren(-12.6,12.6,4.45,-11.5,ramf,1.5,.9,.7)]
for a in(-12,-4,4,12):
    L+=[taper(4.3,8,4,a,-.3,-12.5,ramf,.2,.15,.4,4,.08)]+[wob(o,.03,.9,1) for o in cren(a-1.3,a+1.3,7.55,-10.95,ramf,1.3,.75,.6)]+[bx(.36,.7,.1,a,5.7,-10.86,dk,.01)]
    L+=[cyl_(.07,.9,a-1.3+j*.65,4.3+(j%2)*.0,-10.6,dw,'z',7) for j in range(5)]
L+=archdoor(0,-11.15,2.5,3.5,0,dk)+[bx(3.2,.3,.5,0,3.7,-11.0,dw,.04)];L+=[cyl_(.05,3,s*4,9,-12.5,dw,'y',8) for s in(-1,1)]
for s in(-1,1):
    f=grid(14,8,lambda u,v:gp(s*4+.05+u*1.7,10.35-v*.9+.08*math.sin(u*6),-12.5+.14*math.sin(u*7+s)*u),awn);q=f.modifiers.new('t','SOLIDIFY');q.thickness=.02;sel(f);bpy.ops.object.modifier_apply(modifier='t');L.append(f)
done(L,'t_fort')
_b=bxt
def bx(w,h,d,x,y,z,m,b=.03,uv=1,*a):return _b(w,h,d,x,y,z,m,b,.2 if m is ston else uv,*a)
# ---- stone columns and temple
def col(h,x=0,y=0,z=0,r=.42):
    n=40;V=[];F=[];P=[(0,1),(.06,.985)]+[(t,1-.14*t**1.4) for t in np.linspace(.08,.93,6)]
    for t,q in P:
        for k in range(n):a=k/n*6.2832;rr=r*q*(1-.055*(.5+.5*math.cos(a*20)));V.append(gp(x+math.cos(a)*rr,y+.42+t*(h-1.1)/.93,z+math.sin(a)*rr))
    for j in range(len(P)-1):
        for k in range(n):F.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
    o=mesh('col',V,F,lime,True);fixn(o);boxuv(o,.5);yt=y+h-.72;L=[o,bx(r*2.7,.2,r*2.7,x,y+.1,z,lime,.02,.5)]
    b=lathe([(r*1.25,.2),(r*1.32,.25),(r*1.2,.3),(r*1.08,.33),(r*1.15,.38),(r*1.02,.43)],lime,0,0,0,24);b.location=gp(x,y,z);L.append(b)
    c=lathe([(r*.88,0),(r*.95,.03),(r*.86,.06),(r*.9,.3),(r*1.15,.5),(r*1.28,.56)],lime,0,0,0,20);c.location=gp(x,yt,z);L.append(c)
    for j,(m,hh,o_) in enumerate(((8,.28,.0),(8,.46,.39))):
        for k in range(m):
            a=k/m*6.2832+o_;p=lambda v,w:gp(x+math.cos(a+w*.34/(1+v*.3))*(r*.9+.05+.2*v*v*r*2),yt+.04+hh*v-(.1*max(0,v-.75)*4)*.5,z+math.sin(a+w*.34/(1+v*.3))*(r*.9+.05+.2*v*v*r*2));q=grid(2,5,lambda u,v:p(v,(u-.5)*2*(1-max(0,v-.6)*1.6)),lime);L.append(q)
    return L+[bx(r*2.75,.16,r*2.75,x,y+h-.1,z,lime,.02,.5)]
done(col(6),'t_col')
L=[bx(30.6,.55,1.1,0,6.27,-8.6,ston,.04,.5),bx(31,.2,1.45,0,6.64,-8.6,lime,.05,.5)]+[bx(.2,.16,1.35,-15+i*.5,6.5,-8.6,lime,.01) for i in range(61)]+[bx(31,.5,2.2,0,.0,-8.6,ston,.05,.5)];done(L,'t_colm')
L=[bx(14.4-i*.5,.3,10.6-i*.5,4,.15+i*.3,-17,ston,.03,.5) for i in range(4)]+[bx(9.6,6.2,6.2,4,4.2,-18.6,ston,.03,.5)]+[bx(13.4,.6,9.2,4,7.75,-17,ston,.03,.5),bx(13.8,.2,9.6,4,8.12,-17,lime,.04,.5)]+archdoor(4,-15.45,1.9,4,1.2,dk,lime)
for i in range(6):L+=col(6.3,-1.9+i*2.36,1.2,-13.1,.44)
pd=mesh('ped',[gp(-2.9,8.22,-12.35),gp(10.9,8.22,-12.35),gp(4,10.9,-12.35)],[(0,1,2)],ston);boxuv(pd,.2);L+=[pd]+[tube([gp(4+s*7.1,8.25,-12.25),gp(4,11.0,-12.25)],.17,lime,6) for s in(-1,1)]
for s in(-1,1):
    r=grid(4,16,lambda u,v:gp(4+s*u*7.3,11.05-u*2.85,-12.1-v*9.9),tile2);q=r.modifiers.new('t','SOLIDIFY');q.thickness=.16;q.offset=0;sel(r);bpy.ops.object.modifier_apply(modifier='t');boxuv(r,.6);L.append(r)
    for i in range(24):L.append(tube([gp(4+s*.05,11.12,-12.15-i*.42),gp(4+s*7.35,8.27,-12.15-i*.42)],.075,tile2,5))
done(L,'t_temple')
# ---- river city: a brick palace with one huge arch
L=[];W,H_,R=5.0,9.4,2.6;N=18
def fr(z,m,o=0):
    P=[(-R,0)]+[(-math.cos(t)*R,4.6+math.sin(t)*R*1.25) for t in np.linspace(0,math.pi,N)]+[(R,0)]
    V=[gp(a,b,z) for a,b in P];Q=[(-W,0)]+[(-W+2*W*i/(N-1),H_) for i in range(N)]+[(W,0)];V+=[gp(a,b,z) for a,b in Q];n=len(P);return mesh('front',V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],m)
f=fr(-10.5,brk);boxuv(f,.5);L.append(f);P=[(-R,0)]+[(-math.cos(t)*R,4.6+math.sin(t)*R*1.25) for t in np.linspace(0,math.pi,N)]+[(R,0)];v_=grid(len(P)-1,6,lambda u,v:gp(P[int(round(u*(len(P)-1)))][0],P[int(round(u*(len(P)-1)))][1],-10.5-v*6.5),mud[1]);boxuv(v_,.5);L+=[v_,bx(11,10,.3,0,4.6,-17,mud[1],.02,.5),bx(2*W,.5,7,0,H_+.1,-14,brk,.05,.5)]+archdoor(0,-16.8,1.5,2.8,0)
L+=[tube([gp(a*1.06,b*1.03,-10.42) for a,b in P],.2,lime,8)]
for s in(-1,1):
    L+=[bx(9,8,6.5,s*(W+4.5),3.8,-13.8,brk,.05,.5),bx(9.2,.35,6.8,s*(W+4.5),7.95,-13.8,lime,.05,.5)]
    for j in range(2):
        for i in range(4):
            x=s*(W+1.25+i*2.15);y=.1+j*3.9;L+=archdoor(x,-10.53,1.15,2.8 if j==0 else 2.5,y+.3,dk if (i+j)%2 else mud[1],lime)
            L+=[cyl_(.2,3.6,x+1.07,y+1.9,-10.5,lime,'y',14)]
        L.append(bx(9.1,.22,.5,s*(W+4.5),.1+j*3.9+3.75,-10.45,lime,.03,.5))
L+=cren(-4.6,4.6,H_+.3,-10.8,lime,1.15,.6,.6);done(L,'t_river')
# ---- stupa
dm=lathe([(3.7,0),(3.75,.3),(3.55,.32),(3.55,.9)]+[(3.5*math.cos(t),.9+3.9*math.sin(t)) for t in np.linspace(0,1.38,14)]+[(0,4.78)],wht,0,0,0,48);dm.location=gp(0,3.1,-19);boxuv(dm,.4)
L=[bx(9.4,3.2,8.6,0,1.5,-19,wht,.06,.4),bx(9.8,.22,9,0,3.1,-19,gold,.04)]+[dm]+archdoor(0,-14.66,1.5,2.5,.2,dk,gold)+[bx(.3,2.9,.18,x,1.5,-14.65,wht,.03) for x in(-4.3,-3,-1.7,1.7,3,4.3)]+[bx(1.7,.7,1.7,0,8.1,-19,gold,.05),cyl_(.09,3.2,0,9.8,-19,gold,'y',10)]
for i in range(4):
    k=lathe([(.05,.14),(1.25-i*.27,.0),(1.25-i*.27,.05),(.05,.2)],gold,0,0,0,32);k.location=gp(0,8.7+i*.68,-19);L.append(k)
done(L,'t_stupa')
# ---- great wall of a mud-brick city
L=[taper(34,8.4,3.4,0,-.3,-20,mud[1],.07,.15,.4,4,.1)]+[wob(o,.03,.9,1) for o in cren(-16,16,7.95,-18.75,mud[1],1.6,1,.8)]+[taper(13,13,10,-3,-.3,-26,mud[0],.16,.2,.35,4,.12)]
for a in(-15,-5,5,15):
    t=lathe([(0,0),(2.1,0),(1.95,5),(1.85,9),(2.0,9.1),(2.0,9.5),(1.7,9.5),(1.7,9.2),(0,9.2)],mud[1],0,0,0,28);t.location=gp(a,-.2,-18.8);boxuv(t,.4);L+=[t]+[bx(.3,.8,.2,a+1.9*math.sin(q),6.6,-18.8+1.9*math.cos(q),dk,.01,1,2,(0,0,q)) for q in(-.6,.6)]
L+=archdoor(0,-18.1,3,4.8,0,dk,brk);done(L,'t_wall')
# ---- a round Roman cargo ship with one square sail
hw=pbr('hullw','wood_planks_grey','#7a4a2c',.7);hw2=pbr('hullw2','wood_planks_grey','#a5662f',.7);deck=pbr('deckw','wood_planks_grey','#b58a5a',.8)
S_,R_=hull(10.5,3.6,2.1,1.5,deck,[hw,awn,hw2,hw],N=36,sheer=1.5,full=.5,aft=.7);L=list(S_)
L+=[tube([R_(u,s) for u in np.linspace(0,1,24)],.09,hw2,8) for s in(-1,1)]+[cyl_(.15,9,-.2,5.6,0,dw,'y',12,.01,.09),cyl_(.1,6.6,-.2,8.9,0,dw,'z',10),bx(2,1.3,1.9,-3.5,2.1,0,hw2,.05,.8),bx(2.3,.14,2.2,-3.5,2.8,0,tile2,.04,.8)]
L+=[tube([gp(-4.9,2.6,0),gp(-5.7,3.6,0),gp(-5.9,4.7,0),gp(-5.3,5.3,0),gp(-4.9,5.0,0)],lambda u:.2-.13*u,gold,10)]
sl=grid(24,18,lambda u,v:gp(-.1+1.5*math.sin(v*math.pi*.9)*(1-(2*u-1)**2*.45),8.8-v*5.1,(u-.5)*6.2*(1-.05*v)),cream);sl.data.materials.append(awn)
for p in sl.data.polygons:p.material_index=1 if abs(p.center.y)<.42 or abs(abs(p.center.y)-2.3)<.2 else 0
q=sl.modifiers.new('t','SOLIDIFY');q.thickness=.04;sel(sl);bpy.ops.object.modifier_apply(modifier='t');boxuv(sl,.8);L.append(sl)
for s in(-1,1):L+=[tube([gp(-.2,9.6,0),gp(4.6*a,2.4,s*1.3)],.025,pbr('rope','hessian_230','#b79a6a',.95),5) for a in(-.9,-.3,.35)]+[tube([gp(-4.4,2.1,s*1.5),gp(-5.2,-.4,s*2.0)],.09,dw,8)]
L+=[tube([gp(-.2,9.8,0),gp(5.2,3,0)],.025,dw,5)];done(L,'t_ship')
# ---- date palm
pl=furmat('plant',.62);tk=pbr('ptrunk','bark_brown_02','#8a6a48',.95,0,1.5)
def frond(a,el,ln,r):
    V=[];F=[];C=[];n=26;dx,dz=math.cos(a),math.sin(a)
    def P(t):q=ln*t;return Vector((dx*(q*math.cos(el)*(1-.18*t)),q*math.sin(el)-1.25*ln*.42*t*t,dz*(q*math.cos(el)*(1-.18*t))))
    for i in range(1,n):
        t=i/n;p=P(t);d=(P(min(1,t+.02))-P(t-.02)).normalized();s=Vector((-dz,0,dx));l=.95*math.sin(math.pi*min(1,t*.86+.1))**.7*r.uniform(.9,1.1)
        for k in(-1,1):
            e=p+(s*k*.8+d*.62+Vector((0,-.32,0))).normalized()*l;w=d*.05;j=len(V);V+=[p-w,p+w,(p+e)/2+w*.9+Vector((0,.05,0)),(p+e)/2-w*.9+Vector((0,.05,0)),e];F+=[(j,j+1,j+2,j+3),(j+3,j+2,j+4)];g=r.uniform(.75,1.2);c=tuple(Vector(lin('#4f7030')[:3])*g);C+=[c,c,tuple(Vector(c)*1.25),tuple(Vector(c)*1.25),tuple(Vector(lin('#a3a458')[:3])*g)]
    o=mesh('frond',[gp(*v) for v in V],F,pl,True);q=o.data.color_attributes.new('_col','FLOAT_COLOR','POINT')
    for i,c in enumerate(C):q.data[i].color=(*c,1)
    st=tube([gp(*P(t)) for t in np.linspace(0,1,8)],lambda u:.05*(1-u*.8),pl,5);F_.paint(st,lambda *a:lin('#8f9a55')[:3]);return [o,st]
def palm(h,lean,seed):
    r=random.Random(seed);top=(lean,h,0);c=lambda t:(lean*t*t,h*t,0);L=[tube([gp(*c(t)) for t in np.linspace(-.03,1,14)],lambda u:.27-.1*u+.05*max(0,.1-u)*10,tk,12)]
    for i in range(int(h*9)):
        t=i/(h*9);a=i*2.4;p=c(t);rr=.25-.1*t;q=ball(.09,p[0]+math.cos(a)*rr,p[1],p[2]+math.sin(a)*rr,tk,1,.8,1,6);L.append(q)
    fr_=[]
    for i in range(24):fr_+=frond(i*2.399,1.15-1.45*(i/24)**.9,r.uniform(2.5,3.1),r)
    for o in fr_:o.data.transform(Matrix.Translation(Vector(gp(*top))))
    for k in range(3):
        a=k*2.1+.4
        for j in range(26):L.append(ball(.055,top[0]+math.cos(a)*.55+r.gauss(0,.09),h-.45-j*.022,math.sin(a)*.55+r.gauss(0,.09),pbr('date',None,'#8a4a1e',.5),1,1.4,1,5))
    return L+fr_
done(palm(5.2,.7,3),'palm0');done(palm(6.3,-.5,8),'palm1')
world('#9fc0d8',.9)
for o in LO:o.hide_render=True
print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in LO})
if DR:
    plane(190,190,(0,0,0),(0,0,-.02),pbr('fl',None,'#b99a6c',.9),5);area((-20,-40,40),(0,0,3),16,16,60000,'#fff0d8')
    def sh(n,x,z,r=0):
        o=next(o for o in LO if o.name==n);o=o.copy();bpy.context.scene.collection.objects.link(o);o.hide_render=False;o.location=gp(x,0,z);o.rotation_euler=(0,0,r);return o
    V=dict(china=[('t_chinam',0,0),('t_chtow',-15,-13),('t_chtow',15,-13)],fort=[('t_fort',0,0)],rome=[('t_colm',0,0),('t_temple',0,0)]+[('t_col',-14+i*3.5,-8.6) for i in range(9)],river=[('t_river',0,0)],mud=[('t_h0',-13,-11),('t_h1',-6,-13),('t_h2',1,-11.5),('t_h1',8.5,-13),('t_h0',15,-11),('t_stupa',4.5,0),('palm0',-9,-7),('palm1',5,-7)],ship=[('t_ship',0,-5)],wall=[('t_wall',0,0),('palm1',-9,-9),('t_h2',9,-11)])
    k=next(a[2:] for a in sys.argv if a.startswith('v='))
    for q in V[k]:sh(*q)
    cycles(14,(1100,560));snap('/tmp/v/st_%s.png'%k,gp(-5,6,24),gp(0,4.6,-10),33,0)
else:bakeset('silk1',[],[],LO,None,20)
