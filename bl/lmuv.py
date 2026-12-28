# own lightmap unwrap: planar charts on one world-aligned texel lattice, thin strips ride on their neighbour
from kit import *
import bmesh, ctypes as CT
try: SKY=CT.CDLL('/home/claude/og/bl/libsky.so')
except OSError: SKY=None
def kill(o,pred):
    """delete faces nobody will ever see; pred(center,normal) in site coordinates"""
    bm=bmesh.new(); bm.from_mesh(o.data); d=[f for f in bm.faces if pred(unP(f.calc_center_median()),unP(f.normal))]; bmesh.ops.delete(bm,geom=d,context='FACES'); bm.to_mesh(o.data); bm.free(); return o
def slice_mesh(o,L):
    bm=bmesh.new(); bm.from_mesh(o.data); vs=np.array([v.co[:] for v in bm.verts]); lo,hi=vs.min(0),vs.max(0)
    for ax in (0,1):
        for k in range(math.floor(lo[ax]/L)+1,math.ceil(hi[ax]/L)):
            co=[0,0,0]; no=[0,0,0]; co[ax]=k*L; no[ax]=1; bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-5,plane_co=co,plane_no=no)
    bm.to_mesh(o.data); bm.free()
def lm_unwrap(o,res,L=6.4,pad=2,boost=None,reserve=0,soft=()):
    slice_mesh(o,L); me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); F=bm.faces; nf=len(F)
    N=np.array([unP(f.normal) for f in F]); C=np.array([unP(f.calc_center_median()) for f in F]); A=np.array([f.calc_area() for f in F]); par=list(range(nf)); lay=bm.faces.layers.int.get('oid'); OID=np.array([f[lay] if lay else 0 for f in F]); SOFT=np.isin(OID,list(soft)); dom=np.abs(N).argmax(1)*2+(np.take_along_axis(N,np.abs(N).argmax(1)[:,None],1)[:,0]>0)
    def fd(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    def onslice(e):
        a,b=e.verts[0].co,e.verts[1].co
        for ax in (0,1):
            if abs(a[ax]-b[ax])<1e-5 and abs(a[ax]/L-round(a[ax]/L))<2e-6: return True
        return False
    nb=[set() for _ in range(nf)]
    for e in bm.edges:
        fs=e.link_faces
        if len(fs)==2:
            i,j=fs[0].index,fs[1].index; nb[i].add(j); nb[j].add(i)
            if SOFT[i] and SOFT[j] and OID[i]==OID[j]:
                if dom[i]==dom[j] and not onslice(e): par[fd(i)]=fd(j)
                continue
            if N[i]@N[j]>.99995 and abs((C[i]-C[j])@N[i])<2e-4 and not onslice(e): par[fd(i)]=fd(j)
    root=np.array([fd(i) for i in range(nf)]); groups={}
    for i,r in enumerate(root): groups.setdefault(r,[]).append(i)
    from bake import frame
    G=[]
    for r,ix in groups.items():
        big=max(ix,key=lambda i:A[i]); nn=N[big].copy()
        if SOFT[big]: nn=np.eye(3)[dom[big]//2]*(1 if dom[big]%2 else -1)
        T,B=frame(nn[None]); T,B=T[0],B[0]; pts=np.array([unP(v.co) for i in ix for v in F[i].verts]); uv=np.stack([pts@T,pts@B],1); G.append(dict(ix=ix,T=T,B=B,n=N[big],lo=uv.min(0),hi=uv.max(0),area=A[ix].sum(),host=None,k=1.0))
    gi=np.empty(nf,int)
    for k,g in enumerate(G): gi[g['ix']]=k
    if boost:
        for g in G: g['k']=boost(C[g['ix']].mean(0),g['n'])
    def pack(dn):
        rects=[]
        for k,g in enumerate(G):
            d=dn*g['k']; g['host']=None; w,h=(g['hi']-g['lo'])*d
            if min(w,h)<2.0:
                cand=[gi[j] for i in g['ix'] for j in nb[i] if gi[j]!=k]; cand=[c for c in cand if min((G[c]['hi']-G[c]['lo'])*dn*G[c]['k'])>=2.0]
                if cand: g['host']=max(cand,key=lambda c:G[c]['area']); continue
            o0=np.floor(g['lo']*d).astype(int); sz=np.ceil(g['hi']*d).astype(int)-o0; g['o']=o0; rects.append((int(sz[1])+2*pad,int(sz[0])+2*pad,k))
        rects.sort(key=lambda r:(-r[0],-r[1])); n=len(rects); w=np.array([r[1] for r in rects],np.int32); h=np.array([r[0] for r in rects],np.int32); ox=np.zeros(n,np.int32); oy=np.zeros(n,np.int32); I=CT.POINTER(CT.c_int)
        if not SKY.pack(n,w.ctypes.data_as(I),h.ctypes.data_as(I),res,res,reserve,ox.ctypes.data_as(I),oy.ctypes.data_as(I)): return False
        for (hh,ww,k),x,y in zip(rects,ox,oy): G[k]['p']=(int(x)+pad,int(y)+pad)
        return True
    a,b=2.0,900.0
    for _ in range(22):
        c=(a+b)/2
        if pack(c): a=c
        else: b=c
    pack(a); dn=a; bm.free()
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
    uvl=me.uv_layers.new(name='uv1'); data=np.empty((len(me.loops),2),np.float32)
    for k,g in enumerate(G):
        h=G[g['host']] if g['host'] is not None else g; d=dn*h['k']; off=np.array(h.get('p',(0,0)))-np.array(h.get('o',(0,0)))
        for i in g['ix']:
            for l in me.polygons[i].loop_indices:
                p=np.array(unP(me.vertices[me.loops[l].vertex_index].co)); data[l]=((p@h['T'])*d+off[0],(p@h['B'])*d+off[1])
    data/=res; uvl.data.foreach_set('uv',data.ravel()); print('UNWRAP',o.name,'charts',sum(g['host'] is None for g in G),'density',round(dn,1),'texel/m, fill',round(float(sum(g['area']*(dn*g['k'])**2 for g in G if g['host'] is None)/res**2),2)); return dn
