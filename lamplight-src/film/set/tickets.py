# the two scratch tickets: print, foil, and a map of the foil for the shader
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,random,numpy as np
F='/home/claude/work/blend/tex/fonts/'; W,H=1500,1980; K=lambda w,s: ImageFont.truetype(F+f'kanit-{w}.ttf',s)
FR=(110,250,1390,1530)                                   # the field under the foil
mk=Image.open('/home/claude/work/site/raw/mark.webp').convert('RGBA')
def mark(h,c): m=mk.resize((round(mk.width*h/mk.height),h),Image.LANCZOS); o=Image.new('RGBA',m.size,c+(0,)); o.putalpha(m.getchannel('A')); return o
def base(i,name):
    im=Image.new('RGB',(W,H),(243,229,205)); d=ImageDraw.Draw(im); red=(122,10,26)
    # fine printed frame
    for k in range(5): d.rounded_rectangle((46+k*9,46+k*9,W-46-k*9,H-46-k*9),30-k*3,outline=(red if k%2==0 else (206,150,60)),width=3)
    m=mark(120,red); d.text((W/2+58,154),'LAMPLIGHT',font=K(700,92),fill=red,anchor='mm'); w=d.textlength('LAMPLIGHT',font=K(700,92)); im.paste(m,(int(W/2+58-w/2-m.width-22),94),m)
    a=Image.open(f'/home/claude/up/tk{i+1}.jpg').convert('RGB').resize((1280,1280),Image.LANCZOS); im.paste(a,FR[:2])
    d.rectangle((FR[0]-4,FR[1]-4,FR[2]+3,FR[3]+3),outline=red,width=5); d.text((W/2,1710),name,font=K(700,156),fill=red,anchor='mm')
    return im
def foil():
    """height and ink of the foil field: R guilloche, G red print"""
    w=h=1280; y,x=np.mgrid[0:h,0:w].astype(np.float32); g=np.zeros((h,w),np.float32)
    for k,(a,b,c) in enumerate(((.021,.35,15),(.017,-.35,15))): g=np.maximum(g,1-np.clip(abs(((y+np.sin(x*a+y*b*.01)*22+k*7)/c)%1-.5)*c/1.15,0,1))
    gu=Image.fromarray((g*255).astype(np.uint8)); ink=Image.new('L',(w,h)); d=ImageDraw.Draw(ink); m=mk.getchannel('A')
    s=m.resize((round(m.width*150/m.height),150),Image.LANCZOS)
    for r in range(8):
        for c in range(9):
            X=c*168-(r%2)*84-20; Y=r*172-10
            if 330<Y+75<950 and 60<X+50<1230: continue
            ink.paste(s.point(lambda v:v*.45),(int(X),int(Y)),s)
    d.rounded_rectangle((90,370,1190,910),64,outline=255,width=14); d.text((640,560),'SCRATCH',font=K(800,232),fill=255,anchor='mm'); d.text((640,776),'TO REVEAL',font=K(800,170),fill=255,anchor='mm')
    gg=np.asarray(gu).copy(); gg[384:896,104:1176]=(gg[384:896,104:1176]*.12).astype(np.uint8); return Image.merge('RGB',(Image.fromarray(gg),ink,Image.new('L',(w,h),255)))
if __name__=='__main__':
    f=foil(); f.save('/home/claude/film/foil.png')
    for i,n in enumerate(('Made for Players','Fair for Operators')):
        b=base(i,n); b.save(f'/home/claude/film/ticket{i}.jpg',quality=95,subsampling=0); q=Image.new('RGB',(W,H)); q.paste(f,FR[:2]); fm=Image.new('L',(W,H)); fm.paste(255,FR); q.putalpha(fm); q.save('/home/claude/film/foilmap.png')
    print('ok')
