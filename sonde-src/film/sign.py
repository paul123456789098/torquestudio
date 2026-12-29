# SIGN: the face of the server that keeps everybody waiting. Two orange digits say how many connections it has. One of them comes off
import sys,os,json; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
from fx import *
import racks
g_=globals(); W_=g_.get('W',760); H_=g_.get('H',412); S_=g_.get('S',0); TAG=g_.get('TAG','sg')
SX,GAP=152.,0.                                            # digit size, mm
CX=146.; ZB=82.                                           # centre of the pair, foot of the digits above the shelf
PIN=[(-34,28),(34,28)]                                    # where the zero hangs, from its own centre
def panel():
    surf('panel',(.0125,.013,.015),.50,smudge=.025,dust=.0,scr=.02,finger=.0,tile=1500,orange=.12,var=.03,dcol=(.10,.10,.10)); surf('lidm',(.062,.064,.069),.34,smudge=.05,dust=.0,scr=.05,finger=.0,tile=1100,orange=.0,edge=.35,ecol=(.42,.42,.42)); surf('gapd',(.004,.004,.005),.8); surf('pinm',(.70,.52,.24),.28,1,smudge=.10,scr=.3,tile=60); surf('scr',(.42,.42,.43),.30,1,smudge=.12,scr=.4,tile=60); surf('wprint',(.80,.785,.74),.55,smudge=.05,dust=.05,tile=200); surf('wprint2',(.50,.49,.46),.55,smudge=.05,dust=.05,tile=200); surf('oenam',(.88,.048,.006),.20,smudge=.05,scr=.05,dust=.01,finger=.05,tile=240,orange=.05,coat=.35); surf('ghost',(.040,.041,.045),.34,smudge=.015,dust=.0,tile=600,orange=.06,var=.03); surf('foam',(.055,.050,.046),.9,dust=.3,tile=90)
    G=Group('panel'); W=1500.; H=262.
    G.add(plate([rr(W,H,3.,0,H/2+7,6)],4.,.7,3,'XZ',(0,0,0)),'panel'); G.add(plate([rr(W,H,3.,0,H*1.5+10.5,6)],4.,.7,3,'XZ',(0,0,0)),'panel'); G.add(box(W+80,40,900,0,1,(0,42,250)),'gapd')
    for x in range(-9,10): pass
    # the lid of the server below, pulled out a little: it catches what falls
    G.add(box(1500,430,60,1.1,3,(0,-150,-30)),'lidm'); return G.build(angle=40)
def digit(c): 
    G=Group('d'+c); G.add(text3d(c,SX,17.,2.7,HERE+'/SGX.ttf',7,24),'oenam'); o=G.build(angle=50); bb=[Vector(v) for v in o.bound_box]; m=sum(bb,Vector())/8; o.data.transform(Matrix.Translation(-m)); o['w']=(max(v.x for v in bb)-min(v.x for v in bb))/U; o['h']=(max(v.z for v in bb)-min(v.z for v in bb))/U; return o
def flat(txt,size,mt,font='SG600.ttf',al='CENTER',res=10):
    cu=D.curves.new('t','FONT'); cu.body=txt; cu.font=D.fonts.load(HERE+'/'+font); cu.size=size*U; cu.align_x=al; cu.fill_mode='FRONT'; cu.resolution_u=res; o=D.objects.new('t',cu); link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); me.materials.clear(); me.materials.append(MATS[mt]); o=D.objects.new('p',me); link(o); o.rotation_euler=(math.pi/2,0,0); return o
def build():
    P=panel(); four=digit('4'); zero=digit('0'); w4,w0=four['w'],zero['w']; gap=8.; T=w4+w0+gap; x4=CX-T/2+w4/2; x0=CX+T/2-w0/2; y=-4.-8.5; four.location=Vector((x4,y,ZB+four['h']/2))*U; zero.location=Vector((x0,y,ZB+zero['h']/2))*U
    # what stays behind: two pins and the clean shape of the digit on the panel
    for dx,dz in PIN:
        c=Group('pin'); c.add(cyl(3.1,6.,.5,28,'Y',(x0+dx,-3.,ZB+zero['h']/2+dz)),'pinm'); c.build(angle=40)
    q=flat('0',SX,'ghost','SGX.ttf'); bb=[Vector(v) for v in q.data.vertices and [v.co for v in q.data.vertices]]; mx=(max(v.x for v in bb)+min(v.x for v in bb))/2; my=(max(v.y for v in bb)+min(v.y for v in bb))/2; q.location=Vector((x0-mx/U,-.06,ZB+zero['h']/2-my/U))*U
    t=flat('connections',g_.get('TS',46.),'wprint'); bpy.context.view_layer.update(); k=T/(t.dimensions.x/U); t.scale=(k,k,k); b=[v.co.x for v in t.data.vertices]; t.location=Vector((CX-(max(b)+min(b))/2/U*k,-.08,ZB-46.))*U
    n=flat('ledger-db',17.,'wprint2'); bpy.context.view_layer.update(); b2=[v.co.x for v in n.data.vertices]; n.location=Vector((CX-T/2-min(b2)/U,-.08,ZB+four['h']+19.))*U
    print('T',T,'w',w4,w0,'h',four['h'],'text size',g_.get('TS',46.)*k); return four,zero,(x0,y,ZB+zero['h']/2),T
def fall(zero,R):
    """the right pin gives way, the zero swings on the left one, tears off and tips over on the lid -> a pose every 1/480 s"""
    f=HERE+'/sim/sign.json'
    if os.path.exists(f) and not g_.get('RESIM'): return [Matrix(m) for m in json.load(open(f))]
    x0,y,z0=R; s=bpy.context.scene; s.render.fps=480; g=9.81; px,pz=PIN[0]; d=math.hypot(px,pz)/1000; I=(zero['w']**2+zero['h']**2)/12/1e6*1.25; a0=math.atan2(-px,pz); th=a0; w=0.; n1=g_.get('N1',62); P=[]
    for i in range(n1):
        for _ in range(4): w+=(-g*d/(I+d*d)*math.sin(th)-w*1.2)/1920; th+=w/1920
        r=a0-th; tilt=-.0045*math.exp(i/13.)*.12; out=-(math.exp(i/17.)-1)*.115; c,q=math.cos(r),math.sin(r)
        # centre of the zero: hangs from the pin, turned by r clockwise as seen from the front
        cx=px+(-px)*c+(-pz)*q; cz=pz+(px)*q+(-pz)*c; M=Matrix.Translation(Vector((x0+cx,y+out,z0+cz))*U)@Matrix.Rotation(r,4,'Y')@Matrix.Rotation(tilt,4,'X'); P.append(M)
    bpy.ops.rigidbody.world_add(); rw=s.rigidbody_world; rw.substeps_per_frame=12; rw.solver_iterations=40; rw.point_cache.frame_end=2000; s.gravity=(0,0,-98.1)
    def ps(loc,dim):
        bpy.ops.mesh.primitive_cube_add(size=1,location=Vector(loc)*U); o=bpy.context.object; o.scale=Vector(dim)*U; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); bpy.ops.rigidbody.object_add(type='PASSIVE'); o.rigid_body.collision_shape='BOX'; o.rigid_body.friction=g_.get('FRI',.5); o.rigid_body.restitution=g_.get('RES',.55); o.rigid_body.use_margin=True; o.rigid_body.collision_margin=0.; o.hide_render=True; return o
    C=[ps((0,-150,-30),(1500,430,60)),ps((0,20,300),(1500,40,700))]; bpy.context.view_layer.objects.active=zero; [o.select_set(False) for o in D.objects]; zero.select_set(True); bpy.ops.rigidbody.object_add(type='ACTIVE'); b=zero.rigid_body; b.collision_shape='CONVEX_HULL'; b.mass=.09; b.friction=g_.get('FRI',.5); b.restitution=g_.get('RES',.55); b.linear_damping=g_.get('LD',.10); b.angular_damping=g_.get('AD',.45); b.use_margin=True; b.collision_margin=.002; b.use_deactivation=False; b.kinematic=True; zero.rotation_mode='QUATERNION'
    for i,M in enumerate(P):
        zero.matrix_world=M; zero.keyframe_insert('location',frame=i+1); zero.keyframe_insert('rotation_quaternion',frame=i+1)
    b.keyframe_insert('kinematic',frame=n1); b.kinematic=False; b.keyframe_insert('kinematic',frame=n1+1); o=[]
    for fr,a1,a2 in((g_.get('F1',250),g_.get('AD',.45),g_.get('LD',.10)),(g_.get('F2',330),g_.get('AD2',.995),g_.get('LD2',.97))): b.angular_damping=a1; b.linear_damping=a2; b.keyframe_insert('angular_damping',frame=fr); b.keyframe_insert('linear_damping',frame=fr)
    for i in range(1,900): s.frame_set(i); o.append([list(r) for r in zero.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world])
    zero.animation_data_clear(); bpy.ops.rigidbody.object_remove(); [D.objects.remove(c) for c in C]; bpy.ops.rigidbody.world_remove(); os.makedirs(HERE+'/sim',exist_ok=True); json.dump(o,open(f,'w')); return [Matrix(m) for m in o]
def light():
    c=Vector((CX+10,0,110)); K=[area(c+Vector((-420,-980,560)),c+Vector((14,0,-10)),(330,330),g_.get('KEY',190.),(1.,.965,.92),math.radians(g_.get('SPR',26)))]; group('key',K)
    R=[area(c+Vector((620,-240,330)),c+Vector((60,0,-20)),(120,420),g_.get('RIM',22.),(.62,.78,1.),math.radians(70))]; group('rim',R)
    M=[area((-900,-900,900),(-100,0,90),(700,500),g_.get('MOON',30.),(.46,.66,1.),math.radians(100))]; group('moon',M)
    # the tall window of the hall, seen only in what shines
    m,g,o=new('winr'); u=g('ShaderNodeTexCoord',out=2); q=g('ShaderNodeSeparateXYZ',{0:u}); gx=g.m('PINGPONG',g.m('MULTIPLY',(q,0),7.),.5); gz=g.m('PINGPONG',g.m('MULTIPLY',(q,1),9.),.5); k=g.m('MULTIPLY',g.ramp(gx,.04,.07),g.ramp(gz,.04,.07)); g.put(o,'Surface',g('ShaderNodeEmission',{'Color':(.62,.78,1.,1),'Strength':g.m('MULTIPLY',k,g_.get('WIN',5.))})); m.cycles.emission_sampling='NONE'
    P=[(-1,-1),(1,-1),(1,.35)]+[(math.cos(a),.35+math.sin(a)*.65) for a in [math.pi*i/30 for i in range(1,30)]]+[(-1,.35)]; me=D.meshes.new('win'); me.from_pydata([(x*6.,0,z*8.) for x,z in P],[],[list(range(len(P)))]); uv=me.uv_layers.new(name='UVMap')
    for l in me.loops: v=P[l.vertex_index]; uv.data[l.index].uv=(v[0]*.5+.5,v[1]*.5+.5)
    me.materials.append(m); w=D.objects.new('win',me); link(w); w.location=Vector((-900,-2600,1500))*U; w.rotation_euler=(math.radians(-24),0,math.radians(-22)); w.visible_camera=False; w.visible_diffuse=False; w.visible_shadow=False; group('rim',[w])
def cam():
    W=g_.get('FW',640.); mm=g_.get('MM',90.); d=mm/36*W; x=g_.get('CMX',-110.); z=g_.get('CMZ',250.); zc=g_.get('ZC',96.); return lens((x,-d,z),(x,0,z),mm,g_.get('F',4.5),(CX,-14,110),(-x/W,(zc-z)/W))
if g_.get('RUN',1):
    reset(); racks.mats(); four,zero,R,T=build(); M=fall(zero,R); light(); o=cam(); out=os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/'
    def pose(t): t=max(0,min(len(M)-1.001,t)); i=int(t); f=t-i; a,b=M[i],M[i+1]; q=a.to_quaternion().slerp(b.to_quaternion(),f); zero.matrix_world=Matrix.Translation(a.translation.lerp(b.translation,f))@q.to_matrix().to_4x4()
    if g_.get('INFO'):
        for i in range(0,len(M),20): t=M[i].translation/U; e=M[i].to_euler(); print(i,[round(v) for v in t],[round(math.degrees(v)) for v in e])
    if 'FR' in g_: pose(g_['FR'])
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{})) if not g_.get('CROP') else expose_crop(out+TAG,W_,H_,S_,g_['CROP'],**{k:v for k,v in g_.get('SH',{}).items() if k!='dw'})
    elif g_.get('CLIP'): clip(out+TAG,g_['CLIP'],pose,g_['CROP'],W_,H_,S_,[zero],dt=g_.get('DT',2.),**g_.get('SH',{}))
    elif S_: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
