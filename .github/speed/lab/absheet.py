import sys,os,numpy as np
from PIL import Image
O='/home/claude/w/orch/ab'; n=sys.argv[1]; H=int(sys.argv[2]) if len(sys.argv)>2 else 250; rows=[]
for prof in ('desk','phone'):
    L=[]
    for k in range(5):
        a,b=(f'{O}/{n}-{prof}-{t}-{k}.png' for t in 'AB')
        if not(os.path.exists(a) and os.path.exists(b)): print(prof,k,'missing'); continue
        x=Image.open(a).convert('RGB');y=Image.open(b).convert('RGB')
        if x.size==y.size: d=np.abs(np.asarray(x).astype(int)-np.asarray(y).astype(int)).max(2); print(prof,k,f'>2 {100*(d>2).mean():.2f}% >12 {100*(d>12).mean():.2f}% max {d.max()}')
        w=int(x.width*H/x.height); o=Image.new('RGB',(w,2*H+4),(255,0,255)); o.paste(x.resize((w,H),Image.LANCZOS),(0,0)); o.paste(y.resize((w,H),Image.LANCZOS),(0,H+4)); L.append(o)
    if L:
        s=Image.new('RGB',(sum(o.width+6 for o in L),2*H+4),(255,255,255)); q=0
        for o in L: s.paste(o,(q,0)); q+=o.width+6
        rows.append(s)
W=sum(r.width+14 for r in rows); s=Image.new('RGB',(W,2*H+4),(120,120,120)); q=0
for r in rows: s.paste(r,(q,0)); q+=r.width+14
s.save(f'{O}/{n}-sheet.png'); print(s.size)
