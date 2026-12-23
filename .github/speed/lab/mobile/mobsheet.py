# contact sheet of a page's phone screens: python3 mobsheet.py <dir> <page name> [from] [to]
import sys,glob,os
from PIL import Image,ImageDraw
d,n=sys.argv[1:3];a=int(sys.argv[3]) if len(sys.argv)>3 else 0;b=int(sys.argv[4]) if len(sys.argv)>4 else 99
f=[x for x in sorted(glob.glob(f'{d}/{n}-[0-9][0-9].png')) if a<=int(x[-6:-4])<b]
w=300;ims=[Image.open(x).convert('RGB') for x in f];h=round(ims[0].height*w/ims[0].width);c=min(6,len(ims));r=(len(ims)+c-1)//c
o=Image.new('RGB',(c*(w+8),r*(h+8)),(255,0,255))
for i,im in enumerate(ims):
    o.paste(im.resize((w,h),Image.LANCZOS),((i%c)*(w+8),(i//c)*(h+8)));ImageDraw.Draw(o).text(((i%c)*(w+8)+4,(i//c)*(h+8)+4),f[i][-6:-4],fill=(255,255,0))
o.save(f'{d}/sheet-{n}-{a}.png');print(o.size,len(ims))
