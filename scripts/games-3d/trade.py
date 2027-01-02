"""people on the Silk Road, about 100 CE"""
from folk1 import *
BT='rehmanpolanski_viking_boots'
def top(o):return max((o[SW].matrix_world@v.co).z for v in o[SW].data.vertices)
def robe(o,c,z0=.12,z1=0,f=.1,m='linen',trim=None,wrap=1):
    T_=top(o);z1=T_-.035;drape(o,under(o),z0,z1,-180,180,.014,F(m,c),'robe',110,46,flare=f);q=o['robe'];o['flare']=f;wz=T_-.44
    if trim:
        q.data.materials.append(F('trim',trim));cy=sum(v.co.y for v in q.data.vertices)/len(q.data.vertices)
        for p in q.data.polygons:
            x,y,z=p.center;a=math.degrees(math.atan2(x,-(y-cy)));t=min(1,max(0,(z1-z)/(z1-wz)));e=-24+58*t;e2=24-58*t
            if z<z0+.05 or(wrap and (abs(a-e)<4.5 or(z>wz and abs(a-e2)<4.5 and a>e-1))):p.material_index=1
def sash(o,c,z=0,h=.065,m='trim'):
    z=top(o)-.47;n=len(o.get('robe').data.vertices);drape(o,[o['robe']],z,z+h,-180,180,.008,F(m,c),'sash',90,7,smooth=10)
def cloak(o,c):drape(o,[o['robe']],.28,top(o)-.05,75,285,.02,F('wool',c),'cape',50,36,flare=.03,width=lambda v:1+.1*v)
def scarf(o,c):
    for i,(z,q) in enumerate(((1.4,.05),(1.43,.035))):drape(o,under(o),z,z+.05,-180,180,q,F('linen',c),'scarf%d'%i,60,7,smooth=14)
def turban(o,c):
    hat(o,[(.98,-.01),(1.25,-.012),(1.5,.012),(1.52,.04),(1.35,.07),(1.0,.1),(.7,.125),(.3,.135),(0,.136)],.075,F('linen',c),-9,.012,'hat',72,wob=lambda a,r,h:.007*math.sin(a*2+h*90)+.004*math.sin(a*5+h*150))
def cone(o,c,t):
    hat(o,[(1.0,-.012),(1.03,-.008),(1.0,.05),(.86,.12),(.6,.19),(.34,.24),(.12,.262),(0,.265)],.075,F('felt',c),8,.012,'hat');hat(o,[(1.03,-.014),(1.09,-.01),(1.09,.03),(1.02,.034)],.075,F('trim',t),8,.012,'hatband')
def cap(o,c,h=.1):
    hat(o,[(1.0,-.006),(1.02,.0),(1.0,h*.6),(.93,h),(.4,h*1.15),(0,h*1.17)],.06,F('felt',c),-6,.01,'hat')
def hanh(o):
    hat(o,[(1.0,-.004),(1.02,.0),(1.0,.05),(.7,.075),(0,.08)],.05,F('felt','#15151b'),-8,.01,'hat');hat(o,[(.5,.06),(.52,.12),(.46,.135),(0,.137)],.05,F('felt','#15151b'),-8,.01,'hatband')
def veil(o,c):
    hat(o,[(1.0,-.02),(1.05,-.01),(1.03,.04),(.85,.08),(.5,.103),(0,.11)],.075,F('linen',c),-20,.014,'hat',64);T_=top(o);drape(o,[o['robe']],T_-.3,T_-.045,38,322,.022,F('linen',c),'scarf0',60,14,flare=.03,smooth=8);hat(o,[(1.16,-.17),(1.1,-.1),(1.05,-.01)],.075,F('linen',c),-20,.014,'scarf1',64,wob=lambda a,r,h:0);V=o['scarf1'].data;import bmesh as B_;bm=B_.new();bm.from_mesh(V);t,cy,rx,ry=ring(o,.075,.014);B_.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().y<cy-.01],context='FACES');bm.to_mesh(V);bm.free()
def C_(b,sw,tr,sh,ex,bt=0):
    c=dict(b);c['paint']={SW:('linen',sw,1),TR:('linen',tr,.5),SH:('leather',sh,.3)};c['extra']=ex;return c
TN3=(.74,.6,.48)
CASTS=dict(
t0=C_(m_(age=.66,skin='jartur69_middleage',race=mixr(.3,.5,.2),tone=BR,haircol='#2a1b13',beard='full',comb='crop',warm=.7,targets=face(101)),'#8d3324','#5b4a38','#3b2417',lambda o:(robe(o,'#8d3324',.55,1.45,.09,'wool','#d3a04a'),sash(o,'#2d5b5e'),cone(o,'#c9a878','#8d3324'))),
t1=C_(m_(age=.76,skin='middleage_asian_male',race=mixr(1,0),haircol='#15100e',comb='side',beard='stache',warm=.7,targets=face(102)),'#23406e','#2a2a33','#16161a',lambda o:(robe(o,'#23406e',.07,1.46,.13,'linen','#c8a75a'),sash(o,'#8e1f24'),hanh(o))),
t2=C_(woman(age=.64,skin='young_asian_female',race=mixr(1,0),haircol='#15100e',comb='plaits',warm=.7,targets=face(103)),'#4f8f7c','#3a4a48','#2a1f1a',lambda o:(robe(o,'#4f8f7c',.07,1.44,.15,'linen','#e9d9b0'),sash(o,'#b8433a',0,.1))),
t3=C_(m_(age=.72,skin='jartur69_middleage',race=mixr(.2,.3,.5),tone=DK,haircol='#1b1310',beard='stache',comb='crop',warm=.7,targets=face(104)),'#c79a4e','#e6dcc6','#3b2417',lambda o:(robe(o,'#c79a4e',.42,1.45,.14,'wool','#7a2338'),sash(o,'#7a2338'),turban(o,'#e9dfc8'))),
t4=C_(woman(age=.7,skin='middleage_caucasian_female',race=mixr(.1,.8,.1),tone=TN3,haircol='#1b1310',comb='bun',warm=.7,targets=face(105)),'#7a3b6b','#3b2a3a','#2a1712',lambda o:(robe(o,'#7a3b6b',.07,1.44,.15,'linen','#d8b25a'),sash(o,'#d8b25a',1.03,.05),veil(o,'#e7cfa2'))),
t5=C_(m_(age=.68,skin='middleage_caucasian_male',race=mixr(.1,.8,.1),tone=TN3,haircol='#2b1d14',comb='crop',warm=.7,targets=face(106)),'#ece1c8','#c9b896','#5a3a22',lambda o:(robe(o,'#ece1c8',.5,1.45,.1,'linen','#8e2f24',0),sash(o,'#5a3a22',.99,.045,'leather'),cloak(o,'#a5482c'))),
t6=C_(m_(age=.8,skin='jartur69_middleage',race=mixr(.1,.7,.2),tone=BR,haircol='#4b443e',grey=.4,beard='full',comb='side',warm=.7,targets=face(107)),'#3f6b4c','#4a4438','#3b2417',lambda o:(robe(o,'#3f6b4c',.2,1.45,.12,'linen','#d9b660'),sash(o,'#b5652a'),turban(o,'#b9482f'))))
GEST=dict(st=STANDS['sit'],ask=STANDS['ask'],joy=STANDS['joy'])
def ws(s):
    d=step(s,.3);d.update(upperarm_r=(-.25,-.35,-.9),lowerarm_r=(-.15,-.9,.2),hand_r=(0,-.9,.3));return d
POSES=dict(sit=S(),ask=STANDS['ask'],wave=S(upperarm_r=(-.5,-.15,.75),lowerarm_r=(.15,-.25,1),hand_r=(.1,-.1,1)),lead=S(upperarm_r=(-.25,-.35,-.9),lowerarm_r=(-.15,-.9,.2),hand_r=(0,-.9,.3)),wa=ws(1),wb=ws(-1),hold=S(upperarm_l=(.25,-.3,-.9),upperarm_r=(-.25,-.3,-.9),lowerarm_l=(-.35,-1,.02),lowerarm_r=(.35,-1,.02),hand_l=(-.5,-1,0),hand_r=(.5,-1,0)))
