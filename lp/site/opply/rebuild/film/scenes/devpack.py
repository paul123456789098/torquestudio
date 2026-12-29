# reels for the page. Takes the best picture there is of every frame: final from the Mac, else a draft
import sys,os,glob; sys.path.insert(0,'/home/claude/work/film'); from pack import pack; from grade import look; from lids import tidy,width
O='/home/claude/work/film/out/'; M='/home/claude/work/film/mac/'; D='/home/claude/work/dev2/a/'
gf=lambda n:'no' if n in ('r','p_r') else (lambda p:p if os.path.exists(p) else None)('/home/claude/work/film/gf_'+n+'.npz')
def join(n,fp,fr,h='2'):
    """motion between whole frames and halves, whatever of the halves is there"""
    import numpy as np; a,b=[np.load('/home/claude/work/film/gf_'+x+'.npz') for x in (n+h,n)]; A,B=[{(round(float(p),1),round(float(q),1)):i for i,(p,q) in enumerate(zip(x['n'][:-1],x['n'][1:]))} for x in (a,b)]; o=[]
    for p,q in zip(fr[:-1],fr[1:]): k=(round(float(p),1),round(float(q),1)); o.append(a['f'][A[k]] if k in A else b['f'][B[k]])
    P='/home/claude/work/film/gf_'+n+'_j.npz'; np.savez_compressed(P,f=np.stack(o)); return P
def mt(n,k):
    import numpy as np; p='/home/claude/work/film/mt_'+n+'.npz'
    if not os.path.exists(p): return None
    q=np.load(p); return dict(a=q['a'],m=q['m']) if len(q['m'])==k else None
def still(n,fr,path):
    """where the light of the void stands behind the jar only the jar moves, the light does not"""
    import numpy as np; from grade import alone; q=np.load(path)['f'].astype(np.float32); N,h,w=q.shape[:3]; b=n[-1]; vd=(lambda f:max(0.,min(1.,(f-34)/11.))) if b=='s' else (lambda f:1-max(0.,min(1.,(f-20)/11.))); st=lambda t:t*t*(3-2*t)
    for i in range(N):
        k=max(st(vd(fr[i])),st(vd(fr[i+1])))
        if k>.01: m=np.maximum(alone(n,fr[i],w,h),alone(n,fr[i+1],w,h)); m=np.clip(m*1.6,0,1)*k+(1-k); q[i]*=m[...,None]
    P='/home/claude/work/film/gf_'+n+'_q.npz'; np.savez_compressed(P,f=q.astype(np.float16)); return P
def pick(frames,dirs):
    have={}
    for d in reversed(dirs):
        for p in glob.glob(d+'/[0-9]*.exr'): k=int(os.path.basename(p)[:4]); have[(k-5000)/2 if k>=5000 else k]=p
    ks=sorted(have); return [have[f] if f in have else have[min(ks,key=lambda k:abs(k-f))] for f in frames],sum(f in have for f in frames)
if __name__=='__main__':
    w=int(sys.argv[1]); h=round(w*1050/1920/2)*2; q=int(sys.argv[2])
    for n in sys.argv[3:]:
        meta={}
        if n=='v':
            import json; f0=json.load(open('/home/claude/work/film/sel_v.json')); fp=sorted(f0+[x for x in json.load(open('/home/claude/work/film/halves_v.json')) if os.path.exists(M+'v2/%04d.exr'%(5000+int(round(x*2))))]); s,k=pick(fp,[M+'v2',O+'anv']); a=True; meta=dict(fp=fp); GV=join('v',fp,fp,'h') if len(fp)>len(f0) else gf('v')
        W_,H_=w,h
        if n=='h':
            a=False; s,k=pick(range(13),[M+'h2',M+'s1',O+'shv'])
            if w>=1920 and all('/h2/' in x for x in s): W_,H_=2560,1400   # the first picture is shown at the full sharpness of the screen
        if n=='s': s,k=pick([6]+list(range(21,53)),[M+'s1',O+'shv']); a=False
        if n in 'vhs': print(n,'have',k,'of',len(s)); pack(n,s,a,D+n+'.bin',W_,H_,q,meta=meta,gflow=GV if n=='v' else still('s',[6]+list(range(21,53)),gf('s')) if n=='s' else gf(n),look=[look(n,f) for f in (fp if n=='v' else range(13) if n=='h' else [6]+list(range(21,53)))])
    def many(dirs,fr): 
        s,k=pick(fr,dirs); return s,k
    L2=sorted(list(range(47))+[f+.5 for f in [4,5,6,7,8,9,10,11,12,13]+list(range(20,38))]); P2=sorted(list(range(100,116))+[f+.5 for f in range(103,113)]); full=lambda fr,d:pick(fr,[M+d])[1]==len(fr) if glob.glob(M+d+'/*.exr') else False
    FP={}
    have=lambda f,d:os.path.exists(M+d+'/%04d.exr'%(f if f==int(f) else 5000+int(round(f*2))))
    if all(have(f,'ln2') for f in range(47)): FP['l']=[f for f in L2 if have(f,'ln2')]
    if full(P2,'ai'): FP['p']=[f-100 for f in P2]
    J=dict(l=(FP['l'] if 'l' in FP else list(range(47)),[M+'ln3',M+'ln2',O+'lnv'],False),k=(list(range(46,60)),[M+'ln3',M+'ln2',O+'lnv'],True),u=(list(range(53)),[M+'su3',M+'su2',O+'suv'],False),p=(P2 if 'p' in FP else list(range(100,116)),[M+'ai',O+'aiv'],False),c=(list(range(18)),[M+'ai',O+'aiv'],True),r=(list(range(20)),[M+'rc',O+'rcv'],False),f=(list(range(60,86)),[M+'fi',O+'fiv'],False))
    for n in sys.argv[3:]:
        if n in J:
            fr,ds,lp=J[n]; s,k=pick(fr,ds); print(n,'have',k,'of',len(s)); pack(n,s,False,D+n+'.bin',w,h,q,look=[look(n,f) for f in fr],loop=lp,gflow=(lambda g:still('l',fr,g) if n=='l' else g)(join(n,FP[n],J[n][0]) if n in FP else gf(n)),meta=dict(fp=FP[n]) if n in FP else {},matte=mt(n,len(s)))
        if n=='z':
            import json,struct,io; from pack import *; s,k=pick(range(5),[M+'zm',O+'zmv']); b=[]
            for i,p in enumerate(s):
                g=look('z',i); g.pop('void'); a=film(opened(lacquer(tidy(load(p),width(i,0))),**g.pop('open')),**{**LOOK,**g}); W=2560 if w>1200 else 1280; H=round(W/(1.25 if i==4 else 1.8286)/2)*2; a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA if a.shape[1]>W else cv2.INTER_CUBIC); f=io.BytesIO(); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f,'AVIF',quality=q,speed=6,subsampling='4:4:4'); b.append(f.getvalue())
            hd=dict(n=5,w=W,h=H,a=0,loop=0,f=[]); o=0
            for x in b: hd['f'].append([o,len(x)]); o+=len(x)
            j=json.dumps(hd,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open(D+'z.bin','wb').write(struct.pack('<I',len(j))+j+b''.join(b)); print('z have',k,round(o/1e6,2),'MB')
