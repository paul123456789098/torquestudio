import sys; sys.path.insert(0,'/home/claude/work/bl')
from goods import *; from jar import lid, fillet, lathe
reset(); out=[]
def keep(o,n): o.name=n; o.data.name=n; out.append(o); return o
for i,s in enumerate((1,5)): keep(nut(s,44),f'nut{i}')
def bean(n=44,seed=3):
    v=[];f=[];uv=[];nr=n//2
    for j in range(nr+1):
        t=math.pi*j/nr
        for i in range(n):
            a=2*math.pi*i/n; z=math.cos(t); r=math.sin(t)**.86; x=r*math.sin(a); y=-r*math.cos(a); w=1-.10*z; k=1+.05*noise.noise(Vector((x*1.7+seed,y*1.7,z*1.4)))+.016*math.sin(a*7)*r
            v.append((x*.066*w*k,y*.040*w*k+.010*(1-z*z)*(-1),z*.118*k))
    for j in range(nr):
        for i in range(n):
            i2=(i+1)%n; f.append((j*n+i,(j+1)*n+i,(j+1)*n+i2,j*n+i2)); uv+=[(i/n,1-j/nr),(i/n,1-(j+1)/nr),((i+1)/n,1-(j+1)/nr),((i+1)/n,1-j/nr)]
    return mesh_obj('bean',v,f,uv)
keep(bean(),'bean')
# lids with fewer rings for the big fields; profile keeps every visible step
Z=.142
def lidl(seg,k):
    p=fillet([(.3745,.004),(.372,-.006,.004),(.387,-.007,.006),(.3935,.004,.007),(.389,.016,.006),(.3865,.03,.01),(.3865,Z-.0045,.020),(.368,Z,.008),(.352,Z,.007),(.338,Z-.020,.010),(.318,Z-.020,.014),(.215,Z-.015,.03),(.178,Z-.0035,.014),(.152,Z-.0035,.012),(.128,Z-.013,.03),(0,Z-.0115)],k); p[-1]=(0,p[-1][1]); return lathe('lid',p,seg)
keep(lidl(112,3),'lidm'); 
p=fillet([(.36,.0),(.387,-.004,.008),(.3865,Z-.0045,.020),(.360,Z,.010),(.338,Z-.020,.012),(.215,Z-.016,.03),(.165,Z-.0035,.016),(.128,Z-.013,.03),(0,Z-.0115)],3); p[-1]=(0,p[-1][1]); keep(lathe('lids',p,48),'lids')
# shipping case, top seen most: four flaps, tape, sticker
W,D,Hh,T=1.72,1.30,.92,.028; R=random.Random(3)
def box(sz,loc,rx=0,ry=0,bev=.006,n=6):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=sz; bpy.ops.object.transform_apply(scale=True); md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=2; bpy.ops.object.modifier_apply(modifier='b'); o.rotation_euler=(rx,ry,0); o.location=loc; bpy.ops.object.transform_apply(location=True,rotation=True); return o
ps=[box((W,T,Hh),(0,-D/2+T/2,Hh/2)),box((W,T,Hh),(0,D/2-T/2,Hh/2)),box((T,D-2*T,Hh),(-W/2+T/2,0,Hh/2)),box((T,D-2*T,Hh),(W/2-T/2,0,Hh/2)),box((W-.01,D/2-.008,T),(0,-D/4-.002,Hh+T/2+.004),math.radians(.7)),box((W-.01,D/2-.008,T),(0,D/4+.002,Hh+T/2+.002),math.radians(-.35)),box((W,D,T),(0,0,T/2))]
c=join(ps,'case')
# box-mapped uv, 1 unit = one texture repeat of 2.2
ul=c.data.uv_layers.new(name='UVMap') if not c.data.uv_layers else c.data.uv_layers[0]
for pl in c.data.polygons:
    n=pl.normal; a=max(range(3),key=lambda i:abs(n[i]))
    for li in pl.loop_indices:
        q=c.data.vertices[c.data.loops[li].vertex_index].co; ul.data[li].uv={0:(q.y/2.2+.3,q.z/2.2),1:(q.x/2.2,q.z/2.2+.4),2:(q.x/2.2+.5,q.y/2.2+.5)}[a]
for pl in c.data.polygons: pl.use_smooth=False
keep(c,'case')
def strip(w,pts,name,n=8):
    v=[];f=[];uv=[]; L=[0]
    for i in range(1,len(pts)): L.append(L[-1]+(Vector(pts[i])-Vector(pts[i-1])).length)
    for i,q in enumerate(pts):
        for j in range(n+1): v.append((q[0],q[1]+(j/n-.5)*w,q[2]))
    for i in range(len(pts)-1):
        for j in range(n): a=i*(n+1)+j; f.append((a,a+n+1,a+n+2,a+1)); uv+=[(L[i]/L[-1],j/n),(L[i+1]/L[-1],j/n),(L[i+1]/L[-1],(j+1)/n),(L[i]/L[-1],(j+1)/n)]
    return mesh_obj(name,v,f,uv)
z=Hh+T+.0165; e=W/2+.004; tp=[(-e,0,.62),(-e,0,z-.02),(-e+.006,0,z-.006),(-e+.02,0,z)]+[(-e+.02+(2*e-.04)*i/24,0,z-.0035*max(0,1-abs(i-12)/2.0)) for i in range(1,24)]+[(e-.02,0,z),(e-.006,0,z-.006),(e,0,z-.02),(e,0,.62)]
keep(strip(.24,tp,'tape'),'tape')
bpy.ops.mesh.primitive_plane_add(size=1,location=(.40,-.36,Hh+T+.016)); s=bpy.context.object; s.scale=(.66,.42,1); s.rotation_euler=(math.radians(.7),0,0); bpy.ops.object.transform_apply(location=False,rotation=True,scale=True); bpy.ops.object.transform_apply(location=True); keep(s,'sticker')
for o in out: print('N',o.name,len(o.data.polygons))
for x in bpy.context.selected_objects: x.select_set(False)
for o in out: o.select_set(True)
bpy.ops.export_scene.gltf(filepath='/home/claude/work/dev/assets/props.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='NONE',export_animations=False)
