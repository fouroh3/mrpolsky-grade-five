"""shared bits for the converters: start from the published page and swap its art"""
import subprocess
R='/home/user/mrpolsky-grade-five'
class Page:
    def __init__(z,name,poster):
        z.f='site/interactives/game-'+name+'/index.html';z.s=subprocess.run(['git','-C',R,'show','3a10ad3:'+z.f] if 0 else ['git','-C',R,'show','origin/main:'+z.f],capture_output=True,text=True).stdout
        sc=''.join('<script src="../../assets/games/3d/%s.js"></script>'%f for f in('GLTFLoader','RGBELoader','meshopt_decoder','real3d','stage'));k='shell' if 'games/shell.js' in z.s else 'kit3d'
        z.rep('<script src="../../assets/games/%s.js"></script>'%k,'<script src="../../assets/games/%s.js"></script>'%k+sc);z.rep('</style>','body{background-image:url(../../assets/games/3d/%s/poster.jpg);background-size:cover;background-position:center}%s\n</style>'%(poster,'' if k=='shell' else '#cv.wait{opacity:0}.ld{position:fixed;inset:auto 0 18px;text-align:center;color:#fff;font:700 15px Manrope,system-ui,sans-serif;text-shadow:0 1px 4px #000;z-index:2;pointer-events:none}'))
    def rep(z,a,b,n=1):
        assert z.s.count(a)>=1,'not found: '+a[:90];z.s=z.s.replace(a,b,n)
    def cut(z,a,b,new):
        i=z.s.index(a);j=z.s.index(b,i);z.s=z.s[:i]+new+z.s[j:]
    def save(z):open(R+'/'+z.f,'w').write(z.s)
