# the lab: rendered light -> graded frames -> av1 reels. python3.13 media.py [name ...]   finals are taken where they are, rehearsal frames stand in for the rest
import sys,os,glob,json,time; sys.path.insert(0,'/home/claude/film'); sys.path.insert(0,'/home/claude/w2/tools')
from grade import *; import enc
FIN='/home/claude/film/fin'; PRX='/tmp/prox'
def cool_reds(d,k):
    """the red rock on the horizon, held back"""
    if not k: return d
    l=d.mean(2,keepdims=True); m=np.clip((d[...,:1]-np.maximum(d[...,1:2],d[...,2:3]))/.16,0,1)*np.clip((.72-l)/.25,0,1); return d+(l*np.array((1.03,.99,1.02),np.float32)-d)*m*k
DAY=dict(ex=.93,co=1.32,wb=(.975,1.035,1.215)); DAWN=dict(ex=-1.15,co=1.34,wb=(1.0,1.03,.985))
IDS=[*range(0,39,2),39]   # the camera move: every second frame is shot, the page finds the way between them by depth
NUM=dict(ex=.60,co=1.32,wb=(.945,1.05,1.285))
REEL={'focus':dict(n=15,g=DAWN,red=.62,crf=6,gop=5,at=lambda i:('focush' if i%2 else 'focus',i//2)),'dolly':dict(n=len(IDS),at=lambda i:('dolly',IDS[i]) if i else ('focus',4),ids=IDS,g=DAWN,red=.62,crf=9,gop=8,size=(2560,1400)),'cast':dict(n=43,at=lambda i:('melt' if os.path.exists(f'{FIN}/melt/{i+6:03d}.exr') else 'cast',i+6),start=6,g=DAY,crf=10,gop=7),'nums':dict(n=13,g=NUM,crf=8,gop=7)}
# big single plates for the places where the film stands still
KEY={'kfocus':('focus',[4],DAWN,.62,5),'knums':('nums',[0,3,6,9,12],NUM,0,6),'kcast':('cast',[48],DAY,0,6),'kdust':('cast',[3],DAY,0,6)}; KW,KH=3072,1680
def src(name,i):
    for r,q in ((FIN,2),(PRX,1)):
        p=f'{r}/{name}/{i:03d}.exr'
        if os.path.exists(p): return p,q
    return None,0
def reel(name):
    c=REEL[name]; at=c.get('at',lambda i:(name,i)); S=[src(*at(i)) for i in range(c['n'])]; have=[i for i,s in enumerate(S) if s[0]]
    if not have: print(name,'nothing yet'); return
    fin=sum(1 for s in S if s[1]==2); W,H=c.get('size',(1920,1050)) if fin==c['n'] or os.environ.get('FULL') else (960,526); T=f'/tmp/gr_{name}'; os.makedirs(T,exist_ok=True); F=[]; tag=json.dumps([c['g'],c.get('red'),[at(i) for i in range(c['n'])]])
    if not os.path.exists(T+'/tag') or open(T+'/tag').read()!=tag: [os.remove(x) for x in glob.glob(T+'/*.png')]; open(T+'/tag','w').write(tag)
    for i in range(c['n']):
        j=min(have,key=lambda k:(abs(k-i),k)); p,q=S[j]; o=f'{T}/{j:03d}_{W}.png'
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(p):
            a=rexr(p); 
            if a.shape[1]!=W: a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA if a.shape[1]>W else cv2.INTER_CUBIC)
            d=cool_reds(grade(np.maximum(a,0),**c['g']),c.get('red',0)); cv2.imwrite(o,(np.clip(d,0,1)[...,::-1]*65535+.5).astype(np.uint16),[cv2.IMWRITE_PNG_COMPRESSION,1])
        F.append(o)
    m=enc.enc(name,F,c['crf'],c['gop'],W,H,preset=4 if fin==c['n'] else 9)
    if c.get('ids'): m['ids']=c['ids']
    if c.get('start'): m['from']=c['start']
    if W>2048: m['codec']='av01.0.13M.10'
    json.dump(m,open(f'/home/claude/w2/media/{name}.json','w'))
def key(name):
    n,I,g,red,crf=KEY[name]; T=f'/tmp/gr_{name}'; os.makedirs(T,exist_ok=True); F=[]
    for i in I:
        p=f'{FIN}/{name}/{i:03d}.exr'; big=os.path.exists(p); p=p if big else src(n,i)[0]
        if not p: print(name,i,'nothing yet'); return
        a=np.maximum(rexr(p),0); a=cv2.resize(a,(KW,KH),interpolation=cv2.INTER_CUBIC if a.shape[1]<KW else cv2.INTER_AREA) if a.shape[:2]!=(KH,KW) else a; d=cool_reds(grade(np.maximum(a,0),**g),red); o=f'{T}/{i:03d}.png'; cv2.imwrite(o,(np.clip(d,0,1)[...,::-1]*65535+.5).astype(np.uint16),[cv2.IMWRITE_PNG_COMPRESSION,1]); F.append(o); print(name,i,'big' if big else 'stand-in')
    m=enc.enc(name,F,crf,1,KW,KH,preset=4); m['codec']='av01.0.13M.10'; m.update({} if name=='kdust' else dict(of=n)); m['ids']=[i*2 if n=='focus' else i-6 if n=='cast' else i for i in I]; json.dump(m,open(f'/home/claude/w2/media/{name}.json','w'))
def white(a):
    # the stone itself is the grey card
    m=np.median(a.reshape(-1,3),0); return (m.mean()/np.maximum(m,1e-4)).astype(np.float32)
def plates(name,files,W,H,crf=24,gop=None,preset=4,wb=None):
    """layers of light, linear: kept as x^(1/2.2) of the share of the brightest"""
    T=f'/tmp/gr_{name}'; os.makedirs(T,exist_ok=True); F=[]; sc=[]
    for k,(p,box) in enumerate(files):
        a=np.maximum(rexr(p),0); a=a*(wb[k] if wb else white(a)); h,w=a.shape[:2]
        if box: x0,x1,y0,y1=box; M=np.float32([[W/(x1-x0),0,-x0*W/(x1-x0)],[0,H/(y1-y0),-y0*H/(y1-y0)]]); a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if (x1-x0)>W else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        elif (w,h)!=(W,H): a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA if w>W else cv2.INTER_CUBIC)
        s=float(min(np.percentile(a,99.95)*1.15,6.)); sc.append(s); o=f'{T}/{k:03d}.png'; cv2.imwrite(o,(np.power(np.clip(a/s,0,1),1/2.2)[...,::-1]*65535+.5).astype(np.uint16),[cv2.IMWRITE_PNG_COMPRESSION,1]); F.append(o)
    m=enc.enc(name,F,crf,gop or len(F),W,H,preset=preset); m['sc']=[round(s,4) for s in sc]; m['codec']='av01.0.13M.10'; json.dump(m,open(f'/home/claude/w2/media/{name}.json','w'))
def best(name,k):
    for r in (FIN,PRX):
        p=f'{r}/{name}/{k}.exr'
        if os.path.exists(p): return p
    return None
def wall():
    N=['env']+[f's{i}' for i in range(9)]; P=[best('wallc',k) for k in N]; P=[best('wall',k) for k in N] if None in P else P
    if None in P: print('wall not ready',[n for n,p in zip(N,P) if not p]); return
    fin=all(p.startswith(FIN) for p in P[1:]); W,H=(2268,2688) if fin else (756,896); plates('wall',[(p,None) for p in P],W,H,crf=12,gop=10,preset=4 if fin else 9)
def pair(name,W,H,w,h,crf=14):
    P=[best(name,k) for k in('env','sun')]
    if None in P: print(name,'not ready'); return
    fin=P[1].startswith(FIN); plates(name,[(p,None) for p in P],W if fin else w,H if fin else h,crf=crf,preset=4 if fin else 9)
def pano():
    P=[best('pano',k) for k in('env','sun')]
    if None in P: print('pano not ready'); return
    fin=P[1].startswith(FIN); a=rexr(P[0]); h,w=a.shape[:2]; n=4; tw=w/n; ov=4*w/8784; TW,TH=(2204,1344) if fin else (552,336); F=[]; G=[white(np.maximum(rexr(p),0)) for p in P]
    for i in range(n):
        for p in P: F.append((p,(i*tw-ov,(i+1)*tw+ov,0,h)))
    plates('pano',F,TW,TH,crf=11,gop=2,preset=4 if fin else 9,wb=G*n)
ALL={**{k:(lambda k=k:key(k)) for k in KEY},'wall':wall,'pano':pano,'table':lambda:pair('table',2268,3072,756,1024,9),'value':lambda:pair('value',2268,2520,756,840,9)}
def poster():
    p,q=src('focus',0); a=rexr(p); a=cv2.resize(a,(1280,700),interpolation=cv2.INTER_AREA if a.shape[1]>1280 else cv2.INTER_CUBIC); d=cool_reds(grade(np.maximum(a,0),**DAWN),.62); cv2.imwrite('/tmp/po.png',(np.clip(d,0,1)[...,::-1]*255+.5).astype(np.uint8)); from PIL import Image; Image.open('/tmp/po.png').save('/home/claude/w2/media/poster.webp',quality=72,method=6); print('poster',os.path.getsize('/home/claude/w2/media/poster.webp')//1024,'KB')
ALL['poster']=poster
def stills():
    from PIL import Image
    import glob
    S={'focus':[0,8],'dolly':[0,5,10,15,20],'cast':[0,2,6,10,14,20,25,30,34,38,42],'kdust':[0],'nums':[0,3,6,9,12],'wall':[0,1,5,9],'pano':list(range(8)),'table':[0,1],'value':[0,1]}; size={}; tot=0; D='/home/claude/w2/media/'
    for f in glob.glob(D+'*_*.webp'): os.remove(f)
    for n,I in S.items():
        fr=sorted(glob.glob(f'/tmp/gr_{n}/*.png')); 
        if n in REEL: w=max(int(x.split('_')[-1][:-4]) for x in fr); have={int(os.path.basename(x)[:3]):x for x in fr if x.endswith(f'_{w}.png')}
        else: have={int(os.path.basename(x)[:3]):x for x in fr}
        for i in I:
            p=have[min(have,key=lambda k:abs(k-i))]; a=cv2.imread(p,cv2.IMREAD_UNCHANGED); h,w=a.shape[:2]; k=min(1,{'wall':1134,'pano':1102,'table':1512,'value':1134}.get(n,1120)/w); W,H=int(round(w*k)),int(round(h*k)); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA) if k<1 else a; b=(a[...,::-1]/257.+np.random.default_rng(i).random((H,W,1))).astype(np.float32); q=f'{D}{n}_{i}.webp'; Image.fromarray(np.clip(b,0,255).astype(np.uint8)).save(q,quality=64,method=6); tot+=os.path.getsize(q); size[n]=[W,H]
    json.dump({**S,'size':size},open(D+'stills.json','w')); print('stills',tot//1024,'KB')
ALL['stills']=stills
if __name__=='__main__':
    for n in sys.argv[1:] or list(REEL)+list(ALL): t=time.time(); (reel(n) if n in REEL else ALL[n]()); print('   ',n,round(time.time()-t,1),'s',flush=True)
