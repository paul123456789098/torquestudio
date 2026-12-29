"""takes every key that has been shot so far, as long as no hole is too big: python3 prune.py <src> <dst>. links the frames, mends what has to be mended"""
import sys,os,json,shutil,glob
S,D=sys.argv[1],sys.argv[2]; N=dict(lamps=20 if os.path.exists(sys.argv[1]+'/lamps/019.json') else 12,push=37,sheets=37,orb=17,board=2,docs=8,council=47,peers=10,cabinet=57,dome=37,desk2=10,foot=2); GAP=dict(push=6,sheets=4,orb=4,council=4,cabinet=8,dome=4); MUST=dict(dome=(24,))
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
    K=[k for k in range(n) if have(t,k)]; holes=[b-a for a,b in zip(K,K[1:])]
    if not K or K[0]!=0 or K[-1]!=n-1 or max(holes or [1])>GAP.get(t,1) or any(k not in K for k in MUST.get(t,())):
        print('%-8s not complete: %d of %d'%(t,len(K),n),K); continue
    d='%s/%s'%(D,t); os.makedirs(d,exist_ok=True); keep={'%03d'%k for k in K}
    for f in os.listdir(d):
        if f[:3] not in keep: os.remove(d+'/'+f)
    for k in K:
        c='%s/%s/%03d_c.png'%(S,t,k); l='%s/%03d_c.png'%(d,k)
        if os.path.exists(c) and not os.path.lexists(l): os.symlink(os.path.abspath(c),l)
        for e in ('exr','json','npz')+tuple(q for q in ('_z','_b') if os.path.exists('%s/%s/%03d%s.npz'%(S,t,k,q))):
            if e[0]=='_':
                l='%s/%03d%s.npz'%(d,k,e)
                if not os.path.lexists(l): os.symlink(os.path.abspath('%s/%s/%03d%s.npz'%(S,t,k,e)),l)
                continue
            l='%s/%03d.%s'%(d,k,e)
            if not os.path.lexists(l): os.symlink(os.path.abspath('%s/%s/%03d.%s'%(S,t,k,e)),l)
    print('%-8s %d of %d keys, largest hole %d'%(t,len(K),n,max(holes or [1])))
