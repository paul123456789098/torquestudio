# shot 5. the barrier: orange webbing between two posts, a dark counter behind it. frames: 0 with the tape, 1 without
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..','geo'))
import bpy,numpy as np,math
from look import *; import look
from geo import bevel_prof
W0,H0=1404.,158.; TOP=86.; PX=660.; TH=104.
def lathe(name,prof,mat,n=160,at=(0,0,0),r=.8,k=5):
    pr=bevel_prof(prof,r,k); m=len(pr); a=np.linspace(0,2*np.pi,n,endpoint=False); V=np.array([[max(q,1e-3)*math.cos(t),y,-max(q,1e-3)*math.sin(t)] for t in a for q,y in pr]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; UV=np.array([[t*38.,l] for t in a for l in L]); F=[]
    for i in range(n):
        for j in range(m-1): i2=(i+1)%n; F.append([i*m+j,i*m+j+1,i2*m+j+1,i2*m+j])
    F=np.array(F); A,B_,C=V[F[:,0]],V[F[:,1]],V[F[:,2]]; N=np.cross(B_-A,C-A); M=(A+B_+C)/3; M[:,1]*=.0
    if (N*M).sum()<0: F=F[:,::-1]
    o=raw(name,V,F,mat,UV); o.location=Vector(B(np.array(at,float))*S)
    try: o.data.set_sharp_from_angle(angle=math.radians(35))
    except Exception: pass
    return o
def weave():
    """seat belt webbing: ribs along the length, crossed in a herringbone. one tile 12 x 12 mm"""
    p=os.path.join(T,'weave.png')
    if os.path.exists(p): return
    import cv2; n=768; mm=12./n; y,x=np.mgrid[0:n,0:n]*mm; P=1.5; j=np.floor(y/P); d=np.where(j%2<1,1,-1); u=(x/1.0+d*(y%P)/P*.9)%1.; v=(y%P)/P; rib=np.sqrt(np.clip(1-(v*2-1)**2,0,1)); th=np.sqrt(np.clip(1-(u*2-1)**2,0,1)); R=np.random.default_rng(1); nz=np.tile(R.normal(size=(n,n)),(3,3)); nz=cv2.GaussianBlur(nz,(0,0),1.6)[n:2*n,n:2*n]; nz/=nz.std(); h=.62*rib**.7*(.55+.45*th**.8)+.38*rib+nz*.035; h=(h-h.min())/(h.max()-h.min()); cv2.imwrite(p,(h*65535).astype(np.uint16))
class Shot:
    def __init__(self,sh,gpu):
        self.sh=sh; bpy.ops.wm.read_factory_settings(use_empty=True); look._c.clear(); weave()
        # the tape
        nx,ny=900,30; X=np.linspace(-PX+36,PX-36,nx); Y=np.linspace(-.5,.5,ny); s=(X+PX)/(2*PX); R=np.random.default_rng(4)
        sag=-7.5*np.sin(np.pi*s)-1.2*np.sin(2*np.pi*s); wv=sum(a*np.sin(2*np.pi*(f*s+p)) for a,f,p in((3.4,2.3,.1),(2.3,5.1,.6),(1.0,9.7,.3),(.30,23.,.8))); el=np.exp(-(X+PX-36)/90.); er=np.exp(-(PX-36-X)/90.); V=[];UV=[]
        for i in range(nx):
            for y in Y:
                c=y*2; fold=(el[i]*2.6*math.sin(y*9.)+er[i]*2.2*math.sin(y*7.+1.)); z=wv[i]*(1+.5*y)+fold-1.9*abs(c)**5+.55*math.sin(X[i]/61.+y*5.); V.append([X[i],y*TH*(1-.012*(el[i]+er[i]))+sag[i]+.35*math.sin(X[i]/23.+y*2),z]); UV.append([X[i]+PX,(.5-y)*TH])
        F=[[i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1] for i in range(nx-1) for j in range(ny-1)]
        g=G('tape'); u=g.uv(); w=g.img('weave.png',g.map(u,(1/12.,1/12.,1)),'Cubic'); sx=g.n('SeparateXYZ'); g.put(sx.inputs[0],u); x,y=sx.outputs[0],sx.outputs[1]; ed=g.op('MINIMUM',y,g.op('SUBTRACT',TH,y)); st=g.mul(g.ramp(g.op('ABSOLUTE',g.op('SUBTRACT',ed,6.5)),.35,.75,1.,0.),g.ramp(g.op('ABSOLUTE',g.op('SUBTRACT',g.op('FRACT',g.mul(x,1/4.2)),.5)),.30,.36,1.,0.)); st2=g.mul(g.ramp(g.op('ABSOLUTE',g.op('SUBTRACT',ed,9.6)),.35,.75,1.,0.),g.ramp(g.op('ABSOLUTE',g.op('SUBTRACT',g.op('FRACT',g.mad(x,1/4.2,.4)),.5)),.30,.36,1.,0.)); st=g.op('MAXIMUM',st,st2); gro=g.op('MAXIMUM',g.ramp(g.op('ABSOLUTE',g.op('SUBTRACT',ed,6.5)),.2,1.5,1.,0.),g.ramp(g.op('ABSOLUTE',g.op('SUBTRACT',ed,9.6)),.2,1.5,1.,0.))
        n=g.noise(g.map(u,(1/70.,1/22.,1)),1.,5.); sm=g.img('smudge.jpg',g.map(u,(1/420,1/300,1))); du=g.img('dust.jpg',g.map(u,(1/210,1/210,1),(.2,.6,0))); c=g.mix(g.ramp(w,.15,.85),(.50,.028,.000),(1.,.118,.002)); c=g.mix(g.mul(g.ramp(n,.45,.75),.16),c,(.42,.045,.006)); c=g.mix(g.mul(sm,.13),c,(.30,.05,.012)); c=g.mix(g.mul(st,.9),c,(.86,.10,.004)); c=g.mix(g.mul(du,.28),c,(.72,.60,.50)); h=g.add(g.mul(w,1.),g.add(g.mul(st,1.6),g.mul(gro,-.9)))
        q=g.pbr(c,g.mad(w,-.12,.62),0.,g.bump(h,.0038,.9),Specular_IOR_Level=.42,Sheen_Weight=.22,Sheen_Roughness=.45); self.tape=raw('tape',np.array(V),np.array(F),g.out(q),np.array(UV)); sm_=self.tape.modifiers.new('s','SOLIDIFY'); sm_.thickness=1.3*S; sm_.offset=0
        # the posts
        g=G('blk'); p=g.map(g.co(),(MM,MM,MM)); n=g.noise(p,.55,3.); sc=g.img('scratch.jpg',g.map(p,(1/120,1/120,1/120),(.3,.2,.5)),box=.3); sm=g.img('smudge.jpg',g.map(p,(1/90,1/90,1/90),(.1,.6,.2)),box=.3); du=g.img('dust.jpg',g.map(p,(1/90,1/90,1/90)),box=.3); c=g.mix(g.mul(sc,.5),(.0105,.011,.012),(.16,.16,.16)); c=g.mix(g.mul(du,.5),c,(.42,.41,.38)); blk=g.out(g.pbr(c,g.add(.30,g.mad(sm,.22,g.mul(sc,.15))),0.,g.bump(g.mad(n,.8,g.mul(sc,-.8)),.0016,.5)))
        ste=steel(150.,(.58,.575,.565),.20,1.2,2.); g=G('ring'); p=g.map(g.co(),(MM,MM,MM)); sc=g.img('scratch.jpg',g.map(p,(1/80,1/80,1/80)),box=.3); sm=g.img('smudge.jpg',g.map(p,(1/70,1/70,1/70)),box=.3); ring=g.out(g.pbr(g.mix(g.mul(sc,.3),(.62,.615,.60),(.4,.4,.4)),g.add(.075,g.mad(sm,.20,g.mul(sc,.2))),1.,g.bump(g.mul(sc,-1.),.0005,.5)))
        for k,x in enumerate((-PX,PX)):
            a=(x,0,0); lathe(f'body{k}',[(30.,-63.),(37.2,-63.),(37.2,61.),(30.,61.)],blk,at=a); lathe(f'cap{k}',[(1e-3,71.),(33.5,71.),(36.4,68.),(36.4,62.),(30.,62.)],ste,at=a,r=.7); 
            for j,y in enumerate((57.,-58.)): lathe(f'ring{k}{j}',[(36.,y-2.6),(38.6,y-2.6),(38.6,y+2.6),(36.,y+2.6)],ring,at=a,r=1.1)
            lathe(f'tube{k}',[(31.5,-300.),(31.5,-60.)],blk,at=a)
            sg=1 if k==0 else -1; slab(f'slot{k}',(9.,TH+9.,7.),(x+sg*35.4,0,0),blk,1.2); slab(f'slin{k}',(9.6,TH+3.,3.),(x+sg*35.4,0,0),emis(0.,name=f'nul{k}'),0)
        g=G('cnt'); u=g.uv(); n=g.noise(g.map(u,(1/3.,1/3.,1)),1.,4.); sc=g.img('scratch.jpg',g.map(u,(1/420,1/420,1),(.1,.3,0))); sm=g.img('smudge.jpg',g.map(u,(1/560,1/560,1))); du=g.img('dust.jpg',g.map(u,(1/300,1/300,1))); c=g.mix(g.mul(sc,.40),(.0125,.0130,.0140),(.12,.12,.12)); c=g.mix(g.mul(du,.35),c,(.36,.35,.33)); cnt=g.out(g.pbr(c,g.add(.40,g.mul(sm,.18)),0.,g.bump(g.mad(n,.7,g.mul(sc,-.6)),.0022,.5)))
        slab('counter',(3400.,420.,60.),(0,60.-210.,-92.),cnt,3.5,seg=5)
        w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.93,.96,1.,1); bg.inputs[1].default_value=.34
        area('key',(-1500,1700,700),(900,500),1150.,(0,-20,0),(1.,.975,.94)); area('strip',(-2100,260,1700),(150,1700),420.,(0,0,0),(1,1,1)); area('fill',(2300,500,1300),(700,1500),120.,(0,0,0),(.93,.97,1.))
        self.cam=camera((0,330,6000),(0,TOP-H0/2,0),36*6010/W0,2.4,(0,0,6)); self.cam.data.clip_end=500; self.sc=cycles(sh['spp'],sh['w'],sh['h'],gpu,bounces=6); self.sc.render.film_transparent=True
    def set(self,f): self.tape.hide_render=int(f)==1
    def frame(self,f,path): self.set(f); exr(self.sc,path,False); self.sc.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    BR=os.environ.get('BR')
    W=int(sys.argv[1]); s=Shot(dict(w=W,h=int(round(W*H0/W0)),spp=int(sys.argv[2])),False)
    if BR: r=s.sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x=[float(v) for v in BR.split(',')]
    for f in sys.argv[3:]: s.frame(int(f),os.path.abspath(f'exr/test/bar{f}.exr'))
