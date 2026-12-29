# marble powder left on the slab after grinding: how thick it lies, in the units of the scene. The page uses the same field to take it off
import numpy as np
from scipy import ndimage as nd
S=11.
def field(n=2048,seed=5):
    """soft drifts, traces of a brush, small lumps. n x n over -11..11, first index y"""
    r=np.random.default_rng(seed); fy=np.fft.fftfreq(n)[:,None]*n/(2*S); fx=np.fft.fftfreq(n)[None,:]*n/(2*S)
    def N(l,w=.55,st=1.,an=0.):
        c,s=np.cos(an),np.sin(an); a,b=fx*c+fy*s,-fx*s+fy*c; f=np.hypot(a*st,b)*l; g=np.exp(-.5*((np.log2(np.maximum(f,1e-6)))/w)**2); x=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*g).real; return (x/x.std()).astype(np.float32)
    h=.128+.066*N(7.,.7)+.044*N(2.7,.55,2.4,.5)+.012*N(.95,.6,1.8,.35)+.0085*N(.42,.30,7.,.42)+.0034*N(.36,.5); l=N(.13,.35); h+=.012*np.clip(l-2.2,0,2)+.020*np.clip(N(.24,.35)-2.5,0,2)
    return h.astype(np.float32)
if __name__=='__main__':
    import cv2; h=field(); print(h.min(),h.max(),(h<0).mean()); np.save('/tmp/dust.npy',h); g=np.clip(h/.42,0,1); gy,gx=np.gradient(h,2*S/2048); sh=np.clip(.225+.72*(-.74*-gx+.67*-gy*1),0,1.2)*(h>0); cv2.imwrite('/tmp/v.jpg',np.hstack([cv2.resize((g*255).astype(np.uint8),(900,900),interpolation=cv2.INTER_AREA),cv2.resize((np.clip(sh/.6,0,1)*255).astype(np.uint8),(900,900),interpolation=cv2.INTER_AREA)]),[1,90])
