import subprocess
R='/home/user/mrpolsky-grade-five';P='site/interactives/game-party-planner/index.html'
s=subprocess.run(['git','show','origin/main:'+P],cwd=R,capture_output=True,text=True).stdout
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:90];s=s.replace(a,b,n)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rep('<script src="../../assets/games/kit3d.js"></script>','<script src="../../assets/games/kit3d.js"></script>'+''.join('<script src="../../assets/games/3d/%s.js"></script>'%f for f in('GLTFLoader','RGBELoader','meshopt_decoder','real3d','stage')))
rep('<style>','<style>#cv{background:#1a1016}#cv.wait{opacity:0}.ld{position:fixed;inset:auto 0 18px;text-align:center;color:#fff;font:700 15px Manrope,system-ui,sans-serif;text-shadow:0 1px 4px #000;z-index:2;pointer-events:none}body:has(.ld){background:#1a1016 url(../../assets/games/3d/party/poster.jpg) center/cover no-repeat}')
i=s.index('var ART={');j=s.index('/* ---- The gym ---- */')
import re
keys=['pizzaV','pizzaM','sand','fruit','burger','juice','jug','fizz','speaker','dj','toss','ring','castle','beads','paint']
s=s[:i]+"/* pictures of each item, rendered from the same models */\nvar PIC={};'%s'.split(' ').forEach(function(k){PIC[k]='../../assets/games/3d/party/'+k+'.webp'});\n"%' '.join(keys)+s[j:]
cut('/* ---- The gym ---- */','var tiles=[]','''/* ---- The gym: modelled and lit in Blender (scripts/games-3d/party.py, pitems.py, kids.py) ---- */
var scene=new T.Scene(),cam=new T.PerspectiveCamera(34,1,.5,300),RL=Real3D,X3={scene:scene,cam:cam,R:R,cv:cv,test:{},snap:function(){snap=true}};
var ST=Stage(X3,{dir:'party',say:'Setting up the gym',scale:1,back:'#bfa985',exposure:1.35,key:{color:'#fff0d6',i:.8,at:[-9,30,22],to:[0,0,-1],angle:.72,near:12,far:64}});
var yard=new T.Mesh(new T.PlaneGeometry(70,15),new T.MeshBasicMaterial({map:ST.flat('party/out.webp'),fog:false}));yard.position.set(0,6,-20);scene.add(yard);var apron=new T.Mesh(new T.PlaneGeometry(300,200),new T.MeshBasicMaterial({color:K.C('#a98551')}));apron.rotation.x=-HP;apron.position.set(0,-.05,60);scene.add(apron);
var built=ST.build({big:true,props:true,loose:true,k:2,pk:2,lk:1,each:function(m,q){if(q.geometry.attributes.uv2)m.side=T.FrontSide;if(m.name==='block'){m.map=null;m.color=K.C('#efdfc2');m.normalScale.set(.35,.35);m.roughness=.7}if(m.name==='board'){m.emissive=K.C('#ffffff');m.emissiveIntensity=.45}}});
function each(g,mat,L){var m=new T.InstancedMesh(g,mat,L.length),o=new T.Object3D();L.forEach(function(a,i){o.position.set(a[0],a[1],a[2]);o.rotation.set(a[4]||0,a[5]||0,a[6]||0);o.scale.setScalar(a[3]||1);o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,K.C(a[7]||'#fff'))});m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.userData.keep=1;return m}
/* balloon: a smooth teardrop with a knot */
var BAL=new T.LatheGeometry([[0,-.72],[.07,-.7],[.045,-.62],[.13,-.52],[.33,-.28],[.47,-.02],[.52,.2],[.48,.4],[.35,.57],[.18,.66],[0,.69]].map(function(p){return new T.Vector2(p[0],p[1])}),28),balM=new T.MeshStandardMaterial({color:0xffffff,roughness:.13,metalness:0,envMapIntensity:1.6});
var FLAG=(function(){var g=new T.PlaneGeometry(1,1,6,6),p=g.attributes.position;for(var i=0;i<p.count;i++){var v=.5-p.getY(i);p.setXYZ(i,p.getX(i)*(1-v)*1.05,-v*1.15,Math.sin(v*2.6)*.1+Math.sin(p.getX(i)*6)*.03)}g.computeVertexNormals();return g})(),flagM=null;
''')
cut('var tiles=[]','var deco=new T.Group()','''var tiles=[],tg=new T.BoxGeometry(1.6,.07,1.6),glow=(function(){var c=document.createElement('canvas');c.width=c.height=128;var x=c.getContext('2d'),g=x.createRadialGradient(64,64,6,64,64,88);g.addColorStop(0,'#fff');g.addColorStop(.55,'#bbb');g.addColorStop(1,'#444');x.fillStyle=g;x.fillRect(0,0,128,128);x.strokeStyle='#111';x.lineWidth=5;x.strokeRect(0,0,128,128);var t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t})();
var base=new T.Mesh(new T.BoxGeometry(8.9,.05,8.9),new T.MeshStandardMaterial({color:0x17151c,roughness:.4,metalness:.5}));base.position.set(.6,.03,-1.6);base.receiveShadow=true;scene.add(base);
for(var i=0;i<5;i++)for(var j=0;j<5;j++){var m=new T.Mesh(tg,new T.MeshStandardMaterial({color:0xffffff,roughness:.16,emissive:0x000000,map:glow,emissiveMap:glow}));m.position.set(-2.8+i*1.7,.055,-5+j*1.7);m.receiveShadow=true;scene.add(m);tiles.push(m)}
var ball=(function(){var g=new T.SphereGeometry(.95,40,24).toNonIndexed();g.computeVertexNormals();var c=document.createElement('canvas');c.width=c.height=32;var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,32,32);x.strokeStyle='#222';x.lineWidth=4;x.strokeRect(0,0,32,32);var t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(40,24);return new T.Mesh(g,new T.MeshStandardMaterial({color:0xffffff,metalness:1,roughness:.07,map:t,envMapIntensity:3}))})();ball.position.set(.6,9.4,-1.5);scene.add(ball);scene.add(K.cyl(.03,.03,5,'#444',.6,12.7,-1.5,12));
''')
cut('function table(','function seats()','''/* a party table: a cloth that hangs in soft folds */
function table(x,z,w,d,c){var V=[],I=[],U=[],n=132,R0=[0,.06,.2,.45,.75,1],P=2*(w+d),i,j;function at(s,o){s=(s%P+P)%P;var a=w/2,b=d/2;if(s<w)return [-a+s,b,0,1];s-=w;if(s<d)return [a,b-s,1,0];s-=d;if(s<w)return [a-s,-b,0,-1];s-=w;return [-a,-b+s,-1,0]}
 for(j=0;j<R0.length;j++)for(i=0;i<=n;i++){var s=i/n*P,q=at(s),e=at(s-.12),f=at(s+.12),v=R0[j],nx=e[2]+f[2],nz=e[3]+f[3],L=Math.hypot(nx,nz)||1,o=v*(.07+.075*Math.sin(s*5.2+Math.sin(s*1.7)*1.3))+(v>0?.02:0);V.push(q[0]+nx/L*o,1.47-v*1.18-(v>0?.01:0),q[1]+nz/L*o);U.push(s/3,v*.4)}
 for(j=0;j<R0.length-1;j++)for(i=0;i<n;i++){var a=j*(n+1)+i;I.push(a,a+n+1,a+1,a+1,a+n+1,a+n+2)}var k=V.length/3;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(function(t){V.push(t[0]*w/2,1.472,t[1]*d/2);U.push(t[0]*w/6,t[1]*d/6)});I.push(k,k+2,k+1,k,k+3,k+2);
 var g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(V,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();var m=new T.Mesh(g,RL.stuff('linen',c));m.position.set(x,0,z);m.castShadow=m.receiveShadow=true;m.userData.mine=1;return m}
var tint=['#fff','#fff','#fff'];
function dress(cs,cls){clear(deco);clear(room);tint=cs;var F=[],B=[],W=[],S0=[],i;if(!flagM){flagM=RL.stuff('linen','#ffffff');flagM.side=T.DoubleSide}
 [[-20,0],[0,0]].forEach(function(o){var p=[];for(i=0;i<=24;i++){var t=i/24;p.push(new T.Vector3(o[0]+t*20,11.35-Math.sin(t*3.14)*1.5,-12.2))}S0.push(p);for(i=0;i<16;i++){t=(i+.5)/16;F.push([o[0]+t*20,11.33-Math.sin(t*3.14)*1.5,-12.18,1.05,0,0,-Math.cos(t*3.14)*.22,cs[i%3]])}});
 [[-8.6,-11.2],[10,-11.2],[-19.2,-6],[19.2,3]].forEach(function(o,k){var h=(k<2?5.6:4.6);for(i=0;i<9;i++){var a=i*2.4,r=i<8?.72:0,x=o[0]+Math.cos(a)*r,y=h+i*.3,z=o[1]+Math.sin(a)*r*.75;B.push([x,y,z,1.15+K.hash(i,k)*.25,Math.sin(a)*.3,a,-Math.cos(a)*.3,cs[i%3]]);S0.push([new T.Vector3(x,y-.8,z),new T.Vector3(o[0]+(x-o[0])*.25,(y+.6)/2,o[1]+(z-o[1])*.25),new T.Vector3(o[0],.5,o[1])])}W.push([o[0],.24,o[1],1,0,k,0,cs[(k+1)%3]])});
 deco.add(each(FLAG,flagM,F),each(BAL,balM,B));var wg=new T.BoxGeometry(.55,.48,.55);deco.add(each(wg,balM,W));S0.forEach(function(p){var l=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p),16,p.length>3?.025:.008,5),strM);l.userData.mine=1;deco.add(l)});
 if(cls)seats().forEach(function(s,i){room.add(table(s[0],s[1],5.6,2.5,COL[i]))});else{room.add(table(-12.6,-3.4,9,2.9,cs[0]),table(-12.6,3,9,2.9,cs[2]==='#ffffff'?'#8fb8ff':cs[2]));if(P&&P.w&&P.w.craft)room.add(table(9.6,6.3,4.2,2,cs[1]),table(14.9,6.3,4.2,2,cs[1]))}tiles.forEach(function(t){t.visible=!cls});base.visible=!cls}
var strM=new T.MeshStandardMaterial({color:0xf4f0e6,roughness:.7});
function clear(g){while(g.children.length){var c=g.children[0];g.remove(c);if(c.userData.u)ST.leave(c.userData.u);if(c.userData.mine){c.geometry.dispose();if(c.material!==strM)c.material.dispose()}}}
''')
rep("var bulbs=new T.Group();scene.add(bulbs);(function(){var g=new T.SphereGeometry(.15,8,6);","var bulbs=new T.Group();scene.add(bulbs);(function(){var g=new T.SphereGeometry(.13,16,12);")
rep("toneMapped:false}));b.position.set(o[0]","toneMapped:false}));if(i===1){var c=[];for(var q=0;q<=24;q++){var u=q/24;c.push(new T.Vector3(o[0]+(o[3]-o[0])*u,o[1]+.14-Math.sin(u*3.14)*1.6,o[2]+(o[5]-o[2])*u))}bulbs.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(c),40,.022,5),new T.MeshStandardMaterial({color:0x22242a,roughness:.6})))}b.position.set(o[0]")
i=s.index('function place(');j=s.index('var SP={',i)
s=s[:i]+'''function place(k,x,y,z,s,ry,pop){var g=new T.Group();function fill(){g.add(ST.loose[k].clone())}if(ST.loose&&ST.loose[k])fill();else built.then(fill);g.position.set(x,y,z);g.rotation.y=ry||0;g.userData={s:s||1,t:pop&&!RM?0:1};g.scale.setScalar(g.userData.t?g.userData.s:.01);items.add(g);return g}
'''+s[j:]
i=s.index("var SKIN=[");j=s.index('var bub={}',i);s=s[:i]+s[j:]
i=s.index('function kid(');j=s.index('function spots(',i)
s=s[:i]+'''function kid(i,from,to,d,want,sc){var u=ST.person('kids/k'+(i*7%10),1.5*(sc||1.12)/1.12*(.96+.1*K.hash(i,5)),{crowd:true}),g=u.g;u.pace=8;g.position.set(from[0],0,from[1]);g.userData={f:from,to:to,d:d,want:want,i:i,u:u};if(want){var s=bubble(want);s.visible=false;g.add(s);g.userData.b=s}kids.add(g);return g}
'''+s[j:]
rep("[14,10,8,6][ci]","[9,6,5,4][ci]")
rep("var s=kid","var s=kid") if 0 else None
# moving: real walking and dancing in place of hopping
i=s.index('var hop=RM?0');j=s.index('if(u.b)u.b.visible=ar});',i)
s=s[:i]+'''var q=ar&&!u.want,jump=RM?0:q&&u.y?Math.abs(Math.sin(beat+u.i*.9))*.8:q&&u.zone!=='craft'&&u.zone!=='x'?Math.abs(Math.sin(beat+u.i*.9))*.07:0;g.position.y=(u.d<=0&&!mv?u.y||0:0)+jump;u.u.walk=mv&&!RM?1:0;u.u.mood=!ar?'sit':u.want?'sad':u.zone==='craft'?'work':u.y?'up':u.zone==='game'&&u.i%3===0?'sit':u.zone==='x'?'sit':Math.sin(beat*.5+u.i*1.7)>0?'da':'db';'''+s[j:]
rep("{var g=kid(k++,s,s,0);if(s[2])","{var g=kid(k++,s,s,-1);g.userData.zone=c;g.rotation.y=c==='craft'?(s[1]>6?Math.PI:0):c==='game'?Math.PI:Math.sin(k*2.3)*.8;if(s[2])")
rep("multiplyScalar(.28*lite)","multiplyScalar(.15+.55*lite)")
rep("goal();var s=snap","ST.tick(dt,time);goal();var s=snap")
rep("A<1?33:37","A<1?33:shotV==='home'?31:36");rep("el=cl?.5:.42","el=cl?.46:shotV==='home'?.4:.27");rep("3.2:2.2,z=","3.6:3.4,z=");rep("window.__party={","window.__party=X3.test={")
i=s.rindex('})();\n</script>');s=s[:i]+"ST.go([built].concat([0,1,2,3,4,5,6,7,8,9].map(function(i){return ST.file('kids/k'+i)})));\n"+s[i:]
open(R+'/'+P,'w').write(s)
