from ppl import *
from mathutils.bvhtree import BVHTree
def setup(o):
    if 'hs' in o:return o['hs']
    b=o['body'];me=b.data;kb=me.shape_keys.key_blocks;n=len(me.vertices)
    base=np.array([k.co[:] for k in kb[0].data]);cur=mixed(b);me.calc_loop_triangles()
    T=np.array([t.vertices[:] for t in me.loop_triangles]);T=T[(T.max(1)<13380)]
    zc=base[T].mean(1)[:,2];T=T[zc>1.38];nr=normals(cur,me)
    bvh=BVHTree.FromPolygons([tuple(v) for v in cur],[tuple(int(i) for i in t) for t in T])
    sg=b.vertex_groups['scalp'].index;sc=np.zeros(n)
    for v in me.vertices:
        for g in v.groups:
            if g.group==sg:sc[v.index]=g.weight
    o['hs']=(base,cur,T,nr,bvh,sc);return o['hs']
def area(cur,T):
    return np.linalg.norm(np.cross(cur[T[:,1]]-cur[T[:,0]],cur[T[:,2]]-cur[T[:,0]]),axis=1)/2
def grow(o,dfun,path,color,n,width=.0005,seg=4,grey=0,seed=1,var=.35,name='Strands',rootdark=.5):
    """path(bp,rnd)->(length, flow vector, height above skin at the tip, curl)"""
    base,cur,T,nr,bvh,sc=setup(o);rnd=random.Random(seed);b=o['body'];me=b.data
    c=base[T].mean(1);w=np.array([dfun(c[i],sc[T[i]].mean()) for i in range(len(T))])*area(cur,T)
    cw=np.cumsum(w);V=[];F=[];C=[];src=[];N=[];col0=np.array(hexlin(color));g0=np.array(hexlin('#b9b4ac'))
    for s in range(n):
        k=min(int(np.searchsorted(cw,rnd.random()*cw[-1])),len(T)-1);i=T[k];u,v=rnd.random(),rnd.random()
        if u+v>1:u,v=1-u,1-v
        q=np.array((1-u-v,u,v));p=(cur[i]*q[:,None]).sum(0);nn=(nr[i]*q[:,None]).sum(0);nn/=np.linalg.norm(nn);bp=(base[i]*q[:,None]).sum(0)
        L,flow,ht,curl,drop=path(bp,rnd);ph=rnd.random()*6.28;st=len(V)
        h=np.clip(col0*(1-var+rnd.random()*2*var),0,1)
        if rnd.random()<grey:h=g0*(.75+rnd.random()*.35)
        pt=p.copy();d=np.array(flow,float);hh=ht*(.45+.55*rnd.random())
        for e in range(seg+1):
            f=e/seg;ww=width*(1-.85*f**2.5)
            hit=bvh.find_nearest(Vector(pt));sn=np.array(nn if hit[0] is None else hit[1]);
            if sn.dot(nn)<0:sn=-sn
            t=d-sn*d.dot(sn);t/=np.linalg.norm(t)+1e-9;side=np.cross(t,sn)
            off=side*math.sin(ph+f*5)*curl*L*f
            q0=pt+off+sn*hh*min(1,f*2.2)*(1 if drop==0 else 1)
            V.append(q0-side*ww);V.append(q0+side*ww);N.append(sn);N.append(sn)
            for _ in(0,1):C.append(h*(rootdark+(1-rootdark)*min(1,f*1.6)));src.append((i,q))
            if e<seg:a=st+e*2;F.append((a,a+1,a+3,a+2))
            step=L/seg;d=d+np.array([0,0,-drop])*f;pt=pt+t*step*(1-drop*.0)
            if drop and f>.3:pt=pt+np.array([0,0,-1])*step*drop*.35
            hit=bvh.find_nearest(Vector(pt))
            if hit[0] is not None:
                cp=np.array(hit[0]);sg=np.array(hit[1]);
                if sg.dot(nn)<-.2:sg=-sg
                if drop==0 or (pt-cp).dot(sg)<0:pt=cp
    m=bpy.data.meshes.new(name);m.from_pydata([tuple(v) for v in V],[],F);ob=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(ob)
    ca=m.color_attributes.new('Color','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.hstack([np.array(C),np.ones((len(C),1))]).ravel())
    m.materials.append(strandmat());m.shade_smooth();m.normals_split_custom_set_from_vertices([tuple(x) for x in N])
    names={g.index:g.name for g in b.vertex_groups};bones=set(x.name for x in o['rig'].data.bones);gs={}
    for idx in range(0,len(src),2*(seg+1)):
        i,q=src[idx];acc={}
        for j in range(3):
            for g in me.vertices[int(i[j])].groups:
                nm=names[g.group]
                if nm in bones:acc[nm]=acc.get(nm,0)+g.weight*q[j]
        for nm,wt in acc.items():
            if wt>.01:
                vg=gs.get(nm) or gs.setdefault(nm,ob.vertex_groups.new(name=nm));vg.add(list(range(idx,idx+2*(seg+1))),wt,'REPLACE')
    ob.parent=o['rig'];md=ob.modifiers.new('Armature','ARMATURE');md.object=o['rig'];STR[ob.name]=src;return ob
def beard(o,style,color,n=6000,length=.03,grey=.12,width=.00045,seed=1):
    def path(p,r):
        x=p[0];top=p[2]>LIPZ and p[1]<-.13 and abs(x)<.036
        if top:return (.0135*(1-abs(x)*9)*(.7+r.random()*.5),(np.sign(x+1e-6)*(.5+abs(x)*16)+r.gauss(0,.12),0,-.8),.0035,.05,0)
        k=smooth(1.53,1.44,p[2]);return (length*(.35+.65*k)*(.75+r.random()*.5),(-x*2+r.gauss(0,.13),-.35*k+r.gauss(0,.1),-1),.004+.006*k,.07,.9*k)
    return grow(o,lambda c,s:dens(style,c),path,color,n,width,4,grey,seed,name='Beard')
def tint(o,style,color,hair=True,scalp=None,k=.72):
    """colour the skin under the hair so no bare skin shows between strands"""
    b=o['body'];base,cur,T,nr,bvh,sc=setup(o);me=b.data;ca=me.color_attributes.get('Under') or me.color_attributes.new('Under','FLOAT_COLOR','POINT')
    col=np.array(hexlin(color))*.6;A=np.ones((len(me.vertices),4));A[:,3]=0;A[:,:3]=col
    for i in range(13380):
        v=dens(style,base[i]) if style else 0
        s=(scalp(base[i],sc[i]) if scalp else sc[i]) if hair else 0
        A[i,3]=min(1,max(min(v,1)*k,s*.92))
    ca.data.foreach_set('color',A.ravel())
    for m in me.materials:
        t=m.node_tree;p=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0];l=p.inputs['Base Color'].links
        if not l or 'under' in t.nodes:continue
        a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Under';x=t.nodes.new('ShaderNodeMix');x.name='under';x.data_type='RGBA';fr=l[0].from_socket
        t.links.new(a.outputs[1],x.inputs[0]);t.links.new(fr,x.inputs[6]);t.links.new(a.outputs[0],x.inputs[7]);t.links.new(x.outputs[2],p.inputs['Base Color'])
def combed(o,color,kind='side',n=9000,grey=.05,width=.0006,seed=3,length=.06,bald=0):
    """kind: side (parted), back (swept back), long (over the ears), crop"""
    part=.032
    def scalp(p,s):
        if s<.5:return 0
        if bald and p[2]>1.575+.02*max(0,(-p[1]-.05)*10) :return 0
        return 1
    def path(p,r):
        x,y,z=p;g=lambda a:r.gauss(0,a);L=length*(.7+r.random()*.5)
        if bald or kind=='crop':return (L*(.35 if kind=='crop' else .6),(g(.1),.5+g(.1),-.9),.004,.03,0)
        if kind=='back':
            s=smooth(1.6,1.52,z);return (L,(x*2+g(.07),1,-.35-.9*s+g(.05)),.009,.03,0)
        if kind=='bun':return (L*1.5,(x*.9+g(.05),1,-.12+g(.05)),.008,.02,0)
        top=smooth(1.585,1.63,z)
        pp=0 if kind in('bob','plaits') else part
        a=1 if x>pp else -1
        if kind=='bob':
            f=np.array((a*(.9*top+.25),.12+g(.05),-.2-1.1*(1-top)));return (length*2.3*(.85+r.random()*.3)*(.62+.38*top),f,.016,.03,.75)
        if kind=='plaits':return (L*1.5,(a*.8*top+a*.1,.5,-.3-.6*(1-top)),.008,.02,0)
        side=np.array((a*1.,.25,-.15));down=np.array((0,.55,-1.))
        f=side*top+down*(1-top);f=f+np.array((g(.09),g(.09),g(.05)))
        return (L*(1.15 if x<part else .8)*(1 if kind!='long' else 1.35),f,.011*top+.007,.05,0)
    ob=grow(o,lambda c,s:scalp(c,s),path,color,n,width,6,grey,seed,name='Hair');ob['scalp']=1
    return ob,scalp

def coil(o,color,kind='bun',n=1500,width=.0012,seed=9,grey=.03):
    """a wound bun at the back of the head, or a plait on each shoulder, made of strands"""
    base,cur,T,nr,bvh,sc=setup(o);rnd=random.Random(seed);V=[];F=[];C=[];N=[];c0=np.array(hexlin(color));b=o['body']
    idx=[i for i in range(13380) if sc[i]>.5];back=cur[idx][:,1].max();top=cur[idx][:,2].max()
    def strand(P,Nn,h):
        st=len(V);m=len(P)
        for e in range(m):
            t=P[min(e+1,m-1)]-P[max(e-1,0)];sd=np.cross(t,Nn[e]);sd/=np.linalg.norm(sd)+1e-9;ww=width*(1-.5*abs(2*e/(m-1)-1)**4)
            V.append(P[e]-sd*ww);V.append(P[e]+sd*ww);N.extend([Nn[e]]*2);C.extend([h]*2)
            if e<m-1:a=st+e*2;F.append((a,a+1,a+3,a+2))
    if kind=='bun':
        ce=np.array((0,back+.018,top-.075))
        for s in range(n):
            a0=rnd.random()*6.28;R=.031;v=rnd.random()*6.28;tw=rnd.choice((.5,.6,.7));P=[];Q=[]
            for e in range(9):
                a=a0+e*.22;q=v+e*.22*tw*3;rr=.021*(.9+.12*math.sin(q*3+a*5));nn=np.array((math.cos(a)*math.cos(q),math.sin(q)*1.0,math.sin(a)*math.cos(q)));P.append(ce+np.array((math.cos(a)*R,0,math.sin(a)*R))+nn*rr*np.array((1,1.15,1)));Q.append(nn)
            strand(P,Q,np.clip(c0*(.6+.8*rnd.random()),0,1))
    else:
        for sx in(-1,1):
            for s in range(n//2):
                w=rnd.randrange(3);v=rnd.random()*6.28;t0=rnd.random()*.75;P=[];Q=[]
                for e in range(8):
                    t=t0+e*.035;ph=t*26+w*2.094;y0=-.02-.1*smooth(0,.5,t);z0=top-.16-.27*t;cx=sx*(.088+.012*math.sin(t*3)-.01*t)
                    oc=np.array((math.sin(ph)*.011,math.sin(2*ph)*.006,0));nn=np.array((math.cos(v),math.sin(v),0));fat=.0105*(1-.35*t);P.append(np.array((cx,y0,z0))+oc+nn*fat);Q.append(nn)
                strand(P,Q,np.clip(c0*(.6+.8*rnd.random()),0,1))
    m=bpy.data.meshes.new('Coil');m.from_pydata([tuple(v) for v in V],[],F);ob=bpy.data.objects.new('Coil',m);bpy.context.scene.collection.objects.link(ob);ca=m.color_attributes.new('Color','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.hstack([np.array(C),np.ones((len(C),1))]).ravel());m.materials.append(strandmat());m.shade_smooth();m.normals_split_custom_set_from_vertices([tuple(x/np.linalg.norm(x)) for x in N])
    vg=ob.vertex_groups.new(name='head');vg.add(list(range(len(V))),1,'REPLACE');ob.parent=o['rig'];md=ob.modifiers.new('Armature','ARMATURE');md.object=o['rig'];ob['scalp']=1;STR[ob.name]=[];return ob
