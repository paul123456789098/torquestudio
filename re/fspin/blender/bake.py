"""Static light by group: white rig, red wash, five lamps. Writes float arrays. SC scales the maps, SPP the samples, OUT the folder."""
import json
def solo(g):
    """g: 'W','R','L0'..'L4','LA' (all lamps) or None"""
    for o in bpy.context.scene.objects:
        if o.type=='LIGHT':
            n=o.name; k='W' if n in('key','left','right','back') else 'R' if n.startswith('wash') else n
            o.hide_render=not(k==g or (g=='LA' and k[0]=='L'))
    for m in bpy.data.materials:
        if m.name.startswith('led'):
            on=g=='LA' or g=='L'+m.name[3]
            for nd in m.node_tree.nodes:
                if nd.type=='MATH' and nd.operation=='MULTIPLY' and any(l.to_node.type=='EMISSION' for l in nd.outputs[0].links): nd.inputs[1].default_value=(LED if on else 0.)
def target(o,w,h):
    im=bpy.data.images.new('bk',w,h,alpha=False,float_buffer=True); im.colorspace_settings.name='Non-Color'
    for ms in o.material_slots:
        t=ms.material.node_tree; n=t.nodes.get('BK') or t.nodes.new('ShaderNodeTexImage'); n.name='BK'; n.image=im
        for q in t.nodes: q.select=False
        n.select=True; t.nodes.active=n
    return im
def bake(o,w,h,kind='DIFFUSE',spp=64,vf='ABOVE_SURFACE'):
    im=target(o,w,h); sc=bpy.context.scene; sc.cycles.samples=spp; sc.render.bake.margin=4; sc.render.bake.view_from=vf
    for q in bpy.context.selected_objects: q.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; t=time.time()
    if kind=='DIFFUSE': bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},use_clear=True)
    else: bpy.ops.object.bake(type=kind,use_clear=True)
    a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); print('BAKE',o.name,kind,w,h,spp,round(time.time()-t,1),flush=True); return a.reshape(h,w,4)[:,:,:3]
def setuv(o,uv):
    me=o.data; l=me.uv_layers.new(name='bk') ; vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); l.data.foreach_set('uv',np.asarray(uv,np.float32)[vi].ravel() if len(uv)==len(me.vertices) else np.asarray(uv,np.float32).ravel()); me.uv_layers.active=l
def tyre_atlas():
    """three outer skins, profile along u, angle along v (static space)"""
    T=np.load(os.path.join(HERE,'tyre.npz')); ov=T['ov']*.001; r=np.hypot(ov[:,1],ov[:,2])
    # profile order from the lathe: group by angle of the first ring
    ang=np.arctan2(ov[:,1],ov[:,2]); np0=int(np.argmax(np.abs(np.diff(ang))>1e-4))+1
    prof=np.stack([ov[:np0,0],r[:np0]],1); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(prof,axis=0).T))]); s/=s[-1]; seg=256; V=[];F=[];U=[]; idx=np.linspace(0,1,120); px=np.interp(idx,s,prof[:,0]); pr=np.interp(idx,s,prof[:,1])
    if px[0]>px[-1]: px=px[::-1]; pr=pr[::-1]
    for i in range(3):
        b=len(V)*0+i*(seg+1)*120
        for k in range(seg+1):
            t=(k/seg-.5)*2*math.pi; V.append(np.stack([px+(i-1)*PITCH,pr*math.sin(t),pr*math.cos(t)+AX],1)); U.append(np.stack([(i+(idx*254+1)/256)/3,np.full(120,k/seg)],1))
        a,c=np.meshgrid(np.arange(seg),np.arange(119),indexing='ij'); q=(b+a*120+c).ravel(); F.append(np.stack([q,q+1,q+121,q+120],1))
    V=np.concatenate(V); F=np.concatenate(F); U=np.concatenate(U); m=M('bkr'); m.set(Base_Color=(.03,.03,.03),Roughness=.7)
    o=mesh('skin',V,F,None,m); 
    # make sure faces look outward
    me=o.data; n=np.empty(len(me.polygons)*3,np.float32); me.polygons.foreach_get('normal',n); c=np.empty_like(n); me.polygons.foreach_get('center',c); n=n.reshape(-1,3); c=c.reshape(-1,3)
    if (n[:,1]*c[:,1]+n[:,2]*(c[:,2]-AX)).sum()<0: me.flip_normals()
    setuv(o,U); np.save(os.path.join(OUT,'tyre_profile.npy'),np.stack([px,pr],1)); return o
def run(what,sc=1.,spp=256):
    W=build(); lights(); os.makedirs(OUT,exist_ok=True); sel=bpy.context.scene.objects; G=['W','R','L0','L1','L2','L3','L4']
    if 'tyre' in what:
        o=tyre_atlas(); 
        for w in W: w.hide_render=True
        w,h=int(768*sc),int(512*sc); A=[]
        for g in G: solo(g); A.append(bake(o,w,h,spp=spp).mean(2) if g=='W' else bake(o,w,h,spp=spp)[:,:,0])
        np.savez_compressed(os.path.join(OUT,'b_tyre.npz'),a=np.stack(A).astype(np.float16)); bpy.data.objects.remove(o)
        for w in W: w.hide_render=False
    if 'floor' in what:
        f=sel['floor']; x0,x1,y0,y1=-4.,4.,-3.2,2.9; me=f.data
        bpy.data.objects.remove(f); f=mesh('floor2',[(-9,-7,0),(9,-7,0),(9,7,0),(-9,7,0),(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,None); m=M('fl'); m.set(Base_Color=(.05,.05,.05),Roughness=.8); f.data.materials.append(m.m)
        # only the inner quad may write: the outer ones get a zero-area uv
        uv=[(0,0),(1,0),(1,1),(0,1)]+[(-1,-1)]*16; setuv(f,uv); w,h=int(1280*sc),int(976*sc); A=[]
        for g in G: solo(g); b=bake(f,w,h,spp=spp); A.append(b.mean(2) if g=='W' else b[:,:,0])
        np.savez_compressed(os.path.join(OUT,'b_floor.npz'),a=np.stack(A).astype(np.float16),box=np.array([x0,x1,y0,y1]))
    if 'back' in what:
        camera(yaw=18.,dist=3.2,h=.80,tgt=(-.1,0,.45),lens=40.)
        for n,w,h in(('shutter',int(768*sc),int(1408*sc)),('kerb',int(1024*sc),64)):
            o=sel[n]; me=o.data; k=len(me.vertices)//2; j=np.arange(k)/(k-1); uv=np.concatenate([np.stack([j*0,j],1),np.stack([j*0+1,j],1)]); setuv(o,uv); A=[]
            for g in('W','R','LA'): solo(g); A.append(bake(o,w,h,'COMBINED' if n=='shutter' else 'DIFFUSE',spp,'ACTIVE_CAMERA'))
            co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); np.savez_compressed(os.path.join(OUT,f'b_{n}.npz'),a=np.stack(A).astype(np.float16),prof=co.reshape(-1,3)[:k])
    if 'pano' in what:
        for n in('tyre2','barrel2','rim','nut','axle','disc','bell','bobbins','caliper','shaft'): sel[n].hide_render=True
        c=bpy.data.cameras.new('p'); c.type='PANO'; c.panorama_type='EQUIRECTANGULAR'; c.clip_end=60; o=bpy.data.objects.new('p',c); bpy.context.scene.collection.objects.link(o); o.location=(PITCH+.30,-.05,AX+.02); o.rotation_euler=(math.pi/2,0,0); bpy.context.scene.camera=o
        s=bpy.context.scene; s.cycles.samples=spp; s.render.resolution_x=int(2048*sc); s.render.resolution_y=int(1024*sc); s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='DWAA'
        for g in('W','R','LA'): solo(g); s.render.filepath=os.path.join(OUT,f'pano_{g}.exr'); t=time.time(); bpy.ops.render.render(write_still=True); print('PANO',g,round(time.time()-t,1),flush=True)
