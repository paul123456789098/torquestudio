# the lamp of 22:00: six elevations sawn out of one thin slab, stood in a ring round a bulb
import sys; sys.path[:0]=['/home/claude/og/film/geo']
from kit import *; import elev, cv2
UN=.40; WD=1.32*UN; AP=WD/2/math.tan(math.pi/6); TH=.018; LZ=.13
s=Set()
for k,f in enumerate(elev.E6):
    g=U_=elev.U([f(),box(-.66,-.05,.66,.012),box(-.66,-.05,-.645,1.0),box(.645,-.05,.66,1.0)]) ; g=elev.U([Polygon(p.exterior,[i for i in p.interiors if Polygon(i).area>.00012]) for p in polys(g.buffer(.0022).buffer(-.0022))]); g=scale(g,UN,UN,origin=(0,0)).simplify(.0007); a=k*math.pi/3
    # outer face looks away from the bulb. sheet x runs to the right for someone who sees the picture on the wall from inside the room
    n=np.array([math.sin(a),math.cos(a),0]); u=np.array([math.cos(a),-math.sin(a),0]); v=np.array([0,0,1.])
    slab(s,'plate%d'%k,'plate',g,n*AP,-u,v,TH,uv0=(-k*.6,-.1)) if False else slab(s,'plate%d'%k,'plate',scale(g,-1,1,origin=(0,0)),n*AP,-u,v,TH,uv0=(-k*.6-.3,-.1))
boxm(s,'stand','stand',(-.17,-.17,-1.0),(.17,.17,-.06),bevel=.006); 
hx=Polygon([(1.045*AP/math.cos(math.pi/6)*math.sin(math.pi/6+i*math.pi/3),1.045*AP/math.cos(math.pi/6)*math.cos(math.pi/6+i*math.pi/3)) for i in range(6)]); slab(s,'tray','stand',hx,(0,0,-.05*UN+.0),(1,0,0),(0,1,0),.045)
s.save('/home/claude/og/film/geo/lantern.npz')
# what the bulb throws: one sheet per picture, signed distance, for the page
def field(k,px=384):
    g=elev.U([elev.E6[k](),box(-.66,-.05,.66,.012),box(-.67,-.05,-.645,1.1),box(.645,-.05,.67,1.1)]); W,H=1.32,1.09; w,h=int(W*px),int(H*px); m=np.zeros((h*4,w*4),np.uint8); c=lambda r: ((np.array(r.coords)+[W/2,.05])*px*4-.5).round().astype(np.int32)
    for p in polys(g): cv2.fillPoly(m,[c(p.exterior)]+[c(i) for i in p.interiors],255)
    a=cv2.distanceTransform(m,cv2.DIST_L2,5); b=cv2.distanceTransform(255-m,cv2.DIST_L2,5); d=(b-a)/4/px; return cv2.resize(d,(w,h),interpolation=cv2.INTER_AREA)
F=np.stack([field(k) for k in range(6)]); np.save('/home/claude/og/film/geo/lantern_sdf.npy',F.astype(np.float32)); print(F.shape,F.min(),F.max(),'apothem',AP)
