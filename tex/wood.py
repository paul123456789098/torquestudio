# Santos rosewood veneer sheet: 0.32 x 0.32 m, grain along x. Writes albedo, tilt (chatoyance) and pore maps.
import numpy as np, numba as nb, cv2, sys, time
N=int(sys.argv[1]) if len(sys.argv)>1 else 4096
MM=320.0; PX=N/MM
@nb.njit(fastmath=True)
def h2(ix,iy,s):
    n=(ix*374761393+iy*668265263+s*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    return ((n^(n>>16))&0xffffff)/16777215.0
@nb.njit(fastmath=True)
def vn(x,y,s,px,py):   # periodic value noise with quintic fade
    ix=int(np.floor(x)); iy=int(np.floor(y)); fx=x-ix; fy=y-iy
    fx=fx*fx*fx*(fx*(fx*6-15)+10); fy=fy*fy*fy*(fy*(fy*6-15)+10)
    a=h2(ix%px,iy%py,s); b=h2((ix+1)%px,iy%py,s); c=h2(ix%px,(iy+1)%py,s); d=h2((ix+1)%px,(iy+1)%py,s)
    return (a+(b-a)*fx)+((c+(d-c)*fx)-(a+(b-a)*fx))*fy
@nb.njit(fastmath=True)
def n01(xmm,ymm,lx,ly,s):   # noise with feature size lx,ly mm, periodic over the sheet
    px=max(1,int(round(MM/lx))); py=max(1,int(round(MM/ly)))
    return vn(xmm/MM*px,ymm/MM*py,s,px,py)*2-1
@nb.njit(fastmath=True)
def warp(x,y):
    w=7.5*n01(x,y,110,46,1)+3.2*n01(x,y,52,20,2)+1.1*n01(x,y,24,9,3)+.32*n01(x,y,11,3.4,4)
    return w
@nb.njit(parallel=True,fastmath=True)
def field(N):
    dark=np.zeros((N,N),np.float32); tone=np.zeros((N,N),np.float32); fib=np.zeros((N,N),np.float32); tilt=np.zeros((N,N),np.float32); slope=np.zeros((N,N),np.float32)
    for j in nb.prange(N):
        y=(j+.5)/N*MM
        for i in range(N):
            x=(i+.5)/N*MM
            w=warp(x,y); g=(y+w)%MM
            slope[j,i]=-(warp(x+.5,y)-warp(x-.5,y))
            # broad tone bands
            t=.55*n01(x,g,260,15,11)+.32*n01(x,g,200,6.2,12)+.2*n01(x,g,150,2.4,13)
            tone[j,i]=t
            # dark streaks: ridges with a sharp late side
            d=0.0
            for k in range(4):
                per=(11.0,5.2,2.5,1.25)[k]; amp=(1.25,1.15,.85,.55)[k]
                r=n01(x,g,170-30*k,per,20+k)
                r2=n01(x,g+per*.10,170-30*k,per,20+k)
                rid=1-abs(r)*1.9
                if rid<0: rid=0
                sharp=.65+1.9*max(0.0,(r2-r))
                fade=.5+.5*(.72*n01(x,g,105,per*1.7,30+k)+.4*n01(x,g,38,per*.9,35+k))
                fade=max(0.0,min(1.0,(fade-.18)*2.1))
                d+=amp*rid*rid*sharp*fade
            dark[j,i]=d
            f=.5*n01(x,g,16,.34,41)+.34*n01(x,g,9,.17,42)+.22*n01(x,g,5,.09,43)
            fib[j,i]=f
            tilt[j,i]=.55*n01(x+4*n01(x,y,60,30,52),y,9.5,26,50)+.35*n01(x,y,4.6,11,51)+.18*n01(x,g,22,1.0,53)
    return dark,tone,fib,tilt,slope
@nb.njit(fastmath=True)
def pores(N,slope,tone,dark,cnt,seed):
    P=np.zeros((N,N),np.float32); np.random.seed(seed); px=N/MM
    for k in range(cnt):
        cx=np.random.random()*MM; cy=np.random.random()*MM
        jj=int(cy*px)%N; ii=int(cx*px)%N
        if np.random.random()>.45+.4*tone[jj,ii]+.12*dark[jj,ii]: continue
        L=.3+2.9*np.random.random()**2.6; wd=.030+.060*np.random.random()**1.6
        a=slope[jj,ii]+(np.random.random()-.5)*.03; dep=.55+.45*np.random.random()
        nstep=int(L*px)+2; hw=int(wd*px*2)+2
        for s in range(nstep):
            q=(s/nstep-.5); taper=1-abs(q*2)**3
            xx=cx+q*L; yy=cy+q*L*a+.02*np.sin(q*17+k)
            fx=xx*px; fy=yy*px
            for o in range(-hw,hw+1):
                yj=int(np.floor(fy))+o; dy=(yj+.5-fy)/px
                v=dep*taper*np.exp(-(dy/wd)**2*1.6)
                a1=yj%N; b1=int(fx)%N
                if v>P[a1,b1]: P[a1,b1]=v
    return P
t=time.time(); dark,tone,fib,tilt,slope=field(N); print('field',time.time()-t)
P=pores(N,slope,tone,dark,int(MM*MM*3.4),7); print('pores',time.time()-t)
P=cv2.GaussianBlur(P,(0,0),.55*N/4096)
def ss(a,b,x): q=np.clip((x-a)/(b-a),0,1); return q*q*(3-2*q)
tn=np.clip(.5+.62*tone,0,1)
c_lo=np.array([.082,.0205,.0095]); c_mid=np.array([.215,.058,.0195]); c_hi=np.array([.400,.132,.043])   # linear
base=np.where(tn[...,None]<.5, c_lo+(c_mid-c_lo)*(tn[...,None]*2), c_mid+(c_hi-c_mid)*(tn[...,None]*2-1))
dk=np.clip(ss(.12,1.55,dark),0,1)[...,None]
streak=np.array([.020,.0085,.0065])
col=base*(1-dk*.93)+streak*dk*.93
col*= (1+.20*fib[...,None]*(1-.5*dk))
col*= (1+.13*(tilt/np.abs(tilt).max())[...,None])
red=cv2.GaussianBlur(fib,(0,0),3*N/4096)[...,None]; col*=1+red*np.array([.05,.0,-.04])
col=col*(1-.80*P[...,None])+np.array([.010,.005,.004])*.80*P[...,None]
col=np.clip(col,0.002,1)
srgb=np.where(col<=.0031308,col*12.92,1.055*col**(1/2.4)-.055)
cv2.imwrite('wood_alb.png',(np.clip(srgb,0,1)[...,::-1]*255+.5).astype(np.uint8))
tl=np.clip(.5+.5*(tilt/ (np.abs(tilt).max()*.8)),0,1)
aux=np.dstack([np.clip(1-P,0,1),tl,np.clip(.5+.5*fib/np.abs(fib).max(),0,1)])
cv2.imwrite('wood_aux.png',(aux[...,::-1]*255+.5).astype(np.uint8))
print('done',time.time()-t, srgb.reshape(-1,3).mean(0))
