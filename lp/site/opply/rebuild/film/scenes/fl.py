# Opply film: materials and set pieces. Units 1 = 10 cm. Z up
import sys, os, math, random
D=os.environ.get('OPDIR') or os.path.expanduser('~/claude-blend/assets/re_opply')
for p in (D,D+'/film'):
    if p not in sys.path: sys.path.insert(0,p)
from jar import *; from mats import *; import mats
texdir(os.environ.get('OPTEX') or D+'/tex')
V3=Vector
TEAL=(.03,.80,.86); VIO=(.34,.07,1.0); WHITE=(1,.955,.97)
def ramp(t,v,pts):
    n=t.n('ShaderNodeValToRGB'); e=n.color_ramp.elements
    while len(e)<len(pts): e.new(.5)
    for q,(p,c) in zip(e,pts): q.position=p; q.color=c if len(c)==4 else (*c,1)
    t.l(v,n.inputs[0]); return n.outputs[0]
def noise_(t,scale,detail=4,rough=.55,coord='Object',dim=None,vec=None):
    n=t.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough
    if vec is None: tc=t.n('ShaderNodeTexCoord'); vec=tc.outputs[coord]
    t.l(vec,n.inputs['Vector']); return n
def mixc(t,f,a,b):
    m=t.n('ShaderNodeMix'); m.data_type='RGBA'
    (t.l(f,m.inputs['Factor']) if hasattr(f,'links') else setattr(m.inputs['Factor'],'default_value',f))
    for v,k in ((a,'A'),(b,'B')):
        s=[i for i in m.inputs if i.name==k and i.type=='RGBA'][0]
        (t.l(v,s) if hasattr(v,'links') else setattr(s,'default_value',v if len(v)==4 else (*v,1)))
    return [o for o in m.outputs if o.type=='RGBA'][0]
def math_(t,op,a,b=None,c=None):
    m=t.n('ShaderNodeMath'); m.operation=op
    for i,v in enumerate((a,b,c)):
        if v is None: continue
        (t.l(v,m.inputs[i]) if hasattr(v,'links') else setattr(m.inputs[i],'default_value',v))
    return m.outputs[0]
# ---------- materials
def f_glass():
    m,t=mat('fglass',(1,1,1,1),.0); t.set(Transmission_Weight=1,IOR=1.517)
    k=timg(t,'marks.png',False,1.15,'Object',True); t.l(rng_(t,k.outputs[0],.0,.085),t.b.inputs['Roughness'])
    a=noise_(t,2.6,1.5); b=noise_(t,11,1); h=math_(t,'ADD',a.outputs[0],math_(t,'MULTIPLY',b.outputs[0],.18)); bp=bump(t,h,.30,.012); t.l(bp.outputs[0],t.b.inputs['Normal'])
    v=t.n('ShaderNodeVolumeAbsorption'); v.inputs['Color'].default_value=(.62,.90,.86,1); v.inputs['Density'].default_value=.9; t.l(v.outputs[0],t.out.inputs['Volume']); return m
def f_choc(gl=.20,sss=.12,dark=1.0):
    m,t=mat('fchoc',(.052,.0185,.0072,1),gl); t.set(Coat_Weight=.45,Coat_Roughness=.05,IOR=1.46,Subsurface_Weight=sss,Subsurface_Scale=.05); t.b.inputs['Subsurface Radius'].default_value=(1,.35,.12)
    n=noise_(t,1.7,5,.6); t.l(mixc(t,n.outputs[0],tuple(x*dark for x in (.044,.0150,.0060)),tuple(x*dark for x in (.075,.0275,.0115))),t.b.inputs['Base Color'])
    b=noise_(t,38,3,.6); c=noise_(t,6,3,.5); h=math_(t,'ADD',math_(t,'MULTIPLY',b.outputs[0],.10),c.outputs[0]); bp=bump(t,h,.22,.012); t.l(bp.outputs[0],t.b.inputs['Normal']); r=noise_(t,9,5,.65); t.l(rng_(t,r.outputs[0],gl*.6,gl*1.7,.3,.7),t.b.inputs['Roughness']); return m
def f_label(p='print_jar.png'):
    m,t=mat('flabel',(1,1,1,1),.42); i=timg(t,p,True,ext='EXTEND'); hs=t.n('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.93; hs.inputs['Value'].default_value=.80; t.l(i.outputs[0],hs.inputs['Color']); t.l(hs.outputs[0],t.b.inputs['Base Color'])
    n=timg(t,'paper_n.png',False,(9,2.05,1)); nm=nmap(t,n,.50); w=noise_(t,3.1,2,.5); w2=noise_(t,24,3,.6); h=math_(t,'ADD',w.outputs[0],math_(t,'MULTIPLY',w2.outputs[0],.05)); bp=bump(t,h,.35,.010); t.l(nm.outputs[0],bp.inputs['Normal']); t.l(bp.outputs[0],t.b.inputs['Normal'])
    k=timg(t,'marks.png',False,1.0,'Object',True); t.l(rng_(t,k.outputs[0],.30,.62),t.b.inputs['Roughness']); t.set(Coat_Weight=.18,Coat_Roughness=.22); return m
def f_lid(c='#4A17D8'):
    m,t=mat('flid',col(c),.30,.0); t.set(Coat_Weight=.9,Coat_Roughness=.05,Specular_IOR_Level=.55)
    k=timg(t,'marks.png',False,1.3,'Object',True); t.l(rng_(t,k.outputs[0],.02,.26),t.b.inputs['Coat Roughness']); t.l(rng_(t,k.outputs[0],.24,.42),t.b.inputs['Roughness'])
    fl=noise_(t,420,1,.5); base=mixc(t,rng_(t,fl.outputs[0],0,1,.50,.66),tuple(x*.80 for x in col(c)[:3]),tuple(min(1,x*1.35+.012) for x in col(c)[:3])); t.l(base,t.b.inputs['Base Color'])
    n=noise_(t,70,2,.5); bp=bump(t,n.outputs[0],.035,.004); t.l(bp.outputs[0],t.b.inputs['Normal']); return m
def f_steel(c=(.030,.026,.046),lo=.28,hi=.52,name='fsteel',metal=0):
    m,t=mat(name,(*c,1),.4,metal); k=timg(t,'marks.png',False,.35,'Object',True); g=noise_(t,1.2,6,.65); f=math_(t,'ADD',math_(t,'MULTIPLY',k.outputs[0],.6),math_(t,'MULTIPLY',g.outputs[0],.5)); t.l(rng_(t,f,lo,hi,.15,.85),t.b.inputs['Roughness']); n=noise_(t,150,2,.6); bp=bump(t,n.outputs[0],.12,.003); t.l(bp.outputs[0],t.b.inputs['Normal']); return m
def f_alu(name='falu',r=(.18,.36)):
    m,t=mat(name,(.66,.66,.70,1),.3,1.0); k=timg(t,'marks.png',False,.5,'Object',True); t.l(rng_(t,k.outputs[0],*r),t.b.inputs['Roughness']); tc=t.n('ShaderNodeTexCoord'); mp=t.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.6,60,60); t.l(tc.outputs['Object'],mp.inputs[0]); n=noise_(t,9,3,.6,vec=mp.outputs[0]); bp=bump(t,n.outputs[0],.10,.002); t.l(bp.outputs[0],t.b.inputs['Normal']); return m
def f_emit(name,c,s):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c[:3],1); e.inputs[1].default_value=s; o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); return m
def f_paper():
    m,t=mat('fpaper',(.80,.80,.815,1),.42); n=timg(t,'paper_n.png',False,(9,2.05,1)); nm=nmap(t,n,.50); w=noise_(t,3.1,2,.5); w2=noise_(t,24,3,.6); h=math_(t,'ADD',w.outputs[0],math_(t,'MULTIPLY',w2.outputs[0],.05)); bp=bump(t,h,.35,.010); t.l(nm.outputs[0],bp.inputs['Normal']); t.l(bp.outputs[0],t.b.inputs['Normal'])
    k=timg(t,'marks.png',False,1.0,'Object',True); t.l(rng_(t,k.outputs[0],.30,.62),t.b.inputs['Roughness']); t.set(Coat_Weight=.18,Coat_Roughness=.22); return m
def ring_label(seg=256,z0=LBL_Z0,z1=LBL_Z1,r=LBL_R+.0010):
    v=[];f=[];uv=[]; pr=[(r-.0016,z0),(r,z0+.0004)]+[(r,z0+(z1-z0)*k/10) for k in range(1,10)]+[(r,z1-.0004),(r-.0016,z1)]; n=len(pr)
    for rr,z in pr:
        for j in range(seg): a=2*math.pi*j/seg; v.append((math.sin(a)*rr,-math.cos(a)*rr,z))
    for i in range(n-1):
        for j in range(seg): k=(j+1)%seg; f.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j)); q=lambda jj,ii:(jj/seg,(pr[ii][1]-z0)/(z1-z0)); uv+=[q(j,i),q(j+1,i),q(j+1,i+1),q(j,i+1)]
    return mesh_obj('ringlabel',v,f,uv)
# ---------- the jar, split in the parts that later come apart
def f_jar(seg=256,print_='print_jar.png',M=None):
    M=M or dict(glass=f_glass(),choc=f_choc(),label=f_label(print_) if print_ else f_paper(),lid=f_lid()); g=glass(seg); g.data.materials.append(M['glass']); lg=lugs(); lg.data.materials.append(M['glass']); a,b=spread(.80,False,seg//2); a.data.materials.append(M['choc']); b.data.materials.append(M['choc'])
    lb=label(seg,24) if print_ else ring_label(seg); lb.data.materials.append(M['label']); l1,l2=lid(seg); l1.data.materials.append(M['lid']); l2.data.materials.append(M['lid']); l1.location.z=l2.location.z=.815
    return dict(glass=[g,lg],choc=[a,b],label=[lb],lid=[l1,l2]),M
def empty(loc=(0,0,0),rz=0,parent=None,name='e'):
    e=link(bpy.data.objects.new(name,None)); e.location=loc; e.rotation_euler.z=rz
    if parent: e.parent=parent
    return e
def dup(objs,parent=None):
    out=[]
    for o in objs: c=link(bpy.data.objects.new(o.name+'_i',o.data)); c.matrix_local=o.matrix_basis.copy(); c.parent=parent; out.append(c)
    return out
def coll_of(objs,name):
    c=bpy.data.collections.new(name)
    for o in objs:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    return c
def inst_coll(c,loc,rz=0,sc=1,parent=None):
    e=link(bpy.data.objects.new('ci',None)); e.instance_type='COLLECTION'; e.instance_collection=c; e.location=loc; e.rotation_euler.z=rz; e.scale=(sc,)*3
    if parent: e.parent=parent
    return e
def dust(n,area,seed=1,size=(.0012,.0045),mat_=None,fib=.12):
    """specks and short fibres lying on things: area(rnd)->(x,y,z)"""
    R=random.Random(seed); v=[];f=[]
    for i in range(n):
        x,y,z=area(R); s=R.uniform(*size)*(3 if R.random()<.03 else 1); b=len(v)
        if R.random()<fib:
            a=R.uniform(0,6.28); L=R.uniform(.015,.05); w=.0009; px,py=x,y; m=5
            for k in range(m+1): a+=R.uniform(-.5,.5); v+=[(px-math.sin(a)*w,py+math.cos(a)*w,z+.002),(px+math.sin(a)*w,py-math.cos(a)*w,z+.003)]; px+=math.cos(a)*L/m; py+=math.sin(a)*L/m
            for k in range(m): q=b+k*2; f.append((q,q+1,q+3,q+2))
        else:
            P=[Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.6))).normalized()*s*R.uniform(.6,1) for _ in range(6)]
            v+=[(x+p.x,y+p.y,z+s*.4+p.z) for p in P]; f+=[(b,b+1,b+2),(b,b+2,b+3),(b+1,b+4,b+2),(b+3,b+5,b),(b+4,b+5,b+3),(b+1,b+5,b+4)]
    o=mesh_obj('dust',v,f,None,False); mm=mat_ or mat('dustm',(.55,.53,.52,1),.9)[0]; o.data.materials.append(mm); return o
def film(spp=64,rx=1920,ry=1050,gpu=False,bounces=12,exr=False):
    s=cycles(spp,rx,ry,gpu,bounces,'AgX','AgX - Medium High Contrast'); s.cycles.caustics_refractive=False; s.cycles.caustics_reflective=False; s.cycles.sample_clamp_indirect=6; s.cycles.blur_glossy=.4; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.02
    s.cycles.volume_bounces=0
    try: s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'; s.cycles.denoising_prefilter='ACCURATE'; s.cycles.denoising_use_gpu=gpu
    except Exception as e: print(e)
    return s
def lens(cam,mm,fstop,focus,blades=0,ratio=1.0,shift=(0,0)):
    c=cam.data; c.lens=mm; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_fstop=fstop*.1  # 1 unit is 10 cm, Blender takes it for a metre
    c.dof.focus_distance=focus; c.dof.aperture_blades=blades; c.dof.aperture_ratio=ratio; c.shift_x,c.shift_y=shift

def only(light,objs,name='ll'):
    """a flagged light: it reaches just these things"""
    c=bpy.data.collections.new(name)
    for o in objs: c.objects.link(o)
    light.light_linking.receiver_collection=c; return light
def exr(s):
    s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_mode='RGB'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='DWAA'
