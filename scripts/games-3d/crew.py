"""River Race paddlers: the children from kids.py in life jackets, sitting, with paddling poses"""
from kids import *
import kids as K_
def jacket(o):
    u=[v for k,v in o.items() if k==SW]
    zs=[(o[SW].matrix_world@v.co).z for v in o[SW].data.vertices];a,b=min(zs),max(zs);h=b-a
    for s,(p,q) in(('jl',(8,180)),('jr',(-180,-8))):drape(o,u,a+h*.12,b-h*.1,p,q,.032,F('nylon','#d8472f'),s,22,16)
    for t in(.3,.5,.68):drape(o,u,a+h*t,a+h*t+.022,-180,180,.04,F('canvas','#1d2126'),'strap%d'%int(t*100),44,3,smooth=8)
def crew(k):
    c=dict(K_.CASTS[k]);f=c['extra'];c['extra']=lambda o:(jacket(o),f(o));return c
CASTS={k:crew(k) for k in('k1','k2','k3','k5','k6','k7','k8','k0')}
LEG=dict(thigh_l=(.16,-1,-.12),thigh_r=(-.16,-1,-.12),calf_l=(.05,-.55,-.8),calf_r=(-.05,-.55,-.8),foot_l=(.1,-1,-.2),foot_r=(-.1,-1,-.2))
def P(**k):d=S(**LEG);d.update(k);return d
def mir(p):
    q={}
    for k,v in p.items():
        k2=k[:-2]+('_r' if k.endswith('_l') else '_l') if k[-2:] in('_l','_r') else k
        q[k2]=dict(v,**({'y':-v['y']} if 'y' in v else {}),**({'z':-v['z']} if 'z' in v else {})) if isinstance(v,dict) else (-v[0],)+tuple(v[1:3])+(tuple(-a for a in v[3:]))
    return q
pa=P(upperarm_r=(-.5,-.85,-.35),lowerarm_r=(-.35,-.85,-.5),hand_r=(-.3,-.8,-.5),upperarm_l=(.1,-.95,.2),lowerarm_l=(-.72,-.6,.42),hand_l=(-.8,-.5,.3),spine_01={'x':-14,'y':-8})
pb=P(upperarm_r=(-.62,.1,-.8),lowerarm_r=(-.5,-.55,-.72),hand_r=(-.4,-.7,-.5),upperarm_l=(.05,-.95,-.1),lowerarm_l=(-.8,-.6,.02),hand_l=(-.85,-.5,0),spine_01={'x':-3,'y':12})
POSES={'sit':P(upperarm_l=(.3,-.45,-.85),upperarm_r=(-.3,-.45,-.85),lowerarm_l=(.05,-1,-.1),lowerarm_r=(-.05,-1,-.1),hand_l=(0,-1,-.1),hand_r=(0,-1,-.1)),'pa':pa,'pb':pb,'qa':mir(pa),'qb':mir(pb),
'up':P(upperarm_l=(.5,-.15,.9),lowerarm_l=(.05,-.2,1),hand_l=(.0,-.1,1),upperarm_r=(-.5,-.15,.9),lowerarm_r=(-.05,-.2,1),hand_r=(0,-.1,1)),
'st':S(),'cheer':S(upperarm_l=(.5,-.15,.9),lowerarm_l=(.05,-.2,1),hand_l=(.0,-.1,1),upperarm_r=(-.5,-.15,.9),lowerarm_r=(-.05,-.2,1),hand_r=(0,-.1,1))}
