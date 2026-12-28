import sys; sys.argv=['',sys.argv[1] if len(sys.argv)>1 else '/tmp/a2.exr']; exec(open('mix.py').read())
lam=lambda v:{f'L{j}':v for j in range(5)}
sets=[dict(**lam(1.),D0=1,D1=1,K=1),dict(**lam(.35),D0=.6,D1=.6,D2=.5,K=.6),dict(**lam(0),D0=1,D1=1,D2=1,K=.1),dict(**lam(.5),D0=.5,D1=.5,D2=.5,D3=.5,D4=.5,K=1.6)]
o=[mix(s,1.,2,.5) for s in sets]; h=np.vstack([np.hstack(o[:2]),np.hstack(o[2:])]); cv2.imwrite('/tmp/m2.jpg',h[:,:,::-1],[1,90])
