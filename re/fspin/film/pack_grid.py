import sys; from pack import *
src=sys.argv[1]; tag=sys.argv[2]; q=int(sys.argv[3]) if len(sys.argv)>3 else 78; ro=sys.argv[4:] # what to redo
J=json.load(open(src+'_cam.json')); cr=json.load(open(src+'_crop.json')); pc=json.load(open(src+'_pcrop.json')); B=cleaned(src+'_base.exr'); G=[k for k in B if k!='_z']; h,w=B[G[0]].shape[:2]; tot={}
n=lambda c:[c[0]/w,c[1]/h,c[2]/w,c[3]/h]; old=json.load(open(OUT+tag+'.json')) if os.path.exists(OUT+tag+'.json') else {}
R=dict(stack=J.get("stack",0),K=J.get("K",56),zf=J.get("zf",3.35),pv=J["pv"],eye=J['eye'],ax=J['ax'],pitch=J['pitch'],design=J['design'][:2],plate=J['design'][2:],crop=n(cr),pcrop=n(pc),g={}); add=lambda k,z:tot.__setitem__(k,tot.get(k,0)+z)
V,T=split(B,G); Image.fromarray((np.clip(cv2.resize(T,(w//2,h//2),interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8)).save(OUT+tag+'_t.avif',quality=74,speed=3); add('t',os.path.getsize(OUT+tag+'_t.avif'))
for g in G: s,z=enc(V[g],f'{tag}_b{g}',q); R['g'][g]={'c':[round(float(x),4) for x in (WC[g] if g in WC else RED)],'b':s}; add('b',z)
gray=lambda a,g:(a/np.array(WC[g],np.float32)).mean(2) if g in WC else a[:,:,0]
for k,f,sc in(('w','white',.6),('g','g1',.6),('h','g2',1.)):
    X=cleaned(f'{src}_{f}.exr')
    for g in G:
        a=gray(np.maximum(X[g]-B[g][cr[1]:cr[3],cr[0]:cr[2]],0),g); a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA) if sc<1 else a; s,z=enc(a,f'{tag}_{k}{g}',q-6); R['g'][g][k]=s; add(k,z)
X=cleaned(src+'_paint.exr')
for g in G: s,z=enc(gray(np.maximum(X[g],0),g),f'{tag}_p{g}',q-8); R['g'][g]['p']=s; add('p',z)
wr=layers(src+'_wear.exr')['Combined'][:,:,0]; lo,hi=.55,1.15; Image.fromarray((np.clip((wr-lo)/(hi-lo),0,1)*255+.5).astype(np.uint8)).convert('RGB').save(OUT+tag+'_wr.avif',quality=70,speed=3,subsampling='4:2:0'); R['wr']=[lo,hi]; add('wr',os.path.getsize(OUT+tag+'_wr.avif'))
X=cleaned(src+'_fog.exr')
for g in G: a=cv2.resize(gray(np.maximum(X[g],0),g),(480,int(round(480*h/w))),interpolation=cv2.INTER_AREA); s,z=enc(a,f'{tag}_f{g}',70); R['g'][g]['f']=s; add('f',z)
import glob
fr=sorted(glob.glob(src+'_rim[0-9][0-9].exr'))
if fr:
    rc=json.load(open(src+'_rcrop.json')); A=[]
    for p in fr:
        X=cleaned(p); d={g:gray(np.maximum(X[g]-B[g][rc[1]:rc[3],rc[0]:rc[2]],0),g) for g in G}; A.append(np.stack([sum(d[f'L{j}'] for j in range(5)),d['D0']*.26+d['D1']*.12,d['K']*1.6+d['S']+d['B']*.42],-1))
    A=np.stack(A); s=[float(max(1e-3,np.percentile(A[...,c],99.9))) for c in range(3)]; e=np.clip(A/np.array(s,np.float32),0,1)**(1/2.2); nn=len(A); cx=min(6,nn); cy=-(-nn//cx); hh,ww=A.shape[1:3]; at=np.zeros((cy*hh,cx*ww,3),np.float32)
    for i in range(nn): at[(i//cx)*hh:(i//cx+1)*hh,(i%cx)*ww:(i%cx+1)*ww]=e[i]
    Image.fromarray((at*255+.5).astype(np.uint8)).save(OUT+tag+'_rim.avif',quality=74,speed=3,subsampling='4:4:4'); add('rim',os.path.getsize(OUT+tag+'_rim.avif')); R['rim']=dict(box=n(rc),n=nn,nx=cx,ny=cy,s=s)
D=disp(B['_z']); m=float(D.max()); Image.fromarray((D/m*255+.5).astype(np.uint8)).save(OUT+tag+'_d.png'); R['inv']=m; json.dump(R,open(OUT+tag+'.json','w')); print({k:round(v/1e3) for k,v in tot.items()},'KB, total',round(sum(tot.values())/1e6,2),'MB')
