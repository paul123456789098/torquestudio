# bakes of the open knit -> three small textures: net1 = through, from +x, from -x ; net2 = from +y, from -y, front ; net3 = normal xy, cover
# python3 net_pack.py dir size quality
import sys; sys.path.insert(0,'.')
from readexr import load
import numpy as np, cv2, os
from PIL import Image
d,S,Q=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); C='ViewLayer.Combined.ViewLayer.Combined'; D={k:load(d+'/'+k) for k in ('t0','xp','xn','yp','yn','fr')}
rs=lambda a: cv2.resize(np.asarray(a,np.float32),(S,S),interpolation=cv2.INTER_AREA if a.shape[0]>S else cv2.INTER_CUBIC)
def ch(k,mx): a=rs(D[k][C][...,:3].mean(-1)); return np.sqrt(np.clip(a/mx,0,1))
MX={'t0':.60,'xp':.45,'xn':.45,'yp':.45,'yn':.45,'fr':.32}
al=rs(D['t0'][C][...,3]); n=[rs(D['t0']['ViewLayer.Normal.ViewLayer.Normal.'+x]) for x in 'XY']
T=[[ch('t0',.60),ch('xp',.45),ch('xn',.45)],[ch('yp',.45),ch('yn',.45),ch('fr',.32)],[n[0]*.5+.5,n[1]*.5+.5,np.clip(al,0,1)]]
for i,t in enumerate(T):
    a=(np.stack(t,-1).clip(0,1)*255+.5).astype(np.uint8); f=f'../tex/net{i+1}'; im=Image.fromarray(a); im.save(f+'.avif',quality=Q,subsampling='4:4:4',speed=3); print(f,os.path.getsize(f+'.avif')//1024 if os.path.exists(f+'.avif') else 'no avif')
