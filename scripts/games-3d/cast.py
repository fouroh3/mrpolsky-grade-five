"""The people at the table, as build settings. All invented faces; nobody here is meant to be a real person."""
import sys;sys.path.insert(0,'/tmp/v')
from person import *
SU='toigo_suit_with_jacket'
def man(**k):
    d=dict(gender=1,age=.7,weight=.42,muscle=.38,height=.5,proportions=.5,brow='eyebrow009',wear=[SU,'shoes03'],suit=SU,coat='#23262f',vest='#8a6a34',tie='#16161a',comb='side',haircol='#3a241a');d.update(k)
    if 'skin' not in k:d['skin']='middleage_caucasian_male'
    return d
T=lambda **k:{a.replace('__','/').replace('_','-'):v for a,v in k.items()}
H=lambda *p:{a:b for a,b in p}
NO=lambda d,w=None:{('nose/nose-'+k):v for k,v in d.items()}
def face(seed,**kw):
    """small honest differences between faces"""
    r=random.Random(seed);D={}
    def two(a,b,s):
        v=r.uniform(-s,s);D[a if v>0 else b]=abs(v)
    for n in('nose-scale-vert','nose-scale-horiz','nose-volume','nose-point-width','nose-width1','nose-width3','nose-hump'):two('nose/'+n+'-incr','nose/'+n+'-decr',.75)
    two('nose/nose-point-up','nose/nose-point-down',.6);two('nose/nose-curve-convex','nose/nose-curve-concave',.5)
    for n in('chin-width','chin-height','chin-bones','chin-prominent'):two('chin/'+n+'-incr','chin/'+n+'-decr',.7)
    for n in('mouth-scale-horiz','mouth-lowerlip-volume','mouth-upperlip-volume'):two('mouth/'+n+'-incr','mouth/'+n+'-decr',.6)
    for n in('cheek-bones','cheek-volume','cheek-inner'):
        v=r.uniform(-.7,.7)
        for s in 'lr':D['cheek/%s-%s-%s'%(s,n,'incr' if v>0 else 'decr')]=abs(v)
    for n in('eye-scale','eye-height2','eye-bag'):
        v=r.uniform(-.55,.55)
        for s in 'lr':D['eyes/%s-%s-%s'%(s,n,'incr' if v>0 else 'decr')]=abs(v)
    v=r.uniform(-.5,.5)
    for s in 'lr':D['eyes/%s-eye-trans-%s'%(s,'in' if v>0 else 'out')]=abs(v)
    two('eyebrows/eyebrows-trans-up','eyebrows/eyebrows-trans-down',.6);two('eyebrows/eyebrows-angle-up','eyebrows/eyebrows-angle-down',.6)
    D['head/head-'+r.choice(['oval','round','rectangular','square','triangular','invertedtriangular','diamond'])]=r.uniform(.3,.8)
    two('forehead/forehead-scale-vert-incr','forehead/forehead-scale-vert-decr',.5);two('head/head-fat-incr','head/head-fat-decr',.45)
    D.update(kw.get('D',{}));return D
OLD='old_caucasian_male';MID='middleage_caucasian_male';YO='young_caucasian_male2';SL='jartur69_middleage'
IN='middleage_asian_male'
mixr=lambda a,c,f=0:{'asian':a,'caucasian':c,'african':f}
TN=(.84,.72,.6);NAT=dict(race=mixr(.62,.38))
CAST=dict(
cw=man(age=.72,coat='#22252e',vest='#7d6030',haircol='#7a3f20',comb='side',beard='chops',targets=face(1)),
ce=man(age=.85,skin=OLD,coat='#26304a',vest='#cfc3a4',tie='#6d1b34',haircol='#8d8a85',grey=.5,comb='back',targets=face(22)),
ns=man(age=.68,coat='#23382f',vest='#a8946c',haircol='#35211a',beard='full',comb='side',targets=face(3)),
nb=man(age=.88,skin=OLD,weight=.55,coat='#463729',vest='#30493a',tie='#20263a',haircol='#c3beb4',grey=.6,beard='stache',comb='back',targets=face(14)),
pe=man(age=.6,skin=YO,coat='#552630',vest='#c2b184',haircol='#a9512a',beard='curtain',comb='long',targets=face(5)),
nl=man(age=.9,skin=OLD,weight=.6,coat='#1f3b52',vest='#6f7f86',tie='#bdb6a2',haircol='#6a6b6d',grey=.45,beard='chops',comb='side',bald=1,targets=face(16)),
rr=man(tone=TN,age=.68,skin=IN,race=mixr(.5,.5),coat='#3a3128',vest='#cfc4ac',tie='#8a2230',haircol='#1b1311',beard='stache',comb='long',targets=face(7)),
es=man(age=.66,skin=SL,coat='#654d35',vest='#3b5546',tie='#3a2a1c',haircol='#84572c',beard='full',comb='long',targets=face(28)),
ca=man(age=.78,coat='#1e242f',vest='#8c2634',tie='#e6e0d2',haircol='#473c35',grey=.2,comb='side',targets=face(9)),
bc=man(age=.7,skin=SL,weight=.54,coat='#2c4a43',vest='#b99e5c',haircol='#57463a',beard='full',comb='back',blen=.042,targets=face(10)),
vo=man(age=.9,skin=OLD,coat='#26305a',vest='#c9b473',tie='#ece6d8',haircol='#d6d1c8',grey=.7,beard='chops',comb='side',targets=face(11)),
em=man(age=.8,weight=.6,coat='#474a52',vest='#552d27',haircol='#9a5d30',beard='stache',comb='side',bald=1,targets=face(12)),
tf=man(age=.7,skin=SL,coat='#725433',vest='#86805f',tie='#8a2f28',haircol='#74492a',beard='curtain',comb='side',targets=face(13)),
me=man(age=.66,skin=YO,coat='#4f2b42',vest='#c2aa72',tie='#20263a',haircol='#221814',beard='stache',comb='side',targets=face(34)),
sj=man(age=.8,coat='#30343c',vest='#30343c',tie='#9c7d2c',haircol='#3a322e',grey=.2,beard='stache',comb='side',glasses='toigo_round',targets=face(17)),
cs=man(age=.9,skin=OLD,coat='#1a1b1f',vest='#1a1b1f',tie='#ece8df',haircol='#d2cec6',grey=.7,comb='back',glasses='toigo_round',targets=face(18)),
nw=man(tone=TN,age=.66,skin=IN,race=mixr(.55,.45),coat='#46553a',vest=None,tie='#74371f',haircol='#1e1613',wear=['toigo_male_suit_3','shoes03'],suit='toigo_male_suit_3',comb='side',targets=face(19)),
ca1948=man(age=.78,coat='#3a4150',vest=None,tie='#7c1f3c',haircol='#777069',grey=.4,comb='back',wear=['toigo_male_suit_3','shoes03'],suit='toigo_male_suit_3',targets=face(20)),
)
CAST['is']=man(age=.84,skin=OLD,coat='#2a2b32',vest='#678173',haircol='#6a6763',grey=.5,beard='chops',comb='back',targets=face(21))
def woman(**k):
    d=dict(gender=0,age=.66,weight=.52,muscle=.4,height=.5,proportions=.6,brow='eyebrow012',lift=.75,warm=.5,lash='eyelashes02',skin='middleage_caucasian_female',hair=None,comb='bun',haircol='#4a3020',wear=['toigo_fisherman_sweater','toigo_wool_pants','shoes03'],sweater='toigo_fisherman_sweater');d.update(k);d['targets']={a:v for a,v in d['targets'].items() if 'angle-down' not in a and 'nose-volume-incr' not in a and 'nose-scale-horiz-incr' not in a and 'nose-hump-incr' not in a};return d
CAST['of']=woman(age=.74,sweatcol='#a85f35',haircol='#8a5430',targets=face(41))
CAST['hu']=woman(age=.62,skin='middleage_asian_female',race=mixr(1,0),sweatcol='#8f3440',haircol='#15100e',comb='bun',tone=(.86,.74,.64),targets=face(42))
CAST['in']=woman(gender=1,tone=TN,age=.68,skin=IN,race=mixr(1,0),brow='eyebrow009',lash='eyelashes01',hair=None,comb='side',sweatcol='#2f6d86',haircol='#15100e',glasses='spamrakuen_tbm',targets=face(43))
CAST['ca1993']=woman(age=.7,wear=['toigo_female_suit_2','shoes03'],suit='toigo_female_suit_2',sweater=None,coat='#2c3550',vest=None,shirt='#e8ecf2',tie='#a02a38',haircol='#6a4a34',comb='bun',targets=face(44))

for k,e in dict(cw='bluegreen',ce='grey',ns='brownlight',nb='blue',pe='green',nl='grey',rr='brown',es='bluegreen',ca='blue',bc='brownlight',vo='blue',em='green',tf='grey',me='brown',sj='brownlight',cs='grey',nw='brown',ca1948='blue',of='green',hu='brown',ca1993='blue').items():CAST[k]['eye']=e
CAST['in']['eye']='brown';CAST['is']['eye']='bluegreen'
