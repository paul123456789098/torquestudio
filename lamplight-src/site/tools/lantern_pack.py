# joins vertices, quantises, compresses the lantern
import numpy as np,json,subprocess,os,sys
src=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); RAW=HERE+'/../raw'; M=json.load(open(src+'/lantern.json')); V=np.fromfile(src+'/lantern_v.f32',np.float32).reshape(-1,9); I=np.fromfile(src+'/lantern_i.u32',np.uint32)
lo=V[:,:3].min(0); hi=V[:,:3].max(0); out=[]; ix=[]; parts=[]; vb=ib=0; inn=V[:,7]; IM=float(np.percentile(inn,99.9)); print('inner max',IM)
def curv(P,T):
    """how much every point sticks out: worn edges of the paint"""
    k,inv=np.unique(np.round(P/2e-5).astype(np.int64),axis=0,return_inverse=True); inv=inv.reshape(-1); Q=np.zeros((len(k),3)); np.add.at(Q,inv,P); Q/=np.bincount(inv,minlength=len(k))[:,None]; t=inv[T]; t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
    fn=np.cross(Q[t[:,1]]-Q[t[:,0]],Q[t[:,2]]-Q[t[:,0]]); N=np.zeros_like(Q); [np.add.at(N,t[:,j],fn/np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12)) for j in range(3)]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]); e=np.unique(np.sort(e,1),axis=0); d=Q[e[:,0]]-Q[e[:,1]]; l=np.linalg.norm(d,axis=1); d/=np.maximum(l,1e-9)[:,None]; w=1/(l+.004); c=np.zeros(len(Q)); s=np.zeros(len(Q))
    np.add.at(c,e[:,0],(d*N[e[:,0]]).sum(1)*w); np.add.at(c,e[:,1],(-d*N[e[:,1]]).sum(1)*w); np.add.at(s,e[:,0],w); np.add.at(s,e[:,1],w); return (c/np.maximum(s,1e-9))[inv]
for p in M['parts']:
    v=V[p['v0']:p['v0']+p['nv']]; i=I[p['i0']:p['i0']+p['ni']]-p['v0']; key=np.concatenate([np.round((v[:,:3]-lo)/(hi-lo)*65535),np.round(v[:,3:6]*100),v[:,8:9]],1).astype(np.int32); u,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.reshape(-1); n=len(u); c=np.bincount(inv,minlength=n); ao=np.bincount(inv,v[:,6],n)/c; il=np.bincount(inv,v[:,7],n)/c
    a=np.zeros(n,dtype=[('p','<u2',3),('m','<u2'),('n','i1',4),('a','u1',4)]); a['p']=u[:,:3]; a['m']=u[:,6]; nn=u[:,3:6]/100.; nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-6); a['n'][:,:3]=np.round(nn*127); a['a'][:,0]=np.clip(ao*255,0,255); a['a'][:,1]=np.clip((il/IM)**.5*255,0,255); cv=curv(v[:,:3].astype(np.float64),i.reshape(-1,3)); cm=np.bincount(inv,cv,n)/c; a['a'][:,2]=np.clip((cm-.04)/.42*255,0,255); print('   edges %.2f %.2f %.2f'%tuple(np.percentile(cm,(50,85,97))))
    j=inv[i].reshape(-1,3); j=j[(j[:,0]!=j[:,1])&(j[:,1]!=j[:,2])&(j[:,0]!=j[:,2])]; out.append(a); ix.append(j.astype(np.uint32).reshape(-1)); parts.append(dict(name=p['name'],nv=n,ni=int(j.size),loc=p['loc'])); print(p['name'],p['nv'],'->',n,j.size//3)
with open('/tmp/lv.bin','wb') as f: [f.write(a.tobytes()) for a in out]
with open('/tmp/li.bin','wb') as f: [f.write(a.tobytes()) for a in ix]
json.dump(dict(parts=parts,lo=lo.tolist(),hi=hi.tolist(),**{k:M[k] for k in('AX','RR','DW','DG','LX','BZ','TZ','BW','BD','TW','TD')}),open(RAW+'/lantern.json','w'))
js='''import fs from 'fs'; import {MeshoptEncoder} from 'meshoptimizer'; await MeshoptEncoder.ready; const M=JSON.parse(fs.readFileSync(process.argv[2]+'/lantern.json')); const V=fs.readFileSync('/tmp/lv.bin'),I=fs.readFileSync('/tmp/li.bin'); let vo=0,io=0; const out=[]; let off=0;
for(const p of M.parts){ const v=new Uint8Array(V.subarray(vo,vo+p.nv*16)); let ix=new Uint32Array(I.buffer.slice(I.byteOffset+io,I.byteOffset+io+p.ni*4)); vo+=p.nv*16; io+=p.ni*4; const [re,un]=MeshoptEncoder.reorderMesh(ix,true,true); const v2=new Uint8Array(un*16); for(let i=0;i<p.nv;i++) if(re[i]!==0xffffffff) v2.set(v.subarray(i*16,i*16+16),re[i]*16); p.nv=un; const ev=MeshoptEncoder.encodeVertexBuffer(v2,un,16), ei=MeshoptEncoder.encodeIndexBuffer(new Uint8Array(ix.buffer),ix.length,4); p.v=[off,ev.length]; off+=ev.length; p.i=[off,ei.length]; off+=ei.length; out.push(Buffer.from(ev),Buffer.from(ei)); }
fs.writeFileSync(process.argv[2]+'/lantern.bin',Buffer.concat(out)); fs.writeFileSync(process.argv[2]+'/lantern.json',JSON.stringify(M)); console.log('bytes',off);'''
open(HERE+'/enc.mjs','w').write(js); print(subprocess.run(['node',HERE+'/enc.mjs',RAW],capture_output=True,text=True))
