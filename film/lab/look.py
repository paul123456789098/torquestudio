import sys; sys.path[:0]=['/home/claude/og/film/lab']
import exr,film,haze,numpy as np,math,cv2
SUN={'slit':(62,34),'well':(62,200),'court':(24,215),'bay':(24,215)}; EXT={'slit':56,'well':46,'court':170}
O='/home/claude/og/film/out/'
def look(n,shot,ev=0.,hz=.05,g=.5,col=(13,11.2,8.8),fade=.006,grain=.7,sat=1.05,amb=(.010,.012,.016),out=None,warm=(1,1,1),steps=64):
    d=exr.read(O+n+'.exr'); c=exr.rgb(d,'Combined'); P=exr.rgb(d,'Position').astype(np.float64); M=np.load(O+n+'_cam.npy'); H,W=c.shape[:2]; C=M[:3,3]; f=36/2/ (18/math.tan(math.radians(66)/2)); x=((np.arange(W)+.5)/W*2-1)*f; y=(1-(np.arange(H)+.5)/H*2)*f*H/W; r=np.stack([np.broadcast_to(x[None],(H,W)),np.broadcast_to(y[:,None],(H,W)),-np.ones((H,W))],-1)@M[:3,:3].T; r/=np.linalg.norm(r,axis=-1,keepdims=True)
    L=np.linalg.norm(P-C,axis=-1); sky=np.linalg.norm(P,axis=-1)<1e-4; L[sky]=200.
    sm=exr.read(O+'sm_%s.exr'%shot); Pz=exr.rgb(sm,'Position').astype(np.float64); Ms=np.load(O+'sm_%s.npy'%shot); Mi=np.linalg.inv(Ms); Z=-(Pz@Mi[2,:3]+Mi[2,3]); Z[np.linalg.norm(Pz,axis=-1)<1e-4]=1e6; Z=Z.astype(np.float32); el,az=[math.radians(v) for v in SUN[shot]]; S=np.array([math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)])
    j=np.random.default_rng(1).random((64,64)).astype(np.float32); b=haze.marchsm(Z,Mi,float(EXT[shot]),C,r,L,S,steps,g,j,haze.fog3(),1/17.,.012); b=cv2.bilateralFilter(b.astype(np.float32),9,.04,3)
    c=c*np.exp(-fade*np.minimum(L,80))[...,None]+b[...,None]*hz*np.array(col)+np.array(amb)*(1-np.exp(-fade*2*np.minimum(L,80)))[...,None]; c=c.astype(np.float32)
    x=film.develop(film.lens(c*2.**ev),sat=sat,warm=warm); film.write(O+(out or n)+'_f.jpg',film.grain(x,amt=grain)); return x
if __name__=='__main__':
    a=dict(x.split('=') for x in sys.argv[2:]); ns=sys.argv[1].split(','); X=[look(n,n.split('_')[0],float(a.get('ev',0)),float(a.get('hz',.05)),float(a.get('g',.5))) for n in ns]; cv2.imwrite(O+'look.jpg',(np.vstack(X)[...,::-1]*255).astype(np.uint8),[1,90])
