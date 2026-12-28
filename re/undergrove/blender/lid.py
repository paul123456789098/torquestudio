# 202 end for a 355 ml sleek can: panel height field (normal map + mesh), stay-on tab as an implicit solid. units mm, lid plane = XZ, up = Y, mouth toward +X
import numpy as np, cv2, sys
from PIL import Image, ImageDraw, ImageFont
from skimage import measure
OUT='/home/claude/work/geo/'
RP=22.7; N=2048; S=2*RP*1.02; px=S/N
ax=(np.arange(N)+.5)*px-S/2; X,Z=np.meshgrid(ax,ax)          # row = z, col = x
R=np.hypot(X,Z)
sm=lambda e0,e1,x:(lambda t:t*t*(3-2*t))(np.clip((x-e0)/(e1-e0),0,1))
def sdf_mouth(x,z):    # rounded aperture, wide end outward
    cx=11.2; a=8.6; b=9.9
    u=(x-cx)/a; w=z/(b*(1+.10*(x-cx)/a)); r=(np.abs(u)**2.35+np.abs(w)**2.35)**(1/2.35); return (r-1)*a*.93
def sdf_deboss(x,z):   # recess that holds tab and mouth
    t=np.clip((x+15.5)/(27.5),0,1); hw=7.6+4.1*sm(.28,.8,t); xx=np.clip(x,-9.0,8.6); d=np.hypot(x-xx,np.maximum(np.abs(z)-0,0)); return d-hw
dm=sdf_mouth(X,Z); dd=sdf_deboss(X,Z)
H=np.zeros_like(X)
H-=.42*sm(.55,-.55,dd)                                         # recess
H+=.16*np.exp(-((dd-.9)/.55)**2)                               # rolled lip of the recess
H-=.085*np.exp(-((dm)/.10)**2)                                 # score line
H+=.13*np.exp(-((dm+1.25)/.55)**2)*(dm<0)                      # bead inside the mouth panel
H-=.05*np.exp(-((dm-.55)/.12)**2)                              # anti-fracture score
H+=.95*sm(2.25,1.55,np.hypot(X,Z))-.22*np.exp(-(np.hypot(X,Z)/.75)**2)   # rivet
well=np.hypot((X+13.6)/5.4,Z/5.0); H-=.55*sm(1.05,.25,well)    # finger well
for s in(-1,1): H+=.20*np.exp(-((np.hypot(np.maximum(np.abs(X+1.5)-6,0),Z-s*14.6))/.62)**2)   # two stiffening beads
H*=sm(RP,RP-.9,R)*1.0
H+=.10*np.exp(-((R-(RP-1.3))/.45)**2)
# embossed line of type around the rim
F='/home/claude/work/geo/SportingFix.ttf'
import os
if not os.path.exists(F):
    from fontTools.ttLib import TTFont
    t=TTFont('/home/claude/torquestudio/pmedia/58769ff0b56b.woff2'); t.flavor=None; t.save(F)
SS=1; txt=Image.new('L',(N,N),0); f=ImageFont.truetype(F,int(2.05/px)); rr=18.55/px
def arc_text(s,a0,step,inward=False):
    a=a0
    for ch in s:
        w=f.getlength(ch); da=(w+.28/px)/rr
        im=Image.new('L',(int(w)+40,int(4/px)),0); ImageDraw.Draw(im).text((20,8),ch,font=f,fill=255)
        ang=a+(da/2 if not inward else -da/2); r=im.rotate(-np.degrees(ang) if not inward else -np.degrees(ang)+180,expand=True,resample=Image.BICUBIC)
        cx=N/2+np.sin(ang)*rr; cy=N/2-np.cos(ang)*rr; txt.paste(255,(int(cx-r.width/2),int(cy-r.height/2)),r)
        a+=da if not inward else -da
    return a
arc_text('UNDERGROVE',-.62,0); arc_text('BREWED 21 DAYS',np.pi+.62,0,True)
T=cv2.GaussianBlur(np.asarray(txt).astype(np.float32)/255,(0,0),2.2); T*=(dd>1.0); H+=.11*T
rng=np.random.default_rng(3)
# rolled-sheet grain, only in the normals: fine lines along z
g=cv2.GaussianBlur(rng.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=.7,sigmaY=60); g/=g.std()
gx,gz=np.gradient(H+.0016*g*0,px,axis=1),np.gradient(H,px,axis=0)
gx=gx+.012*g; n=np.stack([-gx,np.ones_like(gx),-gz],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
nm=((n*.5+.5)*255+.5).astype(np.uint8); cv2.imwrite(OUT+'lid_nrm.png',nm[:,:,::-1])
np.save(OUT+'lid_h.npy',H.astype(np.float32)); np.save(OUT+'lid_dm.npy',dm.astype(np.float32))
# panel mesh on a 0.33 mm grid, finer height sampled from H
def panel(open_):
    st=.34; m=int(2*RP/st)+3; a=(np.arange(m)-(m-1)/2)*st; gx,gz=np.meshgrid(a,a); r=np.hypot(gx,gz); k=np.where(r>RP,RP/np.maximum(r,1e-6),1); vx=gx*k; vz=gz*k
    d=sdf_mouth(vx,vz); inside=(d<0)
    ix=np.clip((vx+S/2)/px-.5,0,N-1); iz=np.clip((vz+S/2)/px-.5,0,N-1); h=cv2.remap(H.astype(np.float32),ix.astype(np.float32),iz.astype(np.float32),cv2.INTER_LINEAR)
    idx=np.arange(m*m).reshape(m,m); q=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4)
    ok=(r[:-1,:-1]<RP+st*.98)&(r[1:,1:]<RP+st*.98)&(r[1:,:-1]<RP+st*.98)&(r[:-1,1:]<RP+st*.98); q=q[ok.ravel()]
    co=np.stack([vx,h,vz],-1).reshape(-1,3)
    if open_:
        # pull the vertices next to the score onto it, drop what is inside
        gxd=np.gradient(d,st,axis=1); gzd=np.gradient(d,st,axis=0); near=np.abs(d)<st*.75; ln=np.sqrt(gxd**2+gzd**2)+1e-6
        co=co.reshape(m,m,3); co[...,0]=np.where(near,co[...,0]-d*gxd/ln,co[...,0]); co[...,2]=np.where(near,co[...,2]-d*gzd/ln,co[...,2]); d2=np.where(near,0,d); co=co.reshape(-1,3)
        keep=(d2.ravel()[q]>=0).all(1); q=q[keep]
    used=np.unique(q); mp=-np.ones(m*m,int); mp[used]=np.arange(len(used)); return co[used],np.concatenate([mp[q][:,[0,1,2]],mp[q][:,[0,2,3]]])
def save(name,co,tri,nrm=None): np.savez(OUT+name+'.npz',co=np.asarray(co,np.float32),tri=np.asarray(tri,np.int32),**({} if nrm is None else dict(nrm=np.asarray(nrm,np.float32)))); print(name,len(co),len(tri))
save('panel_closed',*panel(False)); save('panel_open',*panel(True))
# tab: implicit solid. x from -17.0 (finger end) to +8.6 (nose)
st=.085; gx=np.arange(-17.8,9.4,st); gz=np.arange(-8.9,8.9,st); gy=np.arange(-.3,2.0,st); A,B,C=np.meshgrid(gx,gz,gy,indexing='ij')
t=np.clip((A+17)/25.6,0,1); hw=6.35+1.55*sm(.35,.85,t); xx=np.clip(A,-17+6.35,8.6-7.7); d=np.hypot(A-xx,B)-hw                 # outline, negative inside
hole=np.hypot(np.maximum(np.abs(A+10.6)-1.7,0),B)-3.55                                                                       # finger hole
lance=np.abs(np.hypot(A,B)-3.9)-.24; lance=np.maximum(lance,A-1.2)                                                             # cut around the rivet
rim=np.hypot(d+.72,(C-.78))-.70                                                                                              # rolled edge, a torus along the outline
rimh=np.hypot(hole-.62,(C-.78))-.60
web=np.maximum(np.abs(C-.62)-.13,np.maximum(d+.5,-(hole-.4)))
bridge=np.maximum(np.maximum(np.abs(C-(.62-.18*sm(4.4,3.2,np.hypot(A,B))))-.13,np.hypot(A,B)-4.6),d+.5)
bead=np.hypot(np.hypot(np.maximum(np.abs(B)-2.2,0),A+4.9)-.0,(C-.72))-.42
smin=lambda a,b,k:(lambda h:b*(1-h)+a*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
F_=smin(smin(rim,web,.32),smin(rimh,bridge,.2),.25); F_=smin(F_,bead,.3); F_=np.maximum(F_,-(np.maximum(lance,-(C+1)))*1.0) if False else np.where(lance<0,np.maximum(F_,-lance),F_)
button=np.maximum(np.hypot(A,B)-1.95,np.abs(C-.55)-.62); button=np.maximum(button,-(np.hypot(np.hypot(A,B),C-2.0)-1.05)); F_=np.minimum(F_,button)
v,f,nn,_=measure.marching_cubes(F_,0.0,spacing=(st,st,st)); v+=np.array([gx[0],gz[0],gy[0]]); v=v[:,[0,2,1]]; f=f[:,[0,2,1]] if False else f
# orientation check: outward normals
e=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); vol=(v[f[:,0]]*e).sum()/6; print('tab volume',vol)
if vol<0: f=f[:,[0,2,1]]
save('tab',v,f)
