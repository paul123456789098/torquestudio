import sys
from PIL import Image
out=sys.argv[1]; cols=int(sys.argv[2]); W=int(sys.argv[3]); fs=sys.argv[4:]
ims=[]
for f in fs:
    im=Image.open(f).convert('RGB'); ims.append(im.resize((W,int(im.height*W/im.width)),Image.LANCZOS))
rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
H=sum(max(i.height for i in r)+6 for r in rows)
sh=Image.new('RGB',(cols*(W+6),H),(255,0,0)); y=0
for r in rows:
    x=0
    for i in r: sh.paste(i,(x,y)); x+=W+6
    y+=max(i.height for i in r)+6
sh.save(out,quality=88); print(sh.size)
