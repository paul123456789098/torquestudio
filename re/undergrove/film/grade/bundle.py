# put what has been shot so far into pk/film.json and pk/film.bin.  python3 bundle.py <prefix or -> <crf> shot shot ...
import sys,hashlib; from pack import *
PRE='' if sys.argv[1]=='-' else sys.argv[1]; CRF=int(sys.argv[2]); SHOTS=sys.argv[3:]; N=dict(t1=66,cave=20,under=1,cellar=13,row=57,tray=13,dusk=1)
ALT=dict(t1=(6,12,18,24,31,38,45,52,59,65),cave=(0,5,11,15,19),cellar=(0,4,8,12),row=(0,9,19,29,39,50,56),tray=(0,4,8,12))
import inspect,grade; CA='/home/claude/work/film/pk/cache/'; os.makedirs(CA,exist_ok=True); SRC=''.join(inspect.getsource(f) for f in(light,smooth_matte,shafts,crumbs,retouch,beam,sunshafts,guided,grade.lens,grade.film)); SRM=str(SOFTPX)+''.join(inspect.getsource(f) for f in(small,calm,fit,code,repro,blurpx,most,soften,traced,sweep,rays,wetland,pools,rowfit,rowpick,mirror,layers,fill,behind,inside,retouch,motion)); SRO=str(SOFTPX)+repr(CANS)+''.join(inspect.getsource(f) for f in(own,layers,fill,blurpx,rays,wetland,retouch,crumbs))
def kept(p,tag,make,src=None):
    """what was worked out once for the same file and the same recipe is not worked out again"""
    p=os.path.realpath(p); k=CA+hashlib.md5((tag+(src or SRC)+str(os.path.getmtime(p))+p).encode()).hexdigest()+'.npy'
    if os.path.exists(k): return np.load(k,allow_pickle=True)
    v=make(); np.save(k,v,allow_pickle=True); return v
BOX={}
def exr(p):
    if p not in BOX:
        while len(BOX)>2: BOX.pop(next(iter(BOX)))
        BOX[p]=load(p)
    return BOX[p]
def clean(p): return os.path.basename(p).removeprefix(PRE).startswith(('hero2','turn','crown','t1@','t1h@'))
def frame(p,cam=None):
    d=exr(p); d['clean']=clean(p)
    if cam is not None and not d['clean'] and os.path.basename(p).startswith(PRE+'t1_') and 'zr' not in d: d['zr']=retouch(d['rgb'],d['z'],cam)[1]   # earth that was painted out of the picture is taken out of the distances too
    return d
def picture(s,e,C): t,p,c,_=e; return kept(p,repr((s,t,LOOK[s],GLASS[s],c)),lambda:(np.clip(develop(s,t,frame(p),C),0,1)*65535+.5).astype(np.uint16)).astype(np.float32)/65535
def moves(s,a,b,C): return kept(b[1],os.environ.get('MQ','78')+os.environ.get('GW','384')+repr((a[0],b[0],a[3],b[3],a[2],b[2]))+str(os.path.getmtime(a[1])),lambda:np.array(motion(frame(a[1],a[2]),frame(b[1],b[2]),0,ca=a[2],cb=b[2],ta=a[0],tb=b[0],ra=a[3],rb=b[3],still=s!='t1',va=picture(s,a,C),vb=picture(s,b,C),wet=s=='cave',shot=s,la=lay(s,a),lb=lay(s,b)),dtype=object),SRM)
def owner(e,s): return kept(e[1],'own'+os.environ.get('DQ','68')+s+repr(e[2]),lambda:np.array(own(frame(e[1],e[2]),e[2],shot=s),dtype=object),SRO)
def box(a):
    o=np.empty(len(a),object)
    for i,x in enumerate(a): o[i]=x
    return o
def lay(s,e): return tuple(kept(e[1],'lay'+s+repr(e[2]),lambda:box(layers(frame(e[1],e[2]),e[2],s)),SRO))
def shot(s):
    n=N[s]
    if n==1: return None
    L=reel(s,n,PRE); C=camtable(s); w=[e for e in L if e[0]%1==0]
    if len(L)<2: return None
    if len(w)<n: print(s,'only',len(w),'of',n,'marks'); 
    V=[]; m=dict(n=len(L),t=[round(e[0],4) for e in L],f=[]); blob={}
    for i,e in enumerate(L):
        q=owner(e,s); blob[f'{s}d{i}']=q[0]; m.setdefault('d',[]).append([f'{s}d{i}',*q[1]])
        V.append(lambda e=e:picture(s,e,C)); v_=V[-1](); m['w'],m['h']=v_.shape[1],v_.shape[0]
        if i: b,q,sh=moves(s,L[i-1],e,C); blob[f'{s}f{i-1}']=b; m['f'].append(dict(b=f'{s}f{i-1}',F=q[0],G=q[1])); m['fs']=sh[:2]
    m['alt']={}; at=lambda t:min(range(len(L)),key=lambda i:abs(L[i][0]-t))
    for t in ALT.get(s,()):
        if not(s in HI and t in HI[s]): i=at(t); a=(np.clip(V[i](),0,1)*255+.5).astype(np.uint8); blob[f'{s}a{i}']=avif(cv2.resize(a,(1152,648),interpolation=cv2.INTER_AREA) if a.shape[1]>1152 else a,40); m['alt'][str(i)]=f'{s}a{i}'
    t=encode(V,PRE+s,CRF,g=8,preset=4 if len(V)<80 else 5); o=0; k=[]
    for u in t: k.append([o,len(u),int(keyflag(u))]); o+=len(u)
    blob[s+'v']=b''.join(t); m.update(v=s+'v',k=k,codec='av01.0.%02dM.10'%(8 if m['w']<=2048 else 12)); print(s,len(L),'frames',m['w'],'video',o//1024,'KB, per frame',o//1024//len(L),'KB; motion',sum(len(b) for q,b in blob.items() if q!=s+'v')//1024,'KB',flush=True); return m,blob
HI=dict(t1={0:'hero2' if os.path.exists(O+PRE+'hero2.exr') else 'hero',24:'crown'},row={4:'row0',14:'row1',24:'row2',34:'row3',44:'row4'},under={0:'under'},dusk={0:'dusk'})
def high(M,B,q=58):
    for s,h in HI.items():
        for i,n in h.items():
            p=O+PRE+n+'.exr'
            if not os.path.exists(p): continue
            d=frame(p); cam=camtable(s) or cams(s); v=develop(s,i,d,cam); B['hi'+n]=avif((np.clip(v,0,1)*255+.5).astype(np.uint8),q,'4:2:0',4); m=M['shots'].setdefault(s,dict(n=1,f=[],w=v.shape[1],h=v.shape[0])); m.setdefault('hi',{})[str(min(range(len(m['t'])),key=lambda j:abs(m['t'][j]-i)) if 't' in m else i)]='hi'+n
            if N[s]==1: d=dict(v=np.zeros(d['z'].shape+(4,),np.float32),z=d['z']); b,q_,sh=motion(d,d,0,ca=cam[0],cb=cam[0]); B[s+'f0']=b; m['f']=[dict(b=s+'f0',F=q_[0],G=q_[1])]; m['fs']=sh[:2]
            print('still',n,v.shape[1],len(B['hi'+n])//1024,'KB')
def dense(M,B,q=int(os.environ.get('HQ','54'))):
    """larger stills of frames where one may stop to read"""
    for s in('t1',):
        if s not in M['shots'] or 't' not in M['shots'][s]: continue
        m=M['shots'][s]; C=camtable(s); n=0
        for p in sorted(glob.glob(O+PRE+s+'h@*.exr')):
            t=float(os.path.basename(p)[len(PRE+s)+2:-4])
            if t not in m['t']: continue
            i=m['t'].index(t); v=kept(p,repr(('dense',s,t,LOOK[s],GLASS[s],C[t])),lambda:(np.clip(develop(s,t,frame(p),C),0,1)*65535+.5).astype(np.uint16)); k=f'hd{s}{i}'; B[k]=avif((v.astype(np.float32)/257+.5).astype(np.uint8),q,'4:2:0',4); m.setdefault('hd',{})[str(i)]=k; n+=len(B[k])
        if 'hd' in m: print('dense stills',s,len(m['hd']),n//1024,'KB',flush=True)
def turn():
    """the can going round: only the part of the frame that changes, put through the same glass as the whole"""
    from math import radians; f=[f'{O}{PRE}turn_{i:03d}.exr' for i in range(36)]; hp=O+PRE+'hero2.exr'; hp=hp if os.path.exists(hp) else O+PRE+'hero.exr'
    if not(os.path.exists(hp) and all(os.path.exists(p) for p in f)): return None
    B4=eval(open('/home/claude/work/film/takes.py').read().split('TURN=')[1].split('   #')[0]); H=load(hp); cam=cams('t1'); hh,ww=H['z'].shape; a=load(f[0]); h,w=a['z'].shape; w2,h2=w//2*2,h//2*2; g=lambda c:c[...,1]; best=None
    for x0 in range(int(B4[0]*ww)-3,int(B4[0]*ww)+4):
        for y0 in range(int((1-B4[3])*hh)-3,int((1-B4[3])*hh)+4):
            if y0+h>hh or x0+w>ww: continue
            q=np.concatenate([(np.log1p(g(H['rgb'][y0:y0+h,x0:x0+w]))-np.log1p(g(a['rgb'])))[:,s].ravel() for s in(slice(0,max(8,w//12)),slice(-max(8,w//12),None))]); e=float(np.mean(np.minimum(np.abs(q),.2)))
            if best is None or e<best[0]: best=(e,x0,y0)
    e,x0,y0=best; print('the turn sits at',x0,y0,'off by',round(e,4)); V=[]; D_=[]
    for i in range(36):
        def mk():
            d=load(f[i]) if i else None; r=H['rgb'].copy(); z=H['z'].copy()
            if i: r[y0:y0+h,x0:x0+w]=d['rgb']; z[y0:y0+h,x0:x0+w]=d['z']
            return (np.clip(develop('t1',0,dict(rgb=r,z=z,clean=clean(hp)),cam)[y0:y0+h2,x0:x0+w2],0,1)*65535+.5).astype(np.uint16)
        V.append(kept(f[i],'turn'+repr((i,x0,y0,LOOK['t1'],GLASS['t1'],os.path.getmtime(hp))),mk).astype(np.float32)/65535)
    V.append(V[0]); m=dict(n=37,f=[],w=w2,h=h2); blob={}; dd={}
    def rd(i):
        i%=36
        if i not in dd: dd.clear() if len(dd)>2 else None; d=load(f[i]); dd[i]=dict(z=d['z'][:h2,:w2],**(dict(vs=d['vs'],zs=d['zs']) if 'vs' in d else dict(v=d['v'][:h2,:w2])))
        return dd[i]
    for i in range(36): b,q,sh=kept(f[i],'tm'+str(os.path.getmtime(f[(i+1)%36])),lambda:np.array(motion(rd(i),rd(i+1),w2,ca=cam[0],cb=cam[0]),dtype=object),SRM); blob[f'turnf{i}']=b; m['f'].append(dict(b=f'turnf{i}',F=q[0],G=q[1])); m['fs']=sh[:2]
    t=encode(V,PRE+'turn',CRF,g=8,preset=4); o=0; k=[]
    for u in t: k.append([o,len(u),int(keyflag(u))]); o+=len(u)
    blob['turnv']=b''.join(t); m.update(v='turnv',k=k,codec='av01.0.%02dM.10'%8); print('turn',w2,h2,'video',o//1024,'KB; motion',sum(len(x) for q,x in blob.items() if q!='turnv')//1024,'KB'); return m,blob,dict(box=[round(x0/ww,6),round(y0/hh,6),round(w2/ww,6),round(h2/hh,6)])
def slices():
    S=json.load(open(O+'track_t1.json')); import importlib.util as iu; src=open('/home/claude/work/film/inside.py').read(); SL=[]; y=0.
    for i in range(9):
        r=lambda t:18.5-5.5*t/74.6; h=6.
        for _ in range(30): a,b=r(y),r(y+h); h+=(6350-math.pi*h/3*(a*a+a*b+b*b))/(math.pi*b*b)
        SL.append((y,h)); y+=h
    Y0=114.; G=3.05; sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a)))); out=[]
    def ys(cy):
        p=[sm(-20,4,(Y0-SL[i][0]-SL[i][1]/2-G*i*.8)-cy+10.) for i in range(9)]; y=Y0; q=[]
        for i in range(9): q.append(y-SL[i][1]/2-(G*p[i]*.5 if i==0 else 0)); y-=SL[i][1]+G*p[i]
        return q
    for i in range(9):
        best=min(np.arange(24,len(S)-2,.05),key=lambda t:abs(ys(np.interp(t,range(len(S)),[k[2] for k in S]))[i]-(np.interp(t,range(len(S)),[k[2] for k in S])-.9*np.interp(t,range(len(S)),[k[2]-k[5] for k in S])))); cy=np.interp(best,range(len(S)),[k[2] for k in S]); out.append(dict(t=round(float(best),2),y=round(ys(cy)[i],2)))
    return out
def lights():
    r=np.random.default_rng(8); P=np.load(O+'glints_field.npz')['p']; P=np.stack([P[:,0],P[:,2],-P[:,1]],1); q=r.random((900,3)); T=np.stack([(q[:,0]*2-1)*1500,20+q[:,1]**2.2*900,-900-q[:,2]*2600],1); T=T[np.abs(T[:,0])>120+.06*np.abs(T[:,2])]; T=T[r.random(len(T))<.14]; P=P[P[:,2]<-250]; P=P[r.random(len(P))<.55]; P[:,1]*=r.uniform(.3,1.1,len(P)); A=np.concatenate([P,T]); o=np.array([0,46,600.]); d=A-o; d/=np.linalg.norm(d,axis=1)[:,None]; th=np.degrees(np.arccos(np.clip(d@S0,-1,1))); I=np.exp(-(th/30)**2)*np.exp(r.normal(size=len(A))*1.75-1.3); I=np.minimum(I,2.6); k=np.argsort(-I)[:150]; A,I=A[k],I[k]
    col=lambda n,c,v:np.clip(np.array(c)*(1+v*r.normal(size=(n,3))),.1,1.6); L=lambda A,I,c:np.round(np.concatenate([A,I[:,None],c,r.random((len(A),1))],1).ravel(),3).tolist(); out=dict(field=L(A,I,col(len(A),(1.,.74,.42),.16)))
    n=70; out['motes']=L(np.stack([r.uniform(-130,130,n),r.uniform(0,230,n),r.uniform(60,430,n)],1),np.exp(r.normal(size=n)*.8-.6),col(n,(1.,.80,.52),.08))
    if os.path.exists(O+'glints_row.npz'):
        P=np.load(O+'glints_row.npz')['p']; P=np.stack([P[:,0],P[:,2],-P[:,1]],1); P=P[r.permutation(len(P))[:900]]; I=np.minimum(np.exp(r.normal(size=len(P))*1.75-1.5),2.6); k=np.argsort(-I)[:150]; out['row']=L(P[k],I[k],col(len(k),(1.,.66,.32),.14))
    n=30; near=r.random(n)<.62; out['fire']=L(np.stack([r.uniform(-640,420,n),np.where(near,r.uniform(6,170,n),r.uniform(30,300,n)),np.where(near,r.uniform(-230,150,n),r.uniform(-1500,-300,n))],1),np.minimum(np.exp(r.normal(size=n)*.7-.35),2.2)*np.where(near,.55,1.),col(n,(.90,1.,.34),.08))
    n=60; out['dust']=L(np.stack([r.uniform(-330,360,n),r.uniform(20,420,n),r.uniform(-160,520,n)],1),np.exp(r.normal(size=n)*.8-.5),col(n,(1.,.78,.50),.08)); n=40; out['damp']=L(np.stack([r.uniform(-80,90,n),r.uniform(4,90,n),r.uniform(-60,110,n)],1),np.exp(r.normal(size=n)*.8-.5),col(n,(.9,.95,1.),.08)); return out
def look(s): l=LOOK[s]; return dict(ev=l['ev'],con=l['con'],sat=l['sat'],shad=list(l['shad']),high=list(l['high']),lift=l['lift'])
def cube(c,mx): return (np.clip(np.cbrt(np.maximum(c,0)/mx),0,1)*255+.5).astype(np.uint8)
def lamps(name,shot,crop=None):
    """each lamp of a relightable still: denoised on its own, then through the lens"""
    import dn; d=load(O+PRE+name+'.exr'); L=dn.all_passes(d['lg'],d['alb'],d['nrm']); g={**GLASS[shot],'hal':0.,'dist':0.,'ca':0.}
    if crop: h,w=next(iter(L.values())).shape[:2]; return L
    return {k:lens(v,**g) for k,v in L.items()}
def caustic(n=512,seed=4):
    r=np.random.default_rng(seed); q=1536; Y,X=np.mgrid[0:q,0:q].astype(np.float32)/q; dx=np.zeros_like(X); dy=np.zeros_like(X)
    for _ in range(60):
        kx,ky=(int(v) for v in r.integers(-9,10,2)); k=math.hypot(kx,ky)
        if k<2 or k>9.5: continue
        p=2*math.pi*(kx*X+ky*Y)+r.uniform(0,6.28); a=.0052*r.uniform(.5,1.)/k**.9; dx+=a*kx*np.cos(p); dy+=a*ky*np.cos(p)
    u=((X+dx)%1*n).astype(np.int32)%n; v=((Y+dy)%1*n).astype(np.int32)%n; H=np.bincount((v*n+u).ravel(),minlength=n*n).reshape(n,n).astype(np.float32); H=cv2.GaussianBlur(np.tile(H,(3,3)),(0,0),1.3)[n:2*n,n:2*n]; H/=H.mean(); return (np.clip(H/4.2,0,1)**.8*255).astype(np.uint8)
def tile(n=256,seed=2): r=np.random.default_rng(seed); f=np.fft.fftfreq(n)[:,None]**2+np.fft.fftfreq(n)[None]**2; z=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*np.exp(-f*2600)/(f+2e-4)**.45).real; z=(z-z.min())/(z.max()-z.min()); return (z*255).astype(np.uint8)
g3=lambda a:np.repeat(a[...,None],3,-1)
def depth(name,B,w=1280):
    """how far each point of a still is, in even steps over just the range that this still has"""
    z=load(O+PRE+name+'.exr')['z'].astype(np.float32); z=cv2.medianBlur(z,5); a,b=np.percentile(z,.2),np.percentile(z,99.6); b=a+(b-a)*1.02; z=np.clip((z-a)/(b-a),0,1); z=cv2.medianBlur((z*255+.5).astype(np.uint8),5); z=cv2.resize(z,(w,w*9//16),interpolation=cv2.INTER_AREA) if z.shape[1]>w else z; B['dp'+name]=avif(g3(z),82,'4:2:0'); return [round(float(a),2),round(float(b-a),2)]
def sets(which,q=62):
    S={};B={}; pw=lambda n,a,ql=q,sub='4:4:4':B.__setitem__(n,avif(a,ql,sub))
    if 'cave' in which:
        L=lamps('cavelg','cave'); mx=6.; p={}; zc=load(O+PRE+'cavelg.exr')['z']; L['day']=L['day']+lens(beam(zc,cams('cave')[11]),ca=0,bloom=0,hal=0,vig=0,dist=0,veil=0)
        for k,v in L.items(): pw('cv'+k,cube(v,mx)); p[k]='cv'+k
        pw('cvCa',g3(caustic()),70,'4:2:0'); p['Ca']='cvCa'; h,w=next(iter(L.values())).shape[:2]; p['Dp']='dpcavelg'; S['cave']=dict(dz=depth('cavelg',B),i=11,w=w,h=h,max=mx,look=look('cave'),p=p)
    if 'cellar' in which:
        mx=6.; p={}; 
        for j in range(3):
            L=lamps(f'cel{j}','cellar'); L['sky']=L['sky']+L.pop('amb'); 
            for k in('sunA','sunB','sky','lamp'): n=f's{j}{k}'; pw('cl'+n,cube(L[k],mx)); p[n]='cl'+n; h,w=L[k].shape[:2]
        L=lamps('chalk','cellar',True); L['sky']=L['sky']+L.pop('amb')
        for k in('sunA','sunB','sky','lamp'): pw('clc'+k,cube(L[k],mx)); p['c'+k]='clc'+k
        pw('clBu',g3(tile()),60,'4:2:0'); p['Bu']='clBu'; c=cams('cellar')[12]; P=lambda X:(lambda d:(.5+(d@np.array(c['r']))/(d@np.array(c['f']))*42/36,.5-(d@np.array(c['u']))/(d@np.array(c['f']))*42/20.25))(np.array(X,float)-np.array(c['p'])); a=P((118,16,-86)); b=P((118,214,-86)); l=P((6,120,-86)); rr=P((230,120,-86)); r=np.random.default_rng(7); mk=[]
        for d in range(21):
            g,i=divmod(d,5); X=-322.+g*58
            if i<4: A=[X+i*9.6+r.normal()*.8,284+r.normal()*1.5]; Bb=[X+i*9.6+r.normal()*1.6,318+r.normal()*2]
            else: A=[X-6.,288+r.normal()*2]; Bb=[X+35.,315+r.normal()*2]
            mk.append([[round(v,2) for v in A],[round(v,2) for v in Bb]])
        p['Dp']='dpcel2'; S['cellar']=dict(dz=depth('cel2',B),i=12,w=w,h=h,max=mx,look=look('cellar'),p=p,cr=[.08,.14,.46,.30],marks=mk,jar=[round((l[0]+rr[0])/2,4),round((a[1]+b[1])/2,4),round((rr[0]-l[0])/2,4),round((a[1]-b[1])/2,4)])
    if 'tray' in which:
        L=lamps('traylg','tray'); mx=4.; p={}; L['d']=L.pop('card')+L.pop('amb'); L={'a':L['s-1'],'b':L['s0'],'c':L['s1'],'d':L['d']}
        for k,v in L.items(): pw('tr'+k,cube(v,mx)); p[k]='tr'+k; h,w=v.shape[:2]
        m=load(O+'tray_mask.exr')['rgb']; m=lens(m,ca=0,bloom=0,hal=0,vig=0,dist=0,veil=0); pw('trMk',(np.clip(m,0,1)*255).astype(np.uint8),70); p['Mk']='trMk'; c=cams('tray')[12]; P=lambda X:(lambda d:(.5+(d@np.array(c['r']))/(d@np.array(c['f']))*42/36,.5-(d@np.array(c['u']))/(d@np.array(c['f']))*42/20.25))(np.array(X,float)-np.array(c['p'])); sl=[]
        for j in range(4):
            for i in range(3): x,z=118.+(i-1)*59.2,(j-1.5)*59.2; o=P((x,30.5,z)); e=P((x+24.,30.5,z)); f=P((x,30.5,z+24.)); sl.append([round(o[0],4),round(o[1],4),round(max((e[0]-o[0])*1.7778,abs(f[1]-o[1])),4)])
        S['tray']=dict(i=12,w=w,h=h,max=mx,look=look('tray'),p=p,sl=sl)
    return S,B
if __name__=='__main__':
    M=dict(vig=VIG,shots={},cam={k:cams(k) for k in N},slices=slices(),live=lights(),row=[[(i-2)*235.,0.,-(i-2)*190.] for i in range(5)],slots=[[118.+(i-1)*59.2,(j-1.5)*59.2] for j in range(4) for i in range(3)]); B={}
    W3=[s[1:] for s in SHOTS if s[0]=='@']; SHOTS=[s for s in SHOTS if s[0]!='@']
    if W3: M['sets'],b=sets(W3); B.update(b); print('sets',{k:len(v)//1024 for k,v in b.items()})
    for s in SHOTS:
        q=shot(s)
        if q: M['shots'][s]=q[0]; B.update(q[1])
    high(M,B); dense(M,B)
    q=turn()
    if q: M['shots']['turn']=q[0]; B.update(q[1]); M['turn']=q[2]
    M['soft']={}
    for s,nm,t in(('t1','hero',0),('row','row0',4),('row','row1',14),('row','row2',24),('row','row3',34),('row','row4',44),('dusk','dusk',0)):
        p=O+f'mask_{nm}.exr'
        if os.path.exists(p): a=np.clip(load(p)['rgb'][...,0],0,1); a=cv2.dilate(a,np.ones((5,5),np.uint8)); a=cv2.GaussianBlur(a,(0,0),3.2); B['sf'+nm]=avif(g3((a*255).astype(np.uint8)),50); M['soft'].setdefault(s,[]).append(dict(t=t,b='sf'+nm))
    o=0; ix={}
    with open(PK+'film.bin','wb') as fh:
        for k,b in B.items(): ix[k]=[o,len(b)]; fh.write(b); o+=len(b)
    M['ix']=ix; json.dump(M,open(PK+'film.json','w'),separators=(',',':')); print('total',round(o/1048576,2),'MB, json',os.path.getsize(PK+'film.json')//1024,'KB'); print(M['slices'])
