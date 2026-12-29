import sys; sys.path[:0]=['/home/claude/og/film/lab']
import exr,film,haze,numpy as np,pickle,math,cv2
O='/home/claude/og/film/out/'
def go(n,el=36,az=14,ev=1.1,hz=.045,g=.55,fov=62,scol=(1.,.80,.56),grain=.7,sat=1.08):
    el,az=math.radians(el),math.radians(az); S=np.array([math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)]); d=exr.read(O+n+'.exr'); c=exr.rgb(d,'Combined'); P=exr.rgb(d,'Position').astype(np.float64); M=np.load(O+n+'_cam.npy'); C=M[:3,3]; H,W=c.shape[:2]; f=math.tan(math.radians(fov)/2); x=((np.arange(W)+.5)/W*2-1)*f; y=(1-(np.arange(H)+.5)/H*2)*f*H/W; r=np.stack([np.broadcast_to(x[None],(H,W)),np.broadcast_to(y[:,None],(H,W)),-np.ones((H,W))],-1)@M[:3,:3].T; sky=np.linalg.norm(P,axis=-1)<1e-4; P[sky]=(C+r*300)[sky]
    F=haze.field(pickle.load(open('/home/claude/og/film/geo/hero_tall.pkl','rb')),-15,0,15,17.4); j=np.random.default_rng(1).random((64,64)).astype(np.float32); b=haze.march(F,-15.,0.,.02,C,P,S,1.5,80,g,j,haze.fog3(),1/19.,0.); b=cv2.bilateralFilter(b.astype(np.float32),7,.05,3); L=np.linalg.norm(P-C,axis=-1); c=c*np.exp(-.004*np.minimum(L,60))[...,None]+b[...,None]*12*np.array(scol)*hz; x=film.develop(film.lens(c.astype(np.float32)*2**ev),sat=sat); return film.grain(x,amt=grain)
if __name__=='__main__':
    X=[go(n) for n in sys.argv[1].split(',')]; film.write(O+'look.jpg',np.vstack(X))
