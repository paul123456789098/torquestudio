from pack import *
import glob
fs=['e12f75d4f436.webp','496106a9d90c.webp','35e0d7f58132.webp','695d39f4cea0.webp','af57da90c4eb.webp']
crop=[(.0,.0,1,1),(.0,.0,1,1),(.21,.0,.79,1),(.24,.0,.76,1),(.0,.0,1,1)]
for i,f in enumerate(fs):
    im=Image.open(glob.glob('/home/claude/w/old/**/'+f,recursive=True)[0]).convert('RGB'); w,h=im.size; c=crop[i]; im=im.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)))
    a=np.asarray(im).astype(np.float32)/255; l=(a**2.2)@np.array([.30,.56,.14],np.float32); lo,hi=np.percentile(l,1.5),np.percentile(l,98.5); g=np.clip((l-lo)/(hi-lo),0,1)**(1/2.2); g=g*.93+.035; g=g+(g-.5)*.10*(1-np.abs(2*g-1)); rgb=np.clip(np.stack([g*.985,g*.997,g*1.02],-1),0,1); im=Image.fromarray((rgb*255).astype(np.uint8)); s=720/im.width if im.width<720 else 1
    if s!=1: im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    img(f't{i}.avif',np.asarray(im),66); print(im.size)
