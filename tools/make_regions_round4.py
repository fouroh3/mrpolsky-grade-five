"""Regions round 4: code-drawn lesson card scenes + locator-map visuals. Run: python3 tools/make_regions_round4.py"""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
U = root/'content/units/regions-of-canada.json'
M = json.load(open(root/'content/canada-regions-map.json'))
COL = {'cordillera':'#c2410c','plains':'#ca8a04','shield':'#be123c','greatlakes':'#15803d','atlantic':'#6d28d9','arctic':'#0369a1'}
SLUG = {'cordillera':'cordillera','interior-plains':'plains','canadian-shield':'shield','great-lakes':'greatlakes','atlantic':'atlantic','arctic':'arctic'}

def mtn(pts, fill): return f'<path d="M{pts}Z" fill="{fill}"/>'
def scene(k):
    W,H=760,340
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
    sky={'cordillera':('#7cc0e8','#e6f3fa'),'plains':('#4a9be0','#fde9b8'),'shield':('#8fb8d8','#f3e3d0'),
         'greatlakes':('#5aa9e6','#eaf4fb'),'atlantic':('#8ab4cc','#f6e4d0'),'arctic':('#0b2447','#5fb0c9')}[k]
    s+=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#g)"/>'
    if k=='cordillera':
        s+='<circle cx="620" cy="70" r="30" fill="#fff6c8" opacity=".9"/>'
        s+=mtn('0,230 90,110 150,170 250,60 340,180 430,90 520,200 610,120 760,210 760,340 0,340','#7a93ab')
        s+=mtn('220,60 250,60 270,95 250,88 232,100','#fff')+mtn('410,100 430,90 450,118 432,112','#fff')
        s+=mtn('0,270 120,200 230,260 360,190 480,265 620,210 760,270 760,340 0,340','#3b6e4a')
        for x in (40,90,150,300,380,560,650,710): s+=f'<path d="M{x},300 l12,-38 l12,38z M{x+2},284 l10,-30 l10,30z" fill="#1f4d32"/>'
        s+='<path d="M0,318 Q190,300 380,320 T760,312 V340 H0Z" fill="#2c7fb8" opacity=".85"/>'
    elif k=='plains':
        s+='<circle cx="130" cy="80" r="34" fill="#fff3b0"/>'
        for i,c in enumerate(('#e6c15a','#d9a93a','#c99a2e')):
            y=200+i*38; s+=f'<path d="M0,{y} Q190,{y-24}380,{y} T760,{y} V340 H0Z" fill="{c}"/>'
        s+='<rect x="560" y="120" width="34" height="96" fill="#f5f1e6"/><path d="M556,120 l21,-26 l21,26z" fill="#b91c1c"/><rect x="598" y="150" width="46" height="66" fill="#e7e0cf"/>'
        s+='<path d="M200,215 l30,-40 l20,0 l-10,40z" fill="#374151"/><circle cx="215" cy="212" r="3" fill="#111"/>'
        for x in range(30,520,34): s+=f'<path d="M{x},300 v-26 M{x+8},302 v-22" stroke="#a16207" stroke-width="3"/>'
    elif k=='shield':
        s+=mtn('0,250 120,205 260,240 380,200 520,238 640,208 760,240 760,340 0,340','#9a8a86')
        s+='<path d="M0,280 Q120,250 240,282 T480,276 T760,284 V340 H0Z" fill="#2b6f94"/>'
        s+=mtn('0,260 60,300 40,340 0,340','#6b5b57')
        for x in range(30,740,26): s+=f'<path d="M{x},268 l9,-34 l9,34z" fill="#1d4d3a"/>'
        s+='<path d="M0,305 Q190,292 380,308 T760,300 V340 H0Z" fill="#1e6a8f"/><rect x="560" y="212" width="16" height="30" fill="#334155"/><path d="M552,212 l16,-16 l16,16z" fill="#475569"/>'
    elif k=='greatlakes':
        s+='<path d="M0,210 H760 V340 H0Z" fill="#2d7fb8"/><path d="M0,225 Q190,215 380,228 T760,222" stroke="#fff" stroke-opacity=".5" fill="none" stroke-width="3"/>'
        s+='<path d="M0,290 Q190,270 380,292 T760,280 V340 H0Z" fill="#6bb04a"/><path d="M0,315 Q190,300 380,318 T760,306 V340 H0Z" fill="#4d9a36"/>'
        s+='<path d="M120,250 h150 l18,-26 h-186z" fill="#b91c1c"/><rect x="150" y="214" width="70" height="30" fill="#f1f5f9"/><rect x="236" y="196" width="14" height="30" fill="#334155"/>'
        for x,h in ((520,70),(548,110),(574,84),(600,130),(630,92),(660,100)): s+=f'<rect x="{x}" y="{280-h}" width="22" height="{h}" fill="#475569"/><rect x="{x+4}" y="{290-h}" width="4" height="5" fill="#fde68a"/>'
    elif k=='atlantic':
        s+='<path d="M0,170 L110,100 L220,150 L330,90 L430,160 L430,340 L0,340Z" fill="#7b8f6b"/><path d="M430,215 H760 V340 H430Z" fill="#2a7aa6"/>'
        s+='<path d="M0,250 Q140,230 280,255 T430,240 V340 H0Z" fill="#8c6e54"/><path d="M430,240 q40,-14 80,0 t80,0 t80,0 t90,0" stroke="#fff" stroke-opacity=".6" fill="none" stroke-width="3"/>'
        s+='<rect x="330" y="140" width="24" height="90" fill="#f8fafc"/><rect x="330" y="170" width="24" height="16" fill="#dc2626"/><rect x="330" y="205" width="24" height="16" fill="#dc2626"/><path d="M326,140 h32 l-16,-20z" fill="#334155"/>'
        s+='<path d="M540,238 h110 l-14,24 h-82z" fill="#1d4ed8"/><rect x="582" y="206" width="26" height="32" fill="#f1f5f9"/><path d="M640,238 L690,206" stroke="#334155" stroke-width="3"/>'
    elif k=='arctic':
        for x,y in ((80,60),(300,40),(480,90),(640,50),(160,110),(700,120)): s+=f'<circle cx="{x}" cy="{y}" r="2" fill="#fff"/>'
        s+='<path d="M0,100 Q190,60 380,110 T760,90 V130 Q570,150 380,125 T0,135Z" fill="#34d399" opacity=".45"/><path d="M0,120 Q190,85 380,130 T760,110 V150 Q570,170 380,148 T0,155Z" fill="#a78bfa" opacity=".3"/>'
        s+='<path d="M0,250 Q190,225 380,252 T760,238 V340 H0Z" fill="#e8f1f8"/><path d="M0,290 Q190,270 380,292 T760,282 V340 H0Z" fill="#cfe0ee"/>'
        s+='<path d="M560,250 v-44 M545,226 h30 M550,206 h20 M547,250 v-18 M573,250 v-18" stroke="#6b7280" stroke-width="9" stroke-linecap="round"/>'
        s+='<path d="M120,270 q20,-30 50,-18 q18,-14 36,0 l8,22 h-14 l-6,-12 h-24 l-6,12 h-14z" fill="#8b6b4a"/>'
    return s+'</svg>'

def locator(k):
    paths=''.join(f'<path d="{d}" fill="{COL[r] if r==k else "#c9d3e0"}" fill-opacity="{1 if r==k else .55}" stroke="#fff" stroke-width="1.5"/>' for r,d in M['regions'].items())
    return (f'<figure style="margin:0"><svg viewBox="0 0 {M["width"]} {M["height"]}" role="img" aria-label="Map of Canada with the {k} region highlighted" style="width:100%;max-width:340px;height:auto;display:block">{paths}</svg></figure>')

u=json.load(open(U))
for l in u['lessons']:
    k=SLUG[l['slug']]
    out=root/f'site/assets/units/regions-of-canada/cards/{l["slug"]}.svg'
    out.write_text(scene(k))
    l['card']=f'assets/units/regions-of-canada/cards/{l["slug"]}.svg'
    first=l['learn'][0]
    first['visual']=locator(k)
json.dump(u,open(U,'w'),ensure_ascii=False,indent=2)
