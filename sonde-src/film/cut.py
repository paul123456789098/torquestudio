# where a thing ends and the room behind it begins, to the pixel. The browser lifts the picture on a coarse net. Along every edge the net is torn,
# and there each small cell is laid with up to four patches: which distance each of its nine pixels has is written here
import numpy as np, cv2, sys, json, os, time, zlib
sys.path.insert(0,'/home/claude/work/film')
from pack import zparts,lines,near,OUT,AS
B12=4095
def grid(z,I,f=3):
    """the very distances the browser will have"""
    zz,ii=near(z,I,f); zz=lines(zz); iz=1/np.maximum(zz,1e-3); iz[zz>1e6]=0; mx=float(np.float32(iz.max())); return np.round(iz/iz.max()*B12).astype(np.int32),ii,mx
def blur_px(J,z): return np.abs(J['lens']**2*1e-3/J['f']/J['sensor']*J['w']*(1/np.maximum(z,.5)-1/J['focus']))/2
def halo(z,J,top=8):
    """distance of whatever owns the light in each pixel: a soft edge belongs to the nearer thing up to the end of its blur"""
    r=np.clip(np.round(blur_px(J,z)*.85+1.2),2,top).astype(np.int32); o=z.astype(np.float32).copy(); big=np.float32(1e9)
    for k in range(1,top+1):
        m=r==k
        if not m.any(): continue
        a=np.where(m,z,big).astype(np.float32); o=np.minimum(o,cv2.erode(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1))))
    return np.where(o<z/1.04,o,z)
def slope(q):
    """how the distance runs on from a cell, same rule as in the vertex shader"""
    h,w=q.shape; Q=q.astype(np.float32); lim=.04*Q+1
    def one(a,b):
        a=np.where(np.abs(a)<=lim,a,np.nan); b=np.where(np.abs(b)<=lim,b,np.nan); return np.nan_to_num(np.where(np.isnan(a),b,np.where(np.isnan(b),a,(a+b)/2)))
    r=np.pad(Q,1,mode='edge'); return one(r[1:-1,2:]-Q,Q-r[1:-1,:-2]),one(r[2:,1:-1]-Q,Q-r[:-2,1:-1])
OFF=[(dx,dy) for dy in range(-3,4) for dx in range(-3,4)]
def cut(z,I,J,f=3):
    q,ii,mx=grid(z,I,f); H,W=q.shape; zs=halo(z,J)[:H*f,:W*f]; qp=(1/np.maximum(zs,1e-3)/mx*B12).astype(np.float32); qp=np.maximum(qp,.5)
    # torn quads and the four cells around each
    a=np.stack([q[:-1,:-1],q[1:,:-1],q[:-1,1:],q[1:,1:]]); torn=a.max(0)>a.min(0)*1.04+1; act=np.zeros((H,W),bool)
    for y in(0,1):
        for x in(0,1): act[y:H-1+y,x:W-1+x]|=torn
    blk=qp.reshape(H,f,W,f).transpose(0,2,1,3).reshape(H,W,f*f); Q=np.maximum(q,1)[...,None]; act|=(np.abs(blk/Q-1)>.03+1.2/Q).any(-1)&(q>2)
    rim=(zs<z[:H*f,:W*f]/1.04).reshape(H,f,W,f).transpose(0,2,1,3).reshape(H,W,f*f); ys,xs=np.nonzero(act); n=len(ys); rim=rim[ys,xs]; gx,gy=slope(q); px=np.array([((k%f)+.5)/f-.5 for k in range(f*f)],np.float32); py=np.array([((k//f)+.5)/f-.5 for k in range(f*f)],np.float32); P=blk[ys,xs]
    lab=np.zeros((n,f*f),np.uint8); cho=np.full((n,4),255,np.uint8); cnt=np.zeros(n,np.uint8); left=0
    for s in range(0,n,20000):
        y=ys[s:s+20000]; x=xs[s:s+20000]; p=P[s:s+20000]; m=len(y); C=np.empty((m,49,f*f),np.float32)
        for k,(dx,dy) in enumerate(OFF):
            X=x+dx; Y=y+dy; ok=(X>=0)&(Y>=0)&(X<W)&(Y<H); X=np.clip(X,0,W-1); Y=np.clip(Y,0,H-1); v=q[Y,X].astype(np.float32)[:,None]; r=np.clip(v+gx[Y,X][:,None]*(px-dx)+gy[Y,X][:,None]*(py-dy),v*.94,v*1.06); c=np.abs(np.maximum(r,.5)-p)/np.maximum(p,8.)+.0012*np.hypot(dx,dy); c[~ok]=9; C[:,k]=np.minimum(c,.30)
        best=np.full((m,f*f),.30,np.float32); L=np.zeros((m,f*f),np.uint8); go=np.ones(m,bool)
        for k in range(4):
            sc=np.minimum(best[:,None],C).sum(-1); o=sc.argmin(1); c=C[np.arange(m),o]; gain=best.sum(1)-sc[np.arange(m),o]; use=go&(gain>(.02 if k else -1)); b=use[:,None]&(c<best); L[b]=k; best=np.where(b,c,best); cho[s:s+m][use,k]=o[use]; cnt[s:s+m][use]=k+1; go=use&(best.max(1)>.022)
        lab[s:s+m]=L; left+=int((best>.06).sum())
    # the soft rim is told apart from the thing itself: it gives way when another picture knows what is really there
    for k in range(4):
        m=(lab==k)&(np.arange(4)[k]<cnt)[:,None]; r=m&rim; nr=r.sum(1); full=(nr>0)&(nr==m.sum(1)); cho[full,k]|=64; part=(nr>0)&~full&(cnt<4); i=np.nonzero(part)[0]
        if len(i): j=cnt[i]; cho[i,j]=cho[i,k]|64; q_=lab[i]; q_[r[i]]=np.repeat(j,nr[i]); lab[i]=q_; cnt[i]+=1; rim[i]&=~r[i]
    return dict(q=q,mx=mx,act=act,cnt=cnt,cho=cho,lab=lab,n=n,left=left)
def pack_(D):
    """-> bytes: head, which cells are torn, how many patches in each, where each patch takes its distance from, which patch owns which pixel"""
    H,W=D['q'].shape; cnt,cho,lab=D['cnt'],D['cho'],D['lab']; n=D['n']; o=[cho[:,k][cnt>k] for k in range(4)]; two=cnt>1; L=lab[two]; b=np.zeros((len(L),3),np.uint8); v=np.zeros(len(L),np.uint32)
    for k in range(9): v|=L[:,k].astype(np.uint32)<<(2*k)
    # most cells have two owners only: nine single bits, the rest as pairs of bits
    c2=cnt[two]==2; w=np.zeros(len(L),np.uint32)
    for k in range(9): w|=(L[:,k]&1).astype(np.uint32)<<k
    a=w[c2]; d=v[~c2]; s=[np.packbits(D['act']).tobytes(),(cnt-1).tobytes(),*[x.tobytes() for x in o],(a&255).astype(np.uint8).tobytes(),(a>>8).astype(np.uint8).tobytes(),*[(d>>(8*k)&255).astype(np.uint8).tobytes() for k in range(3)]]; body=b''.join(s); co=zlib.compressobj(9,zlib.DEFLATED,-15,9); z=co.compress(body)+co.flush(); return np.array([W,H,n,int(two.sum()),int(c2.sum())],np.uint32).tobytes()+z
def load(n):
    X=json.load(open(AS+'index.json')); src=X[n]['src'] if n in X else 'f1_'+n; J=json.load(open(OUT+src+'.json')); Z=zparts(src+'_z'); z=Z['Depth'].reshape(Z['Depth'].shape[:2]); I=Z['Id'].reshape(z.shape).astype(np.uint8) if 'Id' in Z else np.zeros(z.shape,np.uint8); return z,I,J
def write(n):
    t=time.time(); D=cut(*load(n)); b=pack_(D); open(AS+n+'.e','wb').write(b); print(n,'torn cells',round(D['n']/D['q'].size,3),'patches',int(D['cnt'].sum()),'per cell',[int((D['cnt']==k).sum()) for k in(1,2,3,4)],'unexplained pixels',round(D['left']/max(1,D['n']*9),4),'bytes',len(b),round(time.time()-t,1),'s',flush=True); return D
if __name__=='__main__':
    X=json.load(open(AS+'index.json'))
    for n in sys.argv[1:]: write(n)
    X=json.load(open(AS+'index.json'))
    for n in sys.argv[1:]: X[n]['e']=n+'.e'
    json.dump(X,open(AS+'index.json','w'))
