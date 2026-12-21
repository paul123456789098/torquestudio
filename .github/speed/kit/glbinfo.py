import json,struct,sys,base64,re
def info(b,name):
    if b[:4]!=b'glTF': print(name,'not glb',b[:20]); return
    ln=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+ln])
    bv=j.get('bufferViews',[]); imgs=j.get('images',[])
    isz=sum(bv[i['bufferView']]['byteLength'] for i in imgs if 'bufferView' in i)
    tot=len(b)
    prim=sum(len(m['primitives']) for m in j.get('meshes',[]))
    acc=j.get('accessors',[])
    verts=0;tris=0
    for m in j.get('meshes',[]):
        for p in m['primitives']:
            if 'POSITION' in p['attributes']: verts+=acc[p['attributes']['POSITION']]['count']
            if 'indices' in p: tris+=acc[p['indices']]['count']//3
    print(f"{name}: {tot//1024}K  json {ln//1024}K  images {len(imgs)} = {isz//1024}K {[ (i.get('mimeType','?').split('/')[-1], bv[i['bufferView']]['byteLength']//1024) for i in imgs if 'bufferView' in i][:12]}  geom+anim ~{(tot-isz-ln)//1024}K  meshes {len(j.get('meshes',[]))} prims {prim} verts {verts} tris {tris} nodes {len(j.get('nodes',[]))} anims {len(j.get('animations',[]))} ext {j.get('extensionsUsed')}")
if __name__=='__main__':
    for f in sys.argv[1:]:
        if f.endswith('.html'):
            s=open(f,encoding='utf8',errors='replace').read()
            for k,m in enumerate(re.finditer(r'"(?:data:[a-z/.-]+;base64,)?(Z2xURg[A-Za-z0-9+/=]{1000,})"',s)):
                info(base64.b64decode(m.group(1)),f+'#inline%d'%k)
        else: info(open(f,'rb').read(),f)
