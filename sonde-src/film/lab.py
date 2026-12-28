# the lab: noisy EXR of a plate -> clean linear layers -> coded pictures and distance maps for the page
import numpy as np, cv2, os, sys, json, zlib, subprocess, OpenEXR, pyoidn
OUT='/home/claude/work/film/out/'; LAB='/home/claude/work/film/lab/'; os.makedirs(LAB,exist_ok=True)
def chans(p):
    f=OpenEXR.File(p); o={}
    for q in f.parts:
        for n,c in q.channels.items(): o[n[:-2] if n.endswith('.V') else n.split('.',1)[1] if '.' in n else n]=np.ascontiguousarray(c.pixels.astype(np.float32))
    return o
def clean(p,cache=True):
    """dict group -> clean linear picture"""
    npz=LAB+os.path.basename(p)+'.npz'
    if cache and os.path.exists(npz) and os.path.getmtime(npz)>os.path.getmtime(OUT+p+'.exr'): return dict(np.load(npz))
    c=chans(OUT+p+'.exr')
    if 'Denoising Albedo' not in c: return {k:np.maximum(v[...,:3],0) for k,v in c.items()}
    al=np.clip(c['Denoising Albedo'][...,:3]+c.get('Denoising Specular Albedo',np.zeros(1,np.float32))[...,:3]*0,0,1).copy(); nr=np.stack([c['Denoising Normal.'+a] for a in'XYZ'],-1).copy(); al=pyoidn.denoise(np.ascontiguousarray(al)); nr=pyoidn.denoise(np.ascontiguousarray(nr)); o={}
    for k,v in c.items():
        if k.startswith('Combined_') or k=='Combined': o[k.replace('Combined_','') if '_' in k else 'all']=np.maximum(pyoidn.denoise(np.ascontiguousarray(v[...,:3]),al,nr,hdr=True,clean_aux=True),0).astype(np.float16)
    np.savez(npz,**o); return o
A_,M_=.012,12.
def enc(x): return np.log2(1+np.clip(x,0,M_)/A_)/np.log2(1+M_/A_)
def dec(e): return A_*(2**(e*np.log2(1+M_/A_))-1)
def avif(x,p,crf=26,size=None,pix='yuv444p',spd=4):
    e=enc(np.maximum(x.astype(np.float32),0)); 
    if size and size[0]!=e.shape[1]: e=cv2.resize(e,size,interpolation=cv2.INTER_AREA)
    h,w=e.shape[:2]; b=(np.clip(e,0,1)*255+.5).astype(np.uint8); r=subprocess.run(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-i','-','-vf','scale=in_range=full:out_range=full:out_color_matrix=bt709','-c:v','libaom-av1','-still-picture','1','-crf',str(crf),'-cpu-used',str(spd),'-aom-params','tune=ssim:enable-cdef=0:sharpness=2' if False else 'aq-mode=0','-pix_fmt',pix,'-color_range','pc','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-f','avif',p],input=b.tobytes(),capture_output=True)
    if r.returncode: print(r.stderr.decode()[-400:])
    return os.path.getsize(p)
def depth(p): c=chans(OUT+p+'_z.exr'); return c['Depth.Z']
def packz(z,ids=None,bits=12):
    """1/z is linear in the picture for flat things, so a plane predictor leaves almost nothing. -> bytes"""
    iz=1/np.maximum(z,1e-3); iz[z>1e6]=0; mx=float(iz.max()); q=np.round(iz/mx*(2**bits-1)).astype(np.int32); h,w=q.shape
    P=np.zeros_like(q); P[1:,1:]=q[1:,:-1]+q[:-1,1:]-q[:-1,:-1]; P[0,1:]=q[0,:-1]; P[1:,0]=q[:-1,0]
    r=(q-P); u=np.where(r>=0,r*2,-r*2-1).astype(np.uint32); lo=(np.minimum(u,255)).astype(np.uint8); ex=u[u>=255].astype(np.uint16); body=ex.tobytes()+lo.tobytes()
    if ids is not None: body+=ids.astype(np.uint8).tobytes()
    co=zlib.compressobj(9,zlib.DEFLATED,-15); return np.array([w,h,len(ex),0 if ids is None else 1],np.uint16).tobytes()+np.float32([mx]).tobytes()+co.compress(body)+co.flush()
def near(z,ids,f):
    """shrink a distance map, the nearest thing wins"""
    h,w=z.shape; h=h//f*f; w=w//f*f; b=z[:h,:w].reshape(h//f,f,w//f,f).transpose(0,2,1,3).reshape(h//f,w//f,f*f); k=b.argmin(-1)[...,None]; c=ids[:h,:w].reshape(h//f,f,w//f,f).transpose(0,2,1,3).reshape(h//f,w//f,f*f); return np.take_along_axis(b,k,-1)[...,0],np.take_along_axis(c,k,-1)[...,0]
def calm(z,k=3):
    """drop the thinnest things from the mesh, they only make noise in the packed map"""
    iz=(1/np.maximum(z,1e-3)).astype(np.float32); m=cv2.medianBlur(iz,k); return 1/np.maximum(m,1e-12)
def gray(a,p,crf=24):
    b=(np.clip(a,0,1)*255+.5).astype(np.uint8); h,w=b.shape; r=subprocess.run(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','gray','-s',f'{w}x{h}','-i','-','-vf','scale=in_range=full:out_range=full','-c:v','libaom-av1','-still-picture','1','-crf',str(crf),'-cpu-used','4','-pix_fmt','gray','-color_range','pc','-f','avif',p],input=b.tobytes(),capture_output=True)
    if r.returncode: print(r.stderr.decode()[-300:])
    return os.path.getsize(p)
def develop_key(n,crf=24,mesh=960,main=None,small=.5,names=('night','lamp','led','glow')):
    """everything the page needs for one key"""
    import shutil; L=clean(n); c=chans(OUT+n+'_z.exr'); kz=[k for k in c if k.startswith('Depth')][0]; ki=[k for k in c if k.startswith(('Id','Object Index'))]; z=c[kz].reshape(c[kz].shape[:2]+(-1,))[...,0]; ids=(c[ki[0]].reshape(z.shape+(-1,))[...,0] if ki else np.zeros_like(z)).astype(np.uint8); sz={}; h,w=next(iter(L.values())).shape[:2]
    f=max(1,round(z.shape[1]/mesh)); zz,ii=near(z,ids,f); d=packz(calm(zz),ii if ii.any() else None); open(LAB+n+'.z','wb').write(d); sz['z']=len(d)
    fz=1-np.exp(-np.minimum(z,1e5)/140.); fw=min(1440,z.shape[1]); sz['fog']=gray(cv2.resize(fz.astype(np.float32),(fw,round(fw*h/w)),interpolation=cv2.INTER_AREA),LAB+n+'_fog.avif')
    G={}
    def full(a,k,top=5.):
        t=float(np.percentile(a.max(-1),99.985)); g=min(64.,max(.2,11.5/max(t,1e-4))) if k!='night' else 1.; G[k]=round(1/g,6); return a.astype(np.float32)*g
    for k in names:
        if k in L: sz[k]=avif(full(L[k],k),LAB+f'{n}_{k}.avif',crf if k=='night' else crf+3,None if k=='night' else (round(w*.6667),round(h*.6667)) if w>1500 else None)
    Z=[L[f'z{i}'].astype(np.float32) if f'z{i}' in L else None for i in range(6)]
    if any(q is not None for q in Z):
        t=sum(q.reshape(-1,3).sum(0) for q in Z if q is not None); print('tint',(t/t[0]).round(4)); hs=(round(w*small),round(h*small)) if w>1500 else (w,h)
        for g in(0,1): sz[f'z{g}']=avif(full(np.stack([Z[g*3+i][...,0] for i in range(3)],-1),f'z{g}',3.),LAB+f'{n}_z{g}.avif',crf+4,hs)
    J=json.load(open(OUT+n+'.json')); J['gain']=G; json.dump(J,open(LAB+n+'.json','w')); print(n,{k:round(v/1024) for k,v in sz.items()},'total',sum(sz.values())//1024,'KB'); return sz
if __name__=='__main__':
    for n in sys.argv[1:]: develop_key(n)
