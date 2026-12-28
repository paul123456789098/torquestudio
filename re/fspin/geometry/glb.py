import json,struct,numpy as np
def write(path,parts):
    """parts: list of (name, v(m), n, f, color or None)"""
    bufs=[];views=[];acc=[];meshes=[];nodes=[];off=0
    def add(a,target,ct,ty,mm=False):
        nonlocal off
        b=a.tobytes(); pad=(4-len(b)%4)%4; views.append(dict(buffer=0,byteOffset=off,byteLength=len(b),target=target)); bufs.append(b+b'\0'*pad); off+=len(b)+pad
        d=dict(bufferView=len(views)-1,componentType=ct,count=len(a),type=ty)
        if mm: d['min']=a.min(0).tolist(); d['max']=a.max(0).tolist()
        acc.append(d); return len(acc)-1
    mats=[]
    for name,v,n,f,c in parts:
        at=dict(POSITION=add(v.astype(np.float32),34962,5126,'VEC3',True),NORMAL=add(n.astype(np.float32),34962,5126,'VEC3'))
        if c is not None:
            cc=np.ones((len(v),4),np.float32); cc[:,:c.shape[1]]=c; at['COLOR_0']=add(cc,34962,5126,'VEC4')
        ix=add(f.astype(np.uint32).reshape(-1,1),34963,5125,'SCALAR'); mats.append(dict(name=name)); 
        meshes.append(dict(name=name,primitives=[dict(attributes=at,indices=ix,material=len(mats)-1)])); nodes.append(dict(name=name,mesh=len(meshes)-1))
    j=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,materials=mats,accessors=acc,bufferViews=views,buffers=[dict(byteLength=off)])
    js=json.dumps(j).encode(); js+=b' '*((4-len(js)%4)%4); bn=b''.join(bufs)
    open(path,'wb').write(struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(bn))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bn),0x004E4942)+bn)
def read(path):
    b=open(path,'rb').read(); l=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+l]); bn=b[20+l+8:]
    T={5126:np.float32,5125:np.uint32,5123:np.uint16,5121:np.uint8,5120:np.int8,5122:np.int16}; W={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}; out=[]
    def get(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); t=T[a['componentType']]; w=W[a['type']]; st=v.get('byteStride',0); sz=np.dtype(t).itemsize*w
        if st and st!=sz: r=np.frombuffer(bn,np.uint8,st*(a['count']-1)+sz,o); r=np.lib.stride_tricks.as_strided(r,(a['count'],sz),(st,1)).copy().view(t).reshape(-1,w)
        else: r=np.frombuffer(bn,t,a['count']*w,o).reshape(-1,w)
        if a.get('normalized'): r=r.astype(np.float32)/np.iinfo(t).max
        return r
    for nd in j['nodes']:
        if 'mesh' not in nd: continue
        m=j['meshes'][nd['mesh']]
        for p in m['primitives']:
            at=p['attributes']; out.append((nd.get('name') or m.get('name') or j['materials'][p['material']].get('name'),get(at['POSITION']),get(at['NORMAL']),get(p['indices']).reshape(-1,3),get(at['COLOR_0']) if 'COLOR_0' in at else None,nd))
    return out
