import sys
from PIL import Image
n,c,w=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); o=[Image.open(f'/tmp/s{i}.jpg') for i in range(n)]; W0,H0=o[0].size; k=w/c/W0; W=Image.new('RGB',(w,int(H0*k)*((n+c-1)//c)))
for i,im in enumerate(o): W.paste(im.resize((w//c,int(H0*k)),Image.LANCZOS),((i%c)*(w//c),(i//c)*int(H0*k)))
W.save('/tmp/v.jpg',quality=90)
