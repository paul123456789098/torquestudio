import json,numpy as np,re
man=json.load(open('/home/claude/work/raw/man.json'))
for k,m in man.items():
    raw=open(f'/home/claude/work/raw/{k}.raw','rb').read(); G={}
    for it in m['items']:
        n=it['nv']; v=np.frombuffer(raw,'<f4',n*3,it['at']).reshape(-1,3); f=np.frombuffer(raw,'<u4',it['nt']*3,it['at']+n*4*10).reshape(-1,3)
        G.setdefault((it['grp'],it['mat']),[]).append((v,f))
    for key,l in G.items():
        V=np.vstack([a for a,_ in l]); o=np.cumsum([0]+[len(a) for a,_ in l]); F=np.vstack([f+x for (_,f),x in zip(l,o)]); _,inv=np.unique(np.round(V*200).astype(np.int64),axis=0,return_inverse=True); g=inv.reshape(-1)[F.astype(np.int64)]
        g=g[(g[:,0]!=g[:,1])&(g[:,1]!=g[:,2])&(g[:,0]!=g[:,2])]; e=np.vstack([g[:,[0,1]],g[:,[1,2]],g[:,[2,0]]]); s=np.sign(e[:,1]-e[:,0]); a=np.sort(e,1); u,ix=np.unique(a[:,0].astype(np.int64)*10**7+a[:,1],return_inverse=True); b=np.bincount(ix.reshape(-1),weights=s)
        A,B,C=V[F[:,0]],V[F[:,1]],V[F[:,2]]; print(k,key,'open',int((b!=0).sum()),'vol',round(float(np.einsum('ij,ij->i',A,np.cross(B,C)).sum()/6)))
