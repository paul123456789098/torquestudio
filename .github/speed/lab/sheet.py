# sheet.py <out folder> <name prefix> : base (top) against new (bottom) at every depth, plus the difference numbers
import sys,os,glob,numpy as np
from PIL import Image
d,n=sys.argv[1:3]; H=int(sys.argv[3]) if len(sys.argv)>3 else 300
for prof in ('desk','phone'):
    A=sorted(glob.glob(f'{d}/{n}-{prof}-A-{prof}-*.png')); L=[]
    if not A: continue
    for a in A:
        b=a.replace('-A-','-B-')
        if not os.path.exists(b): continue
        x=Image.open(a).convert('RGB');y=Image.open(b).convert('RGB'); dd=np.abs(np.asarray(x).astype(int)-np.asarray(y).astype(int)).max(2) if x.size==y.size else None
        print(prof,os.path.basename(a)[-5],'size',x.size,y.size,'' if dd is None else f'>2: {100*(dd>2).mean():.2f}% >12: {100*(dd>12).mean():.2f}% max {dd.max()}')
        k=H/x.height; w=int(x.width*k); o=Image.new('RGB',(w,2*H+4),(255,0,255)); o.paste(x.resize((w,H),Image.LANCZOS),(0,0)); o.paste(y.resize((w,H),Image.LANCZOS),(0,H+4)); L.append(o)
    W=sum(o.width+6 for o in L); s=Image.new('RGB',(W,L[0].height),(255,255,255)); x0=0
    for o in L: s.paste(o,(x0,0)); x0+=o.width+6
    s.save(f'{d}/{n}-{prof}-sheet.png'); print(s.size)
