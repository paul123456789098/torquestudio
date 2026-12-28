# tiling surface detail: R,G = slope, B = roughness offset, all seamless. And two painted environments, prefiltered by roughness.
import numpy as np, os
from PIL import Image
OUT='/home/claude/work/site/assets/'; rng=np.random.default_rng(3)
def noise(n,lo,hi,seed,ax=1.0,m=None):
    """band-limited seamless noise, lo..hi cycles per tile"""
    m=m or n; r=np.random.default_rng(seed); f=np.fft.fft2(r.normal(size=(m,n))); y=np.fft.fftfreq(m)[:,None]*m; x=np.fft.fftfreq(n)[None]*n; d=np.sqrt((x*ax)**2+y**2); w=np.exp(-((np.log(np.maximum(d,1e-3))-np.log(np.sqrt(lo*hi)))/(np.log(hi/lo)/2))**2); a=np.real(np.fft.ifft2(f*w)); return a/a.std()
def slope(h,k): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; return gx,gy
def save(name,gx,gy,b,q=90):
    a=np.stack([gx,gy,b],-1); Image.fromarray((np.clip(a*.5+.5,0,1)*255+.5).astype(np.uint8)).save(OUT+name+'.webp',quality=q,method=6); print(name,os.path.getsize(OUT+name+'.webp')//1024,'KB', a.std((0,1)))
N=512
# powder coat, 40 mm tile: pebbled skin, a few dust nibs, wiped smudges in the roughness
h=noise(N,46,120,1)*.9+noise(N,18,40,2)*.5; h=np.tanh(h*.8); nib=np.zeros((N,N))
for _ in range(16):
    x,y=rng.integers(0,N,2); s=rng.uniform(1.2,2.6); yy,xx=np.mgrid[-10:11,-10:11]; g=np.exp(-(xx**2+yy**2)/2/s**2)*rng.uniform(1.5,3.5); nib[np.ix_((np.arange(-10,11)+y)%N,(np.arange(-10,11)+x)%N)]+=g
gx,gy=slope(h+nib,.42); sm=noise(N,2,7,4)*.5+noise(N,9,30,5,.35)*.22; save('dpaint',gx,gy,np.clip(sm*.45,-1,1))
# brushed / bead-blasted metal, 40 mm tile
h=noise(N,60,220,11,.06)*.8+noise(N,90,230,12)*.5; gx,gy=slope(h,.20); save('dmetal',gx,gy,np.clip(noise(N,2,9,13)*.3+noise(N,40,160,14,.05)*.35,-1,1))
# woven linen, 12 mm tile: warp and weft threads with slubs
T=48; y,x=np.mgrid[0:N,0:N]/N; u=x*T+noise(N,2,8,21)*.10; v=y*T+noise(N,2,8,22)*.10; over=((np.floor(u)+np.floor(v))%2)
a=np.abs(np.sin(np.pi*u))**.7; b=np.abs(np.sin(np.pi*v))**.7; tw=1+.35*np.tile(np.random.default_rng(7).normal(size=(1,T)),(1,1))[0][np.floor(u).astype(int)%T]*.5; h=np.where(over>0,a*(.55+.45*b)*tw,b*(.55+.45*a)); h=h+noise(N,60,200,23)*.06; gx,gy=slope(h,.9); save('dlinen',gx,gy,np.clip((h-h.mean())*.9,-1,1),86)
# plaster, 220 mm tile: trowel passes
h=noise(N,3,14,31,.6)*1.2+noise(N,24,90,32)*.18; gx,gy=slope(h,.55); save('dplaster',gx,gy,np.clip(noise(N,2,10,33,.6)*.32+noise(N,18,70,34)*.08,-1,1),86)
# oak, 260 x 65 mm tile: grain along x, B = tone
M=256; y,x=np.mgrid[0:M,0:N]; w=noise(N,1,3,41,1,M)*5+noise(N,3,8,42,2.2,M)*1.2; rings=np.sin((y/M*2*np.pi*9)+w*.55); pores=np.clip(noise(N,30,120,43,.035,M)-1.15,0,3); t=rings*.35+noise(N,14,90,44,.03,M)*.33-pores*.55; h=-pores*.6+rings*.05; gx,gy=slope(h,.5); save('doak',gx,gy,np.clip(t*.8,-1,1),88)
# wool rug / knit, 26 mm tile
h=noise(N,14,40,51)*.8+noise(N,50,170,52)*.7; gx,gy=slope(h,.55); save('dwool',gx,gy,np.clip(h*.35,-1,1),84)
# ---- environments, world direction: y up, z to the viewer. u=atan2(x,z)/2pi+.5, v from the zenith
W,H=512,256
def dirs(w,h):
    v,u=np.mgrid[0:h,0:w]; ph=((u+.5)/w-.5)*2*np.pi; th=(v+.5)/h*np.pi; return np.stack([np.sin(ph)*np.sin(th),np.cos(th),np.cos(ph)*np.sin(th)],-1).astype(np.float32)
def plane_hit(d,o,axis,at):
    t=(at-o[axis])/np.where(np.abs(d[...,axis])<1e-6,1e-6,d[...,axis]); return np.where(t>0,1,0),o+d*np.where(t>0,t,0)[...,None]
def soft(x,a,b,s): return np.clip((x-a)/s+.5,0,1)*np.clip((b-x)/s+.5,0,1)
def night():
    d=dirs(W,H); o=np.array([0,4.5,6.0],np.float32); up=d[...,1]; base=np.array([.10,.14,.24]); E=base*(.16+.16*np.clip(up+.35,0,1))[...,None]*np.ones((H,W,1))
    hit,p=plane_hit(d,o,2,30.0); win=np.zeros((H,W))                                  # window wall behind the viewer
    for c in range(3):
        for r in range(3): win+=soft(p[...,0],-19.5+c*5.2-2.35,-19.5+c*5.2+2.35,.12)*soft(p[...,1],12.6+r*6.5-3,12.6+r*6.5+3,.12)
    E+=(win*hit)[...,None]*np.array([.52,.72,1.25])*3.2
    b=soft(np.arctan2(d[...,0],d[...,2]),-1.05,-.15,.35)*soft(up,.30,.72,.25); E+=b[...,None]*np.array([.40,.55,.95])*.75   # broad fill
    r=soft(np.arctan2(d[...,0],-d[...,2]),.35,.95,.18)*soft(up,-.05,.62,.2); E+=r[...,None]*np.array([.45,.62,1.0])*1.5     # rim from the right back
    f=np.clip(-up*2,0,1)[...,None]; hit,p=plane_hit(d,o,1,0.0); pool=np.exp(-((p[...,0]-3)**2+(p[...,2]-8)**2)/110)*hit; E=E*(1-.45*f)+pool[...,None]*np.array([.30,.42,.75])*.55
    return E.astype(np.float32)
def day():
    d=dirs(W,H); o=np.array([0,0,9.0],np.float32); up=d[...,1]; E=np.array([.80,.79,.76])*(.30+.34*np.clip(up*.8+.5,0,1))[...,None]*np.ones((H,W,1))
    hit,p=plane_hit(d,o,2,30.0); win=np.zeros((H,W))
    for c in range(4):
        for r in range(2): win+=soft(p[...,0],-22+c*8-3.4,-22+c*8+3.4,.2)*soft(p[...,1],8+r*11-4.9,8+r*11+4.9,.2)
    E+=(win*hit)[...,None]*np.array([1.0,1.02,1.08])*5.0; b=soft(np.arctan2(d[...,0],d[...,2]),.5,1.5,.5)*soft(up,-.1,.7,.4); E+=b[...,None]*np.array([1,.97,.92])*.7
    k=soft(np.arctan2(d[...,0],d[...,2]),-.28,.20,.10)*soft(up,-1,.35,.2); E*=(1-.62*k[...,None])                              # the viewer's own dark shape in front
    E*=(1-.25*np.clip(-up*1.6,0,1))[...,None]; return E.astype(np.float32)
import cv2
def prefilter(E,rough,w,h,n=900):
    """GGX lobe around R=N=V, brute force on a small source"""
    src=cv2.resize(E,(256,128),interpolation=cv2.INTER_AREA); D=dirs(256,128).reshape(-1,3); sa=np.sin((np.arange(128)+.5)/128*np.pi)[:,None]*np.ones((1,256)); sa=sa.reshape(-1).astype(np.float32); S=src.reshape(-1,3); out=np.zeros((h*w,3),np.float32); T=dirs(w,h).reshape(-1,3); a=max(rough,.03)**2; a2=a*a
    for i in range(0,len(T),512):
        c=T[i:i+512]@D.T; nh2=(1+np.clip(c,-1,1))/2; g=np.where(c>0,a2/(nh2*(a2-1)+1)**2,0)*np.clip(c,0,1)*sa; out[i:i+512]=(g@S)/g.sum(1,keepdims=True)
    return out.reshape(h,w,3)
def envatlas(E,name,mx):
    A=np.zeros((256+128*3,512,3),np.float32); A[:256]=cv2.GaussianBlur(E,(0,0),.7)
    for k,(r,x,y) in enumerate([(.22,0,256),(.36,256,256),(.50,0,384),(.68,256,384),(.92,0,512)]): A[y:y+128,x:x+256]=prefilter(E,r,256,128)
    im=(np.sqrt(np.clip(A/mx,0,1))*255+.5).astype(np.uint8); Image.fromarray(im).save(OUT+name+'.webp',quality=93,method=6); print(name,os.path.getsize(OUT+name+'.webp')//1024,'KB max',A.max())
envatlas(night(),'envn',5.0); envatlas(day(),'envd',7.0)
