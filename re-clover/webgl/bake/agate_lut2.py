# colour of the agate as a function of distance from the clover (columns) and of a slow drift around the stone (rows)
import numpy as np
from scipy.ndimage import gaussian_filter1d as g1
rng=np.random.default_rng(23); N=2048; T=1.35; R=8; O=4; x=(np.arange(N*O)+.5)/(N*O)*T; dx=T/(N*O)
def lin(h): h=h.lstrip('#'); c=np.array([int(h[i:i+2],16) for i in(0,2,4)])/255; return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
G=[(0,'#050f33'),(.14,'#07206a'),(.30,'#0d38ad'),(.45,'#1f55d6'),(.60,'#5d8ff0'),(.75,'#a9c6f8'),(.88,'#dfe9fb'),(1,'#f6f9ff')]
gx=np.array([g[0] for g in G]); gc=np.array([lin(g[1]) for g in G])
pal=lambda t:np.stack([np.interp(t,gx,gc[:,k]) for k in range(3)],-1)
# events: position, level it jumps to, how far the jump survives, sharpness of the front
ev=[]; t=.070
def add(w,l,tau,sh=.0009): 
    global t; ev.append((t,l,tau,sh)); t+=w
add(.010,.97,.020); add(.012,.80,.030,.004)
def packet(n,a,b,w,tau):  # fine lines
    for i in range(n): add(w*np.exp(rng.normal(0,.35)),a if i%2 else b,tau*np.exp(rng.normal(0,.3)),.0008)
packet(6,.62,.80,.0062,.006)
add(.006,.98,.005); add(.030,.42,.05,.002); packet(5,.36,.50,.0058,.007); add(.005,.90,.004); add(.050,.17,.09,.003)
packet(4,.22,.33,.0055,.006); add(.0045,.72,.004); add(.008,.30,.03); add(.007,1.0,.006); add(.010,.62,.012,.003)
add(.004,.95,.004); add(.040,.34,.06,.002); packet(7,.40,.56,.0052,.006); add(.009,1.0,.010); add(.012,.70,.02,.004)
add(.062,.10,.14,.003); packet(5,.16,.27,.0060,.007); add(.005,.80,.004); add(.022,.40,.04); add(.0045,.94,.004); add(.006,.52,.02); add(.007,.99,.006)
add(.036,.24,.06,.002); packet(6,.34,.50,.0056,.006); add(.010,.97,.010); add(.045,.14,.09,.003); add(.005,.76,.005)
while t<.80: add(.012+rng.random()*.03,rng.choice([.15,.35,.5,.9]),.02)
ev=np.array(ev)
def smooth_rows(s): z=rng.normal(size=R*4); z=g1(z,4,mode='wrap'); z/=z.std(); return z[::4]*s
base=.40+.10*np.sin(x*17.); base=np.where(x<.066,.90-.10*np.clip((x-.012)/.05,0,1),base)
rows=np.zeros((R,N*O))
lv=np.array([smooth_rows(1) for _ in ev]); ps=np.array([smooth_rows(1) for _ in ev])
e1=g1(rng.normal(size=N*O),.0011/dx); e1/=e1.std(); e2=g1(rng.normal(size=N*O),.0030/dx); e2/=e2.std(); env_=g1(rng.normal(size=N*O),.030/dx); env_=np.clip(.55+.55*env_/env_.std(),.12,1.5)
for r in range(R):
    y=base.copy(); 
    for i,(p,l,tau,sh) in enumerate(ev):
        line=l>.86; l2=l+lv[i,r]*(.17 if line else .085)-(.10 if line else 0.); l2=np.clip(l2,.03,1.); p2=p+ps[i,r]*.0011; k=np.clip((x-p2)/sh*.5+.5,0,1); k=k*k*(3-2*k)
        nxt=base if i==len(ev)-1 else np.full_like(x,.5*(l2+ev[i+1][1])*.55+.45*base)
        y=y*(1-k)+k*(nxt+(l2-nxt)*np.exp(-np.maximum(x-p2,0)/tau))
    y=y+env_*(.040*e1+.045*e2)*(.35+.65*np.clip(1.15-y,0,1)); rows[r]=np.clip(y,0,1)
crust=np.stack([np.interp(x,[.80,.83,.86,.90,1.35],[lin(h)[k] for h in('#dfe6f2','#8c97a8','#b9a88f','#7b5a3c','#5f584f')]) for k in range(3)],-1); kc=np.clip((x-.80)/.02,0,1)[:,None]
C=np.stack([pal(rows[r])*(1-kc)+crust*kc for r in range(R)]); C=g1(C,1.4,axis=1).reshape(R,N,O,3).mean(2)
Y=rows.reshape(R,N,O).mean(2); al=np.clip(.62+.36*np.abs(Y-.55)/.45,.5,1.)
np.concatenate([C,al[...,None]],-1).astype(np.float16).tofile('/home/claude/w/bake/agate.bin'); print(len(ev),t,C.min(),C.max())
import cv2
s=lambda c:np.where(c<.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
img=(np.clip(s(C),0,1)*255).astype(np.uint8)[...,::-1]; cv2.imwrite('/home/claude/w/shots/lut.png',cv2.resize(img[:,:1000],(2000,480),interpolation=cv2.INTER_LINEAR))
