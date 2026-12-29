import sys; sys.path.insert(0,'/home/claude/film'); from lab import *
# devc.py out cols ev k... : frames of the moves, picture from the atlas, three strips with their own turn
A=cv2.imread('/home/claude/film/atlas.jpg')[:,:,::-1]; A=cv2.resize(A,(1152,3072),interpolation=cv2.INTER_AREA).astype(np.float32)/255; A=np.where(A<.04045,A/12.92,((A+.055)/1.055)**2.4)
def throw(P,lamp,aim,th,cp=.8):
    y,p,hw,w=aim; d=P-np.array(lamp,np.float32); y,p=np.radians(y),np.radians(p); f=np.array([np.cos(y)*np.cos(p),np.sin(y)*np.cos(p),np.sin(p)]); r=np.array([np.sin(y),-np.cos(y),0]); u=np.cross(r,f); df=d@f; q=np.maximum(df,1e-4); px=(d@r)/q/hw; py=(d@u)/q/hw*1.5; U=px*.5+.5; c=np.clip(np.floor(U*3),0,2).astype(int); V=(np.array(th)[c]+.125+py*.125)%1; H,W=A.shape[:2]
    s=cv2.remap(A,np.clip(U*W-.5,0,W-1).astype(np.float32),np.clip((1-V)*H-.5,0,H-1).astype(np.float32),cv2.INTER_LINEAR); fr=(U*3)%1; e=np.clip((1-abs(px))/.012,0,1)*np.clip((1-abs(py))/.018,0,1)*(df>0)*np.clip((.5-abs(fr-.5))/.02,0,1); fall=np.clip((d**2).sum(-1)/70,.3,8)**cp; return (s*e[...,None]+.02*np.array([1,.62,.30])*(1-e[...,None]))*fall[...,None]
def dev(k,ev,pre='/tmp/mv_'):
    J=json.load(open('/tmp/cam_%s.json'%k)); L=layers(find(pre+k)); H,W=L['z'].shape; c=L['rest']
    if 'white' in L and J['aim'][3]>0: c=c+L['beam']+L['white']*throw(world(L['z'],J['cam']),J['lamp'],J['aim'],J['th'])
    c=haze(c,L['z'],.010,mx=.6); c=glow(c,W,.05,.03); return film(c,ev,(1,1,1),(1.0,1.28,1.38),.16)
if __name__=='__main__':
    n=int(sys.argv[2]); I=[]
    for k in sys.argv[4:]: im=(np.clip(dev(k,float(sys.argv[3])),0,1)*255).astype(np.uint8)[:,:,::-1].copy(); cv2.putText(im,k,(6,16),0,.5,(255,255,255),1); I.append(im)
    while len(I)%n: I.append(np.zeros_like(I[0]))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
