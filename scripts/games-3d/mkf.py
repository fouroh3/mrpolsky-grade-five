"""mkf.py module -- keys [pic] [pose=x] : people for the other games, from a CASTS dict"""
import sys,importlib,time;sys.path.insert(0,'/tmp/v')
from garb import *
i=sys.argv.index('--');M=importlib.import_module(sys.argv[i+1]);PS=getattr(M,'POSES',STANDS);ks=sys.argv[i+2];PIC='pic' in sys.argv;ps=next((a[5:] for a in sys.argv if a.startswith('pose=')),'sit')
import os;os.makedirs('/tmp/v/rt/'+sys.argv[i+1],exist_ok=True)
for k in(list(M.CASTS) if ks=='all' else ks.split(',')):
    t=time.time()
    try:
        o=build(dress(M.CASTS[k]),None,1900,1500)
        if PIC:
            pose(o['rig'],PS[ps]);cam=studio((400,760),12,.9);H_=max((v.co.z for v in o['body'].data.vertices));cam.data.lens=62;shot(cam,(-.9,-4.1,1.35),(0,0,H_*.5),'/tmp/v/cast/%s.png'%k)
            cam.data.lens=170;bpy.context.scene.render.resolution_y=400;shot(cam,(-.7,-4.1,H_),(0,-.05,H_-.13),'/tmp/v/cast/%s-f.png'%k)
        else:
            export(o,'/tmp/v/rt/%s/%s.glb'%(sys.argv[i+1],k),PS)
        print('OK',k,round(time.time()-t,1))
    except Exception:
        import traceback;traceback.print_exc()
