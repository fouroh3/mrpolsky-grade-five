"""make the playable preview copy: the same pages, with 3D files wrapped as JSON because the preview host does not serve them"""
import runpy,re,shutil,os,pathlib,base64,json,glob
D=pathlib.Path('/home/user/mrpolsky-grade-five/dist');O=pathlib.Path('/home/user/games-preview')
keep=(O/'index.html').read_text()
for x in('assets/games','interactives'):shutil.rmtree(O/x,ignore_errors=True)
runpy.run_path('/mnt/project-files/grade5/games/tests/second-set/mkprev.py')
A=O/'assets/games/3d'
SH='''/* preview only: 3D files arrive as text */
window.createImageBitmap=undefined;(function(){var P=THREE.FileLoader.prototype,old=P.load;P.load=function(u,ok,pr,no){if(!/\\.(glb|hdr)$/.test(u))return old.apply(this,arguments);fetch(u+'.json').then(function(r){if(!r.ok)throw Error(u);return r.json()}).then(function(s){var b=atob(s[0]),n=b.length,a=new Uint8Array(n);while(n--)a[n]=b.charCodeAt(n);ok(a.buffer)}).catch(function(e){no&&no(e)})}})();
'''
f=A/'real3d.js';f.write_text(SH+f.read_text())
n=0
for p in list(A.rglob('*')):
    if p.suffix in('.glb','.hdr'):p.with_name(p.name+'.json').write_text(json.dumps([base64.b64encode(p.read_bytes()).decode()]));p.unlink();n+=1
F=[p for p in O.rglob('*') if p.is_file()];print(n,len(F),sum(p.stat().st_size for p in F)/1e6,max((p.stat().st_size,str(p)) for p in F))
