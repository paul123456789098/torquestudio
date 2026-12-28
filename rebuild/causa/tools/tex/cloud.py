import cv2,numpy as np
im=cv2.imread('/home/claude/torquestudio/lp/site/causa/assets/img/plate.jpg').astype(np.float32)/255; H,W=im.shape[:2]
sky=im[:900].copy(); m=np.zeros((900,W),np.uint8)
for x0,x1,y0 in ((170,520,600),(615,770,700),(925,1005,780),(1060,1345,755),(1500,1730,815),(1785,1960,840),(2060,2190,850)): m[y0:,x0:x1]=255
sky=cv2.inpaint((sky*255).astype(np.uint8),m,9,cv2.INPAINT_TELEA).astype(np.float32)/255
# grain off, then split into a smooth sky and its clouds
sky=cv2.bilateralFilter(sky,0,.06,3.2); L=sky@np.array([.2,.45,.35],np.float32) # blue channel carries least contrast, weigh the red
L=sky[...,2] # red shows cirrus best against blue
bg=cv2.erode(L,np.ones((61,61))); bg=cv2.GaussianBlur(bg,(0,0),60); d=np.clip(L-bg,0,1)
hr=np.clip(1.02-bg,.08,1); k=d/hr; k=np.clip((k-.06)/.70,0,1); k=k**1.25
mm=cv2.GaussianBlur(cv2.dilate(m,np.ones((75,75))).astype(np.float32)/255,(0,0),16); k=k*(1-np.clip(mm*1.4,0,1))
y=np.linspace(0,1,900)[:,None]; k=k*np.clip((900-np.arange(900)[:,None])/170,0,1)
# light side of the puffs: small scale relief toward the sun on the left
g=cv2.GaussianBlur(k,(0,0),5); gx=g-np.roll(g,7,1); lit=np.clip(.62+gx*3.2,0,1)
print(k.mean(),k.max()); out=np.stack([np.zeros_like(k),lit,k],-1)
# tile softly in x
w2=2048; o=cv2.resize(out,(w2+256,768),interpolation=cv2.INTER_AREA); a=np.linspace(0,1,256)[None,:,None]; t=o[:,:w2].copy(); t[:,:256]=o[:,:256]*a+o[:,w2:]*(1-a)
cv2.imwrite('cloud.png',(t*255).astype(np.uint8)); cv2.imwrite('cloud_p.jpg',(t[...,2]*255).astype(np.uint8))
