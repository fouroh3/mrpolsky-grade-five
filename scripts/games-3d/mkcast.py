import sys;sys.path.insert(0,'/tmp/v')
from cast import *
import time
SIT={'thigh_l':(.16,-1,-.06),'thigh_r':(-.16,-1,-.06),'calf_l':(0,-.05,-1),'calf_r':(0,-.05,-1),'foot_l':(.1,-1,-.3),'foot_r':(-.1,-1,-.3),'spine_01':{'x':-3},
'upperarm_l':(.3,-.5,-.8),'upperarm_r':(-.3,-.5,-.8),'lowerarm_l':(-.5,-.85,.05),'lowerarm_r':(.5,-.85,.05),'hand_l':(-.55,-.8,-.12),'hand_r':(.55,-.8,-.12)}
def W(**k):d=dict(SIT);d.update(k);return d
POSES={'sit':SIT,
'up':W(upperarm_r=(-.78,-.5,-.12),lowerarm_r=(.16,-.16,1),hand_r=(.1,-.1,1,0),spine_01={'x':2}),
'talk':W(upperarm_r=(-.45,-.62,-.62),lowerarm_r=(-.15,-.85,.5),hand_r=(-.2,-.85,.3,60),spine_01={'x':-9}),
'no':W(upperarm_l=(.28,-.42,-.86),upperarm_r=(-.28,-.42,-.86),lowerarm_l=(-.93,-.42,.12),lowerarm_r=(.93,-.36,.02),hand_l=(-.95,-.12,.1),hand_r=(.95,-.1,0),spine_01={'x':5})}
L=sys.argv[sys.argv.index('--')+1].split(',');PIC='pic' in sys.argv
for k in L:
    t=time.time();c=CAST[k]
    try:
        o=build(c,None);r=o['rig']
        if PIC:
            pose(r,POSES[next((a[5:] for a in sys.argv if a.startswith('pose=')),'sit')]);cam=studio((420,470),16,.9);cam.data.lens=75;shot(cam,(-.3,-2.4,1.62),(0,-.15,1.3),'/tmp/v/cast/%s.png'%k)
        else:export(o,'/tmp/v/rt/cast/%s.glb'%k,POSES)
        print('OK',k,round(time.time()-t,1))
    except Exception as e:
        import traceback;traceback.print_exc()
