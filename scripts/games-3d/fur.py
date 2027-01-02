"""fur and feathers: thin blades on a body, coloured point by point"""
from kit2 import *
FK=1
def fur(o,n,length,width,col,lie=.75,flow=None,mat=None,seed=1,name='fur',keep=None,curl=.25):
    """col(x,y,z,nx,ny,nz)->hex; flow(x,y,z)->direction the hair lies (game axes)"""
    n=int(n*FK);width*=FK**-.5;r=random.Random(seed);me=o.data;me.calc_loop_triangles();A=np.array([t.area for t in me.loop_triangles]);cs=np.cumsum(A/A.sum());V=[];F=[];C=[];M=o.matrix_world
    for k in range(n):
        t=me.loop_triangles[min(len(A)-1,int(np.searchsorted(cs,r.random())))];a,b=r.random(),r.random()
        if a+b>1:a,b=1-a,1-b
        v=[me.vertices[i] for i in t.vertices];p=v[0].co*(1-a-b)+v[1].co*a+v[2].co*b;nn=(v[0].normal*(1-a-b)+v[1].normal*a+v[2].normal*b).normalized();p=M@p;G=(p.x,p.z,-p.y);NN=(nn.x,nn.z,-nn.y)
        if keep and not keep(*G,*NN):continue
        fl=Vector(gp(*(flow(*G) if flow else (-1,-.3,0))));fl=(fl-nn*fl.dot(nn));fl=fl.normalized() if fl.length>1e-4 else nn.orthogonal();L=length(*G) if callable(length) else length
        if L<=0:continue
        L*=r.uniform(.7,1.25);d=(nn*(1-lie)+fl*lie+Vector((r.gauss(0,.16),r.gauss(0,.16),r.gauss(0,.16)))).normalized();s=d.cross(nn).normalized()*width*r.uniform(.7,1.3);m=p+d*L*.55;e=p+(d*(1-curl)+fl*curl).normalized()*L;i=len(V);V+=[p-s,p+s,m-s*.7,m+s*.7,e];F+=[(i,i+1,i+3,i+2),(i+2,i+3,i+4)]
        c_=col(*G,*NN);c=Vector(lin(c_)[:3] if isinstance(c_,str) else c_[:3])*r.uniform(.72,1.25);C+=[tuple(c*.55)]*2+[tuple(c*.95)]*2+[tuple(c*1.15)]
    q=mesh(name,V,F,mat or furmat(),True);a=q.data.color_attributes.new('_col','FLOAT_COLOR','POINT')
    for i,c in enumerate(C):a.data[i].color=(*c,1)
    return q
def furmat(name='fur',rough=.85):
    m=bpy.data.materials.get(name)
    if m:return m
    m=pbr(name,None,'#ffffff',rough);t=m.node_tree;a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='_col';t.links.new(a.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);m.use_backface_culling=False;return m
