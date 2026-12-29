# what is cut into the mould besides the bowl of each petal: a fold, a rib, side veins. The glass takes it over on its back
import numpy as np
_s=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); AX=[136.4,47.3,-43.0,-131.2]; RP=3.25; D0=.62
def rib(x,y,phi):
    best=np.full(x.shape,-9.,np.float32); S=np.zeros(x.shape,np.float32)
    for a in AX:
        c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); t=(x*c+y*s)/RP; m=t>best; best=np.where(m,t,best); S=np.where(m,(y*c-x*s)/RP,S)
    t,s=best,S; q=np.abs(s); on=_s(.10,.22,t)*_s(1.02,.86,t); fold=.070*np.exp(-(s/.10)**2)*on*(1-.5*t); mid=.050*np.exp(-(s/.0135)**2)*on*(1-.7*np.clip(t,0,1))
    w=t-.52*q-.62*q*q+.0022*np.sin(q*17+t*7+(s>0)*2); N=9.5; f=w*N; d=np.abs(f-np.floor(f)-.5)/N; k=np.floor(f); amp=.8+.2*np.sin(k*2.3+(s>0)*1.7); side=.022*amp*np.exp(-(d/.0105)**2)*_s(.14,.24,w)*_s(.94,.80,w)*(1-_s(.22,.50,q)); f2=w*N*3+.10*np.sin(q*9+k); d2=np.abs(f2-np.floor(f2)-.5)/(N*3); fine=.0042*np.exp(-(d2/.0060)**2)*_s(.12,.22,w)*_s(.98,.86,w)*(1-_s(.28,.55,q))
    return ((fold+mid+side+fine)*_s(.02,.34,np.clip(phi,0,1))).astype(np.float32)
def cavity(x,y,phi): p=np.clip(phi,0,1); return D0*np.sqrt(1-(1-p)**2.4)+np.where(phi>0,rib(x,y,phi),0)
def wave(x,y,phi):
    """the open face of the glass is never quite flat"""
    return (.0052*(np.sin(1.9*x+.7*y+1)+np.sin(1.1*x-2.3*y+2.1)+.6*np.sin(3.1*x+2.7*y)+.35*np.sin(6.1*x-4.4*y+.7))*_s(0,.22,np.clip(phi,0,1))).astype(np.float32)
