# stamps for the backs of the council books, one png per book, 100 px per cm
import re,html,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
s=open('/home/claude/vera/v1/src/index.html').read(); i=s.index('id="council"'); t=s[i:s.index('</section>',i)]; N=[html.unescape(x) for x in re.findall(r'<b>([^<]+)</b>',t)]; N=[n for n in N if not n.isdigit()]; print(len(N),N)
rng=np.random.default_rng(12); K=100; B=[]
T=[3.1,2.7,3.4,2.5,2.9,3.6,2.6,3.0,2.4,3.3,2.8,3.5,2.6,3.2,2.7,3.1,2.5,3.4]
for k,n in enumerate(N):
    W=round(float(rng.uniform(19.6,22.2)),2); D=round(float(rng.uniform(14,16)),2); t_=T[k%len(T)]; w,h=int(W*K),int(t_*K*1.12); im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); z=int(min(t_*.44,1.32)*K); f=ImageFont.truetype('tex/season.ttf',z); l=d.textlength(n,font=f); st=k%4; cy=h/2; x=(w-l)/2 if st in(0,2) else 1.9*K; bb=d.textbbox((0,0),n,font=f); d.text((x,cy-(bb[1]+bb[3])/2),n,font=f,fill=255)
    q=lambda x,ww:d.line([(x,0),(x,h)],fill=255,width=ww)
    if st==0: [q(a,b) for a,b in ((95,9),(114,4),(w-95,9),(w-114,4))]
    elif st==1: q(w-150,5); r=int(.30*K); d.ellipse([w-2.6*K-r,cy-r,w-2.6*K+r,cy+r],outline=255,width=8)
    elif st==2: [q(a,14) for a in (90,w-90)]
    else: q(120,5); q(w-120,5); r=int(.26*K); d.ellipse([w-2.3*K-r,cy-r,w-2.3*K+r,cy+r],outline=255,width=8)
    cv2.imwrite('tex/council/c%02d.png'%k,cv2.GaussianBlur(np.asarray(im),(0,0),.8)); B.append(dict(W=W,D=D,T=t_,rot=round(float(rng.normal()*1.5),2),dx=round(float(rng.normal()*.55),2),dy=round(float(rng.uniform(-.5,.35)),2),bulge=round(float(rng.choice([.18,.45,.6,.7])),2),n=n))
json.dump(B,open('geo/council.json','w')); print(sum(b['T'] for b in B))
