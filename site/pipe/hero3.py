# the very first picture: the first frame of the loop with the few balls that are left, the long exposure of the place and the sky over it, printed the way the page prints it
# python3 hero3.py [rise]
import sys; from assets import *; import still
RISE=float(sys.argv[1]) if len(sys.argv)>1 else .3946; UP=760; B=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
hz=np.load('/tmp/hzA.npy') if os.path.exists('/tmp/hzA.npy') else None; look=lambda x,m:F.film(F.glare(F.air(x,m,AIR,.5,206,hz=hz),m),EVB)
z=np.load('/home/claude/work/film/quiet/A_-120.npz'); W,H=2560,1400; f=look(z['x'].astype('f'),z['m']); y=cv2.resize(np.load('/home/claude/work/film/place.npy').astype('f'),(W,H),interpolation=cv2.INTER_AREA)
l,le=B(f,2.0),B(y,2.0); w=np.clip((np.abs(l-le).max(2)-.05)/.07,0,1); w=w*w*(3-2*w); from more_sky import U; from steady import layers; _,_,mp=layers(U+'AP_-120.exr'); mp=cv2.resize(mp,(W,H),interpolation=cv2.INTER_NEAREST); df,dp=F.dist(z['m'],.5,206),F.dist(mp,.5,206); hid=cv2.dilate((df<dp*.965-.35).astype('uint8'),np.ones((7,7),'uint8')).astype('f'); w=np.maximum(w,np.minimum(B(hid,1.2)*1.6,1))[...,None]; o=np.clip(y*(l+.03)/(le+.03),0,1)*(1-w)+f*w
s=np.load('/home/claude/work/film/up_a.npy').astype('f'); k=np.linspace(0,1,60)[:,None,None]; o[:60]=o[:60]; a=np.vstack([s[-UP:],o]).astype(np.float32)
h,w_=a.shape[:2]; as_=W/H; ar=1512/769; hx=min(1,ar/as_)*.965; hy=hx/ar; cy=(1/as_-hy)*.15+2*hy*RISE; Yp,Xp=np.mgrid[0:h,0:w_].astype(np.float32); X=((Xp+.5)/W*2-1)/hx*.5+.5; Y=.5-(((.5-(Yp-UP+.5)/H)*2/as_)-cy)/hy*.5
p=still.look(a,.05,.96,1.18,.55,.9,X,Y); cv2.imwrite(OUT+'still.webp',(np.clip(p,0,1)[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82]); print('still',p.shape,os.path.getsize(OUT+'still.webp')//1000,'KB')
