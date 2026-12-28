# engraved security-paper artwork (own ornament, no currency) -> ink masks
import numpy as np, cairocffi as cairo, sys
N=3072; S=N/2.0   # units -1..1
def surf(): s=cairo.ImageSurface(cairo.FORMAT_A8,N,N); c=cairo.Context(s); c.scale(S,S); c.translate(1,1); c.set_antialias(cairo.ANTIALIAS_BEST); return s,c
def arr(s): s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(N,s.get_stride())[:,:N].astype(np.float32)/255
def poly(c,x,y,w,close=False):
    c.set_line_width(w); c.move_to(x[0],y[0]); [c.line_to(a,b) for a,b in zip(x[1:],y[1:])]; 
    if close: c.close_path()
    c.stroke()
Z=np.load('/home/claude/w/bake/leaf.npz')['P'][::24]
def clover(k,phase=0):
    out=[]
    for i in range(4):
        a=np.radians(45+90*i)+phase; R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); out.append((Z*k)@R.T)
    return out
t=np.linspace(0,2*np.pi,2400)
A,a=surf(); a.set_source_rgba(0,0,0,1)
# 1 fine waved ground
for i in range(118):
    y0=-1.02+i*2.04/117; x=np.linspace(-1.02,1.02,500); y=y0+.012*np.sin(x*9+y0*7)+.010*np.sin(x*23-y0*13)+.020*np.sin(x*3.1+np.cos(y0*5)); poly(a,x,y,.0036)
B,b=surf(); b.set_source_rgba(0,0,0,1)
# 2 rosettes
def ros(c,cx,cy,r0,amp,n,m,k,w,s=0):
    for j in range(m):
        ph=2*np.pi*j/m; r=r0+amp*np.sin(n*t+ph)*np.cos(k*t+s); poly(c,cx+r*np.cos(t),cy+r*np.sin(t),w,True)
ros(b,0,0,.80,.085,24,14,3,.0034); ros(b,0,0,.66,.060,36,10,4,.0030,.7); ros(b,0,0,.90,.030,72,6,0,.0030)
for q in range(8): an=q*np.pi/4; ros(b,.80*np.cos(an),.80*np.sin(an),.085,.035,8,8,2,.0026)
# 3 clover built from offset lines
C,cc=surf(); cc.set_source_rgba(0,0,0,1)
for j in range(26):
    k=.10+.45*(j/25)**.92; w=.0030+.0030*(1-abs(j/12.5-1))
    for p in clover(k): th=np.arctan2(p[:,1],p[:,0]); rr=1+.012*np.sin(th*60+j*.9); poly(cc,p[:,0]*rr,p[:,1]*rr,w,True)
M,mm=surf(); mm.set_source_rgba(0,0,0,1)
for p in clover(.575):
    mm.move_to(*p[0]); [mm.line_to(*q) for q in p[1:]]; mm.close_path(); mm.fill()
A=arr(A);B=arr(B);C=arr(C);M=arr(M); r=np.hypot(*np.meshgrid(np.linspace(-1,1,N),np.linspace(-1,1,N)))
B=B*(1-M); A=A*(r<1.6)*(1-M)*np.where(r<.96,.35,1.); np.savez_compressed('guil.npz',A=(A*255).astype(np.uint8),B=(B*255).astype(np.uint8),C=(C*255).astype(np.uint8),M=(M*255).astype(np.uint8))
from PIL import Image
im=1-np.clip(A*.35+B*.8+C,0,1); Image.fromarray((im*255).astype(np.uint8)).resize((900,900),Image.LANCZOS).save('/home/claude/w/shots/guil.png')
