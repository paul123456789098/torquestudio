# blind embossing: two tablets pressed into paper, lit from the upper left; saved as black/white with alpha so any paper shows through
import numpy as np, cv2, io, sys
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
W,H=980,1180; SS=1
f=TTFont('assets/fonts/SeasonSerif.woff2'); f.flavor=None; b=io.BytesIO(); f.save(b)
def font(s): b.seek(0); return ImageFont.truetype(io.BytesIO(b.getvalue()),s)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def sdf_ell(cx,cy,a,c):  # distance to an ellipse, good enough near the rim
    px,py=(xx-cx),(yy-cy); k=np.sqrt((px/a)**2+(py/c)**2)+1e-6; g=np.sqrt((px/a**2)**2+(py/c**2)**2)+1e-9; return k*(k-1)/g
def dome(d,h,rim,crown):  # d<0 inside: steep pressed wall, then a shallow crown
    t=np.clip(-d/rim,0,1); wall=t*t*(3-2*t); return h*wall+crown*np.clip(-d,0,None)
T=[('2.5',490,300,215,215,250),('5',490,830,330,212,260)]; Z=np.zeros((H,W),np.float32)
for s,cx,cy,a,c,fs in T:
    d=sdf_ell(cx,cy,a,c); z=dome(d,17.,26.,0.)+16*np.clip(1-((xx-cx)/a)**2-((yy-cy)/c)**2,0,1)**.8
    im=Image.new('L',(W,H),0); dr=ImageDraw.Draw(im); F=font(fs); x0,y0,x1,y1=dr.textbbox((0,0),s,font=F); dr.text((cx-(x0+x1)/2,cy-(y0+y1)/2),s,font=F,fill=255)
    m=np.asarray(im,np.float32)/255; m=cv2.GaussianBlur(m,(0,0),2.2); Z+=z-9.*m*(d<0)
Z=cv2.GaussianBlur(Z,(0,0),1.6)
rng=np.random.default_rng(3); g=rng.normal(size=(H,W)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),1.1)*.55+cv2.GaussianBlur(g,(0,0),4.)*1.4
mask=np.clip(cv2.GaussianBlur((Z>.4).astype(np.float32),(0,0),26)*1.6,0,1); Zg=Z+g*.13*mask
gx=cv2.Sobel(Zg,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(Zg,cv2.CV_32F,0,1,ksize=3)/8
L=np.array([-.50,-.62,.80]); L/=np.linalg.norm(L); n=1/np.sqrt(1+gx*gx+gy*gy); dif=np.clip((-gx*L[0]-gy*L[1]+L[2])*n,0,None)/L[2]
# soft cast shadow: march towards the lamp
sh=np.ones((H,W),np.float32); 
for i in range(1,46):
    t=i*2.2; M=np.float32([[1,0,-L[0]*t/L[2]*1.],[0,1,-L[1]*t/L[2]*1.]]); h=cv2.warpAffine(Z,np.float32([[1,0,-(L[0]/np.hypot(L[0],L[1]))*t],[0,1,-(L[1]/np.hypot(L[0],L[1]))*t]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    rise=t*L[2]/np.hypot(L[0],L[1]); sh=np.minimum(sh,np.clip(.5+(Z+rise-h)/(3.+t*.42),0,1))
sh=cv2.GaussianBlur(sh,(0,0),2.); ao=1-np.clip((cv2.GaussianBlur(Z,(0,0),15)-Z)/42,0,.34)-np.clip((cv2.GaussianBlur(Z,(0,0),4)-Z)/30,0,.22)
s=(.62*dif*(.25+.75*np.clip(sh*2-1+.0,0,1))+.38*n*1.)*ao; s=s/np.median(s[:20])
dark=np.clip(1-s,0,1)**.95*.74; lite=np.clip(s-1,0,1)*1.9
A=np.where(s<1,dark,np.clip(lite,0,.92)); C=np.where((s<1)[...,None],np.array([112,60,52],np.float32),np.array([255,253,251],np.float32))
A[A<.006]=0
out=np.dstack([C,A*255]).round().astype(np.uint8); Image.fromarray(out,'RGBA').save('assets/img/tablets.webp',quality=60,alpha_quality=72,method=6)
bg=np.array([246,233,228],np.float32); prev=bg*(1-A[...,None])+C*A[...,None]; Image.fromarray(prev.clip(0,255).astype(np.uint8)).save('/home/claude/work/tab.png')
