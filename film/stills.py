"""stills for the page without film: python3 stills.py [src root, default frames/final]. the same print as reel.js makes"""
import sys,os,glob,numpy as np,cv2; sys.path.insert(0,'/home/claude/film')
from encode import light; from grade import load,film
R=sys.argv[1] if len(sys.argv)>1 else '/home/claude/film/frames/final'; OUT='/home/claude/vera/assets/img/'
NIGHT=dict(vig=.42,sat=.97); DAY=dict(vig=.12,sat=.95,lift=(.004,.006,.008))
def rd(t,k):
    J=sorted(glob.glob('%s/%s/[0-9]*.exr'%(R,t))); J=[j for j in J if not j.endswith('_ml.exr')]; p='%s/%s/%03d.exr'%(R,t,k) if isinstance(k,int) else J[int(round(k*(len(J)-1)))]; c=load(p); return (c['RGB'] if 'RGB' in c else np.stack([c[q] for q in 'RGB'],-1)).astype(np.float32)
def pr(L,exp=1.,vig=.3,sat=.95,wb=(1,1,1),lift=(.008,.011,.016),flag=None):
    h,w=L.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); t=1. if not flag else (lambda q:q*q*(3-2*q))(np.clip((x/w*1512-22-flag[1])/(flag[2]-flag[1]),0,1)); L=L*(1. if not flag else (flag[0]+(1-flag[0])*t)[...,None]); r=((x/w-.5)**2+((y/h-.5)*h/w)**2)*4; L=np.clip(L,0,8)*exp*np.float32(wb)/((1+vig*r)**2)[...,None]; m=L.mean(-1,keepdims=True); L=np.maximum(m+(L-m)*sat,0); P=film(L*.85); P=np.where(P<=.0031308,P*12.92,1.055*np.maximum(P,1e-6)**(1/2.4)-.055); return np.float32(lift)+P*(1-np.float32(lift))
def put(name,P,box,w,q=80):
    h0,w0=P.shape[:2]; x0,y0,x1,y1=[int(round(a*b)) for a,b in zip(box,(w0,h0,w0,h0))]; I=P[y0:y1,x0:x1]; hh=int(round(w*(y1-y0)/(x1-x0))); I=cv2.resize(I,(w,hh),interpolation=cv2.INTER_AREA if I.shape[1]>w else cv2.INTER_CUBIC); cv2.imwrite(OUT+name+'.webp',(np.clip(I[...,::-1],0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q]); print(name,(w,hh),os.path.getsize(OUT+name+'.webp')//1024,'KB')
if __name__=='__main__':
    a=rd('lamps',0)+rd('lamps',1)*.96; put('pl-hero',pr(light(a),**NIGHT),(.30,0,1,1),1300,80); put('film-hero',pr(light(rd('lamps',4 if os.path.exists(R+'/lamps/004.exr') else 0)),flag=(.42,420,900),**NIGHT),(0,0,1,1),1920,82)
    put('pl-leaves',pr(light(rd('sheets',.82)),**NIGHT),(.34,0,1,1),1000)
    put('pl-council',pr(light(rd('council',.30)),exp=.94,**DAY),(.36,0,1,1),1000)
    put('pl-peers',pr(light(rd('peers',2)+rd('peers',3)),**NIGHT),(.36,.02,.98,1),1000)
    put('pl-acep',pr(light(rd('cabinet',1.)),**DAY),(.46,0,1,1),1000)
    put('pl-dome',pr(light(rd('dome',.66)),**NIGHT),(.36,0,.98,1),1000)
    put('pl-foot',pr(light(rd('foot',0)),**NIGHT),(.16,0,.84,1),1000)
