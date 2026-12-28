from mksky import *
def knee(x,k=1.0,top=3.6):
    # a sensor with a long shoulder: the glow round the sun keeps its colour
    L=x.max(-1,keepdims=True); f=np.where(L>k,(k+(top-k)*(1-np.exp(-(L-k)/(top-k))))/np.maximum(L,1e-6),1); y=x*f; w=np.clip((L-1.2)/5,0,1); return y*(1-w+w*np.array([1.08,.86,.62],'f'))
def view(x,name,az0,az1,el0,el1,W=900):
    H,Wd,_=x.shape; a=lambda z:int(((z+180)/360%1)*Wd); r=lambda e:int((1-e/90)*H); c=x[r(el1):r(el0),a(az0):a(az1)][:,::-1]; y=grade.film(cv2.resize(c,(W,int(W*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_AREA),-.45,grain=.25); return y
Vs=[]
for sd,ly in((9,[(1500,2100,4200,.545,.0095,.42,1,1.3,.2,.7),(3000,3900,4600,.60,.0085,.42,1,1.5,.63,.22),(7400,7800,15000,.60,.0016,.25,.5,2.8,.4,.2)]),(21,[(1700,2300,4600,.53,.0095,.42,1,1.3,.5,.1),(3200,4000,4300,.63,.0085,.42,1,1.5,.1,.9),(7400,7800,15000,.62,.0018,.25,.5,2.8,.1,.6)]),(33,[(3000,4000,5000,.66,.0100,.44,1,1.4,.3,.4),(7400,7800,15000,.60,.0016,.25,.5,2.8,.7,.3)])):
    x=make(f'try{sd}',9.0,-14,(2.9,1.12,.42),ly,W=3072,H=768,dust=3.0,k=.15,disc=90,steps=40,seed=sd); x=knee(x); Vs.append(np.vstack([view(x,'',-30,40,4,31),view(x,'',50,130,2,34)]))
import cv2 as c2; h=min(v.shape[0] for v in Vs); grade.save(np.hstack([v[:h] for v in Vs]),'out/v.jpg')
