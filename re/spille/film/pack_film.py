# light from Blender -> small files for the page: one sharp picture in log code, and for every lamp its share of the light
import sys,os,json,glob,io; sys.path.insert(0,'/home/claude/work/film'); import numpy as np, cv2, OpenEXR; from PIL import Image
CPU='/root/claude-blend/out/re_spille/film/'; GPU='/mnt/user-data/uploads/claude-blend/out/re_spille/film/'; OUT='pk/'; FIXT=1798498600; K=100.; LM=np.log2(1+16*K); META=json.load(open(OUT+'meta.json')) if os.path.exists(OUT+'meta.json') else {}
def src(n):
    for d in (GPU,CPU,CPU+'px/'):
        if os.path.exists(d+n): return d+n
    raise FileNotFoundError(n)
def rd(n):
    f=OpenEXR.File(src(n)); G={}
    for q in f.parts:
        for k,v in q.channels.items(): G[q.name() if k in('RGB','RGBA') and len(f.parts)>1 else k]=v.pixels.astype(np.float32)
    if len(G)==1: return list(G.values())[0]
    return G
def rgb(a): return np.maximum(a[...,:3],0)
def enc(x,seed=0): r=np.random.default_rng(seed); v=np.log2(1+np.minimum(x,16.)*K)/LM; return np.clip(v*255+r.uniform(0,1,v.shape[:2]+(1,))*0+.5,0,255).astype(np.uint8)
def save(name,a,q=62,sub='4:4:4'):
    im=Image.fromarray(a); p=OUT+name+'.avif'; im.save(p,quality=q,subsampling=sub if a.ndim==3 else '4:0:0',speed=4,range='full'); print('  ',name,a.shape,os.path.getsize(p)//1024,'KB'); return p
def lo(a,w):
    w=min(w,a.shape[1]); h=round(a.shape[0]*w/a.shape[1]); return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
def glassfix(im):   # the first machine picture was lit by lamp boxes with square corners; the new boxes follow the print
    o=cv2.imread('/tmp/back_lf_old.png',-1); 
    if o is None: return im
    n=cv2.imread('tex/back_lf.png',-1).astype(np.float32); o=o.astype(np.float32); r=np.clip(((n+1)/(o+1))**1.25,.3,3.5); h,w=im.shape[:2]; C=np.array([-66.,-160.,8.]); f=np.array([-22.5,-12.,1.])-C; f/=np.linalg.norm(f); R_=np.cross(f,[0,0,1]); R_/=np.linalg.norm(R_); U=np.cross(R_,f); k=27/57.
    X,Y=np.meshgrid((np.arange(w)+.5)/w*2-1,1-(np.arange(h)+.5)/h*2); D=f+R_*k*X[...,None]+U*k/(16/9)*Y[...,None]; t=(-19.3-C[1])/D[...,1]; gx=(C[0]+D[...,0]*t+37)/74*r.shape[1]-.5; gy=(26.625-C[2]-D[...,2]*t)/39.2*r.shape[0]-.5
    q=cv2.remap(cv2.GaussianBlur(r,(0,0),1.6),gx.astype(np.float32),gy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=1.); print('   lamp boxes redrawn on',round(float((abs(q-1)>.02).mean())*100,1),'%'); return im*q[...,None]
def zpack(name,z,W=960):   # z is one over the distance; near things carry a margin with them, so that an outline moves as one piece and never frays
    w=min(W,z.shape[1]); z=cv2.resize(z,(w,round(z.shape[0]*w/z.shape[1])),interpolation=cv2.INTER_AREA); z=cv2.medianBlur(z.astype(np.float32),3); a,b=float(np.percentile(z,.5)),float(np.percentile(z,99.5)); n=np.clip((z-a)/(b-a),0,1); L=max(z.shape); r=max(2,round(L*.0095)); n=cv2.dilate(n,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))); n=cv2.GaussianBlur(n,(0,0),L*.0042); n=cv2.resize(n,(w//2,z.shape[0]//2),interpolation=cv2.INTER_AREA); save(name+'_z',(np.clip(n,0,1)*255+.5).astype(np.uint8),66); return [a,b]
def station(name,f,groups,w=1280,q=88,qs=64,exp=1.,mx=2880):
    G=rd(f); g=[rgb(G[k])*exp for k in groups]
    if name=='mach' and os.path.getmtime(src(f))<FIXT: g[groups.index('back')]=glassfix(g[groups.index('back')])
    D=sum(g); 
    if D.shape[1]>mx: D=lo(D,mx)
    save(name,enc(D),q); L=[lo(x,w) for x in g]; S=sum(L)+1e-7
    for i,x in enumerate(L): save(f'{name}_{i}',(np.sqrt(np.clip(x/S,0,1))*255+.5).astype(np.uint8),qs)
    META[name]=dict(n=len(g),g=groups,w=D.shape[1],h=D.shape[0]); d=G.get('depth.V')
    if d is not None: META[name]['z']=zpack(name,1/np.clip(np.where(d>1e6,1e6,d),1.,1e6))
def sign(k):   # the lettering is its own sheet in front of the room: its outline, the room without it, and how far each of them is
    a=rd(k+'_a.exr'); al=np.clip(a[...,3],0,1); im=Image.fromarray((al*255+.5).astype(np.uint8)); im.save(OUT+k+'_a.avif',quality=84,subsampling='4:0:0',speed=4,range='full'); print('  ',k+'_a',al.shape,os.path.getsize(OUT+k+'_a.avif')//1024,'KB')
    d=OpenEXR.File(CPU+'z/%s.exr'%k).parts[0].channels['depth.V'].pixels.astype(np.float32); A,B=META[k]['z']=zpack(k,1/np.clip(d,1.,1e6)); D=OpenEXR.File(src(k+'.exr')); q=[x for x in D.parts for c in x.channels if c=='depth.V'][0].channels['depth.V'].pixels.astype(np.float32); q=cv2.resize(q,(al.shape[1],al.shape[0]),interpolation=cv2.INTER_NEAREST); META[k]['zs']=round(float(np.clip((np.median(1/q[al>.99])-A)/(B-A),0,1)),4); print('   sign at',META[k]['zs'],'distance',round(float(np.median(q[al>.99]))))
def zmap(n,f=None):   # distances of a set that has no lamp groups, for the parallax
    d=OpenEXR.File(CPU+'z/%s.exr'%(f or n)).parts[0].channels['depth.V'].pixels.astype(np.float32); META[n+'_z']=zpack(n,1/np.clip(d,1.,1e6))
def single(name,f,q=88,exp=1.,mx=2880): a=rgb(rd(f))*exp; a=lo(a,mx) if a.shape[1]>mx else a; save(name,enc(a),q); META[name]=dict(w=a.shape[1],h=a.shape[0])
def grid(name,f,ref,n,w=960,q=42,top=4.):
    a=rgb(rd(f%0)); w=min(w,a.shape[1]); R=lo(rgb(rd(ref)),w).mean(2)+2e-4
    fit=lambda x: x if x.shape==R.shape else cv2.resize(x,(R.shape[1],R.shape[0]),interpolation=cv2.INTER_LINEAR)
    for i in range(n): a=fit(lo(rgb(rd(f%i)),w).mean(2)); save(f'{name}_{i}',(np.sqrt(np.clip(a/R/top,0,1))*255+.5).astype(np.uint8),q)
    META[name]=dict(n=n,top=top)
    if name=='sun':   # how bright the wall behind the text gets
        S=rgb(rd(ref)); B=dict(wall=(.08,.42,.03,.55),wallv=(.03,.17,.64,.90)); cut=lambda a,b: a[int(a.shape[0]*b[0]):int(a.shape[0]*b[1]),int(a.shape[1]*b[2]):int(a.shape[1]*b[3])]   # behind the text, wide and upright
        for k,b in B.items(): META[name][k.replace('wall','sky')]=[float(x) for x in cut(S,b).mean((0,1))]; META[name][k]=[]
        for i in range(n):
            a=rgb(rd(f%i))
            for k,b in B.items(): META[name][k].append(round(float(cut(a,b).mean()),4))
def glasses():
    L=json.load(open(src('plates/lay.json')))
    for i in range(8):
        a=rd(f'plates/l{i}.exr'); al=np.clip(a[...,3],0,1); c=rgb(a); save(f'pl{i}',enc(c),88); save(f'pl{i}_a',(al*255+.5).astype(np.uint8),84)
    META['plates']=L; single('plbg','plates/bg.exr',78,mx=1440)
def head():
    a=rd('paper_h.exr'); al=np.clip(a[...,3],0,1); a=a[...,:3]*(al>.002)[...,None]; w=min(1440,a.shape[1]); save('paper_h',enc(lo(np.maximum(a,0),w)),60); save('paper_h_a',(lo(al,w)*255+.5).astype(np.uint8),70); META['paper']=json.load(open('/root/claude-blend/out/re_spille/film/paper_prof.json'))
def knob(k='knob'):
    j=json.load(open(src(k+'/knob.json'))); META[k]=j
    for i in range(6): save(f'{k}_{i}',enc(rgb(rd(f'{k}/{i}.exr'))),80)
def flat():
    im=Image.open('tex/drums.jpg').convert('RGB'); im.save(OUT+'drums.avif',quality=66,subsampling='4:4:4',speed=3); print('   drums',im.size,os.path.getsize(OUT+'drums.avif')//1024,'KB')
    Image.open('tex/digits.png').convert('RGB').save(OUT+'digits.png',optimize=True)
    import shutil
    for f in ('main_ids.svg','reels.svg','main_art.svg'): shutil.copy('gen/'+f,OUT+f)
    for f in ('g-spin.mp3','g-stop.mp3'): shutil.copy('../sp/snd/'+f,OUT+f)
R=dict(paper_h=head,knob=knob,flat=flat,hall=lambda:station('hall','hall.exr',['m0','m1','m2','r0','r1','r2','r3','r4','r5','s0','s1','s2','amb']),mach=lambda:station('mach','mach.exr',['g0','g1','g2','g3','g4','back','key','hall']),mach_b=lambda:single('mach_b','mach_b.exr',78,mx=1440),
 torch_f=lambda:single('torch_f','torch_f_full.exr',88),torch_a=lambda:single('torch_a','torch_a_amb.exr',80,mx=1440),torch=lambda:grid('torch','torch/%02d.exr','torch_f_full.exr',28),drums_w=lambda:single('drums_w','drums_w.exr',88),drums_b=lambda:single('drums_b','drums_b.exr',78,mx=1440),plates=glasses,
 bulbs=lambda:station('bulbs','bulbs.exr',['b0','b1','b2','b3','amb']),count_w=lambda:single('count_w','count_w.exr'),count_b=lambda:single('count_b','count_b.exr',78,mx=1440),paper_w=lambda:single('paper_w','paper_w.exr'),paper_b=lambda:single('paper_b','paper_b.exr',78,mx=1440),mirror=lambda:single('mirror','mirror.exr',88),
 pano=lambda:station('pano','pano.exr',['m0','m1','m2','r0','r1','r2','r3','r4','r5','s0','s1','s2','amb'],w=1024,q=86,mx=4096),table_sky=lambda:single('table_sky','table_sky_sky.exr',88),table_lamp=lambda:single('table_lamp','table_lamp_lamp.exr',84,mx=1920),table_scr=lambda:single('table_scr','table_scr_scr.exr',78,mx=1440),sun=lambda:grid('sun','sun/%02d.exr','table_sky_sky.exr',60,w=960,q=40,top=30.))
G13=['m0','m1','m2','r0','r1','r2','r3','r4','r5','s0','s1','s2','amb']
R.update(hall_s=lambda:sign('hall'),hall_v_s=lambda:sign('hall_v'),hall_p=lambda:station('hall_p','hall_p.exr',G13,w=960,mx=1440),hall_v_p=lambda:station('hall_v_p','hall_v_p.exr',G13,w=540,mx=810))
R.update(z=lambda:[zmap(*a) for a in (('drums',),('count',),('paper',),('table','table_sky'),('mirror',),('drums_v',),('count_v',),('mirror_v',))])
R.update(hall_v=lambda:station('hall_v','hall_v.exr',G13,w=720),mach_v=lambda:station('mach_v','mach_v.exr',['g0','g1','g2','g3','g4','back','key','hall'],w=720),mach_v_b=lambda:single('mach_v_b','mach_v_b.exr',78,mx=810),torch_v_f=lambda:single('torch_v_f','torch_v_f_full.exr',88,mx=1620),torch_v_a=lambda:single('torch_v_a','torch_v_a_amb.exr',80,mx=810),torch_v=lambda:grid('torch_v','torch_v/%02d.exr','torch_v_f_full.exr',28,w=540),
 drums_v_w=lambda:single('drums_v_w','drums_v_w.exr',88,mx=1920),drums_v_b=lambda:single('drums_v_b','drums_v_b.exr',78,mx=960),mirror_v=lambda:single('mirror_v','mirror_v.exr',88,mx=1620),count_v_w=lambda:single('count_v_w','count_v_w.exr',88,mx=1620),count_v_b=lambda:single('count_v_b','count_v_b.exr',78,mx=810),knob_v=lambda:knob('knob_v'))
if __name__=='__main__':
    for n in sys.argv[1:]: print(n); R[n](); json.dump(META,open(OUT+'meta.json','w'))
