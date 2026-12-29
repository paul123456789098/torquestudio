import sys; sys.path[:0]=['/home/claude/og/src','/home/claude/og/film/geo']
from kit import *; import letters as L
PX,PZ=9.0,5.6; OW,OH=8.0,4.6; CW=1.0; DP=5.8; NC,NR=6,4; W0=-NC*PX/2; HOURS=[(6+i)%24 for i in range(24)]
def bay(i):
    """centre x and floor z of frame i; the strip runs like film through a gate: right, down, left, down"""
    r=i//NC; c=i%NC; c=c if r%2==0 else NC-1-c; return W0+PX*(c+.5),CW+PZ*(NR-1-r)
s=Set(); EX=.35
face=box(W0-CW/2-EX,0,-W0+CW/2+EX,NR*PZ+CW+1.0); hol=[]
for i in range(24):
    x,z=bay(i); hol.append(box(x-OW/2,z,x+OW/2,z+OH))
slab(s,'front','fa',face.difference(unary_union(hol)),(0,0,0),(1,0,0),(0,0,1),1.0,uv0=(W0-CW/2-.5,0),side='fas',back=False)
for i in range(24):
    x,z=bay(i); a,b=x-OW/2,x+OW/2; n='%02d'%HOURS[i]; g,w=L.line(n,'sgc',2.75,.05,.02); g=translate(g,b-.85-w,.86)
    back=box(0,0,OW,OH); g=translate(g,-a,0); g=g if i!=16 else box(-9,-9,-8,-8)
    slab(s,'back%02d'%i,'bk',back.difference(g),(a,DP,z),(1,0,0),(0,0,1),.26,uv0=(-(i%4)*8.0,-(i%2)*6.3),side='fas',back=False); slab(s,'num%02d'%i,'bk',g.buffer(.02),(a,DP+.26,z),(1,0,0),(0,0,1),.02,uv0=(-(i%4)*8.0,-(i%2)*6.3),back=False)
    V=lambda p: [np.array(q,float) for q in p]
    o=(i*1.7)%9
    s.add('side%02d'%i,'bw',V([(a,1.,z),(a,DP,z),(a,DP,z+OH),(a,1.,z+OH)]),[(0,1,2),(0,2,3)],[(o,0),(o+DP-1,0),(o+DP-1,OH),(o,OH)]); s.add('side%02d'%i,'bw',V([(b,DP,z),(b,1.,z),(b,1.,z+OH),(b,DP,z+OH)]),[(0,1,2),(0,2,3)],[(o+20,0),(o+19+DP,0),(o+19+DP,OH),(o+20,OH)])
    s.add('fl%02d'%i,'sf',V([(a,1.,z),(b,1.,z),(b,DP,z),(a,DP,z)]),[(0,1,2),(0,2,3)],[(.5,o),(.5+OW,o),(.5+OW,o+DP-1),(.5,o+DP-1)]); s.add('cl%02d'%i,'ceil',V([(a,DP,z+OH),(b,DP,z+OH),(b,1.,z+OH),(a,1.,z+OH)]),[(0,1,2),(0,2,3)],[(o,0),(o+OW,0),(o+OW,DP-1),(o,DP-1)])
# the court: you come up into it through the lid of the well
Y0=-54.; XR=34.; TOP=NR*PZ+CW+1.0; YW=-43.
disc=lambda x,y,r,n=96: Polygon([(x+r*math.cos(2*math.pi*k/n),y+r*math.sin(2*math.pi*k/n)) for k in range(n)])
holes=unary_union([disc(0,YW,1.95)]+[disc(5.6*math.cos(math.pi*k/3+.26),YW-5.6*math.sin(math.pi*k/3+.26),2.2) for k in range(6)])
pool=box(-27.5,-15,27.5,-3.0); slab(s,'cfloor','cf',box(-XR,Y0,XR,0).difference(pool).difference(holes),(0,0,0),(1,0,0),(0,1,0),.4,uv0=(-XR,Y0),side='reveal',back=False); slab(s,'cbed','reveal',pool.buffer(.05),(0,0,-.35),(1,0,0),(0,1,0),.02,back=False); slab(s,'cwater','water',pool.buffer(.01),(0,0,-.05),(1,0,0),(0,1,0),.0,back=False)
slab(s,'cleft','bw',box(0,0,-Y0,TOP),(-XR,Y0,0),(0,1,0),(0,0,1),.6,back=False); slab(s,'cright','bw',box(0,0,-Y0,TOP),(XR,0,0),(0,-1,0),(0,0,1),.6,back=False); slab(s,'cnear','bw',box(0,0,2*XR,TOP),(XR,Y0,0),(-1,0,0),(0,0,1),.6,back=False)
slab(s,'wing','fa',box(-XR,0,XR,TOP).difference(face.buffer(-.001)),(0,.6,0),(1,0,0),(0,0,1),.2,uv0=(-XR,0),back=False)
s.save('/home/claude/og/film/geo/court.npz')
