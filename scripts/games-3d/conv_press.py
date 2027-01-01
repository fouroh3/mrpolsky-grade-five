import subprocess,re
R='/home/user/mrpolsky-grade-five';P='site/interactives/game-stop-the-press/index.html'
s=subprocess.run(['git','show','origin/main:'+P],cwd=R,capture_output=True,text=True).stdout
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80];s=s.replace(a,b,n)
def cut(a,b,new,keep_b=True):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j if keep_b else j+len(b):]
rep('<script src="../../assets/games/kit3d.js"></script>','<script src="../../assets/games/kit3d.js"></script>'+''.join('<script src="../../assets/games/3d/%s.js"></script>'%f for f in('GLTFLoader','RGBELoader','meshopt_decoder','real3d','stage')))
rep('<style>','<style>#cv{background:#120f0c}#cv.wait{opacity:0}.ld{position:fixed;inset:auto 0 18px;text-align:center;color:#fff;font:700 15px Manrope,system-ui,sans-serif;text-shadow:0 1px 4px #000;z-index:2;pointer-events:none}body:has(.ld){background:#120f0c url(../../assets/games/3d/press/poster.jpg) center/cover no-repeat}')
# news photos: pictures rendered in Blender, printed as dots
cut('/* ---- News photos','/* ---- The press room ---- */','''/* ---- News photos: rendered pictures, printed as black and white dots ---- */
var PHOTO={};function dots(st){return new Promise(function(ok,no){var im=new Image();im.onload=function(){var W=480,H=338,c2=document.createElement('canvas');c2.width=W;c2.height=H;var x=c2.getContext('2d',{willReadFrequently:true}),q=Math.max(W/im.width,H/im.height);x.drawImage(im,(W-im.width*q)/2,(H-im.height*q)/2,im.width*q,im.height*q);var d=x.getImageData(0,0,W,H).data,out=document.createElement('canvas'),F=3;out.width=W*F;out.height=H*F;var o=out.getContext('2d');o.fillStyle='#e9e9e5';o.fillRect(0,0,W*F,H*F);o.fillStyle='#161616';var g=2,co=.7071;o.beginPath();
 for(var i=-W;i<W*1.5;i+=g)for(var j=-W;j<W*1.5;j+=g){var X=(i-j)*co+W*.1,Y=(i+j)*co;if(X<0||Y<0||X>=W||Y>=H)continue;var k=(Math.floor(Y)*W+Math.floor(X))*4,L=(d[k]*.3+d[k+1]*.59+d[k+2]*.11)/255,r=Math.sqrt(1-Math.max(0,Math.min(1,(L-.03)*1.1)))*g*F*.68;if(r<.5)continue;o.moveTo(X*F+r,Y*F);o.arc(X*F,Y*F,r,0,6.29)}o.fill();PHOTO[st.id]=out.toDataURL('image/jpeg',.82);PHOTO[st.id+'_c']=out;ok()};im.onerror=no;im.src='../../assets/games/3d/press/'+st.id+'.webp'})}
''')
cut('/* ---- The press room ---- */','/* the printed papers','''/* ---- The press room: modelled and lit in Blender (scripts/games-3d/press.py) ---- */
var scene=new T.Scene(),cam=new T.PerspectiveCamera(36,1,.5,300),X3={scene:scene,cam:cam,R:R,cv:cv,test:{},snap:function(){snap=true}};
var ST=Stage(X3,{dir:'press',say:'Warming up the press',scale:1,back:'#0d1016',exposure:1.5,key:{color:'#ffe2b8',i:.9,at:[-8,24,22],to:[0,2,0],angle:.75,far:60}}),key=ST.key;
var rolls=[],gears=[],lights=[];
var city=new T.Mesh(new T.PlaneGeometry(90,24),new T.MeshBasicMaterial({map:ST.flat('press/city.webp'),fog:false}));city.position.set(0,11,-20);city.material.map.wrapS=T.MirroredRepeatWrapping;city.material.map.repeat.set(2.4,.9);scene.add(city);
var built=ST.build({big:true,props:true,loose:true,k:5,pk:4.5,lk:3.2,shade:.75,each:function(m){if(m.metalness>.5)m.envMapIntensity=2.2}}).then(function(){function put(L,n,x,y,z,d,r){var g=ST.copy(n);g.position.set(x,y,z);g.userData.d=d;g.userData.r=r;scene.add(g);L.push(g)}
 [-9,-1.6].forEach(function(x){put(rolls,'rollA',x-1.15,5.55,0,1,.95);put(rolls,'rollA',x+1.15,5.55,0,-1,.95);put(rolls,'rollB',x-1.15,2.7,0,1,1.02);put(rolls,'rollB',x+1.15,2.7,0,-1,1.02);put(rolls,'rollC',x,4.12,0,1,.52);put(gears,'gearA',x-1.15,2.7,3.2,1/1.15,1.15);put(gears,'gearB',x+1.05,2.7,3.2,-1/.98,.98);put(gears,'gearC',x,5.4,3.2,1/1.3,1.3)});
 ;[['folk/printer',8.8,-3.2,.25],['folk/editor',20.6,-4.4,-.3]].forEach(function(a){var u=ST.person(a[0],2.25);u.g.position.set(a[1],0,a[2]);u.g.rotation.y=a[3];u.mood='sit';scene.add(u.g)});put(rolls,'reel',-15.6,2.5,0,1,2.1)});
''')
rep('x.drawImage(PHOTO[st.id+\'_c\'],16,y,480,250)','if(PHOTO[st.id+\'_c\'])x.drawImage(PHOTO[st.id+\'_c\'],16,y,480,250)')
rep('key.position.set(L0.x-8,20,16);key.target.position.set(L0.x,2,0);','key.position.set(L0.x-7,23,20);key.target.position.set(L0.x,2,0);ST.tick(dt,time);')
rep("window.__press={","window.__press=X3.test={")
i=s.rindex('})();\n</script>');s=s[:i]+"ST.go([built].concat(STORIES.map(dots))).then(function(){if(view==='home')printTex(STORIES[0],STORIES[0].heads[0])});\n"+s[i:]
open(R+'/'+P,'w').write(s)
