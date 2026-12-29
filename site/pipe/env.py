# what a chrome ball sees at the place of the pour. gathered from the balls that were really filmed: every open pixel of every ball tells the light of one direction.
# the page takes it for the parts of a ball that other balls hid from the camera in both neighbouring frames
import json,base64,zlib,subprocess,sys,os,numpy as np,cv2,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
M=json.load(open('meta.json'))['reels']['B2']; R=.46; EW,EH=1024,512
def sim():
    j=json.load(open('a/pour.json')); u=np.frombuffer(zlib.decompress(base64.b64decode(j['b']),-15),np.uint8); m,n=j['m'],j['n']; k=m*n*3
    v=((u[:k].astype(np.uint16)<<8)|u[k:2*k]).astype(np.int16).reshape(m,n,3).astype(np.int64); X=np.cumsum(v,0)*j['q']; return j['f0'],X,u[2*k:2*k+n].astype(int),u[2*k+n:2*k+2*n].astype(int)
def rot(q): x,y,z,w=q; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def frames():
    W,H,TH=M['w'],M['h'],M['th']; p=subprocess.Popen(['ffmpeg','-v','error','-i','a/B2.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); i=0
    while True:
        b=p.stdout.read(W*TH*3)
        if len(b)<W*TH*3: break
        yield M['frames'][i],np.frombuffer(b,np.uint8).reshape(TH,W,3)[:H]; i+=1
def gather(f_lo=300,f_hi=408,step=1):
    f0,X,born,dead=sim(); W,H=M['w'],M['h']; D=[];C=[]
    for f,im in frames():
        if f<f_lo or f>f_hi or f-f0<0 or f-f0>=len(X)-1: continue
        c=M['cam'][f-M['f0']]; Cp=np.array(c[:3]); Rm=rot(np.array(c[3:7])/np.linalg.norm(c[3:7])); tx=18/c[7]; t=f-f0; ok=(t>=born)&(t<=dead)&(X[t,:,2]>-10); p0=X[t]; p1=np.where((t+1<=dead)[:,None],X[t+1],X[t]); dv=(p1-p0)*.5; P=p0+dv*.5; l=(P-Cp)@Rm; dist=-l[:,2]; ok&=dist>1.2
        ids=np.where(ok)[0]; ids=ids[np.argsort(-dist[ids])]; Z=np.zeros((H//2,W//2),np.int32)-1; px=W/2/tx; U={}
        for i in ids:
            cx,cy=l[i,0]/dist[i],l[i,1]/dist[i]; L=np.linalg.norm(P[i]-Cp); r=R/math.sqrt(max(L*L-R*R,.01))*math.sqrt(1+cx*cx+cy*cy)*px; u=W/2+cx*px; v=H/2-cy*px; U[i]=(u,v,r,L); cv2.circle(Z,(int(u/2),int(v/2)),max(1,int(r/2*1.03+.5)),int(i),-1)
        n=0
        for i in ids[::-1]:
            u,v,r,L=U[i]
            if r<26 or np.linalg.norm(dv[i])/L*px>r*.22: continue
            x0,x1,y0,y1=int(max(2,u-r)),int(min(W-3,u+r)),int(max(2,v-r)),int(min(H-3,v+r))
            if x1-x0<8 or y1-y0<8: continue
            st=max(1,int(r/45)); yy,xx=np.mgrid[y0:y1:st,x0:x1:st]; d=np.stack([(xx+.5-W/2)/px,-(yy+.5-H/2)/px,-np.ones(xx.shape)],-1)@Rm.T; d/=np.linalg.norm(d,axis=-1,keepdims=True); e=P[i]-Cp; b=d@e; q=b*b-(L*L-R*R); g=(q>R*R*.035)&(Z[yy//2,xx//2]==i)
            for a_,b_ in((-3,0),(3,0),(0,-3),(0,3)): g&=Z[np.clip(yy//2+b_,0,H//2-1),np.clip(xx//2+a_,0,W//2-1)]==i
            if g.sum()<20: continue
            tt=b[g]-np.sqrt(q[g]); N=(d[g]*tt[:,None]-e)/R; dd=d[g]; D.append((dd-2*(dd*N).sum(-1,keepdims=True)*N).astype(np.float32)); C.append(im[yy[g],xx[g]]); n+=1
        print(f,'balls',n,flush=True)
    return np.concatenate(D),np.concatenate(C).astype(np.float32)/255
def bake(D,C):
    lon=np.arctan2(D[:,0],-D[:,1]); u=((lon/(2*math.pi)+.5)*EW).astype(int)%EW; v=np.clip(((.5-np.arcsin(np.clip(D[:,2],-1,1))/math.pi)*EH).astype(int),0,EH-1); k=v*EW+u; n=EW*EH
    mean=None
    for it in range(4):
        w=np.ones(len(C),np.float32) if mean is None else np.exp(-((C-mean[k])**2).sum(-1)/(2*[0,.20,.13,.10][it]**2)).astype(np.float32); s=np.stack([np.bincount(k,w*C[:,c],n) for c in range(3)],-1); W_=np.bincount(k,w,n); a=s.reshape(EH,EW,3); b=W_.reshape(EH,EW)
        # wider where little was seen, all the way round the horizon
        o=np.zeros_like(a); ow=np.zeros_like(b)
        for sg in((.7 if it>1 else 1.4),2.5,6,14,40):
            pad=int(sg*4)+1; A=np.concatenate([a[:,-pad:],a,a[:,:pad]],1); B=np.concatenate([b[:,-pad:],b,b[:,:pad]],1); A=cv2.GaussianBlur(A,(0,0),sg)[:,pad:-pad]; B=cv2.GaussianBlur(B,(0,0),sg)[:,pad:-pad]; g=np.clip(1-ow,0,1)*np.clip(B/3,0,1)*(B>1e-4); o+=g[...,None]*A/np.maximum(B,1e-6)[...,None]; ow+=g
        mean=(o/np.maximum(ow,1e-6)[...,None]).reshape(-1,3).astype(np.float32)
    return mean.reshape(EH,EW,3),b
# the round view itself was filmed from the middle of the pour (film/film_p.py). the balls tell how bright it has to be, the other balls are put into it where they hung
P0=np.array([.2,62.2,9.7])
def dirs(): v,u=np.mgrid[0:EH,0:EW]; la=(.5-(v+.5)/EH)*math.pi; lo=((u+.5)/EW-.5)*2*math.pi; return np.stack([np.cos(la)*np.sin(lo),-np.cos(la)*np.cos(lo),np.sin(la)],-1)
def look_up(E,r): lo=np.arctan2(r[...,0],-r[...,1]); u=((lo/(2*math.pi)+.5)*EW-.5).astype(np.float32)%EW; v=((.5-np.arcsin(np.clip(r[...,2],-1,1))/math.pi)*EH-.5).astype(np.float32); return cv2.remap(E,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def view(D,C,f=336):
    global EW,EH
    import film as F
    x,_=F.load('/home/claude/work/film/full/pano.exr'); x=x[:,::-1].copy(); EH,EW=x.shape[:2]; y=F.film(np.minimum(x,40).astype('f'),0.,vig=0,bloom=.6,hal=.6)
    # brightness and colour of the sky as the filmed balls show it. the dark stays dark
    E,b=bake(D,C); d=dirs(); sky=(d[...,2]>.10)&(d[...,2]<.75)&(d[...,1]<-.35)&(b>6); ye=cv2.GaussianBlur(y,(0,0),5)[sky]; ee=cv2.GaussianBlur(E,(0,0),4)[sky]; g=np.log(ee.mean(0))/np.log(ye.mean(0)); print('sky here',ye.mean(0).round(3),'on the balls',ee.mean(0).round(3),'power',g.round(3))
    low=(d[...,2]<-.03)&(d[...,2]>-.25)&(d[...,1]<-.5)&(b>6); print('field here',cv2.GaussianBlur(y,(0,0),5)[low].mean(0).round(3),'on the balls',cv2.GaussianBlur(E,(0,0),4)[low].mean(0).round(3))
    y=(np.clip(y,0,1)**g[None,None]).astype(np.float32); base=y.copy(); out=y.copy()
    f0,X,born,dead=sim(); t=f-f0; ok=(t>=born)&(t<=dead)&(X[t,:,2]>-10); P=X[t][ok]-P0; L=np.linalg.norm(P,axis=1); P=P[(L>2.3)&(L<34)]; L=np.linalg.norm(P,axis=1); n=0
    for i in np.argsort(-L):
        p,l=P[i],L[i]; a=math.asin(R/l); la=math.asin(p[2]/l); lo=math.atan2(p[0],-p[1]); v0=int((.5-(la+a)/math.pi)*EH)-1; v1=int((.5-(la-a)/math.pi)*EH)+2; w=a/max(math.cos(la),.15)*1.1; u0=int(((lo-w)/(2*math.pi)+.5)*EW)-1; u1=int(((lo+w)/(2*math.pi)+.5)*EW)+2
        vv=np.arange(max(0,v0),min(EH,v1)); uu=np.arange(u0,u1)
        if len(vv)<1 or len(uu)>EW: continue
        dd=d[vv[:,None],uu[None]%EW]; b_=dd@p; q=R*R-(l*l-b_*b_); e=np.sqrt(np.maximum(l*l-b_*b_,0)); cov=np.clip((R-e)/(l*2*math.pi/EW)+.5,0,1)[...,None]; tt=b_-np.sqrt(np.maximum(q,0)); N=(dd*tt[...,None]-p)/R; N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9; r=dd-2*(dd*N).sum(-1,keepdims=True)*N; c=look_up(base,r)*.95; o=out[vv[:,None],uu[None]%EW]; out[vv[:,None],uu[None]%EW]=o*(1-cov)+c*cov; n+=1
    print('balls in the mirror',n); return out
if __name__=='__main__':
    D,C=gather(); print('samples',len(D)); EW,EH=1536,768; E=view(D,C); cv2.imwrite('a/b_env.webp',(np.clip(E,0,1)[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,80]); cv2.imwrite('/tmp/env.jpg',(np.clip(E,0,1)[...,::-1]*255).astype(np.uint8),[1,92])
