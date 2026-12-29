import sys,re,json; from assets import *
from PIL import Image
which=sys.argv[1:]
def bloomed(x,k):
    br=np.minimum(np.maximum(x-1.1,0),14); return np.minimum(x,PL.M)+.10*F.G(br,9*k)+.055*F.G(br,38*k)+.03*F.G(br,150*k)+F.G(br.max(2),15*k)[...,None]*np.array([.085,.018,.004],'f')
def lay(D,n): return F.one(f'{D}_{n}.exr')
def mist(D): m=lay(D,'Mist'); return m[...,0] if m.ndim==3 else m
if 'F' in which:
    D=sys.argv[sys.argv.index('F')+1]; w=lay(D,'flat').shape[1]; k=w/3024
    PL.put(lay(D,'flat'),OUT+'f_flat.webp',None,84)
    for n,wd in(('m0',2074),('m2',2074),('m1',1300),('m3',1300)): x=lay(D,n); PL.put(bloomed(x,k) if n in('m0','m2') else x,OUT+f'f_{n}.webp',wd,84)
    a=lay(D,'amb'); m=mist(D); h=a.shape[0]; y0=int(.094*h); far=(m>.995)[...,None]; sky=a[int(.05*h):int(.085*h)].mean((0,1)); yy=np.arange(h)[:,None,None]; hz=np.exp(-np.maximum(yy-y0,0)/(.030*h))*(yy>=y0-1); up=np.exp(-np.maximum(y0-yy,0)/(.05*h))*(yy<y0)
    a=a+far*(hz*sky*np.array([1.05,.95,.90],'f')*1.0+up*sky*np.array([.55,.36,.22],'f')*.9+hz*sky*np.array([.55,.36,.22],'f')*.9); PL.put(a.astype('f'),OUT+'f_amb.webp',2592,84); PL.depth(m,20,320,OUT+'f_d.webp',1152,40)
if 'Q' in which:
    D='/home/claude/work/film/full/q2'; PL.put(lay(D,'amb'),OUT+'q_amb.webp',None,86); PL.put(lay(D,'on')*.055*20,OUT+'q_on.webp',2160,82); PL.depth(mist(D),1,60,OUT+'q_d.webp',2880,5)
    meta['lamps']=json.loads(re.search(r'LAMPS (\[\[.*\]\])',open(D+'.log').read()).group(1)); save()
if 'L' in which:
    D='/home/claude/work/film/full/l'; PL.put(lay(D,'amb'),OUT+'l_amb.webp',None,84); PL.put(lay(D,'led'),OUT+'l_led.webp',None,86); PL.depth(mist(D),.5,200,OUT+'l_d.webp',2160,.6)
if 'J' in which:
    D='/home/claude/work/film/full/j'; PL.put(lay(D,'amb'),OUT+'j_amb.webp',None,86); PL.put(lay(D,'led'),OUT+'j_led.webp',None,84); PL.depth(mist(D),5,260,OUT+'j_d.webp',2160,20)
if 'logos' in which:
    s=Image.open('/home/claude/work/app/assets/logos.webp').convert('RGBA'); CW,CH=512,155; A=Image.new('RGB',(CW*4,CH*4),(0,0,0)); av=[]
    for i in range(14):
        c=s.crop(((i%4)*512,(i//4)*256,(i%4)*512+512,(i//4)*256+256)); b=c.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox(); c=c.crop(b); bg=(2,123,91) if i==2 else (240,242,245)
        k=min(CW*.74/c.width,CH*.66/c.height); c=c.resize((round(c.width*k),round(c.height*k)),Image.LANCZOS); t=Image.new('RGB',(CW,CH),bg); t.paste(c,((CW-c.width)//2,(CH-c.height)//2),c); A.paste(t,((i%4)*CW,(i//4)*CH)); av.append(np.asarray(t,'f').mean((0,1)))
    A.save(OUT+'l_pic.webp',quality=90,method=6); av=np.array(av)[None]; av=np.repeat(np.repeat(av,4,0),16,1); av=(cv2.blur(np.concatenate([av,av,av],1),(25,1))[:,224:448]/255.)**2*255; cv2.imwrite(OUT+'l_avg.png',av[:,:,::-1].astype('uint8')); print('logos',os.path.getsize(OUT+'l_pic.webp'))
if 'S' in which:
    D='/mnt/user-data/uploads/claude-blend/out/re_tx/film/S'; g=lambda i,n:F.one(f'{D}{i}_{n}.exr'); m=mist(D+'0'); sun=[]
    for i in range(5): x=F.air(g(i,'sun')+g(i,'sky'),m,AIR,.5,206)*2**EVB; sun.append(x)
    PL.put(sun[0],OUT+'s_c.webp',None,85); PL.put(sun[4],OUT+'s_o.webp',None,85)
    half=lambda x,w:cv2.resize(x,(w,round(x.shape[0]*w/x.shape[1])),interpolation=cv2.INTER_AREA)
    PL.put(np.vstack([half(sun[i],1920) for i in(1,2,3)]),OUT+'s_m.webp',None,82)
    k=sun[0].shape[1]*29/33/3024; x=sun[0]; br=np.minimum(np.maximum(x-1.1,0),14); bl=.10*F.G(br,9*k)+.055*F.G(br,38*k)+.03*F.G(br,150*k)+F.G(br.max(2),15*k)[...,None]*np.array([.085,.018,.004],'f'); PL.put(bl,OUT+'s_b.webp',480,90)
    for n,o,w in(('masts','s_mast',1920),('dawn','s_dawn',1920),('sky','s_sky',1440)): PL.put(np.vstack([half(g(i,n),w) for i in(0,2,4)]),OUT+o+'.webp',None,82)
    PL.depth(m,.5,206,OUT+'s_d.webp',960,30)
if 'cell' in which:
    c=cv2.imread('/home/claude/work/film/out/cell.png')[:,:,::-1]; id_=c[...,0].astype('i4')*256+c[...,1]; k=np.ones((3,3),'uint8')
    for _ in range(3): d=cv2.dilate(id_.astype('f'),k).astype('i4'); id_=np.where(id_==0,d,id_)
    q=id_[1::2,1::2]; o=np.zeros(q.shape+(3,),'uint8'); o[...,2]=q>>8; o[...,1]=q&255; cv2.imwrite(OUT+'s_cell.webp',o,[cv2.IMWRITE_WEBP_QUALITY,101]); print('cell',o.shape,os.path.getsize(OUT+'s_cell.webp'))
