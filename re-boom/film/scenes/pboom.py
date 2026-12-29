# the tall blast for phones: the street of phero.py, the same fire at 0.837 of its size. fr=a:b renders frames
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
import fx;fx.PUD[:]=[(.05,-4.25,1.55,2.15,.10),(-2.7,-1.1,1.1,.4,.06),(2.5,-.9,1.,.45,.06),(-1.2,2.2,2.4,.8,.07),(2.6,2.9,2.2,.7,.07)]
from machine import tube
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',640));H=int(a.get('h',1360));SPP=int(a.get('spp',6));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/pboom_%03d.exr');ENV=a.get('env','env8b.hdr');FR=[int(v) for v in a.get('fr','0:43:1').split(':')]
KS=.615/.735;heat=np.load(HERE+'fluid/heat.npy');CW=Vector((.58,-.34,.76))   # the fire was simulated around this point
reset();red=paint();ins=paint('inside',((.28,.0038,.0165,1),(.48,.010,.040,1)),.7,1.6);side=paint('side',((.020,.013,.050,1),(.040,.024,.090,1)),1.25,1.5);st=steel();gd=gold();wh=whitep();pu=puddle();asp=asphalt();wire=filament('wire',2500,150);cg=gold('coins',.16);ds=steel('dark',.55)
rr=np.random.default_rng(12);ground(step=F('step',.014),mat=asp,wat=pu,rings=[(rr.uniform(-1.6,1.6),rr.uniform(-3.4,-1.3),.03+.40*rr.random()**1.5,.0016*(.5+rr.random())) for _ in range(34)]);GZ=.030
C0=Vector((-.62,-.30,.615+GZ-.006));DT=1/120.;SL=1.14;ZT=1.33;G_=9.8*KS
mov=[];rg=np.random.default_rng(9)
def cen(o):
    me=o.data;c=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',c);return o.matrix_world@Vector(c.reshape(-1,3).mean(0).tolist())
bm={0:st,1:red,2:gd,3:gd,4:wh};e,ps=bomb(bm,C0,rot=(.06,-.10,-.10),R=.615);bpy.context.view_layer.update();cf=next(cen(o) for o in ps if o.name.startswith('p_front'))
FV_=Vector((F('fx',-.35),F('fy',-7.4),F('fz',4.3)))*KS
for o in ps:
    mw=o.matrix_world.copy();c=cf.copy() if o.name.startswith('badge') else cen(o);d=(c-C0);d=d.normalized() if d.length>.05 else Vector((0,0,1));sp=7.5+4.5*rg.random();v=d*sp+Vector(rg.normal(size=3)*.9);v.z+=1.6;v*=KS
    if o.name.startswith(('p_front','badge')): v,ax,w=FV_,Vector((.80,.28,-.52)).normalized(),4.6
    elif o.name.startswith(('neck','plug')): v,ax,w=Vector((.5,-.6,12.))*KS,Vector((.6,.7,.1)).normalized(),7.
    else: ax=Vector(rg.normal(size=3)).normalized();w=6+9*rg.random()
    o.parent=None;o.matrix_world=mw;mov.append((o,mw,c,v,ax,w,G_*2))
for i,(k,x,y,z,ry) in enumerate((('B',-1.12,.30,ZT,.02),('O',-.17,.32,ZT+.012,-.02),('M',.05,.10,GZ-.004,-.05))):
    before=set(bpy.data.objects);sign_letter(k,(side,ins,wire),(x,y,z),ry,s=SL,seed=i+3,group=None,lamp=F('lamp',.30),dead={'B':(20,),'O':(),'M':(9,)}[k]);new=[o for o in bpy.data.objects if o not in before];c=Vector((x+(.38,.51,.55)[i]*SL,y,z+.5*SL))
    v=(Vector((-1.5,1.5,2.7)),Vector((1.0,1.7,3.3)),Vector((3.0,1.5,1.4)))[i]*KS;ax=(Vector((-.75,.30,.45)),Vector((-.80,-.20,-.35)),Vector((-.70,.25,-.55)))[i].normalized();bpy.context.view_layer.update()
    for o in new: mov.append((o,o.matrix_world.copy(),c,v,ax,(1.7,2.2,2.1)[i],G_*1.2))
for n_,pts_,r_,v_,w_ in(('p1',[(-.86,.44,.0),(-.86,.44,2.44)],.026,(-1.2,1.6,.9),.8),('p2',[(.66,.44,.0),(.66,.44,2.44)],.026,(1.6,1.7,.8),.9),('h1',[(-1.24,.38,1.265),(1.12,.38,1.265)],.030,(-.2,2.2,2.6),1.6),('h2',[(-1.24,.52,1.265),(1.12,.52,1.265)],.022,(.3,2.6,2.2),1.3),('h3',[(-.86,.44,2.42),(.66,.44,2.42)],.020,(.1,2.4,2.4),1.4),('d1',[(-.86,.44,.10),(.66,.44,1.22)],.014,(-.4,2.4,1.7),1.8),('d2',[(.66,.44,.10),(-.86,.44,1.22)],.014,(.5,2.5,1.5),1.7),('b1',[(-.86,.44,1.70),(-.86,1.35,.02)],.020,(-1.1,1.7,.7),.7),('b2',[(.66,.44,1.70),(.66,1.35,.02)],.020,(1.4,1.8,.7),.8)):
    before=set(bpy.data.objects);tube(n_,pts_,r_,ds,False);c=(Vector(pts_[0])+Vector(pts_[-1]))/2;bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in before]: mov.append((o,o.matrix_world.copy(),c,Vector(v_)*KS,Vector(rg.normal(size=3)).normalized(),w_,G_))
cr=.112/.985
for x,y,rx,ry_,rz in((-.98,-1.32,.03,-.05,.7),(-1.12,-1.18,.10,.16,2.1),(.18,-2.06,-.04,.03,4.),(1.06,-.96,.05,.02,1.2),(.92,-1.72,.04,-.05,5.),(-.95,-2.62,-.06,.05,3.3)):
    z0=float(ground_z(np.array([x]),np.array([y]))[0]);o=link(mesh('coin',{2:cg,3:cg}));o.matrix_world=Matrix.Translation((x,y,max(z0,.004)+.022+(.03 if rx==.10 else 0)))@Euler((rx,ry_,rz)).to_matrix().to_4x4()@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Scale(cr,4)
for i in range(int(F('coins',78))):
    d=rg.normal(size=3);d[0]*=.8;d[1]=-abs(d[1])*1.1;d[2]=abs(d[2])*1.25;d/=np.linalg.norm(d);p=C0+Vector((d*.30*rg.random()).tolist());o=link(mesh('coin',{2:cg,3:cg}));mw=Matrix.Translation(p)@Euler(rg.normal(size=3)*3).to_matrix().to_4x4()@Matrix.Scale(cr*.94,4);o.matrix_world=mw;mov.append((o,mw,p,Vector((d*(5.+9.*rg.random())).tolist())*KS,Vector(rg.normal(size=3)).normalized(),9+16*rg.random(),G_*2))
def pose(t):
    for o,mw,c,v,ax,w,g in mov:
        k=1.1;q=(1-math.exp(-k*t))/k;p=v*q-Vector((0,0,.5*g*t*t));M_=Matrix.Translation(c+p)@Matrix.Rotation(w*q,4,ax)@Matrix.Translation(-c)@mw;z=(c+p).z
        if z<.08: M_=Matrix.Translation((0,0,.08-z))@M_
        o.matrix_world=M_
b=bpy.data.lights.new('fire','POINT');b.color=(1.,.50,.17);lo=link(bpy.data.objects.new('fire',b));lo.visible_camera=False;lo.visible_glossy=False
em=M('ball');en=em.n('ShaderNodeEmission');en.inputs[0].default_value=(1.,.46,.13,1);ball=em.done(en);ball.cycles.emission_sampling='NONE';bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=20);bo=bpy.context.object;bo.data.materials.append(ball);bo.visible_camera=False;bo.visible_diffuse=False;bo.visible_shadow=False
world(TEX+ENV,F('env_k',.66),rot=-2.545,seen=.56);area((-2.4,4.2,4.8),(0,0,.5),4.2,1.4,(.62,.50,1.),3.6,'top');area((-5.6,-1.6,1.4),(-.6,0,.6),.5,3.0,(1.,.13,.18),7.,'neonL');area((5.8,-.8,1.8),(.8,0,.6),.5,3.2,(.36,.20,1.),9.,'neonR');area((-3.4,-4.6,3.6),(.4,-.4,.7),2.6,1.5,(.86,.80,1.),1.5,'key')
CAM=Vector((F('cx',-.50),F('cy',-4.45),F('cz',.42)));TV=Vector((F('tx',-.60),-.30,F('tz',.70)));FV=F('fov',40.76);FC=F('focus',3.75);cam=camera(CAM,tuple(TV),FV,W,H,focus=FC,ap=.036,ratio=1.3)
s=bpy.context.scene;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.55;s.render.motion_blur_position='START'
inv=lambda p:[(p[i]-C0[i])/KS+CW[i] for i in range(3)]
import json;json.dump({'at':list(CAM),'to':list(TV),'fov':FV,'focus':FC,'ap':.036,'ks':KS,'wat':inv(CAM),'wto':inv(TV),'front':[list(cf),list(FV_),G_*2]},open(HERE+'out/pboom.json','w'))
print('built',round(time.time()-T0,1),'s',flush=True)
for f in range(*FR):
    if os.path.exists(OUT%f) and a.get('over')!='1': continue
    h,cz,ra=heat[min(f,len(heat)-1)]
    for k,df in((f+1,0.),(f+2,1.)):
        pose((f+df)*DT)
        for o,*_ in mov:
            o.rotation_mode='QUATERNION';o.keyframe_insert('location',frame=k);o.keyframe_insert('rotation_quaternion',frame=k)
    for o,*_ in mov:
        try:
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'
        except Exception: pass
    b.energy=F('fk',95.)*h*KS*KS;b.shadow_soft_size=max(.12,ra*.55)*KS;lo.location=(C0.x,C0.y,(cz-CW.z)*KS+C0.z);bo.location=lo.location;bo.scale=(max(.05,ra*1.0)*KS,)*3;en.inputs[1].default_value=F('bk',9.)*min(1.,h/8.)
    s.frame_set(f+1);render(OUT%f,SPP,DEV,thr=F('thr',.05),bounces=6,mist=12.);print('frame',f,round(time.time()-T0,1),'s',flush=True)
