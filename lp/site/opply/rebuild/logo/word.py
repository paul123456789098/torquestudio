# the wordmark as inflated lacquer tubes: height field from a Poisson equation, so a straight stroke is a true round tube and joints swell softly
import json,numpy as np,cv2,time,sys
from shapely.geometry import Polygon,Point
from shapely import contains_xy
import scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.spatial import Delaunay
from scipy.ndimage import map_coordinates
r=json.load(open('paths.json')); T0=time.time()
def poly(p,d=0):
    o=[]; cur=None
    for c in p:
        if c[0]=='M': cur=np.array(c[1:3]); o.append(cur)
        elif c[0]=='L': cur=np.array(c[1:3]); o.append(cur)
        else:
            P=[cur,np.array(c[1:3]),np.array(c[3:5]),np.array(c[5:7])]; t=np.linspace(0,1,41)[1:,None]; q=(1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]; o+=list(q); cur=P[3]
    o=np.array(o)+[d,0]; k=np.r_[True,np.hypot(*(np.diff(o,axis=0).T))>1e-3]; return o[k]
def circ(x,y,r,n=360): a=np.linspace(0,2*np.pi,n,endpoint=False); return np.c_[x+r*np.cos(a),y+r*np.sin(a)]
def rnd(P,a=1.3,b=2.2): return P.buffer(-a,quad_segs=16).buffer(a+b,quad_segs=16).buffer(-b,quad_segs=16)
G={'O':Polygon(circ(37.79,35.19,34.84),[circ(37.79,35.19,18.71)]),'p0':rnd(Polygon(poly(r['p1']),[circ(105.46,44.76,10.7)])),'p1':rnd(Polygon(poly(r['p1'],55.33),[circ(160.79,44.76,10.7)])),'l':rnd(Polygon(poly(r['l']))),'y':rnd(Polygon(poly(r['y'])))}
S=6
def solve(P):
    x0,y0,x1,y1=P.bounds; x0-=2;y0-=2;x1+=2;y1+=2; W,H=int((x1-x0)*S),int((y1-y0)*S); m=np.zeros((H,W),np.uint8); sh=4
    f=lambda R:np.round((np.array(R.coords)-[x0,y0])*S*(1<<sh)-.5*(1<<sh)).astype(np.int32)
    cv2.fillPoly(m,[f(P.exterior)],1,shift=sh); [cv2.fillPoly(m,[f(h)],0,shift=sh) for h in P.interiors]
    idx=-np.ones((H,W),int); ii=np.argwhere(m>0); idx[m>0]=np.arange(len(ii)); n=len(ii); rows=[];cols=[]
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
        nb=idx[ii[:,0]+dy,ii[:,1]+dx]; k=nb>=0; rows.append(np.arange(n)[k]); cols.append(nb[k])
    rows=np.concatenate(rows);cols=np.concatenate(cols); A=sp.csr_matrix((-np.ones(len(rows)),(rows,cols)),(n,n))+sp.eye(n)*4
    b=np.full(n,1.0/S/S); u,_=sl.cg(A,b,rtol=1e-7,maxiter=4000,M=sp.eye(n)/4); U=np.zeros((H,W)); U[m>0]=u; return U,x0,y0
out={}
for k,P in G.items():
    U,x0,y0=solve(P); gy,gx=np.gradient(U,1/S)
    sam=lambda F,p:map_coordinates(F,[(p[:,1]-y0)*S-.5,(p[:,0]-x0)*S-.5],order=1,mode='nearest')
    V=[];N=[]; ringn=[]
    def edge(R,st):
        L=R.length; n=max(24,int(L/st)); s=(np.arange(n)+.5)/n*L; p=np.array([R.interpolate(t).coords[0] for t in s]); a=np.array([R.interpolate((t-.05)%L).coords[0] for t in s]); b=np.array([R.interpolate((t+.05)%L).coords[0] for t in s]); tg=b-a; nn=np.c_[-tg[:,1],tg[:,0]]; nn/=np.linalg.norm(nn,axis=1,keepdims=True); ins=contains_xy(P,*(p+nn*.05).T); nn[~ins]*=-1
        for _ in range(2): nn=nn*2+np.roll(nn,1,0)+np.roll(nn,-1,0); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
        return p,nn
    ED=[0,.10,.39,.86]; cols=[]
    for R in [P.exterior,*P.interiors]:
        c,nn=edge(R,.80); u1=sam(U,c+nn*1.0);u2=sam(U,c+nn*2.0); B=(u2-2*u1)/2; Aa=np.maximum(u1-B,.4)
        for _ in range(3): Aa=(Aa*2+np.roll(Aa,1)+np.roll(Aa,-1))/4; B=(B*2+np.roll(B,1)+np.roll(B,-1))/4
        for d in ED: cols.append((d,c+nn*d,nn,Aa,B))
    for d in ED:
        for dd,p,nn,Aa,B in cols:
            if dd!=d: continue
            u=np.maximum(Aa*d+B*d*d,0); g=nn*np.maximum(Aa+2*B*d,.01)[:,None]; z=np.sqrt(2*u); no=np.c_[-g,z]; no/=np.linalg.norm(no,axis=1,keepdims=True); V.append(np.c_[p,z]);N.append(no); ringn.append((d,len(p)))
    for d in [1.5,2.4,3.5,4.9,6.3]:
        Q=P.buffer(-d,quad_segs=12); Q=[Q] if Q.geom_type=='Polygon' else list(getattr(Q,'geoms',[]))
        for q in Q:
            for R in [q.exterior,*q.interiors]:
                L=R.length; n=max(12,int(L/(1.0 if d<2 else 1.5))); s=(np.arange(n)+.5)/n*L; p=np.array([R.interpolate(t).coords[0] for t in s]); u=np.maximum(sam(U,p),0); g=np.c_[sam(gx,p),sam(gy,p)]; z=np.sqrt(2*u); no=np.c_[-g,z]; no/=np.linalg.norm(no,axis=1,keepdims=True); V.append(np.c_[p,z]);N.append(no); ringn.append((d,len(p)))
    Q=P.buffer(-6.9); 
    if not Q.is_empty:
        a,b,c,d=Q.bounds; X,Y=np.meshgrid(np.arange(a,c,1.7),np.arange(b,d,1.7)); p=np.c_[X.ravel(),Y.ravel()]; p=p[contains_xy(Q,p[:,0],p[:,1])]
        if len(p): u=sam(U,p); g=np.c_[sam(gx,p),sam(gy,p)]; z=np.sqrt(2*u); no=np.c_[-g,z]; no/=np.linalg.norm(no,axis=1,keepdims=True); V.append(np.c_[p,z]);N.append(no)
    V=np.concatenate(V);N=np.concatenate(N); ln=np.concatenate([[d]*n for d,n in ringn]+[[9]*(len(V)-sum(n for _,n in ringn))])
    t=Delaunay(V[:,:2]).simplices; cen=V[t][:,:,:2].mean(1); Pb=P.buffer(.02); t=t[contains_xy(Pb,cen[:,0],cen[:,1])]
    a=V[t][:,:,:2]; e1=a[:,1]-a[:,0];e2=a[:,2]-a[:,0]; ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]; t=t[np.abs(ar)>1e-5]; ar=ar[np.abs(ar)>1e-5]; t[ar<0]=t[ar<0][:,::-1]
    # the part that turns away behind the equator
    bk=ln<=.87; bt=t[bk[t].all(1)]; mp=-np.ones(len(V),int); need=np.unique(bt); new=need[ln[need]>0]; mp[ln==0]=np.where(ln==0)[0]; mp[new]=len(V)+np.arange(len(new)); V2=V[new]*[1,1,-1];N2=N[new]*[1,1,-1]; t=np.r_[t,mp[bt][:,::-1]]; V=np.r_[V,V2];N=np.r_[N,N2]
    V[:,1]*=-1;N[:,1]*=-1; t=t[:,::-1]   # y up
    bb=V.min(0),V.max(0); c=np.r_[(bb[0][:2]+bb[1][:2])/2,0]; out[k]=(V-c,N,t,c); print(k,len(V),len(t),'height',V[:,2].max().round(2),round(time.time()-T0,1),flush=True)
np.save('/tmp/word.npy',out,allow_pickle=True)
# file: header json length, header, then int16 positions (x100), int16 normals, uint16 indices per letter
import struct
hd=[];blob=b''
for k,(V,N,t,c) in out.items(): hd.append([k,len(V),len(t),*[round(float(x),3) for x in c[:2]]]); blob+=np.round(V*100).astype('<i2').tobytes()+np.round(N*32767).astype('<i2').tobytes()+t.astype('<u2').tobytes()+(b'' if len(t)%2==0 else b'\0\0')
h=json.dumps(hd,separators=(',',':')).encode(); h+=b' '*((4-len(h)%4)%4); open('/home/claude/work/dev/assets/word.bin','wb').write(struct.pack('<I',len(h))+h+blob); print('bytes',4+len(h)+len(blob))
# halo: the letters blurred three times, square root for smooth darks
M=60; W,H=int((263+2*M)*2),int((91+2*M)*2); m=np.zeros((H,W),np.uint8)
for P in G.values():
    q=np.zeros((H,W),np.uint8); f=lambda R:np.round((np.array(R.coords)+M)*2*16-8).astype(np.int32); cv2.fillPoly(q,[f(P.exterior)],255,cv2.LINE_AA,4); [cv2.fillPoly(q,[f(h)],0,cv2.LINE_AA,4) for h in P.interiors]; m=np.maximum(m,q)
m=m.astype(np.float32)/255; ch=[np.sqrt(cv2.GaussianBlur(m,(0,0),s*2)) for s in (4.5,13,32)]; im=np.dstack(ch); print('halo',W,H,[c.max().round(2) for c in ch]); cv2.imwrite('halo.png',np.round(im[:,:,::-1]*255).astype(np.uint8))
