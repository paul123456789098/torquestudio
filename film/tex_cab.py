# solid print for the ACEP cover and the four long backs of the safety results; 100 px per cm
import numpy as np,cv2,json
from PIL import Image,ImageDraw,ImageFont
a=cv2.imread('tex/acep_raw.png',0); K=100; W,H=1340,1860; C=np.zeros((H,W),np.uint8); em=a[24:432,0:404]; tx=a[:, 460:2500]
e=cv2.resize(em,(600,int(600*em.shape[0]/em.shape[1])),interpolation=cv2.INTER_AREA); y=360; C[y:y+e.shape[0],(W-600)//2:(W-600)//2+600]=e; t=cv2.resize(tx,(1040,int(1040*tx.shape[0]/tx.shape[1])),interpolation=cv2.INTER_AREA); t=cv2.dilate(t,np.ones((2,2),np.uint8)); y=1160; C[y:y+t.shape[0],(W-1040)//2:(W-1040)//2+1040]=np.maximum(C[y:y+t.shape[0],(W-1040)//2:(W-1040)//2+1040],t)
cv2.rectangle(C,(72,72),(W-72,H-72),255,9,cv2.LINE_AA)
cv2.imwrite('tex/acep3.png',cv2.GaussianBlur(C,(0,0),.7)); cv2.imwrite('look/t.jpg',cv2.resize(C,(402,558)))
# a back is as long as its score, counted from nought
R=[('OpenAI GPT-6.1 Sol',.684),('Gemini 3.8 Flash',.757),('Claude Opus 5.5',.785),('Vera Health',.797)]; LEN=33.1; T=2.92; out=[]
for k,(n,v) in enumerate(R):
    w=round(LEN*v/.797,3); im=Image.new('L',(int(w*K),int(T*K*1.12)),0); d=ImageDraw.Draw(im); f=ImageFont.truetype('tex/season.ttf',172); g=ImageFont.truetype('tex/season.ttf',172); h=im.size[1]; bb=d.textbbox((0,0),'Hxo',font=f); y=h/2-(bb[1]+bb[3])/2; d.text((170,y),n,font=f,fill=255); s='%.3f'%v; l=d.textlength(s,font=g); d.text((im.size[0]-170-l,y),s,font=g,fill=255)
    for x in (84,): d.line([(x,0),(x,h)],fill=255,width=10); d.line([(im.size[0]-x,0),(im.size[0]-x,h)],fill=255,width=10)
    cv2.imwrite('tex/nh3_%d.png'%k,cv2.GaussianBlur(np.asarray(im),(0,0),.8)); out.append(dict(n=n,v=v,W=w))
json.dump(out,open('geo/noharm3.json','w')); print(out)
