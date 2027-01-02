import subprocess
R='/home/user/mrpolsky-grade-five';P=R+'/site/interactives/game-word-forge/index.html'
s=subprocess.run(['git','-C',R,'show','origin/main:site/interactives/game-word-forge/index.html'],capture_output=True,text=True).stdout
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80];s=s.replace(a,b,n)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
rep('<script src="../../assets/games/shell.js"></script>','<script src="../../assets/games/shell.js"></script>'+''.join('<script src="../../assets/games/3d/%s.js"></script>'%f for f in('GLTFLoader','RGBELoader','meshopt_decoder','real3d','stage')))
rep('</style></head>','body{background:#120a08 url(../../assets/games/3d/forge/poster.jpg) center/cover}\n</style></head>')
cut("scene.background=K.C('#120a08')","/* ---- metal pieces with letters ---- */","""var U=3.4,ST=Stage(X,{dir:'forge',say:'Lighting the fire',scale:U,back:'#0d0705',exposure:1.5,glow:2.1,key:{color:'#ffe2b8',i:.85,at:[5,15,20],to:[.5,2.5,-1],angle:.66}}),V=ST.v;
/* the fire lights the people and the metal; the room's own light is baked into its models */
var fire=new T.PointLight(K.C('#ff7a2c'),2,26,1.7);fire.position.set(-6.2,3,-.9);scene.add(fire);
var moonL=new T.DirectionalLight(K.C('#7fa8ff'),.3);moonL.position.set(9,8,-6);scene.add(moonL);
var hot=new T.PointLight(K.C('#ff8a30'),0,11,2);hot.position.set(0,4.4,1.2);scene.add(hot);
var ember={value:0};
function look3(m,q){if(m.name==='coal'){m.emissive=K.C('#ff4a10');RL.patch(m,'ember',function(s){s.uniforms.emb=ember;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vPo;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvPo=(modelMatrix*vec4(position,1.)).xyz;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vPo;uniform float emb;float h3(vec3 p){return fract(sin(dot(p,vec3(17.1,113.5,57.3)))*43758.5);}float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}').replace('#include <emissivemap_fragment>','float em=n3(vPo*5.)*.6+n3(vPo*13.)*.4;em=smoothstep(.34,.8,em+sin(emb+vPo.x*3.)*.05-(vPo.y-1.2)*.28);totalEmissiveRadiance=mix(vec3(.5,.03,.0),vec3(1.9,.62,.12),em)*em*2.2;')})}
 if(m.metalness>.6){m.metalness=.7;m.envMapIntensity=1.6}if(m.name==='water')m.envMapIntensity=2}
var RL=window.Real3D,flames=[],HM,HP=new T.Group();HP.position.set(4,4.3,.4);HP.rotation.z=-.9;scene.add(HP);
function setRoom(){return ST.build({loose:true,k:2,each:look3,lk:.3}).then(function(){
 var n=new T.Mesh(new T.PlaneGeometry(4*U,4.6*U),new T.MeshBasicMaterial({map:ST.flat('forge/night.webp'),color:K.C('#8fa6d8')}));n.position.copy(ST.b(2.28,2.37,1.75));scene.add(n);
 for(var i=0;i<6;i++){var f=ST.fire(1.9+(i%2)*.5,2.5+(i%3)*.55,i*2.7);f.position.set(-7.6+i*.42,1.15,-3.4+(i%3)*.5);scene.add(f);flames.push(f)}
 HM=ST.copy('hammer');HM.children[0].scale.setScalar(U*1.5);HM.rotation.z=PI/2;HM.children[0].rotation.y=PI/2;HM.position.set(-2.75,.35,0);HP.add(HM);ember.on=1})}
var coal=X.glow('#ff5a14',8,.5);coal.position.set(-6.5,2.2,-2.2);scene.add(coal);
var lg=X.glow('#ffb757',3.4,.55);lg.position.copy(ST.b(1.62,-.1,1.07));scene.add(lg);
/* sparks */
var spk=X.bits(180,.05,{toneMapped:false,fog:false,blending:T.AdditiveBlending}),dust=X.bits(26,.12);
""")
# metal bars: rounded, brushed, engraved letters
cut("function piece(txt,met)","function kill(m)","""function barShape(w,h,r){var s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s}
var MC={steel:'#79828b',pre:'#7ba6da',suf:'#eebb58',bronze:'#d98a50',silver:'#eef2f6',gold:'#ffc744',bad:'#c9705f'};
function piece(txt,met){var cs=.62,w=Math.max(1.25,txt.length*cs*.86+.5),H=1.1,D=.4,b=.07,c=document.createElement('canvas'),e=document.createElement('canvas'),u=document.createElement('canvas'),cw=Math.round(w*150),ch=Math.round(H*150),i;[c,e,u].forEach(function(q){q.width=cw;q.height=ch});var x=c.getContext('2d'),y=e.getContext('2d'),z=u.getContext('2d');
 x.fillStyle='#dcdcdc';x.fillRect(0,0,cw,ch);z.fillStyle='#9a9a9a';z.fillRect(0,0,cw,ch);y.fillStyle='#fff';y.fillRect(0,0,cw,ch);
 /* hammer marks and brushed lines */
 for(i=0;i<46;i++){var a=K.hash(i,1)*cw,d=K.hash(i,2)*ch,r=16+K.hash(i,3)*26,g=z.createRadialGradient(a,d,1,a,d,r);g.addColorStop(0,'rgba(70,70,70,.5)');g.addColorStop(1,'rgba(154,154,154,0)');z.fillStyle=g;z.fillRect(a-r,d-r,r*2,r*2);g=x.createRadialGradient(a,d,1,a,d,r);g.addColorStop(0,'rgba(120,120,125,.28)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(a-r,d-r,r*2,r*2)}
 for(i=0;i<160;i++){x.fillStyle='rgba('+(i%2?'255,255,255':'40,40,46')+',.09)';x.fillRect(K.hash(i,5)*cw,K.hash(i,6)*ch,30+K.hash(i,7)*110,1)}
 [x,y,z].forEach(function(k,n){k.textAlign='center';k.textBaseline='middle';k.font='800 '+Math.round(H*112)+'px Grenze,Georgia,serif';var sq=Math.min(1,(cw-50)/k.measureText(txt).width);k.save();k.translate(cw/2,ch*.5);k.scale(sq,1);if(n===0){k.fillStyle='rgba(255,255,255,.9)';k.fillText(txt,2.5,3.5);k.fillStyle='#0d0a09'}else if(n===1)k.fillStyle='#050505';else{k.fillStyle='#101010';k.filter='blur(1.5px)'}k.fillText(txt,0,0);k.restore()});
 var t=new T.CanvasTexture(c),v=new T.CanvasTexture(e),bt=new T.CanvasTexture(u);t.encoding=T.sRGBEncoding;t.anisotropy=v.anisotropy=8;
 var G0=new T.ExtrudeGeometry(barShape(w-b*2,H-b*2,.12),{depth:D-b*2,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelSegments:4,curveSegments:6});G0.translate(0,0,-(D-b*2)/2);var p=G0.attributes.position,uv=G0.attributes.uv,nn=G0.attributes.normal;for(i=0;i<p.count;i++){var fr=nn.getZ(i)>.95;uv.setXY(i,fr?p.getX(i)/w+.5:.012+.02*(p.getZ(i)+.5),p.getY(i)/H+.5)}
 var q=K.C(MC[met||'steel']),f=new T.MeshStandardMaterial({map:t,bumpMap:bt,bumpScale:.022,emissiveMap:v,emissive:HEATC.clone(),emissiveIntensity:0,roughness:.36,metalness:.82,color:q.clone(),envMapIntensity:3}),m=new T.Mesh(G0,f);m.castShadow=true;m.userData={w:w,f:f,s:f,c:q,heat:0,h1:0,to:new T.Vector3(),rx:-.5,txt:txt};return m}
""")
rep("m.userData.f.emissiveMap.dispose();","m.userData.f.emissiveMap.dispose();m.userData.f.bumpMap.dispose();");rep(";m.userData.s.dispose()}","}")
rep("u.f.emissiveIntensity=u.s.emissiveIntensity=u.heat*.8*","u.f.emissiveIntensity=u.heat*1.15*");rep("u.s.emissive.copy(u.f.emissive);q=Math.min(1,u.heat);u.f.color.setRGB(.86-q*.62,.86-q*.74,.86-q*.78);","q=Math.min(1,u.heat);u.f.color.copy(u.c).multiplyScalar(1-q*.85);u.f.envMapIntensity=3*(1-q*.8);")
s=s.replace('3.62,.42)','3.42,.42)').replace('0,3.64,.42)','0,3.44,.42)')
cut("/* hammer */\nvar HM=","function clang()","/* hammer */\nvar sw=0,shake=0;\n")
# the people
cut("var SK=['#f0c4a0'","var cust=null","""var FN=['knight','singer','baker','gardener','queen','sailor','explorer'];
function folk(w){var u=ST.person('folk/'+w,U),g=u.g;g.userData={p:u,joy:0,no:0,u:u};return g}
function gone1(c){if(c)ST.leave(c.userData.p)}
""")
rep("cust.position.set(15,0,-1.9);","cust.position.set(15,0,-1.9);")
s=s.replace("if(cust){scene.remove(cust);cust=null}","if(cust){gone1(cust);cust=null}").replace("gone.forEach(function(g){scene.remove(g)});","gone.forEach(gone1);")
# the frame
cut("flames.forEach(function(f){var u=f.userData","\n if(Math.random()<dt*5","""var bz=S&&S.view==='heat'?1:0;flames.forEach(function(f,i){f.material.uniforms.p.value+=((1+bz*.35)-f.material.uniforms.p.value)*Math.min(1,dt*3)});ember.value=t*2.2;fire.intensity=1.9+Math.sin(t*11)*.16+Math.sin(t*17.3)*.12+bz*1.6;coal.material.opacity=.34+Math.sin(t*6)*.04+bz*.2;ST.tick(dt,t);""")
i=s.index("c.position.y=mv?");j=s.index("});gone=gone.filter",i)
s=s[:i]+"""c.rotation.y=mix(c.rotation.y,mv?(dx<0?-1.35:1.35):u.tx<9&&Math.abs(u.tx)>6?-.42:0,s);if(u.joy>0&&X.view!=='end')u.joy=Math.max(0,u.joy-dt*.42);u.no=Math.max(0,u.no-dt*.6);var q=u.u;q.walk=mv&&!X.RM?1:0;q.pace=9;q.mood=u.joy>0?'joy':u.no>0?'no':S&&(S.view==='pick'||S.view==='ask')?'ask':'sit';if(q.p){q.p.feel('smile',u.joy>0?1:u.no>0?0:.3);q.p.feel('frown',u.no>0?.9:0);q.p.feel('brow',u.joy>0?.5:q.mood==='ask'?.4:0);q.p.talk(q.mood==='ask'&&S.tk!=null&&t-(u.t0||(u.t0=t))<3.2?1:0);q.p.look(u.no>0?Math.sin(t*7)*.4:mv?0:Math.sin(t*.5)*.14,u.joy>0?-.08:.06)}"""+s[j:]
rep("if(c.userData.tx>=15&&c.position.x>14.6){scene.remove(c);return false}","if(c.userData.tx>=15&&c.position.x>14.6){gone1(c);return false}")
s=s.replace("new T.Vector3(-6.5+(Math.random()-.5)*3,2,-1.8)","new T.Vector3(-6.5+(Math.random()-.5)*2.6,1.9,-2.6)")
rep("X.start();Object.defineProperty","X.start();ST.go([setRoom()].concat(FN.slice(0,1).map(function(f){return ST.file('folk/'+f)})));Object.defineProperty")
rep("X.test.day=day;","X.test.day=day;X.test.ST=ST;X.test.cust=function(){return cust};")
open(P,'w').write(s)
