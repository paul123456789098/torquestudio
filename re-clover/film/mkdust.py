# powder on the grid the camera needs: lines close together where the lens is sharp. python3.13 mkdust.py [cell] [out]
import sys,numpy as np; from scipy import ndimage as nd; from dustf import field
q=float(sys.argv[1]) if len(sys.argv)>1 else .0085; n=2048; h=field(n)
def rows(a,b,c,w,fine,coarse):
    y=[a]
    while y[-1]<b: d=max(0,abs(y[-1]-c)-w); y.append(y[-1]+min(coarse,fine+d*.0045))
    return np.array(y,np.float32)
yy=rows(-10.97,10.97,-1.4,2.2,q*.8,.034); xx=np.arange(-10.97,8.9,q,dtype=np.float32); XX,YY=np.meshgrid(xx,yy); H=nd.map_coordinates(h,[(YY+11)/22*n-.5,(XX+11)/22*n-.5],order=1,mode='wrap'); r=np.random.default_rng(3); g=r.normal(size=XX.shape).astype(np.float32); g2=nd.gaussian_filter(r.normal(size=XX.shape).astype(np.float32),1.6*.0105/q); g2/=g2.std(); H=H+.0036*g*np.clip(H/.05,.25,1)+.0040*g2; ed=np.minimum(10.97-np.abs(XX),10.97-np.abs(YY)); H=np.where(ed<.16,H_:=H-(.16-ed)*1.4,H)
o=sys.argv[2] if len(sys.argv)>2 else 'data/dust.npz'; np.savez_compressed(o,x=xx,y=yy,h=np.clip(H*60000,-32000,32000).round().astype(np.int16)); print(XX.shape,XX.size/1e6,'M',o)
