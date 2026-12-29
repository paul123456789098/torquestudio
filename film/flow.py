"""what moved by itself between two keys, seen from the next and from the previous camera. python3.13 flow.py <take> <src dir>  -> NNN_f.npy (Fnx,Fny,Fpx,Fpy in picture widths, y up)"""
import sys,json,glob,os,math,cv2,numpy as np
AS=16/9
sys.path.insert(0,'/home/claude/film'); from encode import near
def camera(k): m=np.array(k['m']).reshape(3,4); fx=k['mm']/36.; return dict(B=np.stack([m[:,0],m[:,1],-m[:,2]],1),C=m[:,3],fx=fx,fy=fx*AS,cx=.5-k['sx'],cy=.5-k['sy']*AS)
def unproj(c,z):
    h,w=z.shape; x=(np.arange(w)+.5)/w; y=1-(np.arange(h)+.5)/h; X,Y=np.meshgrid((x-c['cx'])/c['fx'],(y-c['cy'])/c['fy']); return c['C']+(np.stack([X,Y,np.ones_like(X)],-1)*z[...,None])@c['B'].T
def proj(c,P): q=(P-c['C'])@c['B']; return np.stack([c['cx']+c['fx']*q[...,0]/q[...,2],c['cy']+c['fy']*q[...,1]/q[...,2]],-1)
def council(K):
    B=json.load(open('/home/claude/film/geo/council.json')); z=0
    for b in B[::-1]: b['z']=z; b['c']=z+b['T']/2; z+=b['T']+.012
    H=z; pull=lambda zc,b:2.5*math.exp(-abs((zc-b['c'])/2.9)**2.6*.9)
    def mv(k,j,P,ID):
        D=np.zeros_like(P); on=(P[...,1]<9)&(np.abs(P[...,0])<13)&(P[...,2]>-.05)
        for b in B: m=on&(P[...,2]>=b['z']-.02)&(P[...,2]<b['z']+b['T']+.02); D[...,1]=np.where(m,-(pull(K[j]['zc'],b)-pull(K[k]['zc'],b)),D[...,1])
        return P+D,on
    return mv
def dome(K):
    import cv2
    E=cv2.imread('/home/claude/film/tex/etch.png',0).astype(np.float32)/255; E=cv2.dilate(E,np.ones((13,25),np.uint8)); hh,ww=E.shape
    def mv(k,j,P,ID):
        h=K[k]['h']; L=P-np.array([0,0,h]); a=(np.arctan2(L[...,1],L[...,0])/(2*np.pi)+.75)%1.; v=(L[...,2]-17.2)/4.4; tx=np.where((v>0)&(v<1)&(L[...,1]<0),E[np.clip(((1-v)*hh).astype(int),0,hh-1),np.clip((a*ww).astype(int),0,ww-1)],0.); on=(ID==1)&((tx>.3)|(L[...,2]<.9)|(L[...,2]>26.6)); D=np.zeros_like(P); D[...,2]=np.where(on,K[j]['h']-h,0.); return P+D,on
    return mv
def sheets(K):
    g=globals(); exec(compile(open('/home/claude/film/bl/film.py').read(),'film','exec'),g); start(64,36,1); mp=paper(prn=TEX+'/print.png'); mb=board(); mc=cloth('cover',None,.055,True); o=carved('block.npz',mp,mb,mc); s=Sheets(o,mp)
    def mv(k,j,P,ID):
        Q=P.copy(); on=ID>0
        for i,q in enumerate(s.L):
            m=ID==i+1
            if not m.any(): continue
            t,yaw,al=s.place(i,K[k]['u']); X=P[m][:,:2]-q['d']*t
            if al>0: X=X-(s.L[s.KEEP[0]]['c']-q['c'])*al
            X=X-q['c']; c,sn=math.cos(-yaw),math.sin(-yaw); R=np.stack([X[:,0]*c-X[:,1]*sn,X[:,0]*sn+X[:,1]*c],1)+q['c']; rest=np.concatenate([R,np.full((len(R),1),q['z'])],1); A=s.move(i,rest,K[k]['u']); Q[m]=P[m]+(s.move(i,rest,K[j]['u'])-A)
        return Q,on
    return mv
def run(take,src):
    J=sorted(glob.glob(src+'/[0-9]*.json')); K=[json.load(open(j)) for j in J]; mv=dict(council=council,dome=dome,sheets=sheets)[take](K); C=[camera(k) for k in K]; mx=0
    for i,j in enumerate(J):
        z,ID,_=near(j[:-5],640,360); z=z.astype(np.float64); P=unproj(C[i],np.clip(z,1,1e3)); F=[]; h,w=z.shape; own=np.zeros(z.shape,bool)
        for n in (i+1,i-1):
            if 0<=n<len(K): Q,on=mv(i,n,P,ID); f=proj(C[n],Q)-proj(C[n],P); f[...,1]/=AS; f[~on]=0
            else: f=np.zeros(z.shape+(2,))
            m=(np.abs(f).sum(-1)>2e-5); own|=m; H=f.astype(np.float32)
            if m.any():   # the way every moving point takes until the next key: whoever stands there is told what passes over it
                yy,xx=np.nonzero(m); fx,fy=f[yy,xx,0]*w,-f[yy,xx,1]*AS*h; o=np.argsort(-z[yy,xx]); yy,xx,fx,fy=yy[o],xx[o],fx[o],fy[o]; N=int(np.ceil(np.hypot(fx,fy).max()))+1; best=np.where(m,z,1e9)
                for t in np.linspace(0,1.08,N*2):
                    for ox,oy in ((0,0),(1,0),(0,1),(-1,0),(0,-1)):
                        x=np.round(xx+fx*t).astype(int)+ox; y=np.round(yy+fy*t).astype(int)+oy; g=(x>=0)&(x<w)&(y>=0)&(y<h); x,y,sx,sy=x[g],y[g],xx[g],yy[g]; c=z[sy,sx]<best[y,x]-.02; best[y[c],x[c]]=z[sy[c],sx[c]]; H[y[c],x[c]]=f[sy[c],sx[c]]
                H[m]=f[m]
            F+=[H[...,0],H[...,1]]
        F=np.stack(F+[own.astype(np.float32)]).astype(np.float32); mx=max(mx,np.abs(F[:4]).max()); np.save(j[:-5]+'_f.npy',F)
    print(take,len(J),'largest own motion %.4f of the width'%mx)
def leaves(src):
    """every leaf of every key as smooth functions of its place in the picture: inverse depth, the way to the next key and to the one before. -> NNN_l.npy (leaf, 80): wanted by the projector, which can then find a leaf without searching"""
    J=sorted(glob.glob(src+'/[0-9]*.json')); K=[json.load(open(j)) for j in J]; mv=sheets(K); C=[camera(k) for k in K]; bad=[0,0]; rng=np.random.default_rng(1)
    for i,j in enumerate(J):
        z,ID,_=near(j[:-5],1280,720); z=z.astype(np.float64); h,w=z.shape; P=unproj(C[i],np.clip(z,1,1e3)); O=np.zeros((12,80),np.float32); F=[]
        for n in (i+1,i-1):
            if 0<=n<len(K): Q,on=mv(i,n,P,ID); F.append(proj(C[n],Q)-proj(C[n],P))
            else: F.append(np.zeros(z.shape+(2,)))
        for a in range(12):
            m=cv2.morphologyEx((ID==a+1).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0; m=m&(ID==a+1) if m.sum()>=60 else ID==a+1; y,x=np.nonzero(m)
            if len(y)<60: continue
            q=rng.choice(len(y),min(len(y),16000),False); y,x=y[q],x[q]; X=(x+.5)/w-.5; Y=.5-(y+.5)/h; B=np.stack([X*0+1,X,Y,X*X,X*Y,Y*Y],1); V=np.concatenate([1./z[y,x][:,None],F[0][y,x],F[1][y,x]],1); c=np.linalg.lstsq(B,V,rcond=1e-9)[0]; e=np.abs(B@c-V); O[a,:30]=c.T.ravel(); O[a,30]=len(y)
            S=np.stack([X,Y],1)*np.array([AS,1.]); I=[int(np.argmin(S[:,0]))]; dist=((S-S[I[0]])**2).sum(1)      # points spread over the leaf as far apart as they go: through them the projector lays the way of the whole leaf
            while len(I)<24: g=int(np.argmax(dist)); I.append(g); dist=np.minimum(dist,((S-S[g])**2).sum(1))
            O[a,32:80:2]=X[I]; O[a,33:80:2]=Y[I]; er=(np.percentile(e[:,1:],99)*1512,np.percentile(e[:,0]/V[:,0]**2,99)); os.environ.get('SAY') and print('key',K[i]['u']*36,'leaf',a+1,len(y),'way %.2f px depth %.2f cm'%er,'reach %.0f px'%(np.abs(V[:,1:]).max()*1512)); bad=[max(bad[0],er[0]),max(bad[1],er[1])]
        np.save(j[:-5]+'_l.npy',O)
    print('sheets',len(J),'own motion of the leaves, largest error %.2f px, depth %.2f cm'%tuple(bad))
if __name__=='__main__': leaves(sys.argv[2]) if sys.argv[1]=='sheets' else run(sys.argv[1],sys.argv[2])
