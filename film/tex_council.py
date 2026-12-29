# stamps for the backs of the council books, one png per book, 100 px per cm. solid letters, large enough to be read from the other side of the room
import re,html,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
s=open('/home/claude/vera/v1/src/index.html').read(); i=s.index('id="council"'); t=s[i:s.index('</section>',i)]; N=[html.unescape(x) for x in re.findall(r'<b>([^<]+)</b>',t)]; N=[n for n in N if not n.isdigit()]; print(len(N),N)
rng=np.random.default_rng(12); K=100; B=[]
T=[3.1,2.7,3.4,2.5,2.9,3.6,2.6,3.0,2.4,3.3,2.8,3.5,2.6,3.2,2.7,3.1,2.5,3.4]
for k,n in enumerate(N):
    W=round(float(rng.uniform(17.9,19.7)),2); D=round(float(rng.uniform(14,16)),2); t_=T[k%len(T)]; w,h=int(W*K),int(t_*K*1.12); im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); z=int(min(t_*.54,1.62)*K); f=ImageFont.truetype('tex/season.ttf',z); l=d.textlength(n,font=f)
    while l>w-4.6*K: z-=2; f=ImageFont.truetype('tex/season.ttf',z); l=d.textlength(n,font=f)
    st=k%4; cy=h/2; x=1.7*K; bb=d.textbbox((0,0),'Hxo',font=f); d.text((x,cy-(bb[1]+bb[3])/2),n,font=f,fill=255)
    q=lambda x,ww:d.line([(x,0),(x,h)],fill=255,width=ww); r=int(.27*K); d.ellipse([w-1.75*K-r,cy-r,w-1.75*K+r,cy+r],outline=255,width=9)
    if st in(0,2): [q(a,b) for a,b in ((88,10),(w-88,10))]
    cv2.imwrite('tex/council3/c%02d.png'%k,cv2.GaussianBlur(np.asarray(im),(0,0),.8)); B.append(dict(W=W,D=D,T=t_,rot=round(float(rng.normal()*1.3),2),dx=round(float(rng.normal()*.5),2),dy=round(float(rng.uniform(-.5,.35)),2),bulge=round(float(rng.choice([.18,.45,.6,.7])),2),n=n))
json.dump(B,open('geo/council3.json','w')); print(sum(b['T'] for b in B))
