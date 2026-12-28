# Sonde rebuild: mesh helpers. Sizes are written in millimetres, 1 Blender unit = 100 mm.
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
D=bpy.data; U=0.01
MATS={}
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); GROUPS.clear()
def mat(n,col=(.8,.8,.8),metal=0,rough=.5):
    if n in MATS: return MATS[n]
    m=D.materials.new(n); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Metallic'].default_value=metal; p.inputs['Roughness'].default_value=rough
    MATS[n]=m; return m
GROUPS={}
class Group:
    """collects geometry per material, then becomes one mesh object with several material slots"""
    def __init__(s,name): s.name=name; s.bm=bmesh.new(); s.mats=[]; s.uv0=s.bm.loops.layers.uv.new('UVMap'); s.uv1=s.bm.loops.layers.uv.new('UV2'); GROUPS[name]=s
    def mi(s,m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s,bm,m,M=None,free=True):
        i=s.mi(m); vm={}
        u0=bm.loops.layers.uv.get('UVMap'); u1=bm.loops.layers.uv.get('UV2')
        for v in bm.verts: vm[v]=s.bm.verts.new((M@v.co) if M else v.co)
        flip=M is not None and M.determinant()<0
        for f in bm.faces:
            vs=[vm[v] for v in f.verts]
            if flip: vs=vs[::-1]
            try: nf=s.bm.faces.new(vs)
            except ValueError: continue
            nf.material_index=i; nf.smooth=True
            if u0 or u1:
                ls=list(f.loops); ls=ls[::-1] if flip else ls
                for a,b in zip(nf.loops,ls):
                    if u0: a[s.uv0].uv=b[u0].uv
                    if u1: a[s.uv1].uv=b[u1].uv
        if free: bm.free()
        return s
    def build(s,parent=None,angle=38,loc=(0,0,0)):
        me=D.meshes.new(s.name); s.bm.to_mesh(me); s.bm.free()
        for m in s.mats: me.materials.append(MATS[m])
        me.set_sharp_from_angle(angle=math.radians(angle))
        o=D.objects.new(s.name,me); bpy.context.scene.collection.objects.link(o); o.location=loc
        w=o.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; w.weight=60; w.mode='FACE_AREA_WITH_ANGLE'
        if parent: o.parent=parent
        s.o=o; return o
def tr(x=0,y=0,z=0): return Matrix.Translation((x*U,y*U,z*U))
def rot(a,ax): return Matrix.Rotation(math.radians(a),4,ax)
def box(sx,sy,sz,bev=.4,seg=2,at=(0,0,0),only=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(sx*U,sy*U,sz*U),verts=bm.verts)
    if bev:
        ed=[e for e in bm.edges if only is None or only(e)]
        bmesh.ops.bevel(bm,geom=ed,offset=min(bev,sx*.49,sy*.49,sz*.49)*U,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
    bmesh.ops.translate(bm,vec=Vector(at)*U,verts=bm.verts); return bm
def lathe(prof,n=48,axis='Y',at=(0,0,0),caps=True):
    """prof: [(radius, along)] in mm; axis: direction of 'along'"""
    bm=bmesh.new(); rings=[]
    for r,h in prof:
        if r<=1e-6: rings.append([bm.verts.new((0,0,h*U))]); continue
        rings.append([bm.verts.new((math.cos(2*math.pi*i/n)*r*U,math.sin(2*math.pi*i/n)*r*U,h*U)) for i in range(n)])
    for a,b in zip(rings,rings[1:]):
        for i in range(n):
            j=(i+1)%n
            if len(a)==1 and len(b)==1: continue
            if len(a)==1: bm.faces.new((a[0],b[j],b[i]))
            elif len(b)==1: bm.faces.new((a[i],a[j],b[0]))
            else: bm.faces.new((a[i],a[j],b[j],b[i]))
    if caps:
        if len(rings[0])>1: bm.faces.new(rings[0][::-1])
        if len(rings[-1])>1: bm.faces.new(rings[-1])
    R={'Z':Matrix.Identity(4),'Y':Matrix.Rotation(-math.pi/2,4,'X'),'X':Matrix.Rotation(math.pi/2,4,'Y')}[axis]
    bmesh.ops.transform(bm,matrix=R,verts=bm.verts); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bmesh.ops.translate(bm,vec=Vector(at)*U,verts=bm.verts); return bm
def cyl(r,h,bev=.3,n=48,axis='Y',at=(0,0,0),seg=2):
    p=[]
    for k in range(seg+1): a=math.pi/2*k/seg; p.append((r-bev+bev*math.sin(a),-h/2+bev-bev*math.cos(a)))
    for k in range(seg+1): a=math.pi/2*k/seg; p.append((r-bev+bev*math.cos(a),h/2-bev+bev*math.sin(a)))
    return lathe(p,n,axis,at)
def rr(w,h,r,cx=0,cy=0,n=8):
    r=min(r,w/2-1e-3,h/2-1e-3); pts=[]
    for k,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        ox,oy=cx+sx*(w/2-r),cy+sy*(h/2-r); a0=[0,90,180,270][k]
        for i in range(n+1): a=math.radians(a0+90*i/n); pts.append((ox+math.cos(a)*r,oy+math.sin(a)*r))
    return pts
def oval(w,h,cx=0,cy=0,n=64,e=2.5):
    """superellipse: the shape of a zero"""
    return [(cx+w/2*math.copysign(abs(math.cos(t))**(2/e),math.cos(t)),cy+h/2*math.copysign(abs(math.sin(t))**(2/e),math.sin(t))) for t in (2*math.pi*i/n for i in range(n))]
def circ(r,cx=0,cy=0,n=32): return [(cx+math.cos(2*math.pi*i/n)*r,cy+math.sin(2*math.pi*i/n)*r) for i in range(n)]
def plate(loops,th,bev=.3,seg=1,plane='XZ',at=(0,0,0)):
    """flat part with holes: loops[0] outside, the rest are cutouts. Front face at at.y, thickness goes back (+Y) for XZ; for YZ the front looks to +X; for XY it looks up."""
    cu=D.curves.new('t','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; b=min(bev,th*.49)
    cu.extrude=(th/2-b)*U; cu.bevel_depth=b*U; cu.bevel_resolution=max(seg-1,0); cu.offset=-b*U
    for P in loops:
        sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
        for p,(x,y) in zip(sp.points,P): p.co=(x*U,y*U,0,1)
        sp.use_cyclic_u=True
    o=D.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm=bmesh.new(); bm.from_mesh(me); D.objects.remove(o); D.curves.remove(cu); D.meshes.remove(me)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
    if plane=='XZ': M=Matrix(((1,0,0,0),(0,0,-1,th/2*U),(0,1,0,0),(0,0,0,1)))      # (x,y,z)->(x,-z,y): front looks to -Y
    elif plane=='YZ': M=Matrix(((0,0,1,-th/2*U),(1,0,0,0),(0,1,0,0),(0,0,0,1)))      # front looks to +X, 2D x = world y
    else: M=Matrix.Translation((0,0,-th/2*U))
    bmesh.ops.transform(bm,matrix=M,verts=bm.verts); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bmesh.ops.translate(bm,vec=Vector(at)*U,verts=bm.verts); return bm
def tube(pts,r,n=12,closed=False,cap=True):
    """round tube along a polyline (mm)"""
    P=[Vector(p)*U for p in pts]; bm=bmesh.new(); rings=[]; up=None
    for i,p in enumerate(P):
        a=P[i-1] if (i>0 or closed) else p; b=P[(i+1)%len(P)] if (i<len(P)-1 or closed) else p
        t=(b-a).normalized()
        if up is None: up=Vector((0,0,1)) if abs(t.z)<.9 else Vector((1,0,0))
        s=t.cross(up).normalized(); up=s.cross(t).normalized()
        rings.append([bm.verts.new(p+(s*math.cos(2*math.pi*k/n)+up*math.sin(2*math.pi*k/n))*r*U) for k in range(n)])
    m=len(rings)
    for i in range(m if closed else m-1):
        a,b=rings[i],rings[(i+1)%m]
        for k in range(n): bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k]))
    if cap and not closed: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bm
def text3d(s,size,th,bev,font,seg=4,res=8):
    """upright extruded text, front to -Y, origin at the baseline centre"""
    cu=D.curves.new('t','FONT'); cu.body=s; cu.font=D.fonts.load(font); cu.size=size*U; cu.align_x='CENTER'; cu.resolution_u=res
    cu.extrude=(th/2-bev)*U; cu.bevel_depth=bev*U; cu.bevel_resolution=seg; cu.offset=-bev*U
    o=D.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm=bmesh.new(); bm.from_mesh(me); D.objects.remove(o); D.curves.remove(cu); D.meshes.remove(me)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
    bmesh.ops.transform(bm,matrix=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))),verts=bm.verts)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bm
def screw(r=2.6,h=1.4,at=(0,0,0),axis='Y',torx=True):
    """button head with a hex socket"""
    n=30; prof=[(r,0),(r,-h*.45),(r*.86,-h*.82),(r*.6,-h)]
    bm=bmesh.new(); rings=[]
    for rr_,y in prof: rings.append([bm.verts.new((math.cos(2*math.pi*i/n)*rr_*U,y*U,math.sin(2*math.pi*i/n)*rr_*U)) for i in range(n)])
    def hexr(q,y): 
        out=[]
        for i in range(n):
            a=2*math.pi*i/n; k=(a+math.pi/6)%(math.pi/3)-math.pi/6; rad=q*math.cos(math.pi/6)/math.cos(k); out.append(bm.verts.new((math.cos(a)*rad*U,y*U,math.sin(a)*rad*U)))
        return out
    rings.append(hexr(r*.46,-h)); rings.append(hexr(r*.42,-h*.92)); rings.append(hexr(r*.42,-h*.15))
    for a,b in zip(rings,rings[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if axis=='X': bmesh.ops.transform(bm,matrix=Matrix.Rotation(math.pi/2,4,'Z'),verts=bm.verts)
    if axis=='Z': bmesh.ops.transform(bm,matrix=Matrix.Rotation(-math.pi/2,4,'X'),verts=bm.verts)
    bmesh.ops.translate(bm,vec=Vector(at)*U,verts=bm.verts); return bm
def hexgrille(cols,rows,p,rh,depth,cx,cz,y0,cham=.22):
    """honeycomb sheet, front at y0, holes go back; UVMap = hole centre in the display grid, UV2 = (depth 0..1, wall flag)"""
    bm=bmesh.new(); u0=bm.loops.layers.uv.new('UVMap'); u1=bm.loops.layers.uv.new('UV2')
    dz=p*math.sqrt(3)/2; R=p/math.sqrt(3); W=(cols-1)*p; H=(rows-1)*dz; key={}
    def V(x,y,z):
        k=(round(x*200),round(y*200),round(z*200))
        if k not in key: key[k]=bm.verts.new((x*U,y*U,z*U))
        return key[k]
    for r in range(rows):
        for c in range(cols):
            x=cx-W/2+c*p+(p/4 if r%2 else -p/4); z=cz-H/2+r*dz; uv=((c+.5)/cols,(r+.5)/rows)
            ang=[math.radians(90+60*k) for k in range(6)]
            ring=lambda q,y:[V(x+math.cos(a)*q,y,z+math.sin(a)*q) for a in ang]
            O=ring(R,y0); I=ring((rh+cham)/math.cos(math.pi/6),y0); J=ring(rh/math.cos(math.pi/6),y0+cham); K=ring(rh/math.cos(math.pi/6),y0+depth)
            for A,B,da,db,w in ((O,I,0,0,0),(I,J,0,.06,1),(J,K,.06,1,1)):
                for k in range(6):
                    j=(k+1)%6
                    f=bm.faces.new((A[k],B[k],B[j],A[j]))
                    for l,d in zip(f.loops,(da,db,db,da)): l[u0].uv=uv; l[u1].uv=(d,w)
    bm.normal_update()
    return bm

def openfront(bm):
    """a sheet-metal body has no wall behind its own faceplate"""
    y0=min(v.co.y for v in bm.verts); bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(v.co.y<y0+.02 for v in f.verts)],context='FACES'); return bm
