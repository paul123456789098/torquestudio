# builds street.blend (the open Bistro street, CC BY 4.0, Amazon Lumberyard 2017) out of its glTF: one mesh per part, instances, my own materials
import bpy,json,os,sys,numpy as np,re
from mathutils import Matrix,Quaternion,Vector
S='/home/claude/lib/nb/'; g=json.load(open(S+'bistro.gltf')); buf=np.fromfile(S+'bistro.bin',np.uint8)
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def acc(i):
    a=g['accessors'][i]; bv=g['bufferViews'][a['bufferView']]; t=CT[a['componentType']]; n=NC[a['type']]; o=bv.get('byteOffset',0)+a.get('byteOffset',0); st=bv.get('byteStride',0); sz=np.dtype(t).itemsize*n
    if st and st!=sz:
        r=np.lib.stride_tricks.as_strided(buf[o:o+st*(a['count']-1)+sz],(a['count'],sz),(st,1)); v=np.ascontiguousarray(r).view(t).reshape(a['count'],n)
    else: v=np.frombuffer(buf,t,a['count']*n,o).reshape(a['count'],n)
    if a.get('normalized'): v=v.astype(np.float32)/np.iinfo(t).max
    return v
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
T=sys.argv[-1] if sys.argv[-1] in('t2k','t512') else 't512'; TD='/home/claude/lib/'+T+'/'
def iname(tx):
    t=g['textures'][tx]; s=t.get('extensions',{}).get('MSFT_texture_dds',{}).get('source',t.get('source')); return g['images'][s]['uri'].replace('/','__').rsplit('.',1)[0]
mats=[]
for m in g['materials']:
    M=bpy.data.materials.new(m['name']); p=m.get('pbrMetallicRoughness',{}); d={}; e=m.get('extensions',{}); q=e.get('KHR_materials_pbrSpecularGlossiness',{})
    if 'diffuseTexture' in q: d['col']=iname(q['diffuseTexture']['index'])
    elif 'baseColorTexture' in p: d['col']=iname(p['baseColorTexture']['index'])
    if 'normalTexture' in m: d['nor']=iname(m['normalTexture']['index'])
    if 'emissiveTexture' in m: d['emi']=iname(m['emissiveTexture']['index'])
    if 'specularGlossinessTexture' in q: d['spc']=iname(q['specularGlossinessTexture']['index'])
    d.update(bc=q.get('diffuseFactor',p.get('baseColorFactor',[1,1,1,1])),r=1-q.get('glossinessFactor',1-p.get('roughnessFactor',.5)),sp=q.get('specularFactor',[1,1,1]),em=m.get('emissiveFactor',[0,0,0]),am=m.get('alphaMode','OPAQUE'),ac=m.get('alphaCutoff',.5),tr=e.get('KHR_materials_transmission',{}).get('transmissionFactor',0),ds=m.get('doubleSided',False))
    M['ll']=json.dumps(d); mats.append(M)
meshes=[]
for k,m in enumerate(g['meshes']):
    me=bpy.data.meshes.new('m%d'%k); V=[];F=[];U=[];MI=[];off=0;NN=[];ml=[]
    for pr in m['primitives']:
        A=pr['attributes']; v=acc(A['POSITION']).astype(np.float32); f=acc(pr['indices']).reshape(-1,3).astype(np.int64)
        u=acc(A['TEXCOORD_0']).astype(np.float32) if 'TEXCOORD_0' in A else np.zeros((len(v),2),np.float32); n=acc(A['NORMAL']).astype(np.float32) if 'NORMAL' in A else None
        V.append(np.stack([v[:,0],-v[:,2],v[:,1]],1)); U.append(np.stack([u[:,0],1-u[:,1]],1)); NN.append(np.stack([n[:,0],-n[:,2],n[:,1]],1) if n is not None else np.zeros_like(v)); F.append(f+off); off+=len(v)
        MI.append(np.full(len(f),len(ml),np.int32)); ml.append(pr.get('material'))
    V=np.concatenate(V);F=np.concatenate(F);U=np.concatenate(U);MI=np.concatenate(MI);NN=np.concatenate(NN)
    me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.polygons.foreach_set('material_index',MI)
    uv=me.uv_layers.new(name='uv'); uv.data.foreach_set('uv',U[F.ravel()].ravel()); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(); me.validate(clean_customdata=False)
    if len(me.polygons)==len(F):
        me.normals_split_custom_set(NN[F.ravel()].tolist())
    for q in ml: me.materials.append(mats[q] if q is not None else None)
    meshes.append(me)
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))); Ci=C.inverted(); N=g['nodes']; cols={}
def mat(n):
    if 'matrix' in n: m=n['matrix']; return Matrix([m[i::4] for i in range(4)])
    t=n.get('translation',[0,0,0]);r=n.get('rotation',[0,0,0,1]);s=n.get('scale',[1,1,1]); return Matrix.Translation(t)@Quaternion((r[3],r[0],r[1],r[2])).to_matrix().to_4x4()@Matrix.Diagonal((*s,1))
cnt=0
def walk(i,M,path):
    global cnt
    n=N[i]; W=M@mat(n); nm=n.get('name') or ''; p=path+[nm] if nm and nm not in('RootNode','Level') and not nm.startswith('subset') else path
    if 'mesh' in n:
        o=bpy.data.objects.new((p[1] if len(p)>1 else p[0]) if p else 'x',meshes[n['mesh']]); o.matrix_world=C@W@Ci; o['path']='/'.join(p); c=p[0] if p else 'x'
        if c not in cols: cols[c]=bpy.data.collections.new(c); sc.collection.children.link(cols[c])
        cols[c].objects.link(o); cnt+=1
    if 'camera' in n:
        cd=bpy.data.cameras.new('scout'); cd.sensor_fit='HORIZONTAL'; o=bpy.data.objects.new('scout',cd); o.matrix_world=C@W; sc.collection.objects.link(o)
    for k in n.get('children',[]): walk(k,W,p)
for r in g['scenes'][0]['nodes']: walk(r,Matrix.Identity(4),[])
print('objects',cnt,'tris',sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'),'unique',sum(len(m.polygons) for m in meshes))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/lib/street.blend',compress=True); print(os.path.getsize('/home/claude/lib/street.blend')/1e6)
