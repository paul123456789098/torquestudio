# reel B: up from the seats, the stand counts, the balls pour, one seat stays
from bowl import *; from anim import *; import seattext, balls, time
P=dict(W=2560,H=1400,spp=48,pct=100,out='/home/claude/work/film/out/fb',f='0:1:1',sunaz=-14,sunel=9.0,sunk=5.0,skyk=.16,exr=True,rows=(0,ROWS),south=True,mb=1,thr=.02,pers=1,ph=0,bx=(0,1),by=(0,1),cb=0,nob=0,still=0)
for a in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []:
    k,v=a.split('=',1); P[k]=v if isinstance(P[k],str) else eval(v)
s=reset(); K=kit.build(s)
# ---------------------------------------------------------------- the bowl, but the pans of the north stand and its near ends are alive
class Live(Bowl): pass
B=Bowl(s,K,rows=P['rows'],south=P['south'],west=True); ground(s,K); goal(s,K,1); [tower(s,K,x,y) for x,y in((92,92),(92,-92),(-92,92),(-92,-92))]
old=[o for o in s.objects if o.name.startswith('pans')][0]; me=old.data; n=len(me.vertices); p=np.empty(n*3,'f'); me.vertices.foreach_get('co',p); p=p.reshape(-1,3); r=np.empty(n*3,'f'); me.attributes['rot'].data.foreach_get('vector',r); r=r.reshape(-1,3); va=np.empty(n*3,'f'); me.attributes['var'].data.foreach_get('vector',va); bpy.data.objects.remove(old)
pans=scatter_live('panslive',K['pan'],n,var=va.reshape(-1,3),rot=r,pos=p); feed(pans,0,p0=p,p1=p); ids=B.ids; north=ids[:,0]==0; col=ids[:,2]+73; row=ids[:,1]; jt=np.random.default_rng(9).random((n,4)); UP=r[:,0].copy(); DN=np.random.default_rng(8).normal(0,.012,n)
ok=north&(col>=0)&(col<146)
def tx(t,size=62,asp=1.12,dx=0,dy=0):
    g=seattext.grid(t,146,ROWS,size,asp=asp,dx=dx,dy=dy); v=np.zeros(n,bool); v[ok]=g[row[ok],col[ok]]>.5; return v
X=B.P[:,0]; Y=B.P[:,1]
PHN=[('8 ms', 38, 0.525, 0, -9), ('99.9%', 34, 0.445, 0, -9), ('5M+', 37, 0.66, 0, -9), ('25 yrs', 34, 0.45, 0, -7)]   # the same words for a narrow screen
OFF=np.zeros(n,bool); W1,W2,W3,W4=[tx(*q) for q in PHN] if P['ph'] else (tx('8 ms',50,1.12,0,1),tx('99.9%',50,1.04,7,1),tx('5M+',54,1.12,0,1),tx('25 yrs',48,1.06,-3,1))
EVT=[]  # (state, start frame, wave function in frames)
def wave(x0,sp): return lambda: np.abs(X-x0)/sp
SEQ=[(0,OFF,0),(34,W1,(X+42)/84*22),(150,OFF,row*.22)]
D=11.0 # frames for one flip
# the pour: real physics once, then time runs over it at any speed, up to a full stop
FPS=120; TR0=232
PER=1.5; FPS=120
SEL=[50,37,98,302,364,354,446,371,570,574,537,672]; HN=len(SEL); HK=11
SIM=os.path.join(os.path.dirname(os.path.abspath(__file__)),'simB.npz')
if os.path.exists(SIM): Z=np.load(SIM); HO=Z['HO']; HE=[tuple(q) for q in Z['HE']]; EV=Z['EV']; BPF=Z['BPF'].astype('f')*.002; NB=BPF.shape[1]; O=None
HPH=np.array([.0,.8,.35,1.2,.55,.95,.15,1.35,.7,.25,1.05,.45])
def hero_t(f):
    # frames of reel A run at 1/80 s; the climb lets time race and the balls are gone before the count
    if f<=0: return f/80.
    u=f/64; return f/80.+11.5*np.clip(u,0,1)**2.5
def hero_at(f):
    t=hero_t(f); q=np.zeros((HN*HK,3)); q[:,2]=-60
    if f>=74: return q
    for k in range(HK):
        tt=(t+HPH-(PER if False else 0))+k*PER
        for i in range(HN):
            x=tt[i]*FPS
            if f>0 and False: pass
            j=int(x)
            if 0<=j<len(HO)-1 and HO[j,i,3]>0: q[k*HN+i]=HO[j,i,:3]+(HO[j+1,i,:3]-HO[j,i,:3])*(x-j)
    return q
def clock(f):
    # seconds of the pour at a frame of the film
    K=[(0,0),(232,0),(236,.5),(262,6.2),(276,8.3),(290,8.80),(300,8.86),(372,8.97),(384,9.10),(400,9.62),(416,12.2),(444,30.5),(9999,30.6)]; F=[k[0] for k in K]; T=[k[1] for k in K]; i=max(0,min(len(K)-2,int(np.searchsorted(F,f,side='right'))-1)); h=F[i+1]-F[i]; d=[(T[j+1]-T[j])/(F[j+1]-F[j]) for j in range(len(K)-1)]
    m=lambda j:0 if j in(0,len(K)-1) or d[j-1]*d[j]<=0 else 2*d[j-1]*d[j]/(d[j-1]+d[j]); t=(f-F[i])/h; return (2*t**3-3*t*t+1)*T[i]+(t**3-2*t*t+t)*h*m(i)+(3*t*t-2*t**3)*T[i+1]+(t**3-t*t)*h*m(i+1)
def balls_at(f): return BPF[min(max(int(f)-F0B,0),len(BPF)-1)].copy()
F0B=226
# every hit throws a seat open for a moment; the bell stays
hit={}
for t_,i_,r_,c_ in EV:
    for dc in(0,1): hit.setdefault((int(r_),int(c_)+dc),[]).append(t_/FPS)
bell=np.zeros(n,bool); sg=17.5; hgt=46*np.exp(-.5*((col-73)/sg)**2)+np.random.default_rng(4).normal(0,.5,146)[np.clip(col,0,145)]; bell[ok]=(row<hgt)[ok]
ONE=(9,64); one=ok&(row==ONE[0])&(col==ONE[1])
HH={}
for t_,i_,r_,c_ in HE:
    for dc in(0,1): HH.setdefault((int(r_),int(c_)+dc),[]).append((t_/FPS,HPH[int(i_)]))
HJ=[(j,np.array(HH[(row[j],col[j])])) for j in np.where(ok)[0] if (row[j],col[j]) in HH]
HT=np.full((n,24),1e9)
for j in np.where(ok)[0]:
    h=hit.get((row[j],col[j]))
    if h: h=h[:24]; HT[j,:len(h)]=h
def pans_at(f):
    a=np.zeros(n); prev=OFF
    for f0,st,dl in SEQ[1:]:
        ch=st!=prev; u=(f-f0-dl-jt[:,0]*5)/D; k=spring(u); a=np.where(ch,a+(st.astype(float)-a)*np.where(u>0,k,0),a); prev=st
    g=(f-2-(X+40)/84*30-jt[:,1]*3)/7; b=np.where((g>0)&(g<1)&(jt[:,2]<.55)&(X>-34),np.sin(np.pi*np.clip(g,0,1))*.8,0); a=np.maximum(a,b*(f<60))
    if f<70 and not P['still']:   # still: every seat at rest, one long exposure of the place
        t=hero_t(f)
        for j,h in HJ:
            last=(t+h[:,1]-h[:,0])[:,None]+np.arange(HK)[None]*PER; d=np.where(last>=0,last,1e9).min()   # every ball of the train, the ones not yet there do not count
            a[j]=max(a[j],min(1,d/.10)*min(1,max(0,1-(d-.30)/.5)))
    if f>=TR0:
        t=clock(f); d=t-HT; d=np.where(d>0,d,1e9).min(1); a=np.maximum(a,np.where(d<1e8,np.minimum(1,d/.10)*np.clip(1-(d-.35)/.5,0,1),0))
        # the bell grows row by row while the last balls leave, then everything closes but one
        u=(f-396-row*.55-jt[:,0]*4)/D; g=np.where(bell,np.where(u>0,spring(u),0),0); v=(f-452-np.hypot((col-ONE[1])*.9,(row-ONE[0])*1.4)[::1]*-.16-14-jt[:,1]*5)/D; g=np.where(one,np.maximum(g,np.where(f>440,1,g)),g*(1-np.where(v>0,spring(v),0))); a=np.maximum(a*(f<452),g)
    return UP+(DN-UP)*a
# ---------------------------------------------------------------- camera
PC=((0,3,19),(0,70,13.0),33,70,2.8)
KEYS=[(0,(-31,53.4,4.4),(6,57.2,7.6),27,7,2.0),(28,(-31,46.5,11.5),(0,60,9.6),28.5,30,2.2),(56,(-15,19,20.4),(-.6,68.4,12.7),32,60,2.8),(80,*PC),(214,*PC),(244,(6,16,10.6),(.6,71.6,14.1),28,58,2.8),(276,(9,33,8.2),(-1,72,13.8),25,30,2.4),(300,(7.5,46.5,6.9),(-3,72,13.0),25,12,2.2),(338,(1.0,54.6,7.1),(-1,74,13.2),25,9,2.0),(372,(-6.5,57.2,8.9),(4,74,13.6),26,10,2.0),(414,(-13,30,14),(1,70,12.4),30,46,2.8),(446,(-11,14,17),(-1,70,12.0),32,62,2.8),(478,(-9,26,14.5),(-4.2,59.8,6.0),44,36,2.8),(522,(-6.1,55.6,6.55),(-4.66,60.0,5.68),50,4.7,2.0)]
az=math.radians(P['sunaz']); el=math.radians(P['sunel']); SD=-np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)])
sky_image(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sky_sunset.exr'),1.0,cam=.58); sun(SD,P['sunk'],(1.0,.46,.225),.6)
CB=ballsrc(balls.R,chrome()); BL=scatter_live('ballslive',CB,NB); CB2=ballsrc(balls.R,CB.data.materials[0]); HB=scatter_live('heroballs',CB2,HN*HK); BL.hide_render=HB.hide_render=bool(P['nob'])   # the place without a single ball, for what they hide

cam=camera((0,0,10),(0,50,10),30,36,20,2.8); setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=6,mblur=.5 if P['mb'] else None,thr=P['thr']); mist(.5,206)
s.render.use_persistent_data=bool(P['pers'])
if tuple(P['bx'])!=(0,1) or tuple(P['by'])!=(0,1): s.render.use_border=True; s.render.use_crop_to_border=False; s.render.border_min_x,s.render.border_max_x=P['bx']; s.render.border_min_y,s.render.border_max_y=P['by']
LIST=[int(q) for q in P['f'].split(',')] if ',' in P['f'] else list(range(*map(int,P['f'].split(':'))))
CP=np.array([path(KEYS,q)[0] for q in range(286,400,2)]); BP=np.array([balls_at(q) for q in range(286,400,2)]); near=np.linalg.norm(BP-CP[:,None],axis=2).min(0); KILL=near<1.05; BPF[:,KILL]=[0,0,-60]; print('near the lens',KILL.sum(),'closest left',np.sort(near[~KILL])[:6].round(2),flush=True)
if P['mb']:
    for o in(cam,): pass
def setcam(f,key=None): aim(cam,path(KEYS,f),shake=hand(max(f,0),min(1,max(f,0)/20)*(float(np.clip((78-f)/24,0,1)) if f<150 else float(np.clip((f-216)/24,0,1))),2))
s.render.motion_blur_position='START' if hasattr(s.render,'motion_blur_position') else None
# reel A is the first camera standing still: frames -120..-1 are the loop
for f in LIST:
    t=time.time()
    if f>=10**6 or t>float(os.environ.get('TX_LIMIT','9e18')) or os.path.exists(f"{P['out']}_{f:04d}.exr") and 'TX_LIMIT' in os.environ: continue
    s.frame_set(f)
    r0=r.copy(); r1=r.copy(); r0[:,0]=pans_at(f); r1[:,0]=pans_at(f+1); feed(pans,f,r0=r0,r1=r1); feed(BL,f,p0=balls_at(f),p1=balls_at(f+1)); h0,h1=hero_at(f),hero_at(f+1); jump=np.linalg.norm(h1-h0,axis=1)>4; h1[jump]=h0[jump]; h1=h0 if f>0 else h1; feed(HB,f,p0=h0,p1=h1)
    if P['mb'] and P['cb']:
        for q in(f,f+1): setcam(q); [cam.keyframe_insert(k,frame=q) for k in('location','rotation_quaternion')]
    setcam(f); s.frame_set(f); bpy.context.view_layer.update(); s.render.filepath=f"{P['out']}_{f:04d}"; bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
