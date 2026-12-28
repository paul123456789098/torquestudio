# gold print on the live cloth: mask over x -0.66..0.66 m, y 0.62..-2.75 m (north at the top)
import numpy as np, cv2, math, sys
from PIL import Image, ImageDraw, ImageFont
PX=float(sys.argv[1]) if len(sys.argv)>1 else 2.0   # px per mm
X0,X1,Y0,Y1=-660,660,620,-2750
W,H=int((X1-X0)*PX),int((Y0-Y1)*PX); F='../fonts/'
def strip(txt,font,h,track=0.0,stretch=1.0):
    """text as a straight strip: returns mask with cap height h px, and its width"""
    f=ImageFont.truetype(F+font,400); cap=f.getbbox('H'); ch=cap[3]-cap[1]; x=0; parts=[]
    for i,c in enumerate(txt):
        w=f.getlength(c); parts.append((x,c)); k=f.getlength(txt[i:i+2])-f.getlength(txt[i+1:i+2])-w if i+1<len(txt) else 0; x+=w+k+track*400
    im=Image.new('L',(int(x)+80,ch+200),0); d=ImageDraw.Draw(im)
    for q,c in parts: d.text((40+q,100-cap[1]),c,font=f,fill=255)
    a=np.asarray(im,np.float32)/255; s=h/ch; a=cv2.resize(a,(max(1,int(a.shape[1]*s*stretch)),int(a.shape[0]*s)),interpolation=cv2.INTER_AREA); return a,100*s,40*s*stretch
M=np.zeros((H,W),np.float32)
def arc(txt,font,R,hgt,span,cx=0,cy=0,track=0.0):
    """text on an arc south of (cx,cy): letters stand with their tops towards the centre, baseline radius R (mm), width given by the span in degrees"""
    a,pad,px=strip(txt,font,hgt*PX,track); L=a.shape[1]-2*px; arcw=math.radians(span)*(R-hgt*.5)*PX; k=L/arcw
    y,x=np.mgrid[0:H,0:W].astype(np.float32); X=x/PX+X0-cx; Y=Y0-y/PX-cy; r=np.hypot(X,Y); t=np.arctan2(X,-Y)
    u=(t*(R-hgt*.5)*PX)*k+a.shape[1]/2; v=(r-(R-hgt))*PX+pad
    m=cv2.remap(a,u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR,borderValue=0); return m
def arcline(R,w,span,cx=0,cy=0):
    y,x=np.mgrid[0:H,0:W].astype(np.float32); X=x/PX+X0-cx; Y=Y0-y/PX-cy; r=np.hypot(X,Y); t=np.arctan2(X,-Y); hs=math.radians(span)/2
    d=np.abs(r-R)-w/2; e=(np.abs(t)-hs)*R; q=np.maximum(d,e); return np.clip(.5-q*PX,0,1)
if __name__=='__main__':
    M=np.maximum(M,arc('LIVE TO PLAY LIVE','jost700.ttf',598,122,104,track=.012))
    M=np.maximum(M,arcline(452,3,116)); M=np.maximum(M,arcline(622,3,101))
    cv2.imwrite('print_live.png',(M*255).astype(np.uint8)); print(M.shape)
    cv2.imwrite('/home/claude/w/print.jpg',cv2.resize((M[:int(1500*PX)]*255).astype(np.uint8),(1320,1500)))
