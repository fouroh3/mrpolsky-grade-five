from cv import *
p=Page('coast-to-coast','coast')
p.rep("<script src=\"../../assets/games/3d/stage.js\"></script>","<script src=\"../../assets/games/3d/stage.js\"></script><script src=\"../../assets/games/3d/outdoor.js\"></script>")
p.cut("var scene=new T.Scene(),cam=","/* ---- Terrain: chunks","""if(!R){noGL();return}
var scene=new T.Scene(),cam=new T.PerspectiveCamera(58,1,.5,1900),snap=false;
var X3={scene:scene,cam:cam,R:R,cv:cv,RM:RM,test:{},snap:function(){snap=true}},ST=Stage(X3,{dir:'coast',say:'Warming up the engine',scale:1,back:'#c5d8e6',exposure:1.08,fog:['#c5d8e6',170,540],key:{color:'#fff1d6',i:1.75,at:[70,95,36],to:[0,0,0],box:75,boy:90,near:1,far:330}}),OD=Outdoor(X3,ST),RL=window.Real3D,sun=ST.key,sky=OD.sky('clear','clouds',{yaw:.62,yaw2:.3,light:1.08,haze:'#c5d8e6',hazeAmount:.5});
var built=ST.build({env:'sky/clear.hdr',big:false,props:false,loose:true,lk:1.05,sky:true});
var water=ST.water(1100,1200,{color:'#1d5c6c',scale:16,h:.26,env:.85,rough:.09,vx:.02,vz:.05});water.position.y=0;scene.add(water);
var PUFF=(function(){var c=document.createElement('canvas');c.width=c.height=256;var x=c.getContext('2d');for(var i=0;i<60;i++){var a=i*2.4,r=Math.sqrt(i/60)*80,q=24+K.hash(i,3)*26,X=128+Math.cos(a)*r,Y=132+Math.sin(a)*r*.8,g=x.createRadialGradient(X,Y,0,X,Y,q),v=Math.round(Math.min(255,255-(Y-70)*.5+K.hash(i,5)*16));g.addColorStop(0,'rgba('+v+','+v+','+Math.min(255,v+4)+',.5)');g.addColorStop(1,'rgba('+v+','+v+','+v+',0)');x.fillStyle=g;x.fillRect(0,0,256,256)}return new T.CanvasTexture(c)})(),
 GLOW=(function(){var c=document.createElement('canvas');c.width=c.height=128;var x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.5)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)})();
""")
p.rep("var CH=64,CW=340,NX=56,NZ=12,NCH=9","var CH=64,CW=420,NX=96,NZ=22,NCH=10")
p.cut("var pal={};","/* landmarks */","""var tx=new T.Color(),chunks=[],tm=new T.Object3D(),DARK=K.C('#ffffff');
/* what grows or shows on each bit of ground: o = [dry share, snow share, rock share, tint r,g,b, rock r,g,b] */
function look(r,x,y,d,sl,o){var n=K.noise(x*.06+3,d*.06),u=K.noise(x*.02,d*.02+7);o[2]=1;o[6]=o[7]=o[8]=1;o[0]=o[1]=0;
 if(r===0){o[1]=sm(21,31,y+n*8-sl*14);o[3]=.36+n*.16;o[4]=.56+n*.14;o[5]=.42;o[6]=.44;o[7]=.53;o[8]=.68}
 else if(r===1){var f=Math.floor(K.hash(Math.floor((x+400)/30),Math.floor(d/38))*6),F=[[1,1.5,1.14,.1],[1,1.12,.84,.42],[0,.72,.86,.45],[0,.55,.78,.38],[1,1.5,1.16,.1],[1,.62,.47,.34]][f];if(y<.9)F=[0,.5,.68,.38];o[0]=F[0];o[3]=F[1];o[4]=F[2];o[5]=F[3];o[2]=0}
 else if(r===2){o[0]=u>.5?.55:0;o[3]=.72+n*.2;o[4]=.56;o[5]=.27;o[2]=1;o[6]=.86;o[7]=.7;o[8]=.67}
 else if(r===3){var s=Math.floor(K.hash(Math.floor(d/9),x<-60?2:1)*5),Q=[[0,.6,.84,.42],[0,.84,.92,.42],[1,1.02,.84,.38],[0,.46,.72,.36],[0,.66,.98,.36]][s];o[0]=Q[0];o[3]=Q[1];o[4]=Q[2];o[5]=Q[3];o[2]=.3}
 else{o[3]=.56+n*.14;o[4]=.84;o[5]=.42;o[6]=1.35;o[7]=.56;o[8]=.38}
 if(r!==1&&r!==4&&y<1.5){var b=1-sm(.5,1.5,y);o[0]=Math.max(o[0],b);o[3]+=(.8-o[3])*b;o[4]+=(.7-o[4])*b;o[5]+=(.54-o[5])*b}}
function sm(a,b,x){x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)}
var TREE=[['fir',210],['leaf',150]];
function mkChunk(k){var par=new T.Group();par.visible=false;scene.add(par);var m=OD.land({key:'c',w:CW,d:CH,x:0,z:-CH/2,nx:NX,nz:NZ,h:function(){return 0},vt:true,par:par,tex:[['leafy_grass',8],['withered_grass',7],['snow_02',12],['rock_face_03',17]],rock:[.2,.38],bump:1.15,rough:.93,edge:.5});m.frustumCulled=false;var c={m:m,par:par,g:new T.Group(),t:{},i:-999};
 TREE.forEach(function(a){var L=[];for(var i=0;i<a[1];i++)L.push({x:0,y:-99,z:0,s:1,c:'#ffffff'});var q=OD.forest(a[0],L,{sway:.006,receive:false,light:a[0]==='fir'?1.9:1.35});q.count=0;c.t[a[0]]=q});scene.add(c.g);return c}
""")
p.cut("function elevator(){","function build(c,i){","""function LM(n,f,more){var g=new T.Group();g.add(ST.put(n,f));(more||[]).forEach(function(m){var q=ST.put(m[0]);q.position.set(m[1],m[2],m[3]);if(m[4])q.scale.setScalar(m[4]);g.add(q)});return g}
function elevator(){return LM('elev',null,[['bin',-8,0,0],['bin',-13,0,-1]])}
function bale(){return LM('bale')}
function house(w,r,k){var n=['b_house','b_cabin','b_bakery'][(k||0)%3];return LM(n)}
function church(){return LM('church')}
function lighthouse(){var g=LM('tower',null,[['lens',0,7.4,0]]),w=ST.put('b_cabin');w.position.set(3.4,.5,.4);w.scale.setScalar(.8);g.add(w);var s=new T.Sprite(new T.SpriteMaterial({map:GLOW,color:K.C('#ffdf9a'),transparent:true,opacity:.8,depthWrite:false,blending:T.AdditiveBlending}));s.scale.setScalar(4);s.position.y=7.4;g.add(s);return g}
function boat(c,n){return LM(n||'ship5',function(o){ST.dye(o,{team:c})})}
""")
p.cut("c.i=i;var d0=i*CH","while(c.g.children.length)","""c.i=i;c.par.visible=true;var d0=i*CH,A=c.m.geometry.attributes,p=A.position.array,N=A.normal.array,mx=A.mx.array,vt=A.vt.array,vr=A.vr.array,dz=CH/NZ,H=[],ix,iz,o=[],W=NX+1;c.par.position.z=-d0;
 function X(k){var u=k/NX*2-1;return u*(.34+.66*Math.abs(u))*CW/2}
 for(iz=-1;iz<=NZ+1;iz++){var row=new Float32Array(W);for(ix=0;ix<W;ix++)row[ix]=hAt(X(ix),d0+CH-iz*dz);H.push(row)}
 for(iz=0;iz<=NZ;iz++)for(ix=0;ix<W;ix++){var j=(iz*W+ix)*3,x=X(ix),d=d0+CH-iz*dz,y=H[iz+1][ix],i0=Math.max(0,ix-1),i1=Math.min(NX,ix+1),gx=-(H[iz+1][i1]-H[iz+1][i0])/(X(i1)-X(i0)),gz=-(H[iz+2][ix]-H[iz][ix])/(2*dz),l=1/Math.sqrt(gx*gx+gz*gz+1),g=regionAt(d),r=K.noise(x*.09,d*.09)*.7+K.hash(ix,iz+i*50)*.3<g.t?g.r:g.p;
  p[j]=x;p[j+1]=y;p[j+2]=-CH+iz*dz;N[j]=gx*l;N[j+1]=l;N[j+2]=gz*l;look(r,x,y,d,1-l,o);mx[j]=o[0];mx[j+1]=o[1];mx[j+2]=o[2];vt[j]=o[3];vt[j+1]=o[4];vt[j+2]=o[5];vr[j]=o[6];vr[j+1]=o[7];vr[j+2]=o[8]}
 ['position','normal','mx','vt','vr'].forEach(function(k){A[k].needsUpdate=true});
 var cnt={fir:0,leaf:0};
 for(var k=0;k<620;k++){var x=(K.hash(k,i*3+1)-.5)*330,d=d0+K.hash(k,i*3+2)*CH,y=hAt(x,d),g=regionAt(d),r=K.hash(k,i)<g.t?g.r:g.p,z=K.hash(k,i+99),ty=null,cl=0;if(y<1.3||Math.abs(x)<13)continue;var q=K.noise(x*.035+5,d*.035);
  if(r===0){if(y<27&&q>.3)ty='fir'}else if(r===1){if(z>.95||(q>.72&&z>.5))ty='leaf'}else if(r===2){if(q>.22){ty=z>.52?'leaf':'fir';cl=1}}else if(r===3){if(z>.8||q>.7){ty='leaf'}}else if(y>5&&q>.42)ty=z>.75?'leaf':'fir';
  if(!ty||cnt[ty]>=c.t[ty].instanceMatrix.count)continue;tm.position.set(x,y-.2,-d);tm.rotation.y=0;tm.scale.setScalar((ty==='fir'?6:5)+z*4);tm.updateMatrix();var b=.72+K.hash(k,7)*.4;if(cl&&ty==='leaf'){var a=K.hash(k,i+5);tx.setRGB(b*(2.6+a*.7),b*(a>.5?.62:1.15),b*.45)}else if(ty==='fir')tx.setRGB(b*.82,b*.95,b*.82);else tx.setRGB(b,b,b*.85);c.t[ty].setMatrixAt(cnt[ty],tm.matrix);c.t[ty].setColorAt(cnt[ty]++,tx)}
 for(var ty2 in cnt){c.t[ty2].count=cnt[ty2];c.t[ty2].instanceMatrix.needsUpdate=true;c.t[ty2].instanceColor.needsUpdate=true}
 """)
p.rep("put(house('#e9dcc0','#7c3b2c'),44+s*20,d0+36,2)","put(LM('b_barn'),44+s*20,d0+36,2,2.6);put(house(0,0,0),58+s*20,d0+44,2.2,2.2)")
p.rep("put(elevator(),-30-s*22,d0+20,.4)","put(elevator(),-30-s*22,d0+20,.4,.85)")
p.rep("k<6;k++)put(bale(),","k<9;k++)put(bale(),")
p.rep("put(boat('#c23a2c'),(s-.5)*12,d0+20,1.2,.6,true)","put(boat('#c23a2c','ship2'),(s-.5)*12,d0+20,1.2,1,true)")
p.rep("put(church(),-22-s*8,d0+26,1.2,.95)","put(church(),-22-s*8,d0+26,1.2,1)")
p.rep("put(house(['#f3e4c4','#dfe7ea','#e7c9b4'][k%3],['#a33b2c','#3f5e78'][k%2]),-15-K.hash(k,i)*22,d0+8+k*11,1.4+k);put(boat('#24557d'),34+s*20,d0+30,.2,1.2,true)","put(house(0,0,k+i),-16-K.hash(k,i)*26,d0+8+k*11,1.4+k,2.1);put(boat('#2b62a8',i%2?'ship4':'ship3'),34+s*20,d0+30,1.7,i%2?4.2:2.6,true)")
p.rep("put(lighthouse(),sx*(k+3),d0+30,sx>0?2.4:.6,1.1)","put(lighthouse(),sx*(k+3),d0+30,sx>0?2.4:.6,1.75)")
p.rep("-sx*(12+s*8),d0+44,s*6,.95,true)","-sx*(12+s*8),d0+44,s*6,2,true);for(k=0;k<6;k++){var hx=-sx*(30+K.hash(k,i)*50),hd=d0+10+k*9;if(hAt(hx,hd)>5)put(house(0,0,k),hx,hd,k*2,2)}var wy=hAt(-sx*26,d0+18);if(wy<-.5){var w=ST.put('wharf');w.position.set(-sx*25,1.6,-d0-18);w.scale.setScalar(1.6);w.rotation.y=sx>0?1.57:-1.57;c.g.add(w)}")
p.cut("function bushPlane(){","var plane=bushPlane();","""function bushPlane(){var g=new T.Group(),b=new T.Group();g.add(b);b.rotation.y=Math.PI/2;b.scale.setScalar(1.75);b.position.y=-.5;var dye=function(o){ST.dye(o,{team:'#f2a90f'})};['fus','nose1','wing1','float1'].forEach(function(n){b.add(ST.put(n,dye))});var ex=2.17,en=ST.put('eng1');en.position.x=ex-.08;b.add(en);var pr=new T.Group();for(var i=0;i<3;i++){var h=new T.Group(),a=ST.put('blade');a.scale.set(1,1.04,1.2);h.add(a);h.rotation.x=i*2.0943;pr.add(h)}var sp=ST.put('spin');sp.scale.setScalar(1.05);pr.add(sp);var disc=new T.Mesh(new T.CircleGeometry(1.04,40),new T.MeshBasicMaterial({color:0x22262e,transparent:true,opacity:.1,side:T.DoubleSide,depthWrite:false}));disc.rotation.y=Math.PI/2;pr.add(disc);pr.position.x=ex+.3;b.add(pr);g.userData.prop={rotation:{set z(v){pr.rotation.x=v}}};return g}
""")
p.rep("var c=K.cloud();c.userData=","var c=new T.Group();c.visible=false;c.userData=")
p.rep("chunks.push(mkChunk())","chunks.push(mkChunk(i))")
p.rep("new T.TorusGeometry(4.2,.62,12,36),new T.MeshStandardMaterial({color:K.C(h),emissive:K.C(h),emissiveIntensity:.45,roughness:.3})","new T.TorusGeometry(4.2,.62,28,90),new T.MeshPhysicalMaterial({color:K.C(h),emissive:K.C(h),emissiveIntensity:.45,roughness:.28,clearcoat:1,clearcoatRoughness:.08})")
p.rep("new T.TorusGeometry(4.95,.16,8,36),K.mat('#fff6df',{flatShading:false})","new T.TorusGeometry(4.98,.17,16,90),new T.MeshStandardMaterial({color:K.C('#ffe7b0'),metalness:.9,roughness:.22})")
p.rep("bevelSize:.1,bevelThickness:.1,bevelSegments:1","bevelSize:.2,bevelThickness:.22,bevelSegments:5")
p.rep("K.mat('#ffc531',{emissive:K.C('#f59a00'),emissiveIntensity:.5,metalness:.3,roughness:.3})","new T.MeshStandardMaterial({color:K.C('#ffc02e'),emissive:K.C('#f59a00'),emissiveIntensity:.35,metalness:.85,roughness:.2})")
p.cut("cm=new T.MeshStandardMaterial({color:K.C('#4b5568')","sg2.userData.b=bo;","bo=new T.Group();for(var j=0;j<11;j++){var cs=new T.Sprite(new T.SpriteMaterial({map:PUFF,color:K.C(j<4?'#39414f':'#566072'),transparent:true,opacity:.92,depthWrite:false,rotation:j*2.3}));cs.position.set((K.hash(j,i)-.5)*6.4,(K.hash(j,i+4)-.4)*3,(j-5)*.14);cs.scale.setScalar(4.6+K.hash(i,j)*2);sg2.add(cs)}for(j=0;j<2;j++){var P=[[.2+j*.5,-1]],y;for(y=-1.9;y>-7;y-=.85)P.push([P[P.length-1][0]+(K.hash(y*7,i+j*3)-.5)*1.7,y]);var cv2=new T.CatmullRomCurve3(P.map(function(q){return new T.Vector3(q[0],q[1],.4)}),false,'catmullrom',.02);bo.add(new T.Mesh(new T.TubeGeometry(cv2,60,j?.05:.1,6),new T.MeshBasicMaterial({color:0xfff6c8,toneMapped:false})))}var gl=new T.Sprite(new T.SpriteMaterial({map:GLOW,color:K.C('#ffe79a'),transparent:true,opacity:.75,depthWrite:false,blending:T.AdditiveBlending}));gl.scale.set(6,10,1);gl.position.y=-3.5;bo.add(gl);sg2.add(bo);")
p.cut("sgm=new T.BoxGeometry(.4,.4,.4);","k.visible=false;","sgm=0;for(i=0;i<50;i++){var k=new T.Sprite(new T.SpriteMaterial({map:i%3?GLOW:PUFF,transparent:true,depthWrite:false}));k.scale.setScalar(i%3?1:1.7);")
p.rep("k.material.color.set(hex);","k.material.color.set(hex).convertSRGBToLinear();")
p.rep("k.rotation.x+=dt*8;","k.material.rotation+=dt*2;")
p.cut("u=sky.material.uniforms,f=function(x,y)","function step(dt)","f=function(x,y){return ca.copy(K.C(x)).lerp(K.C(y),g.t)};skyTo(SKY[g.t<.5?g.p:g.r],fdt);scene.fog.color.copy(f(a.fog,b.fog));sky.material.uniforms.f.value.copy(scene.fog.color).convertLinearToSRGB();water.material.color.copy(f(a.w[0],b.w[0]));sun.color.copy(f(a.sun||'#fff1d6',b.sun||'#fff1d6'))}\n['autumn','sunset'].forEach(function(n){RL.tex(ST.at+'sky/'+n+'.webp')});\nvar SKY=['clear','clouds','autumn','clear','sunset'],skyN=['clear','clouds'],skyK=0,skyT=0,fdt=1;function skyTo(n,dt){if(skyN[skyT]!==n){if(Math.abs(skyK-skyT)>.5)skyK=skyT;skyT=1-skyT;if(skyN[skyT]!==n){skyN[skyT]=n;OD.swap(n,skyT?'b':'a')}}skyK+=(skyT-skyK)*Math.min(1,dt*.9);if(Math.abs(skyT-skyK)<.01)skyK=skyT;sky.material.uniforms.k.value=skyK}\n")
import re
p.s=re.sub(r"(n:'The Cordillera'.*?w:\[')#[0-9a-f]{6}",r"\1#134252",p.s)
for a,b in(("fog:'#d5d8e6'","fog:'#cfd6de'"),("fog:'#cfe6e0'","fog:'#c9dbe4'"),("fog:'#f2cdb8'","sun:'#ffcf9c',fog:'#e3c0ad'")):p.rep(a,b)
p.s=re.sub(r"(n:'The Cordillera'.*?fog:')#[0-9a-f]{6}",r"\1#c5d8e6",p.s);p.s=re.sub(r"(n:'The Interior Plains'.*?fog:')#[0-9a-f]{6}",r"\1#d3dee4",p.s)
p.s=p.s.replace("w:['#1b4f7c'","w:['#1b4a5f'").replace("w:['#24709a'","w:['#1f5f78'").replace("w:['#1d5877'","w:['#1d4f62'")
p.rep("function render(dt){terrain(dist);mixSky();","function render(dt){fdt=snap?9:dt;snap=false;terrain(dist);mixSky();ST.tick(dt,RM?0:time);")
p.rep("sky.position.copy(cam.position);water.position.z=-dist-300;water.material.uniforms.t.value=time;","water.position.z=-dist-300;")
p.rep("if(!R)return noGL();size();","size();")
p.rep("window.__coast={","window.__coast=X3.test;var api={")
p.rep("c.i=-99});render(.1)}};","c.i=-99});snap=true;render(.1)}};Object.defineProperties(X3.test,Object.getOwnPropertyDescriptors(api));ST.go([built]);")
p.rep("draw:function(){render(.1)}","draw:function(){render(.1)},snap:function(){snap=true}")
p.rep("-(Math.abs(x-26-Math.sin(d*.02)*13)<6?3.6:0)","-3.6*(1-sm(4.5,8.5,Math.abs(x-26-Math.sin(d*.02)*13)))")
p.rep("if(r===3)return x>6+Math.sin(d*.013)*8?-3+Math.max(0,x-88)*.2:1.4+k.fbm(x*.02,d*.02)*3+Math.max(0,-x-90)*.18;","if(r===3){v=sm(-1.5,5,x-6-Math.sin(d*.013)*8-(k.noise(d*.11,4)-.5)*5);return (1.4+k.fbm(x*.02,d*.02)*3+Math.max(0,-x-90)*.18)*(1-v)+(-3+Math.max(0,x-88)*.2)*v}")
p.rep("Math.floor((d-50)/CH)","Math.floor((d-(mode==='menu'||mode==='done'?300-Math.cos(time*.12+2.5)*230:50))/CH)")
p.rep("color:#fff;max-width:24em","color:#fff;max-width:17em")
p.save()
