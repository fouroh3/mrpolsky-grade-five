"""The dig crew for Badlands Dig: field scientists in sun hats, one kneeling with a brush"""
from folk1 import *
def brush(o):
    pass
def D(base,sh,tr,hat_,band,v=True):
    c=dict(base);c['paint']={SW:('linen',sh,1),TR:('canvas',tr,.5),SH:('leather','#4a3220',.3)}
    def ex(o):
        if v:vest_(o)
        straw(o,hat_,band,1.75,-5);drape(o,under(o),.98,1.03,-180,180,.018,F('leather','#2c2118'),'belt',64,4,smooth=12)
    c['extra']=ex;return c
CASTS=dict(
d0=D(woman(age=.64,skin='young_african_female',race=mixr(0,0,1),haircol='#1d1411',comb='plaits',warm=.8,targets=face(91)),'#35606b','#6d5f45','#c9ab72','#3b2417'),
d1=D(m_(age=.72,skin='middleage_caucasian_male' if 0 else 'young_caucasian_male2',haircol='#8a7a68',grey=.4,beard='full',comb='crop',warm=.7,targets=face(92)),'#8f6a3c','#54503f','#8a6a44','#2a1a10'),
d2=D(woman(age=.6,skin='young_asian_female',race=mixr(1,0),haircol='#1b1512',comb='plaits',warm=.8,targets=face(93)),'#96463c','#5d5644','#e0cda0','#2c4a63',False),
d3=D(m_(age=.62,skin='jartur69_middleage',race=mixr(.2,.6,.2),tone=BR,haircol='#2a1b13',comb='crop',warm=.8,targets=face(94)),'#66744a','#5a4e3a','#a98a58','#3b2417'))
KN=dict(thigh_l=(.1,-1,-.18),calf_l=(0,.05,-1),foot_l=(.05,-1,-.35),thigh_r=(-.1,-.25,-1),calf_r=(0,1,-.12),foot_r=(0,.35,-1),spine_01={'x':16},spine_02={'x':10})
def kn(a,b):return S(**KN,upperarm_r=(-.3+a*.15,-.75,-.7),lowerarm_r=(.2*a,-.75,-.75),hand_r=(.3*a,-.6,-.8),upperarm_l=(.3,-.55,-.8),lowerarm_l=(-.05,-.95,-.3),hand_l=(0,-.9,-.4))
POSES=dict(sit=S(),ask=STANDS['ask'],joy=STANDS['joy'],ka=kn(-1,0),kb=kn(1,0),kj=S(**{**KN,'spine_01':{'x':-4},'spine_02':{'x':0}},upperarm_r=(-.45,-.15,.9),lowerarm_r=(-.05,-.2,1),hand_r=(0,-.1,1),upperarm_l=(.45,-.15,.9),lowerarm_l=(.05,-.2,1),hand_l=(0,-.1,1)),
point=S(upperarm_r=(-.45,-.85,-.25),lowerarm_r=(-.3,-1,-.15),hand_r=(-.3,-1,-.2),spine_01={'x':4}),hips=S(upperarm_l=(.75,.1,-.65),lowerarm_l=(-.65,-.35,-.45),upperarm_r=(-.75,.1,-.65),lowerarm_r=(.65,-.35,-.45)))
