# ninety days of sun: a table, a wall, a window with numbers cut out of its blind
from fl import *; from props import *
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); ss=lambda t:(lambda q:q*q*(3-2*q))(cl(t)); L=lambda a,b,t:a+(b-a)*t
def TX(n):
    for d in (D+'/tex',os.environ.get('OPTEX',''),os.path.expanduser('~/claude-blend/assets/openfull2/tex'),'/mnt/user-data/uploads/claude-blend/assets/openfull2/tex'):
        if d and os.path.exists(d+'/'+n): return d+'/'+n
    raise FileNotFoundError(n)
def img(t,n,srgb,scale,coord='Object',rot=0,box=False):
    tc=t.n('ShaderNodeTexCoord'); mp=t.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale; mp.inputs['Rotation'].default_value=(0,0,rot); t.l(tc.outputs[coord],mp.inputs[0]); i=t.n('ShaderNodeTexImage'); i.image=bpy.data.images.load(TX(n),check_existing=True); i.image.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; i.extension='REPEAT'; t.l(mp.outputs[0],i.inputs[0]); return i
def spoon(q=1.0):
    ns,nt=int(150*q)+30,int(26*q)+10; Lb=.50; LT=1.62; v=[]; f=[]
    for i in range(ns+1):
        s=(i/ns)**1.15*LT; u=min(1,s/Lb); wb=.158*max(0,math.sin(math.pi*min(1,u)**.86))**.62 if s<Lb else 0; k=cl((s-Lb*.82)/(LT-Lb*.82)); wh=.021+.036*ss(k*1.15-.12)+.012*k; wh*=1 if k<.93 else math.sqrt(max(0,1-((k-.93)/.07)**2))*.98+.02; w=max(wb,wh if s>Lb*.62 else .0); dp=.076*(wb/.158)**1.6 if s<Lb else 0; h=.090+.105*math.sin(math.pi*cl((s-Lb*.55)/(LT-Lb*.55))**.72)*(1-.25*k)-.074*ss((s-Lb)/(LT-Lb)); fl=.010*(1-(2*0)**2)
        for j in range(nt+1): t=j/nt*2-1; v.append((s,t*w,h-dp*(1-t*t)**.9+(.007*t*t*(1 if s>Lb else 0))))
    for i in range(ns):
        for j in range(nt): a=i*(nt+1)+j; f.append((a,a+1,a+nt+2,a+nt+1))
    o=mesh_obj('spoon',v,f); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.013; m.offset=0; m=o.modifiers.new('b','SUBSURF'); m.levels=m.render_levels=1; return o
def dollop(choc,q=1.0):
    nr,na=int(60*q)+16,int(150*q)+30; v=[(.235,0,.215)]; f=[]
    for i in range(1,nr+1):
        r=i/nr
        for j in range(na):
            a=j/na*2*math.pi; X=.235+.196*r*math.cos(a)*(1+.05*math.cos(a)); Y=.128*r*math.sin(a); h=.118*(1-r**2.1)**.75; ph=a+r*7.4; h+=.017*(1-r)**.35*r**.5*(math.sin(ph)+.35*math.sin(2*ph+.8)); h+=noise.noise(V3((X*16,Y*16,2)))*.006*(1-r*r); v.append((X+.03*(1-r)**2*math.cos(1.1),Y+.03*(1-r)**2,.082+h-.020*r**6))
    for j in range(na): f.append((0,1+j,1+(j+1)%na))
    for i in range(nr-1):
        for j in range(na): a=1+i*na+j; b=1+i*na+(j+1)%na; f.append((a,a+na,b+na,b))
    o=mesh_obj('dollop',v,f); o.data.materials.append(choc); return o
GOBO='gobo.png'; PHI=(-37,32.4); JX=1.42; DROP=9.06   # the figures cross the wall at one height, nothing of them leaves the picture
#   # the upright film has its own blind, a shorter day and the jar nearer the middle
YW=2.6; YS=-11.4; ND=40; NF=53
class Sun:
    def __init__(s,t):
        reset(); s.sc=film(t.get('spp',64),t.get('rx',1920),t.get('ry',1050),t.get('gpu',True)); q=t.get('q',1.0); s.w=world((.20,.17,.52),.42); s.sc.cycles.transparent_max_bounces=16
        # table
        m,tt=mat('walnut',(1,1,1,1),.4); a=img(tt,'walnut_veneer_diff_2k.jpg',True,(.085,.085,1),rot=math.pi/2); hs=tt.n('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value=.92; hs.inputs['Saturation'].default_value=.95; tt.l(a.outputs[0],hs.inputs['Color']); tt.l(hs.outputs[0],tt.b.inputs['Base Color']); r=img(tt,'walnut_veneer_rough_2k.jpg',False,(.085,.085,1),rot=math.pi/2); tt.l(rng_(tt,r.outputs[0],.26,.60),tt.b.inputs['Roughness']); n=img(tt,'walnut_veneer_nor_gl_2k.jpg',False,(.085,.085,1),rot=math.pi/2); nm=nmap(tt,n,.7); tt.l(nm.outputs[0],tt.b.inputs['Normal']); tb=rbox('table',(40,14,.5),.05,m); tb.location=(0,-4.6,-.25)
        # wall
        m,tt=mat('plaster',(1,1,1,1),.8); a=img(tt,'beige_wall_002_diff_2k.jpg',True,(.11,.11,.11)); g=tt.n('ShaderNodeRGBToBW'); tt.l(a.outputs[0],g.inputs[0]); k=rng_(tt,g.outputs[0],.80,1.12,.55,.85); mx=tt.n('ShaderNodeVectorMath'); mx.operation='SCALE'; mx.inputs[0].default_value=(.585,.475,.86); tt.l(k,mx.inputs['Scale']); tt.l(mx.outputs[0],tt.b.inputs['Base Color']); n=img(tt,'beige_wall_002_nor_gl_2k.jpg',False,(.11,.11,.11)); nm=nmap(tt,n,.9); w1=noise_(tt,.55,3,.5); bp=bump(tt,w1.outputs[0],.25,.05); tt.l(nm.outputs[0],bp.inputs['Normal']); tt.l(bp.outputs[0],tt.b.inputs['Normal'])
        bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,0)); w=bpy.context.object; w.data.materials.append(m); w.rotation_euler=(math.pi/2,0,0); w.location=(0,YW,10)
        s.jar,M=f_jar(int(256*q),print_=None); [setattr(m_.node_tree.nodes['Principled BSDF'].inputs['Base Color'],'default_value',(.63,.63,.645,1)) for m_ in bpy.data.materials if m_.name.startswith('fpaper')]; s.root=empty(name='jar'); [setattr(o,'parent',s.root) for o in sum(s.jar.values(),[])]; s.root.location=(JX,0,0)
        # a few things left on the table, they draw the hours too
        R=random.Random(8); N_=[nut_(i,i==2,2) for i in (1,2,3)]; B_=[bean_(i,2) for i in (3,4)]
        for i,(x,y) in enumerate(((.52,-.30),(.70,-.62),(.28,-.55),(2.38,-.28),(2.62,-.62),(-1.55,-.60),(-1.30,-.42))):
            o=link(bpy.data.objects.new('n',N_[i%3].data)); o.location=(x,y,.070); o.rotation_euler=(R.uniform(1.2,1.9),R.uniform(-.4,.4),R.uniform(0,6))
        for i,(x,y) in enumerate(((.06,-.82),(2.20,-.82),(-1.72,-.30))): o=link(bpy.data.objects.new('b',B_[i%2].data)); o.location=(x,y,.046); o.rotation_euler=(math.pi/2+R.uniform(-.1,.1),R.uniform(-.2,.2),R.uniform(0,6))
        for i,(x,y) in enumerate(((-1.30,-3.02),(-1.02,-3.22),(1.02,-3.34))): o=link(bpy.data.objects.new('nf',N_[(i+1)%3].data)); o.location=(x,y,.070); o.rotation_euler=(R.uniform(1.2,1.9),R.uniform(-.4,.4),R.uniform(0,6))   # close to the lens, far out of focus
        for o in N_+B_: o.hide_render=True
        st_,t_=mat('steel',(.80,.80,.82,1),.13,metal=1.0) if 'metal' in mat.__code__.co_varnames else mat('steel',(.80,.80,.82,1),.13); t_.b.inputs['Metallic'].default_value=1.0; n1=noise_(t_,9,4,.6); t_.l(rng_(t_,n1.outputs[0],.10,.24),t_.b.inputs['Roughness']); sp=spoon(q); sp.data.materials.append(st_); do=dollop(f_choc(.16,.03,.62),q); e_=empty(name='sp'); 
        for o in (sp,do): o.parent=e_
        e_.location=(.62,-.86,.0); e_.rotation_euler=(0,0,math.radians(172))
        # the window itself, only seen in what shines
        m=bpy.data.materials.new('win'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.80,.84,1,1); e.inputs[1].default_value=5.0; o_=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o_.inputs[0]); s.win=e.inputs[1]
        for x_ in (-5.2,-2.1,1.0,4.1):
            for z_ in (1.6,4.6): p=mesh_obj('win',[(x_,YS+.6,z_),(x_+2.8,YS+.6,z_),(x_+2.8,YS+.6,z_+2.7),(x_,YS+.6,z_+2.7)],[(0,1,2,3)],None,False); p.data.materials.append(m); p.visible_camera=False; p.visible_diffuse=False; p.visible_shadow=False; p.visible_transmission=False
        dust(int(260*q),lambda R_:(R_.uniform(-4,4),R_.uniform(-3.4,2.4),.001),3)
        # blind with the numbers
        m=bpy.data.materials.new('gobo'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); i=n.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(TX(GOBO)); i.image.colorspace_settings.name='Non-Color'; i.extension='CLIP'; tr=n.nodes.new('ShaderNodeBsdfTransparent'); df=n.nodes.new('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(.02,.02,.03,1); mx=n.nodes.new('ShaderNodeMixShader'); n.links.new(i.outputs[0],mx.inputs[0]); n.links.new(df.outputs[0],mx.inputs[1]); n.links.new(tr.outputs[0],mx.inputs[2]); o_=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(mx.outputs[0],o_.inputs[0])
        g=mesh_obj('gobo',[(-22,YS,4.6),(22,YS,4.6),(22,YS,13.6),(-22,YS,13.6)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],False); g.data.materials.append(m); g.visible_camera=False; g.visible_glossy=False; g.visible_diffuse=False
        bk=mat('bk',(.01,.01,.015,1),.9)[0]
        for a_,b_ in (((-90,13.6),(90,60)),((-90,-10),(90,4.6)),((-90,4.6),(-22,13.6)),((22,4.6),(90,13.6))): p=mesh_obj('mask',[(a_[0],YS,a_[1]),(b_[0],YS,a_[1]),(b_[0],YS,b_[1]),(a_[0],YS,b_[1])],[(0,1,2,3)],None,False); p.data.materials.append(bk); p.visible_camera=False; p.visible_glossy=False; p.visible_diffuse=False
        d=bpy.data.lights.new('sun','SUN'); d.angle=math.radians(.62); s.sun=link(bpy.data.objects.new('sun',d)); s.sd=d
        s.sky=area('sky',(-7.5,-5.5,6.5),(.4,1.2,.9),(5,4),260,(.46,.44,1)); s.bou=area('bou',(6,-6,3),(0,1,1),(4,4),60,(1,.62,.42))
        s.cam=camera((0,-6.4,1.5),(0,0,1.2),45)
    def dusk(s,u):
        s.sd.energy*=(1-ss(u*1.25))**1.6; c=s.sd.color; s.sd.color=(c[0],c[1]*(1-.55*u),c[2]*(1-.75*u)); s.sky.data.energy=L(s.sky.data.energy,16,ss(u)); s.bou.data.energy=52*(1-ss(u)); s.win.default_value*=(1-ss(u*1.1))*.96+.04; s.w.node_tree.nodes['Background'].inputs[1].default_value=L(s.w.node_tree.nodes['Background'].inputs[1].default_value,.045,ss(u))
    def day(s,k):
        """k 0..1: the sun goes from one side to the other"""
        phi=math.radians(L(PHI[0],PHI[1],k)); el=math.atan(DROP*math.cos(phi)/(YW-YS)) if DROP else math.radians(26.4+4.6*math.cos(phi*1.6)**2); dr=V3((math.sin(phi)*math.cos(el),math.cos(phi)*math.cos(el),-math.sin(el))); s.sun.rotation_mode='QUATERNION'; s.sun.rotation_quaternion=dr.to_track_quat('-Z','Y'); n=1-abs(k*2-1)**1.7; s.sd.energy=L(6.4,8.6,n); s.bou.data.energy=52; c0=(1,.60,.30) if k>.5 else (1,.70,.50); s.sd.color=tuple(L(a,b,n) for a,b in zip(c0,(1,.90,.74))); s.sky.data.energy=L(120,190,n); s.w.node_tree.nodes['Background'].inputs[1].default_value=L(.13,.19,n); s.win.default_value=L(3.2,5.4,n)
    alpha=False
    def shot(s,out): exr(s.sc); render(out)
C0=((-.60,-7.2,1.78),(-.20,0,1.24),46,3.4)
def frame(S,f):
    k=min(1,f/(ND-1)); S.day(k); u=max(0,(f-ND+1)/(NF-ND)); S.dusk(u) if u>0 else None; k+=u*.25; l=V3(C0[0])+V3((L(-.35,.45,k),0,.10*math.sin(k*math.pi))); c=S.cam; c.location=l; c.rotation_mode='QUATERNION'; c.rotation_quaternion=(V3(C0[1])-l).to_track_quat('-Z','Y'); lens(c,C0[2],C0[3],(l-V3((1.42,-.38,.45))).length,shift=(0,.02)); return dict(f=f,lift=0)
def start(t): return Sun(t)
def matrices(S,f):
    S.sc.render.resolution_x,S.sc.render.resolution_y=1920,1050; bpy.context.view_layer.update(); return [round(x,6) for r in S.cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=1920,y=1050)@S.cam.matrix_world.inverted()@S.root.matrix_world for x in r]
if __name__=='__main__' and not os.environ.get('FJOB'):
    import time
    a=sys.argv[1:]; w=int(a[0]); T=time.time(); S=Sun(dict(spp=int(a[1]),rx=w,ry=int(round(w/1.8286/2)*2),gpu=False,q=float(a[2]))); print('>> set',time.time()-T); DD='/home/claude/work/film/out/'+a[4]+'/'; os.makedirs(DD,exist_ok=True)
    if 'one' in a: S.sc.render.threads_mode='FIXED'; S.sc.render.threads=1
    for f in eval(a[3]):
        if os.path.exists(DD+f'{f:04d}.exr'): continue
        frame(S,f); S.shot(DD+f'{f:04d}.exr'); print('>>',f,round(time.time()-T,1),flush=True)
