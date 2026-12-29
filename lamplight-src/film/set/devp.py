import sys; sys.path.insert(0,'/home/claude/film'); from devc import *
# the places put together from their separate lights: the reference for the page
AX,RR,DW,DG,K=.632,.249,.188,.012,1.6
def rays_(m,W,H):
    s=36/m['mm']; x=((np.arange(W)+.5)/W-.5+m['sx'])*s; y=(.5-(np.arange(H)+.5)/H)*s*H/W+m['sy']*s; X,Y=np.meshgrid(x,y); R=np.array(m['m']); d=np.stack([X,Y,-np.ones_like(X)],-1)@R.T; return np.array(m['p']),d
def drums(m,lc,W,H,th):
    """which picture stands where the lens looks at the drums"""
    o,d=rays_(m,W,H); a=np.radians(m['turn']); c,s=np.cos(a),np.sin(a); L=lambda v:np.stack([v[...,0]*c+v[...,1]*s,-v[...,0]*s+v[...,1]*c,v[...,2]],-1)/K
    o=L(o-np.array(lc)); d=L(d); oy,oz=o[1],o[2]-AX; A=d[...,1]**2+d[...,2]**2; B=oy*d[...,1]+oz*d[...,2]; C=oy*oy+oz*oz-RR*RR; D=B*B-A*C; t=(-B-np.sqrt(np.maximum(D,0)))/A; x=o[0]+t*d[...,0]; y=oy+t*d[...,1]; z=oz+t*d[...,2]; ang=np.arctan2(z,-y)
    i=np.clip(np.round(x/(DW+DG))+1,0,2).astype(int); u=(x-(i-1)*(DW+DG))/(2*(DW/2-.0085))+.5; U=(i+np.clip(u,0,1))/3; V=(ang/(2*np.pi)+np.array(th)[i]+.125)%1; h,w=A_.shape[:2]
    s_=cv2.remap(A_,np.clip(U*w-.5,0,w-1).astype(np.float32),np.clip((1-V)*h-.5,0,h-1).astype(np.float32),cv2.INTER_LINEAR); return s_*(D>0)[...,None]
A_=A
def place(k,ev=2.45,pre='/tmp/pt_',w={},beam=None):
    J=json.load(open(pre+k+'.json')); m=J['meta']; L=layers(find(pre+k)); H,W=L['z'].shape; c=0
    for g in L:
        if g in('z','skin','white','beam'): continue
        c=c+L[g]*w.get(g,1)
    if 'skin' in L: c=c+L['skin']*drums(m,J['lc'],W,H,m['th'])*w.get('skin',1)
    if beam is not None and 'white' in L:
        cam=dict(sensor=36,lens=m['mm'],sx=m['sx'],sy=m['sy'],m=np.vstack([np.hstack([np.array(m['m']),np.array(m['p'])[:,None]]),[0,0,0,1]])); c=c+L.get('beam',0)+L['white']*throw(world(L['z'],cam),J['lamp'],m['aim'],m['th'])
    c=haze(c,L['z'],.010,mx=.6); c=glow(c,W,.05,.03); return film(c,ev,(1,1,1),(1.0,1.28,1.38),.16)
if __name__=='__main__':
    I=[(np.clip(place(k,beam=1 if k in 'VCGR' else None),0,1)*255).astype(np.uint8)[:,:,::-1] for k in sys.argv[2:]]
    while len(I)%2: I.append(np.zeros_like(I[0]))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]))
