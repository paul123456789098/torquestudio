"""the slick before the lens -> small grey pictures, one per lamp. pack_drum.py <src> <tag>"""
import sys; import pack_still as PS; from pack_still import *
A,tag=sys.argv[1:3]; PS.tag=tag; J=json.load(open(A+'_j.json')); C=dict(W=(.93,.965,1.),E=(.93,.965,1.),K=(1.,.90,.78),R=(1.,.022,.010),Q=(1.,.022,.010)); R=dict(pv=J['pv'],plate=J['plate'],D=J['D'],f=J['f'],ty={})
for k,sc in(('w',.45),('g',.45),('h',.75)):
    X=cleaned(f'{A}_{k}.exr'); hh,ww=X['W'].shape[:2]; w,h=int(ww*sc),int(hh*sc); R['ty'][k]=dict(w=w,h=h,g={},nt=1)
    for g in C:
        a=np.maximum(X[g],0); a=a[:,:,0] if g in 'RQ' else (a/np.array(C[g],np.float32)).mean(2)
        # outside the tyre the light goes on a little, so that nothing dark leaks in along its edge
        m=(X['_z']>0)&(X['_z']<20); m=cv2.erode(m.astype(np.uint8),np.ones((3,3))); f=a*m; wt=m.astype(np.float32); o=a.copy()
        for s in(2,5,12): b=cv2.GaussianBlur(f,(0,0),s); c=cv2.GaussianBlur(wt,(0,0),s); o=np.where((m==0)&(c>.02),b/np.maximum(c,1e-4),o); 
        a=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA)
        if np.percentile(a,99.8)<.0015: continue
        s,z=enc(a,f'{tag}_{k}{g}',74,99.9); add(k,z); R['ty'][k]['g'][g]=dict(c=[1.,.022,.010] if g in'RQ' else ([1.,.90,.78] if g=='K' else [.95,.975,1.]),s=s,t=0)
json.dump(R,open(OUT+tag+'.json','w')); print({k:round(v/1e3) for k,v in tot.items()},'KB')
