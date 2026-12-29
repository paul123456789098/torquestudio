# the tokens in flight for the page: where each one is, moment by moment (1 mm steps, second differences, deflated)
import sys,json,zlib,numpy as np; sys.path[:0]=['/home/claude/film']
LC=np.array([-18.9,-12.6,.62])
def pack():
    import importlib.util as iu; z=np.load('/home/claude/film/coins_page.npz'); p,ct,cx=z['p'],z['ct'],z['cx']; ct_all=ct; ok=ct<1e8; p=p[:,ok]; ct=ct[ok]; q=np.round((p-LC)*1000).astype(np.int64); n=q.shape[1]; S=[];A=[];B=[]
    mv=np.abs(np.diff(p,axis=0)).max(-1)>.004
    for i in range(n):
        f=np.nonzero(mv[:,i])[0]; a=max(int(ct[i])-1,0) ; b=min(129,int(f.max())+1) if len(f) else a; b=max(a,b); A.append(a);B.append(b)
    head=np.concatenate([[n,len(cx)],A,B,ct.astype(int),np.round((cx[:,0]-LC[0])*1000),np.round((cx[:,1]-LC[1])*1000),np.round((cx[:,2]-LC[2])*1000),np.round(cx[:,3]*100),np.round(cx[:,4]*10000)]).astype(np.int16)
    for ax in range(3):
        for i in range(n):
            x=q[A[i]:B[i]+1,i,ax]; d=np.diff(x,prepend=0); e=d.copy(); e[2:]=d[2:]-d[1:-1]; S.append(e)
    s=np.concatenate(S); assert np.abs(s).max()<32767,np.abs(s).max(); u=((s<<1)^(s>>63)).astype(np.uint16); lo,hi=(u&255).astype(np.uint8),(u>>8).astype(np.uint8)   # small numbers first, both halves on their own
    # which of them move about every film frame, and which way they face there
    G=z['n']; ids=np.concatenate([np.nonzero(ok)[0],np.arange(len(ct_all),len(ct_all)+len(cx))]); G=G[:,ids]; F=len(G); vis=G[...,6]>.5; loc=G[...,3:6]; cnt=[];dl=[];uu=[];vv=[]
    ch=lambda a,b:(vis[a]!=vis[b])|(vis[a]&vis[b]&(np.linalg.norm(loc[a]-loc[b],axis=-1)>.006))
    for f in range(F):
        m=np.zeros(len(ids),bool)
        if f: m|=ch(f-1,f)
        if f<F-1: m|=ch(f,f+1)
        w=np.nonzero(m)[0]; cnt.append(len(w)); dl.append(np.diff(w,prepend=0)); k=G[f,w,:3].astype(np.float64); k*=np.where(k[:,2:]<0,-1,1); k/=np.maximum(np.abs(k).sum(1,keepdims=True),1e-9); uu.append(np.round((k[:,0]+k[:,1])*127+128)); vv.append(np.round((k[:,0]-k[:,1])*127+128))
    dl=np.concatenate(dl).astype(np.uint16); by=lambda x:np.asarray(x).astype(np.uint8).tobytes()
    raw=head.tobytes()+lo.tobytes()+hi.tobytes()+(b'\0' if 0 else b'')+by(np.array(cnt)&255)+by(np.array(cnt)>>8)+by(dl&255)+by(dl>>8)+by(np.concatenate(uu))+by(np.concatenate(vv)); c=zlib.compressobj(9,zlib.DEFLATED,-15); d=c.compress(raw)+c.flush(); return d,n,len(cx),len(s),int(sum(cnt)),max(cnt)
if __name__=='__main__':
    import types; sys.modules.setdefault('bpy',types.ModuleType('bpy'))
    d,n,m,k,M,mx=pack(); open('raw/CG_coins.bin','wb').write(d); C=json.load(open('/home/claude/film/cams.json')); src=open('/home/claude/film/frames.json').read(); U=json.loads(src)['CG'] if 'CG' in json.loads(src) else None; print('coins',n,m,k,'in flight',M,'most at once',mx,len(d)/1e3,'KB', None if U is None else [round(x,3) for x in U][:6])
    F=json.load(open('raw/film.json')); F['mv']['CG']['coins']=dict(f='CG_coins.bin',tau=[round(max(0,(u-.10)/.90)*128,4) for u in U],s=k,M=M); json.dump(F,open('raw/film.json','w'))
