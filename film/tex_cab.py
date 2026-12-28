# foil for the ACEP cover and the four backs of the safety results; 100 px per cm
import numpy as np,cv2,json
from PIL import Image,ImageDraw,ImageFont
a=cv2.imread('tex/acep_raw.png',0); K=100; W,H=1340,1860; C=np.zeros((H,W),np.uint8); em=a[24:432,0:404]; tx=a[:, 460:2500]
e=cv2.resize(em,(560,int(560*em.shape[0]/em.shape[1])),interpolation=cv2.INTER_AREA); y=430; C[y:y+e.shape[0],(W-560)//2:(W-560)//2+560]=e; t=cv2.resize(tx,(980,int(980*tx.shape[0]/tx.shape[1])),interpolation=cv2.INTER_AREA); y=1150; C[y:y+t.shape[0],(W-980)//2:(W-980)//2+980]=np.maximum(C[y:y+t.shape[0],(W-980)//2:(W-980)//2+980],t)
for m,w in ((70,9),(92,3)): cv2.rectangle(C,(m,m),(W-m,H-m),255,w,cv2.LINE_AA)
cv2.imwrite('tex/acep_cover.png',cv2.GaussianBlur(C,(0,0),.7)); cv2.imwrite('look/t.jpg',cv2.resize(C,(402,558)))
R=[('OpenAI GPT-6.1 Sol',.684),('Gemini 3.8 Flash',.757),('Claude Opus 5.5',.785),('Vera Health',.797)]; LEN=24.; T=2.92; out=[]
for k,(n,v) in enumerate(R):
    w=round(LEN*v/.797,3); im=Image.new('L',(int(w*K),int(T*K*1.12)),0); d=ImageDraw.Draw(im); f=ImageFont.truetype('tex/season.ttf',118); g=ImageFont.truetype('tex/arch.ttf',108); h=im.size[1]; bb=d.textbbox((0,0),n,font=f); d.text((150,h/2-(bb[1]+bb[3])/2),n,font=f,fill=255); s='%.3f'%v; bb=d.textbbox((0,0),s,font=g); l=d.textlength(s,font=g); d.text((im.size[0]-150-l,h/2-(bb[1]+bb[3])/2),s,font=g,fill=255)
    for x,q in ((74,8),(94,3)): d.line([(x,0),(x,h)],fill=255,width=q); d.line([(im.size[0]-x,0),(im.size[0]-x,h)],fill=255,width=q)
    cv2.imwrite('tex/nh_%d.png'%k,cv2.GaussianBlur(np.asarray(im),(0,0),.8)); out.append(dict(n=n,v=v,W=w))
json.dump(out,open('geo/noharm.json','w')); print(out)
