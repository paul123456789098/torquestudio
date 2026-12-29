# the motion of the casting shot for the page: where the ground and the rising leaf stand in every frame, so that two frames can be brought together without a double picture
import json,math,os,sys,numpy as np,cv2
B='/home/claude/film/'; t=json.load(open(B+'todo/30_cast.json')); A0=dict(x.split('=') for x in t['args'].split()); W,H=t['w'],t['h']; Fr={int(f[0]):{**A0,**f[1]} for f in t['frames']}
L=np.load(B+'data/leaf2.npz'); h=float(L['h']); phi=L['phi'].astype(np.float32)/16000; x0,y0=float(L['x0']),float(L['y0']); ny,nx=phi.shape
ins=(phi>0).astype(np.uint8); sd=(cv2.distanceTransform(ins,cv2.DIST_L2,5)-cv2.distanceTransform(1-ins,cv2.DIST_L2,5))*h
R=lambda a,ax:(lambda c,s:np.array([[c,-s,0],[s,c,0],[0,0,1]] if ax=='Z' else [[1,0,0],[0,c,-s],[0,s,c]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
def cam(a):
    g=lambda k,d:float(a.get(k,d)); ds=g('dist',30); ce,ca=math.radians(g('ce',27)),math.radians(g('ca',-10)); Lk=np.array((g('lx',-2.2),g('ly',-.2),g('lz',0))); loc=Lk+ds*np.array((math.sin(ca)*math.cos(ce),-math.cos(ca)*math.cos(ce),math.sin(ce))); z=(loc-Lk)/np.linalg.norm(loc-Lk); x=np.cross((0,0,1),z); x/=np.linalg.norm(x); y=np.cross(z,x); f=g('mm',62)/36; r=np.stack([-.5*z+f*x,-.5*z-f*W/H*y,-z]); return np.concatenate([r,-(r@loc)[:,None]],1)
def obj(a):
    g=lambda k,d:float(a.get(k,d)); lf=g('lift',0); M=np.eye(4)
    if lf>0: PV=np.array((.55,-1.2,-.3)); r=R(g('spin',14)*lf,'Z')@R(g('tilt',58)*lf,'X'); M[:3,:3]=r; M[:3,3]=PV+np.array((g('mx',.9)*lf,g('my',-.4)*lf,g('up',4.6)*lf))-r@PV
    return M
C=[cam(Fr[i]) for i in range(len(Fr))]; G=[c[:,[0,1,3]] for c in C]; G=[q/q[2]@np.array((0,0,1.)) if 0 else q/q[2,2] for q in G]; I0=34; M=[C[i]@obj(Fr[i]) for i in range(I0,len(Fr))]; O=[obj(Fr[i]) for i in range(I0,len(Fr))]; M=[m/m[2,3] for m in M]
# a net over the leaf
st=.24; gx=np.arange(x0,x0+(nx-1)*h+st,st); gy=np.arange(y0,y0+(ny-1)*h+st,st); sm=lambda x,y:cv2.remap(sd.astype(np.float32),((x-x0)/h).astype(np.float32),((y-y0)/h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
X,Y=np.meshgrid(gx,gy); S=sm(X,Y); q=np.maximum.reduce([S[:-1,:-1],S[1:,:-1],S[:-1,1:],S[1:,1:]])>-.62; use=np.zeros(S.shape,bool); use[:-1,:-1]|=q; use[1:,:-1]|=q; use[:-1,1:]|=q; use[1:,1:]|=q; idx=-np.ones(S.shape,int); idx[use]=np.arange(use.sum()); a,b=np.nonzero(q); T=np.stack([idx[a,b],idx[a,b+1],idx[a+1,b],idx[a,b+1],idx[a+1,b+1],idx[a+1,b]],-1).ravel()
V=np.stack([X[use],Y[use]],-1); print('net',len(V),'points',len(T)//3,'triangles')
# the outline as a small picture in the plane of the leaf: 8 bits of distance, half a unit each way
ms=144; bx=(gx[0],gy[0],gx[-1],gy[-1]); mx,my=np.meshgrid(np.linspace(bx[0],bx[2],ms),np.linspace(bx[1],bx[3],ms)); D=np.clip(sm(mx,my)/.62*.5+.5,0,1); cv2.imwrite('/tmp/leafmask.png',(D*255+.5).astype(np.uint8)); ok,pb=cv2.imencode('.png',(D*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,9])
import base64
tri=V[T]; out=dict(i0=I0,g=[[float(f'{v:.7g}') for v in q.ravel()] for q in G],m=[[float(f'{v:.7g}') for v in q.ravel()] for q in M],q=[[float(f'{v:.6g}') for v in o[2]] for o in O],n=len(T),v=base64.b64encode((np.clip(tri/9.,-1,1)*32767).round().astype('<i2').tobytes()).decode(),ms=ms,b=[round(float(v),4) for v in bx],z=-.03,p=base64.b64encode((D*255+.5).astype(np.uint8).tobytes()).decode())
json.dump(out,open('/home/claude/w2/media/castgeo.json','w'),separators=(',',':')); print(len(json.dumps(out))//1024,'KB')
# check: draw the outline over the frames
def chk(i,src):
    im=cv2.imread(src); hh,ww=im.shape[:2]; c=cv2.findContours(ins,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; m=C[i]@obj(Fr[i])
    for q in c:
        p=np.concatenate([q[:,0,:]*h+(x0,y0),np.full((len(q),1),-.03),np.ones((len(q),1))],1)@m.T; p=p[:,:2]/p[:,2:]*(ww,hh); cv2.polylines(im,[p.round().astype(np.int32).reshape(-1,1,2)],True,(0,255,0),1)
    return im
import glob; o=[]
for i in (34,36,38,40,44,48):
    f=f'/tmp/gr_cast/{i:03d}_1920.png'
    if os.path.exists(f): o.append(cv2.resize(chk(i,f),(960,525)))
if len(o)==6 and 'check' in sys.argv: cv2.imwrite('/tmp/v.jpg',np.vstack([np.hstack(o[k:k+2]) for k in (0,2,4)]),[1,88])
