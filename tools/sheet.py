# sheet.py dir out.jpg cols width [from to]
import sys,glob,os
from PIL import Image
d,o,c,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); a=int(sys.argv[5]) if len(sys.argv)>5 else 0; b=int(sys.argv[6]) if len(sys.argv)>6 else 999
f=sorted(glob.glob(d+'/*.jpg')+glob.glob(d+'/*.png'))[a:b]; I=[Image.open(x).convert('RGB') for x in f]; h=round(w*I[0].height/I[0].width); n=-(-len(f)//c)
S=Image.new('RGB',(c*(w+6),n*(h+6)),(120,120,120))
for i,x in enumerate(I): S.paste(x.resize((w,h),Image.LANCZOS),((i%c)*(w+6),(i//c)*(h+6)))
S.save(o,quality=86); print(o,len(f),S.size)
