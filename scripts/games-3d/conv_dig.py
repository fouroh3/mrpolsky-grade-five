from cv import *
p=Page('badlands-dig','dig')
p.rep('<script src="../../assets/games/3d/stage.js"></script>','<script src="../../assets/games/3d/stage.js"></script><script src="../../assets/games/3d/outdoor.js"></script>')
p.cut("scene.fog=new T.Fog(K.C('#f0c49a'),110,420);","/* badlands: striped hills","""var X3={scene:scene,cam:cam,R:R,cv:cv,RM:RM,test:{},snap:function(){snap=true}},ST=Stage(X3,{dir:'dig',say:'Setting up camp',scale:1,back:'#e6cfb0',exposure:1.1,fog:['#dcc9b2',90,420],key:{color:'#ffeaca',i:1.7,at:[-34,58,24],to:[0,0,0],box:46,boy:40,near:5,far:200}}),OD=Outdoor(X3,ST),RL=window.Real3D,sun=ST.key,sky=OD.sky('clear','sunset',{yaw:.15,yaw2:.42,light:1.02,haze:'#dcc9b2',hazeAmount:.6});
var built=ST.build({env:'sky/desert.hdr',big:false,props:false,loose:true,lk:1.05,sky:true});
var lamp=new T.PointLight(K.C('#ffb45c'),0,90,1.6);lamp.position.set(0,17,10);scene.add(lamp);
""")
p.cut("var ST=['#8f4a30'","function hill(x,z)","var TW=8,TD=6.3,W2=20,D2=TD*2;\n")
p.cut("(function(){var P=[],s=3;","/* rocks: one layered block","""var GR=[['sand_03',9,'#c9b499'],['sand_01',6,'#cdb496'],['rock_face_03',9,'#c4b4a2']];GR.forEach(function(t){RL.tex(ST.at+'ground/'+t[0]+'.webp');RL.tex(ST.at+'ground/'+t[0]+'-n.webp',1)});
function put(n,x,z,ry,s,y,par){var g=ST.put(n);g.position.set(x,y==null?high(x,z):y,z);g.rotation.y=ry||0;g.scale.setScalar(s||1);(par||scene).add(g);return g}
/* rain has cut gullies into the hills; the ground near the dig is flat */
/* every hoodoo stands on its own level spot */
var HOO=[[-30,-24,1.5,0],[-24.5,-29,1,1],[29,-26,1.35,2],[34,-19,.95,1],[-35,-14,.9,0]];
function high(x,z){var y=high0(x,z);HOO.forEach(function(h){var d=Math.hypot(x-h[0],z-h[1])/h[2];if(d>6)return;if(h[4]==null)h[4]=high0(h[0],h[1]);var k=Math.max(0,Math.min(1,(6-d)/2.8));y+=(h[4]-y)*k*k*(3-2*k)});return y}
function high0(x,z){var y=hill(x,z),k=Math.min(1,y/9);if(y<=0)return y+(K.fbm(x*.3,z*.3)-.5)*.1;var g=Math.abs(K.noise(x*.16+y*.02,z*.16)-.5)*2;return y-k*(1-Math.min(1,g*3.2))*2.6+(K.fbm(x*.3,z*.3)-.5)*(.1+k*2.4)}
function pit(x,z){var o=Math.max(Math.abs(x)-W2,Math.abs(z)-D2)+(K.noise(x*.7,z*.7)-.5)*.5,t=Math.max(0,Math.min(1,(o+.05)/.8));t=t*t*(3-2*t);return (-1.02+(K.fbm(x*.5,z*.5)-.5)*.16)*(1-t)+t*(high(x,z)+.05+.16*Math.exp(-Math.pow((o-1.3)/.7,2)))}
(function(){var mix=function(x,z,y){return [Math.max(0,Math.min(1,1.5-Math.hypot(Math.max(0,Math.abs(x)-W2-4),Math.max(0,Math.abs(z)-D2-4))/5)),0,1]},L={tex:GR,strata:2.3,rock:[.16,.34],bump:1.3,edge:.7,cast:true,mix:mix};
 OD.land(Object.assign({key:'a',w:320,d:236,x:0,z:-44,nx:250,nz:190,h:function(x,z){var i=Math.min(W2+3.2-Math.abs(x),D2+3.2-Math.abs(z));return high(x,z)-(i>0?Math.min(3,i*1.5):0)}},L));OD.land(Object.assign({key:'a',w:W2*2+10,d:D2*2+10,nx:190,nz:130,h:pit},L));
 HOO.forEach(function(p,i){put('hoo'+p[3],p[0],p[1],i*2,p[2]*.95,high(p[0],p[1])+.3)});
 var S=[],W=[];for(var i=0;i<420;i++){var x=(K.hash(i,1)-.5)*150,z=-70+K.hash(i,2)*112;if(Math.abs(x)<W2+3&&Math.abs(z)<D2+3)continue;var y=high(x,z),sl=Math.abs(high(x+1,z)-y)+Math.abs(high(x,z+1)-y);if(sl>1.1)continue;var near=Math.abs(x)<30&&Math.abs(z)<19;if(i%4)W.push({x:x,y:y-.06,z:z,s:.6+K.hash(i,3)*.8,c:'#cdb884'});else if(!near)S.push({x:x,y:y-.1,z:z,s:1.1+K.hash(i,3)*1.3,c:'#a9ad84'})}OD.forest('shrub',S,{sway:.01});OD.forest('grass',W,{sway:.02,shadow:false});
 var C=[];for(i=0;i<110;i++){x=(K.hash(i,11)-.5)*84;z=-30+K.hash(i,12)*52;if(Math.abs(x)<W2+1.3&&Math.abs(z)<D2+1.3)continue;var o=new T.Object3D(),q=.25+Math.pow(K.hash(i,13),3)*1.9;o.position.set(x,high(x,z)+q*.1,z);o.rotation.set(i,i*2,i*3);o.scale.setScalar(q);C.push(o)}[0,1,2].forEach(function(k){ST.many('chip'+k,C.filter(function(_,i){return i%3===k}),scene)});
 /* camp */
 put('tent',-30.5,.5,-.55,1.25);put('crates',27.2,-3.2,-.25,1.1);put('table',28,7.2,-1.35,1.05);put('tools',23.6,9.6,-.5,1.05);put('bucket',-23.6,8.6,.6,1);put('bucket',23,-9.8,2.4,1);put('tools',-24.6,-9.2,.4,1);
 var R1=new T.MeshStandardMaterial({color:K.C('#e9dfc4'),roughness:.9}),P=[],x0=W2+.95,z0=D2+.95,j;for(j=0;j<=5;j++)P.push([-x0+j*x0*.4,-z0]);for(j=1;j<=4;j++)P.push([x0,-z0+j*z0/2]);for(j=1;j<=5;j++)P.push([x0-j*x0*.4,z0]);for(j=1;j<4;j++)P.push([-x0,z0-j*z0/2]);P.forEach(function(a,i){put('stake',a[0],a[1],i,.85,high(a[0],a[1]));var b=P[(i+1)%P.length],A=new T.Vector3(a[0],high(a[0],a[1])+1.22,a[1]),B=new T.Vector3(b[0],high(b[0],b[1])+1.22,b[1]),M=A.clone().lerp(B,.5);M.y-=.14;var m=new T.Mesh(new T.TubeGeometry(new T.QuadraticBezierCurve3(A,M,B),8,.035,5),R1);m.castShadow=true;scene.add(m)})})();
/* ---- The skeleton: one bone set, lying on its side ---- */
var BONE=[],bones=ST.put('bones',function(g){g.traverse(function(o){if(o.isMesh){o.material.emissive=K.C('#f3c987');o.material.emissiveIntensity=0;BONE.push(o.material)}})});scene.add(bones);
/* the crew: [who, x, z, turn, size, pose, pose when a bone turns up] */
var CREW=[['dig/d0',-23.1,2.2,1.5,2.9,'k'],['dig/d1',22.9,-4.6,-1.25,2.95,'point'],['dig/d2',23.2,4.1,-1.75,2.85,'hips'],['dig/d3',-23,-5.8,1.2,2.9,'sit'],['kids/k3',-22.9,-2.3,1.45,2.9,'sit'],['kids/k7',22.9,-.6,-1.6,2.9,'sit']].map(function(c,i){var u=ST.person(c[0],c[4],{crowd:true});u.k=c[5];u.i=i;u.g.position.set(c[1],high(c[1],c[2])+(c[5]==='k'?-1.28:0)+.05,c[2]);u.g.rotation.y=c[3];scene.add(u.g);return u}),joy=0;
function act(){CREW.forEach(function(u){var w=time*.5+u.i*2.1;u.mood=joy>0?(u.k==='k'?'kj':'joy'):u.k==='k'?(Math.sin(time*5)>0?'ka':'kb'):u.i>3?'sit':Math.sin(w)>.1?u.k:'sit'})}
function puff(s){var c=document.createElement('canvas');c.width=c.height=128;var x=c.getContext('2d');for(var i=0;i<60;i++){var a=K.hash(i,s)*6.28,r=Math.sqrt(K.hash(i,s+1))*34,X=64+Math.cos(a)*r,Y=64+Math.sin(a)*r,q=12+K.hash(i,s+2)*18,g=x.createRadialGradient(X,Y,0,X,Y,q);g.addColorStop(0,'rgba(255,255,255,.16)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128)}return new T.CanvasTexture(c)}
""")
p.cut("function mkRock(r,c){","function layRocks(){","""function mkRock(r,c){var h=HH[r],g=new T.Group(),y=-1+h,b=ST.put('k'+r+(r+c)%2);if((c+(r>>1))%2)b.rotation.y=Math.PI;g.add(b);
 var d=new T.Mesh(new T.PlaneGeometry(5.4,4.2),new T.MeshBasicMaterial({map:decal[r]||(decal[r]=valueTex(VAL[3-r])),transparent:true,depthWrite:false,toneMapped:false,fog:false}));d.rotation.x=-Math.PI/2;d.position.y=y+.2;d.renderOrder=2;g.add(d);g.position.set(-W2+TW*(c+.5),0,-D2+TD*(r+.5));g.userData={h:h,top:y,x:g.position.x,z:g.position.z,r:r,c:c,d:d};return g}
""")
p.rep("scene.add(q);rocks.push(q)}}","scene.add(q);rocks.push(q)}ST.redim()}")
p.cut("var chips=[]","function smash(g){","""var chips=[],i,q;for(i=0;i<70;i++){q=ST.put('chip'+i%3);q.visible=false;q.userData={v:new T.Vector3(),l:0};scene.add(q);chips.push(q)}
var dust=[],PUFF=puff(1);for(i=0;i<34;i++){q=new T.Sprite(new T.SpriteMaterial({map:PUFF,color:K.C('#d8b48c'),transparent:true,depthWrite:false,opacity:0,rotation:i}));q.visible=false;q.userData={v:new T.Vector3(),l:0};scene.add(q);dust.push(q)}
""")
p.rep("q.userData.l=1.8;q.scale.setScalar(4)","q.userData.l=1.8;q.scale.setScalar(3+Math.random()*4)")
p.rep("function smash(g){var u=g.userData;","function smash(g){var u=g.userData;joy=4;")
p.rep("sky.position.copy(P0);","")
p.rep("P1.set(Math.sin(an)*40+9,25,37);L1.set(9,4.5,-8)","P1.set(Math.sin(an)*40+8,17,37);L1.set(8,6.5,-10)")
p.cut("sun.position.set(-34-26*dusk","chips.forEach(function(q){var o","""sun.position.set(-34-26*dusk,58-44*d,24);sun.intensity=1.7-.85*d;sun.color.copy(cA.copy(SUN0).lerp(SUN1,d));ST.dim(.8-.45*d);lamp.intensity=Math.max(0,d-.45)*3.4;var u=sky.material.uniforms;u.k.value=Math.min(1,dusk*1.15);u.l.value=1.02-.45*d;scene.fog.color.copy(cA.copy(FOG0).lerp(FOG1,Math.min(1,d*1.2)));u.f.value.copy(scene.fog.color).convertLinearToSRGB();
 glow+=((view==='end'?.1+Math.sin(time*2)*.04:0)-glow)*Math.min(1,dt*2);BONE.forEach(function(m){m.emissiveIntensity=glow});joy=Math.max(0,joy-dt);if(view==='end')joy=Math.max(joy,.1);act();
 """)
p.rep("function mixc(o,a,b,t){o.copy(cA.set(a).lerp(cB.set(b),t))}","var SUN0=K.C('#ffeaca'),SUN1=K.C('#ff8a4a'),FOG0=K.C('#dcc9b2'),FOG1=K.C('#a5705c');")
p.rep("q.material.opacity=.6*Math.max(0,o.l/1.8)","q.material.rotation+=dt*.3;q.material.opacity=.55*Math.max(0,o.l/1.8)")
p.rep("if(!skip)R.render(scene,cam)","ST.tick(dt,RM?0:time);if(!skip)R.render(scene,cam)")
p.rep("window.__dig={","window.__dig=X3.test;var api={")
p.rep("skip=false}};","skip=false},dusk:function(d){dusk=d},look:function(p,l){goal=function(){P1.set(p[0],p[1],p[2]);L1.set(l[0],l[1],l[2])}},jump:function(s){skip=true;for(var i=0;i<s*20;i++)frame(.05);skip=false}};Object.defineProperties(X3.test,Object.getOwnPropertyDescriptors(api));ST.go([built]);")
p.save()
