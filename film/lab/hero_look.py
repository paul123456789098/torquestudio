import sys; sys.path.insert(0,'/home/claude/og/film/lab')
import exr,film,haze,numpy as np,pickle,math,cv2
a=dict(x.split('=') for x in sys.argv[2:]); n=sys.argv[1]; mode=a.get('mode','tall'); el=math.radians(float(a.get('el',24))); az=math.radians(float(a.get('az',9))); S=np.array([math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)])
d=exr.read('/home/claude/og/film/out/%s.exr'%n); c=exr.rgb(d,'Combined'); P=exr.rgb(d,'Position').astype(np.float64); C=np.array([float(a.get('cx',0)),float(a.get('cy',-31)),float(a.get('cz',2.1))])
H,W=c.shape[:2]; hf=math.radians(float(a.get('fov',64))); look=np.array([C[0]*.6,0,float(a.get('lz',7.))]); f=look-C; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); T=math.tan(hf/2); x=(np.arange(W)+.5)/W*2-1; y=1-(np.arange(H)+.5)/H*2; ray=f+x[None,:,None]*r*T+y[:,None,None]*u*T*H/W; sky=np.linalg.norm(P,axis=-1)<1e-4; P[sky]=(C+ray*300)[sky]
g=pickle.load(open('/home/claude/og/film/geo/hero_%s.pkl'%mode,'rb')); F=haze.field(g,-15,0,15,17.4)
jit=np.random.default_rng(1).random((64,64)).astype(np.float32); 
b=haze.march(F,-15.,0.,.02,C,P,S,1.5,72,float(a.get('g',.62)),jit,haze.fog3(),1/19.,0.)
b=cv2.bilateralFilter(b.astype(np.float32),7,.05,3); k=float(a.get('haze',.055)); sun=12*np.array([1.,.86,.68]); add=b[...,None]*sun*k
dist=np.linalg.norm(P-C,axis=-1); c=c*np.exp(-.004*np.minimum(dist,60))[...,None]+add; c=c.astype(np.float32); ev=float(a.get('ev',0)); print('beam',np.percentile(add,[50,90,99]).round(3))
c=film.lens(c*2**ev); x=film.develop(c,sat=1.05); film.write('/home/claude/og/film/out/%s_f.jpg'%n,film.grain(x,amt=.8))
