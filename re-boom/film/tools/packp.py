# the tall shots: python3 packp.py hero games coins sky after hall wall  (lights go at half size: a phone has little memory)
open('/proc/self/oom_score_adj','w').write('600')
import sys,json,os;sys.path.insert(0,'/home/claude/work/film')
from packall import *
import packall
def one(name,src,G,c,full=('env',),merge=None,q=78,extra=None):
    L,Z,_=layers(f'{FIN}{src}.exr',G);t=0;order=[]
    M=merge or {}
    for k in [g for g in G if not any(g in v for v in M.values())]+[m for m in M if m not in G]:
        x=L[k];
        for g in M.get(k,()): x=x+L[g]
        t+=save(name,k,x if k in full else half(x),q if k in full else 72);order.append(k)
    if extra: t+=extra(order)
    write(name,c,Z,order,t)
def hero():
    c=json.load(open('out/phj.json'));c['rope']=json.load(open('out/phmsh.json'));ok=lambda n:os.path.exists(FIN+n+'.exr');F=all(ok(f'p_hero_f{k}') for k in range(12))
    def ex(order):
        t=0
        if ok('p_hero_nr'): x,_=merged(FIN+'p_hero_nr.exr');t+=save('p_hero','norope',half(x),72);order.append('norope')
        if F:
            for k in range(12): x,_=merged(f'{FIN}p_hero_f{k}.exr');t+=save('p_hero',f'f{k}',x,68);order.append(f'f{k}')
        if ok('p_hero_bg'): x,_=merged(FIN+'p_hero_bg.exr');avif(enc(x),OUT+'p_hero_bg.avif',78)
        if ok('p_hero_mask'): x=np.clip(parts(FIN+'p_hero_mask.exr')['Combined'][...,:3].astype(np.float32),0,1);x[...,2]=0;avif(x,OUT+'p_hero_rope.avif',92)
        return t
    one('p_hero','p_hero',['env','left','right','bB','bO','bM']+([] if F else ['fuse']),c,extra=ex)
def games(): one('p_games','p_games',['env','left','right','sign','run0','run1','run2','reelC','reelL','reelR'],json.load(open(FIN+'p_games.json')),merge={'env':['left','right']})
def coins():
    c=json.load(open(FIN+'p_coins.json'));L,Z,_=layers(FIN+'p_coins.exr',['env','left','right','warm']+['s%d'%i for i in range(9)]);t=0;order=[]
    for k in('env','warm'): t+=save('p_coins',k,L[k] if k!='env' else L['env']+L['left']+L['right']*.18,80);order.append(k)
    lum=lambda x:x@np.array([.42,.45,.13],np.float32)
    for g in range(3): x=np.stack([lum(L['s%d'%(g*3+i)]) for i in range(3)],2);t+=save('p_coins',f's{g}',half(x),74);order.append(f's{g}')
    write('p_coins',c,Z,order,t)
def sky(): one('p_sky','p_sky',['env','lamps']+['fw%d'%i for i in range(5)],json.load(open(FIN+'p_sky.json')),full=('env','lamps'),q=82)
def after(): one('p_after','p_after',['env','left','right','bB','bO','bM','ember','gold'],json.load(open(FIN+'p_after.json')))
def hall():
    for i,k in enumerate((0,50)):
        c=json.load(open(f'{FIN}p_hall{k}.json'))
        if i: c.pop('screens')
        one(f'p_hall{i}',f'p_hall{k}',['base','screens','arch0','arch1','arch2'],c,full=('base',),q=76)
def wall(): packall.wall('p_wall',FIN+'p_wall.exr',FIN+'p_wall.json',FIN+'p_wall_rope.exr',dict(vh=3.78,cz=1.23,x0=-1.32,x1=13.32,f0=-1.15,f1=13.0),phone=True)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
