from garb import *
DK=(.62,.47,.38);BR=(.8,.66,.54)
SW,TR,SH,SK='toigo_fisherman_sweater','toigo_wool_pants','shoes03','toigo_long_full_skirt'
FM='middleage_caucasian_female'
def m_(**k):
    c=man(**k);c['suit']=None;return c
def under(o):return [v for k,v in o.items() if k in(SW,TR,SK,TN_)]
TN_='rehmanpolanski_viking_tunic';HO='#2a2626'
def apron(o,col='#eee9dc',mat='linen',lo=.5,hi=1.34):drape(o,under(o),lo,hi,-74,74,.01,F(mat,col),'apron',width=lambda v:1-.42*smooth(.52,.72,v)-.1*smooth(.7,1,v));drape(o,under(o),lo+(hi-lo)*.55,lo+(hi-lo)*.6,-180,180,.016,F(mat,col),'ties',60,4)
def tabard(o):drape(o,under(o),.62,1.45,-62,62,.012,F('wool','#8e1f24'),'front',width=lambda v:1-.1*v);drape(o,under(o),.62,1.46,118,242,.012,F('wool','#8e1f24'),'back',width=lambda v:1-.25*v);drape(o,under(o),.98,1.03,-180,180,.022,F('leather','#3a2416'),'belt',64,4,smooth=12)
def cape(o,c='#5a1630'):drape(o,under(o),.1,1.42,92,268,.02,F('wool',c),'cape',44,34,flare=.16,width=lambda v:1+.12*v);drape(o,under(o),.985,1.02,-180,180,.01,F('gold','#c9983a',.3,1),'belt',64,4,smooth=12)
def vest_(o,c='#5a3a22'):drape(o,under(o),.93,1.42,12,180,.012,F('leather',c),'vl',30,22);drape(o,under(o),.93,1.42,-180,-12,.012,F('leather',c),'vr',30,22)
def bodice(o,c):drape(o,under(o),.96,1.27,-180,180,.01,F('vest',c),'bodice',64,16);drape(o,under(o),.95,.99,-180,180,.015,F('leather','#2b1712'),'belt',64,4,smooth=12)
W_={SK:None}
FOLK=dict(
knight=dict(m_(age=.6,skin='young_caucasian_male2',haircol='#5a3a22',beard='curtain',comb='crop',muscle=.7,warm=.6,targets=face(61)),paint={TN_:('mail','#7d858d',.6),TR:('trousers','#2c2f38',.5),'rehmanpolanski_viking_boots':('leather','#3b2417',.5)},extra=lambda o:(tabard(o),helm(o))),
singer=dict(woman(age=.6,skin='young_african_female',race=mixr(0,0,1),haircol='#1d1411',comb='plaits',warm=.8,targets=face(62)),paint={SW:('linen','#efe6d6',1),SK:('wool','#8c1c40',.7),TR:('trousers',HO,.3),SH:('leather','#2a1414',.3)},extra=lambda o:bodice(o,'#7a1a3c')),
baker=dict(m_(age=.76,skin='middleage_asian_male',race=mixr(1,0),weight=.64,haircol='#2a211e',comb='side',beard='stache',warm=.7,targets=face(63)),paint={SW:('linen','#cfc4b0',1),TR:('trousers','#4a4038',.5),SH:('leather','#22170f',.3)},extra=lambda o:(apron(o),chef(o))),
gardener=dict(woman(age=.72,haircol='#8a6a4a',grey=.2,comb='plaits',warm=.9,targets=face(41)),paint={SW:('knit','#5c7d4a',1),TR:('trousers','#4d4a3a',.5),SH:('leather','#4a3524',.3)},extra=lambda o:(apron(o,'#7a5a38','leather',.62,1.28),straw(o))),
queen=dict(woman(age=.7,skin='middleage_african_female',race=mixr(0,0,1),haircol='#1b1310',comb='bun',warm=.7,targets=face(65)),paint={SW:('vest','#55287c',1),SK:('vest','#452068',.7),TR:('trousers',HO,.3),SH:('leather','#2a1414',.3)},extra=lambda o:(cape(o),crown(o))),
sailor=dict(m_(age=.82,skin='old_caucasian_male',haircol='#a9a49c',grey=.5,beard='full',comb='side',weight=.55,warm=.7,targets=face(66)),paint={SW:('knit','#22365a',1),TR:('trousers','#23262e',.5),SH:('leather','#15110f',.3)},extra=sailorcap),
explorer=dict(m_(age=.64,skin='jartur69_middleage',race=mixr(.3,.5,.2),tone=BR,haircol='#2a1b13',beard='stache',comb='side',warm=.7,targets=face(67)),paint={SW:('linen','#a08a5e',1),TR:('canvas','#6d5a3a',.5),SH:('leather','#3b2417',.3)},extra=lambda o:(vest_(o),straw(o,'#5a3c24','#2a1a10',1.75,-5))),
printer=dict(m_(age=.7,skin='middleage_caucasian_male',haircol='#4a3222',beard='stache',comb='side',weight=.58,warm=.7,targets=face(71)),paint={SW:('linen','#c8ccd2',1),TR:('trousers','#3a3f4a',.5),SH:('leather','#22170f',.3)},extra=lambda o:apron(o,'#2f4a6b','canvas')),
editor=dict(woman(age=.72,skin='middleage_african_female',race=mixr(0,0,1),haircol='#1b1310',grey=.15,comb='bun',warm=.7,targets=face(72)),paint={SW:('knit','#a83a2e',1),TR:('trousers','#2b2f3a',.5),SH:('leather','#1a1210',.3)},extra=None),
hikera=dict(woman(age=.6,skin='young_asian_female',race=mixr(1,0),haircol='#1b1512',comb='plaits',warm=.7,targets=face(73)),paint={SW:('nylon','#d9861f',1),TR:('canvas','#4a5240',.5),SH:('leather','#4a3524',.3)},extra=None),
hikerb=dict(m_(age=.66,skin='jartur69_middleage',race=mixr(.3,.5,.2),tone=BR,haircol='#2a1b13',beard='full',comb='crop',warm=.7,targets=face(74)),paint={SW:('nylon','#2b6ca3',1),TR:('canvas','#5a5346',.5),SH:('leather','#3b2417',.3)},extra=None))
CASTS=FOLK
