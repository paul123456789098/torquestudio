# the pictures of the one file: AVIF where webp was lossy, the exact ones stay as they are
import os,sys,shutil,numpy as np
from PIL import Image
A='/home/claude/work/site/a/'; O='/home/claude/work/one/i/'
KEEP={'s_cell','s_d','f_d','j_d','l_d','q_d','s_b','l_avg','logo'}
Q=dict(s_c=64,s_o=64,s_m=58,s_mast=58,s_dawn=58,s_sky=56,f_flat=64,a0=64,still=50,l_pic=64)
tot=0
PART=int(sys.argv[1]) if len(sys.argv)>1 else -1
for i_,f in enumerate(sorted(os.listdir(A),key=lambda f:-os.path.getsize(A+f))):
    if PART>=0 and i_%2!=PART: continue
    n,e=os.path.splitext(f)
    if e not in('.webp','.png') or n=='a0m': continue
    s0=os.path.getsize(A+f)
    if n in KEEP: shutil.copy(A+f,O+f); tot+=s0; continue
    im=Image.open(A+f); al=im.mode=='RGBA' and np.asarray(im)[...,3].min()<255
    im=im if al else im.convert('RGB'); q=Q.get(n,64)
    if n.startswith('p_'): im=im.resize((960,round(960*im.height/im.width/2)*2),Image.LANCZOS); q=44
    im.save(O+n+'.avif',quality=q,speed=8,subsampling='4:2:0'); s=os.path.getsize(O+n+'.avif'); b=np.asarray(Image.open(O+n+'.avif').convert(im.mode)).astype('f'); a=np.asarray(im).astype('f'); p=10*np.log10(65025/max(((a-b)**2).mean(),1e-6)); tot+=s
    print(f'{n:8s} {im.size[0]}x{im.size[1]} {im.mode} {s0:8d} -> {s:8d}  {p:.1f} dB max {np.abs(a-b).max():.0f}',flush=True)
print('all',tot)
