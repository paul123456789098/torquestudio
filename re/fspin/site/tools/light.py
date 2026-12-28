"""Baked light -> page. usage: light.py <folder with b_*.npz and pano_*.exr>"""
import sys,os,json,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,median_filter
B=sys.argv[1].rstrip('/')+'/'; O='/home/claude/work/site/assets/'; meta=json.load(open(O+'light.json')) if os.path.exists(O+'light.json') else {}
def rs(a,w,h): return np.asarray(Image.fromarray(a.astype(np.float32),'F').resize((w,h),Image.BICUBIC if a.shape[1]<w else Image.LANCZOS)).clip(0)
def despeckle(a,s): 
    m=median_filter(a,3,mode='nearest'); a=np.where(a>m*1.5+1e-4,m,a); return gaussian_filter(a,s,mode='nearest')
def pack(tiles,W):
    x=y=rowh=0; pos=[]
    for t in tiles:
        h,w=t.shape[:2]
        if x+w>W: x=0; y+=rowh; rowh=0
        pos.append((x,y,w,h)); x+=w; rowh=max(rowh,h)
    H=y+rowh; im=np.zeros((H,W)+tiles[0].shape[2:],np.uint8)
    for t,(x,y,w,h) in zip(tiles,pos): im[y:y+h,x:x+w]=t
    return im,[[x/W,y/H,w/W,h/H] for x,y,w,h in pos]
if os.path.exists(B+'b_tyre.npz') and os.path.exists(B+'b_floor.npz'):
    t=np.load(B+'b_tyre.npz')['a'].astype(np.float32); f=np.load(B+'b_floor.npz'); box=f['box']; f=f['a'].astype(np.float32); tl=[];mx=[]
    s=t.shape[2]/768
    for k in range(7):
        a=t[k]; a=np.concatenate([despeckle(a[:,i*a.shape[1]//3:(i+1)*a.shape[1]//3],(1.4*s+.3 if k<2 else 3.5*s+.4)) for i in range(3)],1); w,h=((768,512) if k<2 else (384,256)); a=rs(a[::-1],w,h); m=float(np.percentile(a,99.97)); mx.append(m); tl.append((np.sqrt(np.clip(a/m,0,1))*255+.5).astype(np.uint8))
    s=f.shape[2]/1280
    for k in range(7):
        a=despeckle(f[k],(1.0*s+.2 if k==0 else 2.5*s if k==1 else 5*s)); w,h=[(1280,976),(640,488),(320,244)][min(k,2)]; a=rs(a[::-1],w,h); m=float(np.percentile(a,99.9)); mx.append(m); tl.append((np.sqrt(np.clip(a/m,0,1))*255+.5).astype(np.uint8))
    im,r=pack(tl,2048); Image.fromarray(im).save(O+'lt_e.webp',quality=93,method=6); meta.update(e=dict(r=r,m=mx,box=box.tolist())); print('lt_e',im.shape,os.path.getsize(O+'lt_e.webp')//1024,'KB',[round(x,3) for x in mx])
if os.path.exists(B+'b_shutter.npz') and os.path.exists(B+'b_kerb.npz'):
    tl=[];mx=[]
    for n,(w,h) in(('shutter',(640,1408)),('kerb',(1024,64))):
        d=np.load(B+f'b_{n}.npz'); a=d['a'].astype(np.float32)
        for k in range(3):
            q=np.dstack([rs(gaussian_filter(np.minimum(a[k,:,:,c],median_filter(a[k,:,:,c],3)*1.6+1e-4),(.4,1.2),mode='nearest')[::-1],w,h) for c in range(3)]); m=float(np.percentile(q,99.95))+1e-6; mx.append(m); tl.append((np.sqrt(np.clip(q/m,0,1))*255+.5).astype(np.uint8))
        p=d['prof']; meta[n]=dict(prof=[[round(float(v[1]),5),round(float(v[2]),5)] for v in p],x=abs(float(p[0,0])))
    im,r=pack(tl,2048); Image.fromarray(im).save(O+'lt_b.webp',quality=90,method=6); meta.update(b=dict(r=r,m=mx)); print('lt_b',im.shape,os.path.getsize(O+'lt_b.webp')//1024,'KB',[round(x,3) for x in mx])
if os.path.exists(B+'pano_W.exr'):
    import numba as nb,zlib,OpenEXR
    def load(p):
        with OpenEXR.File(p) as e: ch=e.channels(); a=ch['RGB'].pixels if 'RGB' in ch else (ch['RGBA'].pixels[:,:,:3] if 'RGBA' in ch else np.dstack([ch[c].pixels for c in'RGB'])); return np.asarray(a,np.float32)
    @nb.njit(parallel=True,fastmath=True,cache=True)
    def prefilter(src,W,H,rough,N):
        h,w,_=src.shape; out=np.zeros((H,W,3),np.float32); a=rough*rough
        for y in nb.prange(H):
            el=(.5-(y+.5)/H)*np.pi
            for x in range(W):
                az=((x+.5)/W-.5)*2*np.pi; nx=np.cos(el)*np.sin(az); ny=np.cos(el)*np.cos(az); nz=np.sin(el)
                if abs(nz)<.9: tx,ty,tz=ny,-nx,0.
                else: tx,ty,tz=0.,nz,-ny
                l=np.sqrt(tx*tx+ty*ty+tz*tz); tx/=l;ty/=l;tz/=l; bx=ny*tz-nz*ty;by=nz*tx-nx*tz;bz=nx*ty-ny*tx; s0=s1=s2=ws=0.
                for i in range(N):
                    u=(i+.5)/N; v=(i*.6180339887498949)%1.; ct=np.sqrt((1-u)/(1+(a*a-1)*u)); st=np.sqrt(max(0.,1-ct*ct)); ph=2*np.pi*v; hx=st*np.cos(ph);hy=st*np.sin(ph)
                    X=tx*hx+bx*hy+nx*ct;Y=ty*hx+by*hy+ny*ct;Z=tz*hx+bz*hy+nz*ct; d=2*ct; lx=X*d-nx;ly=Y*d-ny;lz=Z*d-nz; nl=2*ct*ct-1
                    if nl<=0: continue
                    px=int((np.arctan2(lx,ly)/(2*np.pi)+.5)*w)%w; py=min(h-1,max(0,int((.5-np.arcsin(min(1.,max(-1.,lz)))/np.pi)*h))); s0+=src[py,px,0]*nl;s1+=src[py,px,1]*nl;s2+=src[py,px,2]*nl;ws+=nl
                out[y,x,0]=s0/ws;out[y,x,1]=s1/ws;out[y,x,2]=s2/ws
        return out
    def e5(a):
        a=np.clip(a,0,65408.); m=a.max(2); e=np.maximum(-16,np.floor(np.log2(np.maximum(m,1e-20))))+1+15; d=2.**(e-15-9); mm=np.floor(m/d+.5); e=np.where(mm==512,e+1,e); d=2.**(e-15-9); q=np.floor(a/d[...,None]+.5).astype(np.uint32); return (e.astype(np.uint32)<<27)|(q[...,2]<<18)|(q[...,1]<<9)|q[...,0]
    blob=b''
    for g in('W','R','LA'):
        s=load(B+f'pano_{g}.exr'); 
        while s.shape[0]>512: s=(s[::2,::2]+s[1::2,::2]+s[::2,1::2]+s[1::2,1::2])/4
        s=np.minimum(s,np.percentile(s,99.99)); W,H=512,256
        for k in range(6):
            r=k/5; q=s
            if k>1: q=(s[::2,::2]+s[1::2,::2]+s[::2,1::2]+s[1::2,1::2])/4
            o=prefilter(q,W>>k,H>>k,max(r,.06),64 if k==0 else 512*k); blob+=e5(o[::-1]).astype('<u4').tobytes()
        print('pano',g,s.shape,float(s.max()),float(s.mean()))
    c=zlib.compressobj(9,zlib.DEFLATED,-15); z=c.compress(blob)+c.flush(); open(O+'env.bin','wb').write(z); print('env',len(blob),len(z))
json.dump(meta,open(O+'light.json','w'),separators=(',',':'))
