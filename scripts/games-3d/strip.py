import json,struct,sys,numpy as np
f=open(sys.argv[1],'rb').read();n=struct.unpack('<I',f[12:16])[0];j=json.loads(f[20:20+n]);B=bytearray(f[28+n:]);seen=set()
for m in j['meshes']:
    for p in m['primitives']:
        for k,i in p['attributes'].items():
            if not k.startswith('_') or i in seen:continue
            seen.add(i);a=j['accessors'][i];v=j['bufferViews'][a['bufferView']]
            if a['componentType']!=5126:continue
            c=int(a['type'][-1]);d=np.frombuffer(bytes(B[v.get('byteOffset',0)+a.get('byteOffset',0):][:a['count']*c*4]),'<f4').reshape(-1,c);q=(np.round(np.clip(d,0,1)*1023)*64).astype('<u2');B+=b'\0'*(-len(B)%4);j['bufferViews'].append({'buffer':0,'byteOffset':len(B),'byteLength':q.nbytes});B+=q.tobytes();a.update(bufferView=len(j['bufferViews'])-1,componentType=5123,normalized=True);a.pop('byteOffset',0);a.pop('min',0);a.pop('max',0)
for m in j['meshes']:
    for p in m['primitives']:
        if 'Texture' not in json.dumps(j['materials'][p.get('material',0)]):p['attributes'].pop('TEXCOORD_0',0)
B+=b'\0'*(-len(B)%4);j['buffers'][0]['byteLength']=len(B);b=json.dumps(j,separators=(',',':')).encode();b+=b' '*(-len(b)%4);open(sys.argv[2],'wb').write(struct.pack('<4sII',b'glTF',2,28+len(b)+len(B))+struct.pack('<I4s',len(b),b'JSON')+b+struct.pack('<I4s',len(B),b'BIN\0')+B)
