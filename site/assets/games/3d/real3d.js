/* Real3D: loads the detailed models for the Grade 5 games and lights them (three.js r128, global THREE).
   Rooms and props carry light that was worked out in Blender ("baked"), so they look real and still run on a Chromebook.
   People are full models with faces, hair strands and a skeleton. See scripts/games-3d/README.md for how the files are made. */
(function(){
var T=THREE,X=window.Real3D={},C=function(h){return new T.Color(h).convertSRGBToLinear()};
var TL=new T.TextureLoader(),files={},texs={};X.loaded=0;X.total=0;X.onprogress=null;
function step(){X.loaded++;if(X.onprogress)X.onprogress(X.loaded,X.total)}
X.tex=function(u,data,rep){var k=u+(rep||'');if(texs[k])return texs[k];X.total++;var t=texs[k]=TL.load(u,step,undefined,step);t.wrapS=t.wrapT=T.RepeatWrapping;if(rep)t.repeat.set(rep,rep);t.encoding=data?T.LinearEncoding:T.sRGBEncoding;t.anisotropy=8;return t};
X.load=function(u){if(files[u])return files[u];X.total++;return files[u]=new Promise(function(ok,no){var L=new T.GLTFLoader();L.setMeshoptDecoder(MeshoptDecoder);L.load(u,function(g){g.scene.traverse(function(o){if(o.isMesh)(Array.isArray(o.material)?o.material:[o.material]).forEach(function(m){if(m.map)m.map.anisotropy=8})});step();ok(g)},undefined,function(e){step();no(e)})})};
/* soft light and reflections from an all-round picture of the real room */
X.glow=1.9;X.env=function(R,u){X.total++;return new Promise(function(ok,no){new T.RGBELoader().setDataType(T.UnsignedByteType).load(u,function(t){var p=new T.PMREMGenerator(R),e=p.fromEquirectangular(t).texture;t.dispose();p.dispose();step();ok(e)},undefined,function(e){step();no(e)})})};
/* add to a material's shader without losing an earlier change */
function patch(m,key,f){var old=m.onBeforeCompile,ok=m._k||'';m._k=ok+key;m.onBeforeCompile=function(s,r){if(old)old.call(m,s,r);f(s)};m.customProgramCacheKey=function(){return m._k};m.needsUpdate=true;return m}
X.patch=patch;
/* baked light: o.lm = picture, o.k = its scale, or the light stored on each point of the model */
X.baked=function(root,o){o=o||{};var seen={};root.traverse(function(q){if(!q.isMesh)return;var g=q.geometry,vc=!o.lm&&g.attributes.color;if(vc){g.setAttribute('bake',g.attributes.color);g.deleteAttribute('color')}q.receiveShadow=o.shadow!==false;q.castShadow=!!o.cast;
 var m=q.material,id=m.uuid;if(seen[id]){q.material=seen[id];return}m=m.clone();seen[id]=m;q.material=m;m.vertexColors=false;m.envMapIntensity=o.env==null?1:o.env;if(o.each)o.each(m,q);if(m.isMeshBasicMaterial)return;
 var un={dk:{value:o.direct==null?.25:o.direct},shK:{value:o.shade==null?.55:o.shade},lmT:{value:o.lm||null},lmK:{value:o.k||1},tint:{value:o.tint||new T.Color(1,1,1)}};if(vc)un.lmK.value=o.k||1;m.userData.un=un;
 patch(m,'bake'+(vc?'v':'t'),function(s){Object.assign(s.uniforms,un);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+(vc?'attribute vec4 bake;varying vec3 vBake;':'attribute vec2 uv2;varying vec2 vLm;')).replace('#include <begin_vertex>','#include <begin_vertex>\n'+(vc?'vBake=bake.rgb;':'vLm=uv2;'));
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float lmK,dk,shK;uniform vec3 tint;'+(vc?'varying vec3 vBake;':'varying vec2 vLm;uniform sampler2D lmT;'))
  .replace('#include <lights_fragment_end>',(vc?'vec3 bk=vBake*lmK*tint;':'vec3 bk=sRGBToLinear(texture2D(lmT,vLm)).rgb*lmK*tint;')+'\n#if NUM_SPOT_LIGHT_SHADOWS > 0\nif(receiveShadow)bk*=mix(shK,1.,getShadow(spotShadowMap[0],spotLightShadows[0].shadowMapSize,spotLightShadows[0].shadowBias,spotLightShadows[0].shadowRadius,vSpotShadowCoord[0]));\n#endif\nreflectedLight.directDiffuse*=dk;irradiance=bk*PI;iblIrradiance=vec3(0.);float bo=clamp(dot(bk,vec3(.4))*1.6,.04,1.);radiance*=bo;\n#include <lights_fragment_end>')})})};
/* cloth: one shared weave, coloured for each coat */
X.base='';
X.cloth=function(h,kind,rep,rough){var m=new T.MeshStandardMaterial({color:C(h),roughness:rough||.92,map:X.tex(X.base+'tex/'+kind+'.webp',0,rep),normalMap:X.tex(X.base+'tex/'+kind+'-n.webp',1,rep),envMapIntensity:X.glow});m.normalScale.set(.8,.8);
 return patch(m,'cloth',function(s){s.fragmentShader=s.fragmentShader.replace('#include <output_fragment>','float fz=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.);outgoingLight+=diffuseColor.rgb*fz*.35*(reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.02))*.6);\n#include <output_fragment>').replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );','{float fz=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.);outgoingLight+=(diffuseColor.rgb*.5+.03)*fz*.7*dot(reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.03)),vec3(.33));}gl_FragColor = vec4( outgoingLight, diffuseColor.a );')})};
function skin(m){m.roughness=.55;m.metalness=0;m.envMapIntensity=X.glow;return patch(m,'skin',function(s){s.fragmentShader=s.fragmentShader.replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );','{float nv=clamp(dot(normal,normalize(vViewPosition)),0.,1.);vec3 L=(reflectedLight.indirectDiffuse+reflectedLight.directDiffuse)/max(diffuseColor.rgb,vec3(.03));float l=dot(L,vec3(.33));outgoingLight+=diffuseColor.rgb*vec3(.42,.14,.09)*l*(.12+.5*pow(1.-nv,2.5));}gl_FragColor = vec4( outgoingLight, diffuseColor.a );')})}
var hairM;function strand(){return hairM||(hairM=patch(new T.MeshStandardMaterial({vertexColors:true,roughness:.78,metalness:0,side:T.DoubleSide,skinning:true,morphTargets:true,envMapIntensity:X.glow*.8}),'hair',function(s){s.fragmentShader=s.fragmentShader.replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );','{vec3 dl=reflectedLight.directDiffuse+reflectedLight.indirectDiffuse;float g=dot(dl,vec3(.3,.55,.15));outgoingLight=mix(vec3(g),dl,.8)+min((reflectedLight.directSpecular+reflectedLight.indirectSpecular)*(diffuseColor.rgb+.12),vec3(.045));}gl_FragColor = vec4( outgoingLight, diffuseColor.a );')}))}
/* the eye models have a clear outer shell, which only slows things down: take it off */
function bare(g){if(g.userData.bare)return;g.userData.bare=1;var u=g.attributes.uv,f=u.normalized?1/(u.array instanceof Uint8Array?255:65535):1,a=g.index.array,r=[];for(var i=0;i<a.length;i+=3)if(!(u.getX(a[i])*f>.86&&u.getY(a[i])*f>.86))r.push(a[i],a[i+1],a[i+2]);g.setIndex(r)}
/* a few grey hairs are in every head; on dark hair they should only be a little lighter */
function calm(g){var c=g.attributes.color;if(!c||g.userData.calm)return;g.userData.calm=1;var f=c.normalized?1/(c.array instanceof Uint8Array?255:65535):1,L=[],i,n=c.count;for(i=0;i<n;i+=7)L.push((c.getX(i)+c.getY(i)+c.getZ(i))*f/3);L.sort(function(a,b){return a-b});var m=L[L.length>>1];if(m>.16)return;for(i=0;i<n;i++){var l=(c.getX(i)+c.getY(i)+c.getZ(i))*f/3;if(l>m*2.6){var k=m*1.7/l;c.setXYZ(i,c.getX(i)*k,c.getY(i)*k,c.getZ(i)*k)}}}
/* a person: {g, pose(name), face(name,amount), tick(dt,t), look(yaw,pitch)} */
X.person=function(gl,o){o=o||{};var g=new T.Group(),src=gl.scene,root=X.cloneSkinned(src),P={},B={},M=[],rig=null;g.add(root);
 root.traverse(function(q){if(q.userData&&q.userData.poses){P=JSON.parse(q.userData.poses);rig=q}if(q.isBone)B[q.name]=q;if(q.isMesh)M.push(q)});
 M.forEach(function(q){var m=q.material,n=m.name,c='#'+m.color.clone().convertLinearToSRGB().getHexString(),k;q.frustumCulled=false;q.castShadow=true;q.receiveShadow=true;
  if(n==='skin')k=skin(m.clone());else if(n==='strand'){k=strand();calm(q.geometry);q.castShadow=false;q.receiveShadow=false}
  else if(n==='coat'||n==='trousers')k=X.cloth(c,'wool',n==='coat'?9:5);else if(n==='knit')k=X.cloth(c,'knit',7);else if(n==='vest')k=X.cloth(c,'brocade',5,.55);else if(n==='tie')k=X.cloth(c,'brocade',5,.45);else{k=m.clone();k.envMapIntensity=X.glow;if(/eye|high-poly/i.test(n)&&!/brow|lash/.test(n)){k.roughness=.08;k.envMapIntensity=1.2;k.transparent=false;k.alphaTest=0;k.depthWrite=true;bare(q.geometry);q.castShadow=q.receiveShadow=false}else if(/toigo_round/.test(n)){k.transparent=false;k.alphaTest=.97;k.depthWrite=true;k.side=T.DoubleSide}else if(/lash|brow/.test(n)){k.transparent=true;k.alphaTest=.02;k.depthWrite=false;k.side=T.DoubleSide;if(o.brow)k.color=C(o.brow);q.castShadow=false}}
  k.skinning=!!q.isSkinnedMesh;k.morphTargets=!!q.morphTargetInfluences;k.morphNormals=false;q.material=k;q.userData.k=o.key});
 var rest={},q0=new T.Quaternion(),cur={},goal='sit',spd=4,blink=2+Math.random()*3,bl=0,fc={},ft={},hy=0,hp=0,ty=0,tp=0,ph=Math.random()*9,talk=0;for(var b in B){rest[b]=B[b].quaternion.clone();cur[b]=new T.Quaternion()}
 function target(b,nm){var p=(P[nm]||{})[b];return p?q0.set(p[1],p[2],p[3],p[0]):q0.set(0,0,0,1)}
 function face(n,v){M.forEach(function(m){var d=m.morphTargetDictionary,i=d&&d[n];if(i!=null)m.morphTargetInfluences[i]=v})}
 var H={g:g,bones:B,meshes:M,pose:function(n,now){goal=P[n]?n:'sit';if(now)for(var b in B)cur[b].copy(target(b,goal))},feel:function(n,v){ft[n]=v},talk:function(v){talk=v},look:function(y,p){ty=y;tp=p||0},
 tick:function(dt,t){var s=Math.min(1,dt*spd),b;for(b in B){cur[b].slerp(target(b,goal),s);B[b].quaternion.copy(rest[b]).multiply(cur[b])}
  hy+=(ty-hy)*Math.min(1,dt*3);hp+=(tp-hp)*Math.min(1,dt*3);var br=Math.sin(t*1.15+ph);turn(B.neck_01,hy*.4,hp*.4);turn(B.head,hy*.6+Math.sin(t*.43+ph)*.035,hp*.6+Math.sin(t*.57+ph*2)*.022+(talk?Math.sin(t*5.1+ph)*.02:0));if(B.spine_02)turn(B.spine_02,0,-br*.008);if(B.spine_03)turn(B.spine_03,0,-br*.01);
  blink-=dt;if(blink<0){bl=1;blink=2.2+Math.random()*4}bl=Math.max(0,bl-dt*6);face('blink',Math.sin(Math.min(1,bl)*Math.PI));
  ft.open=talk?Math.max(0,.28+.3*Math.sin(t*11+ph)*Math.sin(t*6.3+ph)+.12*Math.sin(t*17))*talk:0;for(b in ft){fc[b]=(fc[b]||0)+(ft[b]-(fc[b]||0))*Math.min(1,dt*(b==='open'?16:5));face(b,fc[b])}}};
 var e=new T.Quaternion(),ax=new T.Vector3(1,0,0),ay=new T.Vector3(0,1,0);function turn(b,y,p){if(!b)return;b.quaternion.multiply(e.setFromAxisAngle(ay,y)).multiply(e.setFromAxisAngle(ax,p))}
 H.pose('sit',true);return H};
/* fewer strands of hair for slow computers: keep whole strands, drop the rest */
X.thin=function(p,part){p.meshes.forEach(function(m){if(m.material!==hairM)return;var g=m.geometry;if(g.userData.full)return;var a=g.index.array,n=g.attributes.position.count,u=new Uint32Array(n),i,r=[];for(i=0;i<n;i++)u[i]=i;function f(x){while(u[x]!==x){u[x]=u[u[x]];x=u[x]}return x}
 for(i=0;i<a.length;i+=3){var q=f(a[i]);u[f(a[i+1])]=q;u[f(a[i+2])]=q}for(i=0;i<a.length;i+=3){var h=Math.sin(f(a[i])*12.9898)*43758.5453;if(h-Math.floor(h)<part)r.push(a[i],a[i+1],a[i+2])}g.userData.full=g.index;g.setIndex(r)})};
/* copy a skinned model so two people can share one file */
X.cloneSkinned=function(s){var a=s.clone(true),from=[],to=[];s.traverse(function(o){from.push(o)});a.traverse(function(o){to.push(o)});from.forEach(function(o,i){if(!o.isSkinnedMesh)return;var k=to[i];k.skeleton=new T.Skeleton(o.skeleton.bones.map(function(b){return to[from.indexOf(b)]}),o.skeleton.boneInverses);k.bindMatrix.copy(o.bindMatrix);k.bindMatrixInverse.copy(o.bindMatrixInverse)});return a};
X.free=function(p){p.meshes.forEach(function(m){if(m.material!==hairM&&m.material.dispose)m.material.dispose()})};
})();
