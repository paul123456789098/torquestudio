import sys,glob,os,numpy as np
from PIL import Image
for prof in sys.argv[1:]:
    O='/tmp/fit-'+prof; L=[]
    for a in sorted(glob.glob(O+'/*-still.png')):
        b=a.replace('-still','-video')
        if not os.path.exists(b): print(prof,'missing',b); continue
        x=np.asarray(Image.open(a)).astype(int); y=np.asarray(Image.open(b)).astype(int); A=x[...,3]>128; B=y[...,3]>128
        iou=(A&B).sum()/max(1,(A|B).sum()); m=A&B; d=np.abs(x[...,:3]-y[...,:3])[m].mean() if m.any() else -1
        def box(m): 
            r=np.where(m.any(1))[0]; c=np.where(m.any(0))[0]; return (c[0],r[0],c[-1],r[-1]) if len(r) else None
        print(prof,os.path.basename(a)[:-10],'overlap %.3f colour diff %.1f'%(iou,d),'still',box(A),'video',box(B)); L.append((a,b))
    s=Image.new('RGB',(160*len(L),320),(60,30,16))
    for i,(a,b) in enumerate(L):
        for j,f in enumerate((a,b)): t=Image.open(f).resize((160,160)); s.paste(t,(i*160,j*160),t)
    s.save('/tmp/fit-'+prof+'.png')
