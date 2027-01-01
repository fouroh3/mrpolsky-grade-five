"""python ph.py tex|hdri|model name [res] -> /tmp/v/ph/name/"""
import json,sys,os,urllib.request,concurrent.futures as cf
UA={'User-Agent':'Mozilla/5.0'}
def get(u,f=None):
    r=urllib.request.Request(u,headers=UA);d=urllib.request.urlopen(r,timeout=60).read()
    if f:os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'wb').write(d)
    return d
def one(a):
    kind,n,res=a;D='/tmp/v/ph/'+n+'/'
    j=json.loads(get('https://api.polyhaven.com/files/'+n));J=[]
    if kind=='hdri':J=[(j['hdri'][res]['hdr']['url'],D+n+'.hdr')]
    if kind=='tex':
        for k,o in(('Diffuse','diff'),('nor_gl','nor'),('Rough','rough'),('AO','ao'),('Displacement','disp'),('arm','arm'),('Metal','metal')):
            if k in j and o in('diff','nor','rough'):J.append((j[k][res]['jpg']['url'],D+o+'.jpg'))
    if kind=='model':
        g=j['gltf'][res]['gltf'];J=[(g['url'],D+n+'.gltf')]+[(v['url'],D+k) for k,v in g['include'].items()]
    for u,f in J:
        if not os.path.exists(f):get(u,f)
    return n,len(J)
L=[]
for a in sys.argv[1:]:
    p=a.split(':');L.append((p[0],p[1],p[2] if len(p)>2 else '1k'))
with cf.ThreadPoolExecutor(8) as e:
    for f in [e.submit(one,a) for a in L]:
        try:print(f.result())
        except Exception as x:print('ERR',x)
