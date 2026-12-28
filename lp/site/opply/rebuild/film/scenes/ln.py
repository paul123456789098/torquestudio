# the filling line: first only the jar in the dark and its label close up, then the hall wakes up around it
from fl import *
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); ss=lambda t:(lambda q:q*q*(3-2*q))(cl(t)); s5=lambda t:(lambda q:q*q*q*(q*(q*6-15)+10))(cl(t)); L=lambda a,b,t:a+(b-a)*t
PIT=1.14; NLOOP=14; MAC=16; OUT0=17; OUT1=46
def lampm(c,s_=1):
    m=bpy.data.materials.new('lm'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s_; o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); return m,e.inputs[1]
class Line:
    def __init__(s,t):
        reset(); s.sc=film(t.get('spp',64),t.get('rx',1920),t.get('ry',1050),t.get('gpu',True)); q=t.get('q',1.0); s.w=world((.012,.010,.026),0); s.lit=[]; R=random.Random(4)
        st=f_alu('st1',(.20,.38)); st2=f_steel((.30,.30,.33),.22,.42,'st2',1.0); dk=mat('dkl',(.012,.010,.020,1),.5)[0]; pl=mat('plate',(.055,.060,.085,1),.34)[0]
        s.jar,M=f_jar(int(256*q),print_=None); s.root=empty(name='jar'); [setattr(o,'parent',s.root) for o in sum(s.jar.values(),[])]; s.HO=sum(s.jar.values(),[])
        for m_ in bpy.data.materials:   # this close the fibres have to be as fine as they are
            if m_.name.startswith('fpaper'):
                for n_ in m_.node_tree.nodes:
                    if n_.type=='NORMAL_MAP': n_.inputs['Strength'].default_value=.30
                    if n_.type=='MAPPING' and n_.inputs['Scale'].default_value[0]>5: n_.inputs['Scale'].default_value=(16.5,3.75,1)
        g=glass(160); g.data.materials.append(M['glass']); lg=lugs(); lg.data.materials.append(M['glass']); a_,b_=spread(.80,False,80); lb=ring_label(160); lb.data.materials.append(M['label']); l1,l2=lid(160); l1.location.z=l2.location.z=.815; [o.data.materials.append(M['choc']) for o in (a_,b_)]; [o.data.materials.append(M['lid']) for o in (l1,l2)]; cj=coll_of([g,lg,a_,b_,lb,l1,l2],'jl')
        # everything that travels hangs on one empty
        s.mv=empty(name='mv'); s.others=[]
        for k in range(-9,24):
            if k==0: continue
            e=inst_coll(cj,(k*PIT,R.uniform(-.012,.012),0),R.uniform(0,6.28),1,s.mv); s.others.append(e)
        s.root.parent=s.mv
        # table top chain: plates with rounded ends, a gap between, a hinge under it
        p0=rbox('pl',(.372,1.02,.05),.012,pl); p0.location=(0,0,0); hg=lathe('hg',[(0,-.5),(.026,-.5),(.026,.5),(0,.5)],20); hg.rotation_euler=(math.pi/2,0,0); hg.location=(.19,0,-.022); hg.data.materials.append(st); cp=coll_of([p0,hg],'plate')
        for k in range(-30,80): inst_coll(cp,(k*.38,0,-.026),0,1,s.mv)
        # rails that hold the row, frame, brackets
        def rod(y,z,r=.028,x0=-12,x1=30,m=st):
            o=lathe('rod',[(0,x0),(r,x0),(r,x1),(0,x1)],24); o.rotation_euler=(0,math.pi/2,0); o.location=(0,y,z); o.data.materials.append(m); return o
        rod(.53,.30); rod(.53,.58); rod(-.545,.045,.020)
        for k in range(-6,14):
            x=k*2.28+.57; b=rbox('br',(.10,.06,.95),.010,st2); b.location=(x,.66,.20); 
            for z in (.30,.58): c=lathe('cl',[(0,-.08),(.045,-.08),(.045,.08),(0,.08)],20); c.rotation_euler=(math.pi/2,0,0); c.location=(x,.60,z); c.data.materials.append(dk)
        for y in (-.60,.60): b=rbox('side',(42,.05,.50),.012,st2); b.location=(9,y,-.29)
        lip=rbox('lip',(42,.09,.03),.008,st); lip.location=(9,-.60,-.032)
        for k in range(-5,16):
            for z in (-.16,-.42): c=lathe('bolt',[(0,-.012),(.030,-.012),(.030,.010),(.022,.016),(0,.016)],6); c.rotation_euler=(math.pi/2,0,0); c.location=(k*1.9,-.632,z); c.data.materials.append(st)
        # second and third line further back, their jars travel too
        s.mv2=empty(name='mv2'); 
        for y,z0,n in ((12.5,-1.6,60),):
            for k in range(-14,n): inst_coll(cj,(k*PIT*.99,y,z0),R.uniform(0,6),1,s.mv2)
            for yy in (-.6,.6): b=rbox('s2',(90,.05,.5),.01,st2); b.location=(20,y+yy,z0-.29)
            b=rbox('b2',(90,1.05,.04),.01,pl); b.location=(20,y,z0-.03)
            for k in range(-8,24): l_=rbox('leg',(.12,.12,9),.01,st2); l_.location=(k*3.6,y+.4,z0-5)
        # the hall: machines, pipes, status lamps, tubes
        fl_=mat('fll',(.035,.032,.055,1),.20)[0]; f=rbox('floor',(160,90,.1),.001,fl_); f.location=(20,30,-9.3)
        for i in range(26):
            w_,h_,d_=R.uniform(3,7),R.uniform(5,12),R.uniform(3,6); x=R.uniform(-16,66); y=R.uniform(16,42); b=rbox('mc',(w_,d_,h_),.10,st2 if R.random()<.5 else dk); b.location=(x,y,-9.2+h_/2+R.choice((0,0,3)))
            m,h=lampm(R.choice((VIO,TEAL,(1,.62,.18),TEAL,VIO)),1); bpy.ops.mesh.primitive_uv_sphere_add(radius=R.uniform(.10,.20),location=(x+R.uniform(-1,1),y-d_/2-.2,-9.2+h_*R.uniform(.55,1.0)),segments=16,ring_count=10); bpy.context.object.data.materials.append(m); s.lit.append((h,.22*R.uniform(25,80),.35+R.random()*.5))
        for i in range(34):
            m,h=lampm(R.choice((VIO,TEAL,(1,.62,.18),TEAL,VIO,(.9,.85,1))),1); bpy.ops.mesh.primitive_uv_sphere_add(radius=R.uniform(.05,.13),location=(R.uniform(-8,60),R.uniform(12,40),R.uniform(-4,9)),segments=12,ring_count=8); bpy.context.object.data.materials.append(m); s.lit.append((h,.22*R.uniform(30,110),.3+R.random()*.6))
        for i in range(7): o=lathe('pipe',[(0,-60),(.35,-60),(.35,60),(0,60)],20); o.rotation_euler=(0,math.pi/2,0); o.location=(20,R.uniform(14,34),R.uniform(7,14)); o.data.materials.append(st2)
        for r in range(6):
            for i in range(9):
                m,h=lampm((.86,.80,1),1); b=rbox('tube',(5.2,.28,.12),.05,m); b.location=(-14+i*9,4+r*7.5,13.5); s.lit.append((h,16 if (r*3+i)%4 else 0.4,.10+.055*i+.03*r))
        def ar(n_,l_,t_,sz,e_,c_,at=.3): a=area(n_,l_,t_,sz,1,c_); s.lit.append((a.data,e_,at)); return a
        ar('ov',(1,-1.6,6.5),(1.5,0,.2),(16,.5),520,(.96,.94,1),.22); ar('ovb',(6,2.2,6.5),(6,.2,.3),(26,.5),420,(.80,.74,1),.30); ar('hall',(22,20,12),(22,26,-6),(60,14),900,(.50,.34,1),.36); ar('te',(24,2.4,3.2),(4,0,.4),(4,3),900,TEAL,.42); ar('vi',(-11,-2.5,2.6),(0,0,.4),(3,3),260,VIO,.34); ar('fr',(5,-13,4.5),(2,0,.4),(9,3),300,(.86,.84,1),.40)
        # the same lamps on the jar as at the end of the take before
        s.L0=[]
        for n_,l_,t_,sz,e_,c_ in (('rimT',(2.6,1.5,1.3),(0,0,.5),(.30,2.6),120,TEAL),('rimV',(-2.3,1.4,1.2),(0,0,.5),(.30,2.4),110,VIO),('key',(-3.2,-3.6,3.0),(0,0,.55),(.9,.6),85,WHITE),('fill',(2.4,-6,.6),(0,0,.5),(2,2),10,(.6,.55,1))): a=only(area(n_,l_,t_,sz,e_,c_),s.HO,n_); s.L0.append((a.data,e_))
        s.lab=only(area('lab',(-1.6,-4.6,2.6),(0,0,.4),(1.6,1.2),1,(1,.97,.98)),s.jar['label'],'lb').data
        s.cam=camera((0,-10,.4),(0,0,.4),100)
    def view(s,l,t,mm,f,focus,shift=(0,0)): c=s.cam; c.location=l; c.rotation_mode='QUATERNION'; c.rotation_quaternion=(V3(t)-V3(l)).to_track_quat('-Z','Y'); lens(c,mm,f,focus,shift=shift)
    alpha=False
    def shot(s,out): exr(s.sc); render(out)
E0=dict(l=(0,-9.4,.95),t=(0,0,.68),mm=100,f=2.0,sh=(-.19,.02)); E1=dict(l=(0,-3.20,.395),t=(0,0,.392),mm=100,f=9.0,sh=(0,0)); E2=dict(l=(-3.1,-5.0,1.02),t=(1.0,0,.52),mm=46,f=1.9,sh=(-.03,.060))
def mixv(a,b,u): return tuple(L(x,y,u) for x,y in zip(a,b))
def frame(S,f):
    """0..16 towards the label, 17..46 back out while the hall lights up, 47..60 one step of the line"""
    ph=0; on=0
    if f<=MAC: u=s5(f/MAC); A,B=E0,E1; 
    elif f<=OUT1: u=s5((f-MAC)/(OUT1-MAC)); A,B=E1,E2; on=(f-MAC)/(OUT1-MAC)
    else: u=1; A,B=E1,E2; on=1; ph=(f-OUT1)/NLOOP
    l,t=V3(mixv(A['l'],B['l'],u)),V3(mixv(A['t'],B['t'],u))
    if MAC<f: # an arc, not a straight line
        l+=V3((-.9,-.9,.25))*math.sin(math.pi*u)*.5
    S.mv.location.x=-ph*PIT; S.mv2.location.x=ph*PIT*.99
    for h,w,at in S.lit:
        d=(on-at)/.07; k=0 if d<0 else .6 if d<.25 else .15 if d<.45 else .9 if d<.7 else .5 if d<.8 else 1
        if hasattr(h,'energy'): h.energy=w*k
        else: h.default_value=w*k
    S.w.node_tree.nodes['Background'].inputs[1].default_value=ss(on); S.lab.energy=120*(ss(f/12) if f<=MAC else 1-ss((on-.30)/.45)); 
    for h,w in S.L0: h.energy=w*(1-.75*ss((on-.35)/.5))
    foc=(l-V3((0,-.41,.39))).length if u<.999 or f<=OUT1 else (l-V3((0,-.41,.39))).length
    S.view(l,t,L(A['mm'],B['mm'],u),math.exp(L(math.log(A['f']),math.log(B['f']),u)),foc,mixv(A['sh'],B['sh'],u)); return dict(f=f,lift=0,ph=ph)
def start(t): return Line(t)
def pv(S):
    S.sc.render.resolution_x,S.sc.render.resolution_y=1920,1050; bpy.context.view_layer.update(); return [round(x,6) for r in S.cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=1920,y=1050)@S.cam.matrix_world.inverted() for x in r]
if __name__=='__main__' and not os.environ.get('FJOB'):
    import time
    a=sys.argv[1:]; w=int(a[0]); T=time.time(); S=Line(dict(spp=int(a[1]),rx=w,ry=int(round(w/1.8286/2)*2),gpu=False,q=float(a[2]))); print('>> set',time.time()-T); D='/home/claude/work/film/out/'+a[4]+'/'; os.makedirs(D,exist_ok=True)
    if 'one' in a: S.sc.render.threads_mode='FIXED'; S.sc.render.threads=1
    for f in eval(a[3]):
        if os.path.exists(D+f'{f:04d}.exr'): continue
        frame(S,f); S.shot(D+f'{f:04d}.exr'); print('>>',f,round(time.time()-T,1),flush=True)
