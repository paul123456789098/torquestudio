# Undergrove: a 57.4 mm square of damp garden soil, seen straight on, tileable, rendered to relightable maps
import sys,os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove'))
from common import *
RES=int(os.environ.get('RES','3072')); SPP=int(os.environ.get('SPP','96')); Q=float(os.environ.get('Q','1'))
P=57.4; rng=np.random.default_rng(42); sc=reset(); raw(sc)
G=574; cs=P/G; yy,xx=np.meshgrid((np.arange(G)+.5)*cs-P/2,(np.arange(G)+.5)*cs-P/2,indexing='ij')
def per_fbm(k,oct,seed,gain=.55):
    # periodic noise through a 4-D torus projected to two 3-D lookups
    a=xx/P*2*np.pi; b=yy/P*2*np.pi; r=k/(2*np.pi); c1=np.stack([np.cos(a)*r,np.sin(a)*r,np.cos(b)*r],-1).reshape(-1,3); c2=np.stack([np.sin(b)*r,np.cos(b)*r+9.1,np.sin(a)*r+4.2],-1).reshape(-1,3)
    return ((fbm3(c1,1,oct,gain,2.03,seed)+fbm3(c2,1,oct,gain,2.03,seed+50))*.5).reshape(G,G)
H=2.2*per_fbm(5,4,1)+.9*per_fbm(14,3,2); H0=H.copy(); log('base')
def variants(n,sub,kind,seed):
    out=[]
    for i in range(n):
        v,f=ico(sub); r=np.random.default_rng(seed+i); s=r.uniform(.72,1.15,3); d=v.copy()
        if kind=='clod':
            n1=fbm3(v,1.3,4,.6,2.1,seed+i*3); n2=fbm3(v,5.5,4,.62,2.1,seed+i*3+1); n3=fbm3(v,17,2,.6,2.1,seed+i*3+2); rad=1+.42*n1+.26*n2+.12*n3
            crumb=np.clip(fbm3(v,8,3,.55,2,seed+i+90,ridged=True),0,1); rad-=.10*crumb
        elif kind=='pebble':
            n1=fbm3(v,.9,2,.5,2,seed+i); n2=fbm3(v,4,4,.5,2,seed+i+7); rad=1+.22*n1+.018*n2
        else:
            pl=r.normal(size=(9,3)); pl/=np.linalg.norm(pl,axis=1,keepdims=True); h=r.uniform(.62,.95,9); dots=v@pl.T; rad=np.min(np.where(dots>.05,h/np.maximum(dots,.05),9),axis=1); rad=np.minimum(rad,1.12)*(1+.05*fbm3(v,3,2,.5,2,seed+i))
        d=v*rad[:,None]*s; out.append((d,f))
    return out
inst=[]  # (coll index, pos, scale, euler, color, rough)
colls=[]
def add_coll(vs,name):
    c=bpy.data.collections.new(name); 
    for i,(v,f) in enumerate(vs):
        o=mesh_obj(f'{name}_{i:02d}',v,f); bpy.context.scene.collection.objects.unlink(o); c.objects.link(o)
    colls.append(c); return len(colls)-1
def win(x,y,r):
    n=int(np.ceil(r/cs))+1; ix=int(np.floor((x+P/2)/cs)); iy=int(np.floor((y+P/2)/cs)); I=np.arange(iy-n,iy+n+1); J=np.arange(ix-n,ix+n+1)
    dy=(I+.5)*cs-P/2-y; dx=(J+.5)*cs-P/2-x; return np.ix_(I%G,J%G),dx[None,:]**2+dy[:,None]**2
def place(ci,nv,n,r0,r1,pw,emb,col,cv,rough,cavity=0,update=True,flat=1.0):
    mg=8 if r1>1 else 5 if r1>.4 else 1.5
    u=rng.random(n); r=(r0**(1-pw)+u*(r1**(1-pw)-r0**(1-pw)))**(1/(1-pw)); r=np.sort(r)[::-1]
    x=rng.uniform(-P/2,P/2,n); y=rng.uniform(-P/2,P/2,n); z=np.empty(n)
    if cavity:
        for k in range(cavity):
            x2=rng.uniform(-P/2,P/2,n); y2=rng.uniform(-P/2,P/2,n); h=lambda a,b:H[(np.floor((b+P/2)/cs).astype(int))%G,(np.floor((a+P/2)/cs).astype(int))%G]
            m=h(x2,y2)<h(x,y); x=np.where(m,x2,x); y=np.where(m,y2,y)
    if update:
        for i in range(n):
            w,d2=win(x[i],y[i],r[i]); s=H[w]; ins=d2<r[i]**2
            base=np.percentile(s[ins],62) if ins.any() else s.mean(); zz=base+r[i]*flat*rng.uniform(*emb); z[i]=zz
            top=zz+np.sqrt(np.maximum(r[i]**2-d2,0))*.86*flat; H[w]=np.where(ins,np.maximum(s,top),s)
    else: z=H[(np.floor((y+P/2)/cs).astype(int))%G,(np.floor((x+P/2)/cs).astype(int))%G]+r*rng.uniform(emb[0],emb[1],n)
    c=np.asarray(col,np.float32)[rng.integers(0,len(col),n)]; c=c*(1+cv*rng.normal(size=(n,1)))*(1+.06*rng.normal(size=(n,3)))
    rg=np.full(n,rough)+rng.normal(size=n)*.05
    eul=rng.uniform(0,6.283,(n,3)); sca=np.stack([r,r,r],1)
    vi=rng.integers(0,nv,n); pos=np.stack([x,y,z],1)
    # wrap copies
    P0=[pos];S0=[sca];E0=[eul];C0=[c];R0=[rg];V0=[vi]
    for sx in(-1,0,1):
        for sy in(-1,0,1):
            if sx==0 and sy==0: continue
            q=pos+np.array([sx*P,sy*P,0]); m=(np.abs(q[:,0])<P/2+r+mg)&(np.abs(q[:,1])<P/2+r+mg)
            if m.any(): P0.append(q[m]);S0.append(sca[m]);E0.append(eul[m]);C0.append(c[m]);R0.append(rg[m]);V0.append(vi[m])
    inst.append((ci,np.concatenate(P0),np.concatenate(S0),np.concatenate(E0),np.clip(np.concatenate(C0),0.002,1),np.concatenate(R0),np.concatenate(V0)))
    log('placed',n,'r',round(r.min(),3),round(r.max(),3))
hum=[(.050,.030,.017),(.040,.024,.014),(.062,.038,.021),(.034,.021,.013),(.075,.045,.025)]
clay=[(.105,.060,.031),(.085,.047,.024),(.13,.078,.042)]
quartz=[(.26,.21,.155),(.18,.14,.095),(.36,.31,.24),(.16,.10,.056),(.11,.066,.036)]
cp=add_coll(variants(8,5,'pebble',300),'peb'); cc=add_coll(variants(18,5 if RES>1500 else 4,'clod',100),'clod'); cm=add_coll(variants(12,4 if RES>1500 else 3,'clod',160),'cl2'); cg=add_coll(variants(16,2,'grain',500),'gr'); fl=[(v*np.array([1,.55,.16]),f) for v,f in variants(8,3,'clod',700)]; cf=add_coll(fl,'flk')
place(cc,18,int(11*Q),3.4,6.2,2.0,(-.55,-.2),hum+clay,.08,.9)
place(cp,8,int(13*Q),1.1,3.4,1.6,(-.25,.2),[(.20,.17,.135),(.15,.125,.095),(.25,.225,.19),(.13,.092,.062)],.08,.62,flat=.9)
place(cc,18,int(330*Q),1.1,3.4,2.2,(-.3,.35),hum+hum+clay,.10,.9)
place(cm,12,int(4200*Q),.42,1.15,2.4,(-.25,.55),hum*3+clay,.14,.9)
place(cm,12,int(26000*Q),.16,.45,2.4,(-.1,.8),hum*3+clay*2,.18,.9)
place(cf,8,int(1500*Q),.35,1.5,2.2,(.0,.5),[(.045,.025,.013),(.030,.017,.009),(.066,.038,.020),(.10,.064,.033)],.15,.85,update=False)
place(cg,16,int(120000*Q),.045,.17,2.2,(-.2,.7),hum*7+clay*3+quartz,.2,.75,cavity=1,update=False)
place(cg,16,int(2300*Q),.10,.30,2.4,(.0,.7),quartz,.12,.42,update=False)
# instances through geometry nodes
def gn_instances(coll,pos,sca,eul,col,rough,vi,name,mat):
    o=mesh_obj(name,pos,np.zeros((0,3),np.int32)) if False else None
    me=bpy.data.meshes.new(name); me.vertices.add(len(pos)); me.vertices.foreach_set('co',pos.astype(np.float32).ravel()); o=link(bpy.data.objects.new(name,me))
    attr(o,'s',sca,'FLOAT_VECTOR'); attr(o,'e',eul,'FLOAT_VECTOR'); attr(o,'c',col,'FLOAT_VECTOR'); attr(o,'rg',rough); attr(o,'vi',vi,'INT')
    ng=bpy.data.node_groups.new(name,'GeometryNodeTree'); ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    N=ng.nodes; L=ng.links; gi=N.new('NodeGroupInput'); go=N.new('NodeGroupOutput'); ip=N.new('GeometryNodeInstanceOnPoints'); ci=N.new('GeometryNodeCollectionInfo')
    ci.inputs['Collection'].default_value=coll; ci.inputs['Separate Children'].default_value=True; ci.inputs['Reset Children'].default_value=True
    def na(n,t): a=N.new('GeometryNodeInputNamedAttribute'); a.data_type=t; a.inputs['Name'].default_value=n; return a.outputs['Attribute']
    m2p=N.new('GeometryNodeMeshToPoints'); L.new(gi.outputs[0],m2p.inputs[0]); L.new(m2p.outputs[0],ip.inputs['Points']); L.new(ci.outputs[0],ip.inputs['Instance']); ip.inputs['Pick Instance'].default_value=True
    L.new(na('vi','INT'),ip.inputs['Instance Index']); L.new(na('s','FLOAT_VECTOR'),ip.inputs['Scale'])
    e2r=N.new('FunctionNodeEulerToRotation'); L.new(na('e','FLOAT_VECTOR'),e2r.inputs[0]); L.new(e2r.outputs[0],ip.inputs['Rotation'])
    L.new(ip.outputs[0],go.inputs[0]); md=o.modifiers.new('gn','NODES'); md.node_group=ng
    for ob in coll.objects:
        ob.data.materials.clear(); ob.data.materials.append(mat)
    return o
M={}
def soilmat(name,kind):
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); df=N.new('ShaderNodeBsdfDiffuse')
    at=N.new('ShaderNodeAttribute'); at.attribute_name='c'; at.attribute_type='INSTANCER' if kind=='inst' else 'GEOMETRY'
    tc=N.new('ShaderNodeNewGeometry'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.7; nz.inputs['Detail'].default_value=7; nz.inputs['Roughness'].default_value=.7; L.new(tc.outputs['Position'],nz.inputs['Vector'])
    mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=.62; mr.inputs['To Max'].default_value=1.45; L.new(nz.outputs['Fac'],mr.inputs['Value'])
    mx=N.new('ShaderNodeVectorMath'); mx.operation='SCALE'; L.new(at.outputs['Vector'],mx.inputs[0]); L.new(mr.outputs[0],mx.inputs['Scale'])
    nm=N.new('ShaderNodeVectorMath'); nm.operation='MULTIPLY_ADD'; nm.inputs[1].default_value=(.5,.5,.5); nm.inputs[2].default_value=(.5,.5,.5); L.new(tc.outputs['Normal'],nm.inputs[0])
    sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Position'],sx.inputs[0]); hz=N.new('ShaderNodeMapRange'); hz.inputs['From Min'].default_value=-4; hz.inputs['From Max'].default_value=8; L.new(sx.outputs['Z'],hz.inputs['Value'])
    M[name]=dict(m=m,out=out,em=em,df=df,alb=mx.outputs[0],nrm=nm.outputs[0],hgt=hz.outputs[0]); return m
mi=soilmat('inst','inst'); mb=soilmat('base','geo')
for k,(ci,pos,sca,eul,col,rg,vi) in enumerate(inst): gn_instances(colls[ci] if k not in(3,) else colls[ci],pos,sca,eul,col,rg,vi,f'pts{k}',mi)
# base sheet, three tiles tall and wide so nothing shows at the borders
n=int(G*1.4); ext=P*1.4/2; ax=np.linspace(-ext,ext,n); X,Y=np.meshgrid(ax,ax,indexing='ij'); Hb=H0[(np.floor((Y+P/2)/cs).astype(int))%G,(np.floor((X+P/2)/cs).astype(int))%G]
base=mesh_obj('base',np.stack([X,Y,Hb-.05],-1).reshape(-1,3),grid(n,n),mat=mb); attr(base,'c',np.tile(np.array([[.036,.022,.013]],np.float32),(n*n,1)),'FLOAT_VECTOR')
# rootlets lying on the crumbs
def tube(path,rad,sides=7):
    path=np.asarray(path,np.float32); t=np.gradient(path,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; up=np.array([0,0,1.],np.float32); a=np.cross(t,up); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(t,a)
    th=np.arange(sides)/sides*2*np.pi; ring=(np.cos(th)[None,:,None]*a[:,None]+np.sin(th)[None,:,None]*b[:,None])*np.asarray(rad)[:,None,None]+path[:,None]; m=len(path)
    I,J=np.meshgrid(np.arange(m-1),np.arange(sides),indexing='ij'); I=I.ravel();J=J.ravel();J2=(J+1)%sides; return ring.reshape(-1,3),np.stack([I*sides+J,I*sides+J2,(I+1)*sides+J2,(I+1)*sides+J],1)
V=[];F=[];C=[];off=0
Hs=H.copy()
def hat(x,y): return Hs[(np.floor((y+P/2)/cs).astype(int))%G,(np.floor((x+P/2)/cs).astype(int))%G]
for i in range(int(150*Q)):
    L_=rng.uniform(4,26); st=.22; m=int(L_/st); a=rng.normal(-np.pi/2,.8); x,y=rng.uniform(-P/2,P/2,2); r0=rng.choice([.035,.05,.08,.13],p=[.4,.35,.18,.07]); pts=[]; da=0
    for k in range(m):
        da=da*.86+rng.normal()*.10; a+=da*.5+(-np.pi/2-a)*.012; x+=np.cos(a)*st; y+=np.sin(a)*st; pts.append((x,y,0))
    p=np.array(pts); z=hat(p[:,0],p[:,1]); k=np.ones(9)/9; z=np.convolve(np.pad(z,4,'edge'),k,'valid'); 
    env=np.maximum.reduce([np.roll(z,s) for s in(-3,-2,-1,0,1,2,3)]) if len(z)>7 else z; p[:,2]=np.convolve(np.pad(env,4,'edge'),k,'valid')+r0*rng.uniform(-.8,1.2)-(rng.random()<.35)*.25
    rad=r0*np.linspace(1,.45,m)*(1+.12*np.sin(np.arange(m)*.9+rng.random()*6)); v,f=tube(p,rad); col=np.array([(.40,.31,.20),(.30,.21,.12),(.50,.43,.32),(.22,.14,.08)][rng.integers(0,4)])*rng.uniform(.8,1.15)
    for sx in(-1,0,1):
        for sy in(-1,0,1):
            q=v+np.array([sx*P,sy*P,0]); 
            if ((np.abs(q[:,0])<P/2+3)&(np.abs(q[:,1])<P/2+3)).any(): V.append(q);F.append(f+off);C.append(np.tile(col,(len(v),1)));off+=len(v)
for i in range(int(58*Q)):
    L_=rng.uniform(1.6,6.5); m=max(6,int(L_/.25)); a=rng.uniform(0,6.28); x,y=rng.uniform(-P/2,P/2,2); t=np.linspace(0,1,m); p=np.stack([x+np.cos(a)*L_*t,y+np.sin(a)*L_*t+.12*np.sin(t*3+i),np.zeros(m)],1); r0=rng.uniform(.07,.24); z=hat(p[:,0],p[:,1]); p[:,2]=np.linspace(z[0]+r0*rng.uniform(-.5,1.5),z[-1]+r0*rng.uniform(-.5,1.5),m); p[:,2]=np.maximum(p[:,2],np.percentile(z,70)-.1)
    v,f=tube(p,r0*(1+.08*np.sin(np.arange(m)*2.1))); v[:,2]=p[:,2].mean()+(v[:,2]-p[:,2].mean())*.7; col=np.array([(.17,.11,.052),(.11,.066,.031),(.07,.040,.020)][rng.integers(0,3)])*rng.uniform(.8,1.2); V.append(v);F.append(f+off);C.append(np.tile(col,(len(v),1)));off+=len(v)
rt=mesh_obj('roots',np.concatenate(V),np.concatenate(F),mat=mb); attr(rt,'c',np.concatenate(C),'FLOAT_VECTOR'); log('rootlets')
np.save(O+'/soil_height.npy',H.astype(np.float32))
cam_ortho(P,P,RES)
def mode(kind):
    for d in M.values():
        L=d['m'].node_tree.links
        for l in list(d['out'].inputs['Surface'].links)+list(d['em'].inputs['Color'].links): L.remove(l)
        if kind in('alb','nrm','hgt'): L.new(d[kind],d['em'].inputs['Color']); L.new(d['em'].outputs[0],d['out'].inputs['Surface'])
        else: d['df'].inputs['Color'].default_value=(.32,.32,.32,1); L.new(d['df'].outputs[0],d['out'].inputs['Surface'])
bg=sc.world.node_tree.nodes['Background']; sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=3
only=os.environ.get('ONLY','alb,nrm,hgt,sky,dir').split(',')
if 'alb' in only: mode('alb'); render(f'{O}/soil_alb.png',max(16,SPP//3),depth='16')
if 'nrm' in only: mode('nrm'); render(f'{O}/soil_nrm.png',max(16,SPP//3),depth='16')
if 'hgt' in only: mode('hgt'); render(f'{O}/soil_hgt.png',max(16,SPP//4),depth='16')
if 'sky' in only: mode('lit'); bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=1; render(f'{O}/soil_sky.png',SPP,depth='16'); bg.inputs[1].default_value=0
if 'dir' in only:
    mode('lit'); ls=[sun((-.70,.52,.49),math.pi,5,(1,0,0)),sun((0,.87,.49),math.pi,5,(0,1,0)),sun((.70,.52,.49),math.pi,5,(0,0,1))]; render(f'{O}/soil_dir.png',SPP,depth='16')
log('done')
