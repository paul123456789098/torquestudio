"""the lane from above. pack_lane.py <src strip> <src reel or -> <tag> [q]"""
import sys,glob; import pack_still as PS; from pack_still import *
A,Rl,tag=sys.argv[1:4]; q=int(sys.argv[4]) if len(sys.argv)>4 else 64; PS.tag=tag
J=json.load(open(A+'_s.json')); R=dict(tilt=J['tilt'],strip=J['strip'],rows=J['rows'],cards=J['cards'],card=J['card'],ccrop=J['ccrop'],pcrop=J['pcrop'])
C3=dict(W=[.93,.965,1.],R=[1.,.022,.010],K=[.88,.93,1.],L=None)
def greys(p,name,G,qq,sc=1.,dn=True):
    """no shared colour here: stone and water are grey, lamps bring their own"""
    X=cleaned(p); o={}
    for g in G:
        a=np.maximum(X[g],0); 
        if g=='R': v=a[:,:,0]; c=C3['R']
        elif g=='L': r=a[:,:,0]-a[:,:,1]*1.02; wv=a[:,:,1]; o['LR']=(np.maximum(r,0),[1.,.012,.004]); v=wv; c=[.95,.98,1.]; g='LW'
        else: c=C3[g]; v=(a/np.array(c,np.float32)).mean(2)
        o[g]=(v,c)
    D={}
    for g,(v,c) in o.items():
        v=cv2.resize(v,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA) if sc<1 else v
        if np.percentile(v,99.9)<2e-3: continue
        s,z=enc(v,f'{tag}_{name}{g}',qq,99.97); add(name,z); D[g]=dict(c=c,s=s); D[g]['wh']=[v.shape[1],v.shape[0]]
    return D
R['b']=greys(A+'_base.exr','b',('W','R','K','L'),q); R['p']=greys(A+'_paint.exr','p',('W','R','K'),q-6,.8)
wr=layers(A+'_wear.exr')['Combined'][:,:,0]; lo,hi=.55,1.15; add('wr',sv(cv2.resize((wr-lo)/(hi-lo),None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA),tag+'_wr',62)); R['wr']=[lo,hi]
R['cf']=greys(A+'_foil.exr','cf',('W','R','K','L'),70); R['cw']=greys(A+'_cw.exr','cw',('W','R','K','L'),62,.5); R['cg']=greys(A+'_cg.exr','cg',('W','R','K','L'),66,.75); add('cm',sv(layers(A+'_cmask.exr')['Combined'][:,:,0],tag+'_cm',78))
if Rl!='-':
    r=json.load(open(Rl+'_r.json'))['reel']; R['reel']=r; R['ty']={}
    for k,f,sc in(('w','_tw',.55),('g','_tg',.55),('h','_th',.9)):
        X=cleaned(Rl+f+'.exr'); hh,ww=X['W'].shape[:2]; R['ty'][k]=dict(w=int(ww*sc),h=int(hh*sc),g={},nt=1)
        for g in('W','R','K','L'):
            a=np.maximum(X[g],0); a=a[:,:,0] if g in('R','L') else (a/np.array(C3[g],np.float32)).mean(2); a=cv2.resize(a,(int(ww*sc),int(hh*sc)),interpolation=cv2.INTER_AREA)
            if np.percentile(a,99.8)<.001: continue
            s,z=enc(a,f'{tag}_{k}{g}',68); add(k,z); R['ty'][k]['g'][g]=dict(c=[1.,.022,.010] if g in('R','L') else [1.,1.,1.],s=s,t=0)
    def ratio(a,b,name,sc,qq=70):
        A_,B_=cleaned(a),cleaned(b); o=[]
        for g in('W','R','K'): x=np.maximum(A_[g].max(2),0); y=np.maximum(B_[g].max(2),1e-5); o.append(np.clip(x/float(np.median(y)),0,1))
        t=np.stack(o,-1); t=cv2.resize(t,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); add(name,sv(t,f'{tag}_{name}',qq,True)); return [t.shape[1],t.shape[0]]
    R['sh']=ratio(Rl+'_tsh.exr',Rl+'_tno.exr','sh',.35)
    fr=sorted(glob.glob(Rl+'_rim[0-9][0-9].exr')); F=[];T=[]
    for p in fr: X=cleaned(p); w0=np.maximum(X['W']+X['K']*.25,0); s=cv2.GaussianBlur(w0,(0,0),.8); mm=s.max(2,keepdims=True); e=.02*float(np.percentile(mm,99)); T.append((s+e)/(mm+e)); F.append(np.stack([w0.max(2),X['R'].max(2),X['L'].max(2)],-1))
    F=np.stack(F); s=[float(max(1e-3,np.percentile(F[...,c],99.93))) for c in range(3)]; e=np.clip(F/np.array(s,np.float32),0,1)**(1/2.2); n=len(F); cx=min(3,n); cy=-(-n//cx); hh,ww=F.shape[1:3]; at=np.zeros((cy*hh,cx*ww,3),np.float32); tw,th=ww//3,hh//3; tt=np.ones((cy*th,cx*tw,3),np.float32)
    for i in range(n): a,b=i//cx,i%cx; at[a*hh:(a+1)*hh,b*ww:(b+1)*ww]=e[i]; tt[a*th:(a+1)*th,b*tw:(b+1)*tw]=cv2.resize(T[i],(tw,th),interpolation=cv2.INTER_AREA)
    add('rim',sv(at,tag+'_rim',68,True)); add('rim',sv(tt,tag+'_rimt',66,True)); add('rim',sv(layers(Rl+'_tm.exr')['Combined'][:,:,0],tag+'_tm',74)); R['rim']=dict(box=r['rim'],n=n,nx=cx,ny=cy,s=[round(x,5) for x in s])
    fr=sorted(glob.glob(Rl+'_coin[0-9][0-9].exr')); F=[]
    for p in fr: X=cleaned(p); F.append(np.stack([X['W'].max(2)+X['L'][:,:,1],X['R'][:,:,0]+X['L'][:,:,0],X['K'].max(2)],-1))
    al=np.clip(layers(fr[0])['Combined'][:,:,3],0,1); F=np.maximum(np.stack(F),0); s=[float(max(1e-3,np.percentile(F[...,c],99.93))) for c in range(3)]; e=np.clip(F/np.array(s,np.float32),0,1)**(1/2.2); n=len(F); cx=min(6,n); cy=-(-n//cx); hh,ww=F.shape[1:3]; at=np.zeros((cy*hh,cx*ww,3),np.float32)
    for i in range(n): at[(i//cx)*hh:(i//cx+1)*hh,(i%cx)*ww:(i%cx+1)*ww]=e[i]
    add('coin',sv(at,tag+'_coin',72,True)); add('coin',sv(al,tag+'_coina',80)); X=cleaned(fr[0]); m=al>.9; c=[float(np.median((X['W']+X['K'])[:,:,i][m])) for i in range(3)]; R['coin']=dict(n=n,nx=cx,ny=cy,s=[round(x,5) for x in s],c=[round(x/max(c),4) for x in c],size=json.load(open(Rl+'_r.json'))['coin']['size']); R['csh']=ratio(Rl+'_csh.exr',Rl+'_cno.exr','cs',.6)
json.dump(R,open(OUT+tag+'.json','w')); print({k:round(v/1e3) for k,v in tot.items()},'KB, total',round(sum(tot.values())/1e6,2),'MB')
