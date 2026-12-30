import sys,json; sys.path.insert(0,'/home/claude/og/film/bl')
from shots import *
o={}
for sh in ('hall','slit','well','court'):
    a=[]
    for i in range(257): p,d,f,*sv=cams(sh,i/256); a.append([round(v,5) for v in (*p,*d,math.tan(math.radians(f)/2),sv[0] if sv else 0)]); fo=f
    o[sh]=dict(f=round(math.tan(math.radians(fo)/2),6),p=a)
o['bay']=dict(f=round(math.tan(math.radians(59.1)/2),6),c=[[round(v,4) for v in bay(i)] for i in range(24)],y=-8.8,z=2.11,PX=PX,PZ=PZ,OW=OW,OH=OH,CW=CW,DP=DP)
o['sun']={k:[round(v,6) for v in sundir(*SUN[k])] for k in SUN}; o['lan']=LAN; o['sunw']=SUNW
json.dump(o,open('/home/claude/og/film/web/src/paths.json','w'),separators=(',',':')); print('PATHS')
