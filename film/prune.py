"""picks an even set of keys out of what has been shot so far: python3 prune.py <src> <dst>. links the frames, mends what has to be mended"""
import sys,os,json,shutil,glob
S,D=sys.argv[1],sys.argv[2]; N=dict(lamps=12,push=37,sheets=37,orb=17,board=1,docs=8,council=47,peers=10,cabinet=57,dome=37,desk2=8,foot=2); STEPS=dict(push=(1,2,3,4,6),sheets=(1,2,3,4,6),orb=(1,2,4),council=(1,2),cabinet=(1,2,4,7,8),dome=(1,2,4))
have=lambda t,k: all(os.path.exists('%s/%s/%03d.%s'%(S,t,k,e)) for e in ('exr','json','npz'))
# the first leaf frame is the last one of the way into the heart
if have('push',36) and not have('sheets',0):
    import numpy as np; os.makedirs(S+'/sheets',exist_ok=True)
    for e in ('exr',): shutil.copy('%s/push/036.%s'%(S,e),'%s/sheets/000.%s'%(S,e))
    z=np.load(S+'/push/036.npz')['z']; np.savez_compressed(S+'/sheets/000.npz',z=z,id=np.zeros(z.shape,np.uint8)); j=json.load(open(S+'/push/036.json')); j['u']=0.; json.dump(j,open(S+'/sheets/000.json','w'))
if have('peers',3):
    good=next(json.load(open('%s/peers/%03d.json'%(S,k)))['m'] for k in range(10) if have('peers',k) and abs(json.load(open('%s/peers/%03d.json'%(S,k)))['m'][7])>1)
    for k in range(10):
        if have('peers',k): p='%s/peers/%03d.json'%(S,k); j=json.load(open(p)); j['m']=good; json.dump(j,open(p,'w'))
for t,n in N.items():
    st=next((s for s in STEPS.get(t,(1,)) if all(have(t,k) for k in range(0,n,s))),None)
    if st is None:
        got=[k for k in range(n) if have(t,k)]; print('%-8s not complete: %d of %d'%(t,len(got),n),got); continue
    K=list(range(0,n,st)); d='%s/%s'%(D,t); os.makedirs(d,exist_ok=True)
    keep={'%03d'%k for k in K}
    for f in os.listdir(d):
        if f[:3] not in keep: os.remove(d+'/'+f)
    for k in K:
        for e in ('exr','json','npz'):
            l='%s/%03d.%s'%(d,k,e)
            if not os.path.lexists(l): os.symlink(os.path.abspath('%s/%s/%03d.%s'%(S,t,k,e)),l)
    print('%-8s %d keys, step %d'%(t,len(K),st))
