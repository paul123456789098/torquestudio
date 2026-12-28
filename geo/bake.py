# shading maps for the live models: self shadow open / folded in the tray / worn edges, light on the trays, shadow on the belt
import sys, os; HERE=os.path.expanduser('~/claude-blend/assets/re_obskura')
if not os.path.exists(HERE): HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy, numpy as np, math, time
from blkit import *
GPU='claude-blend' in HERE; OUT=os.path.expanduser('~/claude-blend/out/re_obskura/bake') if GPU else '/home/claude/work/bake'; os.makedirs(OUT, exist_ok=True)
RAW=HERE+'/raw' if GPU else '/home/claude/work/raw'
NAMES=(os.environ.get('NAMES') or 'nulla,kastel,vitrine,grava,parapet,subject').split(','); WHAT=(os.environ.get('WHAT') or 'ao,tray,belt').split(','); K=float(os.environ.get('K', 1)); Q=float(os.environ.get('Q', 1))
YAW=dict(nulla=-7., kastel=5., vitrine=-3.5, grava=8., parapet=-6., subject=4.); PITCH=2.82
GLASS=('lens','lensdark','lensbrown','mirror')
def img(name, w, h=None, col=(0,0,0,1), fl=True):
    i=bpy.data.images.new(name, int(w), int(h or w), float_buffer=fl, alpha=False); i.generated_color=col; i.colorspace_settings.name='Non-Color' if fl else i.colorspace_settings.name; return i
def bmat(name, im, col=(.5,.5,.5), metal=0., rough=.5):
    m=principled(name, col, metal, rough); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.nodes.active=t; t.select=True; return m
def load_atlas(k, matf, fold=0., uvn='uv'):
    d=np.load(f'{RAW}/{k}_atlas.npz'); root=bpy.data.objects.new('root',None); bpy.context.scene.collection.objects.link(root); E={}; obs=[]; piv=d['pivot']; fd=d['fold']
    for g,sx,a in (('tl',1,-fd[0]),('tr',-1,fd[1])):
        e=bpy.data.objects.new(g,None); bpy.context.scene.collection.objects.link(e); e.location=B(piv*[sx,1,1])*S; e.parent=root; e.rotation_euler=(0,0,math.radians(a*fold)); E[g]=e
    G={}
    for i in range(len(d['names'])): G.setdefault((str(d['grps'][i]), str(d['mats'][i])),[]).append(i)
    for (g,mt),ii in G.items():
        V=np.vstack([d[f'v{i}'] for i in ii]).astype(float); o=np.cumsum([0]+[len(d[f'v{i}']) for i in ii]); F=np.vstack([d[f'f{i}']+x for i,x in zip(ii,o)]); N=np.vstack([d[f'n{i}'] for i in ii]); U=np.vstack([d[f'uv{i}'] for i in ii]); U=U.copy(); U[:,1]=1-U[:,1]
        ob=mesh_obj(f'{k}_{g}_{mt}',V,F,N,{'uv':U},matf(mt)); ob.parent=E.get(g,root); ob['mat']=mt; obs.append(ob)
    return root,obs
def rest(root, k, man, x=0., z=2.6):
    R=np.array(man[k]['rest']); C=np.array([[1,0,0],[0,0,-1],[0,1,0.]]); M=Matrix((C@R@C.T).tolist()).to_4x4(); root.matrix_world=Matrix.Translation(Vector((x,0,(-man[k]['lo']+z)*S)))@Matrix.Rotation(math.radians(YAW[k]),4,'Z')@M
def bake(obs, kind, spp, margin=10, **kw):
    sc=bpy.context.scene; sc.cycles.samples=int(max(spp*Q,4)); sc.cycles.use_denoising=False; bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; t=time.time(); sc.render.bake.margin=margin; sc.render.bake.use_clear=kw.pop('clear',True); bpy.ops.object.bake(type=kind, use_clear=sc.render.bake.use_clear, margin=margin, **kw); print('BAKE',kind,len(obs),round(time.time()-t,1),flush=True)
def save(im, path):
    a=np.empty(im.size[0]*im.size[1]*4,'f4'); im.pixels.foreach_get(a); a=a.reshape(im.size[1],im.size[0],4)[::-1,:,:3]; np.save(path, a.astype('f2')); print('SAVED',path,a.shape,float(a.max()),flush=True)
import json; man=json.load(open(RAW+'/man.json'))
def edges_mat(im, dist):
    m=bpy.data.materials.new('edge'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); ao=nt.nodes.new('ShaderNodeAmbientOcclusion'); ao.inside=True; ao.samples=16; ao.inputs['Distance'].default_value=dist; e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(ao.outputs['AO'],e.inputs[1]); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0]); t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.nodes.active=t; return m
if 'ao' in WHAT:
    for k in NAMES:
        W=int((2048 if k=='nulla' else 1024)*K); sc=reset(); w=world((1,1,1),1.); cycles(64,16,16,gpu=GPU,denoise=False); w.light_settings.distance=.34
        a=img('ao',W,col=(1,1,1,1)); M={}
        def mf(mt,a=a,M=M):
            if mt not in M: M[mt]=bmat('b_'+mt,a)
            return M[mt]
        root,obs=load_atlas(k,mf,0.); gl=[o for o in obs if o['mat'] in GLASS]; so=[o for o in obs if o['mat'] not in GLASS]
        for o in gl: o.hide_render=True
        bake(so,'AO',220,margin=int(8*K)); save(a,f'{OUT}/{k}_ao0.npy')
        e=img('ed',W,col=(1,1,1,1)); em=edges_mat(e,.0055)
        for o in so: o.data.materials[0]=em
        bake(so,'EMIT',26,margin=int(8*K)); save(e,f'{OUT}/{k}_edge.npy')
        # folded, lying in the tray
        sc=reset(); w=world((1,1,1),1.); cycles(64,16,16,gpu=GPU,denoise=False); w.light_settings.distance=.42; a=img('ao',W,col=(1,1,1,1)); M={}
        root,obs=load_atlas(k,lambda mt,a=a,M=M: M.setdefault(mt,bmat('b_'+mt,a)),1.); rest(root,k,man); gl=[o for o in obs if o['mat'] in GLASS]; so=[o for o in obs if o['mat'] not in GLASS]
        for o in gl: o.hide_render=True
        pp=principled('pp',(.3,.3,.3),0,.5); load_atlas('tray',lambda mt:pp); bpy.context.view_layer.update(); bake(so,'AO',220,margin=int(8*K)); save(a,f'{OUT}/{k}_ao1.npy')
if 'tray' in WHAT or 'belt' in WHAT:
    # light on the tray and the belt, drawn straight from above; whatever lies there throws its shadow but stays unseen
    import env as EV
    def ortho(path, w_mm, h_mm, W, spp):
        sc=cycles(int(max(spp*Q,8)),W,int(round(W*h_mm/w_mm)),gpu=GPU,denoise=True,bounces=6); sc.cycles.transparent_max_bounces=12; sc.cycles.caustics_reflective=True; sc.cycles.sample_clamp_indirect=4
        c=bpy.data.cameras.new('o'); c.type='ORTHO'; c.ortho_scale=w_mm*S; c.clip_start=.01; c.clip_end=100; o=bpy.data.objects.new('o',c); sc.collection.objects.link(o); o.location=(0,0,3.); o.rotation_euler=(0,0,0); sc.camera=o
        im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='16'; im.exr_codec='DWAA'; sc.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('ORTHO',path,round(time.time()-t,1),flush=True)
    def diff(name, col):
        m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); d=nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*col,1); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(d.outputs[0],o.inputs[0]); return m
    for k in NAMES+['empty']:
        if 'tray' not in WHAT and k!='empty': continue
        EV.hall(tray=False); pm=diff('ppd',(.28,.28,.28)); trays=[]
        for x in (0,-PITCH,PITCH): r2,o2=load_atlas('tray',lambda mt:pm); r2.location=(x,0,0); trays+=o2
        if k!='empty':
            r,ob=load_atlas(k,simple_mats(),1.); rest(r,k,man)
            for o in ob: o.visible_camera=False
        bpy.context.view_layer.update()
        if 'tray' in WHAT: ortho(f'{OUT}/tray_{k}.exr',242,186,int(2048*K),300)
        if k=='empty' and 'belt' in WHAT:
            for o in trays: o.visible_camera=False
            for o in bpy.data.objects:
                if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('belt'): o.data.materials[0]=diff('beltd',(.0135,.0135,.0135))
            ortho(f'{OUT}/belt.exr',282,282,int(1024*K),300)
print('ALLDONE',flush=True)
