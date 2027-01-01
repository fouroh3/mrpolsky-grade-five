import sys;sys.path.insert(0,'/tmp/v')
from kit import *
wipe();o=model('cross_pein_hammer',(0,0,0),0,1);print([tuple(round(v,2) for v in c) for c in o.bound_box]);s=1.0/max(o.dimensions);bb=[Vector(c) for c in o.bound_box];c=sum(bb,Vector())/8;zt=max(b.z for b in bb)
for v in o.data.vertices:v.co=Vector(((v.co.x-c.x)*1.25,(v.co.y-c.y)*1.25,v.co.z-zt))*s;v.co.z+=.2
if '--flip' in sys.argv:
    pass
o.name='hammer';bakeset('ham',[],[],[o],None,24)
