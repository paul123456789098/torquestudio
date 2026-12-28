import cv2, numpy as np, sys
b=cv2.imread('src/hero_fr/f120.jpg').astype('f4')/255; a=cv2.imread('src/hero_fr/f000.jpg').astype('f4')/255; H,W=b.shape[:2]
SS=4; OX,OY=690,300
def cv(pts, closed=False, n=14):
    """smooth curve through the points (Catmull-Rom), in source pixels"""
    P=np.array(pts,float)/2+[OX,OY]; N=len(P); o=[]
    for i in range(N if closed else N-1):
        p=[P[(i+k)%N] if closed else P[min(max(i+k,0),N-1)] for k in (-1,0,1,2)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*p[1])+(-p[0]+p[2])*t+(2*p[0]-5*p[1]+4*p[2]-p[3])*t*t+(-p[0]+3*p[1]-3*p[2]+p[3])*t**3))
    if not closed: o.append(P[-1])
    return np.array(o)
def mir(P): return P*[-1,1]+[2*(OX+543.5/2),0]
def layer(): return np.zeros(((520-240)*SS,(1260-660)*SS),'f4')
def T(P): return np.round((P-[660,240])*SS*16).astype('i4')
def fill(L,P,v=1.): t=layer(); cv2.fillPoly(t,[T(P)],v,cv2.LINE_AA,4); np.maximum(L,t,out=L)
def line(L,P,w,v=1.,closed=False): t=layer(); cv2.polylines(t,[T(P)],closed,v,max(int(round(w*SS)),1),cv2.LINE_AA,4); np.maximum(L,t,out=L)
lens=cv([(201,112),(250,104),(320,100),(390,101),(450,112),(488,131),(504,158),(500,195),(486,230),(465,261),(438,281),(400,289),(350,285),(300,268),(252,240),(215,208),(202,180)],True)
outer=cv([(183,112),(181,150),(181,186),(212,220),(260,251),(312,275),(368,289)]); bar=cv([(300,101),(380,98),(460,103),(543.5,107)]); low=cv([(502,155),(522,152),(543.5,151.5)])
arm=cv([(178,140),(172,112),(163,84),(152,66),(140,74),(131,104),(126,140),(125,172),(129,196)]); hinge=np.array([(168,112),(187,112),(187,182),(168,182)],float)/2+[OX,OY]; plate=np.array([(160,116),(170,114),(170,178),(163,176)],float)/2+[OX,OY]; pad=cv([(478,172),(489,176),(489,206),(479,226),(470,214),(472,186)],True); wire=cv([(502,166),(494,172),(486,190)])
G=layer(); M=layer(); O=layer()
for f in (lambda P:P, mir):
    fill(G,f(lens),.8); line(M,f(lens),2.6,.62,True); line(M,f(outer),2.0,.55); line(M,f(bar),2.3,.6); line(M,f(low),3.2,.8); fill(M,f(hinge),1.); fill(M,f(plate),.7); line(M,f(arm),4.6,.7); line(M,f(wire),1.4,.7); fill(O,f(pad),.35)
    for c in ((207,124),(184,130),(184,164)): fill(M,f(cv([(c[0]-5,c[1]),(c[0],c[1]-5),(c[0]+5,c[1]),(c[0],c[1]+5)],True)),1.25)
def down(L): 
    r=np.zeros((H,W),'f4'); r[240:520,660:1260]=cv2.resize(L,(600,280),interpolation=cv2.INTER_AREA); return r
G,M,O=down(G),down(M),down(O)
# zip: teeth run on under the slider and its leather pull, only x-ray shows them
ZS=8; zl=np.zeros((250*ZS,60*ZS),'f4'); zx=lambda x:(x-935)*ZS; zy=lambda y:(y-826)*ZS
def zr(x0,y0,x1,y1,v,r=1.): 
    t=np.zeros_like(zl); p=np.array([(x0+r,y0),(x1-r,y0),(x1,y0+r),(x1,y1-r),(x1-r,y1),(x0+r,y1),(x0,y1-r),(x0,y0+r)]); cv2.fillPoly(t,[np.round(np.stack([zx(p[:,0]),zy(p[:,1])],1)*16).astype('i4')],v,cv2.LINE_AA,4); return t
y=868.; k=0
while y<1080: x=965+(-1.9 if k%2 else 1.9); np.maximum(zl,zr(x-3.6,y-1.45,x+3.6,y+1.45,.85,.8),out=zl); y+=3.2; k+=1
for sx in (-1,1):       # above the slider the two rows part
    for j in range(5): x=965+sx*(4.5+j*2.1); yy=862-j*5.2; np.maximum(zl,zr(x-3.4,yy-1.45,x+3.4,yy+1.45,.8,.8),out=zl)
bd=zr(952,838,978,882,.9,7.); zl=zl+bd*.62; pl=zr(953.5,858,976.5,916,.8,5.)-zr(960,899,970,912,.8,1.5); zl=zl+np.clip(pl,0,1)*.5; zl=zl+zr(961,846,969,872,.8,3.)*.35
Z=np.zeros((H,W),'f4'); q=cv2.resize(zl,(60,250),interpolation=cv2.INTER_AREA); Z[826:1076,935:995]=q
np.savez('prev/xl.npz',G=G.astype('f2'),M=M.astype('f2'),O=O.astype('f2'),Z=Z.astype('f2'))
kO=np.array([.03,.62,1.95]); kG=np.array([1.25,.30,1.05]); kB=np.array([2.3,1.25,.28])       # what each kind of matter takes out of red, green, blue
def xray(img, org_extra=0, al=None):
    l=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY); s=cv2.GaussianBlur(l,(0,0),6); det=np.clip((l-s)*1.5,-.3,.3); d=np.clip(1-l,0,1)**1.25*1.9-det*1.6
    hsv=(img[...,2]-img[...,0]); d=d-np.clip(hsv-.35,0,1)*.55            # the dyed hair is hair, not lead
    if al is not None: d=d*al+.16*al
    return np.clip(d,0,3)
al=cv2.imread('hero_o/a000.png',0); al=cv2.resize(al,(W,H)).astype('f4')/255
d=xray(a,al=al); t=np.exp(-(d[...,None]*kO+ (G*.55)[...,None]*kG+((M*1.45+Z*1.25)[...,None])*kB+O[...,None]*kO)); 
out=(t[...,::-1]*np.array([.985,.98,.975])*255).clip(0,255).astype('uint8'); cv2.imwrite('prev/xman.png',out)
cv2.imwrite('prev/mm.jpg',np.vstack([cv2.resize(out,(1280,716)),cv2.resize(out[230:590,640:1284],(1280,716))]))
