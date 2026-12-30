# mould of a clay chip seen from above, 40 x 40 mm: a ring of suits with real bevels, rules, a rolled edge, and the skin of pressed clay. 8 bit relief
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import numpy as np, cv2, sys
N=1024; S=4; M=N*S; pm=M/40.0; rng=np.random.default_rng(9)
im=np.zeros((M,M),np.uint8); c=M/2
def suit(k,s):   # outlines in a unit box, y down
    t=np.linspace(0,2*np.pi,60,endpoint=False)
    circ=lambda x,y,r: np.stack([x+r*np.cos(t),y+r*np.sin(t)],1)
    if k==0: return [np.array([[0,-1],[.72,0],[0,1],[-.72,0]])*s]
    if k==1:
        x=16*np.sin(t)**3; y=-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)); return [np.stack([x,y-1.5],1)/16*s*.98]
    if k==2: return [circ(0,-.46,.44)*s,circ(-.47,.18,.44)*s,circ(.47,.18,.44)*s,np.array([[-.13,-.1],[.13,-.1],[.16,.5],[.36,1],[-.36,1],[-.16,.5]])*s]
    x=16*np.sin(t)**3; y=(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)); return [np.stack([x,y-2.5],1)/16*s*.92,np.array([[-.10,.2],[.10,.2],[.14,.55],[.34,1],[-.34,1],[-.14,.55]])*s]
R=.80*19.5
for i in range(24):
    a=i/24*2*np.pi+np.pi/24; r=np.array([[np.cos(a+np.pi/2),-np.sin(a+np.pi/2)],[np.sin(a+np.pi/2),np.cos(a+np.pi/2)]])
    for q in suit(i%4,1.28): cv2.fillPoly(im,[np.round((q@r.T+np.array([R*np.cos(a),R*np.sin(a)]))*pm+c).astype(np.int32)],255,cv2.LINE_AA)
d=cv2.distanceTransform((im>127).astype(np.uint8),cv2.DIST_L2,5)/pm; bev=np.clip(d/.17,0,1); H=.085*(bev*bev*(3-2*bev))      # raised, mm
y,x=np.mgrid[0:M,0:M].astype(np.float32); rr=np.hypot(x-c,y-c)/pm
for r0,w,h in ((.655*19.5,.13,-.075),(.935*19.5,.12,-.065),(.905*19.5,.05,.030)): H+=h*np.exp(-((rr-r0)/w)**2)
H=cv2.resize(H.astype(np.float32),(N,N),interpolation=cv2.INTER_AREA)
def bl(a,s): return cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_WRAP) if False else cv2.GaussianBlur(np.tile(a,(1,1)),(0,0),s)
def nz(a): return (a-a.mean())/a.std()
w=rng.normal(size=(N,N)).astype(np.float32); clay=.42*nz(bl(w,1.0))+.55*nz(bl(rng.normal(size=(N,N)).astype(np.float32),2.4))+.8*nz(bl(rng.normal(size=(N,N)).astype(np.float32),9)); H+=.0036*clay
P=np.zeros((N,N),np.float32)
for k in range(5200):
    X,Y=rng.integers(3,N-3,2); s=.7+1.1*rng.random()**3; v=rng.random()**2; g=np.mgrid[-3:4,-3:4]; P[Y-3:Y+4,X-3:X+4]=np.maximum(P[Y-3:Y+4,X-3:X+4],v*np.exp(-(g[0]**2+g[1]**2)/(s*s)))
H-=.020*P
L=np.zeros((N,N),np.float32)                 # knocks and rubs from the other chips
for k in range(150):
    X,Y=rng.random(2)*N; a=rng.random()*6.28; l=6+60*rng.random()**2; q=cv2.line(np.zeros((N,N),np.uint8),(int(X),int(Y)),(int(X+l*np.cos(a)),int(Y+l*np.sin(a))),255,1,cv2.LINE_AA); L=np.maximum(L,q/255*(.2+.8*rng.random()**2))
H-=.012*bl(L,.6)
lin=np.sin(np.arange(N)*2*np.pi/(N/40*.42)); H+=np.where(np.hypot(*np.mgrid[-N/2:N/2,-N/2:N/2])/(N/40)<.60*19.5,.0032*(lin[:,None]*lin[None,:]),0)
o=np.clip(.62+H/.24,0,1); (o*255+.5).astype(np.uint8).tofile(ROOT+'/tex/tiles/chip_h.raw'); print(o.min(),o.max())
