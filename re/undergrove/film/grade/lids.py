# the three emerald lids of the case get the lacquer of their label in every frame of the shot, as they have it where the case is lit live. run after bundle.py
import sys; sys.argv=['bundle.py','-','29']; from bundle import *; from swap import swap
PY=30.5; SL=[[118.+(i-1)*59.2,(j-1.5)*59.2] for j in range(4) for i in range(3)]; GREEN=(0,5,10); OLD=np.array((.10,.40,.24),np.float32); NEW=np.array((.055,.330,.150),np.float32)
def disc(cam,k,h,w,R=23.2):
    """where the panel of can k lies in the picture, with a soft rim"""
    a=np.linspace(0,2*np.pi,96,endpoint=False); P=np.stack([SL[k][0]+R*np.cos(a),np.full(96,PY),SL[k][1]+R*np.sin(a)],1)-np.array(cam['p']); r,u,f=(np.array(cam[n]) for n in'ruf'); z=P@f; x=(.5+(P@r)/z*42/36)*w; y=(.5-(P@u)/z*42/20.25)*h; m=np.zeros((h,w),np.uint8)
    if (z<5).any(): return m.astype(np.float32)
    cv2.fillPoly(m,[np.round(np.stack([x,y],1)*16).astype(np.int32)],255,cv2.LINE_AA,4); return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),.9*w/1600)
def lacquer(c,cam):
    h,w=c.shape[:2]; m=np.zeros((h,w),np.float32)
    for k in GREEN: m=np.maximum(m,disc(cam,k,h,w))
    if m.max()<.01: return c,m
    g=c[...,1]/np.maximum(c[...,0],1e-5); q=np.clip((g-1.25)/.9,0,1); q=q*q*(3-2*q); a=(m*q)[...,None]; return c*(1+a*(NEW/OLD-1)),m*q
def shotframe(e,C):
    d=frame(e[1]); c,a=lacquer(d['rgb'],e[2]); return np.clip(film(lens(c,dist=0.,**GLASS['tray']),**LOOK['tray']),0,1),a
if __name__=='__main__':
    L=reel('tray',13,PRE); C=camtable('tray'); V=[(shotframe(e,C)[0]*65535+.5).astype(np.uint16) for e in L]; t=encode([(lambda v=v:v.astype(np.float32)/65535) for v in V],'tray',CRF,g=8,preset=4); o=0; k=[]
    for u in t: k.append([o,len(u),int(keyflag(u))]); o+=len(u)
    new={'trayv':b''.join(t)}
    for m in ALT['tray']: i=min(range(len(L)),key=lambda i:abs(L[i][0]-m)); new[f'traya{i}']=avif(cv2.resize((V[i]/257.+.5).astype(np.uint8),(1152,648),interpolation=cv2.INTER_AREA),40)
    swap(new,lambda M:M['shots']['tray'].__setitem__('k',k)); print('tray',o//1024,'KB')
