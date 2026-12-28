# sugar cube, crystals at their true size: about thirty to an edge
import sys; sys.path.insert(0,'/home/claude/work/bl')
from oplib import *; import numpy as np, time
from mathutils import kdtree
src=open('/home/claude/work/bl/cube.py').read(); exec(src[src.index('def rcube'):src.index('reset();')])
T0=time.time(); reset(); v,f,uv=rcube(300,.035); rnd=np.random.default_rng(5)
N=31; pts=[]
for i in range(-1,N+1):
    for j in range(-1,N+1):
        for k in range(-1,N+1):
            if min(i,j,k)>1 and max(i,j,k)<N-2: continue
            pts.append(((i+.08+.84*rnd.random())/N-.5,(j+.08+.84*rnd.random())/N-.5,(k+.08+.84*rnd.random())/N-.5))
kd=kdtree.KDTree(len(pts)); [kd.insert(p,i) for i,p in enumerate(pts)]; kd.balance(); nrmv=rnd.normal(size=(len(pts),3)); nrmv/=np.linalg.norm(nrmv,axis=1,keepdims=True); hv=rnd.normal(size=len(pts))*.0032; r1=rnd.random(len(pts)); r2=rnd.random(len(pts))
def crumble2(p):
    d=[.5-abs(x) for x in p]; d.sort(); e=max(0,1-math.hypot(d[0],d[1])/.085); n=noise.noise(p*7)*.5+noise.noise(p*17)*.3; return -e*(.010+.034*max(0,n+.15))
out=[]; ids=[]
for p in v:
    q=Vector([max(-.465,min(.465,x)) for x in p]); n=(p-q); n=n.normalized() if n.length>1e-6 else Vector((0,0,1)); (co,i,d),(c2,i2,d2)=kd.find_n(p,2); tilt=Vector(nrmv[i]); gap=max(0,1-(d2-d)/(.16/N)); facet=(p-co).dot(tilt)*.80+hv[i]-gap*gap*.0065; ids.append(i); out.append(p+n*(facet+crumble2(p)))
hi=mesh_obj('hi',[tuple(p) for p in out],f,uv,smooth=False)
ca=hi.data.color_attributes.new('c','FLOAT_COLOR','CORNER'); L=np.empty(len(hi.data.loops),dtype=np.int32); hi.data.loops.foreach_get('vertex_index',L); I=np.array(ids)
F=np.repeat(L.reshape(-1,4)[:,0],4); A=np.ones((len(L),4),np.float32); A[:,0]=r1[I[F]]; A[:,1]=r2[I[F]]; A[:,2]=0; ca.data.foreach_set('color',A.ravel()); print('mesh',time.time()-T0,flush=True)
v2,f2,uv2=rcube(16,.035); lo=mesh_obj('lo',[tuple(p+((p-Vector([max(-.465,min(.465,x)) for x in p])).normalized() if (p-Vector([max(-.465,min(.465,x)) for x in p])).length>1e-6 else Vector((0,0,1)))*crumble2(p)) for p in v2],f2,uv2)
bm=bmesh.new(); bm.from_mesh(lo.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0006); bm.to_mesh(lo.data); bm.free()
W,H=2016,1344; s=cycles(16,64,64,denoise=False)
def img(n):
    im=bpy.data.images.new(n,W,H,float_buffer=False); im.colorspace_settings.name='Non-Color'; return im
im,ao,ci=img('n'),img('ao'),img('ci')
m,t=mat('b'); ni=t.n('ShaderNodeTexImage'); lo.data.materials.append(m); mh=bpy.data.materials.new('h'); mh.use_nodes=True; nt=mh.node_tree; nt.nodes.clear(); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='c'; em=nt.nodes.new('ShaderNodeEmission'); ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(at.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],ou.inputs[0]); hi.data.materials.append(mh)
s.render.bake.use_selected_to_active=True; s.render.bake.cage_extrusion=.045; s.render.bake.margin=10
sel(hi); lo.select_set(True); bpy.context.view_layer.objects.active=lo
def go(im,ty,n,sp):
    s.cycles.samples=sp; ni.image=im; t.N.active=ni; bpy.ops.object.bake(type=ty); im.filepath_raw=f'/home/claude/work/bl/tex/{n}.png'; im.file_format='PNG'; im.save(); print(n,time.time()-T0,flush=True)
go(im,'NORMAL','cube2_n',16); go(ci,'EMIT','cube2_id',8); go(ao,'AO','cube2_ao',32)
bpy.data.objects.remove(hi); sel(lo); bpy.ops.export_scene.gltf(filepath='/home/claude/work/dev/assets/cube2.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='NONE'); print('CUBE2',len(lo.data.polygons),time.time()-T0)
