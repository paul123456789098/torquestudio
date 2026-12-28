exec(compile(open(SRC0+'/scene.py').read(),'scene','exec')); exec(compile(open(SRC0+'/rig.py').read(),'rig','exec'))
clear(); P,mon=rig(); place(P); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
V=[];N=[];F=[];I=[];off=0
objs=[o for o in bpy.data.objects if o.type=='MESH']
for o in objs:
    e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); mw=o.matrix_world; nm=mw.to_3x3().inverted().transposed(); cn=me.corner_normals
    for t in me.loop_triangles:
        for l in t.loops: V.append(tuple(mw@me.vertices[me.loops[l].vertex_index].co)); N.append(tuple((nm@Vector(cn[l].vector)).normalized()))
        F.append((off,off+1,off+2)); off+=3; I.append(o['m']+(8 if t.material_index==1 and o['m'] in (0,2,3) else 0))
    e.to_mesh_clear()
print('INFO tris',len(F),'objects',len(objs)); mm=[list(r) for r in mon.matrix_world]; pm=[list(r) for r in P.matrix_world]; del objs,mon,P,dg
V=np.array(V,np.float32);N=np.array(N,np.float32);I=np.array(I,np.uint8)
# weld equal corners
k=np.round(np.concatenate([V*2e5,N*200],1)).astype(np.int64); k=np.concatenate([k,np.repeat(I,3)[:,None]],1); u,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); V=V[ix];N=N[ix];F=inv.reshape(-1,3); mt=np.repeat(I,3)[ix]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
print('INFO verts',len(V),'tris',len(F))
clear()
me=bpy.data.meshes.new('rig'); me.from_pydata(V.tolist(),[],F.tolist()); o=link(bpy.data.objects.new('rigm',me)); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0025,area_weight=.25); bpy.ops.object.mode_set(mode='OBJECT')
uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',uv); uv=uv.reshape(-1,2); li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li)
np.savez_compressed(OUT+'/rig.npz',v=V,n=N,m=mt,li=li,uv=uv,mon=np.array(mm),rig=np.array(pm))
me.normals_split_custom_set_from_vertices(N.tolist())
M=materials(); wheel(M); table(M); studio(M,keys=False,amb=.62); world(); final_lights(); sc=bpy.context.scene
S=globals().get('SZ',1024); im=bpy.data.images.new('E',S,S,float_buffer=True,alpha=False); im.colorspace_settings.name='Non-Color'; m=Mat('white',base=(.18,.18,.18),rough=1,spec=0).m; n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; m.node_tree.nodes.active=n; me.materials.clear(); me.materials.append(m)
gpu(globals().get('SP',64)); sc.cycles.use_denoising=False; sc.cycles.use_adaptive_sampling=False; sc.cycles.sample_clamp_indirect=3; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; t=time.time(); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=6,use_clear=True)
a=np.empty(S*S*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(S,S,4)[...,:3]; np.savez_compressed(OUT+'/E_rig.npz',a=a.astype(np.float16)); print('BAKE rig %.0fs'%(time.time()-t),a.mean(),a.max())
if globals().get('LOOK'):
    m2=Mat('b',base=(.02,.02,.022),rough=.35).m; me.materials.clear(); me.materials.append(m2); camera((.22,-2.95,1.42),(-.02,-1.6,.93),42); render('look_rig',756,414,24,-.35)
