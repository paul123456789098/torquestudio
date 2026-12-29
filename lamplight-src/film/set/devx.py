import sys; sys.path.insert(0,'/home/claude/film'); from devc import *
# several pictures at once: (yaw, pitch, half width, cell)
def four(k,ev,T,w=1,cp=.8,rest=1):
    J=json.load(open('/tmp/cam_%s.json'%k)); L=layers(find('/tmp/mv_'+k)); H,W=L['z'].shape; P=world(L['z'],J['cam']); c=L['rest']*rest
    for y,p,h,q in T: c=c+w*L['white']*(throw(P,J['lamp'],(y,p,h,1),[q/4]*3,cp))
    c=haze(c,L['z'],.008,mx=.55); c=glow(c,W,.05,.03); return (np.clip(film(c,ev,(1,1,1),(1.0,1.28,1.38),.16),0,1)*255).astype(np.uint8)[:,:,::-1]
if __name__=='__main__':
    T=[(100,17,.6,0),(10,17,.6,1),(-80,17,.6,2),(190,17,.6,3)]; I=[four(k,2.45,T) for k in('X1','X2','X3','X4')]; cv2.imwrite('/tmp/x4.jpg',np.vstack([np.hstack(I[:2]),np.hstack(I[2:])]))
