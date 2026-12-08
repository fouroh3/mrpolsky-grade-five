"""Round 8: give the Regions interactives (region-place, region-lab) a look that comes from each region's topic.
Injects one scoped <style> and <script> (between markers) into both files. Idempotent: re-run to refresh.
Themes (keyed by ?r=): cordillera=park trail sign, plains=prairie almanac, shield=survey field notebook,
greatlakes=harbour master's chart, atlantic=ship's log, arctic=Arctic station log under aurora."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'site/interactives'
CSS = r'''
/*THEME*/
.stage{position:relative}
.atmos{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:2}
.atmos *{pointer-events:none}
.atmos svg{height:auto}
.atmos .cl{position:absolute;border-radius:50%;filter:blur(14px);background:rgba(255,255,255,.55);animation:drift 70s linear infinite}
@keyframes drift{from{transform:translateX(-30vw)}to{transform:translateX(130vw)}}
@keyframes sway{0%,100%{transform:rotate(-1.2deg)}50%{transform:rotate(1.6deg)}}
@keyframes twinkle{0%,100%{opacity:.15}50%{opacity:.95}}
@keyframes shimmer{0%,100%{transform:translateX(-4%) skewX(-6deg);opacity:.35}50%{transform:translateX(5%) skewX(5deg);opacity:.6}}
@keyframes fogmove{from{transform:translateX(-12%)}to{transform:translateX(12%)}}
@keyframes gull{from{transform:translateX(-12vw)}to{transform:translateX(112vw)}}
.badge{position:absolute;left:10px;top:10px;z-index:3;display:flex;align-items:center;gap:7px;padding:5px 11px 5px 7px;border-radius:999px;font:800 11px/1 Manrope,system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;pointer-events:none;max-width:70%}
.badge svg{width:18px;height:18px;flex:none}
.card::before{display:block;grid-column:1/-1;font:800 10.5px/1 Manrope,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;opacity:.8;margin-bottom:2px}
html.dark .card::before{color:#f3d9a0!important;opacity:.95}
html.dark body[data-theme=arctic] .card::before{color:#8fe3f2!important}
@media (max-width:520px){.badge{font-size:9.5px;padding:4px 8px 4px 5px}.badge svg{width:15px;height:15px}}
@media (prefers-reduced-motion:reduce){.atmos *,.atmos{animation:none!important}}

/* ---- Cordillera: a park trail sign ---- */
body[data-theme=cordillera]{--panel:#f5ecd6;--ink:#2a1e10;--muted:#6a5a43;--line:#b99a69;--chip:#e8d7b1;background:#173126}
html.dark body[data-theme=cordillera]{--panel:#2a2216;--ink:#f3e7cc;--muted:#c9b895;--line:#6b5535;--chip:#3a2f1e;background:#0d1a13}
body[data-theme=cordillera] .stage{position:relative;border:5px solid #6b4a2b;box-shadow:inset 0 0 0 2px #d2a86655,0 4px 14px #0005}
body[data-theme=cordillera] .card{border:3px double #6b4a2b;border-left:8px solid var(--accent,#c2410c);background:var(--panel);box-shadow:inset 0 0 0 1px #fff4;font-family:Manrope,sans-serif}
body[data-theme=cordillera] .card::before{content:"Trail guide · Rocky Mountain parks";color:#7a5a2c}
body[data-theme=cordillera] .btns button,body[data-theme=cordillera] .chips button,body[data-theme=cordillera] .seg{border-color:#8a6a3a}
body[data-theme=cordillera] .badge{background:#2a1e10e6;color:#f3e1b8;border:2px solid #b8924f}
/* ---- Interior Plains: a prairie almanac ---- */
body[data-theme=plains]{--panel:#fcf4dc;--ink:#3a2a10;--muted:#7a6338;--line:#d7bd7a;--chip:#f1e1ae;background:#e9cd83}
html.dark body[data-theme=plains]{--panel:#2d2514;--ink:#f6e8c2;--muted:#cdb98a;--line:#6f5a2c;--chip:#3b3018;background:#17120a}
body[data-theme=plains] .stage{border:4px solid #b07a1e;border-radius:14px;box-shadow:0 0 0 3px #fcf4dc,0 0 0 5px #b07a1e,0 6px 14px #0004}
body[data-theme=plains] .card{background:var(--panel);border:2px solid #b07a1e;border-left:8px solid #b53a1d;border-radius:6px;font-family:Georgia,"Iowan Old Style","Palatino Linotype",serif}
body[data-theme=plains] .card h2{font-family:Georgia,"Iowan Old Style",serif;font-weight:800;letter-spacing:-.01em}
body[data-theme=plains] .card::before{content:"The Prairie almanac";color:#b53a1d;font-family:Georgia,serif;letter-spacing:.2em}
body[data-theme=plains] .badge{background:#b53a1d;color:#fff4d6;border:2px solid #f1d58a;border-radius:6px}
/* ---- Canadian Shield: a geologist's field notebook ---- */
body[data-theme=shield]{--panel:#fffdf1;--ink:#26231b;--muted:#6a6454;--line:#cfc8b2;--chip:#efeadb;background:repeating-linear-gradient(0deg,#0000 0 19px,#8d93803a 19px 20px),repeating-linear-gradient(90deg,#0000 0 19px,#8d93803a 19px 20px),#d9d6c7}
html.dark body[data-theme=shield]{--panel:#23221d;--ink:#efeadb;--muted:#bdb6a0;--line:#4a473b;--chip:#302e26;background:repeating-linear-gradient(0deg,#0000 0 19px,#ffffff10 19px 20px),repeating-linear-gradient(90deg,#0000 0 19px,#ffffff10 19px 20px),#161510}
body[data-theme=shield] .stage{border:3px solid #3a382f;border-radius:4px;box-shadow:5px 5px 0 #3a382f55}
body[data-theme=shield] .card{background:var(--panel);border:2px solid #3a382f;border-left:10px solid #b3243a;border-radius:3px;font-family:ui-monospace,"SF Mono",Menlo,Consolas,monospace;background-image:repeating-linear-gradient(#0000 0 21px,#7a8aa033 21px 22px)}
body[data-theme=shield] .card h2,body[data-theme=shield] .stat b,body[data-theme=shield] .ctl output{font-family:ui-monospace,Menlo,Consolas,monospace}
body[data-theme=shield] .card::before{content:"Field note № 4 · Survey party";color:#b3243a}
body[data-theme=shield] .badge{background:#fffdf1;color:#b3243a;border:2px solid #b3243a;border-radius:3px;transform:rotate(-2deg);letter-spacing:.14em}
/* ---- Great Lakes: a harbour master's chart ---- */
body[data-theme=greatlakes]{--panel:#eaf3f5;--ink:#0d2b46;--muted:#496a80;--line:#9fbccb;--chip:#d6e7ee;background:repeating-linear-gradient(0deg,#0000 0 31px,#ffffff14 31px 32px),repeating-linear-gradient(90deg,#0000 0 31px,#ffffff14 31px 32px),#0d2b46}
html.dark body[data-theme=greatlakes]{--panel:#10263b;--ink:#e3f0f6;--muted:#9bbacb;--line:#2c4a63;--chip:#183450;background:repeating-linear-gradient(0deg,#0000 0 31px,#ffffff10 31px 32px),repeating-linear-gradient(90deg,#0000 0 31px,#ffffff10 31px 32px),#07182a}
body[data-theme=greatlakes] .stage{border:4px solid #b08d3c;border-radius:10px;box-shadow:0 0 0 2px #0d2b46,0 0 0 4px #b08d3c88,0 6px 16px #0006}
body[data-theme=greatlakes] .card{background:var(--panel);border:2px solid #b08d3c;border-left:8px solid var(--accent,#127a43);border-radius:8px}
body[data-theme=greatlakes] .card::before{content:"Harbour master’s log · St. Lawrence Seaway";color:#8a6a1f}
body[data-theme=greatlakes] .badge{background:#0d2b46e6;color:#f1d58a;border:2px solid #b08d3c}
/* ---- Atlantic: a ship's log ---- */
body[data-theme=atlantic]{--panel:#f4e6c3;--ink:#2d2312;--muted:#715d38;--line:#c9ae75;--chip:#ead6a4;background:#24323e}
html.dark body[data-theme=atlantic]{--panel:#2a2417;--ink:#f1e3bf;--muted:#c4af84;--line:#6a5733;--chip:#3a311f;background:#0f161d}
body[data-theme=atlantic] .stage{border:7px solid #a98853;border-image:repeating-linear-gradient(45deg,#c9a56a 0 6px,#8a6a38 6px 12px) 7;box-shadow:0 6px 16px #0006}
body[data-theme=atlantic] .card{background:var(--panel);border:2px dashed #8a6a38;border-left:8px solid var(--accent,#6d28d9);border-radius:8px;font-family:Georgia,"Iowan Old Style",serif}
body[data-theme=atlantic] .card h2{font-family:Georgia,"Iowan Old Style",serif}
body[data-theme=atlantic] .card::before{content:"Ship’s log · Atlantic coast";color:#7a5a24;font-family:Georgia,serif;letter-spacing:.18em}
body[data-theme=atlantic] .badge{background:#f4e6c3;color:#5a3d12;border:2px solid #8a6a38;font-family:Georgia,serif;transform:rotate(-1.5deg)}
/* ---- Arctic: an Arctic station log under the aurora ---- */
body[data-theme=arctic]{--panel:#0f2a3a;--ink:#eaf7fb;--muted:#a9cddb;--line:#2f6a80;--chip:#16425a;background:radial-gradient(120% 90% at 50% 0,#17405a,#07131d 70%)}
html.dark body[data-theme=arctic]{--panel:#0b1f2c;--chip:#123448}
body[data-theme=arctic] .stage{border:2px solid #8fe3f2;border-radius:16px;box-shadow:0 0 18px #6fd6e855,inset 0 0 40px #bff4ff22}
body[data-theme=arctic] .card{background:#0f2a3acc;backdrop-filter:blur(6px);border:1px solid #8fe3f288;border-left:8px solid var(--accent,#0e7490);border-radius:12px;color:var(--ink)}
body[data-theme=arctic] .card p,body[data-theme=arctic] .card h2,body[data-theme=arctic] .stat b,body[data-theme=arctic] .ctl label,body[data-theme=arctic] .ctl output{color:var(--ink)}
body[data-theme=arctic] .stat,body[data-theme=arctic] .btns button,body[data-theme=arctic] .chips button{color:var(--ink);border-color:#2f6a80}
body[data-theme=arctic] .note{color:var(--muted)}
body[data-theme=arctic] .card::before{content:"Station log · Arctic weather watch";color:#8fe3f2}
body[data-theme=arctic] .badge{background:#07131de6;color:#bff4ff;border:2px solid #8fe3f2}
/*END THEME*/
'''
JS = r'''
/*THEME-JS*/
(function(){
var key=(new URLSearchParams(location.search).get('r')||'cordillera');
document.body.setAttribute('data-theme',key);
var stage=document.querySelector('.stage');if(!stage)return;
var ic={cordillera:'<svg viewBox="0 0 24 24"><path d="M2 20l7-12 4 7 3-4 6 9z" fill="currentColor"/></svg>',plains:'<svg viewBox="0 0 24 24"><path d="M12 3c2 3 2 6 0 9-2-3-2-6 0-9zm0 9v9M8 8c3 1 4 3 4 6-3-1-4-3-4-6zm8 0c-3 1-4 3-4 6 3-1 4-3 4-6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',shield:'<svg viewBox="0 0 24 24"><path d="M12 2l9 7-3 12H6L3 9z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',greatlakes:'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 4l3 8-3 8-3-8z" fill="currentColor"/></svg>',atlantic:'<svg viewBox="0 0 24 24"><path d="M12 3v14M7 7h10M4 15c1 4 4 6 8 6s7-2 8-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',arctic:'<svg viewBox="0 0 24 24"><path d="M12 2v20M4 7l16 10M4 17L20 7" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'};
var name={cordillera:'Rocky Mountain parks',plains:'Prairie almanac',shield:'Survey party',greatlakes:'Harbour log',atlantic:"Ship's log",arctic:'Arctic station'};
function cloud(x,y,w,h,d,dl,a){return '<i class="cl" style="left:'+x+'%;top:'+y+'%;width:'+w+'px;height:'+h+'px;animation-duration:'+d+'s;animation-delay:'+dl+'s;opacity:'+(a||1)+'"></i>'}
function pines(){var s='';for(var i=0;i<26;i++){var x=i*40+(i%3)*7,h=34+((i*37)%30);s+='<path d="M'+x+' 60l'+(-11)+' 0 8-'+(h*.45)+'-6 0 9-'+(h*.4)+'-6 0 8-'+(h*.4)+' 7 '+(h*.4)+'-6 0 9 '+(h*.4)+'-6 0 8 '+(h*.45)+'z" fill="#0c2417"/>'}return '<svg viewBox="0 0 1040 60" preserveAspectRatio="none" style="position:absolute;left:0;right:0;bottom:0;width:100%;height:5%;opacity:.9">'+s+'</svg>'}
function wheat(){var s='';for(var i=0;i<46;i++){var x=i*24+(i%4)*5,h=44+((i*29)%26);s+='<g style="transform-origin:'+x+'px 70px;animation:sway '+(3+(i%5)*.6)+'s ease-in-out '+(i%7)*.3+'s infinite"><path d="M'+x+' 70V'+(70-h)+'" stroke="#a87a1c" stroke-width="2.4"/><path d="M'+x+' '+(66-h)+'c-5 2-6 8-5 12 4-1 6-5 5-12zm0 0c5 2 6 8 5 12-4-1-6-5-5-12zm0 8c-5 2-6 8-5 12 4-1 6-5 5-12zm0 0c5 2 6 8 5 12-4-1-6-5-5-12z" fill="#e0a92a"/></g>'}return '<svg viewBox="0 0 1104 70" preserveAspectRatio="none" style="position:absolute;left:0;right:0;bottom:0;width:100%;height:11%">'+s+'</svg>'}
function gulls(n){var s='';for(var i=0;i<n;i++)s+='<svg viewBox="0 0 30 12" style="position:absolute;left:0;top:'+(8+i*9)+'%;width:26px;animation:gull '+(38+i*13)+'s linear '+(-i*14)+'s infinite"><path d="M1 8c5-7 9-7 14-1 5-6 9-6 14 1" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg>';return s}
function fog(op){return '<div style="position:absolute;left:-15%;right:-15%;bottom:34%;height:22%;background:radial-gradient(60% 100% at 50% 60%,rgba(235,240,243,'+op+'),#0000);filter:blur(10px);animation:fogmove 26s ease-in-out infinite alternate"></div><div style="position:absolute;left:-15%;right:-15%;bottom:24%;height:16%;background:radial-gradient(70% 100% at 40% 70%,rgba(235,240,243,'+(op*.7)+'),#0000);filter:blur(12px);animation:fogmove 34s ease-in-out infinite alternate-reverse"></div>'}
function rose(){return '<svg viewBox="0 0 100 100" style="position:absolute;right:10px;top:8px;width:78px;opacity:.9"><circle cx="50" cy="50" r="44" fill="#fff3" stroke="#f1d58a" stroke-width="1.6"/><path d="M50 6l8 44-8 44-8-44z" fill="#f1d58a" opacity=".9"/><path d="M6 50l44-8 44 8-44 8z" fill="#f1d58acc"/><circle cx="50" cy="50" r="5" fill="#0d2b46" stroke="#f1d58a" stroke-width="2"/><text x="50" y="19" text-anchor="middle" font-size="11" font-weight="800" fill="#0d2b46" font-family="Manrope,sans-serif">N</text></svg>'}
function crop(){return '<svg viewBox="0 0 100 100" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%"><path d="M3 3h6M3 3v6M97 3h-6M97 3v6M3 97h6M3 97v-6M97 97h-6M97 97v-6" stroke="#b3243a" stroke-width=".6" fill="none" vector-effect="non-scaling-stroke"/></svg><svg viewBox="0 0 40 60" style="position:absolute;right:12px;top:10px;width:30px"><path d="M20 4l9 22H11z" fill="#b3243a"/><path d="M20 26v30" stroke="#26231b" stroke-width="3"/><text x="20" y="48" text-anchor="middle" font-size="11" font-weight="800" fill="#26231b" font-family="Manrope,sans-serif" transform="translate(0,6)">N</text></svg><div style="position:absolute;left:0;right:0;bottom:0;height:34%;background:radial-gradient(circle at 20% 30%,#fff2 0 1px,#0000 2px) 0 0/22px 18px,radial-gradient(circle at 70% 60%,#0003 0 1px,#0000 2px) 0 0/17px 15px;opacity:.55"></div>'}
function aurora(){var bands=[['#3dffb4',8,14,58,0],['#58b4ff',14,10,46,-4],['#b07bff',4,9,38,-8]],s='';bands.forEach(function(b){s+='<div style="position:absolute;left:'+b[1]+'%;top:'+b[2]+'%;width:'+b[3]+'%;height:38%;background:linear-gradient(180deg,#0000,'+b[0]+'88 45%,#0000);filter:blur(16px);mix-blend-mode:screen;animation:shimmer '+(9+b[4]*-.8)+'s ease-in-out '+b[4]+'s infinite"></div>'});for(var i=0;i<26;i++){s+='<i style="position:absolute;left:'+((i*37)%100)+'%;top:'+((i*53)%48)+'%;width:2px;height:2px;border-radius:50%;background:#fff;animation:twinkle '+(2+(i%5))+'s ease-in-out '+(i%4)+'s infinite"></i>'}s+='<div style="position:absolute;inset:0;background:radial-gradient(90% 70% at 50% 40%,#0000 55%,#cdf6ff44 100%)"></div>';return s}
var isPlace=!!document.getElementById('chips');
var layers={cordillera:cloud(0,10,200,60,80,-10,.5)+cloud(0,26,150,44,110,-60,.4)+(isPlace?'':pines()),
plains:cloud(0,8,190,52,90,-20,.7)+cloud(0,22,130,38,120,-70,.6)+(isPlace?'':wheat()),
shield:crop(),
greatlakes:rose()+gulls(3)+cloud(0,14,170,46,100,-30,.5),
atlantic:fog(.42)+gulls(2),
arctic:aurora()};
var a=document.createElement('div');a.className='atmos';a.setAttribute('aria-hidden','true');a.innerHTML=layers[key]||'';stage.appendChild(a);
var b=document.createElement('div');b.className='badge';b.setAttribute('aria-hidden','true');b.innerHTML=(ic[key]||'')+'<span>'+(name[key]||'')+'</span>';stage.appendChild(b);
})();
/*END THEME-JS*/
'''
def patch(path):
    s = path.read_text()
    s = re.sub(r'\n/\*THEME\*/.*?/\*END THEME\*/\n', '\n', s, flags=re.S)
    s = re.sub(r'\n/\*THEME-JS\*/.*?/\*END THEME-JS\*/\n', '\n', s, flags=re.S)
    s = s.replace('</style>', CSS + '</style>', 1)
    i = s.rindex('</script>')
    s = s[:i] + JS + s[i:]
    path.write_text(s)
for n in ('region-place', 'region-lab'):
    patch(ROOT / n / 'index.html')
print('themed')
