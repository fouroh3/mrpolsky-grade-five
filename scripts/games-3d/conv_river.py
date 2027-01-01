from cv import *
p=Page('river-race','river')
p.rep("<script src=\"../../assets/games/3d/stage.js\"></script>","<script src=\"../../assets/games/3d/stage.js\"></script><script src=\"../../assets/games/3d/outdoor.js\"></script>")
p.cut("scene.fog=new T.Fog(K.C('#f0c9a0')","var X0=-47","""var snap=false,X3={scene:scene,cam:cam,R:R,cv:cv,RM:RM,test:{},snap:function(){snap=true}},ST=Stage(X3,{dir:'river',say:'The crews are getting in',scale:1,back:'#e5cbb4',exposure:1.1,fog:['#d9c6b8',190,620],key:{color:'#ffdcae',i:1.9,at:[-70,80,50],to:[0,0,0],box:82,boy:58,near:5,far:300}}),OD=Outdoor(X3,ST),sun=ST.key,sky=OD.sky('autumn',null,{yaw:.15,light:1.05,haze:'#e2cdbb',hazeAmount:.3});
var built=ST.build({env:'sky/autumn.hdr',big:false,props:false,loose:true,lk:1.05,sky:true});
function glow(s){var c=document.createElement('canvas');c.width=c.height=128;var x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(s,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)}
var GLOW=glow(.3),WAKE=(function(){var c=document.createElement('canvas');c.width=512;c.height=256;var x=c.getContext('2d');for(var i=0;i<1500;i++){var t=Math.pow(K.hash(i,1),1.5),s=i%2?1:-1,e=i%5===0?K.hash(i,2)*.5:.82+K.hash(i,3)*.18,X=500-t*480,Y=128+s*(8+t*108)*e;x.fillStyle='rgba(255,255,255,'+(1-t)*(.1+K.hash(i,4)*.3)+')';x.beginPath();x.arc(X,Y,1.5+K.hash(i,5)*5,0,7);x.fill()}return new T.CanvasTexture(c)})();
""")
p.rep("water=K.water(700,64,'#17596b','#4fa6a4');water.material.uniforms.flow.value.set(3.2,0);","water=ST.water(700,64,{color:'#174650',scale:17,h:.17,env:1,rough:.08,vx:-.07,vz:.008});water.renderOrder=5;")
p.cut("(function(){var P=[],C=[],cg=","/* finish camp and start dock */","""(function(){function sm(a,b,x){x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)}var tx=[['leafy_grass',9,'#8c9c58'],['coast_sand_rocks_02',8,'#c9b79c'],['snow_02',16],['rock_face_03',24,'#858a95']],mx=function(x,z,y,sl){return [1-sm(.6,1.9,y+(K.noise(x*.2,z*.2)-.5)*1.2),sm(34,46,y-sl*26+K.noise(x*.05,z*.05)*10),sm(6,14,y)]};
 OD.land({key:'n',w:620,d:190,x:0,z:-112,nx:250,nz:100,h:function(x,z){var y=bankH(x,z);return y>8?y+(K.fbm(x*.045,z*.045)-.5)*9*Math.min(1,(y-8)/10):y},tex:tx,mix:mx,rock:[.2,.36],bump:1.2});
 OD.land({key:'s',w:620,d:150,x:0,z:92,nx:200,nz:60,h:bankH,tex:tx,mix:mx,rock:[.3,.5],bump:1.1});
 var L=[[],[]],LC=[[1.55,1.0,.55],[1.5,.78,.45],[1.35,1.15,.55]].map(function(c){return new T.Color(c[0],c[1],c[2])});for(var i=0;i<9000&&L[0].length<1250;i++){var x=(K.hash(i,1)-.5)*420,z=K.hash(i,9)>.85?28+K.hash(i,4)*30:-(26+Math.pow(K.hash(i,5),1.5)*110),y=bankH(x,z),k=K.noise(x*.03+3,z*.05)>.55&&K.hash(i,7)>.45&&y<20?1:0;if(y<1.5||y>34)continue;if(x>40&&x<82&&z<0&&z>-44)continue;if(z>0&&(Math.abs(x)<60||K.hash(i,8)>.6))continue;L[k].push({x:x,y:y-.2,z:z,s:(k?6:7)+K.hash(i,3)*6,c:k?LC[i%3]:'#dfe6d6'})}
 OD.forest('fir',L[0],{sway:.005,receive:false,light:1.5});OD.forest('leaf',L[1],{sway:.008,receive:false});var B=[];for(i=0;i<1500&&B.length<420;i++){x=(K.hash(i,31)-.5)*260;z=(i%3?-1:1)*(25.5+K.hash(i,32)*(i%3?26:16));y=bankH(x,z);if(y<1||(x>46&&x<76&&z<0))continue;B.push({x:x,y:y-.1,z:z,s:1+K.hash(i,33)*1.6,c:i%2?'#c9cf8e':'#d8b27a'})}for(i=0;i<46;i++){x=(K.hash(i,41)-.5)*230;z=(i%3?-1:1)*(23.4+K.hash(i,42)*3.4);y=bankH(x,z);if(x>54&&x<84&&z<0)continue;var r=ST.put('rock'+i%3);r.position.set(x,y-.25,z);r.rotation.y=i*1.7;r.scale.setScalar(.7+K.hash(i,43)*1.5);scene.add(r)}OD.forest('grass',B,{sway:.02,shadow:false})})();
""")
p.cut("function flagpole(x,z,c){","[[-1,'#fff3d6']","""var flags=[];
function flagpole(x,z,c){var g=new T.Group(),p=new T.Mesh(new T.CylinderGeometry(.1,.16,10,12),OD.stuff('timber',[1,3],'#b08a62',.9));p.position.y=5;p.castShadow=true;var f=new T.Mesh(new T.PlaneGeometry(3,1.8,16,6),new T.MeshStandardMaterial({color:K.C(c),side:T.DoubleSide,roughness:.8}));f.position.set(1.55,8.8,0);f.castShadow=true;flags.push(f);g.add(p,f);g.position.set(x,bankH(x,z)-.1,z);scene.add(g)}
(function(){function pl(n,x,y,z,ry,s){var e=ST.put(n);e.position.set(x,y,z);e.rotation.y=ry||0;e.scale.setScalar(s||1);scene.add(e);return e}
 pl('b_cabin',61,bankH(61,-33)-.2,-33,-.35,3.6);pl('b_cabin',77,bankH(77,-37)-.2,-37,-.7,3);pl('sdock',X1+12,.35,-18.5,Math.PI/2,1.35);pl('sdock',X1+21,.35,-18.5,Math.PI/2,1.35);
 ['k6','k5','k8','k1'].forEach(function(k,i){var u=ST.person('crew/'+k,2.1,{crowd:true});u.mood=i%2?'st':'cheer';u.g.position.set(X1+9.5+i*3.4,1.65,-17.6-i%2);u.g.rotation.y=-.5-i*.12;scene.add(u.g);fans.push(u)});
 """)
p.rep("scene.add(K.cyl(.45,.6,14,'#7a4d2a',X1+3,6,s[0]*20,8))","pl('fpole',X1+3,-1.5,s[0]*20.5)")
p.rep("new T.PlaneGeometry(40,3.7),new T.MeshStandardMaterial({map:t,side:T.DoubleSide})","new T.PlaneGeometry(40,3.7,40,4),new T.MeshStandardMaterial({map:t,side:T.DoubleSide,roughness:.85})")
p.rep("b.castShadow=true;scene.add(b);","b.castShadow=true;scene.add(b);(function(q){for(var i=0;i<q.count;i++){var u=q.getX(i)/20;q.setY(i,q.getY(i)-(1-u*u)*1.1);q.setZ(i,Math.sin(u*9)*.25)}})(b.geometry.attributes.position);b.geometry.computeVertexNormals();")
p.rep("flagpole(X1+7,-23-i*4.5,","flagpole(X1+2+i*1.5,-26-i*5,")
p.cut("scene.add(K.box(5,.5,44,'#9a6b41'","var buoys=[]","for(i=0;i<6;i++)pl('sdock',X0-8.6,0,-18+i*7.2)})();\n")
p.rep("/* finish camp and start dock */","/* finish camp and start dock */\nvar fans=[];")
p.rep("b.add(K.cyl(.5,.75,1.3,'#ffb629',0,.4,0,10),K.cyl(0,.5,.9,'#c43d1e',0,1.5,0,10));","b.add(ST.put('rbuoy'));b.userData.ph=i;")
p.cut("function canoe(col){","var boats=[],sprays=[]","""/* a canoe with a crew of two: the one in front paddles on the right, the one behind on the left */
var KIDS=['k1','k2','k3','k6','k5','k8','k7','k0'],crewN=0,LID=(function(){var s=new T.Shape(),i,u;for(i=0;i<=40;i++){u=i/20-1;s[i?'lineTo':'moveTo'](u*4.05,.93*Math.pow(Math.max(0,1-u*u*.998),.6))}for(i=40;i>=0;i--){u=i/20-1;s.lineTo(u*4.05,-.93*Math.pow(Math.max(0,1-u*u*.998),.6))}var g=new T.ShapeGeometry(s);g.rotateX(-Math.PI/2);return g})(),LM=new T.MeshBasicMaterial({colorWrite:false,side:T.DoubleSide});
function canoe(col){var g=new T.Group(),h=new T.Group(),dye=function(o){ST.dye(o,{team:col})};g.add(h);h.position.y=-.34;h.add(ST.put('canoe',dye));var l=new T.Mesh(LID,LM);l.position.y=.62;l.renderOrder=4;h.add(l);
 var w=new T.Mesh(new T.PlaneGeometry(13,6.4),new T.MeshBasicMaterial({map:WAKE,transparent:true,opacity:0,depthWrite:false}));w.rotation.x=-Math.PI/2;w.position.set(-3.4,.04,0);w.renderOrder=6;g.add(w);g.userData.wake=w;
 g.userData.crew=[1.6,-1.7].map(function(x,j){var u=ST.person('crew/'+KIDS[(crewN++)%8],2.05,{crowd:true}),pd=ST.put('paddle',dye);u.g.rotation.y=Math.PI/2;u.g.position.set(x,-.5,0);h.add(u.g);pd.children[0].rotation.y=Math.PI/2;pd.scale.setScalar(1.02);h.add(pd);return {u:u,pd:pd,h:h,x:x,side:j?-1:1,col:col,mood:'sit'}});return g}
var hA=new T.Vector3(),hB=new T.Vector3(),DN=new T.Vector3(0,-1,0),JK={};
/* put the paddle into both hands */
function hold(c){var p=c.u.p;c.pd.visible=!!p;if(!p)return;if(!c.ok){c.ok=1;c.h.updateMatrixWorld(true);p.bones.pelvis.getWorldPosition(hA);c.h.worldToLocal(hA);c.u.g.position.y+=.98-hA.y;c.u.g.position.x+=c.x-hA.x;p.meshes.forEach(function(m){if(/^j[lr]/.test(m.name)){if(!JK[c.col]){JK[c.col]=m.material.clone();JK[c.col].onBeforeCompile=m.material.onBeforeCompile;JK[c.col].customProgramCacheKey=m.material.customProgramCacheKey;JK[c.col].color=K.C(c.col)}m.material=JK[c.col]}})}
 c.h.updateMatrixWorld(true);var a=c.side>0?'l':'r',b=c.side>0?'r':'l';p.bones['middle_01_'+a].getWorldPosition(hA);p.bones['middle_01_'+b].getWorldPosition(hB);c.h.worldToLocal(hA);c.h.worldToLocal(hB);hB.sub(hA).normalize();c.pd.position.copy(hA).addScaledVector(hB,c.mood==='sit'?-.9:-.12);c.pd.quaternion.setFromUnitVectors(DN,hB)}
""")
p.cut("spg=new T.IcosahedronGeometry(.28,0)","for(i=0;i<90;i++)","spm=new T.SpriteMaterial({map:GLOW,color:0xf2fbff,transparent:true,opacity:.8,depthWrite:false});")
p.rep("var sp=new T.Mesh(spg,spm);","var sp=new T.Sprite(spm);sp.scale.setScalar(.35+K.hash(i,3)*.6);sp.renderOrder=7;")
p.cut("var rk=K.mesh(new T.DodecahedronGeometry","rocks.position.y=-3;","var rk=ST.put('rock'+i%3);rk.position.set(X0+8+K.hash(i,2)*82,-.3,(i%2?1:-1)*(HALF-2.4+K.hash(i,3)*2.4));rk.rotation.y=i*2;rk.scale.setScalar(1.5+K.hash(i,1)*1.6);rocks.add(rk)}")
p.rep("boats.forEach(function(b){scene.remove(b.g)});boats=[];","boats.forEach(function(b){b.g.userData.crew.forEach(function(c){ST.leave(c.u)});scene.remove(b.g)});boats=[];crewN=0;")
p.rep("water.material.uniforms.t.value=time;","")
p.rep("b.g.userData.arms.forEach(function(a,k){a.rotation.z=RM?0:Math.sin(time*(mv?9:1.4)+k*.25+b.ph)*(mv?.75:.18)});","b.g.userData.wake.material.opacity+=((mv?.75:0)-b.g.userData.wake.material.opacity)*Math.min(1,dt*3);var won=S&&S.done&&leaders(S.pos).indexOf(i)>=0;b.g.userData.crew.forEach(function(c){var k=(time*1.15+b.ph*.13)%1;c.mood=mv&&!RM?(c.side>0?'p':'q')+(k<.45?'a':'b'):'sit';c.u.mood=c.mood});")
p.rep("R.render(scene,cam);boats.forEach(","ST.tick(dt,RM?0:time);boats.forEach(function(b){b.g.userData.crew.forEach(hold)});fans.forEach(function(u,i){var h=S&&(S.moving||S.done);u.mood=h&&(RM||Math.sin(time*3+i*1.7)>-.3)?'cheer':'st'});if(!RM){flags.forEach(function(f,n){var q=f.geometry.attributes.position;for(var i=0;i<q.count;i++){var x=q.getX(i)+1.5;q.setZ(i,Math.sin(x*2.1-time*4+n)*.16*x)}q.needsUpdate=true;f.geometry.computeVertexNormals()});buoys.forEach(function(b,i){b.forEach(function(q,j){q.position.y=Math.sin(time*1.7+i*2+j)*.12;q.rotation.z=Math.sin(time*1.3+i+j)*.12})})}snap=false;if(!skip)R.render(scene,cam);boats.forEach(")
p.rep("var last=0,time=0,zoom=0","var skip=false,last=0,time=0,zoom=0")
p.rep("zoom+=(mv-zoom)*Math.min(1,dt*1.8)","zoom+=(mv-zoom)*(snap?1:Math.min(1,dt*1.8))")
p.rep("window.__river={","window.__river=X3.test;var api={")
p.rep("frame(.05)}};","frame(.05)},jump:function(t){skip=true;for(var i=0;i<t*20;i++)frame(.05);skip=false},snap:function(){snap=true}};Object.defineProperties(X3.test,Object.getOwnPropertyDescriptors(api));ST.go([built]);")
p.rep("Math.min(1.35,","Math.min(2.05,")
p.rep("z=1-zoom*.34","z=1-zoom*.46")
p.rep("Math.max(-26,","Math.max(-19,")
p.save()
