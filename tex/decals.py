# silkscreen, screws and seams of the studio camera. Three plain channels: ink, height, bare metal
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import numpy as np, cv2, math, sys
from PIL import Image, ImageDraw, ImageFont
S=2048; Q=4; FD=ROOT+'/fonts/'
class Panel:                                       # millimetres, origin at the lower left corner, y up
    def __init__(s,w,h,k): s.w,s.h,s.k=w,h,k; W,H=round(w*k*Q),round(h*k*Q); s.ink=Image.new('L',(W,H),0); s.hi=Image.new('F',(W,H),0.); s.me=Image.new('L',(W,H),0); s.di=ImageDraw.Draw(s.ink); s.dm=ImageDraw.Draw(s.me); s.H=np.zeros((H,W),np.float32); s.W_,s.H_=W,H
    def p(s,x,y): return x*s.k*Q,(s.h-y)*s.k*Q
    def text(s,x,y,t,cap,w=600,a='mm',v=255,sp=0.):
        f=ImageFont.truetype(f'{FD}jost{w}.ttf',round(cap/.70*s.k*Q)); X,Y=s.p(x,y)
        if sp:
            L=[f.getlength(c) for c in t]; g=sp*s.k*Q; T=sum(L)+g*(len(t)-1); X0=X-(T/2 if a[0]=='m' else T if a[0]=='r' else 0)
            for c,l in zip(t,L): s.di.text((X0,Y),c,font=f,fill=v,anchor='l'+a[1]); X0+=l+g
        else: s.di.text((X,Y),t,font=f,fill=v,anchor=a)
    def line(s,pts,w,v=255): s.di.line([s.p(*q) for q in pts],fill=v,width=max(1,round(w*s.k*Q)),joint='curve')
    def box(s,x0,y0,x1,y1,r,w,v=255): a=s.p(x0,y1); b=s.p(x1,y0); s.di.rounded_rectangle([a,b],radius=r*s.k*Q,outline=v,width=max(1,round(w*s.k*Q)))
    def grid(s): y,x=np.mgrid[0:s.H_,0:s.W_].astype(np.float32); return (x+.5)/(s.k*Q),s.h-(y+.5)/(s.k*Q)
    def groove(s,x0,y0,x1,y1,r,w,d):               # a seam between two plates
        X,Y=s.grid(); cx,cy=(x0+x1)/2,(y0+y1)/2; qx=np.abs(X-cx)-(x1-x0)/2+r; qy=np.abs(Y-cy)-(y1-y0)/2+r; D=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r; s.H-=d*np.exp(-(D/w)**2)
    def screw(s,x,y,r,kind='hex',a=0.):
        R=int(r*2.2*s.k*Q); X0,Y0=s.p(x,y); x0,y0=int(X0)-R,int(Y0)-R; yy,xx=np.mgrid[y0:y0+2*R,x0:x0+2*R].astype(np.float32); dx=(xx+.5-X0)/(s.k*Q); dy=-(yy+.5-Y0)/(s.k*Q); d=np.hypot(dx,dy); ca,sa=math.cos(a),math.sin(a); u=ca*dx+sa*dy; v=-sa*dx+ca*dy
        h=.42*np.clip((r-d)/(.22*r),0,1)**.6; h-=.30*np.exp(-((d-r*1.10)/(.10*r))**2)
        if kind=='hex': e=np.maximum(np.abs(u),np.abs(u)*.5+np.abs(v)*.866)-.46*r
        else: e=np.minimum(np.maximum(np.abs(u)-.60*r,np.abs(v)-.13*r),np.maximum(np.abs(v)-.60*r,np.abs(u)-.13*r))
        h-=.85*np.clip(-e/(.07*r),0,1); sl=(slice(max(0,y0),y0+2*R),slice(max(0,x0),x0+2*R)); s.H[sl]+=h[:s.H[sl].shape[0],:s.H[sl].shape[1]]; a0=s.p(x-r,y+r); b0=s.p(x+r,y-r); s.dm.ellipse([a0,b0],fill=255)
    def hole(s,x,y,r,d=.6): X,Y=s.grid(); q=np.hypot(X-x,Y-y); s.H-=d*np.clip((r-q)/(.25*r),0,1); s.H+=.10*np.exp(-((q-r*1.18)/(.12*r))**2)
    def out(s):
        W,H=round(s.w*s.k),round(s.h*s.k); f=lambda a: cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA); return f(np.asarray(s.ink)),f(s.H),f(np.asarray(s.me))
I=np.zeros((S,S),np.uint8); H=np.zeros((S,S),np.float32); M=np.zeros((S,S),np.uint8); T={}
def put(n,p,x,y):
    i,h,m=p.out(); a,b=i.shape; I[y:y+a,x:x+b]=i; H[y:y+a,x:x+b]=h; M[y:y+a,x:x+b]=m; T[n]=(x/S,y/S,b/S,a/S)
# --- monitor bezel: 196 x 132, middle of the picture at (98,72)
p=Panel(196,132,7.0); cx,cy=98,72
for i,t in enumerate(('MENU','PEAK','ZEBRA','WFM','LUT','EXP')): p.text(cx-70+19.5*i,cy-53.4,t,2.2,600)
p.text(cx-79,cy+48.6,'LuckyStreak',4.0,700,'lm'); p.text(cx+76,cy+53.8,'TALLY',2.2,600,'rm')
for k in range(-6,7):
    a=math.radians(90-k*22); r0,r1=10.9,(12.6 if k%6 else 13.4); p.line([(cx+66+r0*math.cos(a),cy-60+r0*math.sin(a)),(cx+66+r1*math.cos(a),cy-60+r1*math.sin(a))],.34)
p.groove(cx-82.6,cy-51.6,cx+82.6,cy+39.8,2.0,.22,.22); p.groove(2.6,2.6,193.4,129.4,6.2,.26,.30); put('bezel',p,0,0)
# --- back of the battery: 100 x 146, middle of the block
p=Panel(100,146,6.6); bx,bz=50,73+6      # rig z=0 stands 6 mm above the middle
for i,t in enumerate(('25','50','75','100')): p.text(bx-30+8*i,bz-46.6,t,1.9,600)
p.text(bx+34,bz-51.6,'14.4 V   98 Wh',2.7,600,'rm'); p.box(bx-36.5,bz-58.5,bx+36.5,bz-42.4,2.0,.28,150); p.groove(11,11,89,135,4,.30,.36); p.line([(bx-36,bz+53),(bx+36,bz+53)],.26,90); p.text(bx-36,bz+57.6,'PUSH',2.3,600,'lm'); p.line([(bx-24,bz+57.6),(bx-15,bz+57.6),(bx-17.4,bz+59.2)],.4); p.line([(bx-15,bz+57.6),(bx-17.4,bz+56.)],.4)
for sx in (-1,1): p.screw(bx+sx*31.,bz-63.4,2.3,'ph',.4*sx)
put('battery',p,1376,0)
# --- top of the body: 150 x 290, x to the right, y forward
p=Panel(150,290,3.8); 
for x in (15,135):
    for y in (16,274,150): p.screw(x,y,3.0,'hex',.3*x+y)
p.groove(8.6,8.6,141.4,281.4,4,.34,.42); p.text(22,205,'ND   1 CLEAR   2 1/4   3 1/16   4 1/64',2.9,600,'lm'); p.box(18.5,199.6,102,210.6,1.6,.35,170); p.text(128,205,'LENS',3.2,600,'rm'); p.line([(122.6,211),(122.6,221),(120.2,217.6)],.5); p.line([(122.6,221),(125.,217.6)],.5); put('top',p,0,930)
# --- right hand side: 290 along y (back to the left), 168 high
p=Panel(290,168,4.0); p.groove(8.6,8.6,281.4,159.4,4,.34,.42)
for x,y in ((15.5,15),(274.5,15),(15.5,153),(274.5,153)): p.screw(x,y,3.0,'hex',x*.7+y)
for x,y in ((36,26),(36,134),(254,26),(254,134)): p.screw(x,y,2.4,'ph',x*.31+y)        # they hold the raised plate
p.text(222,84,'AIR',4.2,700); p.text(30,150,'SDI 1     SDI 2     GENLOCK     TC IN',3.0,600,'lm'); put('side',p,582,990)
h=np.clip(H/2.0+.5,0,1); im=np.dstack([M,(h*255+.5).astype(np.uint8),I])[::-1]              # bgr: metal, height, ink; bottom row first
D=ROOT+'/web/data/tex/decals.png'; cv2.imwrite(D,im,[cv2.IMWRITE_PNG_COMPRESSION,9]); import os; print(os.path.getsize(D)//1024,'KB')
for k,(x,y,w,q) in T.items(): print(k,'vec4(%.5f,%.5f,%.5f,%.5f)'%(x,1-y-q,w,q))      # x, y of the lower left corner, size
cv2.imwrite(TMP+'/decals.jpg',cv2.resize(im[::-1],None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA))
