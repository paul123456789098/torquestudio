# what is etched into the bell jar: four standards over the heart, 60 px per cm of its girth; v runs from z=17.2 to 21.6
import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont
R=14.5; K=60; W=int(2*math.pi*R*K); H=int(4.4*K); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f=ImageFont.truetype('/home/claude/film/tex/arch.ttf',int(1.22*K))
for zc,L in ((20.55,('HIPAA','GDPR')),(18.6,('SOC 2','NIST AI RMF'))):
    g=1.5*K; w=[d.textlength(t,font=f) for t in L]; x=W/2-(sum(w)+g*(len(L)-1))/2; y=H-(zc-17.2)*K
    for t,l in zip(L,w): bb=d.textbbox((0,0),t,font=f); d.text((x,y-(bb[1]+bb[3])/2),t,font=f,fill=255); x+=l+g
cv2.imwrite('/home/claude/film/tex/etch.png',cv2.GaussianBlur(np.asarray(im),(0,0),.8)); print(W,H)
