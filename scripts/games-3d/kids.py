"""Ten children for the school party and other crowds. Light models: no moving faces, painted-card hair. Always long sleeves, trousers and shoes."""
from garb import *
SW,TR,SH='toigo_fisherman_sweater','toigo_wool_pants','shoes03'
def light(o,keep=.3):
    for k in('body','lash','brow'):
        ob=o.get(k)
        if ob and ob.data.shape_keys:ob.shape_key_clear()
    decimate(o['body'],keep);decimate(o['eyes'],.35)
    for k in(SW,TR,SH):
        if k in o:decimate(o[k],.55)
    if 'hair' in o:
        for m in o['hair'].data.materials:m.name='cards'
        n=len(o['hair'].data.polygons)
        if n>2500 and not o.get('noDec'):decimate(o['hair'],2500/n)
def kid(g,race,skin,hair,sw,tr,seed,tone=None,**k):
    d=dict(gender=g,age=.2,weight=.5,muscle=.35,height=.5,proportions=.5,race=race,skin=skin,hair=hair,comb=None,haircol='#2a1a12',brow='eyebrow009' if g>.5 else 'eyebrow012',lash='eyelashes01',warm=1.0,lift=.5,eye='brown',targets={a:v*.5 for a,v in face(seed).items() if a.startswith(('nose','mouth','eyes'))},paint={SW:('knit',sw,1),TR:('canvas',tr,1),SH:('rubber','#e9e7e2',1)},extra=light)
    if tone:d['tone']=tone
    d.update(k);return d
CM,CF='young_caucasian_male2','young_caucasian_female';AM,AF='young_african_male','young_african_female';SM,SF='young_asian_male','young_asian_female'
A,C_,Z=(1,0,0),(0,1,0),(0,0,1)
m=lambda t:mixr(*t)
CASTS=dict(
k1=kid(1,m(C_),CM,'short02','#d8472f','#2f3d66',71,eye='blue'),
k2=kid(0,m(Z),AF,'ponytail01','#f0b429','#4a3a66',72,extra=lambda o:light(dict(o,noDec=1))),
k3=kid(1,m(A),SM,'short04','#2e86c1','#3a3a40',73),
k4=kid(0,m(C_),CF,'ponytail01','#8e5bd0','#33496b',74,eye='green'),
k5=kid(1,m(Z),AM,'short04','#2f9e6e','#54452f',75),
k6=kid(0,m(A),SF,'toigo_blunt_bob_with_bangs','#e2558a','#3b4a5e',76),
k7=kid(1,mixr(.4,.5,.1),CM,'short01','#e8772e','#2e4a4a',77,tone=(.8,.66,.54)),
k8=kid(0,mixr(.5,.5),SF,'braid01','#36b3b0','#4b3b52',78,tone=(.86,.72,.6)),
k9=kid(0,mixr(.2,.3,.5),AF,'long01','#e9e4d8','#5a3550',79,tone=(1.15,1.1,1.05)),
k0=kid(1,mixr(.3,.6,.1),CM,'short02','#454fa8','#5f5a50',80,tone=(.78,.63,.5)))
POSES={'sit':S(),'wa':step(1),'wb':step(-1),
'da':S(upperarm_l=(.7,-.2,.7),lowerarm_l=(.25,-.2,1),hand_l=(.1,-.1,1),upperarm_r=(-.8,-.5,-.2),lowerarm_r=(.3,-1,.2),hand_r=(.3,-1,.3),thigh_l=(.16,-.3,-1),calf_l=(.0,.35,-1),spine_01={'y':7,'x':4}),
'db':S(upperarm_r=(-.7,-.2,.7),lowerarm_r=(-.25,-.2,1),hand_r=(-.1,-.1,1),upperarm_l=(.8,-.5,-.2),lowerarm_l=(-.3,-1,.2),hand_l=(-.3,-1,.3),thigh_r=(-.16,-.3,-1),calf_r=(.0,.35,-1),spine_01={'y':-7,'x':4}),
'up':S(upperarm_l=(.5,-.15,.9),lowerarm_l=(.05,-.2,1),hand_l=(.0,-.1,1),upperarm_r=(-.5,-.15,.9),lowerarm_r=(-.05,-.2,1),hand_r=(0,-.1,1)),
'sad':S(upperarm_l=(.3,-.25,-.9),upperarm_r=(-.3,-.25,-.9),lowerarm_l=(-.9,-.5,.14),lowerarm_r=(.9,-.44,.04),hand_l=(-.95,-.12,.1),hand_r=(.95,-.1,0),spine_01={'x':-8}),
'work':S(upperarm_l=(.25,-.55,-.8),upperarm_r=(-.25,-.55,-.8),lowerarm_l=(-.25,-1,.05),lowerarm_r=(.25,-1,.05),hand_l=(-.3,-1,-.1),hand_r=(.3,-1,-.1),spine_01={'x':-10})}
