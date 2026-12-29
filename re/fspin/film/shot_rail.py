"""the guard rail of the pit lane, wet, near the lens: the camera goes down behind it. One sprite with light per lamp."""
import sys,os,time,json
SRC=os.path.abspath('film.py'); GPU=False; A=dict(q.split('=') for q in sys.argv[1:] if '=' in q)
HERE=os.path.dirname(SRC); exec(compile(open(SRC).read(),'film.py','exec')); exec(compile(open(os.path.join(HERE,'set2.py')).read(),'set2.py','exec')); F=lambda k,d:float(A.get(k,d)); O=A.get('o','/tmp/ra')
S=int(F('s',48)); sc=reset(GPU,S); sc.cycles.max_bounces=5; sc.cycles.adaptive_threshold=.004; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
f=2520.; HX,HY=876.,252.; D_=F('d',2.1); k=F('k',.8); W,H=int(2*HX*k),int(2*HY*k)
rg=np.random.default_rng(5)
# the profile: two ridges and a valley, corners rounded
P=np.array([(-.1555,-.014),(-.1530,-.004),(-.147,-.006),(-.121,-.081),(-.085,-.081),(-.021,-.016),(.021,-.016),(.085,-.081),(.121,-.081),(.147,-.006),(.1530,-.004),(.1555,-.014)])
def rnd(p,r,n=9):
    o=[p[0]]
    for i in range(1,len(p)-1):
        a,b,c=p[i-1],p[i],p[i+1]; u=(a-b)/np.linalg.norm(a-b); w=(c-b)/np.linalg.norm(c-b); t=min(r[i],.48*np.linalg.norm(a-b),.48*np.linalg.norm(c-b))
        for q in np.linspace(0,1,n): o.append((1-q)**2*(b+u*t)+2*q*(1-q)*b+q*q*(b+w*t))
    return np.array(o+[p[-1]])
R_=[0,.003,.010,.024,.024,.022,.022,.024,.024,.010,.003,0]; Q=rnd(P,R_)
d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; t=np.linspace(0,d[-1],150); Q=np.stack([np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1])],1)
ph=rg.uniform(0,6.28,(14,)); fx=rg.uniform(1.2,5.,14); fz=rg.uniform(-9,9,14); am=rg.uniform(.3,1.,14)/14
def dent(x,z):
    y=sum(a*np.sin(p+u*x+v*z) for a,p,u,v in zip(am,ph,fx,fz))*.0125+np.sin(x*11+z*23+1)*.00062+np.sin(x*19-z*37+2)*.00036
    for(cx,cz,h,sx,sz)in((-.30,-.095,.013,.10,.045),(-.02,.10,.006,.06,.03),(.92,.10,.010,.08,.04),(-.75,.03,.005,.09,.05)): y=y+h*np.exp(-((x-cx)/sx)**2-((z-cz)/sz)**2)
    return y
def beam(name,x0,x1,dy,mat):
    X=np.linspace(x0,x1,int((x1-x0)/.0045)); n=len(Q); xx,ii=np.meshgrid(X,np.arange(n),indexing='ij'); z=Q[ii,0]; y=Q[ii,1]+dy+dent(xx,z); v=np.stack([xx,D_+y,z],-1).reshape(-1,3); i,j=np.meshgrid(np.arange(len(X)-1),np.arange(n-1),indexing='ij'); fc=np.stack([i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1],-1).reshape(-1,4)
    o=mesh(name,v,fc,None,mat); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.003; m.offset=1.; return o
p=M('paint'); g=p.n('ShaderNodeTexCoord').outputs['Object']; X,Y,Z=p.n('ShaderNodeSeparateXYZ',i={0:g}).outputs; cmb=lambda a,b,c:p.n('ShaderNodeCombineXYZ',i={0:p.math('MULTIPLY',X,a),1:p.math('MULTIPLY',Y,b),2:p.math('MULTIPLY',Z,c)}).outputs[0]
az=p.math('ABSOLUTE',Z); ridge=p.math('MULTIPLY',p.ss(az,.074,.086),p.math('SUBTRACT',1.,p.ss(az,.120,.132))); big=p.noise(g,3.,4,.6); mid=p.noise(g,38,6,.68); fine=p.noise(g,210,3,.6)
lines=p.noise(cmb(3.,0,420.),1.,3,.6); where=p.ss(p.noise(cmb(2.1,0,7.),1.,3,.55),.44,.56); scr=p.math('MULTIPLY',p.math('MULTIPLY',ridge,where),p.ss(lines,.47,.57))                       # cars have leaned on it
chip=p.math('MAXIMUM',p.ss(p.math('ADD',p.math('MULTIPLY',mid,.8),p.math('MULTIPLY',ridge,.045)),.555,.575),p.math('MULTIPLY',scr,p.ss(fine,.36,.52)))
rub=p.math('MULTIPLY',p.math('MULTIPLY',ridge,p.ss(p.noise(cmb(1.3,0,16.),1.,4,.6),.47,.60)),.85)
red=p.mix(big,(.255,.0038,.0055),(.40,.0085,.0090)); drip=p.ss(p.noise(cmb(46.,0,1.4),1.,3,.55),.52,.75); low=p.math('SUBTRACT',1.,p.ss(Z,-.16,.10)); dirt=p.math('MULTIPLY',p.math('ADD',p.math('MULTIPLY',drip,.55),p.math('MULTIPLY',low,.25)),p.ss(mid,.30,.62))
col=p.mix(p.math('MULTIPLY',dirt,.80),red,(.045,.020,.017)); col=p.mix(rub,col,(.012,.011,.011)); steel=p.mix(fine,(.20,.19,.185),(.42,.41,.40)); col=p.mix(chip,col,steel)
ro=p.math('ADD',.20,p.math('ADD',p.math('MULTIPLY',mid,.16),p.math('MULTIPLY',dirt,.16))); ro=p.mixf(rub,ro,.52); ro=p.mixf(chip,ro,.36)
hgt=p.math('ADD',p.math('MULTIPLY',p.math('SUBTRACT',1.,chip),.35),p.math('ADD',p.math('MULTIPLY',fine,.10),p.math('MULTIPLY',mid,.22))); bump=p.n('ShaderNodeBump',i={'Strength':.5,'Distance':.0005,'Height':hgt}).outputs[0]
p.set(Base_Color=col,Roughness=ro,Metallic=p.math('MULTIPLY',chip,.9),Normal=bump,Coat_Weight=.55,Coat_Roughness=.09)
st=M('zinc'); g2=st.n('ShaderNodeTexCoord').outputs['Object']; n2=st.noise(g2,190,4,.6); st.set(Base_Color=st.mix(n2,(.26,.255,.25),(.52,.51,.50)),Metallic=1.,Roughness=st.math('ADD',.26,st.math('MULTIPLY',n2,.22)))
XB=.17; beam('ra',-1.0,.49,0.,p); beam('rb',XB,1.0,-.0036,p)
def norm_at(z): i=int(np.argmin(abs(Q[:,0]-z))); a,b=Q[max(0,i-2)],Q[min(len(Q)-1,i+2)]; q=b-a; n=np.array([q[1],-q[0]]); n/=np.linalg.norm(n); return Q[i,1],(n if n[1]<0 else -n)       # (z,y) outward
dome=[(0,.0088),(.004,.0086),(.008,.0078),(.0115,.0062),(.0145,.0040),(.0162,.0018),(.0166,.0),(.0166,-.004)]
for x in(XB+.052,XB+.268):
    for z in(-.134,-.053,.053,.134):
        y,(nz,ny)=norm_at(z); o=lathe('bolt',dome,st,(x,D_+y-.0036+dent(np.array(x),np.array(z)),z),48); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((0,ny,nz)).to_track_quat('Z','X')
# beads that hang on the lower edge after the rain
w_=water(); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1.); s0=bpy.context.object; me0=s0.data; me0.materials.append(w_.m); [setattr(q,'use_smooth',True) for q in me0.polygons]; bpy.data.objects.remove(s0); x=-.86
while x<.86:
    r=rg.uniform(.0017,.0036); o=bpy.data.objects.new('bead',me0); o.scale=(r,r,r*rg.uniform(1.1,1.5)); o.location=(x,D_-.012+dent(np.array(x),np.array(-.155)),-.1560-r*.75); sc.collection.objects.link(o); x+=rg.uniform(.016,.085)
c=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',c); sc.collection.objects.link(cam); sc.camera=cam; cam.rotation_euler=(math.pi/2,0,0); c.sensor_fit='HORIZONTAL'; c.sensor_width=36.; c.lens=36.*f/(2*HX); c.clip_start=.02; c.dof.use_dof=True; c.dof.focus_distance=F('fd',2.62); c.dof.aperture_fstop=c.lens/35.; c.dof.aperture_ratio=1.
C0=(0,D_,0); W_=(.93,.965,1.)
grp(area('K1',(-.55,D_-1.5,1.25),(2.2,.34),F('ke',26),(.86,.92,1.),C0,120.),'K')          # long box overhead before it: a line of light on every ridge
grp(area('W1',(1.55,D_-.75,-.05),(.55,.9),F('we',5),W_,(.45,D_,0),110.),'W')               # the bright box to the right
grp(area('R1',(0,D_+.80,.72),(2.6,.20),F('re',30),RED,C0,150.),'R'); grp(area('R2',(-1.3,D_-.9,.35),(.35,.9),F('r2',5),RED,(-.3,D_,0),120.),'R')      # lamps behind and to the left
grp(area('L1',(0,D_-.35,-.80),(2.6,.9),F('le',10),RED,(0,D_,-.05),150.),'L')               # wet floor
sc.world.lightgroup=''; sc.render.film_transparent=True
if A.get('view'):
    sc.render.resolution_x=W; sc.render.resolution_y=H; sc.cycles.use_denoising=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='AgX'; sc.render.filepath=O+'.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('view',W,H,round(time.time()-t,1))
else: passes(O+'.exr',W,H,S); json.dump(dict(w=W,h=H,box=[-HX,-HY,HX,HY]),open(O+'_j.json','w'))
