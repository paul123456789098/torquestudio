# all meshes in one compressed file: quantised, delta coded, bytes split, gzip. read back by src/gl/geo.js
from common import *
import json,gzip,struct
G='/home/claude/work/geo/'; OUT='/home/claude/torquestudio/re/undergrove/assets/geo.bin'
hdr={}; blob=bytearray()
def enc(a):   # a: integer array (n, c)
    a=np.asarray(a); w=a.dtype.itemsize; u=a.view({1:np.uint8,2:np.uint16,4:np.uint32}[w]); d=u.copy(); d[1:]=u[1:]-u[:-1]; b=d.T.copy().view(np.uint8).reshape(a.shape[1],a.shape[0],w); return b.transpose(0,2,1).tobytes()
def put(mesh,name,a,extra=None):
    a=np.asarray(a); a=a[:,None] if a.ndim==1 else a; t={np.dtype('uint8'):'u8',np.dtype('int8'):'i8',np.dtype('uint16'):'u16',np.dtype('int16'):'i16',np.dtype('uint32'):'u32'}[a.dtype]; hdr.setdefault(mesh,{})[name]=dict(t=t,c=int(a.shape[1]),n=int(a.shape[0]),o=len(blob),**(extra or {})); blob.extend(enc(a))
def pos(mesh,v): lo=v.min(0); s=(v.max(0)-lo).max()/65535; put(mesh,'position',np.round((v-lo)/s).astype(np.uint16),dict(lo=[float(x) for x in lo],s=float(s)))
def nor(mesh,n,name='normal'): put(mesh,name,np.round(np.clip(n,-1,1)*32767).astype(np.int16))
def order(v,f):   # neighbours next to each other: better deltas, better cache use
    cen=v[f].mean(1); lo=v.min(0); q=((cen-lo)/((v.max(0)-lo).max()+1e-9)*1023).astype(np.uint64)
    def sp(x): x=(x|(x<<16))&0x030000FF; x=(x|(x<<8))&0x0300F00F; x=(x|(x<<4))&0x030C30C3; x=(x|(x<<2))&0x09249249; return x
    f=f[np.argsort(sp(q[:,0])|(sp(q[:,1])<<1)|(sp(q[:,2])<<2),kind='stable')]; _,first=np.unique(f.ravel(),return_index=True); used=np.unique(f); o=used[np.argsort(first)]; r=np.full(len(v),-1); r[o]=np.arange(len(o)); return o,r[f]
def index(mesh,f,n): put(mesh,'index',f.reshape(-1,3).astype(np.uint16 if n<65536 else np.uint32))
z=np.load(G+'plant.npz'); f=z['f']; o=np.arange(len(z['v'])); fi=f
pos('plant',z['v']); nor('plant',z['n']); put('plant','uv',np.round(np.clip(z['u'],0,1)*65535).astype(np.uint16)); c=np.round(np.sqrt(np.clip(z['c'],0,1))*255).astype(np.uint8); put('plant','color',np.concatenate([c,z['m'][:,None].astype(np.uint8)],1)); put('plant','ao',np.stack([z['ao'],z['aob'],np.clip(z['fx']/1.7,0,1),0*z['ao']],1).clip(0,1).__mul__(255).round().astype(np.uint8)); index('plant',fi,len(z['v']))
for n in('panel_closed','panel_open'):
    z=np.load(G+n+'.npz'); o,f=order(z['co'],z['tri']); pos(n,z['co'][o]); index(n,f,len(o))
z=np.load(G+'tab.npz'); reset(); ob=mesh_obj('tab',z['co'],z['tri']); m=ob.modifiers.new('d','DECIMATE'); m.ratio=.075; dg=bpy.context.evaluated_depsgraph_get(); me=ob.evaluated_get(dg).to_mesh(); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); me.calc_loop_triangles(); t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3)
def lite(src,ratio):
    ob=mesh_obj('l',src[0],src[1]); m=ob.modifiers.new('d','DECIMATE'); m.ratio=ratio; dg=bpy.context.evaluated_depsgraph_get(); me=ob.evaluated_get(dg).to_mesh(); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); me.calc_loop_triangles(); t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); return v.reshape(-1,3),t.reshape(-1,3)
q=np.load(G+'panel_closed.npz'); pv,pt=lite((q['co'],q['tri']),.17); o,f=order(pv,pt); pos('panel_lite',pv[o]); index('panel_lite',f,len(o)); log('panel_lite',len(o),len(f))
v2,t2=lite((z['co'],z['tri']),.024)
# normals from the dense original, so the coarse mesh still shades like the fine one
from scipy.spatial import cKDTree
co,tri=z['co'],z['tri']; fn=np.cross(co[tri[:,1]]-co[tri[:,0]],co[tri[:,2]]-co[tri[:,0]]); vn=np.zeros_like(co); [np.add.at(vn,tri[:,k],fn) for k in range(3)]; vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9; _,ii=cKDTree(co).query(v,k=6); n=vn[ii].mean(1); n/=np.linalg.norm(n,axis=1,keepdims=True)
o,f=order(v,t); pos('tab',v[o]); nor('tab',n[o]); index('tab',f,len(o)); _,i2=cKDTree(co).query(v2,k=6); n2=vn[i2].mean(1); n2/=np.linalg.norm(n2,axis=1,keepdims=True); o2,f2=order(v2,t2); pos('tab_lite',v2[o2]); nor('tab_lite',n2[o2]); index('tab_lite',f2,len(o2)); log('tab_lite',len(o2),len(f2)); log('tab',len(o),len(f))
h=json.dumps(hdr,separators=(',',':')).encode(); raw=struct.pack('<I',len(h))+h+bytes(blob); open(OUT,'wb').write(gzip.compress(raw,9)); log('raw',len(raw)//1024,'KB gz',os.path.getsize(OUT)//1024,'KB')
