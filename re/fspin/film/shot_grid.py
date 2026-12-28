"""shot 1, the grid: hero and games. ARG: w,h,s, what, port(rait)"""
import sys,os,time,json
if 'ARG' in globals(): SRC=os.path.expanduser('~/claude-blend/assets/re_fspin/film.py'); GPU=True; A=dict(ARG)
else: SRC=os.path.abspath('film.py'); GPU=False; A=dict(q.split('=') for q in sys.argv[1:] if '=' in q)
HERE=os.path.dirname(SRC); exec(compile(open(SRC).read(),'film.py','exec')); F=lambda k,d:float(A.get(k,d)); O=A.get('o','/tmp/grid')
W,H,S=int(F('w',640)),int(F('h',350)),int(F('s',48)); what=str(A.get('what','base,white,g1,g2')).split(',')
sc=reset(GPU,S); sc.cycles.volume_bounces=1; sc.cycles.volume_max_steps=96; sc.cycles.max_bounces=6
PORT=int(F('port',0)); LAMP.update(**(dict(x=.268,y=.62,z=F('lz',1.60),tilt=7.) if PORT else dict(x=.40,y=.70,z=F('lz',1.10),tilt=8.))); LED=2.2; LAMPW=6.; WORD=(-20,-20,2.02,.44,27.)
build(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name in('shutter','kerb')]
for j in range(5): grp(bpy.data.objects[f'L{j}'],f'L{j}')
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('led'): grp(o,'L'+o.data.materials[0].name[3])
if PORT:
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('plate0','shaft','rail-0.196','rail0.196','barrel0','barrel1','barrel2','axle','disc','bell','bobbins','caliper'): bpy.data.objects.remove(o)
    LK=.66; SPC=.408
    for o in bpy.data.objects:
        n=o.name
        if n.startswith('tyre'): i=int(n[4]); o.location=(0,0,SPC*(i+.5)); o.rotation_euler=(0,-math.pi/2,0)
        elif n in('rim','nut'): o.location=(0,0,SPC*2.5); o.rotation_euler=(0,-math.pi/2,0)
        elif n.startswith('lamp') : o.scale=(LK,)*3; o.location.x+=F('lx',-.17)
        elif n.startswith('truss'): o.location=(0,0,0)
        elif o.type=='LIGHT' and n.startswith('L'): o.data.size*=LK; o.data.energy*=.62; o.location.x+=F('lx',-.17)
    for o in [o for o in bpy.data.objects if o.name.startswith('truss')]: bpy.data.objects.remove(o)
    bk=bpy.data.materials['blk']
    for z in(-.06,.06): cyl('truss',.016,-5,5,LAMP['y']+.05,LAMP['z']+z,NT(bk))
    cyl('tub',.232,-.05,.05,0,0,NT(bk)); q=bpy.data.objects['tub']; q.rotation_euler=(0,-math.pi/2,0); q.location=(0,0,SPC*2.5-.02)
    bpy.ops.mesh.primitive_circle_add(vertices=64,radius=.234,fill_type='NGON',location=(0,0,SPC*2.5-.05)); bpy.context.object.data.materials.append(bk)
dy=3.4; door(y=dy,x0=-1.,w=5.2,e=30.); vol('haze',F('haze',.012),.55,(-9,-9,-.02),(9,dy-.02,5)); vol('fog',F('fog',.22),.55,(-5.5,.75,-.01),(4.5,dy-.04,1.6),dict(f=1.1,a=.40,b=.74,z0=.02,z1=.9,top=.05))
grp(area('key',(-1.9,-2.7,2.5),(1.8,1.2),16,(1.,.93,.84),(0,0,.4)),'K'); grp(area('rimb',(-1.6,dy-.3,2.95),(1.6,.25),60,(.90,.95,1.),(0,0,.5),120.),'B'); grp(area('side',(-3.3,-.55,.75),(.10,1.5),8,(.95,.97,1.),(0,-.1,.45),100.),'S'); sc.world.lightgroup=''; sc.cycles.adaptive_threshold=.006; pl=emis('pilot',(1.,.86,.62),90.); bpy.ops.mesh.primitive_uv_sphere_add(radius=.007,location=(-3.78,dy-.20,1.42)); po=bpy.context.object; po.data.materials.append(pl.m); grp(po,'S'); bxm=M('ctl'); bxm.set(Base_Color=(.03,.03,.032),Roughness=.5); box('ctl',(-3.86,dy-.19,1.30),(-3.70,dy-.10,1.52),bxm)
OV=[int(q) for q in str(A.get('ov','0,0')).split(',')] if A.get('ov') else [0,0]
if PORT: DW,DH=393,852; cam=camera(yaw=F('yaw',14.),dist=4.3,h=F('ch',1.80),tgt=(F('tx',0.),0,F('tz',.62)),lens=F('lens',113.)); cam.data.sensor_fit='HORIZONTAL'; cam.data.shift_y=F('sy',0.); fd=4.0; cam.data.dof.aperture_fstop=F('fst',1.9)
else: DW,DH=1512,827; cam=camera(yaw=27.,dist=3.75,h=.70,tgt=(-.40,0,.45),lens=42.); fd=3.35; cam.data.dof.aperture_fstop=1.15
cam.data.sensor_width=36.*(DW+2*OV[0])/DW; cam.data.shift_y*=DW/(DW+2*OV[0]); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=fd; cam.data.dof.aperture_ratio=1.6
f=bpy.data.objects['floor']; f.data.materials.clear(); gm=wetground([(1.15,.11,-9,9)],F('lvl',0.),0.,[(.1,-.95,.75,3.2)] if PORT else [(.50,-.62,.62,3.6),(-.35,-1.15,.55,1.6)]); f.data.materials.append(gm.m)
rp=plainrub()
if PORT: stack(-1.02,1.9,2,rp,1); stack(.86,2.3,3,rp,3)
else: stack(-3.05,2.75,3,rp,1); stack(-2.55,3.05,2,rp,2); stack(1.15,2.85,3,rp,3)
tr=M('cloth'); tr.set(Base_Color=(.02,.02,.022),Roughness=.8); [person(*q[:3],tr,q[3]) for q in ([(-1.35,3.05,.2,0),(-.02,3.1,-.3,1)] if PORT else [(-1.55,3.08,.25,0),(.40,3.02,.35,1),(.93,3.16,-.5,0)])]
hs=M('hose'); hs.set(Base_Color=(.012,.012,.013),Roughness=.32); hose([(-2.3,3.6,.02),(-2.2,2.9,.012),(-2.75,2.2,.012),(-1.9,1.75,.012),(-1.35,2.1,.012),(-1.0,1.5,.012),(-1.25,.95,.012),(-.75,.62,.012),(-.42,.42,.012)],.0105,hs)
nr=M('neutral'); nr.set(Base_Color=(.018,.0175,.017),Roughness=.5); sw=Sw(nr.m)
for i in range(3): o=bpy.data.objects[f'tyre{i}']; o.data.materials.clear(); o.data.materials.append(nr.m)
rims=[Sw(bpy.data.materials['rim'])]
nut=bpy.data.objects.get('nut'); nm=bpy.data.materials['anod'].copy(); nut.data.materials.clear(); nut.data.materials.append(nm)
ns0=None
P=campv(cam,W,H); json.dump(dict(pv=[list(r) for r in P],design=[DW,DH,-OV[0],-OV[1],DW+OV[0],DH+OV[1]],eye=list(cam.location),ax=AX,pitch=.408 if PORT else PITCH,lamp=LAMP,stack=PORT,K=(cam.data.lens/1000)**2/cam.data.dof.aperture_fstop/.036*DW,zf=fd),open(O+'_cam.json','w'))
def box2(objs,pad=8):
    xs=[];ys=[]
    for o in objs:
        for c in o.bound_box:
            v=P@(o.matrix_world@Vector(c)).to_4d(); xs.append((v.x/v.w*.5+.5)*W); ys.append((.5-v.y/v.w*.5)*H)
    return [max(0,int(min(xs))-pad),max(0,int(min(ys))-pad),min(W,int(max(xs))+pad),min(H,int(max(ys))+pad)]
cr=box2([bpy.data.objects[f'tyre{i}'] for i in range(3)]); print('crop',cr)
json.dump(cr,open(O+'_crop.json','w'))
sc.render.use_persistent_data=True; q0=int(H*(OV[1]+DH*(.60 if PORT else .70))/(DH+2*OV[1])); pc=[0,q0,W,H]; json.dump(pc,open(O+'_pcrop.json','w'))
if 'base' in what: sw.black(); passes(O+'_base.exr',W,H,S)
if 'white' in what: sw.white(); passes(O+'_white.exr',W,H,S,cr)
if 'g1' in what: sw.gloss(.50); passes(O+'_g1.exr',W,H,S,cr)
if 'g2' in what: sw.gloss(.20); passes(O+'_g2.exr',W,H,S,cr)
if 'paint' in what: sw.black(); gm.pv.outputs[0].default_value=1.; passes(O+'_paint.exr',W,H,S,pc); gm.pv.outputs[0].default_value=0.
if 'wear' in what:
    t=gm.t; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; old=out.inputs[0].links[0].from_socket; e=t.nodes.new('ShaderNodeEmission'); t.links.new(gm.use,e.inputs[0]); t.links.new(e.outputs[0],out.inputs[0]); hz=[o for o in bpy.data.objects if o.name in('haze','fog')]; [setattr(o,'hide_render',True) for o in hz]; passes(O+'_wear.exr',W,H,32,pc,False); [setattr(o,'hide_render',False) for o in hz]; t.links.new(old,out.inputs[0])
if 'rim' in what:
    sw.black(); rs=[bpy.data.objects[n] for n in('rim','nut')]; rc=box2(rs,6); json.dump(rc,open(O+'_rcrop.json','w')); ns=Sw(nm); [q.real() for q in rims]; ns.real(); N=int(F('rn',18))
    for k in range(N):
        for o in rs+[bpy.data.objects[n] for n in('axle','disc','bell','bobbins') if n in bpy.data.objects]: o.rotation_euler=(2*math.pi*k/N/5,-math.pi/2 if PORT else 0,0); PORT and setattr(o,'rotation_mode','XYZ')
        passes(O+f'_rim{k:02d}.exr',W,H,max(32,S//2),rc)
if 'fog' in what: blackall(); passes(O+'_fog.exr',W//2,H//2,S)
