"""schematic of the night takes with the page's text over them: python3.13 t/comp.py out.jpg  (needs mathutils from bpy)"""
import sys,json,math,numpy as np,cv2
import bpy; src=open("/home/claude/film/bl/film.py").read(); from mathutils import Vector,Matrix
ns=dict(np=np,math=math,Vector=Vector,Matrix=Matrix); 
def grab(name,kind='def'):
    i=src.index(('def %s('%name) if kind=='def' else name+'=['); j=i
    if kind=='def':
        L=src[i:].split('\n'); o=[L[0]]
        for l in L[1:]:
            if l and not l.startswith((' ','\t')): break
            o.append(l)
        return '\n'.join(o)
    d=0
    for k in range(i,len(src)):
        d+=src[k]=='['; d-=src[k]==']'
        if d==0 and src[k]==']': return src[i:k+1]
P2=open(sys.argv[2]).read() if len(sys.argv)>2 else ''
exec(grab('cr'),ns); exec(grab('PUSH','l'),ns); exec(grab('SHC','l'),ns); exec(P2,ns); cr=ns['cr']
def camera(P,u):
    g=lambda k:cr([(p[0],p[k]) for p in P],u); loc,at=Vector(g(1)),Vector(g(2)); q=(at-loc).to_track_quat('-Z','Y').to_matrix(); B=np.array(q); mm=float(g(3)[0]); sh=g(6); return dict(R=B[:,0],U=B[:,1],F=-B[:,2],C=np.array(loc),f=mm/36.,cx=.5-sh[0],cy=.5-sh[1]*16/9)
def proj(c,P): d=np.asarray(P)-c['C']; x,y,z=d@c['R'],d@c['U'],d@c['F']; return np.stack([c['cx']+c['f']*x/z,c['cy']+c['f']*16/9*y/z],-1),z
import importlib.util
f=np.load('/home/claude/film/geo/block.npz'); un=lambda b:b[0].astype(np.int32)|(b[1].astype(np.int32)<<8); w=lambda a:((a+32768)%65536-32768); V=np.stack([w(np.cumsum(un(f[k]).astype(np.int64))) for k in 'xyz'],1).astype(np.float32)/2048; V[:,2]=np.where(V[:,2]<-.5,V[:,2]+32,V[:,2]); V=V[::97]
bk=np.array([[x,y,z] for x in np.linspace(-10.7,10.7,60) for y in (-7.7,) for z in (0,3.62)]+[[x,-7.7+t,3.62] for x in (-10.7,10.7) for t in np.linspace(0,15,30)]); a=np.linspace(0,2*np.pi,400); ring=np.stack([10.6*np.cos(a),np.full(400,22.),11.4+10.6*np.sin(a)],1)
VW,VH,f_=1512,827,max(1512,827*16/9)*1.03/1512; W,H=504,276; k=W/VW
def frame(P,u,Y,label):
    c=camera(P,u); I=np.full((H,W,3),(40,22,10),np.uint8); fw=1512*f_; fh=fw*9/16
    def px(q): return np.stack([VW/2+(q[:,0]-.5)*fw,VH/2-(q[:,1]-.5)*fh],1)*k
    q,z=proj(c,V); d=px(q); o=np.argsort(-z); g=(np.clip((z.max()-z)/(z.max()-z.min()),0,1)*150+60)
    for i in o:
        if z[i]>1 and 0<=d[i,0]<W and 0<=d[i,1]<H: cv2.circle(I,(int(d[i,0]),int(d[i,1])),1,(int(g[i]*.5),int(g[i]*.7),int(g[i]*.85)),-1)
    r,zr=proj(c,ring); t=max(1,int(round(.6*c['f']/zr.mean()*fw*k))); m=np.zeros((H,W),np.uint8); cv2.polylines(m,[px(r).astype(np.int32)],True,255,t+1); occ=np.zeros((H,W),np.uint8); dd=d[z>1].astype(int); ok=(dd[:,0]>=0)&(dd[:,0]<W)&(dd[:,1]>=0)&(dd[:,1]<H); occ[dd[ok,1],dd[ok,0]]=255; occ=cv2.morphologyEx(occ,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); I[(m>0)&(occ==0)]=(255,240,200)
    b,_=proj(c,bk); 
    for x,y in px(b): cv2.circle(I,(int(x),int(y)),1,(200,110,80),-1)
    # the page's text: (centre in screens, half height, left, right) in design px
    vh=VH; T=[('hero',.5*vh-170*f_,.5*vh+290*f_,88,608)]; T=[(88,608,.5*vh-262*f_,.5*vh+250*f_),(88,690,1.59*vh-110*f_,1.59*vh+110*f_),(88,536,(2.18+.48)*vh-190*f_,(2.18+.48)*vh+170*f_),(88,536,(3.14+.48)*vh-150*f_,(3.14+.48)*vh+150*f_),(88,536,(4.10+.55)*vh-150*f_,(4.10+.55)*vh+160*f_)]
    for x0,x1,y0,y1 in T: cv2.rectangle(I,(int(x0*f_*k),int((y0-Y*vh)*k)),(int(x1*f_*k),int((y1-Y*vh)*k)),(120,255,120),1)
    cv2.putText(I,label,(6,H-8),0,.42,(255,255,255),1); return I
F=[]
for u in (0,.25,.5,.62,.75,.85,.93,1.): F.append(frame(ns['PUSH'],u,u*1.2,'push %.2f Y%.2f'%(u,u*1.2)))
for u in (.04,.1,.18,.28,.4,.55,.7,.85,1.): F.append(frame(ns['SHC'],u,1.2+u*3.0,'sheets %.2f Y%.2f'%(u,1.2+u*3)))
while len(F)%4: F.append(np.zeros_like(F[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(F[i:i+4]) for i in range(0,len(F),4)]),[1,88])
