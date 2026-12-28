from fontTools.ttLib import TTFont
import os,math
N='/home/claude/work/build/node_modules/@fontsource/'
for a,b in ((N+'poppins/files/poppins-latin-800-normal.woff2','P800.ttf'),(N+'poppins/files/poppins-latin-700-normal.woff2','P700.ttf'),(N+'poppins/files/poppins-latin-600-normal.woff2','P600.ttf'),(N+'dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2','Dela.ttf')):
    f=TTFont(a); f.flavor=None; f.save('/home/claude/work/bl/tex/'+b)
from PIL import Image,ImageDraw,ImageFont
PX=100; W,H=44,9; im=Image.new('L',(W*PX,H*PX),0); d=ImageDraw.Draw(im)
def X(x): return (x+W/2)*PX
def Y(z,z0=4.6): return (H-(z-z0))*PX
F=ImageFont.truetype('/home/claude/work/bl/tex/P800.ttf',212); f2=ImageFont.truetype('/home/claude/work/bl/tex/P700.ttf',68)
for n,phi in (('30',-32),('60',0),('90',32)):
    x0=-3.62-14*math.tan(math.radians(phi)); bb=d.textbbox((0,0),n,font=F); w=bb[2]-bb[0]; bx=X(x0); base=Y(10.42); d.text((bx-bb[0],base-bb[3]),n,font=F,fill=255); b2=d.textbbox((0,0),'days',font=f2); b3=d.textbbox((0,0),'da',font=f2); d.text((bx+w+.12*PX,base-b3[3]),'days',font=f2,fill=255)
d.rectangle([0,Y(8.62),W*PX,Y(4.6)],fill=255)
for k in range(-22,23,3): d.rectangle([X(k-.09),Y(8.62),X(k+.09),Y(4.6)],fill=0)
d.rectangle([0,Y(6.95),W*PX,Y(6.80)],fill=0)
# a palm stands in the window: its leaves are in the light too
import random; R=random.Random(5)
def blade(cx,cy,l,w,a,dr):
    L_=[];R_=[]; x,y=cx,cy; n=14
    for k in range(n+1):
        t=k/n; b=w*PX*.5*math.sin(math.pi*min(1,.10+t*.90))**.7; an=a+dr*t*t; L_.append((x-math.sin(an)*b,y+math.cos(an)*b)); R_.append((x+math.sin(an)*b,y-math.cos(an)*b)); x+=math.cos(an)*l/n*PX; y+=math.sin(an)*l/n*PX
    d.polygon(L_+R_[::-1],fill=0)
for x0,z0,ln,a0,bend in ((-16.4,3.3,6.4,-2.05,-.75),(-15.9,3.2,5.8,-1.02,.70),(-6.6,3.2,6.0,-2.10,-.70),(-6.0,3.4,6.3,-1.12,.78),(3.6,3.3,6.2,-1.98,-.80),(4.3,3.2,5.6,-.98,.66),(14.0,3.3,6.0,-2.08,-.72),(14.6,3.2,6.2,-1.08,.75)):
    n=26; x,z,a=X(x0),Y(z0),a0; st=ln/n; P=[(x,z)]
    for k in range(n):
        t=k/n; a+=bend*2.0*t/n; x+=math.cos(a)*st*PX; z+=math.sin(a)*st*PX; P.append((x,z))
        if t<.22: continue
        ll=1.75*math.sin(math.pi*(.18+.80*t))**.8*R.uniform(.86,1.1)
        for sd in (1,-1):
            if R.random()<.10: continue
            blade(x,z,ll,R.uniform(.10,.15),a+sd*(1.02-.50*t+R.uniform(-.10,.10)),sd*R.uniform(-.55,.10))
    d.line(P,fill=0,width=9,joint='curve')
from PIL import ImageFilter
im=im.filter(ImageFilter.GaussianBlur(1.2))
im.save('/home/claude/work/bl/tex/gobo.png'); im.resize((1760,360)).save('/home/claude/work/shots/v.jpg')

# the blind of the upright film: numbers over the word, a shorter day
im=Image.new('L',(W*PX,H*PX),0); d=ImageDraw.Draw(im); F=ImageFont.truetype('/home/claude/work/bl/tex/P800.ttf',208); f2=ImageFont.truetype('/home/claude/work/bl/tex/P700.ttf',96)
for n,phi in (('30',-20),('60',0),('90',20)):
    bb=d.textbbox((0,0),n,font=F); w=bb[2]-bb[0]; bx=X(-14*math.tan(math.radians(phi)))-w/2; base=Y(12.06); d.text((bx-bb[0],base-bb[3]),n,font=F,fill=255); b3=d.textbbox((0,0),'da',font=f2); d.text((bx+4,Y(11.12)-b3[3]),'days',font=f2,fill=255)
d.rectangle([0,Y(8.62),W*PX,Y(4.6)],fill=255)
for k in range(-22,23,3): d.rectangle([X(k-.09+.8),Y(8.62),X(k+.09+.8),Y(4.6)],fill=0)
d.rectangle([0,Y(6.95),W*PX,Y(6.80)],fill=0); R=random.Random(5)
for x0,z0,ln,a0,bend in ((-13.2,3.3,6.2,-2.05,-.75),(-12.6,3.2,5.6,-1.02,.70),(-5.4,3.2,5.8,-2.10,-.70),(-4.8,3.3,6.1,-1.12,.78),(2.6,3.3,6.0,-1.98,-.80),(3.3,3.2,5.4,-.98,.66),(10.4,3.3,5.8,-2.08,-.72),(11.0,3.2,6.0,-1.08,.75)):
    n=26; x,z,a=X(x0),Y(z0),a0; st=ln/n; Pt=[(x,z)]
    for k in range(n):
        t=k/n; a+=bend*2.0*t/n; x+=math.cos(a)*st*PX; z+=math.sin(a)*st*PX; Pt.append((x,z))
        if t<.22: continue
        ll=1.75*math.sin(math.pi*(.18+.80*t))**.8*R.uniform(.86,1.1)
        for sd in (1,-1):
            if R.random()<.10: continue
            blade(x,z,ll,R.uniform(.10,.15),a+sd*(1.02-.50*t+R.uniform(-.10,.10)),sd*R.uniform(-.55,.10))
    d.line(Pt,fill=0,width=9,joint='curve')
im.filter(ImageFilter.GaussianBlur(1.2)).save('/home/claude/work/bl/tex/gobo_p.png'); im.resize((1760,360)).save('/home/claude/work/shots/v.jpg')
