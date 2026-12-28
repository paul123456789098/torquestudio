# places for the bulbs: evenly along the middle line of every stroke
import cv2,json,numpy as np,subprocess
from skimage.morphology import skeletonize
import sys
V=len(sys.argv)>1; out=[]
for tx in (('100%','dansk','online','casino') if V else ('100% dansk','online casino')):
    # one em = 200 px; text set from x=0, baseline at y=200
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="320"><rect width="1800" height="320" fill="#000"/><text x="20" y="220" font-family="Albert Sans" font-weight="900" font-size="200" letter-spacing="0" fill="#fff">{tx}</text></svg>'
    open('/tmp/t.svg','w').write(svg); subprocess.run(['rsvg-convert','/tmp/t.svg','-o','/tmp/t.png'],check=True); a=cv2.imread('/tmp/t.png',0)>127; xs=np.where(a.any(0))[0]; ys=np.where(a.any(1))[0]; x0,x1=xs[0],xs[-1]; dt=cv2.distanceTransform(a.astype(np.uint8),cv2.DIST_L2,5); sk=skeletonize(a)&(dt>9); y,x=np.where(sk); P=np.stack([x,y],1).astype(float); n,lab=cv2.connectedComponents(a.astype(np.uint8)); L=lab[y,x]; sel=[]
    for c in range(1,n):
        Q=P[L==c]; 
        if len(Q)==0: continue
        d0=11.5*(1800/1800); pts=[Q[np.argmin(Q[:,0]+Q[:,1]*.3)]]; D=np.linalg.norm(Q-pts[0],axis=1)
        while True:   # next one is the closest place that is at least a step away from all the others
            cand=np.where(D>=18.5)[0]
            if len(cand)==0: break
            l=pts[-1]; j=cand[np.argmin(np.linalg.norm(Q[cand]-l,axis=1))]; pts.append(Q[j]); D=np.minimum(D,np.linalg.norm(Q-Q[j],axis=1))
        sel+=[(float(p[0]-x0)/float(x1-x0),float(220-p[1])/float(x1-x0)) for p in pts]
    sel.sort(key=lambda p:p[0]); out.append(sel); print(tx,len(sel),x1-x0,ys[0],ys[-1])
json.dump(out,open('tex/bulbs_v.json' if V else 'tex/bulbs.json','w'))
