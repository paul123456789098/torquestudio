# wet asphalt: crushed stone in binder, worn flat by traffic, with a shallow puddle. millimetres. -> road.npz
import numpy as np, cv2, sys, time
t0=time.time(); rng=np.random.default_rng(11); MM=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
X0,X1,Y0,Y1=-760,760,-560,620; W=int((X1-X0)/MM); H=int((Y1-Y0)/MM)
def noise(cell,seed):
    r=np.random.default_rng(seed); a=r.standard_normal((int((Y1-Y0)/cell)+4,int((X1-X0)/cell)+4)).astype(np.float32); return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
h=(-2.1+noise(2.2,1)*.22+noise(5,2)*.25+noise(1.0,3)*.10).astype(np.float32); alb=np.full((H,W),.020,np.float32); alb*=1+noise(30,4)*.12; rock=np.zeros((H,W),np.float32)
def stones(n,r0,r1,top0,top1,s0,s1):
    cx=rng.uniform(X0,X1,n); cy=rng.uniform(Y0,Y1,n); R=rng.uniform(r0,r1,n)
    for i in range(n):
        r=R[i]; a=int((cx[i]-r*1.5-X0)/MM); b=int((cx[i]+r*1.5-X0)/MM)+2; c=int((cy[i]-r*1.5-Y0)/MM); d=int((cy[i]+r*1.5-Y0)/MM)+2; a,c=max(a,0),max(c,0); b,d=min(b,W),min(d,H)
        if b-a<3 or d-c<3: continue
        x=(np.arange(a,b)+.5)*MM+X0-cx[i]; y=((np.arange(c,d)+.5)*MM+Y0-cy[i])[:,None]; k=rng.integers(5,8); th=np.sort(rng.uniform(0,2*np.pi,k)+np.arange(k)*0); th=np.arange(k)/k*2*np.pi+rng.uniform(-.38,.38,k); q=None
        rad=r*rng.uniform(.72,1.12,k); sl=rng.uniform(s0,s1,k)
        for j in range(k):
            e=(rad[j]-(x*np.cos(th[j])+y*np.sin(th[j])))*sl[j]; q=e if q is None else np.minimum(q,e)
        top=rng.uniform(top0,top1); tl=rng.normal(0,.035,2); T=top+x*tl[0]+y*tl[1]; z=np.where(q<0,-9,0)+np.minimum(-2.6+q,T); g=.55; z=np.where(q<0,-9,T-g*np.log1p(np.exp((T-(-2.6+q))/g)))
        v=h[c:d,a:b]; m=z>v; v[m]=z[m]; al=rng.choice([.045,.065,.09,.12,.19,.34],p=[.26,.28,.22,.14,.08,.02])*rng.uniform(.8,1.2); alb[c:d,a:b][m]=al; rock[c:d,a:b][m]=1
A=(X1-X0)*(Y1-Y0); stones(int(A/34),1.3,2.8,-1.7,-.7,1.2,3.0); stones(int(A/120),2.8,4.6,-1.2,-.25,1.0,2.6); stones(int(A/210),4.4,7.6,-.8,0.,.9,2.4)
h+=noise(1.3,8)*.05+noise(.0+MM*1.01,9)*.018*rock
# the lie of the road: a shallow dish where the foot comes down, dry shoulders behind it
x=(np.arange(W)+.5)*MM+X0; y=((np.arange(H)+.5)*MM+Y0)[:,None]
lie=noise(260,21)*1.1+noise(120,22)*.55+noise(60,23)*.22
dish=-2.9*np.exp(-((x+40)/330)**2-((y+130)/190)**2)-2.2*np.exp(-((x-330)/210)**2-((y-150)/120)**2)-1.6*np.exp(-((x+430)/190)**2-((y-210)/120)**2)
z=(h+lie+dish+1.75).astype(np.float32)
print('wet',(z<0).mean(),'t',round(time.time()-t0,1)); np.savez('/home/claude/umbra/out/road.npz',z=z.astype(np.float32),alb=alb.astype(np.float32),rock=rock.astype(np.uint8),mm=MM,x0=X0,y0=Y0)
s=np.clip(z,None,.0); gx=cv2.Sobel(z,cv2.CV_32F,1,0)/8/MM; gy=cv2.Sobel(z,cv2.CV_32F,0,1)/8/MM; sh=np.clip((.5-gx*.7-gy*.4),0,1); im=np.dstack([sh*alb*6]*3); im[z<0]=im[z<0]*.35+np.array([.10,.05,.03]); cv2.imwrite('/home/claude/umbra/out/road.jpg',np.clip(im**.45*255,0,255)[::-1])
