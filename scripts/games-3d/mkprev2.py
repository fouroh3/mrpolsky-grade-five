"""make the playable preview copy: the same pages, with 3D files wrapped as JSON because the preview host does not serve them"""
import runpy,re,shutil,os,pathlib,base64,json,glob
D=pathlib.Path('/home/user/mrpolsky-grade-five/dist');O=pathlib.Path('/home/user/games-preview')
keep=(O/'index.html').read_text()
for x in('assets/games','interactives'):shutil.rmtree(O/x,ignore_errors=True)
runpy.run_path('/mnt/project-files/grade5/games/tests/second-set/mkprev.py')
A=O/'assets/games/3d'
SH='''/* preview only: 3D files arrive as text */
window.createImageBitmap=undefined;(function(){var PK={};function pk(u){return PK[u]||(PK[u]=fetch(u).then(function(r){if(!r.ok)throw Error(u);return r.json()}))}
function get(u){var m=u.match(/^(.*\\/3d)\\/([a-z]+)\\/([^\\/?]+)/);return PACK.indexOf(m[2])>=0?pk(m[1]+'/'+m[2]+'.json').then(function(a){return a.filter(function(x){return x[0]===m[3]})[0][1]}):pk(u+'.json').then(function(a){return a[0]})}
var P=THREE.FileLoader.prototype,old=P.load,I=THREE.ImageLoader.prototype,oi=I.load;
P.load=function(u,ok,pr,no){if(!/\\.(glb|hdr)$/.test(u))return old.apply(this,arguments);get(u).then(function(s){var b=atob(s),n=b.length,a=new Uint8Array(n);while(n--)a[n]=b.charCodeAt(n);ok(a.buffer)}).catch(function(e){no&&no(e)})};
I.load=function(u,ok,pr,no){var m=u.match(/\\/3d\\/([a-z]+)\\/.*webp$/),T=this;if(!m||PACK.indexOf(m[1])<0)return oi.apply(this,arguments);var im=document.createElementNS('http://www.w3.org/1999/xhtml','img');get(u).then(function(s){im.onload=function(){ok&&ok(im)};im.onerror=no;im.src='data:image/webp;base64,'+s}).catch(function(e){no&&no(e)});return im}})();
'''
PACK=['ground','trees','tex','sky','kids','crew','trade']
SH=SH.replace('PACK',json.dumps(PACK))
f=A/'real3d.js';f.write_text(SH+f.read_text())
n=0
for p in list(A.rglob('*')):
    if p.suffix in('.glb','.hdr'):p.with_name(p.name+'.json').write_text(json.dumps([base64.b64encode(p.read_bytes()).decode()]));p.unlink();n+=1
for k in PACK:
    L=[p for p in sorted((A/k).iterdir())]
    (A/(k+'.json')).write_text('[\n'+',\n'.join(json.dumps([p.name.replace('.glb.json','.glb').replace('.hdr.json','.hdr'),json.loads(p.read_text())[0] if p.suffix=='.json' else base64.b64encode(p.read_bytes()).decode()]) for p in L)+'\n]')
    shutil.rmtree(A/k)
F=[p for p in O.rglob('*') if p.is_file()];print(n,len(F),sum(p.stat().st_size for p in F)/1e6,max((p.stat().st_size,str(p)) for p in F))
