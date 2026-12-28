import sys; sys.path.insert(0,'/home/claude/og/site/tools'); from assets import *
T='/home/claude/og/tex/'; ZN=['a1','a2','z1','z2','z3','z4','z5','z6','b1','b2','b3']; MQ=['m1','m2','m3','m4','m5','m6']
only=[a for a in sys.argv[1:] if not a.startswith('-')]
for i,k in enumerate(('board','panel','floor','cut','earth','oak')):
    for s,q in (('a',82),('n',86)):
        c=f'{CACHE}t_{k}_{s}_{q}.webp'
        if not os.path.exists(c): open(c,'wb').write(webp(cv2.imread(T+f'{k}_{s}.png')[...,::-1],q))
        add(f't:{k}:{s}',open(c,'rb').read(),w=2048)
for i,k in enumerate(('ply','pine','gravel','lime','plaster','rust')):
    for s,q in (('a',84),('n',88)):
        c=f'{CACHE}t_{k}_{s}_{q}.webp'
        if not os.path.exists(c): im=cv2.imread(T+f'{k}_{s}.png')[...,::-1]; im=im if im.shape[0]==1024 else cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA); open(c,'wb').write(webp(np.ascontiguousarray(im),q))
        add(f't:{k}:{s}',open(c,'rb').read(),w=1024)
import assets; print(' textures',assets.POS//1024,'KB'); lut=np.load(O+'sky.npy'); a=np.ones(lut.shape[:3]+(4,),np.float16); a[...,:3]=lut; add('sky',zlib.compress(a.tobytes(),9))
c=CACHE+'det_72.webp'
if not os.path.exists(c) or os.path.getmtime(c)<os.path.getmtime(T+'detail.png'): open(c,'wb').write(webp(cv2.imread(T+'detail.png'),72))
add('det',open(c,'rb').read(),w=1024); print(' detail',IDX['det']['n']//1024,'KB')
ZM={}
RES={'a1':2048,'a2':2048,'z3':2048,'b1':2048}; WPX={'hero':1600,'z3':760,'z5':700,'z6':760}
for z in ZN:
    if only and z not in only: continue
    m=pickle.load(open(O+z+'_meta.pkl','rb')); geo(z,m['nc']); soup(z); caster(z); n=light(z,m['rows'],m['probe'],maxres=RES.get(z,1536)); pl=[]
    for p in m['plates']:
        w=WPX.get(p['name'],{'a2':1500,'z4':300,'b1':640,'b2':440}.get(z,700)); sdf(p['name'],p['geom'],p['rect'],w,p['rng']); pl.append(dict(s=p['name'],o=[float(v) for v in p['o']],u=[float(v) for v in p['u']],v=[float(v) for v in p['v']],w=[float(v) for v in p['w']],th=p['th'],soft=p['soft'],mg=p.get('frame',.12),free=int('frame' in p),lock=p.get('lock'),size=[float(v) for v in p['size']] if 'size' in p else None))
    ZM[z]=dict(keys=m['keys'] if n==4 else [m['keys'][1]],light=dict(p=m['light']['power'],c=m['light']['color']),plates=pl,trees=[dict(p=[float(v) for v in t['pos']],s=t['s'],r=t['rot'],o=t['only']) for t in m['trees']],refs=m['refs'])
PEND.append(('type',np.zeros((496,1536),np.uint8),[0,0,1,1],.12))
for z in MQ:
    if only and z not in only: continue
    geo(z); light(z,cres=128,q=84)
import olive; t=olive.make(4); v=np.array(t.v,np.float32); n=np.array(t.n,np.float32); uv=np.array(t.uv,np.float32); w_=np.array(t.w,np.float32); buf=np.concatenate([v,n,uv,w_[:,None]],1).astype(np.float32); ix=np.array(t.f,np.uint32).astype(np.uint16)
q=np.zeros((len(v),14),np.uint8); buf=buf.astype(np.float16); add('trunk',zlib.compress(b''.join(buf[:,i].tobytes() for i in range(9))+ix.tobytes(),9),nv=len(v),ni=ix.size); L=np.zeros((len(t.leaf),12),np.float32); r=np.random.default_rng(1)
for i,(p,d,nn,l,fl) in enumerate(t.leaf): L[i]=[*p,l,*d,fl,*nn,r.random()]
L=L.astype(np.float16); add('leaves',zlib.compress(b''.join(L[:,i].tobytes() for i in range(12)),9),n_=len(L)); print(' tree',(IDX['trunk']['n']+IDX['leaves']['n'])//1024,'KB'); IDX['zones']=ZM; write('/home/claude/og/site/dev/assets.bin')
s={}; 
for k,e in IDX.items():
    if isinstance(e,dict) and 'n' in e: s[k.split(':')[0]]=s.get(k.split(':')[0],0)+e['n']
print({k:v//1024 for k,v in s.items()})
