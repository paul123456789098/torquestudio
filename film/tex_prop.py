# prints on the things that lie on the desk: the word mark along the marker, a ring and the name on the chest piece. white on black
from PIL import Image,ImageDraw,ImageFont; import math
A=lambda z:ImageFont.truetype('/home/claude/film/tex/arch.ttf',z)
def var(f,w): return f
def _v(f,w):
    try: f.set_variation_by_axes([w,100] if len(f.get_variation_axes())>1 else [w])
    except Exception as e: print(e)
    return f
S=3; W,H=1500,260; im=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(im); f=var(A(190*S),560); r=70*S; cy=H*S//2; cx=100*S; d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=21*S); bb=d.textbbox((0,0),'x',font=f); d.text((215*S,cy-(bb[1]+bb[3])/2),'vera health',font=f,fill=255); print('length',(215*S+d.textlength('vera health',font=f))/S); im.resize((W,H),Image.LANCZOS).save('/home/claude/film/tex/mk.png')
N=1400; im=Image.new('L',(N*2,N*2),0); d=ImageDraw.Draw(im); c=N; R=N*.90
for q,w in ((R,16),(R*.93,6)): d.ellipse((c-q,c-q,c+q,c+q),outline=255,width=w)
f=var(A(200),560); t='vera health'; rr=R*.70; L=[d.textlength(ch,font=f) for ch in t]; tot=sum(L)*1.03; a=-tot/2/rr
for ch,l in zip(t,L):
    m=a+l*1.03/2/rr; g=Image.new('L',(400,400),0); ImageDraw.Draw(g).text((200-l/2,90),ch,font=f,fill=255); g=g.rotate(-math.degrees(m),resample=Image.BICUBIC,center=(200,200)); x,y=c+rr*math.sin(m),c-rr*math.cos(m); im.paste(255,(int(x-200),int(y-200)),g); a+=l*1.03/rr
im.resize((N,N),Image.LANCZOS).save('/home/claude/film/tex/dia.png')
