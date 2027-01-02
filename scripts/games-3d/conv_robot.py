from cv import *
p=Page('rescue-robot','robot')
p.cut("X.sky=K.sky(","/* fireflies */","""var ST=Stage(X,{dir:'robot',say:'Lowering the lamps into the cave',scale:1,back:'#0a0812',exposure:1.45,glow:1.7,fog:['#1a1440',55,140],key:{color:'#ffe6c4',i:.95,at:[-15,34,15],to:[0,0,-.5],angle:.64,near:14,far:62}}),HP=PI/2,CY=function(a,b,h,n,o){return new T.CylinderGeometry(a,b,h,n,1,!!o)};
var rim=new T.DirectionalLight(K.C('#6fe8ff'),.5);rim.position.set(14,8,-16);scene.add(rim);
var river=ST.water(120,110,{color:'#0c5563',scale:13,h:.4,env:1.1,rough:.33,vx:.05,vz:.012});river.position.y=-9;scene.add(river);
var built=ST.build({big:false,props:true,loose:true,pk:.85,see:.62,lk:.75,each:function(m){if(/^cry/.test(m.name))ST.crystal(m,m.name==='cryC'?'#2fd3c6':'#e8539c',2.1);else if(m.name==='lampw'){m.emissive=K.C('#fff0c4');m.emissiveIntensity=2.5}else if(m.name==='deck'){m.emissive=K.C('#2fd0b4');m.emissiveIntensity=.35}else if(m.name==='btn'){m.emissive=K.C('#ffae12');m.emissiveIntensity=.5}else if(m.name==='lampr'){m.emissive=K.C('#ff2a2a');m.emissiveIntensity=.8}else if(/^slab/.test(m.name))m.color.multiplyScalar(.62);if(m.side===T.DoubleSide&&m.name==='rock')m.side=T.FrontSide;}});
""")
p.cut("var BOT=new T.Group()","var lampS=","""var BOT=new T.Group(),bt=face(),arm=new T.Group(),head=new T.Group(),seats=[],treads=[],links=[];(function(){/* faces +x */
 BOT.add(ST.put('body'));[-.52,.52].forEach(function(z){var t=ST.put('track'),L=[];t.position.z=z;BOT.add(t);for(var i=0;i<24;i++){var c=new T.Object3D();c.position.z=z;L.push(c)}treads.push(L);links.push(ST.many('link',L,BOT))});
 head.add(ST.put('head'));var f=new T.Mesh(new T.PlaneGeometry(.68,.42),new T.MeshBasicMaterial({map:bt,toneMapped:false}));f.rotation.y=HP;f.position.set(.332,.02,0);head.add(f);head.position.set(.22,1.32,0);BOT.add(head);arm.add(ST.put('arm'));arm.position.set(.45,.66,0);BOT.add(arm);
 [-.17,.17].forEach(function(z){var l=X.glow('#ffe7b0',.55,.55);l.position.set(.76,.68,z);BOT.add(l)});scene.add(BOT)})();
""")
p.rep("x.fillRect(0,0,128,80);x.fillStyle=x.strokeStyle","x.fillRect(0,0,128,80);x.fillStyle=x.strokeStyle")
p.cut("var OC=[","/* ---- the board, built from a map ---- */","""function person(i){var g=new T.Group(),u=ST.person('folk/h'+(i%6),.95,{crowd:true}),gl=X.glow('#ffe9ae',.7,.55);u.g.rotation.y=HP;g.add(u.g);gl.position.set(.22,1.63,0);g.add(gl);g.userData={u:u,ph:i*1.3};g.scale.setScalar(1.22);return g}
function gone(g){if(g.userData.u)ST.leave(g.userData.u)}
""")
p.rep("function build(m,ar){while(BD.children.length)BD.remove(BD.children[0]);","function build(m,ar){ppl.forEach(function(g){gone(g);if(g.parent)g.parent.remove(g)});while(BD.children.length)BD.remove(BD.children[0]);")
p.cut("var B=[],W=[],h=K.hash","  if(c==='b'){","""var h=K.hash,TL=[[],[],[],[]],WL=[[],[],[],[]];
 for(var y=0;y<m.h;y++)for(var x=0;x<m.w;x++){var c=m.t[y][x],a=px(x),b=pz(y);if(c===' ')continue;var o3=new T.Object3D();o3.position.set(a,0,b);
  if(c==='#'){o3.rotation.y=Math.floor(h(x,y+3)*4)*HP;WL[(x*5+y*3)%4].push(o3);if(h(x+3,y+5)>.68){var cr=ST.put(h(x,y+2)>.5?'cryA':'cryB');cr.position.set(a+(h(y,x)-.5)*.6,.75,b+.55);cr.rotation.set(.35,h(x,y)*6,0,'XYZ');cr.scale.setScalar(.95+h(y,x+4)*.4);BD.add(cr)}continue}
  o3.rotation.y=Math.floor(h(x,y)*4)*HP;TL[ar?(x+y)%2?3:(x+y*2)%3:(x*5+y*3)%3].push(o3);
""")
p.cut("butn=new T.Group();butn.add(","}\n  if(c==='g')","butn=new T.Group();butn.add(ST.put('plate'));var tp=ST.put('knob');tp.position.y=.2;butn.add(tp);butn.userData={tp:tp};butn.position.set(a,0,b);BD.add(butn)")
p.cut("var g=new T.Group(),P=[[CB(.3,2.1,.3)","g.userData={br:br,o:0}","var g=new T.Group(),br=ST.put('bars');g.add(ST.put('gate'));g.add(br);")
p.cut("lift=new T.Group();lift.add(K.box(","lift.position.set(px(m.x[0])","lift=ST.put('lift');")
p.cut(" [B,W].forEach(function(q)"," m.ppl.forEach("," TL.forEach(function(L,i){if(L.length)ST.many('tile'+i,L,BD)});WL.forEach(function(L,i){if(L.length)ST.many('wall'+i,L,BD)});\n")
p.rep("river.material.uniforms.t.value=X.RM?3:t;","ST.tick(dt,X.RM?0:t);")
p.rep("u=((i/9+roll*.33)%1+1)%1","u=((i/24+roll*.33)%1+1)%1")
p.cut(" ppl.forEach(function(g){var u=g.userData;if(X.RM)return;"," gate.forEach("," links.forEach(function(l){l.sync()});ppl.forEach(function(g){var u=g.userData;u.u.mood=u.on?S&&(S.view==='up'||S.view==='won')?'ride':'ride':S&&S.view==='won'?'joy':Math.sin(t*.8+u.ph*2)>.1?'wave':'ask'});\n")
p.rep("function seat(i){return new T.Vector3(-.4+(i>1?-.3:.06)+(i>3?.1:0),1.12+(i>3?.5:0),i%2?.25:-.25)}","function seat(i){return new T.Vector3(-.22-(i>1?.28:0)+(i>3?.14:0),.42+(i>3?.42:0),i%2?.21:-.21)}")
p.rep("a.w.scale.setScalar(.72)","a.w.scale.setScalar(.7)");p.rep("setScalar(1.22-.5*e)","setScalar(1.22-.52*e)")
p.rep("new T.ExtrudeGeometry(s,{depth:.16,bevelEnabled:false}),K.mat('#ffd23d',{emissive:0xffb000,emissiveIntensity:.5})","new T.ExtrudeGeometry(s,{depth:.1,bevelEnabled:true,bevelThickness:.05,bevelSize:.05,bevelSegments:3}),new T.MeshStandardMaterial({color:K.C('#ffc53a'),metalness:.9,roughness:.25,envMapIntensity:3,emissive:K.C('#ff9d00'),emissiveIntensity:.25})")
p.rep("K.cyl(.05,.05,1.9,'#fff1dd',0,.95,0,6)","K.cyl(.035,.035,1.9,'#e9e2d2',0,.95,0,16)")
p.rep("f=new T.Mesh(new T.ShapeGeometry(s),new T.MeshBasicMaterial({color:new T.Color(COL[i]).convertSRGBToLinear(),side:T.DoubleSide,toneMapped:false}))","f=(function(){var q=new T.PlaneGeometry(1,.64,12,6),a=q.attributes.position;for(var j=0;j<a.count;j++){var u=a.getX(j)+.5;a.setXYZ(j,u,(a.getY(j))*(1-u*.9)-.32,Math.sin(u*6)*.07*u)}q.computeVertexNormals();return new T.Mesh(q,Real3D.stuff('linen',COL[i]))})()")
p.rep("X.start();Object","X.start();ST.go([built,ST.file('folk/h0'),ST.file('folk/h1')]);Object")
p.rep("BOT.rotation.y=-1.25;bt.set('happy')}","BOT.rotation.y=-1.25;bt.set('happy');[[6,-.1,-.1],[4,.1,-.5],[7,.7,-.2]].forEach(function(q,i){if(ppl[i]){ppl[i].position.set(px(q[0])+q[1],0,pz(2)+q[2]);ppl[i].rotation.y=-1.2+i*.25}})}")
p.save()
