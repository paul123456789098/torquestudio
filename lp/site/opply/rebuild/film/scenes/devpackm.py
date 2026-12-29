# reels of the upright film: python3 devpackm.py WIDTH QUALITY names
import sys,os,glob,json,struct,io; sys.path.insert(0,'/home/claude/work/film'); from pack import *; from devpack import pick,gf,mt,still; from grade import look; from lids import tidy,width
O='/home/claude/work/film/out/'; M='/home/claude/work/film/mac/'; D='/home/claude/work/dev2/a/p_'
P=json.load(open('/home/claude/work/film/sel_p.json')); w=int(sys.argv[1]); h=round(w*1560/720/2)*2; q=int(sys.argv[2])
FULL=lambda d,f:os.path.exists(M+d+'/%04d.exr'%f)
J=dict(h=(list(range(13)) if FULL('psh',11) else [0,2,4,6,8,10,12],[M+'psh',O+'pshv'],0,0,lambda f:f),s=([6]+list(range(21,53)),[M+'psh',O+'pshv'],0,0,lambda f:0 if f==6 else f-20),v=(P['v'],[M+'pb',O+'pbv'],1,0,lambda f:f),l=(P['l'],[M+'pln3',M+'pln',O+'plnv'],0,0,lambda f:f),k=(list(range(46,60,2)),[M+'pln3',M+'pln',O+'plnv'],0,1,None),u=(P['u'],[M+'psu',O+'psuv'],0,0,lambda f:f),p=(list(range(100,116)),[M+'pai',O+'paiv'],0,0,lambda f:f-100),c=(list(range(0,18,2)),[M+'pai',O+'paiv'],0,1,None),r=(list(range(20)),[M+'prc',O+'prcv'],0,0,lambda f:f),f=(P['f'],[M+'pfi',O+'pfiv'],0,0,lambda f:f-60))
for n in sys.argv[3:]:
    if n=='z':
        s,k=pick(range(5),[M+'pzm',O+'pzmv']); b=[]; W=min(1080,w*3//2)
        for i,p in enumerate(s): g=look('z',i); g.pop('void'); a=film(opened(lacquer(tidy(load(p),width(i,1))),**g.pop('open')),**{**LOOK,**g}); ww=round(W*(1.6 if i==4 else 1)/2)*2; H=round(ww/(.8 if i==4 else 720/1560)/2)*2; a=cv2.resize(a,(ww,H),interpolation=cv2.INTER_AREA if a.shape[1]>ww else cv2.INTER_CUBIC); f=io.BytesIO(); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f,'AVIF',quality=q,speed=6,subsampling='4:4:4'); b.append(f.getvalue())
        hd=dict(n=5,w=W,h=0,a=0,loop=0,f=[]); o=0
        for x in b: hd['f'].append([o,len(x)]); o+=len(x)
        j=json.dumps(hd,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open(D+'z.bin','wb').write(struct.pack('<I',len(j))+j+b''.join(b)); print('z have',k,round(o/1e6,2),'MB'); continue
    fr,ds,al,lp,m=J[n]; s,k=pick(fr,ds); print(n,'have',k,'of',len(s)); pack('p_'+n,s,bool(al),D+n+'.bin',w,h,q,loop=bool(lp),meta={} if lp else dict(fp=[m(f) for f in fr]),gflow=(lambda g:still('p_'+n,fr,g) if n in 'sl' else g)(gf('p_'+n)) if n!='h' or len(fr)==13 else None,matte=mt('p_'+n,len(s)),look=[look(n,f,'p_') for f in fr])
