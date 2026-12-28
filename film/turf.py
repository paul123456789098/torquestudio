# wet grass seen from the ground: real blades, a painted line, drops, a leather ball
from lib import *; from anim import *
def blade_mat(line=None,wet=1.):
    # line: (axis value x0, half width) of the white paint in world metres
    m=M('blade'); v=m.inst(); r1,r2,r3=m.sep(v); p=m.pos(); x,y,z=m.sep(p); uvz=m.rng(z,0,.03,0,1); n1=m.noise(p,.9,4,.6); n2=m.noise(m.scl(p,(1,1,.2)),220,2,.5)
    c=m.mix(m.add(m.mul(r1,.6),m.mul(n1,.4)),(.020,.062,.008),(.062,.118,.016)); c=m.mix(m.mul(m.rng(r2,.86,1),.9),c,(.20,.17,.055)); c=m.mix(m.rng(uvz,0,.55,.75,0),c,(.012,.022,.006)); c=m.mix(m.rng(n2,.35,.7,0,.25),c,(.09,.15,.03))
    if line: k=m.mul(m.math('LESS_THAN',m.math('ABSOLUTE',m.sub(m.add(x,m.mul(m.sub(m.noise(p,60,3,.6),.5),.028)),line[0])),line[1]),m.rng(m.add(m.noise(p,150,4,.7),m.mul(r3,.35)),.36,.52,0,1)); k=m.mul(k,m.rng(uvz,.12,.45)); c=m.mix(k,c,(.72,.73,.70))
    b=m.pbr(Base_Color=c,Roughness=m.rng(r2,0,1,.20,.38) if wet else .5,Specular_IOR_Level=.55,Coat_Weight=.35*wet,Coat_Roughness=.08); t=m.n('BsdfTranslucent',{'Color':m.mix(.5,c,(.10,.20,.02))}); mx=m.n('MixShader',{0:.30,1:b.outputs[0],2:t.outputs[0]}); m.t.links.new(mx.outputs[0],m.out.inputs['Surface']); return m.m
def clump(name,mat,size=.06,n=44,h=(.018,.036),w=.0021,seed=1,seg=5):
    r=np.random.default_rng(seed); V=[];F=[]
    for i in range(n):
        x0,y0=r.uniform(-size/2,size/2,2); a=r.uniform(0,6.283); hh=r.uniform(*h); ww=w*r.uniform(.75,1.25); lean=r.uniform(.15,1.0); tw=r.normal(0,.5); b=len(V)
        for k in range(seg+1):
            t=k/seg; d=lean*hh*t**1.8*.85; z=hh*(t-.18*lean*t*t); an=a+tw*t; wd=ww*(1-t**2.6)*.5+.00008; cx,cy=x0+math.cos(a)*d,y0+math.sin(a)*d; sx,sy=-math.sin(an)*wd,math.cos(an)*wd; fold=.35*wd; V+=[(cx+sx,cy+sy,z+fold),(cx,cy,z),(cx-sx,cy-sy,z+fold)]
        for k in range(seg): q=b+3*k; F+=[(q,q+1,q+4,q+3),(q+1,q+2,q+5,q+4)]
    return mesh_obj(name,V,F,mat)
def lawn(center,near=2.6,far=11,mat=None,seed=2,skip=None):
    r=np.random.default_rng(seed); cx,cy=center
    A=[clump('cl%d'%i,mat,seed=10+i) for i in range(4)]; s1=.050
    g=np.arange(-near,near,s1); X,Y=np.meshgrid(g,g); X=X.ravel()+r.uniform(-.5,.5,X.size)*s1; Y=Y.ravel()+r.uniform(-.5,.5,Y.size)*s1; k=np.hypot(X,Y)<near; X,Y=X[k]+cx,Y[k]+cy; which=r.integers(0,4,len(X))
    for i in range(4): q=which==i; n=q.sum(); scatter('grass%d'%i,A[i],np.c_[X[q],Y[q],np.zeros(n)],rot=np.c_[r.normal(0,.08,(n,2)),r.uniform(0,6.283,n)],scale=r.uniform(.8,1.25,n),var=r.random((n,3)))
    B=[clump('cb%d'%i,mat,size=.24,n=210,h=(.020,.040),w=.0042,seed=30+i,seg=3) for i in range(3)]; s2=.17; g=np.arange(-far,far,s2); X,Y=np.meshgrid(g,g); X=X.ravel()+r.uniform(-.5,.5,X.size)*s2; Y=Y.ravel()+r.uniform(-.5,.5,Y.size)*s2; d=np.hypot(X,Y); k=(d<far)&(d>near-.12); X,Y=X[k]+cx,Y[k]+cy; which=r.integers(0,3,len(X))
    for i in range(3): q=which==i; n=q.sum(); scatter('gfar%d'%i,B[i],np.c_[X[q],Y[q],np.zeros(n)],rot=np.c_[r.normal(0,.06,(n,2)),r.uniform(0,6.283,n)],scale=r.uniform(.85,1.2,n),var=r.random((n,3)))
    so=M('soil'); p=so.pos(); so.pbr(Base_Color=so.mix(so.noise(p,30,6,.7),(.010,.009,.006),(.030,.034,.014)),Roughness=.35); tri_=mesh_obj('soil',[(cx-far,cy-far,.0015),(cx+far,cy-far,.0015),(cx+far,cy+far,.0015),(cx-far,cy+far,.0015)],[(0,1,2,3)],so.m,False)
def water():
    m=M('water'); g=m.n('BsdfGlass',{'Color':(1,1,1),'Roughness':0,'IOR':1.333}); tr=m.n('BsdfTransparent',{'Color':(.92,.95,.95)}); lp=m.n('LightPath'); mx=m.n('MixShader',{0:lp.outputs['Is Shadow Ray'],1:g.outputs[0],2:tr.outputs[0]}); m.t.links.new(mx.outputs[0],m.out.inputs['Surface']); return m.m
def football(here,R=.11,wet=True,drops=2600,wm=None,seed=4):
    import bmesh
    me=bpy.data.meshes.new('ball'); nu,nv=256,128; V=[];UV=[];F=[]
    for j in range(nv+1):
        th=math.pi*j/nv
        for i in range(nu+1): ph=2*math.pi*i/nu; V.append((R*math.sin(th)*math.cos(ph),R*math.sin(th)*math.sin(ph),R*math.cos(th))); UV.append((i/nu,1-j/nv))
    for j in range(nv):
        for i in range(nu): a=j*(nu+1)+i; F.append((a,a+nu+1,a+nu+2,a+1))
    m=M('leather')
    def img(f,srgb): im=bpy.data.images.load(os.path.join(here,f)); im.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; x=m.t.nodes.new('ShaderNodeTexImage'); x.image=im; x.interpolation='Cubic'; return x
    uv=m.co('UV'); c=img('soccer_c.webp',True); m.put(c.inputs[0],uv); nm=img('soccer_nm.png',False); m.put(nm.inputs[0],uv); ro=img('soccer_r.png',False); m.put(ro.inputs[0],uv); o=m.co(); d1=m.noise(o,14,7,.7); d2=m.noise(o,60,5,.65)
    nx=m.t.nodes.new('ShaderNodeNormalMap'); nx.inputs['Strength'].default_value=1.4; m.put(nx.inputs['Color'],nm.outputs[0]); col=m.mix(.93,(0,0,0),c.outputs[0]); mud=m.rng(m.add(d1,m.mul(d2,.35)),.70,.92,0,.75); col=m.mix(mud,col,(.045,.032,.016)); film_=m.rng(m.noise(o,9,5,.6),.35,.6)
    bp=m.bump(m.add(m.voro(o,900,'SMOOTH_F1'),m.mul(d2,1.2)),.00025,.6,nx.outputs[0]); m.pbr(Base_Color=col,Roughness=m.mixf(film_,.42,.20),Specular_IOR_Level=.5,Coat_Weight=m.mul(film_,.8) if wet else 0,Coat_Roughness=.04,Coat_IOR=1.33,Normal=bp)
    ob=mesh_obj('football',V,F,m.m,True,uv=UV)
    if drops:
        r=np.random.default_rng(seed); wm=wm or water(); nd=drops; z=r.uniform(-.75,1,nd); a=r.uniform(0,6.283,nd); q=np.sqrt(1-z*z); N=np.c_[q*np.cos(a),q*np.sin(a),z]; sz=np.clip(r.lognormal(-.15,.62,nd),.25,4.2)*.00105
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1); src=bpy.context.object; src.scale=(1,1,.62); bpy.ops.object.transform_apply(scale=True); src.data.shade_smooth(); src.data.materials.append(wm); rot=np.array([Vector(n).to_track_quat('Z','Y').to_euler() for n in N]); rot[:,2]+=0; dr=scatter('beads',src,N*(R+sz[:,None]*.18),rot=rot,scale=sz); dr.parent=ob
    return ob
