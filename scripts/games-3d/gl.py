import json,struct,sys
for f in sys.argv[1:]:
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);A=j['accessors'];R=[]
    for m in j['meshes']:
        for p in m['primitives']:
            R.append((j['materials'][p['material']]['name'],A[p['indices']]['count']//3,A[p['attributes']['POSITION']]['count'],len(p.get('targets',[]))))
    print(f.split('/')[-1],sum(r[1] for r in R),R)
