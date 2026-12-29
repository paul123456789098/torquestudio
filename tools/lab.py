"""lab.py FRAMES_DIR OUT_DIR [--codec av1] [--only take,turn] : develops and encodes the whole film, writes shots.json with the place of every piece on its plate"""
import sys,os,json,glob,math,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from reel import *
EVT=[(0,-1.0),(.14,-.95),(.30,-.55),(.46,-.55),(.62,-1.30),(.78,-1.95),(1,-1.85)]
def ev_take(f): # same exposure ride as on set
    t=f/104; K=EVT; i=min(max(sum(1 for k in K if k[0]<=t)-1,0),len(K)-2); a,b=K[i],K[i+1]; s=(t-a[0])/(b[0]-a[0]); s=s*s*(3-2*s); return a[1]+(b[1]-a[1])*s
A=827/1512
def spline1(K,t): # as on set, see blender/film/week.py
    T=np.array([k[0] for k in K],float); V=np.array([k[1] for k in K],float); n=len(T); m=np.zeros_like(V)
    for i in range(1,n-1): d0=(V[i]-V[i-1])/(T[i]-T[i-1]); d1=(V[i+1]-V[i])/(T[i+1]-T[i]); w=np.where(d0*d1>0,2*d0*d1/np.where(d0+d1==0,1,d0+d1),0.); m[i]=.55*w+.45*(d0*(T[i+1]-T[i])+d1*(T[i]-T[i-1]))/(T[i+1]-T[i-1])
    i=int(np.clip(np.searchsorted(T,t)-1,0,n-2)); h=T[i+1]-T[i]; s=np.clip((t-T[i])/h,0,1); return (2*s**3-3*s**2+1)*V[i]+(s**3-2*s**2+s)*h*m[i]+(-2*s**3+3*s**2)*V[i+1]+(s**3-s**2)*h*m[i+1]
def slide(i,W): # the lens board slides during the take, and the renderer forgets to count that in: the way it adds between frame i and the next one, in pixels
    K=[(0,(-.155,.02)),(.32,(-.10,0)),(.52,(-.10,0)),(.70,(-.13,0)),(1,(-.15,0))]; d=(spline1(K,(i+1)/104)-spline1(K,i/104))*W; return np.array([-d[0],d[1]],np.float32)
# name: frames, exposure, crop (blender border), aspect, quality
SH=dict(take=dict(d='take_b',n=104,ev=ev_take,crf=23,slide=slide,clean=dict(passes=4,R=6,far=3)),turn=dict(d='turn_b',n=80,ev=-1.,crop=(.33,1.,0,1),crf=22,loop=1),days=dict(d='days_a',n=42,ev=-1.85,crf=23,loop=1),beat=dict(d='beat_b',n=60,ev=-1.85,crop=(.45,1,0,.60),crf=22,loop=1,flow=0),
 ways=dict(d='ways_a',n=72,ev=-.8,asp=800/1512,crf=23.5),lock=dict(d='lock_a',n=14,ev=-.2,crop=(.2,.8,0,1),crf=20,flow=0),porc=dict(d='porc_b',n=44,ev=-1.,crop=(.36,1,0,1),crf=23),year=dict(d='year_a',n=100,ev=-.62,crf=24,clean=dict(melt=.52)),gear=dict(d='gear_a',n=40,ev=-1.,crop=(.30,1,0,1),crf=23.5,loop=1,fcrf=17),drum=dict(d='drum_a',n=60,ev=-1.3,asp=900/1512,crf=24.5,loop=1,fcrf=17),night=dict(d='night_a',n=54,ev=-.25,crf=23,flow=0),fin=dict(d='fin_a',n=96,ev=-1.,crf=24,fcrf=17),drop=dict(d='drop_a',n=40,ev=-1.,asp=620/1512,crop=(.36,.92,0,1),crf=22),word=dict(d='word_b',n=36,ev=.45,asp=560/1512,crf=22,flow=0),roll=dict(d='roll_a',n=45,ev=-.8,asp=1.,crf=22,loop=1))
X3=[(i-1.5)*2.75 for i in range(4)]
for i,w in enumerate(('usd','eur','gbp','chf')): c=.5+X3[i]/11.87; SH['spin_'+w]=dict(d='spin_'+w,n=40,ev=-.8,asp=800/1512,crop=(c-.112,c+.140,0.,.76),crf=22.5,loop=1)
ST=dict(hero=dict(p='big_take_b/0000',ev=-1.,log=1),week=dict(p='big_take_b/0104',ev=-1.85),ways=dict(p='big_ways/0071',ev=-.8),lock0=dict(p='big_lock/0000',ev=-.2),lock1=dict(p='big_lock/0013',ev=-.2),porc0=dict(p='big_porc_b/0000',ev=-1.),porc1=dict(p='big_porc_b/0043',ev=-1.),year0=dict(p='big_year/0000',ev=-.62),year1=dict(p='big_year/0099',ev=-.62),gear=dict(p='big_gear/0000',ev=-1.),drop=dict(p='big_drop/0039',ev=-1.),fin=dict(p='big_fin/0095',ev=-1.),drum=dict(p='big_drum/0000',ev=-1.3),night=dict(p='night_a/0026',ev=-.25),word=dict(p='word_b/0018',ev=.45))
for k in range(7): ST[f'day{k}']=dict(p=f'big_days_b/{k*6:04d}',ev=-1.85,crop=(.33,.46,.38,.60))
def region(crop,W,H,w,h):
    if not crop: return [0,0,w/W,h/H]
    x0,x1,y0,y1=crop; l=int(x0*W); t=H-int(y1*H); return [l/W,t/H,w/W,h/H]
def logenc(x): return np.log2(1+np.clip(x,0,7.)*9)/6.02
if __name__=='__main__':
    p=argparse.ArgumentParser(); B=p.add_argument; B('src'); B('out'); B('--codec',default='hevc'); B('--only',default=''); B('--scale',type=float,default=1.); B('--crf',type=float,default=0.); B('--q',type=int,default=84); a=p.parse_args(); os.makedirs(a.out,exist_ok=True); jp=a.out+'/shots.json'; J=json.load(open(jp)) if os.path.exists(jp) else {}; only=[x for x in a.only.split(',') if x]
    for k,s in SH.items():
        if only and k not in only: continue
        F=[f"{a.src}/{s['d']}/{i:04d}.exr" for i in range(s['n'])]; F=[f for f in F if os.path.exists(f)]
        if len(F)<s['n']: print('waiting for',k,len(F),'of',s['n']); 
        if len(F)<s['n']: continue
        o=f'{a.out}/{k}.reel'
        if os.path.exists(o) and os.path.getmtime(o)>max(os.path.getmtime(f) for f in F) and k in J: continue
        x=oi.ImageBuf(F[0]).spec(); c=s.get('crop'); W=x.width if not c else None
        if c: # full plate size from the border
            for W in range(200,5000,2):
                if int(c[1]*W)-int(c[0]*W)==x.width: 
                    H=int(round(W*s.get('asp',A)/2)*2)
                    if int(c[3]*H)-int(c[2]*H)==x.height: break
        else: H=x.height
        ev=s['ev']; h=reel(o,F,[ev(i) if callable(ev) else ev for i in range(len(F))],crf=s['crf']+a.crf,codec=a.codec,flow=bool(s.get('flow',1)),scale=a.scale,loop=bool(s.get('loop')),slide=s.get('slide'),clean=s.get('clean',True),fcrf=s.get('fcrf',15),grade={} if k in('roll','word') else dict(place=(region(c,W,H,x.width,x.height),H/W)))
        J[k]=dict(r=[round(q,6) for q in region(c,W,H,h['w']/a.scale,h['h']/a.scale)],n=s['n'],loop=s.get('loop',0),plate=[W,H])
        if k=='gear': # how far the rack goes in one loop, in heights of the plate: the page moves it pixel for pixel
            m=[]
            for f in F[::4]: v=np.load(f[:-4]+'.npz')['v'].astype(float)/64; h4=v.shape[0]; col=np.median(v[h4//4:h4*3//4,:,1],0); m.append(col[col>.985*col.max()].mean())
            J[k]['step']=round(float(np.mean(m))*s['n']/H,5); print('rack goes',J[k]['step'],'of the height in a loop, spread',round(float(np.std(m)),3))
        json.dump(J,open(jp,'w'))
    for k,s in ST.items():
        if only and k not in only: continue
        f=f"{a.src}/{s['p']}.exr"
        if not os.path.exists(f): print('no still',k); continue
        o=f'{a.out}/{k}.webp'
        c=s.get('crop'); q_=oi.ImageBuf(f).spec(); PH=int(round(3024*A/2)*2); place=None if k=='word' else (region(c,3024,PH,q_.width,q_.height),A) if c else ([0,0,1,1],q_.height/q_.width)
        if s.get('log'): e=2**s['ev']; x=np.minimum(glass(rd(f),place)*e,60.)*np.array(G['tint'],np.float32); q=x.shape[1]/1920; g=.6*post.blur(x,6*q)+.3*post.blur(x,24*q)+.1*post.blur(x,90*q); x=x*(1-.035)+g*.035; hh=post.blur(np.maximum(x-1.4,0),9*q); x[:,:,0]+=hh[:,:,0]*.05; x[:,:,1]+=hh[:,:,1]*.05*.35; y=logenc(x/e)
        else: y=np.clip(dev(f,s['ev'],place=place),0,1)
        cv2.imwrite(o,(y[:,:,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90 if s.get('log') else a.q]); h,w=y.shape[:2]; J['i_'+k]=dict(w=w,h=h,log=s.get('log',0),r=[round(q,6) for q in region(c,3024,int(round(3024*A/2)*2),w,h)] if c else [0,0,1,1]); print(k,f'{w}x{h}',os.path.getsize(o)//1024,'KB')
    J['codec']=CODEC[a.codec]; json.dump(J,open(jp,'w')); print('total',round(sum(os.path.getsize(x) for x in glob.glob(a.out+'/*.reel')+glob.glob(a.out+'/*.webp'))/1e6,2),'MB')
