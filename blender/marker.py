# a highlighter: slim barrel, ribbed collar, chisel tip, cap pushed on the back end with a clip
import os
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_vera/lib.py')).read(),'lib','exec')); exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_vera/export.py')).read(),'export','exec'))
sc=reset(1200,700,64)
YL=mat_plain('yellow',srgb('#ffd91a'),.32,0,.5); WH=mat_plain('white',srgb('#f4f2ec'),.30,0,.5); DK=mat_plain('dark',srgb('#1a2230'),.38,0,.5); TP=mat_plain('tip',srgb('#ffe14d'),.9,0,.1); CY=mat_plain('cyan',srgb('#14b4f2'),.3,0,.5)
IDS={'white':6,'yellow':7,'dark':8,'tip':9,'cyan':10}
def lathe(prof,mat,n=72,name='l',sq=1.,ang=32):
    """prof: (z along the pen, radius); smooth, uv: arc cm, z cm"""
    V=[];F=[];UV=[]
    for z,r in prof:
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a)*sq,z))
    m=len(prof)
    for j in range(m-1):
        for i in range(n): k=(i+1)%n; F.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i)); r=max(prof[j][1],prof[j+1][1]); u0,u1=2*math.pi*i/n*r,2*math.pi*(i+1)/n*r; UV.append([(u0,prof[j][0]),(u1,prof[j][0]),(u1,prof[j+1][0]),(u0,prof[j+1][0])])
    for j,fl in ((0,1),(m-1,0)):
        if prof[j][1]>1e-3: q=[j*n+i for i in range(n)]; F.append(tuple(q[::-1] if fl else q)); UV.append([(0,prof[j][0])]*n)
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); uv=me.uv_layers.new(name='uv'); uv.data.foreach_set('uv',np.array([c for f in UV for p in f for c in p],np.float32)); me.materials.append(mat); me.validate(); o=link(bpy.data.objects.new(name,me)); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang)); return o
def rnd(z0,r0,z1,r1,c,n=6):
    """profile between two rings with rounded corners of radius c on both ends"""
    P=[(z0,max(0,r0-c))]+[(z0+c-c*math.cos(a),r0-c+c*math.sin(a)) for a in np.linspace(.0,math.pi/2,n)][1:]+[(z1-c+c*math.sin(a),r1-c+c*math.cos(a)) for a in np.linspace(0,math.pi/2,n)]; return P
O=[]
# chisel: felt wedge, slanted; pen axis is z, tip at z=0 going up
bm=bmesh.new(); vs=[]
for z,w,d,s in [(0.0,.44,.10,.20),(.16,.47,.20,.14),(.55,.50,.36,.0),(1.15,.50,.42,0)]:
    vs.append([bm.verts.new((x*w/2,y*d/2,z+s*(x+1)*.5*(1 if z<.5 else 0))) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))])
for a,b in zip(vs,vs[1:]):
    for i in range(4): bm.faces.new((a[i],a[(i+1)%4],b[(i+1)%4],b[i]))
bm.faces.new(vs[0][::-1]); bm.faces.new(vs[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('tip'); bm.to_mesh(me); bm.free(); me.materials.append(TP); tip=link(bpy.data.objects.new('tip',me)); me.uv_layers.new(name='uv'); m=tip.modifiers.new('b','BEVEL'); m.width=.045; m.segments=4; m.limit_method='ANGLE'; m.angle_limit=.5; mods(tip); bpy.ops.object.shade_smooth_by_angle(angle=.9); O.append(tip)
O.append(lathe([(.62,.30)]+[(.62,.33),(.66,.36),(1.0,.42),(1.35,.47),(1.40,.47),(1.44,.45),(1.44,.40)],DK,name='nose'))
# ribbed collar
P=[(1.42,.44),(1.44,.52)]
for k in range(7): z=1.52+k*.20; P+=[(z,.585),(z+.05,.60),(z+.10,.60),(z+.15,.585),(z+.175,.562)]
P+=[(2.94,.60),(2.98,.60),(3.02,.58)]; O.append(lathe(P,YL,name='collar',ang=24))
O.append(lathe([(3.0,.56)]+[(3.0,.63),(3.03,.665),(3.10,.68)]+[(z,.68+.03*math.sin((z-3.1)/6.9*math.pi)) for z in np.linspace(3.4,9.7,22)]+[(10.0,.68),(10.06,.665),(10.08,.63),(10.08,.56)],WH,name='barrel'))
O.append(lathe([(10.02,.60),(10.05,.675),(10.10,.69),(10.24,.69),(10.29,.675),(10.30,.62)],CY,name='ring'))
O.append(lathe([(10.28,.58),(10.28,.66),(10.33,.70),(10.42,.715),(12.4,.70),(12.75,.68),(12.92,.62),(13.0,.50),(13.02,.30),(13.02,.0)],YL,name='cap'))
# clip
cl=prism('clip',[(-.17,.70),(.17,.70),(.17,.83),(.12,.88),(-.12,.88),(-.17,.83)],10.55,12.55,.035,YL,3,20); cl.data.uv_layers.new(name='uv') if not cl.data.uv_layers else None; O.append(cl)
bpy.context.view_layer.update(); D=os.environ.get('DST',OUT); export(O,D+'/marker.bin',IDS)
if os.environ.get('LOOK','1')=='1':
    e=bpy.data.objects.new('e',None); link(e)
    for o in O: o.parent=e
    e.rotation_euler=(math.radians(-6),math.radians(68),math.radians(28)); e.location=(-4,0,.9)
    bpy.ops.mesh.primitive_plane_add(size=200); bpy.context.object.data.materials.append(mat_plain('pp',srgb('#f3ecdd'),.9,0,.1))
    area((-20,-14,26),(0,0,0),(16,16),9000,(1.,.96,.9)); area((26,-10,14),(0,0,0),(14,20),2500,(.86,.93,1.)); area((0,0,50),(0,0,0),(60,60),9000)
    camera((0,-22,17),(1.4,0,.6),fov=26); render(OUT+'/marker.png')
