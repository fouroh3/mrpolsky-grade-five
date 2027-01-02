"""small changes to materials after the bake"""
import json,struct
f='/tmp/v/rt/dig/raw-loose.glb';d=open(f,'rb').read();n=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+n]);rest=d[20+n:]
for m in j['materials']:
    m['name']={'bone':'paintbone','hs1':'painthoo'}.get(m['name'],m['name']);c={'rside':[.74,.6,.5,1],'rtop':[.8,.68,.58,1],'canvas':[.86,.82,.76,1]}.get(m['name'])
    if c:m['pbrMetallicRoughness']['baseColorFactor']=c
b=json.dumps(j).encode();b+=b' '*(-len(b)%4);open(f,'wb').write(b'glTF'+struct.pack('<III',2,20+len(b)+len(rest),len(b))+b'JSON'+b+rest)
