/* Shared 3D kit for the Grade 5 games (three.js r128, global THREE). Everything is modelled in code. */
(function(){
var K=window.Kit3D={},T=THREE;
K.C=function(h){return new T.Color(h).convertSRGBToLinear()};
var mats={};
K.mat=function(h,o){var k=h+JSON.stringify(o||0);if(!mats[k])mats[k]=new T.MeshStandardMaterial(Object.assign({color:K.C(h),roughness:.8,metalness:0,flatShading:true},o||{}));return mats[k]};
K.mesh=function(g,h,x,y,z,o){var m=new T.Mesh(g,h.isMaterial?h:K.mat(h,o));m.position.set(x||0,y||0,z||0);m.castShadow=true;m.receiveShadow=true;return m};
K.box=function(w,h,d,c,x,y,z,o){return K.mesh(new T.BoxGeometry(w,h,d),c,x,y,z,o)};
K.cyl=function(a,b,h,c,x,y,z,n,o){return K.mesh(new T.CylinderGeometry(a,b,h,n||10),c,x,y,z,o)};
/* value noise */
function h2(x,y){var s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)}
K.hash=h2;
K.noise=function(x,y){var i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return (h2(i,j)*(1-f)+h2(i+1,j)*f)*(1-g)+(h2(i,j+1)*(1-f)+h2(i+1,j+1)*f)*g};
K.fbm=function(x,y){return K.noise(x,y)*.55+K.noise(x*2.1+7,y*2.1)*.28+K.noise(x*4.3,y*4.3+3)*.17};
K.ridge=function(x,y){return Math.pow(1-Math.abs(K.noise(x,y)*2-1),2)*.65+Math.pow(1-Math.abs(K.noise(x*2.2+5,y*2.2)*2-1),2)*.35};
/* Renderer that steps its quality down when frames are slow */
K.renderer=function(canvas){var r;try{r=new T.WebGLRenderer({canvas:canvas,antialias:true,powerPreference:'high-performance'})}catch(e){return null}
 r.outputEncoding=T.sRGBEncoding;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=.92;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
 var tier=0,slow=0,fc=0;r.g5tier=function(){return tier};r.g5ratio=function(){return Math.min(window.devicePixelRatio||1,[2,1.5,1,.75][tier])};
 r.g5frame=function(dt,resize){if(tier>=2&&++fc%10===0)r.shadowMap.needsUpdate=true;slow=dt>.034?slow+dt:Math.max(0,slow-dt*2);if(slow>2.5&&tier<3){tier++;slow=0;if(tier>=2)r.shadowMap.autoUpdate=false;resize()}};return r};
K.sky=function(top,mid,low){var g=new T.SphereGeometry(900,24,16),m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:new T.Color(top)},b:{value:new T.Color(mid)},c:{value:new T.Color(low)}},
 vertexShader:'varying float h;void main(){h=normalize(position).y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'uniform vec3 a,b,c;varying float h;void main(){vec3 k=h>.18?mix(b,a,smoothstep(.18,.75,h)):mix(c,b,smoothstep(-.02,.18,h));gl_FragColor=vec4(k,1.);}'});
 var s=new T.Mesh(g,m);s.renderOrder=-1;return s};
K.water=function(w,d,deep,light){var m=new T.ShaderMaterial({fog:true,uniforms:T.UniformsUtils.merge([T.UniformsLib.fog,{t:{value:0},a:{value:new T.Color(deep)},b:{value:new T.Color(light)},flow:{value:new T.Vector2(0,0)}}]),
 vertexShader:'varying vec3 w;varying float vFogDepth;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;vec4 v=viewMatrix*p;vFogDepth=-v.z;gl_Position=projectionMatrix*v;}',
 fragmentShader:'uniform float t;uniform vec3 a,b;uniform vec2 flow;uniform vec3 fogColor;uniform float fogNear,fogFar;varying vec3 w;varying float vFogDepth;'
 +'float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}'
 +'void main(){vec2 p=w.xz-flow*t;float k=n(p*vec2(.10,.22)+t*.12)*.6+n(p*vec2(.35,.7)-t*.2)*.4;float s=smoothstep(.71,.76,n(p*vec2(.5,1.7)+vec2(t*.5,0.))*.6+k*.4);vec3 c=mix(a,b,k);c+=s*.28;float f=smoothstep(fogNear,fogFar,vFogDepth);gl_FragColor=vec4(mix(c,pow(fogColor,vec3(.4545)),f),1.);}'});
 var q=new T.Mesh(new T.PlaneGeometry(w,d),m);q.rotation.x=-Math.PI/2;return q};
/* Merge non-indexed coloured parts into one geometry: [geometry, hex, x,y,z, sx,sy,sz] */
K.merge=function(parts){var P=[],N=[],C=[];parts.forEach(function(p){var g=p[0].index?p[0].toNonIndexed():p[0].clone();g.scale(p[5]||1,p[6]||1,p[7]||1);g.translate(p[2]||0,p[3]||0,p[4]||0);g.computeVertexNormals();var c=K.C(p[1]),a=g.attributes.position.array;for(var i=0;i<a.length;i++){P.push(a[i]);N.push(g.attributes.normal.array[i])}for(i=0;i<a.length/3;i++)C.push(c.r,c.g,c.b)});
 var o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(P,3));o.setAttribute('normal',new T.Float32BufferAttribute(N,3));o.setAttribute('color',new T.Float32BufferAttribute(C,3));return o};
K.vmat=new T.MeshStandardMaterial({vertexColors:true,roughness:.9,flatShading:true});
K.fir=function(){var c=function(r,h){return new T.ConeGeometry(r,h,7)};return K.merge([[new T.CylinderGeometry(.18,.28,1.4,5),'#6b4a2f',0,.7,0],[c(1.7,2.6),'#1f5b41',0,2.1,0],[c(1.35,2.4),'#28704d',0,3.5,0],[c(.95,2.1),'#33855a',0,4.9,0]])};
K.leafy=function(a,b){return K.merge([[new T.CylinderGeometry(.2,.3,1.8,5),'#6d5138',0,.9,0],[new T.IcosahedronGeometry(1.5,1),a,0,2.8,0,1,.95,1],[new T.IcosahedronGeometry(1,1),b,.8,3.5,.3],[new T.IcosahedronGeometry(.9,1),a,-.8,3.3,-.3]])};
K.cloud=function(){var g=function(r){return new T.IcosahedronGeometry(r,1)};var m=new T.Mesh(K.merge([[g(5),'#ffffff',0,0,0,1.5,.6,1],[g(4),'#ffffff',6,.6,1,1.2,.7,1],[g(3.6),'#f3f8ff',-6,.2,0,1.2,.6,1],[g(3),'#ffffff',2,2.4,0]]),new T.MeshStandardMaterial({vertexColors:true,roughness:1,emissive:K.C('#9fb6d8'),emissiveIntensity:.35,flatShading:false}));return m};
K.label=function(txt,bg,fg){var c=document.createElement('canvas');c.width=c.height=128;var x=c.getContext('2d');x.fillStyle=bg;x.beginPath();x.arc(64,64,60,0,7);x.fill();x.lineWidth=7;x.strokeStyle='#fff';x.stroke();x.fillStyle=fg||'#fff';x.font='800 78px Manrope,Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,64,69);var t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return new T.Sprite(new T.SpriteMaterial({map:t,fog:false,toneMapped:false}))};
})();
