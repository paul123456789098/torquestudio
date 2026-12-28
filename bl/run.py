# runs on the Mac inside Blender: load a packed zone, render reference frames and bake its light
import sys,os; sys.path.insert(0,os.environ.get('OG_ROOT') or os.path.expanduser('~/claude-blend/assets/re_obragris'))
import importlib, kit, bake, pack
for x in (kit,bake,pack): importlib.reload(x)
from kit import *; from bake import *
def go(zone,what=('ref','bake'),pct=100,rspp=160,bspp=(512,384),res=None,keys=None,refs=None,expo=.8):
    reset(); gpu(64); O,info=pack.load(f'{ROOT}/geo/{zone}.npz'); L=info['light']; t=time.time()
    def vis(mode):          # objects marked only='sun' block nothing but the sun, only='cam' are for the camera
        for o in O.values(): k=o.get('only',''); o.hide_render=(k=='sun' and mode!='sun') or (k=='cam' and mode!='cam') or (k=='bake' and mode=='cam')
    if 'ref' in what:
        vis('cam')
        for i,r in enumerate(info['refs']):
            if refs is not None and i not in refs: continue
            s=sun(r['az'],r['el'],L['power'],L['color']); sky(r['az'],r['el'],L['sky'],L.get('dust',.6),L.get('ozone',2.2)); camera(r['eye'],r['look'],r['fov'],shift_y=r.get('shift',0),rx=r.get('rx',1512),ry=r.get('ry',827)); render(f'{zone}_ref{i}',pct,rspp,exposure=r.get('expo',expo),fmt='PNG'); bpy.data.objects.remove(s,do_unlink=True)
    if 'bake' in what:
        vis('bake'); o=O[info['bake']]; bake_zone(zone,o,res or info['res'],keys or info['keys'],L['power'],L['color'],L['sky'],spp=bspp,dust=L.get('dust',.6),ozone=L.get('ozone',2.2),vis=vis)
    print('DONE',zone,round(time.time()-t,1),'s')
def ao(n,spp=128):
    """occlusion of a model under an even white sky, three directions, coloured by its own materials"""
    reset(); gpu(spp); O,info=pack.load(f'{ROOT}/geo/{n}.npz'); t=time.time(); o=O[info['bake']]; res=info['res']; sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=1
    sc.cycles.use_denoising=False; nodes=prep(o); im=bpy.data.images.new('bk_'+n,res,res,float_buffer=True,alpha=False)
    for a,q,N in nodes: q.image=im; N.active=q; q.select=True
    sel(o); out=np.zeros((res,res,3,3),np.float32); sc.cycles.samples=spp
    for i in range(3):
        for a,q,N in nodes: a.attribute_name=f'b{i}'
        sc.cycles.seed=i*7+1; bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=0,use_clear=True); b=np.empty(res*res*4,np.float32); im.pixels.foreach_get(b); out[:,:,i]=b.reshape(res,res,4)[...,:3]
    np.save(f'{OUT}/{n}_S.npy',out.astype(np.float16)); print('AO',n,round(time.time()-t,1),'s mean',out.mean())
