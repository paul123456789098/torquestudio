# cast concrete as it comes out of real shuttering: panels or boards, pour lifts, tie holes, blow holes, runs of rain. Photo scans give the grain, the logic of the pour is worked out here.
import numpy as np, cv2, math
from numba import njit
S='/home/claude/og/film/scans/'
_c={}
def rs(seed): return np.random.default_rng(seed)
def noise(h,w,sy,sx,seed,oct=1,gain=.5):
    out=np.zeros((h,w),np.float32); a=1.; t=0.; r=rs(seed)
    for o in range(oct):
        gh=max(2,int(math.ceil(h/sy))+3); gw=max(2,int(math.ceil(w/sx))+3); g=r.standard_normal((gh,gw)).astype(np.float32)
        big=cv2.resize(g,(max(w,int(gw*sx))+1,max(h,int(gh*sy))+1),interpolation=cv2.INTER_CUBIC) if (gw*sx*gh*sy)<4e8 else cv2.resize(g,(w+int(3*sx),h+int(3*sy)),interpolation=cv2.INTER_CUBIC)
        oy=int(r.integers(0,max(1,big.shape[0]-h))); ox=int(r.integers(0,max(1,big.shape[1]-w))); out+=a*big[oy:oy+h,ox:ox+w]; t+=a*a; a*=gain; sy=max(1.,sy/2); sx=max(1.,sx/2)
    return out/math.sqrt(t)
def scan(name,px_per_m,size_m=2.):
    """photo as ratio to its own soft average, scaled to px_per_m; linear"""
    k=(name,round(px_per_m,2))
    if k not in _c:
        a=cv2.imread(S+name+'.jpg')[...,::-1].astype(np.float32)/255.; a=a**2.2; n=int(round(size_m*px_per_m)); 
        if n<a.shape[0]: a=cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA)
        else: a=cv2.resize(a,(n,n),interpolation=cv2.INTER_CUBIC)
        pad=n//2; b=np.pad(a,((pad,pad),(pad,pad),(0,0)),'wrap'); m=cv2.GaussianBlur(b,(0,0),n/5.)[pad:-pad,pad:-pad][:n,:n]; _c[k]=(a/np.maximum(m,1e-3)).astype(np.float32)
    return _c[k]
def patch(img,h,w,r,rot=True):
    H,W=img.shape[:2]; y=int(r.integers(0,H)); x=int(r.integers(0,W)); a=np.take(np.take(img,np.arange(y,y+h)%H,0),np.arange(x,x+w)%W,1)
    if rot and r.random()<.5: a=a[::-1]
    if rot and r.random()<.5: a=a[:,::-1]
    return a
@njit(cache=True)
def pits(alb,hei,xs,ys,rs_,asp,dep):
    H,W=hei.shape
    for i in range(len(xs)):
        cx,cy,r,a,d=xs[i],ys[i],rs_[i],asp[i],dep[i]; rx=r*a; ry=r/a; R=int(max(rx,ry)*1.6)+2
        for y in range(max(0,int(cy)-R),min(H,int(cy)+R+1)):
            for x in range(max(0,int(cx)-R),min(W,int(cx)+R+1)):
                u=(x-cx)/rx; v=(y-cy)/ry; q=u*u+v*v; q=q*(1.+.35*math.sin(3.*math.atan2(v,u)+i*1.7))
                if q<1.: 
                    k=1.-q*q; cov=min(1.,rx*ry*3.) ; hei[y,x]-=d*k*cov; alb[y,x]*=1.-.62*k*cov*(.65+.35*(v+1.)*.5)
@njit(cache=True)
def runs(M,xs,ys,ln,wd,am,seed):
    """rain runs: each wanders a little and dries out on the way down"""
    np.random.seed(seed); H,W=M.shape
    for i in range(len(xs)):
        x=xs[i]; y=ys[i]; L=ln[i]; w=wd[i]; a=am[i]; vx=0.; n=int(L)
        for k in range(n):
            yy=int(y)+k
            if yy>=H: break
            if yy<0: continue
            vx=vx*.96+(np.random.random()-.5)*.09; x+=vx; t=k/L; f=a*min(1.,k/(8.+w*2.))*(1.-t)**1.3; ww=w*(1.-.45*t)+.6; R=int(ww*2.2)+1
            for xx in range(max(0,int(x)-R),min(W,int(x)+R+1)):
                u=(xx-x)/ww; M[yy,xx]+=f*math.exp(-u*u*1.6)
def tie(alb,hei,rough,cx,cy,ppm,r,rust):
    H,W=hei.shape; R=.017*ppm; pad=int(R*4)+4; y0,y1=max(0,int(cy)-pad),min(H,int(cy)+pad+1); x0,x1=max(0,int(cx)-pad),min(W,int(cx)+pad+1)
    if y1<=y0 or x1<=x0: return
    y,x=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=np.hypot(x-cx,y-cy)/R; k=np.clip((1.12-d)/.24,0,1); fill=r.random(); dep=6+16*(1-fill)
    hei[y0:y1,x0:x1]-=dep*k; s=alb[y0:y1,x0:x1]; tone=1-(.18+.5*(1-fill))*k-.10*np.exp(-((d-1.25)/.3)**2); s*=tone[...,None]
def concrete(W,H,ppm,seed=1,style='panel',pw=1.8,ph=.9,lift=2.7,base=(.45,.415,.36),sills=None,wear=1.,holes=1.,wet=0.,stain=1.,scansize=2.):
    """W,H metres. returns linear albedo (h,w,3), height in mm, roughness. row 0 is the top"""
    r=rs(seed); w,h=int(round(W*ppm)),int(round(H*ppm)); alb=np.ones((h,w,3),np.float32); hei=np.zeros((h,w),np.float32); rough=np.full((h,w),.78,np.float32)
    P1=scan('painted_plaster_wall_diff',ppm,scansize); P2=scan('plastered_wall_diff_2k',ppm,scansize*.8); P3=scan('concrete_floor_02_diff_2k',ppm,scansize*1.3); G=scan('grey_plaster_03_diff_2k',ppm,scansize*.7)
    tn=np.ones((h,w),np.float32)
    if style=='panel':
        cols=int(math.ceil(W/pw)); rows=int(math.ceil(H/ph)); lt=r.normal(0,.028,rows//3+3)
        for j in range(rows):
            y1=h-int(round(j*ph*ppm)); y0=max(0,h-int(round((j+1)*ph*ppm)))
            for i in range(cols):
                x0=int(round(i*pw*ppm)); x1=min(w,int(round((i+1)*pw*ppm)))
                if x1<=x0 or y1<=y0: continue
                hh,ww=y1-y0,x1-x0; a=patch(P1,hh,ww,r); b=patch(P2,hh,ww,r); c=patch(P3,hh,ww,r)
                q=a**(1.25+.5*r.random())*b**.45*c**(.05+.07*r.random()); t=1+r.normal(0,.04)+lt[j//3]; yy=np.linspace(-1,1,hh)[:,None]; xx=np.linspace(-1,1,ww)[None]
                q=q*(t*(1+r.normal(0,.02)*yy+r.normal(0,.015)*xx))[...,None]*(1+r.normal(0,.006,3)); alb[y0:y1,x0:x1]=q
                hei[y0:y1,x0:x1]+=r.normal(0,.55)+r.normal(0,.35)*yy+r.normal(0,.35)*xx+.5*(1-xx**2)*r.normal(.5,.4)
        # joints: a thin fin or groove, cement water that bled through
        J=np.zeros((h,w),np.float32); lw=max(1.,.0035*ppm)
        def seam(vert,p,a0,a1):
            n=a1-a0; wob=noise(1,n,1,ppm*.25,int(r.integers(1e9)))[0]*lw*.35; amp=np.clip(.75+.35*noise(1,n,1,ppm*.18,int(r.integers(1e9)))[0],.15,1.3); bleed=np.clip(noise(1,n,1,ppm*.12,int(r.integers(1e9)))[0]-.35,0,2)
            R=int(ppm*.03)+3; q0=int(p)-R; idx=np.arange(0,2*R+1)[None]+q0-p; d=np.abs(idx-wob[:,None]); core=np.exp(-(d/lw)**2)*amp[:,None]; hal=np.exp(-d/(.010*ppm+.5))*bleed[:,None]
            tone=1-.40*core-.10*hal; hh_=(-1.1*core+.25*hal)
            if vert:
                x0=max(0,q0); x1=min(w,q0+2*R+1); s=slice(x0-q0,x1-q0)
                if x1>x0: alb[a0:a1,x0:x1]*=tone[:,s,None]; hei[a0:a1,x0:x1]+=hh_[:,s]
            else:
                y0=max(0,q0); y1=min(h,q0+2*R+1); s=slice(y0-q0,y1-q0)
                if y1>y0: alb[y0:y1,a0:a1]*=tone[:,s].T[...,None]; hei[y0:y1,a0:a1]+=hh_[:,s].T
        for i in range(1,cols):
            for j in range(rows):
                y1=h-int(round(j*ph*ppm)); y0=max(0,h-int(round((j+1)*ph*ppm)))
                if y1>y0: seam(True,i*pw*ppm+r.normal(0,.0012*ppm),y0,y1)
        for j in range(1,rows): seam(False,h-j*ph*ppm,0,w)
        for j in range(rows):
            for i in range(cols):
                for u in (.1667,.5,.8333):
                    for v in (.25,.75):
                        tie(alb,hei,rough,(i+u)*pw*ppm+r.normal(0,.002*ppm),h-(j+v)*ph*ppm+r.normal(0,.002*ppm),ppm,r,0)
    else:
        wood=scan('oak_wood_planks_diff',ppm,1.6)[...,1]; vert=style=='board'; L=W if vert else H; T=H if vert else W; p=0.; A=alb if vert else np.transpose(alb,(1,0,2)); B=hei if vert else hei.T
        while p<L:
            bw=float(r.choice([.095,.12,.12,.145,.145,.18])); x0=int(round(p*ppm)); x1=min(A.shape[1],int(round((p+bw)*ppm))); q=-r.random()*3.
            if x1<=x0: break
            while q<T:
                ln=float(r.uniform(2.2,4.2)); y0=max(0,int(round(q*ppm))); y1=min(A.shape[0],int(round((q+ln)*ppm))); q+=ln
                if y1<=y0: continue
                hh,ww=y1-y0,x1-x0; g=patch(wood.T,hh,ww,r); a=patch(P1,hh,ww,r); b=patch(P2,hh,ww,r); xx=np.linspace(-1,1,ww)[None]
                c=patch(P3,hh,ww,r); A[y0:y1,x0:x1]=a**1.5*b**.5*c**.10*(g[...,None]**.16)*(1+r.normal(0,.045))*(1+r.normal(0,.005,3)); B[y0:y1,x0:x1]=(g-1)*5.+r.normal(0,1.5)+r.normal(0,.6)*xx+.6*r.normal(0,1)*xx**2
                if y0>2: A[y0-1:y0+1,x0:x1]*=.72; B[y0-1:y0+1,x0:x1]-=1.2
            n=A.shape[0]; amp=np.clip(.4+.6*noise(1,n,1,ppm*.3,int(r.integers(1e9)))[0],0,1.6)
            for k,g in ((-1,.35),(0,1.),(1,.35)):
                if 0<=x1+k<A.shape[1]: A[:,x1+k]*=(1-.36*g*amp)[:,None]; B[:,x1+k]+=1.7*g*amp*(1 if r.random()<.6 else -1)
            p+=bw
    # one pour after another
    k=0
    yl=H-lift*r.uniform(.8,1.1)
    while yl>0:
        y=int(yl*ppm); wob=(noise(1,w,1,ppm*1.1,int(r.integers(1e9)),2)[0]*.018*ppm); yy=np.arange(max(0,y-int(.25*ppm)),min(h,y+int(.25*ppm)))
        d=(yy[:,None]-y-wob[None]); band=np.exp(-(d/(.012*ppm+.6))**2)*np.clip(.5+.6*noise(len(yy),w,ppm*.1,ppm*.6,int(r.integers(1e9))),0,1.3); up=np.clip(-d/(.22*ppm),0,1); 
        alb[yy[0]:yy[-1]+1]*=(1-.17*band-.05*np.where(d<0,np.exp(d/(.10*ppm)),0))[...,None]; hei[yy[0]:yy[-1]+1]-=.8*band; yl-=lift*r.uniform(.9,1.08)
    # soft tone of the pour, clouds of form oil, columns of damp
    tn*=1+.040*noise(h,w,ppm*2.6,ppm*1.7,seed+11,3)+.030*noise(h,w,ppm*3.5,ppm*.22,seed+12,3)+.018*noise(h,w,ppm*.5,ppm*.42,seed+13,3)
    # blow holes, in clouds
    A_=W*H; n=int(A_*95*holes); den=np.clip(.35+.9*noise(max(8,h//16),max(8,w//16),ppm*.9/16,ppm*.8/16,seed+21,3),0,None); den/=den.sum(); pick=r.choice(den.size,n,p=den.ravel()); ys=(pick//den.shape[1]+r.random(n))*h/den.shape[0]; xs=(pick%den.shape[1]+r.random(n))*w/den.shape[1]
    rad=(.0011*(1-r.random(n))**(-1/2.6)); rad=np.minimum(rad,.011)*ppm; keep=rad>.28; al=np.ones((h,w),np.float32); pits(al,hei,xs[keep].astype(np.float32),ys[keep].astype(np.float32),rad[keep].astype(np.float32),r.uniform(.8,1.45,keep.sum()).astype(np.float32),(rad[keep]/ppm*1000*.8).astype(np.float32)); alb*=al[...,None]
    # rain: from the top edge, from tie holes, from sills
    M=np.zeros((h,w),np.float32); n=int(W*7*stain); runs(M,(r.random(n)*w).astype(np.float32),np.zeros(n,np.float32),(np.minimum(r.exponential(1.5,n)+.3,H*.8)*ppm).astype(np.float32),(r.uniform(.004,.028,n)*ppm).astype(np.float32),r.uniform(.08,.55,n).astype(np.float32),seed+31)
    n=int(W*H*.55*stain); runs(M,(r.random(n)*w).astype(np.float32),(r.random(n)*h).astype(np.float32),(r.exponential(.5,n)*ppm+4).astype(np.float32),(r.uniform(.003,.012,n)*ppm).astype(np.float32),r.uniform(.04,.26,n).astype(np.float32),seed+32)
    L_=np.zeros((h,w),np.float32)
    if sills is not None:
        for (x0,x1,z) in sills:
            y=(H-z)*ppm; n=int((x1-x0)*16*stain)+1; px=(x0+(x1-x0)*r.random(n))*ppm; runs(M,px.astype(np.float32),np.full(n,y,np.float32),(np.minimum(r.exponential(1.25,n)+.25,5.)*ppm).astype(np.float32),(r.uniform(.006,.035,n)*ppm).astype(np.float32),r.uniform(.15,.75,n).astype(np.float32),int(r.integers(1e6)))
            n=int((x1-x0)*3)+1; px=(x0+(x1-x0)*r.random(n))*ppm; runs(L_,px.astype(np.float32),np.full(n,y,np.float32),(r.exponential(.7,n)*ppm+6).astype(np.float32),(r.uniform(.004,.014,n)*ppm).astype(np.float32),r.uniform(.15,.5,n).astype(np.float32),int(r.integers(1e6)))
    M*=np.clip(.75+.5*noise(h,w,ppm*.5,ppm*.05,seed+33,3),.15,1.6); M=1-np.exp(-M*wear)
    col=np.array([.30,.31,.31],np.float32); alb*=(1-M[...,None]*(1-col)); L_=1-np.exp(-L_*wear); alb+=(1.22-alb)*(L_[...,None]*.55)
    # the foot of the wall
    yb=np.arange(h)[::-1,None]/ppm; f=np.exp(-yb/.35)*np.clip(.7+.5*noise(h,w,ppm*.25,ppm*.5,seed+41,3),0,1.6); alb*=(1-.20*wear*f)[...,None]*np.array([1.,.985,.955],np.float32)**(f[...,None])
    tint=1+.010*noise(h,w,ppm*1.4,ppm*1.1,seed+51,2)[...,None]*np.array([1.,.1,-1.1],np.float32)
    alb=alb*tn[...,None]*tint*np.array(base,np.float32); rough+=.06*noise(h,w,ppm*.6,ppm*.5,seed+61,3)-.10*M; hei+=.07*noise(h,w,ppm*.012,ppm*.012,seed+71,2)+.10*noise(h,w,ppm*.09,ppm*.07,seed+73,3)+.8*noise(h,w,ppm*.9,ppm*.9,seed+72,2)
    return np.clip(alb,.012,.92),hei,np.clip(rough,.3,.97)
def save(name,alb,hei,rough,scale=12.,water=None):
    """height is stored so that .5 is the face and 1/65535 is scale*2/65535 mm"""
    s=np.where(alb<=.0031308,alb*12.92,1.055*np.clip(alb,0,1)**(1/2.4)-.055); cv2.imwrite(name+'_a.jpg',(np.clip(s,0,1)[...,::-1]*255+.5).astype(np.uint8),[1,94]); cv2.imwrite(name+'_h.png',(np.clip(hei/scale*.5+.5,0,1)*65535).astype(np.uint16),[16,2]); cv2.imwrite(name+'_r.jpg',(rough*255).astype(np.uint8),[1,92])
    if water is not None: cv2.imwrite(name+'_w.png',(np.clip(water,0,1)*255).astype(np.uint8))
def view(alb,hei,ppm,light=(-.6,.55,.55),bump=1.):
    gx=cv2.Sobel(hei,cv2.CV_32F,1,0,ksize=3)/8*ppm/1000*bump; gy=cv2.Sobel(hei,cv2.CV_32F,0,1,ksize=3)/8*ppm/1000*bump; n=np.stack([-gx,gy,np.ones_like(gx)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); l=np.array(light,np.float32); l/=np.linalg.norm(l); d=np.clip(n@l,0,None)/l[2]
    c=alb*(d[...,None]*np.array([1.05,1.,.9])*.85+.2*np.array([.8,.95,1.2])); return (np.clip(c*1.25,0,1)**(1/2.2)*255).astype(np.uint8)
def floor(W,H,ppm,seed=5,base=(.40,.37,.325),puddle=.22,joint=4.6,bigscale=5.5,keep=None,damp=1.):
    """a slab trowelled by hand, walked on, rained on. returns albedo, height mm, roughness, water 0..1 (>.5 is standing water)"""
    r=rs(seed); w,h=int(round(W*ppm)),int(round(H*ppm)); C=scan('concrete_floor_02_diff_2k',ppm,2.6); P=scan('painted_plaster_wall_diff',ppm,2.4); G=scan('grey_plaster_03_diff_2k',ppm,2.)
    def big(img,sd):
        # two shifted copies melted together so that no tile shows
        q=rs(sd); oy,ox=q.integers(0,img.shape[0],2),q.integers(0,img.shape[1],2); Y=np.arange(h); X_=np.arange(w); a=np.take(np.take(img,(Y+oy[0])%img.shape[0],0),(X_+ox[0])%img.shape[1],1); b=np.take(np.take(img[::-1,::-1],(Y+oy[1])%img.shape[0],0),(X_+ox[1])%img.shape[1],1); m=np.clip(.5+1.6*noise(h,w,ppm*1.3,ppm*1.3,sd+5,2),0,1)[...,None]; return a*m+b*(1-m)
    c=big(C,seed+1); alb=c**.62*big(P,seed+2)**1.0; hei=(c[...,1]-1)*.9
    alb*=(1+.10*noise(h,w,ppm*3.2,ppm*2.6,seed+3,3)+.05*noise(h,w,ppm*.6,ppm*.6,seed+4,3))[...,None]
    if joint:
        for ax,L in ((0,H),(1,W)):
            k=joint*.5
            while k<L:
                q=int(k*ppm); lw=max(1,int(round(.006*ppm)))
                if ax==0: alb[q:q+lw]*=.42; hei[q:q+lw]-=5; alb[max(0,q-3*lw):q+4*lw]*=.93
                else: alb[:,q:q+lw]*=.42; hei[:,q:q+lw]-=5; alb[:,max(0,q-3*lw):q+4*lw]*=.93
                k+=joint
    # low places hold water
    lo=noise(h,w,ppm*bigscale,ppm*bigscale*1.25,seed+7,4,.46)+.10*noise(h,w,ppm*.30,ppm*.34,seed+8,3)+.03*(c[...,1]-1)*3
    if keep is not None: lo=lo+keep(h,w,ppm)
    t=np.quantile(lo[::8,::8],1-puddle); d=lo-t; water=1/(1+np.exp(-np.clip(d/.012,-30,30))); wet=np.clip(np.exp(np.minimum(d,0)/(.20*damp)),0,1)*np.clip(.72+.5*noise(h,w,ppm*.7,ppm*.7,seed+9,3),0,1); wet=np.maximum(wet,water)
    rim=np.exp(-(d/.035)**2)*(1-water); alb*=(1-.60*wet)[...,None]; alb*=(1+.10*rim)[...,None]; alb=alb*np.array(base,np.float32)*np.array([1.,.985,.95],np.float32)**wet[...,None]
    rough=np.clip(.80-.42*wet**1.5+.07*noise(h,w,ppm*.5,ppm*.5,seed+10,2)-.22*np.clip(1.05-c[...,1],0,.6),.22,.95); rough=rough*(1-water)+.02*water; hei=hei*(1-water)-.4*water
    return np.clip(alb,.008,.9),hei,rough,water
if __name__=='__main__':
    import time,sys
    t=time.time(); a,h,q=concrete(5.4,3.6,300,3,'panel',sills=[(1.2,3.1,2.4)]); print(a.shape,time.time()-t); cv2.imwrite('p_panel.jpg',view(a,h,300)[...,::-1],[1,90])
    t=time.time(); a,h,q=concrete(5.4,3.6,300,4,'board'); print(a.shape,time.time()-t,h.min(),h.max()); cv2.imwrite('p_board.jpg',view(a,h,300)[...,::-1],[1,90])
def face(W,H,ppm,seed=7,base=(.45,.415,.36),clouds=1.,holes=1.):
    """one calm face of fair concrete seen from close by: no joints, no ties; sand, pores, clouds of form oil, a few hair cracks. words are written on it"""
    r=rs(seed); w,h=int(round(W*ppm)),int(round(H*ppm)); P1=scan('painted_plaster_wall_diff',ppm,2.); 
    def big(img,sd):
        q=rs(sd); oy,ox=q.integers(0,img.shape[0],2),q.integers(0,img.shape[1],2); Y=np.arange(h); X_=np.arange(w); a=np.take(np.take(img,(Y+oy[0])%img.shape[0],0),(X_+ox[0])%img.shape[1],1); b=np.take(np.take(img[::-1,::-1],(Y+oy[1])%img.shape[0],0),(X_+ox[1])%img.shape[1],1); m=np.clip(.5+1.4*noise(h,w,ppm*.5,ppm*.6,sd+5,2),0,1)[...,None]; return a*m+b*(1-m)
    q_=big(P1,seed+1); alb=np.clip(q_,.72,1.22)**1.15; hei=(q_[...,1]-1)*.45
    # sand of the skin: grains a millimetre and less
    s=noise(h,w,ppm*.0016,ppm*.0016,seed+4,2); alb*=(1+.030*s)[...,None]; hei+=.03*s
    al=np.ones((h,w),np.float32); n=int(W*H*420*holes); den=np.clip(.30+.9*noise(max(8,h//16),max(8,w//16),ppm*.28/16,ppm*.34/16,seed+21,3),0,None); den/=den.sum(); pick=r.choice(den.size,n,p=den.ravel()); ys=(pick//den.shape[1]+r.random(n))*h/den.shape[0]; xs=(pick%den.shape[1]+r.random(n))*w/den.shape[1]
    rad=np.minimum(.00055*(1-r.random(n))**(-1/2.2),.0062)*ppm; k=rad>.3; pits(al,hei,xs[k].astype(np.float32),ys[k].astype(np.float32),rad[k].astype(np.float32),r.uniform(.8,1.5,k.sum()).astype(np.float32),(rad[k]/ppm*1000*.8).astype(np.float32)); alb*=al[...,None]
    tn=1+clouds*(.045*noise(h,w,ppm*.55,ppm*.75,seed+11,3)+.030*noise(h,w,ppm*1.2,ppm*.16,seed+12,3)+.018*noise(h,w,ppm*.12,ppm*.10,seed+13,3))
    # hair cracks
    C=np.zeros((h,w),np.float32)
    for i in range(5):
        x,y=r.random()*w,r.random()*h; a=r.uniform(0,2*np.pi); pts=[]
        for q in range(int(r.uniform(.25,.8)*ppm/4)): a+=r.normal(0,.16); x+=4*np.cos(a); y+=4*np.sin(a)*.8; pts.append((x,y))
        cv2.polylines(C,[np.int32(np.array(pts)*8)],False,1.,1,cv2.LINE_AA,3)
    C=cv2.GaussianBlur(C,(0,0),.7); alb*=(1-.34*np.clip(C*1.4,0,1))[...,None]; hei-=.3*C
    rough=np.clip(.74+.06*noise(h,w,ppm*.3,ppm*.3,seed+61,3),.3,.97); return np.clip(alb*tn[...,None]*np.array(base,np.float32),.012,.92),hei,rough
