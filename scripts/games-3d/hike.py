"""Six cave explorers with hard hats and head lamps, for Rescue Robot"""
from folk1 import *
def hard(o,c='#e8b21e'):
    hat(o,[(1.28,-.012),(1.3,-.006),(1.05,.004),(1.03,.03),(.99,.065),(.88,.105),(.66,.135),(.34,.152),(0,.157)],.075,F('rubber',c,.35),-5,.014,'hard')
    hat(o,[(1.045,.012),(1.06,.016),(1.06,.04),(1.04,.044)],.075,F('leather','#22252b'),-5,.014,'strap')
    t,cy,rx,ry=ring(o,.03,.0);V=[];P=[];n=28;c0=(0,cy-ry*1.0-.045,t-.022)
    for r,d in((.026,.03),(.03,.0),(.03,-.012),(.024,-.014)):
        for k in range(n):a=k/n*2*math.pi;V.append((c0[0]+math.cos(a)*r,c0[1]+d,c0[2]+math.sin(a)*r))
    for j in range(3):
        for k in range(n):P.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
    onhead(o,V,P,F('metal','#3b3f45',.35,1),'lampbody');V=[(c0[0],c0[1]-.013,c0[2])]+[(c0[0]+math.cos(k/n*6.2832)*.024,c0[1]-.0125,c0[2]+math.sin(k/n*6.2832)*.024) for k in range(n)];onhead(o,V,[(0,k+1,(k+1)%n+1) for k in range(n)],F('lamp','#fff3cf',.2),'lamp')
def pack(o,c):drape(o,under(o),.98,1.03,-180,180,.018,F('leather','#2c2118'),'belt',64,4,smooth=12)
def H(base,jk,tr,hc,**k):
    c=dict(base);c['paint']={SW:('nylon',jk,1),TR:('canvas',tr,.5),SH:('leather','#4a3524',.3)};c['extra']=lambda o:(hard(o,hc),pack(o,0));return c
A=dict(w1=woman(age=.6,skin='young_asian_female',race=mixr(1,0),haircol='#1b1512',comb='plaits',warm=.7,targets=face(73)),m1=m_(age=.66,skin='jartur69_middleage',race=mixr(.3,.5,.2),tone=BR,haircol='#2a1b13',beard='full',comb='crop',warm=.7,targets=face(74)),w2=woman(age=.62,skin='young_african_female',race=mixr(0,0,1),haircol='#1d1411',comb='plaits',warm=.8,targets=face(81)),m2=m_(age=.6,skin='young_caucasian_male2',haircol='#6a4526',comb='crop',warm=.6,targets=face(82)),w3=woman(age=.72,haircol='#9a7248',grey=.15,comb='bun',warm=.9,targets=face(83)),m3=m_(age=.74,skin='middleage_asian_male',race=mixr(1,0),haircol='#2a211e',comb='side',beard='stache',warm=.7,targets=face(84)))
CASTS=dict(h0=H(A['w1'],'#d8502b','#3d4450','#f0b81f'),h1=H(A['m1'],'#2b6ca3','#5a5346','#f2f0ea'),h2=H(A['w2'],'#2f8f86','#3a4152','#d8402c'),h3=H(A['m2'],'#2f8a5c','#4d463a','#f0b81f'),h4=H(A['w3'],'#8a4fb0','#454a3c','#f2f0ea'),h5=H(A['m3'],'#c23a66','#3d4450','#2f7fd0'))
POSES=dict(STANDS);POSES['ride']=S(thigh_l=(.12,-1,-.12),thigh_r=(-.12,-1,-.12),calf_l=(.02,-.1,-1),calf_r=(-.02,-.1,-1),upperarm_l=(.3,-.3,-.9),upperarm_r=(-.3,-.3,-.9),lowerarm_l=(-.1,-.9,-.3),lowerarm_r=(.1,-.9,-.3))
POSES['wave']=S(upperarm_r=(-.5,-.15,.75),lowerarm_r=(.15,-.25,1),hand_r=(.1,-.1,1),spine_01={'x':3})
