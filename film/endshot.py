# the last picture: the belt from above, the sentence painted on it, one tray with a card in it. three lamps, each on its own
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..','geo'))
import bpy,numpy as np,math
from look import *; import look, exit as X
FW=772.; TX=168.; TZ=-6.
class Shot:
    def __init__(self,sh,gpu):
        self.sh=sh; bpy.ops.wm.read_factory_settings(use_empty=True); look._c.clear(); W=2400.; k=30; xs=np.linspace(-W/2,W/2,k); V=np.array([[x,0,z] for z in xs for x in xs]); UV=np.array([[x+W/2,z+W/2] for z in xs for x in xs]); F=np.array([[i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1] for i in range(k-1) for j in range(k-1)])
        r=0.70471; tw=356.; X0,Z0=-373.,-128.9; o=raw('mat',V,F,belt((('n_end2.jpg',W/2-118.,tw*r,W),),sh.get('wear',.12)),UV); 
        # the painted words: the picture is mapped over its own width
        nt=o.data.materials[0].node_tree
        for n in nt.nodes:
            if n.type=='TEX_IMAGE' and n.image.name=='n_end2.jpg': m=n.inputs[0].links[0].from_node; m.inputs[3].default_value=(1/tw,-1/(tw*r),1); m.inputs[1].default_value=(-(W/2+X0)/tw,1+(W/2+Z0)/(tw*r),0)
        t=X.tray(tray_pp((.225,.232,.24),3.),'tray'); t.location=Vector(B(np.array([TX,.2,TZ]))*S); t.rotation_euler=(0,0,math.radians(-1.6))
        # a card in the tray, not quite flat
        n=26; u=np.linspace(0,1,n); P=[];Q=[]
        for j in u:
            for i in u: x=(i-.5)*252; z=(j-.5)*174; P.append([x,2.9+5.5*max(0,i-.72)**2*13*max(0,j-.2)+1.6*max(0,.16-i)*6*(1-j),z]); Q.append([i,1-j])
        F=np.array([[a*n+b,(a+1)*n+b,(a+1)*n+b+1,a*n+b+1] for a in range(n-1) for b in range(n-1)]); g=G('card'); uv=g.uv('UVMap'); c=g.img('c_blank.jpg',uv); nz=g.noise(g.map(g.co(),(MM,MM,MM)),.9,5.); c=g.mix(g.ramp(nz,.35,.75,0.,.10),c,(.45,.44,.42)); cm=g.out(g.pbr(c,.62,0.,g.bump(nz,.0008,.4))); o=raw('card',np.array(P),F,cm,np.array(Q),uvname='UVMap'); o.location=Vector(B(np.array([TX,.2,TZ]))*S); o.rotation_euler=(0,0,math.radians(-1.6-1.1)); sm=o.modifiers.new('s','SOLIDIFY'); sm.thickness=.32*S
        d,f,f2=X.dirt(); R=np.random.default_rng(5); N=2600; p=np.stack([(R.random(N)-.5)*820,np.full(N,.1),(R.random(N)-.5)*520],1); specks('gr',p,d,(.05,.40),3); fibres('li',p[:120],f,(2,13.),.02,4)
        w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.65,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=.0
        self.L={0:[],1:[],2:[]}; 
        for i,(x,z) in enumerate(((-420,-360),(160,-420),(420,300))): q=quad(f'tub{i}',(x,1250,z),(760,44),emis(30.,(.95,.99,1.),f'tub{i}'),rot=(math.pi,0,math.radians(8*i))); self.L[0].append(q)
        a=area('spot',(TX+60,900,-250),(70,70),15.,(TX,0,TZ+6),(1.,.955,.88),spread=26.); self.L[1].append(a)
        a=area('orange',(-560,120,-330),(40,40),120.,(-60,0,20),(1.,.25,.04)); self.L[2].append(a)
        c=bpy.data.cameras.new('cam'); c.lens=36./FW*2600; c.sensor_width=36; c.clip_end=500; o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); o.location=Vector(B(np.array([0,2600.,0]))*S); o.rotation_euler=(0,0,0); bpy.context.scene.camera=o; self.sc=cycles(sh['spp'],sh['w'],sh['h'],gpu,bounces=5)
    def set(self,f):
        for k,l in self.L.items():
            for o in l: o.hide_render=(k!=int(f))
    def frame(self,f,path): self.set(f); exr(self.sc,path); bpy.ops.render.render(write_still=True)
