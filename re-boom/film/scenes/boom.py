# the blast from the place where the camera stops: shell, coins and letters go, fire lights the street. fr=a:b renders frames
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',756));H=int(a.get('h',round(W*827/1512)));SPP=int(a.get('spp',16));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/boom_%03d.exr');ENV=a.get('env','env2.hdr');FR=[int(v) for v in a.get('fr','0:44:1').split(':')]
heat=np.load(HERE+'fluid/heat.npy')   # per frame: heat, centre height, radius
reset();red=paint();ins=paint('inside',((.28,.0038,.0165,1),(.48,.010,.040,1)),.7,1.6);side=paint('side',((.020,.013,.050,1),(.040,.024,.090,1)),1.25,1.5);st=steel();gd=gold();wh=whitep();pu=puddle();asp=asphalt();wire=filament('wire',2500,150);cg=gold('coins',.16)
ground(step=F('step',.014),mat=asp,wat=pu);GZ=.030
C0=Vector((.58,-.34,.735+GZ-.006));DT=1/120.   # seconds between frames, as filmed
bm={0:st,1:red,2:gd,3:gd,4:wh};e,ps=bomb(bm,C0);bpy.context.view_layer.update();rg=np.random.default_rng(9);mov=[]
def cen(o):
    me=o.data;c=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',c);return o.matrix_world@Vector(c.reshape(-1,3).mean(0).tolist())
front=None;cf=next(cen(o) for o in ps if o.name.startswith('p_front'))
for o in ps:
    mw=o.matrix_world.copy();c=cf.copy() if o.name.startswith('badge') else cen(o);d=(c-C0);d=d.normalized() if d.length>.05 else Vector((0,0,1));sp=7.5+4.5*rg.random();v=d*sp+Vector(rg.normal(size=3)*.9);v.z+=1.6
    if o.name.startswith(('p_front','badge')): front=front or (Vector((-2.0,-8.6,3.4)),Vector((.75,.35,-.62)).normalized(),5.2);v,ax,w=front
    elif o.name.startswith(('neck','plug')): v,ax,w=Vector((.9,-.6,13.)),Vector((.6,.7,.1)).normalized(),7.
    else: ax=Vector(rg.normal(size=3)).normalized();w=6+9*rg.random()
    o.parent=None;o.matrix_world=mw;mov.append((o,mw,c,v,ax,w,9.8*2))
R=[]
for i,(k,x,y,ry) in enumerate((('B',-2.14,0,.05),('O',-1.31,.05,-.03),('M',1.24,.17,-.055))):
    before=set(bpy.data.objects);sign_letter(k,(side,ins,wire),(x,y,GZ-.004+(.011 if k=='O' else 0)),ry,seed=i+3,group=None,lamp=F('lamp',.30),dead={'B':(20,),'O':(),'M':(9,)}[k]);new=[o for o in bpy.data.objects if o not in before];c=Vector((x+(.38,.51,.55)[i],y,.5))
    d=Vector((c.x-C0.x,.55,.0)).normalized();v=d*(1.9,2.7,3.1)[i]+Vector((0,0,1.5));ax=Vector((-.75,-.25*(1 if k!='M' else -1),(.5 if k!='M' else -.5))).normalized();bpy.context.view_layer.update()
    for o in new: mov.append((o,o.matrix_world.copy(),c,v,ax,(1.3,1.9,2.4)[i],9.8*1.2))
cr=.112/.985
for i in range(int(F('coins',74))):
    d=rg.normal(size=3);d[1]=-abs(d[1])*1.25;d[2]=abs(d[2])*.9;d/=np.linalg.norm(d);p=C0+Vector((d*.35*rg.random()).tolist());o=link(mesh('coin',{2:cg,3:cg}));mw=Matrix.Translation(p)@Euler(rg.normal(size=3)*3).to_matrix().to_4x4()@Matrix.Scale(cr,4);o.matrix_world=mw;mov.append((o,mw,p,Vector((d*(5.+9.*rg.random())).tolist()),Vector(rg.normal(size=3)).normalized(),9+16*rg.random(),9.8*2))
def pose(t):
    for o,mw,c,v,ax,w,g in mov:
        k=1.1;q=(1-math.exp(-k*t))/k;p=v*q-Vector((0,0,.5*g*t*t));M_=Matrix.Translation(c+p)@Matrix.Rotation(w*q,4,ax)@Matrix.Translation(-c)@mw;z=(c+p).z
        if z<.08: M_=Matrix.Translation((0,0,.08-z))@M_
        o.matrix_world=M_
L=[];b=bpy.data.lights.new('fire','POINT');b.color=(1.,.50,.17);lo=link(bpy.data.objects.new('fire',b));lo.visible_camera=False;lo.visible_glossy=False
em=M('ball');en=em.n('ShaderNodeEmission');en.inputs[0].default_value=(1.,.46,.13,1);ball=em.done(en);ball.cycles.emission_sampling='NONE';bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=20);bo=bpy.context.object;bo.data.materials.append(ball);bo.visible_camera=False;bo.visible_diffuse=False;bo.visible_shadow=False
world(TEX+ENV,F('env_k',.66),rot=-2.545,seen=.56);area((-2.4,4.2,4.8),(0,0,.5),4.2,1.4,(.62,.50,1.),3.6,'top');area((-5.6,-1.6,1.4),(-.6,0,.6),.5,3.0,(1.,.13,.18),7.,'neonL');area((5.8,-.8,1.8),(.8,0,.6),.5,3.2,(.36,.20,1.),9.,'neonR');area((-3.4,-4.6,3.6),(.4,-.4,.7),2.6,1.5,(.86,.80,1.),1.5,'key')
CAM=Vector((F('cx',.34),F('cy',-3.75),F('cz',.50)));TO=(F('tx',.42),0,F('tz',.80));FV=F('fov',28.4);cam=camera(CAM,TO,FV,W,H,focus=3.0,ap=.040,ratio=1.3)
s=bpy.context.scene;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.55;s.render.motion_blur_position='START'
import json;json.dump({'at':list(CAM),'to':list(TO),'fov':FV,'focus':3.0,'ap':.040},open(HERE+'out/boom.json','w'))
print('built',round(time.time()-T0,1),'s',flush=True)
def view(t):
    from bpy_extras.object_utils import world_to_camera_view as wv
    pose(t);bpy.context.view_layer.update();P=[]
    for o in ps:
        if o.name.startswith('badge'):
            co=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',co);P+=[wv(s,cam,o.matrix_world@Vector(v)) for v in co.reshape(-1,3)[::7].tolist()]
    P=[p for p in P if p.z>.2];return [min(p.x for p in P),min(p.y for p in P),max(p.x for p in P),max(p.y for p in P)] if P else None
for f in range(*FR):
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
    b.energy=F('fk',95.)*h;b.shadow_soft_size=max(.12,ra*.55);lo.location=(C0.x,C0.y,cz);bo.location=lo.location;bo.scale=(max(.05,ra*.8),)*3;en.inputs[1].default_value=F('bk',9.)*min(1.,h/8.)
    s.frame_set(f+1);bd=None
    if a.get('badge'):   # only the part of the picture where the printed piece flies
        q=[x for x in (view((f+.0)*DT),view((f+1.)*DT)) if x]
        if not q: print('gone',f);continue
        m=.03;bd=[max(0,min(x[0] for x in q)-m),max(0,min(x[1] for x in q)-m),min(1,max(x[2] for x in q)+m),min(1,max(x[3] for x in q)+m)];print('box',f,[round(v,3) for v in bd],flush=True)
        if bd[2]-bd[0]<.02 or bd[3]-bd[1]<.02: print('gone',f);continue
        json.dump(bd,open((OUT%f).replace('.exr','.json'),'w'));s.frame_set(f+1)
    render(OUT%f,SPP,DEV,thr=F('thr',.04),bounces=6,mist=12.,border=bd);print('frame',f,round(time.time()-T0,1),'s',flush=True)
