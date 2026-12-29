# where the standing water is, by the shape of the street itself (the rendered distance is too noisy under an open lens), and the depth pictures made again with it
import sys,os,json;sys.path.insert(0,'/home/claude/work/film');sys.path.insert(0,'/home/claude/work/film/sc')
open('/proc/self/oom_score_adj','w').write('500')
import numpy as np,cv2
import fx
from dn import parts
import pack
os.chdir('/home/claude/work/film');DEF=list(fx.PUD);TALL=[(.05,-4.25,1.55,2.15,.10),(-2.7,-1.1,1.1,.4,.06),(2.5,-.9,1.,.45,.06),(-1.2,2.2,2.4,.8,.07),(2.6,2.9,2.2,.7,.07)]
P=dict(after=[(-.3,-2.3,2.6,.75,.085),(2.9,-1.7,1.2,.5,.06),(-3.3,-1.2,1.1,.45,.06),(1.2,2.6,2.6,.8,.07),(-3.,3.,2.2,.7,.07)],p_after=[(.1,-4.2,2.2,1.7,.10),(2.9,-1.7,1.2,.5,.06),(1.2,2.6,2.6,.8,.07)],coins=[(2.6,.9,2.0,1.5,.10),(-2.5,-1.5,1.3,.7,.07),(-.2,2.6,2.2,.6,.09),(4.6,-1.4,1.2,.8,.08)],p_coins=[(-1.4,-4.6,2.4,1.5,.10),(-1.9,4.9,2.6,1.6,.10)],games=[(.2,-1.75,2.9,.62,.085),(-3.2,-1.1,1.0,.4,.06),(3.8,-.9,1.1,.45,.07),(-1.2,3.2,2.4,.8,.07)],p_games=[(.1,-2.9,2.0,1.35,.09),(-3.2,-1.1,1.0,.4,.06),(3.2,-1.2,1.0,.5,.06),(-1.2,3.2,2.4,.8,.07)],
 sky=[(.2,-2.2,4.6,1.1,.09),(-5.,-3.6,2.6,.8,.08),(5.4,-3.9,2.4,.9,.08),(-3.6,2.8,3.2,.8,.07),(4.2,3.4,3.6,1.,.08),(0.,7.,6.,1.6,.08),(-9.,-.5,3.,1.,.08),(9.,.2,3.,1.1,.08)],p_sky=[(.1,-3.6,2.6,2.4,.10),(-5.,-3.6,2.6,.8,.08),(5.4,-3.9,2.4,.9,.08),(-3.6,2.8,3.2,.8,.07),(4.2,3.4,3.6,1.,.08),(0.,7.,6.,1.6,.08),(-9.,-.5,3.,1.,.08),(9.,.2,3.,1.1,.08)],hero=DEF,p_hero=TALL)
S=dict(hero=('hero',P['hero']),games=('games',P['games']),coins=('coins',P['coins']),sky=('sky',P['sky']),after=('after',P['after']),hall0=('hall0',None),hall1=('hall50',None),p_hero=('p_hero',TALL),p_games=('p_games',P['p_games']),p_coins=('p_coins',P['p_coins']),p_sky=('p_sky',P['p_sky']),p_after=('p_after',P['p_after']),p_hall0=('p_hall0',None),p_hall1=('p_hall50',None))
def go(n):
    f_,pud=S[n];j=json.load(open(f'web/dist/{n}.json'));Z=parts(f'fin/{f_}.exr')['Depth.Z'];Z=(Z[...,0] if Z.ndim==3 else Z).astype(np.float32);H,W=Z.shape
    at=np.array(j['at'],float);f=np.array(j['to'],float)-at;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,f);t=np.tan(np.radians(j['fov'])/2);k=2 if W>1500 else 1
    h,w=H//k,W//k;Y=(1-(np.arange(h)+.5)/h*2)*t;X=((np.arange(w)+.5)/w*2-1)*t*W/H;dz=f[2]+X[None]*r[2]+Y[:,None]*u[2];Zp=np.where(dz<-1e-4,-at[2]/np.minimum(dz,-1e-4),1e4)
    px=at[0]+Zp*(f[0]+X[None]*r[0]+Y[:,None]*u[0]);py=at[1]+Zp*(f[1]+X[None]*r[1]+Y[:,None]*u[1]);m=np.zeros((h,w),np.float32);ok=(dz<0)&(np.abs(px)<(9. if pud and 'sky' in n else 6.5 if pud else 9))&(py>-9.5)&(py<(7.6 if pud else 40))
    if pud: g=np.full((h,w),1.,np.float32);g[ok]=fx.ground_z(px[ok],py[ok],pud);m=np.clip(-g/.006+.35,0,1).astype(np.float32)
    else: m[ok]=1
    Zs=cv2.resize(cv2.medianBlur(np.minimum(Z,200),5),(w,h),interpolation=cv2.INTER_NEAREST);vis=(np.abs(Zs-Zp)<.055*Zp+.05).astype(np.float32);vis=cv2.morphologyEx(cv2.medianBlur(vis,5),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));m=cv2.GaussianBlur(m*vis*ok,(0,0),1.3);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)
    b=pack.aux(Z,j,j['zn'],f'web/dist/{n}_aux.avif',w=1360 if W>H else 640,water=m);print(n,'water',round(float(m.mean()),3),round(b/1024),'KB',flush=True);return cv2.resize(m,(480,round(480*H/W)) if W>H else (240,round(240*H/W)))
s=open('pack.py').read()
if __name__=='__main__':
    L=sys.argv[1:] or list(S);R=[go(n) for n in L];h=max(x.shape[0] for x in R);cv2.imwrite('/home/claude/work/shots/aux.png',np.hstack([np.pad(x,((0,h-x.shape[0]),(0,6))) for x in R])*255)
