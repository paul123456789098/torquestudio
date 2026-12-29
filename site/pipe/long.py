# the first scene has one still camera, so its thirty frames are one long exposure of the place. where nothing flew by, a frame gets the sum of the raw,
# not yet cleaned pictures of all of them: real texture instead of what the cleaner painted. the light that changes (shades of the balls) stays with the frame
import sys; from assets import *; from steady import layers
from concurrent.futures import ThreadPoolExecutor
B=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
def detail(M,MD,V,n,s=2.2,k=float(os.environ.get('LK','1.9'))):
    # the mean of the cleaned pictures is calm but a little painted, the mean of the raw ones is true but still noisy. how noisy, the frames themselves tell.
    # so the true one is let in only as far as what it adds stands above its own noise
    d=M-MD; W=np.array([.27,.67,.06],'f'); l=d@W; vn=B(V/np.maximum(n,1),s*1.6); vd=B(l*l,s); g=np.clip((vd-k*vn)/np.maximum(vd,1e-9),0,1); g=B(g,1.2); d=np.clip(d,-(.6*MD+.01),.9*MD+.02); return MD+B(d,.55)*(g*np.clip((n-3)/5,0,1))[...,None]
class Long:
    def __init__(o,s,fr,near=.5,far=206.):
        o.fr=fr; D=[];N=[];T=[]
        for f in fr: a,b,m=layers(s(f)); D.append(a.astype('f2')); N.append(np.minimum(b,40).astype('f2')); T.append(m.astype('f'))
        H,W=T[0].shape; dm=np.max(T,0); o.mist=dm; far_=F.dist(dm,near,far); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(W*.012)|1,)*2); hid=[]
        for m in T: h=(F.dist(m,near,far)<far_*.965-.35).astype('uint8'); h=cv2.morphologyEx(h,cv2.MORPH_OPEN,np.ones((5,5),'uint8')); hid.append(cv2.dilate(h,k)>0)
        hid=np.stack(hid); R=np.zeros((H,W,3),'f')
        for y in range(0,H,40):
            q=np.stack([d[y:y+40] for d in D]).astype('f'); h=hid[:,y:y+40]; al=h.all(0); q=np.where((~h|al)[...,None],q,np.nan); R[y:y+40]=np.nanmedian(q,0)
        o.R=R; r1=R.mean(2); M=np.zeros((H,W,3),'f'); MD=np.zeros((H,W,3),'f'); n=np.zeros((H,W),'f'); V=np.zeros((H,W),'f'); L_=np.array([.27,.67,.06],'f'); S=[]
        for i in range(len(fr)):
            d=D[i].astype('f'); e=np.abs(B(d.mean(2)-r1,1.6)); st=(~hid[i])&(e<.085*r1+.004); st=cv2.erode(st.astype('uint8'),np.ones((3,3),'uint8')).astype('f'); S.append(st); q=np.minimum(N[i].astype('f'),6*d+.35); M+=q*st[...,None]; V+=(q@L_)**2*st; MD+=d*st[...,None]; n+=st
        o.n=n; q=np.maximum(n,1)[...,None]; o.M=np.where(n[...,None]>0,M/q,R); o.MD=np.where(n[...,None]>0,MD/q,R); o.S=S; o.D=D; ok=np.clip((n-3)/6,0,1); ok=cv2.erode(ok,np.ones((3,3),'uint8'))
        # a picture of the place with nothing in it
        V=np.maximum(V/np.maximum(n,1)-(o.M@L_)**2,0); o.clean=R+(detail(o.M,o.MD,V,n)-R)*B(ok,1.2)[...,None]*(np.abs(o.MD-R)<.2*R+.01); o.ok=ok; print('exposures per point',np.percentile(n,[1,5,25,50,95]),flush=True)
    def frame(o,f):
        i=o.fr.index(f); d=o.D[i].astype('f'); w=B(o.S[i]*o.ok,1.4)*(o.S[i]>0); w=np.minimum(w*1.15,1)[...,None]; s=o.S[i][...,None]; g=B((d-o.MD)*s,9.)/np.maximum(B(s[...,0],9.),.05)[...,None]; return d*(1-w)+(o.clean+g)*w
if __name__=='__main__':
    U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'; fr=list(range(-120,0,4)); s=lambda f:U+f'A9_{f:04d}.exr'; L=Long(s,fr); look=still_air(s,fr)
    a=look(-120,F.load(s(-120))[0],F.load(s(-120))[1]); b=look(-120,L.frame(-120),F.load(s(-120))[1]); c=look(-120,L.clean,L.mist)
    cr=[(560,860,300,900),(860,1160,1300,1900)]; o=np.vstack([np.hstack([(x[y0:y1,x0:x1]*255).astype('uint8') for x in (a,b)]) for y0,y1,x0,x1 in cr]); cv2.imwrite(os.environ.get('LO','/tmp/z1.jpg'),cv2.resize(o,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC)[...,::-1],[1,93]); cv2.imwrite('/tmp/z2.jpg',cv2.resize((c*255).astype('uint8')[...,::-1],(1600,875),interpolation=cv2.INTER_AREA),[1,92])
