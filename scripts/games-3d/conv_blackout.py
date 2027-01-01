from cv import *
p=Page('blackout','grid')
p.rep("<script src=\"../../assets/games/3d/stage.js\"></script>","<script src=\"../../assets/games/3d/stage.js\"></script><script src=\"../../assets/games/3d/outdoor.js\"></script>")
p.cut("scene.fog=new T.Fog(K.C('#101a3a')","/* northern lights */","""var ST=Stage(X,{dir:'grid',say:'The snow is falling',scale:1,back:'#0a1022',exposure:1.05,fog:['#16213f',60,330],key:{color:'#cfdcff',i:.9,at:[-26,38,20],to:[0,0,-1],box:33,boy:22,near:10,far:110}}),OD=Outdoor(X,ST),moon=ST.key,sky=OD.sky('night','winter',{yaw:.5,yaw2:.45,light:.5,tint:'#8fb4ff'}).material,GM={};
var bt0=ST.build({env:'sky/winter.hdr',big:false,props:false,loose:true,lk:1.05,sky:true});
var built=Promise.all([bt0,ST.file('squirrel/loose')]);
""")
p.rep("[[0,62,-210,330,74,0],[60,74,-240,300,60,.22]]","[[0,92,-300,470,96,0],[90,104,-340,420,80,.22]]")
p.cut("function gy(x,z){","var YARD=[];","""function gy(x,z){var o=Math.max(Math.abs(x)-15,Math.abs(z)-11,0),h=(K.fbm(x*.05+3,z*.05)-.35)*Math.min(1,o/22)*9+(K.noise(x*.7,z*.7)-.5)*.06;if(z<-70)h+=Math.min(1,(-z-70)/110)*(K.ridge(x*.0085+2,z*.0085)*74+K.ridge(x*.03,z*.03)*14);return h-lane(x,z)*.07}
function lane(x,z){if(Math.abs(x)>13.2||Math.abs(z)>9.2)return 0;var a=Math.abs(x/SP-Math.round(x/SP))*SP,b=Math.abs(z/SP-Math.round(z/SP))*SP,d=Math.min(a,b);return Math.max(0,1-Math.pow(d/.72,6))}
var near=OD.land({key:'a',w:96,d:66,x:0,z:4,nx:300,nz:200,h:gy,tex:[['snow',5.5],['snow_field_aerial',4,'#dfe6f2'],['rock_face_03',9,'#70788c']],mix:function(x,z){return [lane(x,z)*.8,0,1]},rock:[.34,.5],bump:1.1,edge:.3,rough:.8}),
 far=OD.land({key:'b',w:620,d:330,x:0,z:-165,nx:230,nz:130,h:function(x,z){var e=Math.max(0,Math.min(1,(Math.min(48-Math.abs(x),z+29))/5));return gy(x,z)-e*1.2},tex:[['snow',16],['rock_face_03',34,'#7c86a0']],rock:[.3,.46],bump:1.3,rough:.85});
OD.land({key:'c',w:500,d:60,x:0,z:60,nx:80,nz:16,h:function(x,z){return gy(x,z)-(z<38&&Math.abs(x)<50?.8:0)},tex:[['snow',14]],rough:.85});
(function(){var L=[],M=[];for(var i=0;i<9000&&L.length<900;i++){var x=(K.hash(i,1)-.5)*300,z=24-Math.pow(K.hash(i,2),.75)*190;if(Math.abs(x)<17&&Math.abs(z)<13.5)continue;if(z>10&&Math.abs(x)<34)continue;if(K.noise(x*.045+5,z*.045)<.46)continue;var y=gy(x,z);if(y>34)continue;(i%5?L:M).push({x:x,y:y-.1,z:z,s:3.2+K.hash(i,3)*3.6,c:'#ffffff'})}OD.forest('fir',L.map(function(t){t.c='#93bfa0';return t}),{snow:.42,light:1.7,sway:.006});OD.forest('pine',M.map(function(t){t.c='#93bfa0';return t}),{snow:.5,light:1.6,cover:.3,sway:.006})})();
var trees=null;
""")
p.cut("(function(){var car=function(c)","/* poles */","""(function(){function place(n,x,z,ry,sc){var m=ST.put(n);m.position.set(x,.0,z);m.rotation.y=ry;m.scale.setScalar(sc||1);scene.add(m);YARD.push(m)}
 var TR=[];for(var i=0;i<GW-1;i++)for(var j=0;j<GH-1;j++){if(i===3)continue;var x=(i-2.5)*SP,z=(j-1.5)*SP,h=K.hash(i*3+1,j*7+2),q=(K.hash(i,j+9)-.5)*.7;if(h<.24)place('car',x+q,z+.5,h*9);else if(h<.36)place('man',x+q,z+q,q);else if(h<.6)place('drift',x+q,z,h*20);else if(h<.86){var t=OD.forest('fir',[{x:0,y:0,z:0,s:1,v:(i+j)%4,c:'#93bfa0'}],{snow:.42,light:1.7,sway:.006,par:new T.Group()}).parent;t.position.set(x+q,-.05,z+q*.6);t.scale.setScalar(2.1+h*.9);scene.add(t);YARD.push(t)}}})();
""")
p.cut("(function(){var g=K.merge([[new T.CylinderGeometry(.09,.13,2.2,6)","/* river, shown","(function(){var L=[];for(var i=0;i<GW*GH;i++){var o=new T.Object3D();o.position.set((i%GW-3)*SP,-.05,(Math.floor(i/GW)-2)*SP);L.push(o)}ST.many('pole',L,scene)})();\n")
p.cut("var river=new T.Group();(function(){","/* snowfall */","""var river=new T.Group();(function(){var w=ST.water(3,66,{color:'#0c2230',scale:5,h:.35,env:5,vx:.0,vz:.09,rough:.12});w.position.set(2,.07,-9);river.add(w);function side(s){var g=new T.PlaneGeometry(1,66,8,150),a=g.attributes.position;g.rotateX(-PI2);for(var i=0;i<a.count;i++){var u=a.getX(i)+.5,z=a.getZ(i)-9,k=(K.noise(z*.8,s*3)-.5)*.5+(K.noise(z*2.3,s*7)-.5)*.2;a.setXYZ(i,2+s*(.95+k*(1-u)+u*.95),.02+Math.sin(Math.min(1,u*1.35)*PI2*1.0)*.2*(1-Math.pow(u,3)*.97),z)}g.computeVertexNormals();if(s<0){var ix=g.index.array;for(i=0;i<ix.length;i+=3){var t=ix[i];ix[i]=ix[i+1];ix[i+1]=t}g.computeVertexNormals()}g.setAttribute('mx',new T.BufferAttribute(new Float32Array(a.count*3),3));var m=new T.Mesh(g,near.material);m.receiveShadow=m.castShadow=true;river.add(m)}side(1);side(-1);scene.add(river)})();
""")
p.rep("/* ---- Scene: a prairie town","var PI2=Math.PI/2;\n/* ---- Scene: a prairie town")
p.rep("size:.11,transparent:true,opacity:.75","size:.16,map:X.glowTex(),depthWrite:false,transparent:true,opacity:.9")
p.cut("var BX=function(w,h,d)","var sq=null;/* the squirrel */","""function building(t){var g=new T.Group(),wm=[];g.add(ST.put('b_'+t,function(o){o.traverse(function(q){if(q.isMesh&&/^win/.test(q.material.name)){var s=q.material,m=s.clone();m.userData=s.userData;m.onBeforeCompile=s.onBeforeCompile;m.customProgramCacheKey=s.customProgramCacheKey;m._k=s._k;q.material=m;m.color.setRGB(.012,.016,.03);m.roughness=.08;m.emissive.setRGB(1,1,1);m.emissiveIntensity=0;m.envMapIntensity=.7;wm.push(m)}})}));
 var fl=X.pool('#d9772a',8);fl.position.set(0,.12,1.5);g.add(fl);var ha=X.glow('#ffa850',6,0);ha.position.set(0,1,1.2);g.add(ha);g.userData={wm:wm,fl:fl,ha:ha,v:0,t:0,id:t};return g}
/* power sources */
function plant(t){var g=new T.Group();if(t==='none')t='gas';g.add(ST.put('p_'+t));if(t==='wind'){var r=ST.put('p_rot');r.position.set(0,5.05,.62);g.add(r);g.userData.rot=r}return g}
""")
p.cut("(function(){sq=new T.Group();var f=","var bits=","(function(){sq=new T.Group();ST.file('squirrel/loose').then(function(g){var o=g.scene.children[0];Real3D.baked(o,{cast:true,direct:1,k:1.1,sky:true});sq.add(o)});sq.visible=false;sq.scale.setScalar(1.45);scene.add(sq)})();\n")
p.rep("new T.MeshStandardMaterial({color:K.C('#6d7ba5'),roughness:.6})","new T.MeshStandardMaterial({color:K.C('#23272f'),roughness:.45})")
p.rep("new T.TubeGeometry(c,10,.085,6)","new T.TubeGeometry(c,20,.055,10)")
p.rep("new T.TubeGeometry(new T.QuadraticBezierCurve3(q,k,e),6,.06,5)","new T.TubeGeometry(new T.QuadraticBezierCurve3(q,k,e),12,.04,8)")
p.cut("g.add(K.box(1.5,.24,.9,'#33457a',0,1.5,0))","if(c.a[0]===c.b[0])g.rotation.y=-Math.PI/2;","g.add(ST.put('switch'));var arm=ST.put('lever');arm.position.set(-.6,1.76,0);g.add(arm);")
p.cut(" if(m==='copper')o.add(tube(","o.position.y=PH;"," o.add(ST.put('g_'+m));")
p.rep("new T.TorusGeometry(.62,.09,8,28)","new T.TorusGeometry(.62,.06,16,64)")
p.cut("var N0=[","function tick(","var FG=[K.C('#16213f'),K.C('#c3ccd8')],MC=[K.C('#b9cbff'),K.C('#fff1dc')],dv=0;\n")
p.cut("['a','b','c'].forEach(function(k,i){sky.material","au.uniforms.t.value","ST.tick(dt,RM?0:t);sky.uniforms.k.value=dv;sky.uniforms.l.value=.5+dv*.5;scene.fog.color.copy(FG[0]).lerp(FG[1],dv);moon.color.copy(MC[0]).lerp(MC[1],dv);moon.intensity=.44+dv*1.16;ENV(.085+dv*.7);")
p.rep("au.uniforms.o.value=1-dv;scene.userData.stars.material.opacity=.8*(1-dv);river.userData.w.material.uniforms.t.value=RM?0:t*.4;","au.uniforms.o.value=(1-dv)*.8;")
p.cut("u.wm.color.copy(WINC[0])","u.fl.material.opacity","u.wm.forEach(function(m){m.emissiveIntensity=Math.pow(v,.9)*1.9*f});")
p.rep("function tick(dt,t){","/* night and day change how much sky light reaches everything */\nvar envM=null,envV=-1;function ENV(v){if(!ST.ready)return;if(!envM||envM.n!==scene.children.length){envM=[];envM.n=scene.children.length;var seen={};scene.traverse(function(o){if(o.isMesh&&o.material&&o.material.envMapIntensity!=null&&!seen[o.material.uuid]){seen[o.material.uuid]=1;var m=o.material;if(m.userData.e0==null)m.userData.e0=m.envMapIntensity;envM.push(m)}});envV=-1}if(Math.abs(envV-v)<.002)return;envV=v;envM.forEach(function(m){m.envMapIntensity=m.userData.e0*v})}\nfunction tick(dt,t){")
p.rep("X.start();","X.start();ST.go([built]);") if "X.start();" in p.s else print('NO START')
p.rep('u.fl.material.opacity=v*v*.8*','u.fl.material.opacity=v*v*.5*')
p.rep('u.ha.material.opacity=v*v*.42*','u.ha.material.opacity=v*v*.3*')
p.save()
