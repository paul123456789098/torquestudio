# the long take: the shelf goes dark, the jar turns its back, comes apart in mid air, and we fly through it while time stands still
from fl import *; from props import *; import splash as SP, a as A, numpy as np
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); ss=lambda t:(lambda q:q*q*(3-2*q))(cl(t)); s5=lambda t:(lambda q:q*q*q*(q*(q*6-15)+10))(cl(t)); L=lambda a,b,t:a+(b-a)*t
MOUTH=V3((0,0,.93)); TF=1.12
def gone(o):
    """the object and its mesh: otherwise every frame of the take stays in memory"""
    m=o.data; bpy.data.objects.remove(o)
    if m and m.users==0: bpy.data.meshes.remove(m)
# where things hang when time stops: kind, place, size, spin. The first ones are placed by hand for the close ups
def cast(seed=4):
    R=random.Random(seed); C=[]
    sug=[(-1.92,-.72,2.36),(-2.16,-.46,2.14),(-1.70,-.38,2.62),(-1.62,-.95,2.08),(-1.98,-.05,2.86),(-1.38,-.60,2.86),(-2.30,-.10,2.52),(-1.52,.12,3.12),(-1.22,-1.05,2.44),(-1.90,.30,2.05)]
    nut=[(1.62,-1.12,2.02),(1.86,-.86,2.24),(1.40,-.78,2.30),(1.98,-1.18,1.84),(1.72,-.50,1.80),(2.14,-.66,2.02),(1.22,-1.26,1.78),(1.60,-.18,2.52),(1.05,-.95,2.46),(1.98,-.20,2.66),(1.34,-1.42,2.16),(1.12,-1.12,2.98)]
    bean=[(1.78,-1.34,2.30),(1.50,-1.34,1.70),(1.22,-1.02,2.04),(1.48,-.52,2.78),(2.20,-.40,2.36),(.86,-1.35,2.12)]
    for p in sug: C.append(['s',V3(p)])
    for p in nut: C.append(['n',V3(p)])
    for p in bean: C.append(['b',V3(p)])
    for k,p in (('n',(2.15,-9.6,2.95)),('s',(-2.75,-10.8,1.25)),('b',(-2.0,-8.6,3.35)),('n',(2.9,-12.4,.95)),('b',(3.1,-8.2,1.35)),('s',(1.3,-13.6,3.3)),('n',(-3.3,-7.4,2.2))): C.append([k,V3(p)])
    n=0
    while n<30:
        a=R.uniform(0,6.283); r=R.uniform(.55,2.5); p=V3((math.sin(a)*r,-math.cos(a)*r*.9,R.uniform(1.35,3.6)))
        if any((p-q[1]).length<.32 for q in C) or (abs(p.x)<1.1 and p.y<-.7) or (p.y<-.35 and p.x<-.4) or p.x>2.3 or p.x<-2.4: continue
        C.append([R.choice('nnbbs'),p]); n+=1
    for i,c in enumerate(C): c+= [V3((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1))).normalized(),R.uniform(1.6,4.4)*R.choice((-1,1)),R.uniform(0,6.28),R.uniform(.02,.52),R.uniform(.92,1.12)]
    for i,p in {6:(-2.28,-.02,3.04),15:(1.84,-.92,1.70),26:(2.02,-.55,3.02),54:(1.0,1.5,2.1)}.items(): C[i][1]=V3(p)   # nothing flies behind the words
    return C
class Set:
    def __init__(s,spp=16,rx=480,ry=262,gpu=False,shelf=True,q=1.0):
        reset(); s.sc=film(spp,rx,ry,gpu); s.q=q; w=world((.0035,.003,.009),1); s.jar,M=f_jar(int(256*q),print_=None); s.root=empty(name='jar'); [setattr(o,'parent',s.root) for k in ('glass','choc','label') for o in s.jar[k]]; s.lid=empty(name='lid'); [setattr(o,'parent',s.lid) for o in s.jar['lid']]
        for o in s.jar['lid']: o.location.z=0
        li_,_=mat('lidin',(.030,.012,.16,1),.62); li_.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.25; s.jar['lid'][1].data.materials.clear(); s.jar['lid'][1].data.materials.append(li_)
        s.HO=sum(s.jar.values(),[])
        src=dict(n=[nut_(i,i in (2,5),2 if q>.6 else 1) for i in (1,2,3,4,5)],b=[bean_(i,2 if q>.6 else 1) for i in (3,4,6)],s=[sugar_(i,.165,int(5200*q)) for i in (1,2)]); s.fl=[]; R=random.Random(1)
        for k in src.values():
            for o in k: o.hide_render=True
        for c in cast(): o=link(bpy.data.objects.new('f',R.choice(src[c[0]]).data)); o.rotation_mode='QUATERNION'; s.fl.append((o,c))
        # what stuck to the inside of the lid
        RG0=random.Random(9); pr=[(0,.030),(.12,.026),(.24,.033),(.33,.026),(.366,.012),(.372,.002),(.366,-.006),(0,-.004)]; s.under=lathe('under',fillet([(r,z,.02) if 0<r<.37 else (r,z) for r,z in pr],4),128); 
        for v_ in s.under.data.vertices: 
            c_=v_.co; h_=noise.noise(V3((c_.x*7,c_.y*7,3)))*.020+noise.noise(V3((c_.x*19,c_.y*19,5)))*.006; c_.z=-(c_.z+(h_ if c_.z>.004 else 0))+.030
        s.under.parent=s.lid; s.dr=None; s.tip=V3((.5,-.8,2.3))
        # sparks of sugar dust, only seen when light catches them
        RG=np.random.default_rng(3); n=int(1500*q); p=RG.normal(0,1,(n,3)); p/=np.linalg.norm(p,axis=1,keepdims=True); p*=RG.uniform(.5,3.4,(n,1)); p[:,2]=np.abs(p[:,2])*.75+1.0; s.dp=p; v=[];f=[]; sz=RG.uniform(.0022,.0062,n); b_=np.array([[1,0,-.7],[-.5,.87,-.7],[-.5,-.87,-.7],[0,0,1]]); s.dv=(p[:,None]+b_[None]*sz[:,None,None]).reshape(-1,3); f=(np.array([[0,1,2],[0,3,1],[1,3,2],[2,3,0]])[None]+np.arange(n)[:,None,None]*4).reshape(-1,3); s.dust=mesh_obj('spark',s.dv.tolist(),f.tolist(),None,False); s.dust.data.materials.append(m_sugar())
        s.choc=f_choc(.13,.03,.62); s.under.data.materials.append(s.choc); s.sp=s.sy=None; X=[o for o,_ in s.fl]+[s.dust,s.under]; s.grp=bpy.data.collections.new('fly'); [s.grp.objects.link(o) for o in s.HO+X]; s.grT=bpy.data.collections.new('flyT'); [s.grT.objects.link(o) for o in s.HO+X if o not in s.jar['lid']]; s.grL=bpy.data.collections.new('flyL'); [s.grL.objects.link(o) for o in s.jar['lid']]
        def fly(l): l.light_linking.receiver_collection=s.grp; return l
        s.L=dict(rT=fly(area('rT',(4.6,2.6,2.6),(0,0,1.6),(.9,4.6),1,TEAL)),rTl=fly(area('rTl',(4.6,2.6,2.6),(0,0,1.6),(.9,4.6),1,TEAL)),rV=fly(area('rV',(-4.4,2.8,2.9),(0,0,1.6),(.9,4.6),1,VIO)),key=fly(area('key2',(-3.4,-4.6,5.2),(0,0,1.5),(1.8,1.3),1,WHITE)),top=fly(area('top2',(.8,1.2,6.0),(0,0,1.4),(2.6,1.0),1,(1,.93,.88))),fil=fly(area('fil',(4.5,-6.5,1.0),(0,0,1.5),(3,3),1,(.55,.55,1))))
        s.L['rT'].light_linking.receiver_collection=s.grT; s.L['rTl'].light_linking.receiver_collection=s.grL
        s.L0=dict(rimT=(only(area('rimT',(2.6,1.5,1.3),(0,0,.5),(.30,2.6),120,TEAL),s.HO,'a'),120),rimV=(only(area('rimV',(-2.3,1.4,1.2),(0,0,.5),(.30,2.4),110,VIO),s.HO,'b'),110),key=(only(area('key',(-3.2,-3.6,3.0),(0,0,.55),(.9,.6),85,WHITE),s.HO,'c'),85),fill=(only(area('fill',(2.4,-6,.6),(0,0,.5),(2,2),10,(.6,.55,1)),s.HO,'d'),10))
        s.L['box']=fly(area('box',(3.6,-10.5,4.6),(0,0,1.7),(.8,4.2),1,(1,.96,.98))); s.L['box2']=fly(area('box2',(-7.5,-7.5,1.2),(0,0,1.8),(.7,3.8),1,(.80,.78,1)))
        s.L['lab']=only(area('lab',(-2.2,-5.2,1.9),(0,0,.4),(1.6,1.2),1,(1,.97,.98)),s.jar['label'],'lb')
        # a wall of dim colour far behind, so that glass and dark chocolate have an edge
        m=bpy.data.materials.new('bw'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'],sp.inputs[0]); r=N('ShaderNodeValToRGB'); mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-26; mr.inputs['From Max'].default_value=26; t.links.new(sp.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(.10,.012,.42,1); e[1].color=(.0,.16,.26,1); x=e.new(.52); x.color=(.030,.012,.16,1); ln=N('ShaderNodeVectorMath'); ln.operation='LENGTH'; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.045,.085,1); t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],ln.inputs[0]); fo=N('ShaderNodeMapRange'); fo.interpolation_type='SMOOTHERSTEP'; fo.inputs['From Min'].default_value=0; fo.inputs['From Max'].default_value=1.15; fo.inputs['To Min'].default_value=1; fo.inputs['To Max'].default_value=.03; t.links.new(ln.outputs['Value'],fo.inputs[0]); em=N('ShaderNodeEmission'); t.links.new(r.outputs[0],em.inputs[0]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; t.links.new(fo.outputs[0],mu.inputs[0]); s.wall=mu.inputs[1]; t.links.new(mu.outputs[0],em.inputs[1]); ou=N('ShaderNodeOutputMaterial'); t.links.new(em.outputs[0],ou.inputs[0]); bpy.ops.mesh.primitive_plane_add(size=80,location=(0,34,3),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(m); s.wallo=bpy.context.object
        s.cam=camera((0,-10,.4),(0,0,.4),108)
    def cut(s,on=True): s.wallo.visible_camera=not on; s.sc.render.film_transparent=on; s.sc.render.image_settings.color_mode='RGBA' if on else 'RGB'; s.alpha=on
    def view(s,loc,tgt,mm,f,focus,shift=(0,0),roll=0):
        c=s.cam; c.location=loc; q=(V3(tgt)-V3(loc)).to_track_quat('-Z','Y'); c.rotation_mode='QUATERNION'; c.rotation_quaternion=q@Matrix.Rotation(roll,3,'Z').to_quaternion(); lens(c,mm,f,focus,shift=shift)
    def pose(s,spin=0,lift=0,t=0,li=1.0,wall=1.0):
        """spin of the jar, height over the shelf, splash clock t, studio light 0..1"""
        s.root.rotation_euler.z=spin; s.root.location.z=lift; e=1-(1-cl(t/TF))**1.0
        k=cl(t/TF); P1=V3((1.30,-1.30,3.12)); s.lid.location=V3((0,0,.815+lift)) if t<=0 else V3((0,0,.815+lift))+(P1-V3((0,0,.815+lift)))*(1-(1-k)**1.7)+V3((0,0,.30*math.sin(math.pi*k)*(1-k))); s.lid.rotation_mode='QUATERNION'; ax=V3((.86,.42,.22)).normalized(); s.lid.rotation_quaternion=Matrix.Rotation(2.35*(1-(1-k)**1.5)+.16*max(0,t-TF),3,ax).to_quaternion()@Matrix.Rotation(spin+5*k,3,'Z').to_quaternion()
        m0=MOUTH+V3((0,0,lift-.12))
        for o,(kd,p,ax,sp,a0,dl,sc) in s.fl:
            k=cl((t-dl*.6)/(TF-dl*.6)); o.hide_render=k<=.02; g=.36*4*k*(1-k)*.5; q=m0+(p-m0)*(1-(1-k)**1.55)+V3((0,0,g*.35)); x=max(0,t-TF); q=q+(p-m0)*x*.045+V3((0,0,-.02*x)); o.location=q; o.rotation_quaternion=Matrix.Rotation(a0+sp*(1-(1-k)**1.4)*1.5+sp*x*.05,3,ax).to_quaternion(); o.scale=(sc*min(1,.55+k*1.6),)*3
        s.dust.hide_render=t<.15; kk=1-(1-cl(t/TF))**1.6; s.dust.scale=(.15+.85*kk,)*3; s.dust.location=(0,0,(1-kk)*.8+lift*.2)
        for o in (s.sp,s.sy): 
            if o: gone(o)
        s.sp=s.sy=None
        if t>.04:
            s.sy=SP.spray(min(t,TF)+max(0,t-TF)*.05,s.choc)
            if s.sy: s.sy.location.z=lift; s.reg(s.sy)
        if t>.02: s.sp=SP.build(min(t,TF)+max(0,t-TF)*.05,s.choc,voxel=.0085/ (1 if s.q<.9 else 1.35),res=.7 if s.q<.9 else 1.0); s.sp.location.z=lift; s.reg(s.sp)
        s.hang(t)
        for k,w in dict(rT=950,rTl=260,rV=820,key=760,top=520,fil=70,lab=95,box=420,box2=260).items(): s.L[k].data.energy=w*li
        for k,(l,w) in s.L0.items(): l.data.energy=w*(1-.0*li)*(1-cl(li*1.0)) if li>0 else w
        s.wall.default_value=wall
    def hang(s,t):
        for o in (s.dr,): 
            if o: gone(o)
        s.dr=None; s.under.hide_render=t<.02
        if t<.55: return
        M=s.lid.rotation_quaternion.to_matrix(); c=V3(s.lid.location); P=min((c+M@V3((math.sin(a/90*math.pi)*.372,-math.cos(a/90*math.pi)*.372,-.004)) for a in range(180)),key=lambda p:p.z-.25*p.x*0+.12*p.y); k=ss((t-.55)/.55); Lh=.10+.34*k+.07*max(0,t-TF)/.55; R0=.112*(.55+.45*k); n=64; m=40; pr=[]
        for i in range(n+1):
            u=i/n; z=-u*(Lh+R0*2.05); d=-z-Lh; neck=.0095+.045*math.exp(-u*Lh/.060*4)+.003*math.sin(u*9); r=neck
            if d>-R0*1.2: q=min(1,(d+R0*1.2)/(R0*3.25)); w=(q/.66 if q<.66 else 1); r=max(neck*(1-cl(q*1.6)),R0*(w*w*(3-2*w))**1.12*(math.sqrt(max(0,1-((q-.66)/.34)**2)) if q>.66 else 1))
            pr.append((r if i<n else .0004,z))
        v=[];f=[]
        for i,(r,z) in enumerate(pr):
            bx=.018*math.sin(z*7+.4)*(-z); 
            for j in range(m): a=2*math.pi*j/m; v.append((P.x+math.cos(a)*r+bx+.06*z*z,P.y+math.sin(a)*r,P.z+.012+z))
        for i in range(n):
            for j in range(m): q=(j+1)%m; f.append((i*m+j,i*m+q,(i+1)*m+q,(i+1)*m+j))
        f.append([n*m+j for j in range(m)]); s.dr=mesh_obj('drop',v,f); s.dr.data.materials.append(s.choc); s.reg(s.dr); s.tip=V3((P.x+.06*(Lh+R0)**2,P.y-R0*.8,P.z-Lh-R0*.75))
    def reg(s,o): s.grp.objects.link(o); s.grT.objects.link(o)
    alpha=False
    def shot(s,out):
        exr(s.sc)
        if s.alpha: s.sc.render.image_settings.color_mode='RGBA'
        render(out)
# ---------- one take. Every key: frame, place, looks at, lens, f, sharp point, shift of the frame
def K(f,l,t,mm,fs,fp,sh): return (f,np.array([*l,*t,mm,math.log(fs),*fp,*sh],float))
CK=[K(0,(0,-7.6,.92),(0,0,.66),100,2.0,(0,-.42,.64),(-.19,.02)), K(5,(0,-7.35,.95),(0,0,.70),100,2.0,(0,-.42,.70),(-.18,.02)), K(14,(-.25,-10.6,1.35),(0,0,1.22),100,1.9,(0,-.5,1.1),(-.09,.02)), K(26,(-.35,-17.8,1.85),(0,0,1.80),102,1.7,(0,-.55,1.9),(0,.03)), K(36,(-.2,-21.6,1.95),(0,0,1.95),104,1.6,(0,-.6,2.0),(0,.03)), K(44,(.6,-21.9,2.05),(0,0,1.96),104,1.6,(0,-.6,2.0),(0,.03)),
 # Agents: the back label
 K(62,(-1.75,-5.9,1.02),(-.03,-.3,.72),100,2.2,(-.10,-.40,.64),(-.20,-.02)), K(72,(-.95,-5.75,1.10),(.02,-.3,.74),100,2.2,(-.04,-.42,.66),(-.20,-.02)),
 # Intelligence: sugar
 K(86,(-3.45,-5.35,2.46),(-1.84,-.55,2.34),100,2.3,(-1.92,-.80,2.36),(-.17,0)), K(98,(-2.45,-5.75,2.66),(-1.80,-.55,2.38),100,2.3,(-1.90,-.78,2.38),(-.17,0)),
 # Network: nuts and beans, across the front of the crown
 K(118,(2.35,-6.55,1.92),(1.50,-.85,2.12),100,2.3,(1.60,-1.16,2.04),(.17,0)), K(130,(3.35,-6.05,1.70),(1.56,-.85,2.12),100,2.3,(1.66,-1.14,2.06),(.17,0)),
 # Finance: a drop that does not fall
 K(146,(1.05,-6.15,2.80),(1.09,-1.10,2.42),100,2.4,(1.084,-1.33,2.29),(-.18,0)), K(158,(-.15,-5.95,2.52),(1.07,-1.10,2.44),100,2.4,(1.080,-1.33,2.28),(-.18,0)),
 # time runs back: from above down to the front of the closed jar
 K(172,(-2.2,-20.4,4.5),(0,0,2.02),100,1.6,(0,-.5,1.9),(-.19,.02)), K(184,(-1.9,-16.0,3.3),(0,0,1.55),100,1.7,(0,-.5,1.4),(-.19,.02)), K(196,(-1.1,-11.6,2.1),(0,0,1.05),100,1.9,(0,-.45,1.0),(-.185,.02)), K(208,(0,-9.4,.95),(0,0,.68),100,2.0,(0,-.42,.62),(-.19,.02))]
def herm(ks,x):
    """monotone in time, smooth in place"""
    F=np.array([k[0] for k in ks],float); P=np.stack([k[1] for k in ks]); x=min(max(x,F[0]),F[-1]); d=np.diff(P,axis=0)/np.diff(F)[:,None]; m=np.zeros_like(P); m[0]=d[0]*.0; m[-1]=d[-1]*.0
    for i in range(1,len(F)-1): h0,h1=F[i]-F[i-1],F[i+1]-F[i]; m[i]=(d[i-1]*h1+d[i]*h0)/(h0+h1); lim=3*np.minimum(abs(d[i-1]),abs(d[i])); same=np.sign(d[i-1])==np.sign(d[i]); m[i]=np.where(same,np.sign(m[i])*np.minimum(abs(m[i]),lim),m[i]*.25)
    i=min(int(np.searchsorted(F,x,'right'))-1,len(F)-2); h=F[i+1]-F[i]; u=(x-F[i])/h; return (2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*P[i+1]+(u**3-u*u)*h*m[i+1]
def clock(f):
    """0 lid on, 1.12 the crown stands, then almost nothing moves; after 160 it all runs back"""
    if f<=4: return 0
    if f<=36: u=(f-4)/32; return TF*(1-(1-u)**1.75)
    if f<=160: return TF+(f-36)/124*.55
    if f<=202: u=(f-160)/42; return (TF+.55)*(1-u) if u<.5*0 else max(0,(TF)*(1-ss(u)) + .55*(1-u)**3)
    return 0
NF=209
def frame(S,f):
    t=clock(f); li=ss((f-3)/12) if f<150 else ss((206-f)/16); lift=.25+.04*math.sin(f*.11) if f<196 else .25*(1-ss((f-196)/12))+.04*math.sin(196*.11)*(1-ss((f-196)/12)); S.pose(0,lift,t,li,wall=.55*li); k=herm(CK,f); k[2]+=0; S.view(k[0:3],k[3:6],k[6],math.exp(k[7]),np.linalg.norm(k[8:11]+np.array([0,0,lift-.25])*0-k[0:3]),(k[11],k[12])); return dict(f=f,t=t,lift=lift)
def matrices(S,f):
    S.sc.render.resolution_x,S.sc.render.resolution_y=1920,1050
    """what the page needs to print on the jar: camera and jar, plus the blur circle of the label"""
    c=S.cam; bpy.context.view_layer.update(); r=S.sc.render; P=c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=r.resolution_x,y=r.resolution_y); V=c.matrix_world.inverted(); return [round(x,6) for row in (P@V@S.root.matrix_world) for x in row]
def start(t): S=Set(t.get('spp',64),t.get('rx',1920),t.get('ry',1050),t.get('gpu',True),q=t.get('q',1.0)); S.cut(True); return S
if __name__=='__main__' and not os.environ.get('FJOB'):
    import time,json
    a=sys.argv[1:]; w=int(a[0]); T=time.time(); S=Set(int(a[1]),w,int(round(w/1.8286/2)*2),q=float(a[2])); print('>> set',time.time()-T); D='/home/claude/work/film/out/'+a[4]+'/'; os.makedirs(D,exist_ok=True); FS=eval(a[3])
    if 'alpha' in a: S.cut(True)
    if 'one' in a: S.sc.render.threads_mode='FIXED'; S.sc.render.threads=1
    for f in FS:
        if os.path.exists(D+f'{f:04d}.exr'): continue
        frame(S,f); S.shot(D+f'{f:04d}.exr'); print('>>',f,round(time.time()-T,1),flush=True)
