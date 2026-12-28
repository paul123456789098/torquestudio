# noisy layers of one plate -> clean ones, one after another so that memory stays small
import sys,os,numpy as np,OpenEXR,pyoidn
OUT='/home/claude/work/film/out/'
def go(t):
    import glob; c={}; L=sorted(glob.glob(OUT+t+'_raw*.exr'))
    for f in L:
        for q in OpenEXR.File(f).parts:
            for n,ch in q.channels.items():
                n=n.split('.',1)[1] if n.startswith('ViewLayer.') else n; a=np.nan_to_num(np.ascontiguousarray(ch.pixels[...,:3] if ch.pixels.ndim==3 else ch.pixels).astype(np.float32),posinf=0,neginf=0)/len(L); c[n]=c[n]+a if n in c else a
    print(t,len(L),'passes'); px=lambda n:c[n]
    al=pyoidn.denoise(np.clip(px('Denoising Albedo'),0,1)); k=[n for n in c if n.startswith('Denoising Normal')]; nr=px(k[0]) if len(k)==1 else np.ascontiguousarray(np.stack([c['Denoising Normal.'+a] for a in'XYZ'],-1)); nr=pyoidn.denoise(nr); P=[]
    for n in sorted(c):
        if not n.startswith('Combined_'): continue
        v=pyoidn.denoise(px(n),al,nr,hdr=True,clean_aux=True); P.append(OpenEXR.Part({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':np.maximum(v,0).astype(np.float16)},n[9:])); print(n,float(v.max()))
    # one file per layer would be simplest, but the packer wants the names of the light groups
    H=[]
    for p,n in zip(P,[n for n in sorted(c) if n.startswith('Combined_')]): H.append(OpenEXR.Part({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{n[9:]+'.R':np.ascontiguousarray(p.channels['RGB'].pixels[...,0]),n[9:]+'.G':np.ascontiguousarray(p.channels['RGB'].pixels[...,1]),n[9:]+'.B':np.ascontiguousarray(p.channels['RGB'].pixels[...,2])},n[9:]))
    OpenEXR.File(H).write(OUT+t+'.exr'); print('clean',t,os.path.getsize(OUT+t+'.exr')>>20,'MB')
for t in sys.argv[1:]: go(t)
