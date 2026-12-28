# numbers cast in glass: the same soft body as the leaves, from the outlines of the brand face. units: cm
import numpy as np, cv2, sys, time
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu, spsolve
from skimage import measure
from PIL import Image,ImageDraw,ImageFont
def mask(s,hpx=220,track=.02,wght=700):
    S=4; f=ImageFont.truetype('/home/claude/film/HG.ttf',int(hpx*S/.70)); f.set_variation_by_axes([wght]); x=0; pos=[]
    for c in s: pos.append(x); x+=f.getlength(c)+track*hpx*S/.7
    a,d=f.getmetrics(); im=Image.new('L',(int(x)+80*S,int(a+d)+40*S)); dr=ImageDraw.Draw(im)
    for c,p in zip(s,pos): dr.text((40*S+p,20*S),c,font=f,fill=255)
    m=np.asarray(im); ys,xs=np.nonzero(m>127); m=m[max(0,ys.min()-16*S):ys.max()+16*S,max(0,xs.min()-16*S):xs.max()+16*S]; h,w=m.shape; m=cv2.resize(m,(w//S,h//S),interpolation=cv2.INTER_AREA).astype(np.float32)/255; base=(20*S+a-max(0,ys.min()-16*S))/S; return m,base
def poisson(m):
    ins=m>.5; idx=-np.ones(ins.shape,int); k=np.argwhere(ins); n=len(k); idx[ins]=np.arange(n); R=[];C=[];V=[]
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        j=idx[np.clip(k[:,0]+dy,0,ins.shape[0]-1),np.clip(k[:,1]+dx,0,ins.shape[1]-1)]; ok=j>=0; R.append(np.arange(n)[ok]);C.append(j[ok]);V.append(-np.ones(ok.sum()))
    R.append(np.arange(n));C.append(np.arange(n));V.append(np.full(n,4.0+.0006)); A=coo_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(n,n)).tocsc(); f=np.zeros(ins.shape); f[ins]=splu(A).solve(np.ones(n)); f/=np.percentile(f[ins],99.5); out=cv2.distanceTransform((~ins).astype(np.uint8),cv2.DIST_L2,5); ing=cv2.distanceTransform(ins.astype(np.uint8),cv2.DIST_L2,5); near=(ing>1.5)&(ing<4); f=np.where(ins,f,-out*np.median(f[near]/ing[near])); return nd.gaussian_filter(f,1.2)
def body(s,height=5.6,T=.62,q=2.6):
    """returns mesh in x (along), y (thickness), z (up), standing on z=0"""
    m,base=mask(s); m=np.pad(m,14); base+=14; f=poisson(m); px=height/220.; h,w=f.shape; g=np.where(f>0,1-(1-np.clip(f,0,1))**q,2*f); ny=int(2*(T+.16)/px/1.0)+1; ys=(np.arange(ny)-(ny-1)/2)*px; G=(ys[:,None,None]**2-T*T*g[None]).astype(np.float32); G=G/(2*np.sqrt(ys[:,None,None]**2+(.45*T)**2*.8)+.02); V,F,_,_=measure.marching_cubes(G,0.0); C=nd.spline_filter(G,order=3,output=np.float32); ev=lambda P:nd.map_coordinates(C,P.T,order=3,prefilter=False); gr=lambda P,e=.6:np.stack([ev(P+e*np.eye(3)[k])-ev(P-e*np.eye(3)[k]) for k in range(3)],1)/(2*e)
    for _ in range(2): d=ev(V); q_=gr(V); V=V-(d/np.maximum((q_**2).sum(1),1e-6))[:,None]*q_
    n=gr(V); n/=np.linalg.norm(n,axis=1,keepdims=True); P=np.stack([(V[:,2]-w/2)*px,(V[:,0]-(ny-1)/2)*px,(base-V[:,1])*px],1); N=np.stack([n[:,2],n[:,0],-n[:,1]],1); 
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]
    if (np.cross(b-a,c-a)*N[F[:,0]]).sum()<0: F=F[:,::-1]
    return dict(v=P.astype(np.float32),f=F.astype(np.int32),n=N.astype(np.float32),w=w*px)
if __name__=='__main__':
    t=time.time(); out={}
    for i,s in enumerate(['$180M','+$340M','$210M','$18M','$42M']): m=body(s); print(s,len(m['v']),m['v'].min(0).round(2),m['v'].max(0).round(2),round(time.time()-t,1)); [out.__setitem__(f'{k}{i}',m[k]) for k in 'vfn']
    np.savez_compressed('data/nums.npz',**out)
