# sugar cube: pressed crystals with crumbled edges, detail baked from a dense mesh
import sys; sys.path.insert(0,'/home/claude/work/bl')
from oplib import *; import numpy as np, time
from mathutils import kdtree
def rcube(n,r,s=.5):
    v=[];f=[];uv=[]; cells=[(0,0),(1,0),(2,0),(0,1),(1,1),(2,1)]; ax=[((1,0,0),(0,1,0),(0,0,1)),((1,0,0),(0,0,1),(0,-1,0)),((0,1,0),(0,0,1),(1,0,0)),((-1,0,0),(0,0,1),(0,1,0)),((0,-1,0),(0,0,1),(-1,0,0)),((-1,0,0),(0,1,0),(0,0,-1))]
    for k,(a,b,c) in enumerate(ax):
        a,b,c=map(Vector,(a,b,c)); base=len(v)
        for j in range(n+1):
            for i in range(n+1):
                p=a*(i/n*2-1)*s+b*(j/n*2-1)*s+c*s; q=Vector([max(-s+r,min(s-r,x)) for x in p]); d=p-q; p=q+d.normalized()*r if d.length>1e-9 else p; v.append(p)
        for j in range(n):
            for i in range(n):
                q=base+j*(n+1)+i; f.append((q,q+1,q+n+2,q+n+1)); m=.012; cu,cv=cells[k]
                uv+=[((cu+m+(1-2*m)*x)/3,(cv+m+(1-2*m)*y)/2) for x,y in ((i/n,j/n),((i+1)/n,j/n),((i+1)/n,(j+1)/n),(i/n,(j+1)/n))]
    return v,f,uv
def crumble(p):
    d=[.5-abs(x) for x in p]; d.sort(); e=max(0,1-math.hypot(d[0],d[1])/.10); n=noise.noise(p*7)*.5+noise.noise(p*17)*.3; return -e*(.012+.030*max(0,n+.15))
reset(); v,f,uv=rcube(230,.035); rnd=np.random.default_rng(2)
N=52; pts=[]; 
for i in range(-1,N+1):
    for j in range(-1,N+1):
        for k in range(-1,N+1):
            if min(i,j,k)>1 and max(i,j,k)<N-2: continue
            pts.append(((i+rnd.random())/N-.5,(j+rnd.random())/N-.5,(k+rnd.random())/N-.5))
kd=kdtree.KDTree(len(pts)); [kd.insert(p,i) for i,p in enumerate(pts)]; kd.balance(); nrmv=rnd.normal(size=(len(pts),3)); nrmv/=np.linalg.norm(nrmv,axis=1,keepdims=True)
out=[]
for p in v:
    c=p.normalized() if False else None; q=Vector([max(-.465,min(.465,x)) for x in p]); n=(p-q); n=n.normalized() if n.length>1e-6 else Vector((0,0,1)); co,i,d=kd.find(p); tilt=Vector(nrmv[i]); facet=(p-co).dot(tilt)*.55; h=facet+(noise.noise(co*40)*.006)+crumble(p); out.append(p+n*h)
hi=mesh_obj('hi',[tuple(p) for p in out],f,uv,smooth=False)
v2,f2,uv2=rcube(14,.035); lo=mesh_obj('lo',[tuple(p+((p-Vector([max(-.465,min(.465,x)) for x in p])).normalized() if (p-Vector([max(-.465,min(.465,x)) for x in p])).length>1e-6 else Vector((0,0,1)))*crumble(p)) for p in v2],f2,uv2)
for o in (lo,):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0006); bm.to_mesh(o.data); bm.free()
s=cycles(16,64,64,denoise=False); im=bpy.data.images.new('n',1536,1024,float_buffer=False); im.colorspace_settings.name='Non-Color'; ao=bpy.data.images.new('ao',1536,1024); ao.colorspace_settings.name='Non-Color'
m,t=mat('b'); ni=t.n('ShaderNodeTexImage'); lo.data.materials.append(m); hi.data.materials.append(m)
s.render.bake.use_selected_to_active=True; s.render.bake.cage_extrusion=.045; s.render.bake.margin=10
sel(hi); lo.select_set(True); bpy.context.view_layer.objects.active=lo
ni.image=im; t.N.active=ni; bpy.ops.object.bake(type='NORMAL'); im.filepath_raw='/home/claude/work/bl/tex/cube_n.png'; im.file_format='PNG'; im.save(); s.cycles.samples=24; ni.image=ao; bpy.ops.object.bake(type='AO'); ao.filepath_raw='/home/claude/work/bl/tex/cube_ao.png'; ao.file_format='PNG'; ao.save()
bpy.data.objects.remove(hi); sel(lo); bpy.ops.export_scene.gltf(filepath='/home/claude/work/dev/assets/cube.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='NONE'); print('CUBE',len(lo.data.polygons))
