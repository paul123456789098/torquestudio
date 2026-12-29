"""the wheel on the car and the brake without it. pack_wheel.py <src wh> <src wb> <tag> [q]"""
import sys,glob; import pack_still as PS; from pack_still import *
A,Bs,tag=sys.argv[1:4]; q=int(sys.argv[4]) if len(sys.argv)>4 else 74; PS.tag=tag
J=json.load(open(A+'_cam.json')); C=json.load(open(A+'_crops.json')); BJ=json.load(open(Bs+'_bcam.json')); G0=('W','R','B','P','H')
R=dict(pvw=J['pvw'],pv=J['pv'],design=J['design'][:2],plate=J['design'][2:],zf=J['zf'],K=J['K'],far=J['far'],crop=C['tyre'],rim=dict(box=C['rim']),lay={})
g3=lambda X,g:np.maximum(X[g],0) if g in X else 0
B=cleaned(A+'_base.exr'); G=[k for k in B if k in G0]; h,w=B[G[0]].shape[:2]; R['lay']['b']=layer(B,G,'b',q); D=disp2(B['_z'],480); m=float(D.max()); png(D/m,tag+'_d'); R['inv']=m
# rubber: light on white, soft gloss, sharp gloss; black behind it taken away
c=C['tyre']; bx=[int(round(c[0]*w)),int(round(c[1]*h)),int(round(c[2]*w)),int(round(c[3]*h))]; gray=lambda a,g:(a/np.array(COL.get(g,(1,1,1)),np.float32)).mean(2) if g!='R' else a[:,:,0]
R['ty']={}
for k,f,sc in(('w','white',.55),('g','g1',.55),('h','g2',.9)):
    X=cleaned(f'{A}_{f}.exr'); hh,ww=X[G[0]].shape[:2]; R['ty'][k]=dict(w=int(ww*sc),h=int(hh*sc),g={},nt=1)
    for g in('W','R','B','H'):
        if g not in X: continue
        a=np.maximum(X[g]-np.maximum(B[g][bx[1]:bx[1]+hh,bx[0]:bx[0]+ww],0),0); a=a.max(2) if g=='H' else gray(a,g); a=cv2.resize(a,(int(ww*sc),int(hh*sc)),interpolation=cv2.INTER_AREA)
        if np.percentile(a,99.8)<.001: continue
        s,z=enc(a,f'{tag}_{k}{g}',q-4); add(k,z); R['ty'][k]['g'][g]=dict(c=[1.,.022,.010] if g=='R' else ([1.,.2,.035] if g=='H' else [1.,1.,1.]),s=s,t=0)
def atlas(pat,name,chan,qq,tq,nx=6):
    """frames of a turning part: three lamps in the three channels, and beside it their colour, small"""
    fr=sorted(glob.glob(pat)); F=[];T=[]
    for p in fr:
        X=cleaned(p); ch=[sum(g3(X,g)*k for g,k in c.items()) for c in chan]; t=ch[0]; s=cv2.GaussianBlur(t,(0,0),.8); mm=s.max(2,keepdims=True); e=.02*float(np.percentile(mm,99)); T.append((s+e)/(mm+e)); F.append(np.stack([a.max(2) for a in ch],-1))
    F=np.stack(F); s=[float(max(1e-3,np.percentile(F[...,c],99.93))) for c in range(3)]; e=np.clip(F/np.array(s,np.float32),0,1)**(1/2.2); n=len(F); cx=min(nx,n); cy=-(-n//cx); hh,ww=F.shape[1:3]; at=np.zeros((cy*hh,cx*ww,3),np.float32); tw,th=ww//3,hh//3; tt=np.ones((cy*th,cx*tw,3),np.float32)
    for i in range(n): a,b=i//cx,i%cx; at[a*hh:(a+1)*hh,b*ww:(b+1)*ww]=e[i]; tt[a*th:(a+1)*th,b*tw:(b+1)*tw]=cv2.resize(T[i],(tw,th),interpolation=cv2.INTER_AREA)
    Image.fromarray((at*255+.5).astype(np.uint8)).save(OUT+f'{tag}_{name}.avif',quality=qq,speed=3,subsampling='4:4:4'); add(name,os.path.getsize(OUT+f'{tag}_{name}.avif')); add(name,sv(tt,f'{tag}_{name}t',tq,True)); return dict(n=n,nx=cx,ny=cy,s=[round(x,5) for x in s],w=ww,h=hh)
CH=[dict(W=1.,B=.9,P=.3),dict(R=1.),dict(H=1.)]
R['rim'].update(atlas(A+'_rim[0-9][0-9].exr','rim',CH,70,70)); ho=layers(A+'_hole.exr')['Combined'][:,:,0]; add('rim',sv(ho,tag+'_hole',70))
X=cleaned(A+'_air.exr'); X={g:cv2.resize(X[g],(480,int(round(480*X[g].shape[0]/X[g].shape[1]))),interpolation=cv2.INTER_AREA) for g in X if g!='_z'}; R['lay']['f']=layer(X,[g for g in X if g in G0],'f',72,2e-5,ts=1.)
# the brake
L=cleaned(Bs+'_bbase.exr'); GB=[k for k in L if k!='_z']; R['lay']['k']=layer(L,GB,'k',q); D=disp2(L['_z'],480); m=float(D.max()); png(D/m,tag+'_kd'); R['kinv']=m; X=cleaned(Bs+'_bair.exr'); X={g:cv2.resize(X[g],(400,int(round(400*X[g].shape[0]/X[g].shape[1]))),interpolation=cv2.INTER_AREA) for g in X if g!='_z'}; R['lay']['e']=layer(X,list(X),'e',72,2e-5,ts=1.)
if os.path.exists(Bs+'_bwide.exr'):      # the whole view once the wheel is gone: picture, depth, mist
    L=cleaned(Bs+'_bwide.exr'); R['lay']['n']=layer(L,[k for k in L if k in G0],'n',q); D=disp2(L['_z'],480); m=float(D.max()); png(D/m,tag+'_nd'); R['ninv']=m
    X=cleaned(Bs+'_bairw.exr'); X={g:cv2.resize(X[g],(480,int(round(480*X[g].shape[0]/X[g].shape[1]))),interpolation=cv2.INTER_AREA) for g in X if g!='_z'}; R['lay']['m']=layer(X,[g for g in X if g in G0],'m',72,2e-5,ts=1.)
mk=layers(Bs+'_bmask.exr')['Combined'][:,:,0]; u=(mk>.5).astype(np.uint8); u=cv2.morphologyEx(np.pad(u,40),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); f=u.copy(); fm=np.zeros((f.shape[0]+2,f.shape[1]+2),np.uint8); cv2.floodFill(f,fm,(0,0),2); full=(f!=2).astype(np.float32)[40:-40,40:-40]; mk=np.maximum(mk,cv2.erode(full,np.ones((3,3)))); add('km',sv(mk,tag+'_km',75))
R['brk']=dict(win=BJ['win'],box=BJ['disc']); R['brk'].update(atlas(Bs+'_bfr[0-9][0-9].exr','kf',CH,68,70,4))
json.dump(R,open(OUT+tag+'.json','w')); print({k:round(v/1e3) for k,v in tot.items()},'KB, total',round(sum(tot.values())/1e6,2),'MB')
