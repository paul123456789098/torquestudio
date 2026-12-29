# reference for the first screen: same camera, same sheets, same light as the page
import os
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_vera/book.py')).read().split("if __name__=='__main__':")[0],'book','exec'))
import time; t0=time.time(); sc=reset(1512,827,int(os.environ.get('SPP','256')))
CL=[srgb(h) for h in ('#2b4480','#76899c','#2c6c56','#93293f','#2c3039')]
mats={'p':mat_page()}; [mats.__setitem__('c%d'%i,mat_cloth(CL[i],'cloth%d'%i)) for i in range(5)]
MC=mat_cloth(CLOTH[0],'cloth',uvname='uv'); MB=mat_plain('band',srgb('#e9e2cf'),.7); MR=mat_plain('ribbon',srgb('#2ab4e8'),.45); MS=mat_plain('steel',(.62,.64,.67),.22,1.)
s=N('pages'); uv=s.n('UVMap',uv_map='uv').outputs[0]; mp=s.n('Mapping'); mp.inputs['Scale'].default_value=(.22,34,1); s.l(uv,mp.inputs[0]); nn=s.noise(mp.outputs[0],1.,6,.7); s.l(s.ramp(nn,[(.3,(.60,.52,.39)),(.62,(.86,.80,.68))]),s.b.inputs['Base Color']); s.b.inputs['Roughness'].default_value=.9; MP=s.m
BK=.8; TH=3.2*BK
obs,H=stack('heart',mats,z0=TH+.86)
case,block,bands=book(T=3.2); L_=[case,block]+bands
for o in L_: o.rotation_euler=(0,0,-math.pi/2); o.location=(0,6.3,0)
rb=ribbon([(-4.6,-3.,1.85),(-4.6,-5.7,1.84),(-4.6,-6.5,1.74),(-4.6,-6.98,1.05),(-4.62,-7.2,.30),(-4.68,-7.55,.05),(-4.9,-8.5,.035),(-5.3,-9.7,.05),(-5.5,-10.5,.03)],w=.72,twist=.10)
bpy.ops.mesh.primitive_cylinder_add(radius=.20,depth=4.6,location=(0,0,3.2+2.3),vertices=48); rod=bpy.context.object; rod.data.materials.append(MS); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(radius=.68,depth=.2,location=(0,0,3.3),vertices=64); ft=bpy.context.object; ft.data.materials.append(MS)
e=link(bpy.data.objects.new('turn',None))
for o in L_+[rb,rod,ft]: o.parent=e
e.scale=(BK,)*3; e.rotation_euler=(0,0,math.radians(-13))
wall=srgb('#78aedb'); fl=mat_plain('fl',wall,.55,0,.35)
prof=[(-70.+i*4.7,0.) for i in range(20)]+[(24+16*math.sin(a),16-16*math.cos(a)) for a in np.linspace(0,math.pi/2,24)]+[(40.,16.+i*8.) for i in range(1,14)]
vv=[];
for x in (-150,150): vv+=[(x,y,z) for y,z in prof]
m=len(prof); me=bpy.data.meshes.new('floor'); me.from_pydata(vv,[],[(i,m+i,m+i+1,i+1) for i in range(m-1)][::1]); me.materials.append(fl); f=link(bpy.data.objects.new('floor',me)); [setattr(p,'use_smooth',True) for p in me.polygons]
bpy.ops.mesh.primitive_torus_add(major_radius=9.7,minor_radius=.24,major_segments=220,minor_segments=24,location=(0,14.,10.7),rotation=(math.pi/2,0,0)); r=bpy.context.object; r.data.materials.append(mat_emit('ring',srgb('#7fdcff'),36)); bpy.ops.object.shade_smooth()
area((-34,-34,34),(0,0,9),(24,24),33500,(1.,.93,.84)); area((40,-26,14),(0,0,9),(20,30),6000,(.86,.93,1.)); area((0,0,60),(0,0,0),(70,60),16000,(.95,.98,1.))
el=math.radians(7.5); D=57; c=camera((0,-math.cos(el)*D,9.0+math.sin(el)*D),(0,0,9.0),fov=25); c.data.sensor_fit='VERTICAL'; c.data.shift_x=.02*1512/827/2
render(OUT+'/ref_hero.png'); print('time',time.time()-t0)
