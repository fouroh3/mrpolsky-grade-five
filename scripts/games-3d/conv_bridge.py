from cv import *
p=Page('bridge-crew','bridge')
p.rep("<script src=\"../../assets/games/3d/stage.js\"></script>","<script src=\"../../assets/games/3d/stage.js\"></script><script src=\"../../assets/games/3d/outdoor.js\"></script>")
p.cut("scene.fog=new T.Fog(K.C('#d9b9d3')","var world=null,gaps=[]","""var X3={scene:scene,cam:cam,R:R,cv:cv,RM:RM,test:{},snap:function(){snap=true}},ST=Stage(X3,{dir:'bridge',say:'The train is getting up steam',scale:1,back:'#d9b7a8',exposure:1.05,fog:['#d8bdb4',95,470],key:{color:'#ffd0a0',i:1.75,at:[-34,36,30],to:[0,-4,-4],box:52,boy:42,near:4,far:220}}),OD=Outdoor(X3,ST),sun=ST.key,sky=OD.sky('sunset',null,{yaw:.32,light:1.0,haze:'#e9c3ae',hazeAmount:.35});
var built=ST.build({env:'sky/sunset.hdr',big:false,props:false,loose:true,lk:1.05,sky:true,more:['grid']});
var steel=new T.MeshStandardMaterial({color:K.C('#8d939c'),metalness:.9,roughness:.32}),iron=new T.MeshStandardMaterial({color:K.C('#3c4350'),metalness:.5,roughness:.5}),oldW=OD.stuff('timber',[1,1],'#a07c58',.9),newW=OD.stuff('timber',[1,1],'#f0c48c',.8),darkW=OD.stuff('timber',[1,1],'#80603f',.9);
""")
p.rep("water=K.water(1100,34,'#1d5570','#7cc3cc');water.material.uniforms.flow.value.set(4,0);","water=ST.water(1100,40,{color:'#1c3f4c',scale:14,h:.3,env:1.1,rough:.12,vx:-.05,vz:.01});")
p.cut("function terrain(){","function build(qs){","""function terrain(){var g=new T.Group(),cliff=function(x,z){/* the mountain the mine tunnel runs into */var a=sm(-28.2,-31.5,x),r=Math.sqrt(Math.pow((x+52)/30,2)+Math.pow((z+5)/26,2));return a*Math.max(0,1-r*r)*21*(.75+K.fbm(x*.08,z*.08)*.55)},h=function(x,z){var y=land(x,z);if(x<-28){var c=cliff(x,z);if(c>.05)y=Math.max(y,y*.3+c)}return y};
 var tx_=[['snow',8],['snow_field_aerial',6,'#eef0fa'],['rock_face_03',13,'#7f8190']],mx=function(x,z){return [K.noise(x*.1,z*.1)>.55?1:0,0,1]};
 OD.land({key:'n',w:XE+150,d:96,x:XE/2-5,z:-10,nx:Math.round((XE+150)/1.25),nz:78,h:h,par:g,tex:tx_,rock:[.2,.36],bump:1.1,rough:.8});
 OD.land({key:'m',w:XE+420,d:170,x:XE/2,z:-142,nx:Math.round((XE+420)/4),nz:46,h:function(x,z){return land(x,z)-(z>-60?.6:0)},par:g,tex:[['snow',20],['snow_field_aerial',14,'#eef0fa'],['rock_face_03',34,'#8a8b9c']],rock:[.26,.42],bump:1.3,rough:.85});
 OD.land({key:'s',w:140,d:130,x:XE+140,z:-5,nx:50,nz:50,h:function(x,z){return land(x,z)-(x<XE+72?.7:0)},par:g,tex:tx_,rock:[.3,.5]});return g}
function slab(w,h,d,m,x,y,z){var g=new T.BoxGeometry(w,h,d),u=g.attributes.uv,n=g.attributes.normal,i;for(i=0;i<u.count;i++){var ax=Math.abs(n.getX(i))>.5?[d,h]:Math.abs(n.getY(i))>.5?[w,d]:[w,h];u.setXY(i,u.getY(i)*ax[1]*.45+x*.13,u.getX(i)*ax[0]*.45)}var o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;o.userData.own=1;return o}
function prof(P,w,m,x,y,z){var s=new T.Shape(P.map(function(p){return new T.Vector2(p[0],p[1])})),g=new T.ExtrudeGeometry(s,{depth:w,bevelEnabled:false});g.rotateY(Math.PI/2);var o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;o.userData.own=1;return o}
var RP=[[-.13,-.03],[.13,-.03],[.13,0],[.025,.04],[.025,.13],[.065,.15],[.065,.2],[.045,.215],[-.045,.215],[-.065,.2],[-.065,.15],[-.025,.13],[-.025,.04],[-.13,0]],IP=[[-.16,-.24],[.16,-.24],[.16,-.19],[.03,-.16],[.03,.16],[.16,.19],[.16,.24],[-.16,.24],[-.16,.19],[-.03,.16],[-.03,-.16],[-.16,-.19]];
/* track of length w from x: two long timbers, ties with spikes, two steel rails */
function deck(par,x,w,kind,TI){[-1,1].forEach(function(s){par.add(slab(w,.8,.5,kind==='new'?newW:kind==='set'?oldW:darkW,x+w/2,-.73,s*1.05),prof(RP,w,steel,x,0,s*.98))});var n=Math.max(1,Math.round(w/1.05));for(var i=0;i<n;i++){var c=x+(i+.5)*w/n,k=kind?i%2:Math.floor(K.hash(c,3)*4),sx=Math.min(1,w/n/.6);if(TI){var o=new T.Object3D();o.position.set(c,0,0);o.scale.x=sx;TI[k].push(o)}else{var t=ST.put('tie'+k);t.position.x=c;t.scale.x=sx;par.add(t)}}}
""")
p.rep("o.geometry!==FIR&&o.geometry!==boxG)","o.userData.own)")
p.rep("world.add(terrain());var P=[],x=-34;","world.add(terrain());var TI=[[],[],[],[]],BE=[],BB=[],PO=[],x=-34,bent=function(a,x){var o=new T.Object3D();o.position.set(x,0,0);a.push(o)};")
p.rep("deck(P,x,g.x-x,0,W1,1);for(var b=Math.max(2,x+4.5);b<g.x-3;b+=5)bent(P,b);if(g.x>2){bent(P,g.x-.6,1);bent(P,g.x+g.w+.6,1)}","deck(world,x,g.x-x,0,TI);for(var b=Math.max(2,x+4.5);b<g.x-3;b+=5)bent(BE,b);if(g.x>2){bent(BB,g.x-.6);bent(BB,g.x+g.w+.6)}")
p.cut("P.push([boxG,'#414a66',g.x+g.w/2,-1.5","x=g.x+g.w});","world.add(prof(IP,g.w+2.2,iron,g.x-1.1,-1.42,s*1.55))});bent(PO,g.x-.12);bent(PO,g.x+g.w+.12);for(var n=1;n<4;n++)world.add(slab(.18,.18,3.2,iron,g.x+g.w*n/4,-1.72,0));")
p.cut("deck(P,x,XE+62-x","gaps.forEach(function(g){var q=g.q;if(q.placed[0])","deck(world,x,XE+62-x,0,TI);for(var b=x+4.5;b<XE-2;b+=5)bent(BE,b);TI.forEach(function(l,i){if(l.length)ST.many('tie'+i,l,world)});ST.many('bent',BE,world);if(BB.length)ST.many('bentB',BB,world);ST.many('post',PO,world);\n ")
p.cut("var o=new T.Object3D(),t=new T.InstancedMesh(FIR","function put(g,w,x,old){","""var TL=[];for(var i=0;i<9000&&TL.length<760;i++){var X=-120+K.hash(i,1)*(XE+240),Z=K.hash(i,2)>.86?12+K.hash(i,5)*16:-9-Math.pow(K.hash(i,3),1.35)*105,y=land(X,Z);if(y<PIT+1.2||y>34)continue;var sl=Math.abs(land(X+1.5,Z)-y)+Math.abs(land(X,Z+1.5)-y);if(sl>2.6)continue;if(Z>0&&(X<4||X>XE-6))continue;if(X>XE-4&&X<XE+54&&Z>-25)continue;if(X<4&&X>-60&&Z>-14)continue;if(X<-26&&Z>-34)continue;if(K.noise(X*.05,Z*.05)<.33)continue;TL.push({x:X,y:y-.2,z:Z,s:4.6+K.hash(i,6)*5,c:'#f4e9ee',c:'#9dc4a4'})}OD.forest('fir',TL,{par:world,snow:.34,sway:.005});
 function pl(n,x,y,z,ry,s){var g=ST.put(n);g.position.set(x,y,z);g.rotation.y=ry||0;g.scale.setScalar(s||1);world.add(g);return g}
 pl('portal',-25.6,0,0);
 /* gold town at the end */
 [['house',13,-9.5],['bakery',19.5,-9.8],['cabin',26,-9.6],['barn',40,-10.5],['cabin',47,-9.6],['house',54,-10]].forEach(function(h,i){pl('b_'+h[0],XE+h[1],land(XE+h[1],h[2])-.15,h[2],(K.hash(i,2)-.5)*.3,1.9)});[0,1,2].forEach(function(i){pl('platform',XE+11+i*12,0,-3.3)});pl('headframe',XE+33,-.4,-22,-.2,1.12);
 [-7,5,17,29,41].forEach(function(a){pl('lamp',XE+a,0,-5.3);var gl=new T.Sprite(new T.SpriteMaterial({map:GLOW,color:K.C('#ffc873'),transparent:true,opacity:.22,depthWrite:false,blending:T.AdditiveBlending,fog:false}));gl.scale.setScalar(3.4);gl.position.set(XE+a,3.3,-5.1);world.add(gl)});
 var W=XE+20,cb=new T.Mesh(new T.CylinderGeometry(.05,.05,W+20,10),iron);cb.rotation.z=Math.PI/2;cb.position.set(W/2-4,16.82,0);cb.userData.own=1;world.add(cb);pl('mast',-12,0,0);pl('mast',XE+4,0,0)}
var GLOW=(function(){var c=document.createElement('canvas');c.width=c.height=128;var x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.45)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)})(),
 PUFF=(function(){var c=document.createElement('canvas');c.width=c.height=256;var x=c.getContext('2d');for(var i=0;i<46;i++){var a=i*2.4,r=Math.sqrt(i/46)*78,q=26+K.hash(i,3)*26,X=128+Math.cos(a)*r,Y=128+Math.sin(a)*r,g=x.createRadialGradient(X,Y,0,X,Y,q),v=Math.round(255-(Y-50)*.38+K.hash(i,5)*14);v=Math.min(255,v);g.addColorStop(0,'rgba('+v+','+(v-4)+','+(v-2)+',.5)');g.addColorStop(1,'rgba('+v+','+v+','+v+',0)');x.fillStyle=g;x.fillRect(0,0,256,256)}return new T.CanvasTexture(c)})();
""")
p.cut("var P=[];deck(P,0,w-.06","m.position.set(x+.03,0,0)","var m=new T.Group();deck(m,0,w-.06,old?'set':'new');")
p.cut("function wheel(g,x,z,r){","function makeTrain(){","""function wheel(g,x,z,r){var w=ST.put(r>.5?'wheelL':'wheelS');w.position.set(x,r+.215,z);if(z<0){var i=w.children[0];i.rotation.y=Math.PI}g.add(w);wheels.push({m:w,r:r})}
function nuggets(n){var g=new T.Group(),L=[];for(var i=0;i<n;i++){var a=i*2.4,r=.27*Math.sqrt(i%14),o=new T.Object3D();o.position.set(Math.cos(a)*r*1.02,-.1+Math.floor(i/14)*.28+K.hash(i,2)*.1,Math.sin(a)*r*.72);o.rotation.set(i,i*2,i*.7);o.scale.setScalar(.26+K.hash(i,8)*.07);L.push(o)}if(n)ST.many('nug',L,g);return g}
""")
p.cut("var g=loco=new T.Group(),S1=","[-1.2,-2.9,-4.7].forEach(","var g=loco=new T.Group();g.add(ST.put('loco'));")
p.cut("var rod=K.box(3.9","g.add(rod)","var rod=new T.Group();[1.17,-1.17].forEach(function(z){var r=ST.put('rod');r.position.z=z;rod.add(r)});")
p.cut("var k=new T.Group(),cl=solo()","wheel(k,.75,.98,.4)","var k=new T.Group(),cl=solo()?['#a83a24','#2f5688'][i]:COL[i];(function(cl){k.add(ST.put('cart',function(o){ST.dye(o,{team:cl})}))})(cl);")
p.cut("var puffG=new T.IcosahedronGeometry","pf.visible=false","for(var i=0;i<34;i++){var pf=new T.Sprite(new T.SpriteMaterial({map:PUFF,transparent:true,opacity:0,depthWrite:false,rotation:i}));")
p.rep("p.scale.setScalar(s||.8);","p.scale.setScalar((s||.8)*1.7);").rep("p.scale.addScalar(dt*1.1)","p.scale.addScalar(dt*2)") if 0 else None
p.rep("p.scale.setScalar(s||.8);","p.scale.setScalar((s||.8)*1.7);");p.rep("p.scale.addScalar(dt*1.1)","p.scale.addScalar(dt*2.1)")
p.rep("new T.IcosahedronGeometry(.24,0)","new T.SphereGeometry(.17,14,10)")
p.cut("var b=K.cyl(.72,.72,1.5","barrel.visible=false;","barrel.add(ST.put('barrel'));")
p.cut("crane.add(K.box(2.6,.5,.8","[0,1].forEach(function(){var r=","crane.add(ST.put('trolley'));")
p.rep("K.box(.09,1,.09,'#2c2f45',0,0,0)","new T.Mesh(new T.CylinderGeometry(.04,.04,1,10),iron)")
p.rep("size:.26,transparent:true,opacity:.85","size:.34,map:GLOW,depthWrite:false,transparent:true,opacity:.9")
p.rep("water.material.uniforms.t.value=time;","ST.tick(dt,RM?0:time);")
p.rep("sky.position.copy(P0);","")
p.rep("window.__bridge={","window.__bridge=X3.test;var api={")
p.rep("skip=false}};\n})();","skip=false}};Object.defineProperties(X3.test,Object.getOwnPropertyDescriptors(api));ST.go([built]);\n})();")
p.rep('.seg button{min-height:44px}','.seg{flex-wrap:nowrap;gap:4px}.seg button{min-height:44px;min-width:36px;font-size:14px;padding:0 4px}')
p.save()
