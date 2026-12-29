import sys,os,time,numpy as np
from PIL import Image
from rife_ncnn_vulkan_python import Rife
from seq import S
kind=sys.argv[1]; model='/tmp/rife/models/'+('rife-v4.6'); W,H=1924,1076; PW,PH=1984,1088
def pad(a): return Image.fromarray(np.pad(a,((0,PH-H),(0,PW-W),(0,0)),mode='edge'))
def src(i):
    if kind=='col':
        if i=='S': a=np.asarray(Image.open('/home/claude/work/media/still.webp').convert('RGBA').resize((W,H),Image.LANCZOS)).astype('f4'); al=a[...,3:]/255; bg=np.asarray(Image.open('src/f121.png').convert('RGB').resize((48,27)).resize((W,H),Image.BICUBIC)).astype('f4'); return pad((a[...,:3]*al+np.maximum(bg,250)*(1-al)).clip(0,255).astype('uint8'))
        return pad(np.asarray(Image.open(f'src/f{i+1:03d}.png').convert('RGB')))
    if i=='S': m=Image.open('/home/claude/work/media/still.webp').convert('RGBA').split()[3].resize((W,H),Image.LANCZOS)
    else: m=Image.open(f'/home/claude/work/hero_m/f{i:03d}.png').convert('L').resize((W,H),Image.BICUBIC)
    return pad(np.repeat(np.asarray(m)[...,None],3,2))
r=Rife(gpuid=-1,model=model,num_threads=1,width=PW,height=PH); c={}
def get(i):
    if i not in c:
        if len(c)>3: c.pop(next(iter(c)))
        c[i]=src(i)
    return c[i]
t0=time.time(); LOT=14 if len(sys.argv)>2 else 10**9; done=0
for k,(a,b,s) in enumerate(S):
    p=f'{kind}/{k:03d}.png'
    if os.path.exists(p): continue
    if s!=0: done+=1
    if done>LOT: break
    o=get(a) if s==0 else r.process(get(a),get(b),s); o=o.crop((0,0,W,H)); (o if kind=='col' else o.convert('L')).save(p,compress_level=1)
    if k%20==0: print(kind,k,round(time.time()-t0),flush=True)
print(kind,'done',round(time.time()-t0))
