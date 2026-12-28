import numpy as np
rng=np.random.default_rng(11); N=2048; T=1.35  # t range 0..T
def lin(h): h=h.lstrip('#'); c=np.array([int(h[i:i+2],16) for i in(0,2,4)])/255; return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
pal=dict(deep='#0b2a78',blue='#1b4bcb',mid='#2f66e0',sky='#7fa9f3',pale='#bcd2fa',milk='#eaf1fd',ink='#071b4e',grey='#8c97a8',warm='#b9a88f',rust='#7b5a3c',crust='#5f584f')
pal={k:lin(v) for k,v in pal.items()}
bands=[(.010,'milk'),(.062,'pale'),(.012,'milk'),(.020,'sky')]
seq1=['blue','milk','deep','sky','blue','milk','ink','blue','pale','deep','blue','milk','mid','sky','deep','blue','milk','blue','ink','mid','pale','blue','deep','milk']
t=sum(b[0] for b in bands); i=0
while t<.80:
    w=float(np.exp(rng.normal(np.log(.0135),.75))); w=min(max(w,.0035),.060); k=seq1[i%len(seq1)]
    if k in('milk','pale') and w>.022: w=.008+rng.random()*.012
    bands.append((w,k)); t+=w; i+=1
for w,k in [(.02,'milk'),(.012,'deep'),(.03,'pale'),(.008,'milk'),(.03,'grey'),(.012,'milk'),(.035,'warm'),(.02,'rust'),(.04,'warm'),(.4,'crust')]: bands.append((w,k))
x=(np.arange(N*4)+.5)/(N*4)*T; edges=np.cumsum([b[0] for b in bands]); idx=np.minimum(np.searchsorted(edges,x),len(bands)-1); C=np.array([pal[b[1]] for b in bands])[idx]
# inner variation and hairline sub bands
from scipy.ndimage import gaussian_filter1d as g1
n1=g1(rng.normal(size=N*4),3)*2.2; n2=g1(rng.normal(size=N*4),14)*4.5; C=C*np.clip(1+.16*n1+.20*n2,.45,1.6)[:,None]; C=C*(.86)+.14*g1(C,40,axis=0); C=g1(C,2.2,axis=0).reshape(N,4,3).mean(1)
al=np.array([dict(milk=.9,pale=.5,sky=.55,blue=.75,mid=.7,deep=.95,ink=1.,grey=1.,warm=1.,rust=1.,crust=1.)[b[1]] for b in bands])[idx].reshape(N,4).mean(1)
np.concatenate([C,al[:,None]],1).astype(np.float16).tofile('/home/claude/w/bake/agate.bin'); print(len(bands),C.min(),C.max())
