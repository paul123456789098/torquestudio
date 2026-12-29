# packs whatever is rendered: python3 packall.py hero games ...
open('/proc/self/oom_score_adj','w').write('600')
import sys,json,os;sys.path.insert(0,'/home/claude/work/film')
from pack import *
FIN=os.environ.get('FIN','fin/');OUT='web/dist/'
class Lazy:
    """one light at a time: read, clean, hand over"""
    def __init__(s,d): s.d=d;s.alb=d['Denoising Albedo'];s.nor=d['Denoising Normal']
    def __getitem__(s,g): return clean(s.d['Combined_'+g],s.alb,s.nor)
def layers(exr,groups=None): d=parts(exr);return Lazy(d),np.minimum(d['Depth.Z'],1e4),d
def merged(exr):
    d=parts(exr);return clean(d['Combined'][...,:3],d['Denoising Albedo'][...,:3],d['Denoising Normal'][...,:3]),d
def half(x,k=2): return cv2.resize(x,(x.shape[1]//k,x.shape[0]//k),interpolation=cv2.INTER_AREA)
def save(name,k,x,q): b=avif(enc(x),f'{OUT}{name}_{k}.avif',min(94,q+10));print(' ',name,k,x.shape[:2],round(b/1024),'KB',flush=True);return b
def write(name,cam,Z,order,tot,**kw):
    zn=float(np.percentile(Z,.05))*.96;b=aux(Z,cam,zn,f'{OUT}{name}_aux.avif',w=1360 if Z.shape[1]>Z.shape[0] else 640);j={**cam,'asp':Z.shape[1]/Z.shape[0],'zn':zn,'layers':order,**kw};json.dump(j,open(f'{OUT}{name}.json','w'));print(name,'total',round((tot+b)/1024),'KB',flush=True)
def hero():
    c=json.load(open('out/hj.json'));c['rope']=json.load(open('out/hmsh.json'));L,Z,_=layers(FIN+'hero.exr',['env','left','right','bB','bO','bM','fuse']);t=0;order=[]
    for k,q in(('env',76),('left',66),('right',66),('bB',74),('bO',74),('bM',74)): t+=save('hero',k,L[k],q);order.append(k)
    if os.path.exists(FIN+'hero_nr.exr'): x,_=merged(FIN+'hero_nr.exr');t+=save('hero','norope',x,70);order.append('norope')
    F=[k for k in range(12) if os.path.exists(f'{FIN}hero_f{k}.exr')]
    if len(F)==12:
        for k in F: x,_=merged(f'{FIN}hero_f{k}.exr');t+=save('hero',f'f{k}',x,68);order.append(f'f{k}')
    else: t+=save('hero','fuse',half(L['fuse']),68);order.append('fuse')
    if os.path.exists(FIN+'hero_bg.exr'): x,_=merged(FIN+'hero_bg.exr');b=avif(enc(x),OUT+'hero_bg.avif',72);t+=b;print('  bg',round(b/1024))
    if os.path.exists(FIN+'hero_mask.exr'):
        d=parts(FIN+'hero_mask.exr');x=np.clip(d['Combined'][...,:3].astype(np.float32),0,1);x[...,2]=0;b=avif(x,OUT+'hero_rope.avif',92);t+=b;print('  mask',round(b/1024))
    write('hero',c,Z,order,t)
def games():
    c=json.load(open(FIN+'games.json'));G=['env','left','right','sign','run0','run1','run2','reelC','reelL','reelR'];L,Z,_=layers(FIN+'games.exr',G);t=0;order=[]
    def env():
        x=L['env'];f=FIN+'games_fix.exr'
        if os.path.exists(f): # a square lamp mirrored in the paint is taken out
            H,W=x.shape[:2];y=layers(f)[0]['env'];m=np.zeros((H,W),np.float32);x0,y0,x1,y1=.765,.67,.895,.80;m[int(H*(1-y1))+14:int(H*(1-y0))-14,int(W*x0)+14:int(W*x1)-14]=1;m=cv2.GaussianBlur(m,(0,0),5)[...,None];x=x*(1-m)+y*m
        return x+L['left']+L['right']
    for k in('env','sign','run0','run1','run2','reelC','reelL','reelR'): t+=save('games',k,L[k] if k!='env' else env(),74 if k in('env','reelC') else 70);order.append(k)
    write('games',c,Z,order,t)
def coins():
    c=json.load(open(FIN+'coins.json'));G=['env','left','right','warm']+['s%d'%i for i in range(9)];L,Z,_=layers(FIN+'coins.exr',G);t=0;order=[]
    for k in('env','warm'): t+=save('coins',k,L[k] if k!='env' else L['env']+L['left']+L['right']*.18,76);order.append(k)
    lum=lambda x:x@np.array([.42,.45,.13],np.float32)
    for g in range(3): x=np.stack([lum(L['s%d'%(g*3+i)]) for i in range(3)],2);t+=save('coins',f's{g}',x,74);order.append(f's{g}')
    write('coins',c,Z,order,t)
def sky():
    c=json.load(open(FIN+'sky.json'));G=['env','lamps']+['fw%d'%i for i in range(5)];L,Z,_=layers(FIN+'sky.exr',G);t=0;order=[]
    from signs import patch
    for k in G: x=patch(L[k]) if k=='env' else L[k] if k=='lamps' else half(L[k]);t+=save('sky',k,x,82 if k=='env' else 72);order.append(k)
    write('sky',c,Z,order,t)
def after():
    c=json.load(open(FIN+'after.json'));G=['env','left','right','bB','bO','bM','ember','gold'];L,Z,_=layers(FIN+'after.exr',G);t=0;order=[]
    for k in('env','left','right','bB','bO','bM','ember','gold'):
        t+=save('after',k,L[k],74 if k=='env' else 70);order.append(k)
    write('after',c,Z,order,t)
def wall(name='wall',exr=FIN+'wall.exr',js=FIN+'wall.json',rope=FIN+'wall_rope.exr',upd=None,phone=False):
    c=json.load(open(js));L,Z,d=layers(exr,['env','boxes','bulbs']);t=0;hf=half if phone else (lambda x:x)
    def env():
        x=L['env'];f=FIN+'wall_fix.exr'
        if os.path.exists(f) and not phone: # red lamps mirrored in the glass are taken out
            H,W=x.shape[:2];y=layers(f)[0]['env'];m=np.zeros((H,W),np.float32);m[int(H*(1-.172))+16:,int(W*.355)+20:int(W*.85)-20]=1;m=cv2.GaussianBlur(m,(0,0),6)[...,None];x=x*(1-m)+y*m
        return x
    for k,q in(('env',68),('boxes',64),('bulbs',64)): t+=save(name,k,hf(L[k]) if k!='env' else env(),q)
    t+=save(name,'alb',hf(d['Denoising Albedo'][...,:3].astype(np.float32)),60);n=d['Denoising Normal'].astype(np.float32);r=d.get('Denoising Roughness.X');gl=np.clip(1-r.astype(np.float32)*1.25,0,1) if r is not None else np.zeros(n.shape[:2],np.float32)
    nn=hf(np.stack([n[...,0]*.5+.5,n[...,1]*.5+.5,gl],2));b=avif(nn,OUT+name+'_nor.avif',66);t+=b;print('  nor',round(b/1024))
    d=parts(rope);x=d['Combined'].astype(np.float32);a=np.clip(x[...,3:],0,1);rgb=enc(x[...,:3]/np.maximum(a,.02));im=np.concatenate([rgb,a],2);Image.fromarray((np.clip(im,0,1)*255+.5).astype(np.uint8),'RGBA').save(OUT+name+'_rope.webp',quality=84,method=6,alpha_quality=92);b=os.path.getsize(OUT+name+'_rope.webp');t+=b;print('  rope',round(b/1024))
    q=np.load('out/wall_rope.npy');k=np.argsort(q[:,0]);xs=np.arange(-3.1,16.,.05);zs=np.interp(xs,q[k,0],q[k,2]);c.update(upd or dict(vh=2.56,cz=1.20,x0=-1.32,x1=13.32,f0=-1.15,f1=13.0));c.update(art=[0,4,2,6,10,12],ropeline={'x0':-3.1,'dx':.05,'z':[round(float(v),4) for v in zs]});json.dump(c,open(f'{OUT}{name}.json','w'));print(name,'total',round(t/1024),'KB')
def hall():
    for i,k in enumerate((0,50)):
        if not os.path.exists(f'{FIN}hall{k}.exr') or os.path.exists(f'{OUT}hall{i}.json'): continue
        c=json.load(open(f'{FIN}hall{k}.json'));G=['base','screens','arch0','arch1','arch2'];L,Z,_=layers(f'{FIN}hall{k}.exr',G);t=0
        def base():
            x=L['base'];f=FIN+'hall_fix.exr'
            if i==0 and os.path.exists(f): # the word at the far end, small enough to be read
                H,W=x.shape[:2];y=layers(f)[0]['base'];m=np.zeros((H,W),np.float32);x0,y0,x1,y1=.415,.16,.585,.66;m[int(H*(1-y1))+14:int(H*(1-y0))-14,int(W*x0)+14:int(W*x1)-14]=1;m=cv2.GaussianBlur(m,(0,0),5)[...,None];x=x*(1-m)+y*m
            return x
        for g in G: t+=save(f'hall{i}',g,L[g] if g!='base' else base(),76 if g=='base' else 68)
        if i: c.pop('screens')
        write(f'hall{i}',c,Z,G,t)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
