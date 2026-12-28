import os
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_vera/lib.py')).read(),'lib','exec'))
import time,os; t0=time.time()
sc=reset(1100,900,64,exp=0.)
mats={'p':mat_page()}; [mats.__setitem__('c%d'%i,mat_cloth(CLOTH[i],'cloth%d'%i)) for i in range(5)]
obs,H=stack('heart',mats,z0=4.4); print('built',time.time()-t0,[len(o.data.polygons) for o in obs])
# base book, lying flat, spine to the left
W,D,TH=17.5,13.0,3.2
def rr(w,d,cx=0,cy=0,r=.12,n=5):
    P=[]
    for k,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        for i in range(n+1): a=math.radians([0,90,180,270][k]+90*i/n); P.append((cx+sx*(w/2-r)+math.cos(a)*r,cy+sy*(d/2-r)+math.sin(a)*r))
    return P
nav=mats['c0']; prism('bot',rr(W,D),0,.28,.05,nav); prism('top',rr(W,D),TH-.28,TH,.05,nav); 
pg=N('block'); tc=pg.n('TexCoord').outputs['Object']; mp=pg.n('Mapping'); mp.inputs['Scale'].default_value=(.35,.35,30); pg.l(tc,mp.inputs[0]); nn=pg.noise(mp.outputs[0],1.6,6,.7); pg.l(pg.ramp(nn,[(.3,(.42,.36,.27)),(.6,(.82,.75,.62))]),pg.b.inputs['Base Color']); pg.b.inputs['Roughness'].default_value=.9; pg.l(pg.bump(nn,.6,.02),pg.b.inputs['Normal'])
prism('blk',rr(W-.6,D-.6,cx=.0,r=.02),.27,TH-.27,.01,pg.m)
st=mat_plain('steel',(.62,.64,.67),.22,1.); bpy.ops.mesh.primitive_cylinder_add(radius=.21,depth=4.,location=(.6,.4,TH+1.6),vertices=64); bpy.context.object.data.materials.append(st); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cylinder_add(radius=.62,depth=.22,location=(.6,.4,TH+.11),vertices=96); bpy.context.object.data.materials.append(st); bpy.ops.object.shade_smooth_by_angle(angle=.6)
V=os.environ.get('VAR','a')
def scene(v):
    for o in [o for o in bpy.data.objects if o.name.startswith(('floor','ring','a'))]: bpy.data.objects.remove(o)
    wall=srgb({'a':'#c9d6e4','b':'#0f1830','c':'#e9e2d4','d':'#8fb0cc'}[v]); fl=mat_plain('fl',wall,.55,0,.35)
    # seamless sweep
    n=40; P=[(0,-60),(0,18)]+[(18*0+18+14*math.sin(a) if False else 0,0) for a in []]
    prof=[(-70.+i*4.6,0.) for i in range(21)]+[(22+16*math.sin(a),16-16*math.cos(a)) for a in np.linspace(0,math.pi/2,24)]+[(38.,16.+i*8.) for i in range(1,14)]
    vv=[];ff=[]
    for x in (-150,150): vv+=[(x,y,z) for y,z in prof]
    m=len(prof); ff=[(i,m+i,m+i+1,i+1) for i in range(m-1)]; me=bpy.data.meshes.new('floor'); me.from_pydata(vv,[],ff); me.materials.append(fl); f=link(bpy.data.objects.new('floor',me)); [setattr(p,'use_smooth',True) for p in me.polygons]
    dark=v=='b'
    bpy.ops.mesh.primitive_torus_add(major_radius=10.2,minor_radius=.26,major_segments=200,minor_segments=24,location=(0,14.,13.4),rotation=(math.pi/2,0,0)); r=bpy.context.object; r.name='ring'; r.data.materials.append(mat_emit('ring',srgb('#7fdcff'),34 if not dark else 26)); bpy.ops.object.shade_smooth()
    k=.55 if dark else 1.
    area((-34,-34,36),(0,0,11),(24,24),30000*k,(1.,.95,.88)); area((40,-26,16),(0,0,11),(20,30),6000*k,(.86,.93,1.)); area((0,0,60),(0,0,0),(70,60),16000*k,(.95,.98,1.))
camera((0,-56,17.5),(0,0,10.4),fov=25)
for v in os.environ.get('VARS','a,b,c,d').split(','): scene(v); render(f'{OUT}/look1_{v}.png'); print(v,time.time()-t0)
