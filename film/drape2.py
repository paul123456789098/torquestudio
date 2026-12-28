"""laid cloth: long soft folds, the creases it was stored with, flat under the book"""
import numpy as np,cv2,sys
sys.path.insert(0,'/home/claude/film'); from sheets import fbm,vnoise
from drape import view
def make(seed=11,SX=120,SY=96,h=.16,bx=10.7,by=7.7,n=26,cr=1.,amp=1.):
    rng=np.random.default_rng(seed); nx,ny=int(SX/h)+1,int(SY/h)+1; X,Y=np.meshgrid(np.linspace(-SX/2,SX/2,nx),np.linspace(-SY/2,SY/2,ny)); Z=np.zeros_like(X)
    wx=(fbm(X.ravel()*.045+3,Y.ravel()*.045,5,3).reshape(X.shape)-.5)*13; wy=(fbm(X.ravel()*.045-7,Y.ravel()*.045+5,6,3).reshape(X.shape)-.5)*13
    for k in range(n):
        if k<11:   # folds that start at the book
            c=[(-bx,-by),(bx,-by),(bx,by),(-bx,by)][k%4]; a=np.arctan2(c[1],c[0])+rng.normal()*.75; L=rng.uniform(14,40); cx,cy=c[0]+np.cos(a)*L*.5,c[1]+np.sin(a)*L*.5
        else: a=rng.uniform(0,np.pi); L=rng.uniform(16,46); cx,cy=rng.uniform(-SX*.42,SX*.42),rng.uniform(-SY*.42,SY*.42)
        xx,yy=X-cx+wx,Y-cy+wy; u=(xx*np.cos(a)+yy*np.sin(a))/(L*.5); d=-xx*np.sin(a)+yy*np.cos(a)+rng.normal()*2.2*u*u; w=rng.uniform(.8,2.3)*(1-.35*np.clip(np.abs(u),0,1)); A=amp*rng.uniform(.25,1.0)*np.exp(-(np.abs(u)/.8)**3); s=np.where(d>0,1.,.62); Z+=A*np.exp(-np.abs(d/(w*s))**2.2)
    Z+=amp*.10*(fbm(X.ravel()*.11,Y.ravel()*.11,15,4).reshape(X.shape)-.5)*2+amp*.035*(fbm(X.ravel()*.5,Y.ravel()*.5,16,3).reshape(X.shape)-.5)*2
    # storage creases: sharp soft-shouldered lines every 15 by 13 cm, up or down
    for ax,(P,Q,st,o) in enumerate(((X,Y,15.2,4.1),(Y,X,13.1,-2.9))):
        q=(P-o+.12*np.sin(Q*.21)+.05*np.sin(Q*.9))/st; f=np.abs(q-np.round(q))*st; sg=np.where(np.round(q)%2==0,1.,-1.); Z+=cr*sg*(.085*np.exp(-(f/.10)**1.3)+.16*np.exp(-f/1.4))
    bk=np.maximum(np.abs(X)-bx,np.abs(Y)-by); k=np.clip(bk/2.4,0,1); k=k*k*(3-2*k); Z=Z*k+.004; Z=Z-min(0,Z.min())*k
    return np.stack([X,Y,np.maximum(Z,.002)],-1).astype(np.float32)
if __name__=='__main__':
    P=make(); np.save('/home/claude/film/geo/drape.npy',P); view(P,'/home/claude/film/look/drape.jpg'); print(P.shape,P[...,2].max())
