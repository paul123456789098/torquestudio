# the sheets of concrete as they travel with the page: only the tone, as a ratio to its own mean, cut into tiles. the frames of the film carry the light, the walls keep their own skin
import cv2,json,sys,os,io,numpy as np
from PIL import Image
T='/home/claude/og/film/tex/out/'; O='/home/claude/og/film/tex/ship/'; S='/home/claude/og/film/scans/'
# name of the sheet: metres it covers, pixels to the metre on the page, part that is used (metres from the lower left corner)
SH=dict(lw_tall=(30,17.4,125),bw=(46,17.4,110),fin=(8,17.4,100),ceil=(27.7,46,72),g8=(8,8,150),floor=(30,76,58),sl=(46,19,115),sf=(12,24,150),sfw=(20,20,90),rib=(26,1.8,230),fa=(72,31,105,(0,0,57.6,24.8)),bk=(32,12.6,175),cf=(82,64,28),lg=(5.2,2.4,620))
CALM=dict(bw=.62,fin=.62,ceil=.50,floor=.62,sf=.34,sfw=.42,cf=.5,fa=.9,lg=1.3)
lin=lambda a: np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
def lum(a): return a[...,2]*.2126+a[...,1]*.7152+a[...,0]*.0722   # opencv order
def code(L): return (np.clip(np.sqrt(L*.5),0,1)*255+.5).astype(np.uint8)
def main(only=()):
    J=json.load(open(O+'ship.json')) if os.path.exists(O+'ship.json') else {}
    for k,(W,H,d,*u) in SH.items():
        if only and k not in only: continue
        a=cv2.imread(T+k+'_a.jpg'); h,w=a.shape[:2]; a=lin(a.astype(np.float32)/255.); m=np.array(cv2.mean(a)[:3])[::-1]; L=lum(a); ml=float(cv2.mean(L)[0]); L/=ml
        x0,y0,uw,uh=u[0] if u else (0,0,W,H); px=w/W; L=L[h-int(round((y0+uh)*px)):h-int(round(y0*px)),int(round(x0*px)):int(round((x0+uw)*px))]
        tw,th=int(round(uw*d/2)*2),int(round(uh*d/2)*2)
        if tw<L.shape[1]: L=cv2.resize(L,(tw,th),interpolation=cv2.INTER_AREA)
        else: tw,th=L.shape[1],L.shape[0]
        g=CALM.get(k,1.); L=np.maximum(L,.02)**g; L/=float(cv2.mean(L)[0]); cv2.imwrite(O+k+'.png',code(L)); J[k]=dict(W=W,H=H,u=[x0,y0,uw,uh],w=tw,h=th,mean=[float(v) for v in m],lum=ml); print(k,tw,th,'%.1f MP'%(tw*th/1e6),'mean',np.round(m,3),flush=True)
    # what the lens sees when it comes close: a photograph of a real wall, 1.7 m
    if not only or 'micro' in only:
        p=lin(cv2.imread(S+'painted_plaster_wall_diff.jpg').astype(np.float32)/255.); g=lum(p)[...,None]; p=g+(p-g)*.4; k=1-.55+.55*p/np.array([.355,.385,.40],np.float32); L=lum(k); print('micro mean',L.mean(),p.shape); J['micro']=dict(mean=float(L.mean())); L=cv2.resize(L,(1024,1024),interpolation=cv2.INTER_AREA); cv2.imwrite(O+'micro.png',code(L))
    json.dump(J,open(O+'ship.json','w')); print('%.1f MP'%sum(v['w']*v['h']/1e6 for v in J.values() if 'w' in v))
if __name__=='__main__': main(sys.argv[1:])
