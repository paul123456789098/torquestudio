# npz from Blender -> welded, quantised vertex/index buffers for the browser (meshopt is applied by pack.mjs)
import numpy as np,json,sys,os
def oct_enc(n):
    n=n/np.maximum(np.abs(n).sum(1,keepdims=True),1e-9); o=n[:,:2].copy(); m=n[:,2]<0; s=np.where(n[:,:2]>=0,1,-1); o[m]=((1-np.abs(n[:,[1,0]]))*s)[m]; return o
def main(names):
    os.makedirs('gen/m',exist_ok=True)
    for a in names:
        z=np.load(f'out/{a}.npz'); J=json.load(open(f'out/{a}.json')); tl=z['tl']; key=z['part'].astype(np.int64)*64+z['mat']; out=[]; blob=b''
        P=z['pos']; lo=P.min(0); hi=P.max(0); sc=float((hi-lo).max())/65534; pq=np.round((P-(lo+hi)/2)/sc).astype(np.int16); nq=np.round(oct_enc(z['nrm'])*32767).astype(np.int16); U=z['uv']; um=float(max(1e-3,np.abs(U[np.abs(U)<1e4]).max())); uq=np.round(np.clip(U/um,-1,1)*32767).astype(np.int16); u2=z['uv2'].copy(); u2[:,1]=1-u2[:,1]; aq=np.round(np.clip(u2,0,1)*65535).astype(np.uint16)
        V=np.zeros((len(P),10),np.int16); V[:,0:3]=pq; V[:,4:6]=nq; V[:,6:8]=uq; V[:,8:10]=aq.view(np.int16)
        for k in np.unique(key):
            L=tl[key==k].ravel(); vv=V[L]; u,inv=np.unique(vv.view(np.dtype((np.void,20))).ravel(),return_inverse=True); vb=u.tobytes(); ib=inv.astype(np.uint32).tobytes(); ps=P[L]
            out.append(dict(part=J['parts'][int(k//64)],mat=J['mats'][int(k%64)],nv=len(u),ni=len(inv),vo=len(blob),io=len(blob)+len(vb),bb=[ps.min(0).round(3).tolist(),ps.max(0).round(3).tolist()])); blob+=vb+ib
        json.dump(dict(name=a,scale=sc,center=((lo+hi)/2).tolist(),uvs=um,meshes=out,extra=J['extra'],wall=J.get('wall')),open(f'gen/m/{a}.raw.json','w')); open(f'gen/m/{a}.raw','wb').write(blob); print(a,len(out),'meshes',sum(o['nv'] for o in out),'verts',sum(o['ni'] for o in out)//3,'tris',len(blob)//1024,'KB raw')
main(sys.argv[1:])
