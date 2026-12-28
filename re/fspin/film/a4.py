import sys,os,time
SRC=os.path.abspath('film.py'); exec(compile(open('film.py').read(),'film.py','exec'))
A=dict(q.split('=') for q in sys.argv[1:] if '=' in q); F=lambda k,d:float(A.get(k,d))
W,H,S=int(F('w',640)),int(F('h',350)),int(F('s',48))
sc=reset(False,S); sc.cycles.volume_bounces=1; sc.cycles.volume_max_steps=96; sc.cycles.max_bounces=6
LAMP.update(x=F('lx',.40),y=F('ly',.70),z=F('lz',1.24),tilt=8.); LED=2.2; LAMPW=6.; WORD=(-20,-20,2.02,.44,27.)
build(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name in('shutter','kerb')]
for j in range(5): grp(bpy.data.objects[f'L{j}'],f'L{j}')
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('led'): grp(o,'L'+o.data.materials[0].name[3])
door(y=F('dy',3.4),x0=F('dx',-1.),w=F('dw',5.2),e=30.); vol('haze',F('haze',.012),.55,(-9,-9,-.02),(9,F('dy',3.4)-.02,5)); vol('fog',F('fog',.22),.55,(-5.5,.75,-.01),(4.5,F('dy',3.4)-.04,1.6),dict(f=1.1,a=.40,b=.74,z0=.02,z1=F('fz',.9),top=.05))
grp(area('key',(-1.9,-2.7,2.5),(1.8,1.2),16,(1.,.93,.84),(0,0,.4)),'K'); grp(area('rimb',(F('bx',-1.6),F('dy',3.4)-.3,2.95),(1.6,.25),F('be',60),(.90,.95,1.),(0,0,.5),120.),'B'); grp(area('side',(-3.3,-.55,.75),(.10,1.5),F('se',8),(.95,.97,1.),(0,-.1,.45),100.),'S'); bpy.context.scene.world.lightgroup=''
cam=camera(yaw=F('yaw',27.),dist=F('dist',3.75),h=F('ch',.70),tgt=(F('tx',-.40),0,F('tz',.45)),lens=F('lens',42.)); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=F('dist',3.75)-.40; cam.data.dof.aperture_fstop=F('fst',1.); cam.data.dof.aperture_ratio=1.6
bpy.context.view_layer.update(); Q=quad(cam,W,H,.030,.970,.985,.775); print('title',[round(q,3) for q in Q]); f=bpy.data.objects['floor']; f.data.materials.clear(); f.data.materials.append(wetground(Q,[(1.15,.11,-9,9)],F('lvl',0.)).m)
rp=plainrub(); stack(-3.05,2.75,3,rp,1); stack(-2.55,3.05,2,rp,2); stack(1.15,2.85,3,rp,3)
tr=M('cloth'); tr.set(Base_Color=(.02,.02,.022),Roughness=.8); bt=M('boot'); bt.set(Base_Color=(.012,.012,.012),Roughness=.45)
if F('legs',1):
    for i,(x,y,a) in enumerate([(-1.62,3.12,.3),(-1.40,3.16,-.1),(.42,3.1,.5),(.66,3.18,.1)]): leg(x,y,a,tr,bt,i)
passes(A.get('o','/tmp/a3.exr'),W,H,S)
