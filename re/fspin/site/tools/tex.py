import numpy as np,os,subprocess,json
from PIL import Image
T='/home/claude/work/tex/'; O='/home/claude/work/site/assets/'; S='/home/claude/work/'
def g(a,n,size=None,q=88,ll=False):
    im=Image.fromarray(a) if isinstance(a,np.ndarray) else a
    if size: im=im.resize(size,Image.LANCZOS)
    im.save(O+n+'.webp',lossless=ll,quality=q,method=6); print(n,im.size,os.path.getsize(O+n+'.webp')//1024,'KB')
c=np.asarray(Image.open(T+'asphalt_c.png')).astype(np.float32); orh=np.asarray(Image.open(T+'asphalt_orh.png')).astype(np.float32); m=c.mean((0,1)); print('asphalt mean rgb',m, 'rough corr',np.corrcoef(orh[:,:,1].ravel()[::97],orh[:,:,2].ravel()[::97])[0,1],'rough',orh[:,:,1].mean(),orh[:,:,1].std(),'h',orh[:,:,2].mean(),orh[:,:,2].std(),'ao',orh[:,:,0].mean())
g(c.mean(2).astype(np.uint8),'asph_c',(1536,1536),80); g(orh[:,:,2].astype(np.uint8),'asph_h',(1536,1536),84)
for n in('rub_h','rub_d'): g(Image.open(T+n+'.png'),n,None,82)
g(Image.open(T+'met_s.png'),'met_s',(768,768),82); g(Image.open(T+'met_c.png'),'met_c',None,82); g(Image.open(T+'noise.png'),'noise',None,88)
h=np.asarray(Image.open(T+'side_h.png')).astype(np.float32)/65535; g((h*255+.5).astype(np.uint8),'side_h',None,86); g(Image.fromarray(np.asarray(Image.open(T+'side.png'))[:,:,2]),'side_p',None,70)
g(Image.open(T+'word.png'),'word',(3072,200),0,True)
