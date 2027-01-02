from cv import *
p=Page('silk-road-caravan','silk')
p.rep('<script src="../../assets/games/3d/stage.js"></script>','<script src="../../assets/games/3d/stage.js"></script><script src="../../assets/games/3d/outdoor.js"></script>')
p.cut("scene.fog=new T.Fog(K.C('#e9b98f'),80,330);","function sm(a,b,x)","""var X3={scene:scene,cam:cam,R:R,cv:cv,RM:RM,test:{},snap:function(){snap=true}},ST=Stage(X3,{dir:'silk',say:'Waking the camels',scale:1,back:'#e2c5a2',exposure:1.12,fog:['#e2c5a2',80,330],key:{color:'#ffd3a0',i:1.8,at:[-30,34,30],to:[0,0,-6],box:46,boy:36,near:5,far:190}}),OD=Outdoor(X3,ST),RL=window.Real3D,sun=ST.key,sky=OD.sky('sunset','sunset',{yaw:.3,yaw2:.3,light:1.05,haze:'#e2c5a2',hazeAmount:.55});
var built=ST.build({env:'sky/desert.hdr',big:false,props:false,loose:true,lk:1.05,sky:true});
/* sky picture, haze, sunlight, strength, light from the sky, sky brightness */
var LIT=[['clear','#d8d3c8','#ffdcae',1.5,.72,1.03],['desert','#dfd6c2','#fff0d4',1.6,.78,1.05],['sunset','#dba985','#ffb070',1.75,.58,1],['night','#26304e','#aebfff',.8,.28,.5]],lit=LIT[2],cur=null;
LIT.forEach(function(l){RL.tex(ST.at+'sky/'+l[0]+'.webp')});
var skyN=['sunset','sunset'],skyT=0,skyK=0;function skyTo(n,dt){if(skyN[skyT]!==n){skyT=1-skyT;if(skyN[skyT]!==n){skyN[skyT]=n;OD.swap(n,skyT?'b':'a')}}skyK+=(skyT-skyK)*(snap?1:Math.min(1,dt*.9));sky.material.uniforms.k.value=skyK}
function puff(s){var c=document.createElement('canvas');c.width=c.height=128;var x=c.getContext('2d');for(var i=0;i<60;i++){var a=K.hash(i,s)*6.28,r=Math.sqrt(K.hash(i,s+1))*34,X=64+Math.cos(a)*r,Y=64+Math.sin(a)*r,q=12+K.hash(i,s+2)*18,g=x.createRadialGradient(X,Y,0,X,Y,q);g.addColorStop(0,'rgba(255,255,255,.16)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128)}return new T.CanvasTexture(c)}
var PUFF=puff(1);
""")
p.cut("var KIND={gobi","var SEA=null","var KIND={gobi:{h:26},dune:{h:8},snow:{h:74},hill:{h:34},green:{h:14}};\n")
p.cut("function terrain(){","var WATERS=[]","""var GR={gobi:[['sand_03',9,'#dcc4a0'],['sand_01',6,'#dcb98c'],['snow_02',14],['cliff_side',26,'#9c9488']],dune:[['sand_03',9,'#dcb37a'],['sand_01',6,'#e2c090'],['snow_02',14],['cliff_side',22,'#c89a66']],snow:[['withered_grass',8,'#a9a482'],['sand_01',6,'#c9ac84'],['snow_02',15],['rock_face_03',26,'#8c8f98']],hill:[['withered_grass',8,'#b5a47c'],['sand_01',6,'#d8b78a'],['snow_02',14],['cliff_side',26,'#a39a8c']],green:[['leafy_grass',8,'#7d9156'],['sand_01',6,'#d8b78a'],['snow_02',14],['cliff_side',24,'#c0a078']]},OWN=[];
function high(x,z){var y=land(x,z),b=-z-26;if(b>0&&ty!=='dune')y+=(K.fbm(x*.07+seed,z*.07)-.5)*(ty==='snow'?17:9)*sm(0,26,b);return y}
function terrain(){var k=ty;return OD.land({key:'t',par:world,w:LEN+230,d:252,x:LEN/2,z:-50,nx:200,nz:170,h:high,tex:GR[k],rock:k==='dune'?[.9,1.1]:k==='green'?[.3,.5]:[.2,.38],bump:1.25,edge:.6,mix:function(x,z,y,sl){var n=(K.noise(x*.22,z*.22)-.5)*1.4;return [1-sm(1.7,3.9,Math.abs(z+Math.sin(x*.07)*.5)+n),k==='snow'?sm(20,31,y+n*7-sl*14):0,k==='green'&&z>-26?0:sm(5,9,Math.abs(z))]}})}
function plc(n,x,y,z,ry,s,dye){var e=ST.put(n,dye?function(g){ST.dye(g,{team:dye,team2:dye})}:null);e.position.set(x,y,z);e.rotation.y=ry||0;e.scale.setScalar(s||1);world.add(e);return e}
function spread(n,L){ST.many(n,L.map(function(a){var o=new T.Object3D();o.position.set(a[0],a[1],a[2]);o.rotation.y=a[3]||0;o.scale.setScalar(a[4]||1);return o}),world)}
/* who works in each town */
var WHO={china:['t1','t2'],fort:['t2','t0'],oasis:['t3','t4'],stupa:['t3','t4'],horse:['t0','t3'],wall:['t4','t6'],river:['t6','t4'],rome:['t5','t4'],port:['t5','t6']},folk=[];
function man(f,x,z,ry,s){var u=ST.person('trade/'+f,s||1.44,{crowd:true});u.mood='sit';u.ph=x*1.7+z;u.g.position.set(x,0,z);u.g.rotation.y=ry;world.add(u.g);folk.push(u);return u}
/* a town, facing the road. x = its middle */
function town(k,x){var W=WHO[k],S1='#a01f2d',S2='#0c6b68',st=[[-7,-5.2,S1],[7.4,-5.4,S2]];
 if(k==='china'){plc('t_chinam',x,0,0);plc('t_chtow',x-15,0,-13);plc('t_chtow',x+15,0,-13)}
 else if(k==='fort')plc('t_fort',x,0,0,0,1,S1);
 else if(k==='rome'||k==='port'){for(var i=0;i<9;i++)plc('t_col',x-14+i*3.5,0,-8.6);plc('t_colm',x,0,0);plc('t_temple',x,0,0);plc('t_h2',x-12.6,0,-16.5)}
 else if(k==='river'){plc('t_river',x,0,0);plc('t_h1',x-19.5,0,-11.5,0,1,S1);plc('t_h0',x+19.5,0,-11)}
 else{[['t_h0',-13,-11],['t_h1',-6,-13],['t_h2',1,-11.8],['t_h1',8.5,-13.3],['t_h0',15.2,-11]].forEach(function(h){plc(h[0],x+h[1],0,h[2],0,1,[S2,S1,'#c98f35','#1c3f7a'][(h[1]+20|0)%4])});if(k==='stupa')plc('t_stupa',x+4.5,0,0);if(k==='wall')plc('t_wall',x,0,0);
  if(k==='horse'){st[1]=[1.5,-5.6,'#1c3f7a'];plc('fence',x+9,0,-3.6);plc('fence',x+15,0,-3.6);[[11.3,0,-.4],[15,1,.35],[18.3,2,1.1]].forEach(function(h){plc('horse'+h[1],x+h[0],0,-5.9,h[2],1.1)})}}
 st.forEach(function(s,i){plc('stall',x+s[0],0,s[1],0,1,s[2]);man(W[i%W.length],x+s[0]+(i?.5:-.4),s[1]-1.05,i?-.15:.15).mood='hold'});
 man(W[1],x+st[0][0]+2.5,-4.3,-1.5).mood='ask';if(k==='horse')man('t0',x+16.8,-4.9,-.9).mood='ask';
 plc('well',x-1.2,0,-5.1,.3,.8);plc('pots',x+2.6,0,-4.6,.5,.9);plc('pots',x-10.2,0,-5.4,2,.8);
 var off=k==='china'||k==='fort'||k==='rome'||k==='port'?[-20,-17.5,19,21.5]:k==='wall'?[-19,-10,5,19.5]:[-20,-9.6,-2.6,5,12,20.5];
 if(k==='china'||k==='fort'||ty==='snow')OD.forest('leaf',off.map(function(a,i){return {x:x+a,y:0,z:-7.6-(i%2)*2,s:6+K.hash(i,x)*2.5,c:'#c9d48a'}}),{par:world,sway:.012});
 else off.forEach(function(a,i){plc('palm'+i%2,x+a,-.1,-7.8-(i%2)*1.4,i*1.9,.95+K.hash(i,x)*.4)});
 if(k==='port'){var sd=SEA?SEA[1]:1,w=ST.water(110,150,{color:'#15596e',scale:13,h:.3,rough:.07,env:1.1});w.position.set(x+sd*78,-1.1,-46);world.add(w);var s=plc('t_ship',x+sd*34,-1.5,-9,sd>0?.5:2.6,1.1,S1);SHIP.push(s)}}
""")
p.rep("var WATERS=[]","Object.keys(GR).forEach(function(k){GR[k].forEach(function(t){RL.tex(ST.at+'ground/'+t[0]+'.webp');RL.tex(ST.at+'ground/'+t[0]+'-n.webp',1)})});\nvar WATERS=[]")
p.cut("function build(A,B,kind,rev){","/* ---- Camels ---- */","""function build(A,B,kind,rev){if(world){folk.forEach(ST.leave);folk=[];scene.remove(world);world.traverse(function(o){if(o.isInstancedMesh)o.dispose()});OWN.forEach(function(m){m.geometry.dispose();m.material.dispose()})}OWN=[];world=new T.Group();scene.add(world);SHIP=[];ty=kind;seed=TOWN[A].c*3.7+TOWN[B].c;SEA=TOWN[B].k==='port'?[LEN,1]:TOWN[A].k==='port'?[0,-1]:null;OWN.push(terrain());
 /* going west we travel to the left, going east to the right, as on the map */
 world.userData.rev=rev;if(ty==='green'){var w=ST.water(330,11,{color:'#1d5a5c',scale:9,h:.35,rough:.12,env:.7});w.position.set(LEN/2,-.75,-12.6);world.add(w)}
 town(TOWN[A].k,0);if(B!==A)town(TOWN[B].k,LEN);
 var RK=[[],[],[]],GS=[],SB=[],TR=[[],[]];
 [[RK,80],[GS,ty==='dune'?90:300],[SB,ty==='green'?60:ty==='dune'?12:45],[TR,ty==='green'?34:ty==='snow'?260:0]].forEach(function(d,j){var n=0;for(var i=0;i<d[1]*5&&n<d[1];i++){var x=-62+K.hash(i,j+seed)*(LEN+124),front=K.hash(i,j+9)>.68,z=front?4.2+K.hash(i,5)*13:-7-Math.pow(K.hash(i,6),1.3)*(j===3&&ty==='snow'?95:44),near=Math.abs(x)<25||Math.abs(x-LEN)<25;if(near&&z<0&&z>-33)continue;if(ty==='green'&&z<-5.6&&z>-19.5)continue;if(j===3&&z>0)continue;if(SEA&&(x-SEA[0])*SEA[1]>19)continue;var y=high(x,z);if(j===3&&ty==='snow'&&y>27)continue;n++;
  if(j===0)RK[i%3].push([x,y-.12,z,i,.35+K.hash(i,8)*(z>0?.5:1.5)]);else if(j===1)GS.push({x:x,y:y-.05,z:z,s:.5+K.hash(i,8)*.75,c:ty==='green'?'#a8bf78':ty==='snow'?'#b9ae80':'#d3b878'});else if(j===2)SB.push({x:x,y:y-.1,z:z,s:.9+K.hash(i,8)*1.3,c:ty==='green'?'#9fb56e':'#b9a973'});else if(ty==='green')TR[i%2].push([x,y-.1,z,i,.9+K.hash(i,8)*.5]);else TR[0].push({x:x,y:y-.3,z:z,s:5+K.hash(i,8)*6,c:'#dfe6d6'})}});
 RK.forEach(function(l,i){if(l.length)spread('rock'+i,l)});OD.forest('grass',GS,{par:world,sway:.02,shadow:false});OD.forest('shrub',SB,{par:world,sway:.01});if(ty==='snow')OD.forest('fir',TR[0],{par:world,sway:.005,receive:false,light:1.5});else TR.forEach(function(l,i){if(l.length)spread('palm'+i,l)});ST.redim()}
""")
p.cut("var CAMB=(function(){","var line=new T.Group(),CAM=[]","")
p.cut("function camels(n,cols){","function slots(){","""function rope(a,b,sag,g){var P=[],i,m=new T.Mesh(new T.BufferGeometry(),RP);m.userData.set=function(a,b){P.length=0;for(i=0;i<=10;i++){var t=i/10;P.push(new T.Vector3(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t-sag*4*t*(1-t),a.z+(b.z-a.z)*t))}m.geometry.dispose();m.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(P),12,.022,5)};m.userData.set(a,b);m.castShadow=true;(g||line).add(m);return m}
var RP=new T.MeshStandardMaterial({color:K.C('#8a2b26'),roughness:.9}),VA=new T.Vector3(),VB=new T.Vector3();
function camels(n,cols){if(lead)ST.leave(lead);while(line.children.length)line.remove(line.children[0]);CAM=[];for(var i=0;i<n;i++){var g=new T.Group(),b=new T.Group(),c=cols?cols[i]:['#a01f2d','#1c4f8a','#0c6b68','#8a3a78','#c0701c'][i],dye=(function(c){return function(o){ST.dye(o,{team:c})}})(c);b.add(ST.put('cbody',dye),ST.put('rug',dye));
  var L=[[.95,.28,1],[.95,-.28,1],[-.95,.3,0],[-.95,-.3,0]].map(function(o){var h=new T.Group(),k=ST.put('clo'+o[2]);h.add(ST.put('cup'+o[2]),k);k.position.set(o[2]?.02:-.13,-.66,0);h.position.set(o[0],1.66,o[1]);h.userData.k=k;b.add(h);return h});
  var pk=[1,-1].map(function(s){var h=new T.Group();h.position.set(-.05,2.16,s*.74);if(s<0)h.rotation.y=Math.PI;b.add(h);return h});g.add(b);g.position.x=-i*6.1;line.add(g);CAM.push({g:g,b:b,L:L,pk:pk});if(i)rope(new T.Vector3(-i*6.1+2.85,3.36,0),new T.Vector3(-i*6.1+4.75,2.35,0),.28)}
 lead=ST.person('trade/'+(cols?'t3':'t0'),1.44,{crowd:true});lead.mood='lead';lead.pace=5.2;lead.g.position.set(4.9,0,.25);lead.g.rotation.y=Math.PI/2;line.add(lead.g);lead.rope=rope(new T.Vector3(2.85,3.36,0),new T.Vector3(5.2,1.5,.5),.25)}
function dress(list){CAM.forEach(function(c,i){c.pk.forEach(function(h,j){var g=list[i*2+j]||'';if(h.userData.g===g)return;h.userData.g=g;while(h.children.length)h.remove(h.children[0]);if(!g)return;if(g==='horses'){var ho=ST.put('horse'+(i+j)%3);ho.scale.setScalar(.98);ho.position.set(.2,-2.16,1.75);if(j)ho.rotation.y=Math.PI;h.add(ho);return}h.add(ST.put('g_'+g))})});ST.redim()}
""")
p.cut("var dust=[];(function(){","/* ---- Pictures of the goods ---- */","""var dust=[];(function(){for(var i=0;i<26;i++){var m=new T.Sprite(new T.SpriteMaterial({map:PUFF,color:K.C('#dcbc90'),transparent:true,opacity:0,depthWrite:false}));m.visible=false;m.userData={l:0};scene.add(m);dust.push(m)}})();
/* a sandstorm is made of big soft clouds that rush past, with grains in front */
var storm=null;(function(){if(RM)return;storm=new T.Group();scene.add(storm);storm.userData.c=[];for(var i=0;i<46;i++){var s=new T.Sprite(new T.SpriteMaterial({map:PUFF,color:K.C('#d9b283'),transparent:true,opacity:0,depthWrite:false,rotation:i}));s.scale.set(16+K.hash(i,2)*18,9+K.hash(i,3)*9,1);s.userData={x:K.hash(i,4)*110,y:-1+Math.pow(K.hash(i,5),1.6)*19,z:-24+K.hash(i,6)*36,v:16+K.hash(i,7)*16,o:.35+K.hash(i,8)*.5};storm.add(s);storm.userData.c.push(s)}var a=[];for(i=0;i<1300;i++){var x=(Math.random()-.5)*90,y=Math.random()*24,z=(Math.random()-.5)*40+4;a.push(x,y,z,x-.7-Math.random()*.5,y-.05,z)}var g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(a,3));var l=new T.LineSegments(g,new T.LineBasicMaterial({color:0xffe6bd,transparent:true,opacity:0}));l.frustumCulled=false;storm.userData.l=l;storm.add(l)})();
""")
p.cut("var PIC={};(function(){","/* ---- Timeline ---- */","var PIC={};GI.concat('water').forEach(function(g){PIC[g]=ST.at+'silk/p-'+g+'.webp'});\n")
p.rep("c.L.forEach(function(l,k){l.rotation.z=st*Math.sin(t+(k%2?Math.PI:0)+(k>1?.6:0))*.42})});if(lead){lead.position.y=st*Math.abs(Math.sin(time*5))*.08;lead.rotation.z=-st*.05}","c.L.forEach(function(l,k){var q=t*.62+(k%2?Math.PI:0)+(k>1?.5:0);l.rotation.z=st*(Math.sin(q)*.34+.03);l.userData.k.rotation.z=-st*Math.max(0,Math.cos(q))*(k>1?.6:.85)})});if(lead)lead.walk=st;folk.forEach(function(u,i){var d=Math.abs(u.g.position.x-pos-2);if(!u.m0)u.m0=u.mood;u.mood=u.m0==='hold'?d<11&&Math.sin(time*.5+u.ph)>.2?'wave':'hold':Math.sin(time*.45+u.ph)>-.2?'ask':'sit'});")
p.rep("p.material.opacity=Math.max(0,p.userData.l*.28)","p.material.opacity=Math.max(0,Math.min(.5,p.userData.l*.4))")
p.rep("p.scale.addScalar(dt*.5)","p.scale.addScalar(dt*1.1)")
p.rep("q.scale.setScalar(.2)","q.scale.setScalar(.5)")
p.rep("WATERS.forEach(function(w){w.material.uniforms.t.value=time});","")
p.rep("s.position.y=-.9+Math.sin(time)*.12","s.position.y=-1.5+Math.sin(time)*.12")
p.cut("if(!cur)cur=lit.slice(0,4)","snap=false;cam.position.copy(P0)","""if(!cur)cur=[K.C(lit[1]),K.C(lit[2]),lit[3],lit[4],lit[5]];var k=snap?1:Math.min(1,dt*.7);cur[0].lerp(K.C(lit[1]),k);cur[1].lerp(K.C(lit[2]),k);for(var i=2;i<5;i++)cur[i]+=(lit[i+1]-cur[i])*k;wind+=((windW?1:0)-wind)*Math.min(1,dt*1.2);skyTo(lit[0],dt);var u=sky.material.uniforms,sand=K.C(ty==='snow'?'#dfe6f0':'#dcb587').multiplyScalar(.25+.75*Math.min(1,cur[3]));scene.fog.color.copy(cur[0]).lerp(sand,wind*.85);u.f.value.copy(scene.fog.color).convertLinearToSRGB();u.fk.value=.6+wind*.9;u.l.value=cur[4];scene.fog.near=90-wind*62;scene.fog.far=360-wind*240;sun.color.copy(cur[1]);sun.intensity=cur[2]*(1-wind*.5);ST.dim(cur[3]*(1-wind*.15));
 if(storm){storm.visible=wind>.03;storm.position.set(P0.x,0,0);storm.userData.c.forEach(function(s){var a=s.userData;s.position.set(55-((a.x+time*a.v)%110),a.y,a.z);s.material.color.copy(sand);s.material.opacity=wind*a.o*Math.min(1,Math.min(s.position.x+55,55-s.position.x)/14)});storm.userData.l.material.opacity=wind*.5;storm.userData.l.position.x=(-time*34)%16}
 """)
p.rep("sky.position.copy(P0);stars.position.copy(P0);","")
p.rep("if(!skip){if(MIR!==rev)","ST.tick(dt,RM?0:time);if(lead&&lead.p&&!skip){line.updateMatrixWorld(true);lead.p.bones.hand_r.getWorldPosition(VB);line.worldToLocal(VB);VA.set(2.85,3.36+CAM[0].b.position.y,0);lead.rope.userData.set(VA,VB)}if(!skip){if(MIR!==rev)")
p.rep("window.__silk={","window.__silk=X3.test;var api={show:function(a,b,k,l,p,w){build(a,b,k,false);lit=LIT[l];pos=p;cur=null;snap=true;windW=w?1:0;wind=w||0;dir='east';walking=1},")
p.rep("skip=false}};","skip=false}};Object.defineProperties(X3.test,Object.getOwnPropertyDescriptors(api));ST.go([built]);")
p.save()
