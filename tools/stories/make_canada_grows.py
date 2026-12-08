"""Rebuilds site/interactives/canada-grows/index.html so the map shows the borders and names that really existed in each year.
Modern province shapes (in the file's own MAP) are cut with lon/lat lines into "atoms"; each step lists which atoms belong to which
historical area. Borders are approximate and the page says so. Run: python3 tools/stories/make_canada_grows.py"""
import json, math, re, pathlib
from shapely.geometry import Polygon, MultiPolygon, Point
from shapely.ops import unary_union
from shapely import affinity

F = pathlib.Path(__file__).resolve().parents[2] / 'site/interactives/canada-grows/index.html'
src = F.read_text()
m = src.index('var MAP='); e = src.index(';</script>', m)
MAP = json.loads(src[m + 8:e])

R = math.pi / 180; p1, p2 = 49, 77
n = math.log(math.cos(p1*R)/math.cos(p2*R))/math.log(math.tan(math.pi/4+p2*R/2)/math.tan(math.pi/4+p1*R/2))
Fc = math.cos(p1*R)*math.tan(math.pi/4+p1*R/2)**n/n
rho = lambda la: Fc/math.tan(math.pi/4+la*R/2)**n
def px(lon, lat):
    r = rho(lat); r0 = rho(62); X = r*math.sin(n*R*(lon+96)); Y = r0-r*math.cos(n*R*(lon+96))
    return (1194.5*X+426.35, 451.38-1194.5*Y)
def box(lo0, lo1, la0, la1, step=1.0):
    pts = []
    def edge(a, b):
        k = max(2, int(max(abs(b[0]-a[0]), abs(b[1]-a[1]))/step))
        for i in range(k): pts.append((a[0]+(b[0]-a[0])*i/k, a[1]+(b[1]-a[1])*i/k))
    c = [(lo0, la0), (lo1, la0), (lo1, la1), (lo0, la1)]
    for i in range(4): edge(c[i], c[(i+1) % 4])
    return Polygon([px(*q) for q in pts]).buffer(0)

def parse(d):
    polys = []
    for sub in re.findall(r'M[^M]*', d):
        pts = [tuple(map(float, q.split(','))) for q in re.findall(r'-?\d+\.?\d*,-?\d+\.?\d*', sub)]
        if len(pts) >= 3:
            p = Polygon(pts).buffer(0)
            if not p.is_empty: polys.append(p)
    return polys
PROV = {k: parse(v) for k, v in MAP['provinces'].items()}
U = {k: unary_union(v) for k, v in PROV.items()}

def comp(k, lonlat_pts):
    """the polygons of province k that contain any of the given lon/lat points (the mainland), and the rest (islands)"""
    pts = [Point(*px(*q)) for q in lonlat_pts]
    a = [p for p in PROV[k] if any(p.buffer(1).contains(pt) for pt in pts)]
    b = [p for p in PROV[k] if p not in a]
    return unary_union(a), unary_union(b)
NT_main, NT_isl = comp('NT', [(-114.4, 62.45)])
NU_main, NU_isl = comp('NU', [(-96.0, 64.3)])
NL_isl, LAB = comp('NL', [(-56.0, 48.5)])
A = {}
cut = lambda g, b: g.intersection(b)
A['ONA'] = cut(U['ON'], box(-89.3, -60, 40, 51.5)); A['ONB'] = cut(U['ON'], box(-100, -89.3, 40, 51.5)); A['ONC'] = cut(U['ON'], box(-100, -60, 51.5, 70))
A['QCA'] = cut(U['QC'], box(-80, -55, 40, 51.3)); A['QCB'] = cut(U['QC'], box(-80, -55, 51.3, 52.3)); A['QCC'] = cut(U['QC'], box(-80, -55, 52.3, 66))
A['MBA'] = cut(U['MB'], box(-99.2, -96.0, 48, 50.5)); A['MBB'] = cut(U['MB'], box(-105, -90, 48, 52.8)).difference(A['MBA']); A['MBC'] = U['MB'].difference(unary_union([A['MBA'], A['MBB']]))
dist = {'ASS': box(-111, -100, 48, 52), 'SKD': box(-111, -100, 52, 55), 'ALB': box(-125, -111, 48, 55), 'ATH': box(-125, -95, 55, 61)}
for pk in ('AB', 'SK'):
    for dk, b in dist.items():
        g = cut(U[pk], b)
        if not g.is_empty and g.area > 4: A[pk+'_'+dk] = g
A.update({'YT': U['YT'], 'NTm': NT_main, 'NTi': NT_isl, 'NUm': NU_main, 'NUi': NU_isl, 'BC': U['BC'], 'NS': U['NS'], 'NB': U['NB'], 'PE': U['PE'], 'NLi': NL_isl, 'LAB': LAB})
for k in list(A):
    if A[k].is_empty: print('empty', k)
AB = [k for k in A if k.startswith('AB_')]; SK = [k for k in A if k.startswith('SK_')]
PRAIRIE = AB + SK
OUT, PROVS, TERR, DIS = 'out', 'prov', 'terr', 'dis'
HBC_NAME = 'Rupert’s Land and North-Western Territory (Hudson’s Bay Company)'
HBC = PRAIRIE + ['ONB', 'ONC', 'QCB', 'QCC', 'MBA', 'MBB', 'MBC', 'YT', 'NTm', 'NUm']
ARCTIC = ['NTi', 'NUi']
C = dict(ON='#1464ed', QC='#3b82f6', NS='#0f766e', NB='#14b8a6', MB='#b45309', BC='#15803d', PE='#be123c', YT='#db2777', AB='#c2410c', SK='#ca8a04', NL='#0e7490', NU='#4f46e5', NT='#9333ea', CAN='#2563eb')
def E(name, status, atoms, col=None): return dict(name=name, status=status, atoms=atoms, col=col)
def eN(): return [E('Nova Scotia', OUT, ['NS']), E('New Brunswick', OUT, ['NB']), E('Prince Edward Island', OUT, ['PE'])]
base_out = lambda: [E('Colony of British Columbia', OUT, ['BC']), E('Colony of Newfoundland', OUT, ['NLi']), E('Labrador (coast: Newfoundland, inland: disputed)', DIS, ['LAB']),
                    E('British Arctic islands', OUT, ARCTIC)]
def s(ents): return ents
steps = []
def add(y, t, b, ents): steps.append(dict(y=y, t=t, b=b, ents=ents))
ONw, QCw = ['ONA'], ['QCA']
hbc = lambda atoms=HBC: E(HBC_NAME, OUT, atoms)
add('1866', 'Before Canada: a map of colonies', 'There was no Canada yet. Britain ruled a patchwork of colonies: the Province of Canada (today’s southern Ontario and Quebec), Nova Scotia, New Brunswick, Prince Edward Island, Newfoundland and British Columbia. Most of the rest belonged on paper to a fur-trading company, the Hudson’s Bay Company. First Nations, Métis and Inuit peoples lived across all of it.',
    [E('Province of Canada', PROVS, ONw + QCw, C['CAN'])] + eN() + base_out() + [hbc()])
add('1867', 'Canada is born', 'On July 1, 1867, four colonies joined to make one country: Ontario, Quebec, Nova Scotia and New Brunswick. The Province of Canada split in two and got new names: Ontario (Canada West) and Quebec (Canada East). Everything else was still outside Canada.',
    [E('Ontario', PROVS, ONw, C['ON']), E('Quebec', PROVS, QCw, C['QC']), E('Nova Scotia', PROVS, ['NS'], C['NS']), E('New Brunswick', PROVS, ['NB'], C['NB']),
     E('Prince Edward Island', OUT, ['PE'])] + base_out() + [hbc()])
nwt = lambda atoms: E('North-West Territories', TERR, atoms, C['NT'])
add('1870', 'The giant: the North-West Territories', 'Canada bought the lands of the Hudson’s Bay Company for £300,000 and named them the North-West Territories. The same year, tiny Manitoba (the “postage stamp province”) was carved out after the Red River Métis, led by Louis Riel, demanded a say. The people living there were not asked about the sale.',
    [E('Ontario', PROVS, ONw, C['ON']), E('Quebec', PROVS, QCw, C['QC']), E('Nova Scotia', PROVS, ['NS'], C['NS']), E('New Brunswick', PROVS, ['NB'], C['NB']), E('Prince Edward Island', OUT, ['PE']),
     E('Manitoba', PROVS, ['MBA'], C['MB']), nwt([a for a in HBC if a != 'MBA'])] + base_out())
def now(upto):  # the standard list
    pass
common = lambda **k: None
def build(bc=False, pe=False, arctic=False, mb='A', ont=['ONA'], dist_names=False, yt=False, prairies=False, qc=['QCA'], mb_more=False, lab=DIS, nl=False, nu=False, big=False, nlname=None):
    ents = [E('Ontario', PROVS, ont, C['ON']), E('Quebec', PROVS, qc, C['QC']), E('Nova Scotia', PROVS, ['NS'], C['NS']), E('New Brunswick', PROVS, ['NB'], C['NB'])]
    ents.append(E('Prince Edward Island', PROVS if pe else OUT, ['PE'], C['PE'] if pe else None))
    mbatoms = {'A': ['MBA'], 'AB': ['MBA', 'MBB'], 'ALL': ['MBA', 'MBB', 'MBC']}[mb]
    ents.append(E('Manitoba', PROVS, mbatoms, C['MB']))
    ents.append(E('British Columbia', PROVS, ['BC'], C['BC']) if bc else E('Colony of British Columbia', OUT, ['BC']))
    if nl: ents.append(E(nlname or 'Newfoundland', PROVS, ['NLi', 'LAB'], C['NL']))
    else:
        ents.append(E('Colony of Newfoundland', OUT, ['NLi'])); ents.append(E('Labrador (coast: Newfoundland, inland: disputed)', DIS, ['LAB']) if lab == DIS else E('Labrador (part of the Colony of Newfoundland since 1927)', OUT, ['LAB']))
    used = set(a for e_ in ents for a in e_['atoms'])
    if not arctic: ents.append(E('British Arctic islands', OUT, ARCTIC)); used |= set(ARCTIC)
    if prairies:
        ents.append(E('Alberta', PROVS, AB, C['AB'])); ents.append(E('Saskatchewan', PROVS, SK, C['SK'])); used |= set(PRAIRIE)
    elif dist_names:
        for dk, nm, col in (('ASS', 'District of Assiniboia', '#a855f7'), ('SKD', 'District of Saskatchewan', '#c084fc'), ('ALB', 'District of Alberta', '#7e22ce'), ('ATH', 'District of Athabasca', '#d8b4fe')):
            at = [a for a in PRAIRIE if a.endswith('_' + dk)]; ents.append(E(nm, TERR, at, col)); used |= set(at)
    if yt: ents.append(E('Yukon Territory', TERR, ['YT'], C['YT'])); used.add('YT')
    rest = [a for a in A if a not in used]
    if nu:
        ents.append(E('Northwest Territories', TERR, [a for a in rest if a.startswith('NT')], C['NT'])); ents.append(E('Nunavut', TERR, [a for a in rest if a.startswith('NU')], C['NU']))
    elif rest: ents.append(nwt(rest))
    return ents
steps[2]['ents'] = steps[2]['ents']  # 1870 written by hand above
add('1871', 'British Columbia says yes, for a railway', 'BC had thought about joining the United States. It joined Canada on one big condition: a railway to the Pacific within ten years. The railway took fourteen.', build(bc=True))
add('1873', 'Prince Edward Island joins', 'Charlottetown hosted the 1864 meeting where Confederation began, but PEI said no at first. Money problems from building its own railway changed its mind in 1873.', build(bc=True, pe=True))
add('1880', 'The Arctic islands come home', 'Britain handed Canada all of its Arctic islands. That is why Canada’s northern edge reaches the top of the world. The North-West Territories now stretched to the Arctic Ocean.', build(bc=True, pe=True, arctic=True))
add('1881', 'Manitoba grows', 'The “postage stamp province” was too small. Manitoba’s borders were pushed west and north in 1881. It would grow again in 1912.', build(bc=True, pe=True, arctic=True, mb='AB'))
add('1882', 'The territories get new names', 'The huge North-West Territories were divided into districts so Ottawa could govern them: Assiniboia, Saskatchewan, Alberta and Athabasca. The district boundaries on this map are approximate.', build(bc=True, pe=True, arctic=True, mb='AB', dist_names=True))
add('1889', 'Ontario stretches west', 'After years of arguing with Manitoba and Ottawa, Ontario’s western border was settled out to Lake of the Woods.', build(bc=True, pe=True, arctic=True, mb='AB', dist_names=True, ont=['ONA', 'ONB']))
add('1898', 'Gold makes a territory', 'The Klondike Gold Rush in 1896 brought about 30,000 people north in two years. Canada split the Yukon off from the North-West Territories to keep order, and to make it clear to the United States whose land it was. Quebec’s border also moved north.',
    build(bc=True, pe=True, arctic=True, mb='AB', dist_names=True, ont=['ONA', 'ONB'], yt=True, qc=['QCA', 'QCB']))
add('1905', 'Alberta and Saskatchewan', 'Thousands of newcomers had settled the prairies. Two new provinces were cut out of the districts in the same year. Edmonton and Regina became their capitals. The names Assiniboia and Athabasca disappeared from the map.',
    build(bc=True, pe=True, arctic=True, mb='AB', prairies=True, ont=['ONA', 'ONB'], yt=True, qc=['QCA', 'QCB']))
add('1912', 'Three provinces grow north', 'Manitoba, Ontario and Quebec all stretched north to the shore of Hudson Bay by taking big pieces of the North-West Territories. Quebec gained the huge Ungava region.',
    build(bc=True, pe=True, arctic=True, mb='ALL', prairies=True, ont=['ONA', 'ONB', 'ONC'], yt=True, qc=['QCA', 'QCB', 'QCC']))
add('1927', 'Who owns Labrador?', 'Newfoundland and Canada argued over the Labrador border for years. In 1927 Britain’s highest court drew the line. Labrador went to the Colony of Newfoundland. Quebec did not agree for a long time.',
    build(bc=True, pe=True, arctic=True, mb='ALL', prairies=True, ont=['ONA', 'ONB', 'ONC'], yt=True, qc=['QCA', 'QCB', 'QCC'], lab=OUT))
add('1949', 'Newfoundland joins', 'Newfoundland had been its own country. Two votes in 1948 were needed. In the second vote, 52% said yes to joining Canada. A tiny margin decided it. Labrador came with it.',
    build(bc=True, pe=True, arctic=True, mb='ALL', prairies=True, ont=['ONA', 'ONB', 'ONC'], yt=True, qc=['QCA', 'QCB', 'QCC'], nl=True))
add('1999', 'Nunavut: the Inuit homeland', 'After years of talks, the Inuit won their own territory. Nunavut means “our land” in Inuktitut. The old North-West Territories shrank to the western part and became the Northwest Territories.',
    build(bc=True, pe=True, arctic=True, mb='ALL', prairies=True, ont=['ONA', 'ONB', 'ONC'], yt=True, qc=['QCA', 'QCB', 'QCC'], nl=True, nu=True))
add('2001', 'A new name for Newfoundland', 'Newfoundland changed its official name to Newfoundland and Labrador in 2001, so the name matched the whole province.',
    build(bc=True, pe=True, arctic=True, mb='ALL', prairies=True, ont=['ONA', 'ONB', 'ONC'], yt=True, qc=['QCA', 'QCB', 'QCC'], nl=True, nu=True, nlname='Newfoundland and Labrador'))
# tidy: Yukon in the final steps is simply "Yukon"
for st in steps[-2:]:
    for e_ in st['ents']:
        if e_['name'] == 'Yukon Territory': e_['name'] = 'Yukon'
# sanity: every step covers all atoms exactly once
for st in steps:
    seen = [a for e_ in st['ents'] for a in e_['atoms']]
    if sorted(seen) != sorted(A): print('COVERAGE PROBLEM', st['y'], set(A) ^ set(seen), [a for a in set(seen) if seen.count(a) > 1])

def path(g):
    g = g.simplify(0.45)
    polys = list(g.geoms) if isinstance(g, MultiPolygon) or hasattr(g, 'geoms') else [g]
    d = ''
    for p in polys:
        if p.geom_type != 'Polygon' or p.area < 6: continue
        c = [(round(x), round(y)) for x, y in p.exterior.coords]
        out = [c[0]]
        for q in c[1:]:
            if q != out[-1]: out.append(q)
        if len(out) >= 3: d += 'M' + 'L'.join('%d,%d' % q for q in out) + 'Z'
    return d
cache = {}; ents_js = []; idx = {}
def eid(e_):
    key = (e_['name'], e_['status'], tuple(sorted(e_['atoms'])))
    if key not in idx:
        g = unary_union([A[a] for a in e_['atoms']])
        big = max(g.geoms, key=lambda q: q.area) if hasattr(g, 'geoms') else g
        rp = big.representative_point() if not big.is_empty else Point(0, 0)
        ents_js.append(dict(n=e_['name'], s=e_['status'], c=e_['col'], d=path(g), x=round(rp.x), y=round(rp.y), a=round(g.area)))
        idx[key] = len(ents_js) - 1
    return idx[key]
JS_STEPS = [dict(y=st['y'], t=st['t'], b=st['b'], e=[eid(e_) for e_ in st['ents']]) for st in steps]
data = json.dumps(dict(ents=ents_js, steps=JS_STEPS), ensure_ascii=False, separators=(',', ':'))
print('entities', len(ents_js), 'data kB', len(data)//1024)

JS = r'''(function(){var $=G5.$;
var H=__DATA__;
var NS=G5.NS,map=$('map');
var lakeG=null;
var land=G5.el('g',{id:'land'},map);
H.ents.forEach(function(e,k){e.el=G5.el('path',{d:e.d,'fill-rule':'evenodd'},land);e.el.setAttribute('class','ent');e.el.style.display='none'});
G5.el('path',{class:'lake',d:MAP.lakes,'fill-rule':'evenodd'},map);
var labG=G5.el('g',{class:'labs'},map);
var i=0,timer=null,quiz=false,prev=-1;
function fillOf(e){return e.s==='out'?'':e.s==='dis'?'url(#dis)':e.c}
var defs=G5.el('defs',{},map);defs.innerHTML='<pattern id="dis" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="var(--off)"/><path d="M0 0V7" stroke="var(--edge)" stroke-width="2"/></pattern>';
map.insertBefore(defs,map.firstChild);
function render(anim,hi){var st=H.steps[i],ps=prev>=0?H.steps[prev].e:[];
 H.ents.forEach(function(e,k){var on=st.e.indexOf(k)>-1;e.el.style.display=on?'':'none';if(on){e.el.setAttribute('class','ent '+e.s+((anim&&ps.indexOf(k)<0&&i>0)?' new':''));e.el.style.fill=hi?(e.n===hi?'#f59e0b':'#9aa8bd'):fillOf(e)}});
 var h='';st.e.forEach(function(k){var e=H.ents[k];if(e.a<260)return;var fs=Math.max(8.5,Math.min(17,Math.sqrt(e.a)/5.2));var nm=e.n.replace(/ \(.*/,''),words=nm.length>16?(nm.split(' of ').length>1?[nm.split(' of ')[0]+' of',nm.split(' of ').slice(1).join(' of ')]:nm.split(' ')):[nm];
  if(hi)return;h+='<text x="'+e.x+'" y="'+(e.y-(words.length-1)*fs*.55)+'" text-anchor="middle" font-size="'+fs+'" class="lab '+e.s+'">'+words.map(function(w,j){return '<tspan x="'+e.x+'" dy="'+(j?fs*1.1:0)+'">'+w.replace(/&/g,'&amp;')+'</tspan>'}).join('')+'</text>'});
 labG.innerHTML=h;
 $('yr').textContent=st.y;
 if(!quiz){var news=[];st.e.forEach(function(k){if(ps.indexOf(k)<0&&prev>=0)news.push(H.ents[k])});
  $('info').innerHTML='<h2>'+st.t+'</h2><p>'+st.b+'</p>'+(news.length?'<div class="chips">'+news.map(function(e){return '<span class="chip" style="background:'+(e.c||'#64748b')+'">'+e.n+'</span>'}).join('')+'</div>':'')+
  '<div class="legend"><span><i class="sw" style="background:#2563eb"></i>Province</span><span><i class="sw" style="background:#9333ea"></i>Territory</span><span><i class="sw" style="background:var(--off);border:1.5px dashed var(--edge)"></i>Not part of Canada yet</span><span><i class="sw hatch"></i>Disputed</span></div>'+(i===0?'<p class="note" style="margin-top:6px">Names and borders are the ones people used in that year. Borders are approximate. Every place on this map was already home to First Nations, Métis and Inuit peoples.</p>':'')}
 $('sl').value=i;prev=i}
$('sl').max=H.steps.length-1;
$('sl').addEventListener('input',function(){stop();quiz=false;$('quizb').setAttribute('aria-pressed','false');i=+this.value;render(true)});
function stop(){if(timer){clearInterval(timer);timer=null;$('play').textContent='▶ Play'}}
$('play').onclick=function(){if(timer){stop();return}quiz=false;$('quizb').setAttribute('aria-pressed','false');if(i>=H.steps.length-1)i=0;$('play').textContent='❚❚ Pause';render(true);timer=setInterval(function(){if(i>=H.steps.length-1){stop();return}i++;render(true)},3000)};
var JOIN={};H.steps.forEach(function(s,a){if(a===0)return;s.e.forEach(function(k){var e=H.ents[k];if(e.s==='prov'||e.s==='terr'){var nm=e.n.replace(/^Yukon Territory$/,'Yukon');if(['Province of Canada','North-West Territories','Northwest Territories'].indexOf(nm)>-1||/^District/.test(nm))return;if(!(nm in JOIN))JOIN[nm]=a}})});
var FINAL={};H.steps[H.steps.length-1].e.forEach(function(k){FINAL[H.ents[k].n]=1});
function ask(){var ks=Object.keys(JOIN).filter(function(n){return FINAL[n]&&n!=='Northwest Territories'});var qn=ks[Math.floor(Math.random()*ks.length)];
 i=H.steps.length-1;prev=-1;render(false,qn);
 var years=H.steps.map(function(s){return s.y}),ca=JOIN[qn],pool=years.filter(function(y,j){return j!==ca&&j>0&&y<'2000'}).sort(function(){return Math.random()-.5}).slice(0,2);pool.push(years[ca]);pool.sort(function(){return Math.random()-.5});
 var h='<h2>When did '+qn+' join Canada? (the glowing one)</h2><div class="row q">';pool.forEach(function(y){h+='<button class="btn" data-y="'+y+'">'+y+'</button>'});h+='</div><p id="fb" class="note" role="status"></p>';$('info').innerHTML=h;
 $('info').querySelectorAll('button').forEach(function(b){b.onclick=function(){var ok=b.dataset.y===years[ca];b.classList.add(ok?'ok':'bad');$('fb').textContent=ok?'Yes! '+H.steps[ca].t+'.':'Not quite. '+qn+' joined in '+years[ca]+'. '+H.steps[ca].t+'.';if(ok)setTimeout(ask,1800)}})}
$('quizb').onclick=function(){stop();quiz=!quiz;this.setAttribute('aria-pressed',quiz);if(quiz)ask();else{prev=-1;render(false)}};
var qs=location.search.match(/step=(\d+)/);if(qs)i=Math.min(H.steps.length-1,+qs[1]);render(false);
})();
</script></body></html>
'''
head = src[:src.index('(function(){var $=G5.$')]
head = head.replace('max="8"', 'max="14"').replace('Drag the year. Watch provinces and territories join.', 'Drag the year. Watch borders and names change.')
css = '''.ent{stroke:var(--edge);stroke-width:1.2;stroke-linejoin:round;transition:fill .5s}.ent.out{fill:var(--off);stroke-dasharray:4 3}.ent.terr{stroke-width:1.4}.ent.new{animation:pop .9s ease}
.lab{font-family:"DM Sans",sans-serif;font-weight:800;fill:#fff;paint-order:stroke;stroke:rgba(16,35,69,.55);stroke-width:2.6px;pointer-events:none;letter-spacing:.01em}.lab.out,.lab.dis{fill:var(--ink);stroke:var(--sea)}
.legend{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12px;color:var(--muted);margin-top:6px}.sw{display:inline-block;width:14px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}.sw.hatch{background:repeating-linear-gradient(45deg,var(--off) 0 3px,var(--edge) 3px 5px)}
'''
head = head.replace('</style>', css + '</style>', 1) if '.ent{' not in head else head
F.write_text(head + JS.replace('__DATA__', data))
