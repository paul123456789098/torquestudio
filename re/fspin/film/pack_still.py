"""layers of the still life -> grey pictures per lamp, one colour picture and an alpha per layer. pack_still.py <src> <tag>"""
import sys; from pack import *
tag=''; tot={}; add=lambda k,z:tot.__setitem__(k,tot.get(k,0)+z)
COL=dict(O0=(1.,.96,.90),O1=(1.,.96,.90),O2=(1.,.96,.90),O3=(1.,.96,.90),B=(1.,.94,.86),K=(.86,.92,1.),R=RED,W=(.93,.965,1.),T=(.93,.965,1.),S=(.90,.94,1.),T1=(1.,.86,.66),T2=(1.,.95,.86),T3=(1.,.94,.84))
def sv(a,n,q,col=False): p=OUT+n+'.avif'; Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).convert('RGB').save(p,quality=q,speed=3,subsampling='4:2:0'); return os.path.getsize(p)
def encc(a,name,q=74,top=99.95,cap=14.):
    s=float(min(cap,max(1e-4,np.percentile(a.max(2),top)))); e=np.clip(a/s,0,1)**(1/2.2)*255; r=np.random.default_rng(3).uniform(-.3,.3,a.shape[:2])[...,None]; Image.fromarray(np.clip(e+r+.5,0,255).astype(np.uint8)).save(OUT+name+'.avif',quality=q,speed=3); return round(s,5),os.path.getsize(OUT+name+'.avif')
def tint(L,G,al=None):
    """colour that the white lamps share"""
    wh=[g for g in G if g not in('R','P','H','L','B')]; s=sum(np.maximum(L[g],0)/np.array(COL.get(g,(1,1,1)),np.float32)/(np.percentile(L[g].max(2),99.)+1e-4) for g in wh); s=cv2.GaussianBlur(s,(0,0),.7); m=s.max(2,keepdims=True); e=.012*float(np.percentile(m,80))+1e-5; return (s+e)/(m+e)
def layer(L,G,name,q,keep=.0012,alpha=None,ts=.5):
    """every lamp grey, over the shared colour; lamps that do nothing here are left out"""
    T=tint(L,G); h,w=T.shape[:2]; R=dict(w=w,h=h,g={}); Tb=cv2.resize(T,(max(8,int(w*ts)),max(8,int(h*ts))),interpolation=cv2.INTER_AREA); add(name,sv(Tb,f'{tag}_{name}t',72,True)); T=cv2.resize(Tb,(w,h),interpolation=cv2.INTER_LINEAR)
    for g in G:
        a=np.maximum(L[g],0); c=np.array(COL.get(g,(1,1,1)),np.float32)
        if g in('P','B'):      # many lamps of many colours: a picture of its own
            if np.percentile(a.max(2),99.7)<keep: continue
            ar=cv2.resize(a,None,fx=.66,fy=.66,interpolation=cv2.INTER_AREA) if name in('b','k') and max(a.shape)>1500 else a; s,z=encc(ar,f'{tag}_{name}{g}',q); R['g'][g]=dict(c=[1.,1.,1.],s=s,t=2); add(name,z); continue
        if g in('H','L','R'): mc=a.reshape(-1,3).sum(0); c=mc/max(mc.max(),1e-9); v=(a*c).sum(2)/(c*c).sum()
        else: t=T*c; v=(a*t).sum(2)/(t*t).sum(2)
        if np.percentile(v,99.7)<keep: continue
        s,z=enc(v,f'{tag}_{name}{g}',q); R['g'][g]=dict(c=[round(float(x),4) for x in c],s=s,t=0 if g in('H','L','R') else 1); add(name,z)
    if alpha is not None: add(name,sv(alpha,f'{tag}_{name}a',80)); R['a']=1
    return R
def disp2(z,w): z=np.where((z<=0)|(z>80),80,z); h=max(4,int(round(z.shape[0]*w/z.shape[1]))); i=cv2.resize((1/z).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); return cv2.GaussianBlur(i,(0,0),1.)
def png(a,n): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(OUT+n+'.png'); add('d',os.path.getsize(OUT+n+'.png'))
def alpha_of(p): d=layers(p); return pyoidn.denoise(np.repeat(d['Combined'][:,:,3:4],3,2).copy(),quality='high')[:,:,0]
if __name__=='__main__':
    src=sys.argv[1]; tag=sys.argv[2]; q=int(sys.argv[3]) if len(sys.argv)>3 else 74; J=json.load(open(src+'_cam.json')); C=json.load(open(src+'_crops.json'))
    R=dict(pv=J['pv'],design=J['design'][:2],plate=J['design'][2:],far=J['far'],at=J['at'],lay={}); B=cleaned(src+'_base.exr'); G=[k for k in B if k!='_z']; R['lay']['b']=layer(B,G,'b',q)
    D=disp2(B['_z'],480); m=float(D.max()); png(D/m,tag+'_d'); R['inv']=m
    for n,k in(('reel','r'),('cup','c'),('brake','k'),('nut','n')):
        L=cleaned(f'{src}_{n}.exr'); R['lay'][k]=layer(L,[g for g in L if g!='_z'],k,q,alpha=alpha_of(f'{src}_{n}.exr')); R['lay'][k]['box']=C[n]; z=L['_z']; R['lay'][k]['z']=float(np.median(z[(z>0)&(z<60)]))
    A=cleaned(src+'_air.exr'); A={g:cv2.resize(A[g],(480,int(round(480*A[g].shape[0]/A[g].shape[1]))),interpolation=cv2.INTER_AREA) for g in G}; R['lay']['f']=layer(A,G,'f',74,2e-5,ts=1.)
    json.dump(R,open(OUT+tag+'.json','w')); print({k:round(v/1e3) for k,v in tot.items()},'KB, total',round(sum(tot.values())/1e6,2),'MB')
