# bakes occlusion and the light of the drums into the vertices, writes compact arrays for the page
import sys,os,time,json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import kit, lantern; from lantern import *
OUT=sys.argv[1]; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 64; os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); kit._M.clear(); sc=bpy.context.scene; P=make()
MATID={'L_iron':0,'L_brass':1,'L_steel':2,'L_red':3,'stone':4,'L_inner':5,'L_glow':6}
names=['base','drum0','drum1','drum2','shaft','mantle','cage','roof','bracket','arm','pedestal_top']
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=False; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0
white=bpy.data.materials.new('white'); white.use_nodes=True; b=white.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.32,.32,.32,1); b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0
glow=bpy.data.materials.new('glow'); glow.use_nodes=True; nt=glow.node_tree; e=nt.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=1; nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
import bmesh
for k,o in P.items():
    if k.startswith(('glass','skin')): continue
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.update()
P['glass'].hide_render=True; bpy.data.objects.remove(P['glass'])
parts={}
for k in names:
    o=P[k]; me=o.data; me.calc_loop_triangles(); L=len(me.loops); mats=[m.name for m in me.materials]; parts[k]=dict(o=o,mats=mats,mi=np.array([p.material_index for p in me.polygons]))
for k in names+['skin0','skin1','skin2']:
    me=P[k].data; me.materials.clear(); me.materials.append(glow if k.startswith('skin') else white)
    for p in me.polygons: p.material_index=0
def bake(kind,**kw):
    out={}
    for k in names:
        o=P[k]; me=o.data; a=me.color_attributes.new('bk_'+kind,'BYTE_COLOR' if False else 'FLOAT_COLOR','CORNER'); me.color_attributes.active_color=a
        for q in bpy.context.selected_objects: q.select_set(False)
        o.select_set(True); bpy.context.view_layer.objects.active=o; t=time.time(); bpy.ops.object.bake(type=kind,target='VERTEX_COLORS',**kw)
        c=np.zeros(len(me.loops)*4,np.float32); me.color_attributes['bk_'+kind].data.foreach_get('color',c); out[k]=c.reshape(-1,4)[:,0].copy(); print(kind,k,len(me.loops),'%.1fs'%(time.time()-t),'mean %.3f max %.3f'%(out[k].mean(),out[k].max())); sys.stdout.flush()
    return out
sc.world.light_settings.distance=.35
IN=bake('DIFFUSE',pass_filter={'DIRECT','INDIRECT'}); AO=bake('AO')
V=[];I=[];info=[]; base=0; ib=0; allp=[]
for k in names:
    o=P[k]; me=o.data; n=len(me.loops); vi=np.zeros(n,np.int32); me.loops.foreach_get('vertex_index',vi); co=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); nr=np.zeros(n*3,np.float32); me.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3)
    lt=np.zeros(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('loops',lt); tp=np.zeros(len(me.loop_triangles),np.int32); me.loop_triangles.foreach_get('polygon_index',tp); mid=np.array([MATID[parts[k]['mats'][m]] for m in parts[k]['mi']],np.int32); pl=np.zeros(n,np.int32)
    ls=np.array([p.loop_start for p in me.polygons]); lc=np.array([p.loop_total for p in me.polygons]); pl=np.repeat(np.arange(len(ls)),lc); m=mid[pl]
    rec=np.concatenate([co[vi],np.round(nr*60)/60,np.round(np.clip(AO[k],0,1)[:,None]*60)/60,np.round(np.clip(IN[k],0,1.5)[:,None]*60)/60,m[:,None]],1).astype(np.float32); u,inv=np.unique(np.round(rec,5),axis=0,return_inverse=True); inv=inv.reshape(-1)
    idx=inv[lt]; t=idx.reshape(-1,3); ok=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2]); t=t[ok]; info.append(dict(name=k,v0=base,nv=len(u),i0=ib,ni=int(t.size),loc=[float(x) for x in o.location])); V.append(u); I.append(t+base); base+=len(u); ib+=t.size; print(k,'verts',len(u),'tris',len(t))
V=np.concatenate(V).astype(np.float32); I=np.concatenate(I).astype(np.uint32); V.tofile(OUT+'/lantern_v.f32'); I.tofile(OUT+'/lantern_i.u32'); json.dump(dict(parts=info,nv=len(V),ni=int(I.size),AX=AX,RR=RR,DW=DW,DG=DG,LX=LX,BZ=BZ,TZ=TZ,BW=BW,BD=BD,TW=TW,TD=TD),open(OUT+'/lantern.json','w')); print('total verts',len(V),'tris',I.size//3)
