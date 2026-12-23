import sys,glob,os
from PIL import Image,ImageDraw
d,out,h=sys.argv[1],sys.argv[2],int(sys.argv[3]); names=sys.argv[4:]
ims=[]
for n in names:
    for k in ('bars','full'):
        f=f'{d}/{n}-{k}.png'
        if os.path.exists(f): ims.append((n+' '+k,Image.open(f).convert('RGB')))
S=h/745; W=[(t,i.resize((round(i.width*S),round(i.height*S)))) for t,i in ims]
per=12; rows=(len(W)+per-1)//per; cw=max(i.width for _,i in W)+8
im=Image.new('RGB',(cw*min(per,len(W)),rows*(h+8)),(255,0,255)); dr=ImageDraw.Draw(im)
for k,(t,i) in enumerate(W):
    x,y=(k%per)*cw,(k//per)*(h+8); im.paste(i,(x,y)); dr.text((x+3,y+2),t,fill=(255,255,0))
im.save(out); print(im.size)
