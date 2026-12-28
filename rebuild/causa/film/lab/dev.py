# develop a frame from the renderer: name frame out [ev] [width]
import sys,json,math; from grade import *
ROOT='/home/claude/w/bh/claude-blend/out/re_causa/film/'
def develop(name,k,ev=-1.05,gr=.006,sun=(15,-122),**kw):
    p=ROOT+name+'/%04d'%k; rgb,z,_=read(p+'.exr'); m=json.load(open(p+'.json')); H,W=z.shape; c=np.array(m['cam']); a=36/m['lens']; x=((np.arange(W)+.5)/W-.5+m['shift'][0])*a; y=(.5-(np.arange(H)+.5)/H)*a*H/W+m['shift'][1]*a; X,Y=np.meshgrid(x,y); d=np.stack([X,Y,-np.ones_like(X)],-1)@c[:3,:3].T; d/=np.linalg.norm(d,axis=-1,keepdims=True); e,az=math.radians(sun[0]),math.radians(sun[1]); s=(math.sin(az)*math.cos(e),math.cos(az)*math.cos(e),math.sin(e)); import lab; return grain(cv2.resize(lab.one(ROOT+name+'/',k,ev,sun),(W,H),interpolation=cv2.INTER_CUBIC),gr)
if __name__=='__main__': 
    y=develop(sys.argv[1],int(sys.argv[2]),float(sys.argv[4]) if len(sys.argv)>4 else -1.05); w=int(sys.argv[5]) if len(sys.argv)>5 else 0
    if w: y=cv2.resize(y,(w,round(y.shape[0]*w/y.shape[1])),interpolation=cv2.INTER_CUBIC)
    save(sys.argv[3],y)
