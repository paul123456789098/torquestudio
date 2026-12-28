import OpenEXR,numpy as np,cv2,grade,sys
def rd(p):
    with OpenEXR.File(p) as f:
        ch=f.channels(); k=list(ch); a=ch[k[0]].pixels if len(k)==1 else np.stack([ch[c].pixels for c in 'RGB'],-1); return np.nan_to_num(np.asarray(a).astype('f'),posinf=50)
if __name__=='__main__':
    g={n:rd(f'out/f_{n}.exr') for n in('m0','m1','m2','m3','amb','flat')}; print({k:v.mean((0,1)).round(4) for k,v in g.items()})
    ims=[]
    for w in ((1,1,1,1,1,0),(0,0,1,.0,1,0),(0,0,0,0,1,.5),(1,.1,1,.1,1,0)): x=sum(g[k]*q for k,q in zip(('m0','m1','m2','m3','amb','flat'),w)); y=grade.film(x,.0,grain=.35); ims.append((y[:,:,::-1]*255).astype('uint8'))
    cv2.imwrite('out/v.jpg',np.vstack([np.hstack(ims[:2]),np.hstack(ims[2:])]),[1,90])
