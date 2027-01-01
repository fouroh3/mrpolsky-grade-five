/* Stage: what every realistic room or landscape in the Grade 5 games shares (on top of real3d.js).
   var ST=Stage(X,{dir:'forge',say:'Lighting the fire',scale:3.4}); ... ST.go([promises]) shows the game once they are done. */
(function(){
var T=THREE,RL=window.Real3D,PI=Math.PI;
window.Stage=function(X,o){var AT='../../assets/games/3d/',K=window.Kit3D||window.K,st={at:AT,lite:false,people:[],ready:false},scene=X.scene,C=function(h){return new T.Color(h).convertSRGBToLinear()};RL.base=AT;RL.glow=o.glow||2.2;
 st.room=new T.Group();st.room.scale.setScalar(o.scale||1);scene.add(st.room);scene.background=C(o.back||'#120c0a');scene.fog=o.fog?new T.Fog(C(o.fog[0]),o.fog[1],o.fog[2]):null;X.R.toneMappingExposure=o.exposure||1.5;X.cv.classList.add('wait');
 var k=o.key||{},key=st.key=new T.SpotLight(C(k.color||'#fff0dc'),k.i==null?.6:k.i,0,k.angle||.62,.9,1);key.position.fromArray(k.at||[5,17,24]);key.target.position.fromArray(k.to||[0,3,0]);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;key.shadow.normalBias=.05;key.shadow.radius=6;key.shadow.camera.near=k.near||6;key.shadow.camera.far=k.far||52;scene.add(key,key.target);
 st.v=function(x,y,z){return new T.Vector3(x,y,z)};
 /* a place measured in Blender (metres, z up) as a place in the game */
 st.b=function(x,y,z){return new T.Vector3(x,z,-y).multiplyScalar(o.scale||1)};
 st.pic=function(f,rep){var t=new T.TextureLoader().load(AT+f);t.flipY=false;if(rep)t.wrapS=t.wrapT=T.RepeatWrapping;return t};
 st.flat=function(f){var t=new T.TextureLoader().load(AT+f);t.encoding=T.sRGBEncoding;t.anisotropy=8;return t};
 st.file=function(f){return RL.load(AT+f+'.glb')};
 st.env=function(f){return RL.env(X.R,AT+(f||o.dir+'/env.hdr')).then(function(e){scene.environment=e;return e})};
 /* the baked room: big = pictures of light, props = light on each point */
 st.build=function(w){w=w||{};return Promise.all([st.env(w.env),w.big===false?null:st.file(o.dir+'/big'),w.props===false?null:st.file(o.dir+'/props'),w.loose?st.file(o.dir+'/loose'):null]).then(function(r){
  if(r[1])r[1].scene.children.slice().forEach(function(n){RL.baked(n,{lm:st.pic(o.dir+'/lm-'+n.name+'.webp'),k:w.k||2,shade:w.shade==null?.6:w.shade,each:w.each});st.room.add(n)});
  if(r[2])r[2].scene.children.slice().forEach(function(n){RL.baked(n,{k:w.pk||1,shade:w.pshade==null?.7:w.pshade,cast:!!w.cast,each:w.each});st.room.add(n)});
  st.room.updateMatrixWorld(true);st.loose={};if(r[3])r[3].scene.children.slice().forEach(function(n){RL.baked(n,{cast:true,direct:1,shade:.6,k:w.lk||.55,each:w.each});st.loose[n.name]=n})})};
 /* a copy of a loose thing, safe to move */
 st.copy=function(n){var g=new T.Group(),i=new T.Group();i.scale.setScalar(o.scale||1);i.add(st.loose[n].clone());g.add(i);return g};
 /* a person: a group you can move, which fills in when its file arrives */
 st.person=function(f,s,w){var g=new T.Group(),u={g:g,p:null,mood:'sit',walk:0};st.people.push(u);g.userData.u=u;st.file(f).then(function(gl){if(u.gone)return;u.p=RL.person(gl,w||{});u.p.g.scale.setScalar(s||o.scale||1);if(st.lite)RL.thin(u.p,.5);g.add(u.p.g)});return u};
 st.leave=function(u){u.gone=true;scene.remove(u.g);if(u.g.parent)u.g.parent.remove(u.g);if(u.p)RL.free(u.p);st.people=st.people.filter(function(q){return q!==u})};
 st.tick=function(dt,t){if(!st.lite&&X.R.g5tier&&X.R.g5tier()>0){st.lite=true;st.people.forEach(function(u){if(u.p)RL.thin(u.p,.5)})}
  st.people.forEach(function(u){if(!u.p||u.still)return;var m=u.walk>0?Math.sin(t*(u.pace||7))>0?'wa':'wb':u.mood;u.p.speed=u.walk>0?9:5;if(u.md!==m){u.md=m;u.p.pose(m)}u.p.tick(dt,t)});fires.forEach(function(f){f.material.uniforms.t.value=t;if(!f.userData.fix){f.getWorldPosition(wp);f.rotation.y=Math.atan2(X.cam.position.x-wp.x,X.cam.position.z-wp.z)-(f.parent&&f.parent!==scene?0:0)}})};
 var fires=[],wp=new T.Vector3();
 /* flames made from moving noise */
 st.fire=function(w,h,s){var m=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,uniforms:{t:{value:0},s:{value:s||Math.random()*9},p:{value:1},r:{value:w/h}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'varying vec2 v;uniform float t,s,p,r;float h(vec2 q){return fract(sin(dot(q,vec2(41.3,289.1)))*43758.5);}float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 q){return n(q)*.55+n(q*2.1+3.)*.28+n(q*4.3+7.)*.17;}void main(){vec2 q=vec2((v.x-.5)*r,v.y);float wob=(fb(vec2(q.x*3.+s,q.y*2.2-t*1.9))-.5);float e=1.-pow(abs(v.x-.5+wob*.22*v.y)*2.,2.2);float a=fb(vec2(q.x*5.+s*3.,q.y*2.6-t*2.6))*1.05+.32;float hgt=(.42+.58*fb(vec2(v.x*4.*r+s,t*.9)))*p;float d=clamp(e,0.,1.)*a*smoothstep(1.,.15,v.y/max(hgt,.01))*smoothstep(0.,.07,v.y);d=smoothstep(.2,.95,d);vec3 c=mix(vec3(.9,.12,.01),vec3(1.,.48,.07),smoothstep(.05,.5,d));c=mix(c,vec3(1.,.86,.45),smoothstep(.5,1.,d));gl_FragColor=vec4(c*d*.95,d);}'});
  var g=new T.PlaneGeometry(w,h);g.translate(0,h/2,0);var f=new T.Mesh(g,m);f.userData.fix=0;f.renderOrder=3;fires.push(f);return f};
 /* loading line, then show the picture */
 st.go=function(P){var ld=document.createElement('div');ld.className='ld';ld.textContent=o.say+'…';ld.setAttribute('role','status');document.body.appendChild(ld);RL.onprogress=function(a,b){ld.textContent=o.say+'… '+Math.round(a/b*100)+'%'};
  return Promise.all(P).then(function(){st.ready=true;setTimeout(function(){ld.remove();RL.onprogress=null;X.cv.classList.remove('wait');if(X.snap)X.snap();X.test.ready=true},60)},function(e){ld.textContent='The pictures didn’t load. Check your connection, then refresh the page.';console.error(e)})};
 return st};
})();
