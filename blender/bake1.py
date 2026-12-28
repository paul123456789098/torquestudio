
exec(compile(open(SRC0+'/scene.py').read(),'scene','exec'))
Q=globals().get('QUICK',1.0)
clear(); M=materials(); W,R,B=wheel(M); table(M); studio(M,keys=False,amb=.62); world(); L,S=final_lights()
hero_cam(f=1.15); render('ref_hero_dof',int(1512*Q),int(827*Q),int(160*Q*Q)+8,-.35)
hero_cam(); render('ref_hero',int(1512*Q),int(827*Q),int(160*Q*Q)+8,-.35)
sc=bpy.context.scene
def shown(root,v):
    for o in [root]+list(root.children_recursive): o.hide_render=not v
# ---- irradiance bakes: white diffuse on the part itself, everything else as is
white=Mat('white',base=(1,1,1),rough=1,spec=0).m
def bake(o,w,h,spp,name,uvf=None):
    old=[m for m in o.data.materials]; im=bpy.data.images.new(name,w,h,float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'
    m=white.copy(); n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; m.node_tree.nodes.active=n
    for i in range(len(old)): o.data.materials[i]=m
    if uvf: uvf(o)
    gpu(spp); sc.cycles.use_denoising=False; sc.cycles.use_adaptive_sampling=False; sc.cycles.sample_clamp_indirect=4; sc.render.bake.margin=4; sc.render.bake.use_clear=True
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; t=time.time()
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=4,use_clear=True)
    a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(h,w,4)[...,:3]; np.savez_compressed(f'{OUT}/E_{name}.npz',a=a.astype(np.float16)); print('BAKE',name,w,h,spp,'%.1fs'%(time.time()-t),'mean',a.mean((0,1)),'max',a.max(),flush=True)
    for i,q in enumerate(old): o.data.materials[i]=q
O=bpy.data.objects
B.hide_render=True
sp=int(1024*Q*Q)+16
bake(O['cone'],1024,128,sp,'cone'); O['numerals'].hide_render=True; bake(O['num'],1024,32,sp,'num'); O['numerals'].hide_render=False; O['stops'].hide_render=True; bake(O['apron'],1024,64,sp,'apron'); O['stops'].hide_render=False; bake(O['rimwood'],1024,128,sp,'rimwood')
def pk(o):
    z=np.load(SRC+'/wheel.npz'); f=z['floors_f'].ravel(); uv=z['floors_uv'].copy(); sec=z['floors_sec']; uv[:,0]=(sec+.05+.90*uv[:,0])/37; uv[:,1]=.03+.94*uv[:,1]; o.data.uv_layers.active.data.foreach_set('uv',uv[f].ravel())
bake(O['floors'],37*32,48,sp,'floors',pk)
def cuv(o):
    me=o.data; ul=me.uv_layers.active or me.uv_layers.new(name='uv')
    for l in me.loops: v=me.vertices[l.vertex_index].co; ul.data[l.index].uv=((v.x+.66)/1.32,(v.y+2.75)/3.37)
bake(O['cloth'],512,1280,sp,'cloth',cuv)
