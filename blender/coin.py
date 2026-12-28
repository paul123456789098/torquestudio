"""The Spiko coin, 1 unit = radius. Face +Z, movement side -Z."""
import numpy as np, math, geo, logo
T=.13; ZF=.098; OPEN=.885          # half thickness, field height, movement opening radius
SEXT=['PUT','YOUR','CASH','TO','WORK','SPIKO']; NQ=24   # edge lettering between 24 quill caps
def zfield(r): return ZF+.005*(1-min(r/.9,1)**2)

def field(r1=.9):
    a=geo.Mesh(); geo.disc_grid(.0005,r1,zfield,60,360,a); v,f,n=a.get()
    w=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])[:,2]<0; f[w]=f[w][:,::-1]; n[w]=n[w][:,::-1]; m=geo.Mesh(); m.add(v,f,n); return m
def rim_front():
    """silver inner lip with the bead channel, then the blued ring"""
    a=geo.Mesh(); geo.revolve(a,[(.957,.128),(.936,.128),(.930,.100),(.8995,ZF)],[0,.004,.004,0],720)
    return a
def beads(N=365,r=.9155):
    m=geo.Mesh()
    for i in range(N): t=np.pi/2-2*np.pi*i/N; geo.dome(m,(r*math.cos(t),r*math.sin(t),.0985),.0064,.0075,4,10)
    return m
def ring_blue():
    """blued ring: front chamfer, reeded edge in two rows, back chamfer"""
    m=geo.Mesh(); geo.revolve(m,[(.9965,.102),(.9965,.121),(.984,.130),(.957,.130),(.957,.120)],[0,.004,.004,.0025,0],960)
    geo.revolve(m,[(OPEN,-.112),(OPEN,-.124),(.893,-.130),(.984,-.130),(.9965,-.121),(.9965,-.102)],[0,.002,.003,.004,.004,0],960)
    for z0,z1 in ((.034,.104),(-.104,-.034)): reeds(m,z0,z1)
    return m
def reeds(m,z0,z1,N=240,R=1.0,d=.0125,k=10,g=.0065):
    """rounded lands with V grooves, tapering out at both ends"""
    t=np.arange(N*k)/(N*k)*2*np.pi; u=(np.arange(N*k)%k)/k
    w=np.abs(u-.5)*2; dep=np.where(w<.62,0,((w-.62)/.38)**1.0); land=1-.10*(w**2)
    r_full=R-d*(.0+dep*.92+.06*(1-land)); r_end=np.full(N*k,R-d)
    zs=np.array([z0,z0+g*.35,z0+g,z0+g*1.7,z1-g*1.7,z1-g,z1-g*.35,z1]); pr=np.array([0,.55,.92,1,1,.92,.55,0])
    L=[]; 
    for z,p in zip(zs,pr): r=r_end+(r_full-r_end)*p; L.append(np.stack([r*np.cos(t),r*np.sin(t),np.full(len(t),z)],1))
    G=np.array(L); dt=np.roll(G,-1,1)-np.roll(G,1,1); dz=np.gradient(G,axis=0); n=np.cross(dt,dz); n/=np.linalg.norm(n,axis=2,keepdims=True)
    for a in range(len(zs)-1): geo.strip(m,G[a],G[a+1],n[a],n[a+1])
def band():
    m=geo.Mesh(); geo.revolve(m,[(.9875,-.036),(.9875,.036)],0,960); 
    for s in (1,-1):
        pass
    return m
def caps(N=NQ):
    """flush blued caps on the band: the closed quills"""
    m=geo.Mesh()
    for i in range(N):
        d=geo.Mesh(); geo.dome(d,(0,0,0),.0185,.0062,5,28); v,f,n=d.get(); t=2*np.pi*i/N; c,s=math.cos(t),math.sin(t)
        M=np.array([[0,0,1],[1,0,0],[0,1,0]]).T; Rz=np.array([[c,-s,0],[s,c,0],[0,0,1]]); A=Rz@np.array([[0,0,1],[1,0,0],[0,1,0]]); m.add(v@A.T+np.array([c,s,0])*.9868,f,n@A.T)
    return m
def porcupine(z=None,dx=0.,ped=.010,slope=.62):
    m=geo.Mesh()
    for P,J in logo.porcupine(): geo.chisel(m,P+np.array([dx,0]),J,(ZF if z is None else z),ped+.004,slope)
    return m
def face_map(path,shapes,N=2048,rout=.9):
    """R: tight contact shade, G: relief coverage (used to mirror the relief in the field), row 0 is y=+1"""
    import cv2; from scipy.ndimage import distance_transform_edt as edt
    im=np.zeros((N,N),np.uint8)
    for P in shapes: cv2.fillPoly(im,[((P*[1,-1]*.5+.5)*N*16).astype(np.int32)],255,cv2.LINE_AA,4)
    out=edt(im<128)*2/N; a=1-.60*np.exp(-out/.008)-.16*np.exp(-out/.045)
    y,x=np.mgrid[0:N,0:N]; r=np.hypot((x+.5)/N*2-1,(y+.5)/N*2-1); a*=1-.45*np.exp(-np.maximum(rout-r,0)/.010); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2)
    g=cv2.GaussianBlur(im,(0,0),1.6); cv2.imwrite(path,np.stack([np.zeros_like(g),g,(np.clip(a,0,1)*255).astype(np.uint8)],2))
def star_shapes(r=.745,R=.122): return [geo.star(r*math.cos(np.pi/2-i*np.pi/6),r*math.sin(np.pi/2-i*np.pi/6),R)[0] for i in range(12)]
def stars(r=.745,R=.122):
    m=geo.Mesh()
    for i in range(12): a=np.pi/2-i*np.pi/6; P,C=geo.star(r*math.cos(a),r*math.sin(a),R); geo.chisel(m,P,C,ZF-.002,.012,.62,step=.01)
    return m
