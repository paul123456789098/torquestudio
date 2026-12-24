import sys,glob
from PIL import Image
out,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rows=sys.argv[4:]; fs=[sorted(glob.glob(r+'-*.jpg')) for r in rows]; n=max(len(f) for f in fs); s=Image.new('RGB',(w*n,h*len(rows)))
for r,f in enumerate(fs):
    for i,x in enumerate(f): s.paste(Image.open(x).resize((w,h)),(i*w,r*h))
s.save(out,quality=78); print(out,s.size)
