from cv import *
p=Page('lighthouse','harbour')
p.rep("<script src=\"../../assets/games/3d/stage.js\"></script>","<script src=\"../../assets/games/3d/stage.js\"></script><script src=\"../../assets/games/3d/outdoor.js\"></script>")
p.cut("X.sky=K.sky(","var lamp=new T.SpotLight","""var ST=Stage(X,{dir:'harbour',say:'The storm is rolling in',scale:1,back:'#0c2a33',exposure:1.05,fog:['#12363f',80,250],key:{color:'#bfe0ee',i:.62,at:[-26,40,16],to:[0,0,-4],box:34,boy:27,near:6,far:120}}),OD=Outdoor(X,ST),moon=ST.key,sky=OD.sky('winter',null,{yaw:.3,light:.3,tint:'#86b9c4',haze:'#1b4a55',hazeAmount:.75}).material,hemi={intensity:0};
var built=ST.build({env:'sky/winter.hdr',big:false,props:false,loose:true,lk:1.05,sky:true,more:['town']}).then(function(r){[0,1,2].forEach(function(i){ST.loose['rock'+i].traverse(function(o){if(o.isMesh)o.material.color.copy(K.C(['#8d9a9b','#b9b6b2','#8fa09f'][i]))})});return r});
""")
p.rep("calm:{value:0}}","calm:{value:0},nm:{value:Real3D.tex(ST.at+'tex/water-n.webp',1)}}")
p.rep("uniform float t,bA,bI,gA,pA,tA,fl;","uniform sampler2D nm;uniform float t,bA,bI,gA,pA,tA,fl;")
p.cut("+'float k=n(p*vec2(.13,.3)","/* light on the water */","""+'float hbr=smoothstep(.2,1.4,p.y)*(1.-smoothstep(7.,9.,p.y));vec2 q0=p*.03,w1=texture2D(nm,q0+vec2(t*.011,t*.006)).xy-.5,w2=texture2D(nm,q0.yx*2.3+vec2(-t*.014,t*.009)).xy-.5,w3=texture2D(nm,q0*5.9+vec2(t*.03,-t*.021)).xy-.5;vec2 ww=(w1*1.3+w2*.62+w3*.22)*mix(1.,.35,hbr);vec3 N=normalize(vec3(ww.x*.6,1.,ww.y*.6)),E=normalize(cameraPosition-w);float fr=.03+.97*pow(1.-max(dot(N,E),0.),4.);vec3 Rf=reflect(-E,N);Rf.y=abs(Rf.y);vec3 sk=mix(vec3(.15,.36,.41),vec3(.05,.13,.16),smoothstep(0.,.75,Rf.y));float k=clamp(.45+ww.x*1.0-ww.y*.8,0.,1.);'
 +'vec3 c=mix(mix(vec3(.012,.07,.09),vec3(.03,.17,.19),k),sk,fr*.9);c+=vec3(.5,.66,.7)*pow(max(dot(Rf,normalize(vec3(-26.,40.,-16.))),0.),30.)*.16;float fo=texture2D(nm,q0*3.1+vec2(t*.02,0.)).z,cr=smoothstep(.12,.6,ww.x-ww.y*.6)*(1.-hbr);c+=vec3(.16,.3,.32)*cr*.4;'
 +'float sh=min(abs(p.y-.25),60.);c+=vec3(.5,.62,.63)*(1.-smoothstep(.0,.75,sh))*step(abs(p.x),22.6)*smoothstep(.38,.62,n(p*3.+t*.8)*.7+n(p*7.-t)*.3);'
 +'float mg=exp(-pow((p.x+15.+p.y*.25)/5.,2.))*smoothstep(-90.,-8.,p.y);c+=vec3(.4,.55,.56)*mg*smoothstep(.1,.5,k)*pow(k,3.)*.6;c+=vec3(.35,.5,.55)*fl*(.25+k);'
 """)
p.rep("*(.38+.55*k+.8*cr);'","*(.3+.75*k+.5*cr+.9*pow(max(dot(N,normalize(vec3(0.,7.4,0.)-w)),0.),6.)*k);'")
p.rep("c=mix(c,vec3(.075,.245,.285),f)","c=mix(c,vec3(.125,.305,.35),f)")
p.cut("(function(){var B=[],i,x,rk=function(s)","/* ---- the lighthouse ---- */","""(function(){var i,x,o,RL_=[[],[],[]],O=function(x,y,z,ry,sx,sy,sz){var o=new T.Object3D();o.position.set(x,y,z);o.rotation.y=ry||0;o.scale.set(sx,sy==null?sx:sy,sz==null?sx:sz);return o};
 for(i=0;i<150;i++){x=-22.6+i*.303;if(Math.abs(x)<1.5)continue;var s=.34+K.hash(i,1)*.42;RL_[i%3].push(O(x,-.12+K.hash(i,2)*.12,.18+(K.hash(i,3)-.5)*.5,i*2.3,s,s*.8))}
 for(i=0;i<34;i++){var a=i/34*6.283,q=.55+K.hash(i,7)*.5;RL_[i%3].push(O(Math.cos(a)*2.5,-.15,Math.sin(a)*1.7+1.1,i*1.7,q,q*.75))}for(i=0;i<16;i++){q=.5+K.hash(i,9)*.5;RL_[i%3].push(O(2.4+i%8*.42,-.15,i<8?.1:3.0,i,q,q*.8))}
 RL_.forEach(function(l,i){ST.many('rock'+i,l,scene)});
 var wl=[];for(i=0;i<9;i++)wl.push(O(-20+i*5,-.12,.8,i%2*Math.PI,1,.82,.85));for(i=0;i<32;i++)wl.push(O(-77.5+i*5,-.5,8.3,i%2*Math.PI,1,1.95,1));wl.push(O(3.5,-.1,1.7,0,.72,1.02,3.1));ST.many('wall',wl,scene);
 var h=function(x,z){return z<8.6?-1:1.0+Math.max(0,z-19)*.1*(K.fbm(x*.05,z*.05)*2)+Math.pow(Math.max(0,z-34)/20,1.5)*9*K.fbm(x*.03+2,z*.03)+(K.noise(x*.5,z*.5)-.5)*.12*Math.min(1,Math.max(0,z-11))};
 OD.land({key:'q',w:190,d:74,x:0,z:45,nx:190,nz:90,h:h,tex:[['leafy_grass',6,'#8fa08c'],['gravel',4,'#a8a49a'],['rock_face_03',9,'#8a9496']],mix:function(x,z){return [z<11.3+K.noise(x*.4,2)?1:0,0,1]},rock:[.4,.6],rough:.75});
 [-13,-4.5,5,13].forEach(function(px,i){var g=ST.put('pier');g.position.set(px,0,6.4);g.scale.set(1,1.15,1);scene.add(g);g=ST.put('traps');g.position.set(px+(i%2?1.6:-1.9),1,9.2);g.rotation.y=i;scene.add(g)});
 var nm=['house','bakery','cabin','house','library','cabin','house','school','bakery','cabin','house','library','cabin','house'];for(i=0;i<22;i++){var back=i%2;x=-43+i*4.1+K.hash(i,5);var z=back?16.2:13,g=ST.put('b_'+nm[(i*5+(i>10?3:0))%14]);g.position.set(x,.98,z);g.rotation.y=(back?0:Math.PI)+(K.hash(i,8)-.5)*.2;g.scale.setScalar(.92+K.hash(i,4)*.2);scene.add(g)}
 var L=[];for(i=0;i<1500&&L.length<330;i++){x=(K.hash(i,3)-.5)*180;z=18.6+K.hash(i,6)*50;if(Math.abs(x)<34&&z>27)continue;L.push({x:x,y:h(x,z)-.1,z:z,s:(Math.abs(x)<34?2.2:3.6)+K.hash(i,8)*1.8,c:'#b9cfc6'})}OD.forest('fir',L,{sway:.02,shadow:false});
 for(i=0;i<11;i++){var gl=X.glow('#ffc46a',2.4,.34);gl.position.set(-40+i*8.2,2.1,11.3);scene.add(gl)}})();
""")
p.cut("(function(){var B=[],y=.7,i,r=","/* the beam itself */","""(function(){LH.add(ST.put('tower'));LH.add(ST.put('lens')).children[1].position.y=7.4;var c=ST.put('b_cabin');c.position.set(3.55,.72,1.75);c.scale.setScalar(.74);LH.add(c);
 var gp=new T.Mesh(new T.CylinderGeometry(.865,.865,1.2,48,1,true),new T.MeshStandardMaterial({color:0xffffff,transparent:true,opacity:.1,roughness:.03,side:T.DoubleSide,depthWrite:false,envMapIntensity:3}));gp.position.y=7.43;LH.add(gp);
 lens=new T.Mesh(new T.CylinderGeometry(.4,.4,.98,32),new T.MeshBasicMaterial({color:0xfff0c0,toneMapped:false,transparent:true,opacity:.7}));lens.position.y=7.4;LH.add(lens);halo=X.glow('#ffd98a',9,.8);halo.position.y=7.4;LH.add(halo);scene.add(LH)})();
""")
p.rep("var bolt=new T.Line(new T.BufferGeometry(),new T.LineBasicMaterial({color:0xffffff,transparent:true,opacity:0,fog:false}))","var bolt=new T.Mesh(new T.BufferGeometry(),new T.MeshBasicMaterial({color:0xeaf6ff,transparent:true,opacity:0,fog:false,toneMapped:false}))")
p.rep("bolt.geometry.setFromPoints(q)","bolt.geometry.dispose();bolt.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(q,false,'catmullrom',0),60,.09,5)")
p.cut("function hull(L,W,H,c,st)","var SC=[","")
p.cut("var winM=new T.MeshBasicMaterial","var gl=X.glow('#ffd98a',4.2,.4)","function ship(i){var g=new T.Group(),col=SC[(i+Math.floor(i/6)*2)%6];g.add(ST.put('ship'+i%6,function(o){ST.dye(o,{team:col})}));")
p.cut("function crea(k){","var CN=[","""function crea(k){var op=0,mats=[],m=ST.put('sea'+k,function(g){if(k!==7)return;g.traverse(function(q){if(!q.isMesh)return;q.castShadow=false;q.material=q.material.clone();q.material.transparent=true;q.material.opacity=op;q.material.emissive=K.C('#4fd3bb');q.material.emissiveIntensity=.45;mats.push(q.material)})});m.rotation.y=[0,-.35,-.3,.2,-.4,-.9,-.5,-.25][k];m.scale.setScalar(k===7?1.25:k===5?1.15:1.1);if(k===7)m.material={get opacity(){return op},set opacity(v){op=v;mats.forEach(function(q){q.opacity=v})}};scene.add(m);return m}
""")
p.cut("var m=new T.Mesh(K.merge([[new T.IcosahedronGeometry(1,0),'#a9b9b5'","m.position.copy(P(r[0],r[1]))","var m=new T.Group(),a=ST.put('rock'+i%3),b=ST.put('rock'+(i+1)%3);a.scale.set(1.25,1.15,1.15);b.scale.setScalar(.7);b.position.set(.85,-.05,.5);m.add(a);m.add(b);")
p.cut("function buoy(c,s){","function mirror(","function buoy(c,s){var m=ST.put('buoy',function(o){ST.dye(o,{team:c})});m.scale.setScalar(s||1);return m}\n")
p.rep("hemi.intensity=.62+ff*1.6;","ST.tick(dt,X.RM?4:t);ST.dim(.34+ff*.9);sky.uniforms.l.value=.3+ff*.5;")
p.rep("X.start();","X.start();ST.go([built]);")
p.save()
