"""Shared shell for the five new interactives (each written out as ONE self-contained file)."""
import os
ROOT = os.path.join(os.path.dirname(__file__), '..', '..', 'site', 'interactives')

HEAD = '''<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>%(title)s</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Manrope:wght@700;800&display=swap">
<style>:root{--ink:#14213d;--muted:#566581;--line:#e1e8f2;--paper:#fff;--bg:#f3f6fb;--soft:#eaf1ff;--ok:#0f766e;--bad:#be123c;--warn:#b45309;--a:%(a)s;--a2:%(a2)s;--on:#fff;color-scheme:light}
html.dark{--ink:#eef3ff;--muted:#b4c0d6;--line:#2f405c;--paper:#14233b;--bg:#0c1627;--soft:#1f3556;--ok:#5eead4;--bad:#fb7185;--warn:#fbbf24;--a:%(da)s;--a2:%(da2)s;--on:#0c1627;color-scheme:dark}
*{box-sizing:border-box}html,body{height:100%%;margin:0}
body{background:var(--bg);color:var(--ink);font:15px/1.45 "DM Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow:hidden}
button{font:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:3px solid var(--a);outline-offset:2px}
.app{height:100%%;display:flex;flex-direction:column;gap:8px;padding:8px}
.bar{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;justify-content:space-between;padding:8px 12px;border-radius:14px;background:linear-gradient(135deg,var(--a2),var(--a));color:#fff;box-shadow:0 4px 14px rgba(0,0,0,.18)}
.bar h1{margin:0;font:800 clamp(16px,2.6vw,21px)/1.1 Manrope,"DM Sans",sans-serif;text-shadow:0 1px 2px rgba(0,0,0,.25)}
.bar p{margin:0;font-size:13px;opacity:.95}
.tabs{display:flex;gap:6px;flex-wrap:wrap}
.tab{color:var(--ink);min-height:40px;padding:4px 12px;border-radius:99px;border:1.5px solid var(--line);background:var(--paper);font-weight:700;font-size:14px}
.tab[aria-selected=true]{background:var(--ink);border-color:#fff;color:var(--paper)}
.main{flex:1;min-height:0;overflow-y:auto;border-radius:14px}
.panel{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:12px 14px;box-shadow:0 1px 0 rgba(0,0,0,.03)}
.btn{min-height:44px;padding:6px 14px;border-radius:12px;border:1.5px solid var(--line);background:var(--paper);font-weight:700;text-align:left}
.btn:hover{border-color:var(--a)}.btn:disabled{opacity:.55;cursor:default}
.btn.pri{background:var(--a);border-color:var(--a);color:var(--on);text-align:center}
.btn.on,.btn[aria-pressed=true]{background:var(--soft);border-color:var(--a)}
.btn.good{border-color:var(--ok);background:color-mix(in srgb,var(--ok) 14%%,var(--paper))}
.btn.wrong{border-color:var(--bad);background:color-mix(in srgb,var(--bad) 12%%,var(--paper))}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.grid{display:grid;gap:8px}
h2{font:800 clamp(15px,2.3vw,18px)/1.2 Manrope,"DM Sans",sans-serif;margin:0 0 4px}
.hint{color:var(--muted);font-size:13.5px;margin:0 0 6px}
.fb{margin-top:8px;padding:8px 10px;border-radius:10px;border-left:5px solid var(--ok);background:color-mix(in srgb,var(--ok) 10%%,var(--paper))}
.fb.no{border-color:var(--bad);background:color-mix(in srgb,var(--bad) 10%%,var(--paper))}
.fb.mid{border-color:var(--warn);background:color-mix(in srgb,var(--warn) 10%%,var(--paper))}
.chip{display:inline-block;padding:2px 10px;border-radius:99px;font-weight:700;font-size:12.5px;background:var(--soft)}
.meter{height:12px;border-radius:99px;background:var(--line);overflow:hidden}.meter i{display:block;height:100%%;background:var(--a);transition:width .35s}
svg text{font-family:"DM Sans",system-ui,sans-serif}
.live{position:absolute;left:-9999px}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
@media(max-width:560px){body{font-size:13px;line-height:1.3}.app{gap:5px;padding:5px}.bar{padding:5px 8px;gap:3px 8px;border-radius:11px}.bar p{display:none}.bar h1{font-size:15px}.tabs{gap:4px;flex-wrap:nowrap;overflow-x:auto;max-width:100%%;padding-bottom:2px}.tab{min-height:32px;padding:2px 10px;font-size:12.5px;white-space:nowrap;flex:none}.panel{padding:7px 9px;border-radius:11px}.btn{min-height:38px;padding:4px 10px;border-radius:10px}.hint{font-size:12px;margin:0 0 4px}h2{font-size:14px;margin:0 0 3px}.fb{margin-top:5px;padding:5px 8px}.row,.grid{gap:5px}}
%(css)s
</style></head><body><div class="app"><div class="bar"><div><h1>%(h1)s</h1><p>%(sub)s</p></div><div class="tabs" role="tablist" id="tabs" aria-label="Pick an activity"></div></div><div class="main" id="main"></div><div class="live" id="live" role="status" aria-live="polite"></div></div>
<script>(function(){
function syncTheme(){if(/[?&]dark=1/.test(location.search)){document.documentElement.classList.add('dark');return}var d=false;try{d=parent!==window?parent.document.documentElement.classList.contains('dark'):(localStorage.getItem('polsky-theme')==='dark'||(matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches))}catch(e){}document.documentElement.classList.toggle('dark',d)}
syncTheme();try{if(parent!==window)new MutationObserver(syncTheme).observe(parent.document.documentElement,{attributes:true})}catch(e){}
var $=function(id){return document.getElementById(id)};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function say(t){$('live').textContent='';setTimeout(function(){$('live').textContent=t},30)}
var framed=false;try{framed=parent!==window}catch(e){framed=true}
var qs=new URLSearchParams(location.search);
var MODES=%(modes)s; var mode=qs.get('mode');if(!MODES.some(function(m){return m[0]===mode}))mode=MODES[0][0];
function drawTabs(){var t=$('tabs');t.innerHTML=MODES.map(function(m){return '<button class="tab" role="tab" data-m="'+m[0]+'" aria-selected="'+(m[0]===mode)+'" tabindex="'+(m[0]===mode?0:-1)+'">'+m[1]+'</button>'}).join('');
 Array.prototype.forEach.call(t.children,function(b,i){b.onclick=function(){mode=b.dataset.m;go()};b.onkeydown=function(e){var n=i+(e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0);if(n!==i&&n>=0&&n<MODES.length){mode=MODES[n][0];go();t.children[n].focus();e.preventDefault()}}})}
function go(){if(VIEWS._stop){VIEWS._stop();VIEWS._stop=null}drawTabs();var f=VIEWS[mode];f($('main'));}
'''
TAIL = '''
go();})();</script></body></html>'''

def write(name, title, h1, sub, modes, css, js, a='#2563eb', a2='#1e3a8a', da='#7fb0ff', da2='#35508f'):
    d = os.path.join(ROOT, name); os.makedirs(d, exist_ok=True)
    import json
    head = HEAD % dict(title=title, h1=h1, sub=sub, css=css, a=a, a2=a2, da=da, da2=da2, modes=json.dumps(modes))
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(head + js + TAIL)
    print('wrote', name, len(head + js + TAIL))
