import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
w=np.asarray(Image.open('side_w.png').convert('L')).astype(np.float32)/255; m=np.asarray(Image.open('side_m.png').convert('L')).astype(np.float32)/255
H,W=w.shape; r=358-np.arange(H)/4.339; rr=np.repeat(r[:,None],W,1); x=np.arange(W)/4.348
h=gaussian_filter(m,(1.1,1.1),mode=('nearest','wrap'))*.75
h+=np.where((rr>339)&(rr<347),.16*(.5+.5*np.cos((rr-339)/2.0*2*np.pi)),0)
h+=.42*np.exp(-((rr-322.5)/.45)**2)+.35*np.exp(-((rr-262)/.5)**2)+.35*np.exp(-((rr-258.5)/.5)**2)
h+=np.where((rr>272)&(rr<276),.18*((x%2.2)<1.1),0)
rng=np.random.default_rng(3); q=gaussian_filter(rng.normal(size=(H,W)),(3,3),mode=('nearest','wrap')); q/=q.std(); f=gaussian_filter(rng.normal(size=(H,W)),(.8,.8),mode=('nearest','wrap')); f/=f.std(); h+=q*.018+f*.010
for a in np.linspace(20,922,14): h+=.5*np.exp(-((x[None]-a)**2+(rr-297-22*((a*7)%3-1))**2)/.5)
h=np.clip((h+.1)/1.6,0,1); Image.fromarray((h*65535).astype(np.uint16)).save('side_h.png'); print('mm range 1.6')
