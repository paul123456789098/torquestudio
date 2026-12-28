# operator's side of a studio camera: field monitor with hood, body, battery, handle, lens and matte box, pan bar. Rig space: y forward along the lens, x right, z up, metres
import bmesh, random
DM=[None,None]
R=dict(blk=0,rub=1,alu=2,red=3,glass=4,fab=5,tape=6,led=7)
def ob(name,me,mat,loc=(0,0,0),rot=(0,0,0),bev=0,seg=3,par=None):
    o=link(bpy.data.objects.new(name,me)); o.location=loc; o.rotation_euler=rot; o['m']=R[mat]
    if not me.materials: me.materials.append(DM[0]); me.materials.append(DM[1])
    if bev: m=o.modifiers.new('b','BEVEL'); m.material=1; m.width=bev; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(35); m.harden_normals=True
    if par: o.parent=par
    return o
def bx(name,size,loc,mat,bev=.002,rot=(0,0,0),par=None,seg=3):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=size,verts=bm.verts); me=bpy.data.meshes.new(name); bm.to_mesh(me); me.shade_smooth(); return ob(name,me,mat,loc,rot,bev,seg,par)
def cy(name,r,h,loc,mat,axis='y',n=64,bev=.001,par=None,rot=None,r2=None):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h); me=bpy.data.meshes.new(name); bm.to_mesh(me); me.shade_smooth(); return ob(name,me,mat,loc,rot or {'y':(math.pi/2,0,0),'x':(0,math.pi/2,0),'z':(0,0,0)}[axis],bev,3,par)
def rrect(w,h,r,k=8): 
    P=[]
    for sx,sy,a in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(k+1): t=math.radians(a+90*i/k); P.append((sx*(w/2-r)+r*math.cos(t),sy*(h/2-r)+r*math.sin(t)))
    return P
def slab(name,w,h,r,d,loc,mat,bev=.0015,rot=(0,0,0),par=None,hole=None):
    """rounded plate standing in the xz plane, d thick along y; hole=(w,h,r) cuts a window"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=d/2-bev; cu.bevel_depth=bev; cu.bevel_resolution=2
    for q in [rrect(w-2*bev,h-2*bev,max(r-bev,.0004))]+([rrect(hole[0]+2*bev,hole[1]+2*bev,hole[2]+bev)[::-1]] if hole else []):
        s=cu.splines.new('POLY'); s.points.add(len(q)-1); s.use_cyclic_u=True
        for p,(x,y) in zip(s.points,q): p.co=(x,y,0,1)
    t=bpy.data.objects.new('t',cu); link(t); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
    me.transform(Matrix.Rotation(math.pi/2,4,'X')); me.shade_smooth(); o=ob(name,me,mat,loc,rot,0,3,par); m=o.modifiers.new('e','EDGE_SPLIT'); m.split_angle=math.radians(40); return o
def knurl(name,r,h,loc,mat,axis,n=48,par=None):
    o=cy(name,r,h,loc,mat,axis,n*2,0,par); 
    for v in o.data.vertices:
        a=math.atan2(v.co.y,v.co.x); q=math.hypot(v.co.x,v.co.y)
        if q>1e-5: k=1-.035*(round(a/(math.pi/n))%2); v.co.x*=k; v.co.y*=k
    return o
def tube(name,pts,r,mat,par=None):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; cu.resolution_u=16; s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    t=link(bpy.data.objects.new('t',cu)); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); me.shade_smooth(); return ob(name,me,mat,par=par)
LW,LH=.160,.0875            # picture area of the monitor
def monitor(par):
    M=bpy.data.objects.new('mon',None); link(M); M.parent=par; M.location=(-.035,-.52,.262); M.rotation_euler=(math.radians(14),0,math.radians(-7))
    # screen looks along -y
    slab('mb',.200,.136,.010,.026,(0,.013,-.006),'blk',.0022,par=M); slab('mz',.196,.132,.008,.004,(0,-.0015,-.006),'blk',.0009,par=M,hole=(LW+.003,LH+.003,.0015)); 
    for sx in (-1,1):
        for z in (.054,-.066): cy('sc',.0031,.003,(sx*.092,-.0038,z),'alu','y',24,.0005,par=M); cy('sh',.0014,.0012,(sx*.092,-.0056,z),'rub','y',6,0,par=M)
    for i in range(6): slab('bt',.0135,.0078,.0018,.0042,(-.070+.0195*i,-.0042,-.061),'rub',.0009,par=M)
    knurl('kn',.0085,.010,(.066,-.0085,-.060),'alu','y',36,par=M); cy('kc',.0062,.0014,(.066,-.0140,-.060),'blk','y',48,.0004,par=M)
    cy('td',.0017,.002,(.082,-.0040,.054),'led','y',24,.0005,par=M)
    # hood: four thin padded panels
    d=.074
    def panel(n,a,b,c,e,t=.0022):
        me=bpy.data.meshes.new(n); A=[Vector(q) for q in (a,b,c,e)]; nn=(A[1]-A[0]).cross(A[3]-A[0]).normalized()*t; me.from_pydata([*A,*[q+nn for q in A]],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); me.shade_smooth(); return ob(n,me,'fab',bev=.0009,seg=2,par=M)
    x,z0,z1=.099,.0615,-.073; panel('hT',(-x,-.003,z0),(x,-.003,z0),(x*1.07,-d,z0+.010),(-x*1.07,-d,z0+.010)); panel('hL',(-x,-.003,z1),(-x,-.003,z0),(-x*1.07,-d,z0+.010),(-x*1.05,-d*.52,z1)); panel('hR',(x,-.003,z0),(x,-.003,z1),(x*1.05,-d*.52,z1),(x*1.07,-d,z0+.010))
    # arm down to the handle
    cy('a1',.009,.030,(0,.018,-.086),'alu','z',48,.0012,par=M); me=bpy.data.meshes.new('ball'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=24,radius=.0135); bm.to_mesh(me); me.shade_smooth(); ob('ball_',me,'alu',(0,.018,-.106),par=M); knurl('ak',.012,.020,(.024,.018,-.106),'blk','x',30,par=M)
    return M
def rig():
    DM[:]=[bpy.data.materials.new('d0'),bpy.data.materials.new('d1')]
    P=bpy.data.objects.new('rig',None); link(P); mon=monitor(P)
    bx('body',(.150,.290,.168),(0,-.415,0),'blk',.006,par=P,seg=4); bx('side',(.010,.230,.120),(.079,-.415,-.004),'blk',.003,par=P); bx('sideL',(.008,.200,.128),(-.078,-.405,0),'blk',.003,par=P)
    for i in range(9): bx('rib',(.0035,.150,.0040),(.0855,-.440,.040-.010*i),'rub',.0012,par=P)
    for i in range(7): bx('ven',(.080,.0042,.004),(0,-.345-.011*i,.0852),'rub',.0010,par=P)
    # battery on the back with its tape label
    bx('plate',(.120,.012,.150),(0,-.566,-.004),'alu',.003,par=P); bx('bat',(.100,.062,.146),(0,-.603,-.006),'blk',.009,par=P,seg=4); slab('tp',.078,.034,.0006,.0005,(.002,-.6345,.026),'tape',.0002,(0,math.radians(2.2),0),P); 
    for i in range(5): cy('le',.0016,.002,(-.030+.008*i,-.6348,-.052),'led' if i<4 else 'rub','y',16,.0003,par=P)
    # top handle: a bar with threaded holes on two posts
    bx('hd',(.030,.300,.017),(0,-.440,.132),'alu',.004,par=P,seg=4); 
    for y in (-.325,-.555): bx('po',(.024,.026,.046),(0,y,.104),'alu',.004,par=P)
    for i in range(12): cy('ho',.0036,.0012,(0,-.312-.0225*i,.1409),'rub','z',24,.0003,par=P)
    bx('cl',(.034,.040,.018),(-.0,-.515,.1485),'blk',.003,par=P); knurl('ck',.010,.018,(.028,-.515,.1485),'blk','x',30,par=P)
    # lens with gear rings, matte box
    cy('l0',.052,.060,(0,-.240,0),'blk','y',96,.002,par=P); cy('l1',.060,.110,(0,-.160,0),'blk','y',96,.003,par=P)
    for y,r in ((-.225,.0555),(-.180,.0635),(-.130,.0635)): knurl('g',r,.012,(0,y,0),'rub','y',90,par=P)
    cy('l2',.066,.050,(0,-.082,0),'blk','y',96,.003,par=P); cy('ring',.0612,.0022,(0,-.206,0),'red','y',96,.0004,par=P)
    slab('mbx',.190,.170,.008,.030,(0,-.040,0),'blk',.002,par=P,hole=(.128,.110,.004)); 
    def flag(n,a,b,c,e):
        me=bpy.data.meshes.new(n); A=[Vector(q) for q in (a,b,c,e)]; nn=(A[1]-A[0]).cross(A[3]-A[0]).normalized()*.002; me.from_pydata([*A,*[q+nn for q in A]],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); ob(n,me,'blk',bev=.0007,seg=2,par=P)
    flag('fT',(-.093,-.026,.084),(.093,-.026,.084),(.120,.080,.135),(-.120,.080,.135))
    # rods, zoom demand and the pan bar going past the operator
    for sx in (-1,1): cy('rod',.0075,.34,(sx*.030,-.200,-.098),'alu','y',32,.001,par=P)
    bx('br',(.090,.030,.024),(0,-.270,-.098),'blk',.003,par=P); bx('hdp',(.110,.170,.020),(0,-.42,-.098),'blk',.004,par=P); cy('head',.048,.090,(0,-.42,-.156),'blk','x',72,.005,par=P); cy('hc',.034,.110,(0,-.42,-.156),'alu','x',72,.003,par=P); cy('ped',.040,.60,(0,-.42,-.50),'blk','z',72,.004,par=P)
    d=Vector((.62,-.70,-.10)).normalized(); a=Vector((.050,-.42,-.150)); q=d.to_track_quat('Z','Y').to_euler(); cy('pan',.0085,.42,a+d*.21,'alu',n=32,bev=.001,par=P,rot=q); cy('grip',.0145,.120,a+d*.40,'rub',n=48,bev=.004,par=P,rot=q)
    for i in range(9): cy('gr',.0152,.004,a+d*(.352+.012*i),'rub',n=48,bev=.0012,par=P,rot=q)
    # cables
    tube('c1',[(-.120,-.462,.215),(-.158,-.452,.175),(-.145,-.445,.080),(-.088,-.440,.040)],.0032,'rub',P); tube('c2',[(.060,-.545,.030),(.120,-.600,.060),(.135,-.560,-.060),(.060,-.500,-.180),(.045,-.46,-.40),(.05,-.45,-.80)],.0042,'rub',P); tube('c3',[(-.040,-.560,.060),(-.090,-.630,.040),(-.110,-.560,-.090),(-.050,-.470,-.190),(-.045,-.46,-.42),(-.05,-.45,-.80)],.0030,'rub',P)
    cy('cn1',.0055,.020,(-.112,-.464,.216),'alu','x',24,.0008,par=P); cy('cn2',.0062,.020,(-.0865,-.440,.040),'alu','x',24,.0008,par=P)
    return P,mon
EYE=Vector((0,-1.92854,.82918)); PIT=-math.atan2(.82918-.085,1.92854-.155)
def place(P): P.location=EYE; P.rotation_euler=(PIT,0,0)
