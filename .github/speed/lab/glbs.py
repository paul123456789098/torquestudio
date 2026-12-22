import sys,os,json,struct,subprocess,re
def info(p):
    b=open(p,'rb').read()
    if b[:2]==b'\x1f\x8b':
        import gzip; b=gzip.decompress(b)
    if b[:4]!=b'glTF': return None
    n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); tri=0; ver=0
    for m in j.get('meshes',[]):
        for q in m['primitives']:
            a=j['accessors'][q['indices']]['count'] if 'indices' in q else j['accessors'][q['attributes']['POSITION']]['count']; tri+=a//3; ver+=j['accessors'][q['attributes']['POSITION']]['count']
    mt=[(m.get('name','')[:18],'T' if 'baseColorTexture' in m.get('pbrMetallicRoughness',{}) else '-', 'N' if 'normalTexture' in m else '-','M' if 'metallicRoughnessTexture' in m.get('pbrMetallicRoughness',{}) else '-') for m in j.get('materials',[])]
    return dict(KB=len(b)//1024,images=len(j.get('images',[])),textures=len(j.get('textures',[])),materials=len(mt),meshes=len(j.get('meshes',[])),nodes=len(j.get('nodes',[])),tri=tri,verts=ver,anim=len(j.get('animations',[])),mats=' '.join(a+':'+b+c+d for a,b,c,d in mt)[:400])
A,B=sys.argv[1:3]
for site in sorted(os.listdir(A+'/lp/site')):
    for root,lab in ((A,'old'),(B,'new')):
        d=f'{root}/lp/site/{site}'; L=[]
        for r,_,fs in os.walk(d):
            for f in fs:
                if f.endswith(('.glb','.glb.gz')): L.append(os.path.join(r,f))
        for p in sorted(L):
            i=info(p)
            if i: print(f'{site:7s} {lab} {os.path.basename(p):22s}',{k:v for k,v in i.items() if k!='mats'}); print('              ',i['mats']) if '-v' in sys.argv else None
