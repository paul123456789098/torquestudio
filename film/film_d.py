# reel D: the lights come on, rain, a ball beside the line. then the ball crosses it, millimetre by millimetre
from bowl import *; from anim import *; from turf import *; import time
HERE=os.path.dirname(os.path.abspath(__file__))
P=dict(W=2048,H=1120,spp=48,pct=100,out='/home/claude/work/film/out/d',f='0:1:1',exr=True,thr=.03,far=11.,near=2.6,rain=42000,bowl=1,pers=1,crowns=1,only=0.)
for a in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []:
    k,v=a.split('=',1); P[k]=v if isinstance(P[k],str) else eval(v)
s=reset(); K=kit.build(s); LX=50.0; BY=-.6
if P['bowl']: B=Bowl(s,K,south=False,west=False); ground(s,K); goal(s,K,1)
TW=[(92,92),(92,-92),(-92,92),(-92,-92)]; heads=[]
for (x,y) in TW:
    if x>0: pos,yaw=tower(s,K,x,y); heads.append((pos,yaw))
lawn((LX-.1,BY+.2),P['near'],P['far'],blade_mat((LX,.06)))
wm=water(); BALL=football(HERE,wm=wm)
# lamps: every head is a panel of bright glass and a real light
lamps=[]
def lampmat(): m=M('hot'); e=m.n('Emission',{'Color':(1,.94,.84),'Strength':1.}); m.t.links.new(e.outputs[0],m.out.inputs['Surface']); return m.m,e
for i,(x,y) in enumerate(TW):
    d=np.array([-x*.85,-y*.85]); d=d/np.hypot(*d); z=49.; a_=area((x+d[0]*.6,y+d[1]*.6,z),(x*.12,y*.12,0),(7,5),1.,(1,.93,.82)); lamps.append([a_,None])
    a_.visible_camera=False
    if x>0:
        mt,e=lampmat(); pos,yaw=heads[len([1 for q in lamps if q[1]])]; src=shell('hl',rrect(.46,.46,.08,8),lambda p,q:0,3,(.003,.01),.002,mt,back=False); src.rotation_euler=(math.pi/2,0,0); bpy.context.view_layer.update(); src=join([src]); hide(src); c,sn=math.cos(yaw),math.sin(yaw); pp=pos+np.array([sn*.115,-c*.115,0]); scatter('hot%d'%i,src,pp,rot=np.tile([math.radians(-20),0,yaw],(len(pos),1))); lamps[-1][1]=e
# night air: a dark sky with a warm rim from the city
w=bpy.data.worlds.new('n'); s.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Generated'],sx.inputs[0]); rp=t.nodes.new('ShaderNodeValToRGB'); t.links.new(sx.outputs[2],rp.inputs[0]); el=rp.color_ramp.elements; el[0].position=.0; el[0].color=(.030,.022,.022,1); el[1].position=.45; el[1].color=(.0035,.0060,.014,1); b_=t.nodes.new('ShaderNodeBackground'); t.links.new(rp.outputs[0],b_.inputs[0]); b_.inputs[1].default_value=1.; o_=t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b_.outputs[0],o_.inputs[0])
# rain close to the lens: true drops that can stand still or run
rr=np.random.default_rng(3); nr=P['rain']; RC=np.array([48.6,-.6,0]); RB=np.array([5.2,4.4,2.6]); rp0=np.c_[rr.uniform(-.5,.5,(nr,2))*RB[:2]+RC[:2],rr.uniform(0,RB[2],nr)]; rs=np.clip(rr.lognormal(0,.42,nr),.55,2.3)*.00172; bpy.ops.mesh.primitive_uv_sphere_add(segments=18,ring_count=12,radius=1); rd=bpy.context.object; rd.scale=(.84,.84,1.5); bpy.ops.object.transform_apply(scale=True); rd.data.shade_smooth(); 
def beads():
    # a drop in front of a floodlight: glass with a little milk, so it reads against the night
    m=M('beads'); g=m.n('BsdfGlass',{'Color':(1,1,1),'Roughness':.0,'IOR':1.333}); tl=m.n('BsdfTranslucent',{'Color':(.95,.97,1)}); a_=m.n('MixShader',{0:.24,1:g.outputs[0],2:tl.outputs[0]}); tr=m.n('BsdfTransparent',{'Color':(.95,.96,.96)}); lp=m.n('LightPath'); mx=m.n('MixShader',{0:lp.outputs['Is Shadow Ray'],1:a_.outputs[0],2:tr.outputs[0]}); m.t.links.new(mx.outputs[0],m.out.inputs['Surface']); return m.m
rd.data.materials.append(beads()); RAIN=scatter_live('rain',rd,nr,scale=rs)
VEL=np.array([.55,-.25,-7.4])
def rclock(f):
    # the shower runs, then slows until every drop hangs in the light, then runs again
    K_=[(0,0),(16,.30),(30,.46),(44,.495),(84,.515),(100,.56),(140,.80)]; F=[k[0] for k in K_]; T=[k[1] for k in K_]; return float(np.interp(f,F,T)) if False else _h(F,T,f)
def _h(F,T,f):
    f=min(max(f,F[0]),F[-1]); i=max(0,min(len(F)-2,int(np.searchsorted(F,f,side='right'))-1)); h=F[i+1]-F[i]; d=[(T[j+1]-T[j])/(F[j+1]-F[j]) for j in range(len(F)-1)]; m=lambda j:d[0] if j==0 else d[-1] if j==len(F)-1 else 2*d[j-1]*d[j]/(d[j-1]+d[j]) if d[j-1]*d[j]>0 else 0; t=(f-F[i])/h; return (2*t**3-3*t*t+1)*T[i]+(t**3-2*t*t+t)*h*m(i)+(3*t*t-2*t**3)*T[i+1]+(t**3-t*t)*h*m(i+1)
def rain_at(f): t=rclock(f); q=rp0+VEL*t; q[:,2]=np.mod(q[:,2],RB[2]); q[:,0]=RC[0]-RB[0]/2+np.mod(q[:,0]-RC[0]+RB[0]/2,RB[0]); q[:,1]=RC[1]-RB[1]/2+np.mod(q[:,1]-RC[1]+RB[1]/2,RB[1]); return q
# every drop that lands breaks up: a spray over the grass, a crown on the ball
NH=900; hr=np.random.default_rng(12); HT_=hr.uniform(-.2,.86,NH); onb=hr.random(NH)<.17; ha=hr.uniform(0,6.283,NH); hd=1.75*np.sqrt(hr.uniform(0,1,NH)); hz=hr.uniform(.30,1,NH); HNRM=np.c_[np.sqrt(1-hz**2)*np.cos(ha),np.sqrt(1-hz**2)*np.sin(ha),hz]; HG=np.c_[48.9+hd*np.cos(ha),-.75+hd*np.sin(ha),hr.uniform(.016,.030,NH)]; HS=hr.uniform(.75,1.25,NH)
NJ=11; jv=hr.random((NH,NJ,3)); jr=np.clip(hr.lognormal(0,.45,(NH,NJ)),.45,2.2)*.00052; NS=2600; SPR=scatter_live('spray',rd,NS,scale=np.ones(NS)*.0005)
CU,CS,NC=56,11,26; me=bpy.data.meshes.new('crowns'); me.from_pydata([(0,0,-50)]*(CU*CS*NC),[],[(k*CU*CS+j*CU+i,k*CU*CS+j*CU+(i+1)%CU,k*CU*CS+(j+1)*CU+(i+1)%CU,k*CU*CS+(j+1)*CU+i) for k in range(NC) for j in range(CS-1) for i in range(CU)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(wm); CR=bpy.data.objects.new('crowns',me); s.collection.objects.link(CR)
def frame_of(nm):
    t_=np.cross(nm,[.3,.9,.1]); t_/=np.linalg.norm(t_); return t_,np.cross(nm,t_),nm
def hit_at(i,bc): return (bc+HNRM[i]*.1105,HNRM[i]) if onb[i] else (HG[i],np.array([.08,-.03,1.]))
def spray_at(T,bc):
    q=np.tile([0,0,-60.],(NS,1)); sz=np.ones(NS)*.0005; w=0; tau=T-HT_
    for i in np.where((tau>.004)&(tau<.16))[0]:
        if w+NJ>NS: break
        p0,nm=hit_at(i,bc); a,b_,c=frame_of(nm); an=jv[i,:,0]*6.283; e=.55+jv[i,:,1]*.75; v=(.55+.95*jv[i,:,2])*HS[i]; d=(np.cos(an)*np.cos(e))[:,None]*a+(np.sin(an)*np.cos(e))[:,None]*b_+np.sin(e)[:,None]*c; pp=p0+d*(v*tau[i])[:,None]+np.array([0,0,-4.9*tau[i]**2]); ok_=pp[:,2]>.010; pp[~ok_]=[0,0,-60]; q[w:w+NJ]=pp; sz[w:w+NJ]=jr[i]; w+=NJ
    return q,sz
def crowns_at(T,bc):
    out=np.tile([0,0,-50.],(NC,CU*CS,1)); tau=(T-HT_)/.060; k=0; th=np.linspace(0,2*np.pi,CU,endpoint=False)
    for i in np.where((tau>.02)&(tau<1)&onb)[0]:
        if k>=NC: break
        u=tau[i]; p0,nm=hit_at(i,bc); a,b_,c=frame_of(nm); M_=9+i%5; fin=np.maximum(0,np.cos(M_*th+i))**3; R_=(.0045+.0125*u**.5)*HS[i]; h=.0145*HS[i]*(4*u*(1-u))**.75*(.55+.75*fin*(.35+u))
        s_=np.linspace(-1,1,CS); tt=1-np.abs(s_); 
        for j in range(CS):
            w_=(.00022+.00055*tt[j]**3+.0004*fin*tt[j]**4)*np.sign(s_[j]) if j!=CS//2 else 0; r_=R_*(1+.10*np.sin(3*th+i))+h*tt[j]*.42+w_; z_=h*tt[j]+(.0003 if j==CS//2 else 0); out[k,j*CU:(j+1)*CU]=p0+(r_*np.cos(th))[:,None]*a+(r_*np.sin(th))[:,None]*b_+(z_*np.ones(CU)-R_*R_/.22*(1-tt[j]))[:,None]*c
        k+=1
    return out.reshape(-1,3)
def light_at(f):
    # four masts strike one after another, each with a flutter
    out=[]
    for i,f0 in enumerate((1,4.5,8,11.5)): u=(f-f0)/3.; k=0 if u<0 else (min(1,u)**.6*(1-.55*math.exp(-3*u)*abs(math.sin(u*9)))); out.append(k)
    return out
def ball_x(f): u=np.clip((f-88)/48,0,1); return 48.92+(50.235-48.92)*(u*u*(3-2*u)*.55+u*.45)
KEYS=[(0,(46.95,-2.05,.62),(49.6,1.55,1.30),20,2.4,2.2),(40,(47.62,-1.62,.20),(49.75,1.10,.78),21,1.62,2.0),(76,(48.05,-1.78,.12),(49.55,.85,.62),25,1.45,2.0),(100,(49.36,-1.86,.080),(49.98,.7,.30),33,1.36,2.2),(136,(50.02,-1.80,.062),(50.055,1.2,.20),41,1.22,2.4)]
az=0; cam=camera((0,0,10),(0,50,10),30,36,20,2.8); setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=10,mblur=.5,thr=P['thr'],clamp=6); mist(.1,181); s.cycles.transmission_bounces=10
def setcam(f): aim(cam,path(KEYS,f),shake=hand(f,.12,5))
s.render.motion_blur_position='START'; s.render.use_persistent_data=bool(P['pers'])
LIST=[int(q) for q in P['f'].split(',')] if ',' in P['f'] else list(range(*map(int,P['f'].split(':')))); print('objects',len(s.objects),flush=True)
for f in LIST:
    t=time.time()
    if f>=10**6 or t>float(os.environ.get('TX_LIMIT','9e18')) or os.path.exists(f"{P['out']}_{f:04d}.exr") and 'TX_LIMIT' in os.environ: continue
    s.frame_set(f); a0,a1=rain_at(f),rain_at(f+1); j=np.linalg.norm(a1-a0,axis=1)>1.2; a1[j]=a0[j]; short=np.linalg.norm(a1-a0,axis=1)<.050; a1[short]=a0[short]+VEL/np.linalg.norm(VEL)*.050; feed(RAIN,f,p0=a0,p1=a1); bc0,bc1=np.array([ball_x(f),BY,.1085]),np.array([ball_x(f+1),BY,.1085]); (q0,z0),(q1,z1)=spray_at(rclock(f),bc0),spray_at(rclock(f)+(rclock(f+1)-rclock(f))*.999,bc1); q1=np.where((np.linalg.norm(q1-q0,axis=1)>.25)[:,None],q0,q1); SPR.data.attributes['scl'].data.foreach_set('value',z0.astype('f')); feed(SPR,f,p0=q0,p1=q1); CR.data.vertices.foreach_set('co',(crowns_at(rclock(f),bc0) if P['crowns'] else np.tile([0,0,-50.],(NC*CU*CS,1))).astype('f').ravel()); CR.data.update(); CR.update_tag()
    for (l,e),k in zip(lamps,light_at(f)):
        gn=1. if l.location.x>0 else .10; l.data.energy=(150000 if l.location.y>0 else 70000)*gn*k+.01
        if e: e.inputs['Strength'].default_value=900*k+.02
    x=ball_x(f); BALL.location=(x,BY,.1085); BALL.rotation_euler=(.35,(x-48.92)/.11+.55,.4)   # the visitor's hand moves the camera and the ball, so both are sharp; only the rain has its own speed
    setcam(f); s.frame_set(f); bpy.context.view_layer.update()
    if P['only']:   # just the ball and a little air around it, to be laid into the frame that is already there
        from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector as V3
        ps=[wc(s,cam,V3((x+dx*P['only']*.11,BY+dy*P['only']*.11,.1085+dz*P['only']*.11))) for dx in (-1,1) for dy in (-1,1) for dz in (-1,1)]; bx=[min(q.x for q in ps),max(q.x for q in ps)]; by=[min(q.y for q in ps),max(q.y for q in ps)]; clip=lambda v:min(1,max(0,v)); s.render.use_border=True; s.render.use_crop_to_border=False; s.render.border_min_x,s.render.border_max_x=clip(bx[0]),clip(bx[1]); s.render.border_min_y,s.render.border_max_y=clip(by[0]),clip(by[1])
        if clip(bx[1])-clip(bx[0])<.004 or clip(by[1])-clip(by[0])<.004: print('SKIP',f,flush=True); continue
    s.render.filepath=f"{P['out']}_{f:04d}"; bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
