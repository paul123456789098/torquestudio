# hazelnut, cocoa bean, kraft board: painted straight in their own unwraps (u round, v pole to pole)
import numpy as np, cv2, math, sys
sys.argv=['x']; exec(open('mktex.py').read().split("# cotton paper")[0])
def mix(a,b,t): return a[None,None,:]*(1-t[...,None])+b[None,None,:]*t[...,None]
c=lambda *v: np.array(v,np.float32)
def fbx(w,h,fu,fv,octs,seed,p=.55):
    r=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); amp=1
    for o in range(octs):
        a,b=max(1,int(fu*2**o)),max(1,int(fv*2**o)); g=r.random((b+6,a)).astype(np.float32); g=np.concatenate([g[:,-3:],g,g[:,:3]],1); big=cv2.resize(g,(int(round((a+6)*w/a)),int(round((b+6)*h/b))),interpolation=cv2.INTER_CUBIC); q=int(round(3*w/a)); q2=int(round(3*h/b)); out+=amp*big[q2:q2+h,q:q+w]; amp*=p
    return nrm(out)
def nm(h,sx,sy):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*sx; dy=np.gradient(h,axis=0)*2*sy; n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255+.5).astype(np.uint8)
def lin2s(a): a=np.clip(a,0,1); return (np.where(a<.0031308,a*12.92,1.055*a**(1/2.4)-.055)*255+.5).astype(np.uint8)
# hazelnut: v=1 tip (row 0), v=0 blunt end
W,H=1024,512; v=np.linspace(1,0,H)[:,None]*np.ones((1,W)); 
streak=fbx(W,H,46,2,4,2,.6); fine=fbx(W,H,150,5,3,3,.6); blot=fbx(W,H,5,3,5,4); crack=np.clip((fbx(W,H,60,3,3,8)-.72)*6,0,1)
base=mix(c(.215,.083,.026),c(.50,.255,.105),np.clip(.15+.85*streak*.75+.3*(blot-.5),0,1)); base*=(.72+.5*fine)[...,None]; base=base*(1-.55*crack[...,None])+c(.10,.035,.012)*(.55*crack[...,None])
edge=.215+.035*(fbx(W,H,26,1,3,9)-.5)*2; cap=1/(1+np.exp((v-edge)*85)); capc=mix(c(.50,.335,.185),c(.68,.50,.31),fbx(W,H,26,14,4,11)); base=base*(1-cap[...,None])+capc*cap[...,None]; rim=np.exp(-((v-edge)/.012)**2)*.5; base*=(1-rim)[...,None]
tip=np.clip((v-.93)/.07,0,1); base=base*(1-tip[...,None]*.7)+c(.62,.44,.26)*tip[...,None]*.7
h=.55*streak+.35*fine-.5*crack+cap*.35*fbx(W,H,60,36,3,12); cv2.imwrite(T+'nut_c.png',cv2.cvtColor(lin2s(base),cv2.COLOR_RGB2BGR)); save('nut_n.png',nm(h.astype(np.float32),5.5,3)); save('nut_r.png',(np.clip(.42+.25*(1-streak)+.28*cap,0,1)*255).astype(np.uint8))
# cocoa bean
s=fbx(W,H,16,3,5,22,.6); f2=fbx(W,H,90,14,3,23); flake=np.clip((fbx(W,H,10,5,5,24)-.56)*7,0,1); vein=np.clip((np.abs(fbx(W,H,22,2,3,25)-.5)<.035).astype(np.float32),0,1); vein=cv2.GaussianBlur(vein,(0,0),1.3)
base=mix(c(.115,.042,.022),c(.31,.135,.065),np.clip(s*1.1-.05,0,1)); base*=(.75+.5*f2)[...,None]; base=base*(1-.45*flake[...,None])+c(.42,.24,.14)*(.45*flake[...,None]); base*=(1-.35*vein)[...,None]
h=.6*s+.25*f2+.35*flake-.35*vein; cv2.imwrite(T+'bean_c.png',cv2.cvtColor(lin2s(base),cv2.COLOR_RGB2BGR)); save('bean_n.png',nm(h.astype(np.float32),6,3.5)); save('bean_r.png',(np.clip(.52+.2*f2-.12*flake,0,1)*255).astype(np.uint8))
# kraft liner: long fibres, specks, faint flute lines (tileable)
n=1024; fib=sum(lines(n,900,60,260,1.0,60+s,.5,(.15,.8)) for s in range(2)); dk=np.clip(lines(n,170,20,120,1.0,70,.9,(.5,1)),0,1); tone=fbm(n,3,7,71,.6); fl=.5+.5*np.sin(np.arange(n)*2*math.pi*42/n)[None,:]*np.ones((n,1))
base=mix(c(.33,.195,.098),c(.47,.300,.165),np.clip(.2+.6*tone+.25*(fib/1.6),0,1)); base=base*(1-.35*dk[...,None])+c(.16,.085,.04)*(.35*dk[...,None]); base*=(.965+.035*fl)[...,None]
h=.35*np.minimum(fib,1.6)/1.6+.3*fbm(n,64,4,73)+.55*fl*.35; cv2.imwrite(T+'kraft_c.png',cv2.cvtColor(lin2s(base),cv2.COLOR_RGB2BGR)); save('kraft_n.png',normal(h.astype(np.float32),2.0))
