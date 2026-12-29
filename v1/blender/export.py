# meshes -> compact binary for the page: int16 positions (1/1000 cm), int8 normals, int16 uv (1/500 cm), material and occlusion bytes, delta indices
import numpy as np, struct, zlib, bpy
def export(objs,path,mats,ao=None,scale=1000.,uvs=500.):
    """objs: evaluated mesh objects; mats: {material name: id}; y up on export (x,z,-y)"""
    P=[];Nn=[];U=[];M=[];A=[];I=[];base=0
    dg=bpy.context.evaluated_depsgraph_get()
    for o in objs:
        e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); W=np.array(o.matrix_world); n=len(me.loops)
        vi=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)@W[:3,:3].T+W[:3,3]
        nr=np.empty(n*3,np.float32); me.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3)@np.linalg.inv(W[:3,:3]).T.T; nr=nr@np.eye(3); nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
        uv=np.zeros(n*2,np.float32)
        if me.uv_layers: me.uv_layers[0].data.foreach_get('uv',uv)
        uv=uv.reshape(-1,2); mi=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('material_index',mi); lp=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('loops',lp); tp=np.empty(len(me.loop_triangles),np.int32); me.loop_triangles.foreach_get('polygon_index',tp)
        ml=np.zeros(n,np.int32); ids=np.array([mats[m.name] if m else 0 for m in me.materials] or [0]); ml[lp]=np.repeat(ids[mi[tp]],3)
        col=np.full(n,255,np.int32)
        ca=me.color_attributes.get('ao') if len(me.color_attributes) else None
        if ca:
            c=np.empty(len(ca.data)*4,np.float32); ca.data.foreach_get('color',c); c=c.reshape(-1,4)[:,0]; col=np.clip((c if ca.domain=='CORNER' else c[vi])*255,0,255).astype(np.int32)
        pos=co[vi]; pos=np.stack([pos[:,0],pos[:,2],-pos[:,1]],1); nn=np.stack([nr[:,0],nr[:,2],-nr[:,1]],1)
        K=np.hstack([np.round(pos*scale),np.round(nn*127),np.round(uv*uvs),ml[:,None],np.round(col[:,None]/4)*4]).astype(np.int32); q,inv=np.unique(K,axis=0,return_inverse=True); inv=inv.ravel()[lp]
        # order by first use: small index deltas
        _,first=np.unique(inv,return_index=True); order=np.argsort(first); rk=np.empty(len(order),np.int64); rk[order]=np.arange(len(order)); q=q[order]; inv=rk[inv]
        P.append(q[:,:3]);Nn.append(q[:,3:6]);U.append(q[:,6:8]);M.append(q[:,8]);A.append(q[:,9]);I.append(inv+base); base+=len(q); e.to_mesh_clear()
    P=np.vstack(P);Nn=np.vstack(Nn);U=np.vstack(U);M=np.hstack(M);A=np.hstack(A);I=np.hstack(I); assert np.abs(P).max()<32767 and np.abs(U).max()<32767,(np.abs(P).max(),np.abs(U).max())
    d=lambda a:np.diff(a,axis=0,prepend=a[:1]*0).astype(np.int16)
    def planes(a): b=a.T.ravel().astype(np.int16); return (b&255).astype(np.uint8).tobytes()+((b>>8)&255).astype(np.uint8).tobytes()
    di=np.diff(I,prepend=0); zz=((di<<1)^(di>>63)).astype(np.uint32); ib=b''.join(((zz>>(8*k))&255).astype(np.uint8).tobytes() for k in range(3))
    raw=struct.pack('<II',len(P),len(I))+planes(d(P))+np.diff(Nn,axis=0,prepend=Nn[:1]*0).astype(np.int8).T.tobytes()+planes(d(U))+M.astype(np.uint8).tobytes()+A.astype(np.uint8).tobytes()+ib
    z=zlib.compressobj(9,zlib.DEFLATED,-15); z=z.compress(raw)+z.flush(); open(path,'wb').write(z); print('export',path,'verts',len(P),'tris',len(I)//3,'bytes',len(z))
