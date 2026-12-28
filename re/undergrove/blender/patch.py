# a periodic height-field patch with instanced matter lying on it, seen from +Z and rendered to maps (albedo, normal, sky visibility, three light directions, height)
from common import *
class Patch:
    def __init__(s,W,Ht,cs,seed=42):
        s.W,s.Ht,s.cs=W,Ht,cs; s.nx=int(round(W/cs)); s.ny=int(round(Ht/cs)); s.csx=W/s.nx; s.csy=Ht/s.ny; s.rng=np.random.default_rng(seed); s.seed=seed
        s.yy,s.xx=np.meshgrid((np.arange(s.ny)+.5)*s.csy-Ht/2,(np.arange(s.nx)+.5)*s.csx-W/2,indexing='ij'); s.H=np.zeros((s.ny,s.nx)); s.inst=[]; s.colls=[]; s.M={}; s.V=[];s.F=[];s.C=[];s.off=0
    def fbm(s,sx,sy,oct,seed,gain=.55,ridged=False,wx=0,wy=0):
        """periodic in x and y; sx, sy = feature size in mm along x and y"""
        a=(s.xx+wx)/s.W*2*np.pi; b=(s.yy+wy)/s.Ht*2*np.pi; rx=s.W/sx/(2*np.pi); ry=s.Ht/sy/(2*np.pi)
        c1=np.stack([np.cos(a)*rx,np.sin(a)*rx,np.cos(b)*ry],-1).reshape(-1,3); c2=np.stack([np.sin(b)*ry,np.cos(a)*rx+9.1,np.sin(a)*rx+4.2],-1).reshape(-1,3)
        c3=c1+np.sin(b).reshape(-1,1)*ry*np.array([[.31,.27,.9]]); c4=c2+np.cos(b).reshape(-1,1)*ry*np.array([[.9,.21,.33]])
        return ((fbm3(c3,1,oct,gain,2.03,seed,ridged)+fbm3(c4,1,oct,gain,2.03,seed+50,ridged))*.5).reshape(s.ny,s.nx)
    def at(s,x,y,H=None): H=s.H if H is None else H; return H[(np.floor((y+s.Ht/2)/s.csy).astype(int))%s.ny,(np.floor((x+s.W/2)/s.csx).astype(int))%s.nx]
    @staticmethod
    def variants(n,sub,kind,seed):
        out=[]
        for i in range(n):
            v,f=ico(sub); r=np.random.default_rng(seed+i); sc_=r.uniform(.72,1.15,3)
            if kind=='clod':
                rad=1+.42*fbm3(v,1.3,4,.6,2.1,seed+i*3)+.26*fbm3(v,5.5,4,.62,2.1,seed+i*3+1)+.12*fbm3(v,17,2,.6,2.1,seed+i*3+2)-.10*np.clip(fbm3(v,8,3,.55,2,seed+i+90,ridged=True),0,1)
            elif kind=='pebble': rad=1+.22*fbm3(v,.9,2,.5,2,seed+i)+.018*fbm3(v,4,4,.5,2,seed+i+7)
            else:
                pl=r.normal(size=(9,3)); pl/=np.linalg.norm(pl,axis=1,keepdims=True); h=r.uniform(.62,.95,9); d=v@pl.T; rad=np.minimum(np.min(np.where(d>.05,h/np.maximum(d,.05),9),axis=1),1.12)*(1+.05*fbm3(v,3,2,.5,2,seed+i))
            out.append((v*rad[:,None]*sc_,f))
        return out
    def coll(s,vs,name):
        c=bpy.data.collections.new(name)
        for i,(v,f) in enumerate(vs): o=mesh_obj(f'{name}_{i:02d}',v,f); bpy.context.scene.collection.objects.unlink(o); c.objects.link(o)
        s.colls.append((c,len(vs))); return len(s.colls)-1
    def place(s,ci,n,r0,r1,pw,emb,col,cv,cavity=0,update=True,flat=1.0,where=None):
        rng=s.rng; mg=8 if r1>1 else 5 if r1>.4 else 1.5; u=rng.random(n); r=np.sort((r0**(1-pw)+u*(r1**(1-pw)-r0**(1-pw)))**(1/(1-pw)))[::-1]
        x=rng.uniform(-s.W/2,s.W/2,n); y=rng.uniform(-s.Ht/2,s.Ht/2,n); z=np.empty(n)
        for k in range(cavity):
            x2=rng.uniform(-s.W/2,s.W/2,n); y2=rng.uniform(-s.Ht/2,s.Ht/2,n); m=s.at(x2,y2)<s.at(x,y); x=np.where(m,x2,x); y=np.where(m,y2,y)
        if where is not None:
            keep=rng.random(n)<s.at(x,y,where); x,y,r,z=x[keep],y[keep],r[keep],z[keep]; n=len(x)
        if update:
            for i in range(n):
                nn=int(np.ceil(r[i]/s.csx))+1; ix=int(np.floor((x[i]+s.W/2)/s.csx)); iy=int(np.floor((y[i]+s.Ht/2)/s.csy)); I=np.arange(iy-nn,iy+nn+1); J=np.arange(ix-nn,ix+nn+1)
                d2=((J+.5)*s.csx-s.W/2-x[i])[None,:]**2+((I+.5)*s.csy-s.Ht/2-y[i])[:,None]**2; w=np.ix_(I%s.ny,J%s.nx); S=s.H[w]; ins=d2<r[i]**2
                base=np.percentile(S[ins],62) if ins.any() else S.mean(); zz=base+r[i]*flat*rng.uniform(*emb); z[i]=zz; s.H[w]=np.where(ins,np.maximum(S,zz+np.sqrt(np.maximum(r[i]**2-d2,0))*.86*flat),S)
        else: z=s.at(x,y)+r*rng.uniform(emb[0],emb[1],n)
        c=np.asarray(col,np.float32)[rng.integers(0,len(col),n)]; c=np.clip(c*(1+cv*rng.normal(size=(n,1)))*(1+.06*rng.normal(size=(n,3))),.002,1); eul=rng.uniform(0,6.283,(n,3)); vi=rng.integers(0,s.colls[ci][1],n); pos=np.stack([x,y,z],1)
        PP,SS,EE,CC,VV=[pos],[r],[eul],[c],[vi]
        for sx in(-1,0,1):
            for sy in(-1,0,1):
                if sx or sy:
                    q=pos+np.array([sx*s.W,sy*s.Ht,0]); m=(np.abs(q[:,0])<s.W/2+r+mg)&(np.abs(q[:,1])<s.Ht/2+r+mg)
                    if m.any(): PP.append(q[m]);SS.append(r[m]);EE.append(eul[m]);CC.append(c[m]);VV.append(vi[m])
        SS=np.concatenate(SS); s.inst.append((ci,np.concatenate(PP),np.stack([SS]*3,1),np.concatenate(EE),np.concatenate(CC),np.concatenate(VV))); log('placed',n,round(float(r.min()),3),round(float(r.max()),3))
    def tube(s,path,rad,col,sides=7,wrap=True):
        path=np.asarray(path,np.float32); t=np.gradient(path,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; a=np.cross(t,[0,0,1.]); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(t,a)
        th=np.arange(sides)/sides*2*np.pi; v=((np.cos(th)[None,:,None]*a[:,None]+np.sin(th)[None,:,None]*b[:,None])*np.asarray(rad)[:,None,None]+path[:,None]).reshape(-1,3); m=len(path)
        I,J=np.meshgrid(np.arange(m-1),np.arange(sides),indexing='ij'); I=I.ravel();J=J.ravel();J2=(J+1)%sides; f=np.stack([I*sides+J,I*sides+J2,(I+1)*sides+J2,(I+1)*sides+J],1)
        for sx in(-1,0,1):
            for sy in(-1,0,1):
                q=v+np.array([sx*s.W,sy*s.Ht,0])
                if ((np.abs(q[:,0])<s.W/2+3)&(np.abs(q[:,1])<s.Ht/2+3)).any(): s.V.append(q);s.F.append(f+s.off);s.C.append(np.tile(np.asarray(col,np.float32),(len(v),1)));s.off+=len(v)
    def crawl(s,n,L,rads,ps,cols,ang=-np.pi/2,spread=.8,turn=.10,lift=(-.8,1.2),sink=.35):
        rng=s.rng; Hs=s.H.copy(); k9=np.ones(9)/9
        for i in range(n):
            L_=rng.uniform(*L); st=.22; m=max(8,int(L_/st)); a=rng.normal(ang,spread); x,y=rng.uniform(-s.W/2,s.W/2),rng.uniform(-s.Ht/2,s.Ht/2); r0=rng.choice(rads,p=ps); pts=[]; da=0
            for k in range(m): da=da*.86+rng.normal()*turn; a+=da*.5+(ang-a)*.012; x+=np.cos(a)*st; y+=np.sin(a)*st; pts.append((x,y,0))
            p=np.array(pts); z=s.at(p[:,0],p[:,1],Hs); env=np.maximum.reduce([np.roll(z,q) for q in(-3,-2,-1,0,1,2,3)]); p[:,2]=np.convolve(np.pad(env,4,'edge'),k9,'valid')+r0*rng.uniform(*lift)-(rng.random()<sink)*.25
            s.tube(p,r0*np.linspace(1,.45,m)*(1+.12*np.sin(np.arange(m)*.9+rng.random()*6)),np.array(cols[rng.integers(0,len(cols))])*rng.uniform(.8,1.15))
    def mat(s,name,kind,noise=(1.7,.62,1.45)):
        m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); df=N.new('ShaderNodeBsdfDiffuse')
        at=N.new('ShaderNodeAttribute'); at.attribute_name='c'; at.attribute_type='INSTANCER' if kind=='inst' else 'GEOMETRY'; tc=N.new('ShaderNodeNewGeometry')
        nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=noise[0]; nz.inputs['Detail'].default_value=7; nz.inputs['Roughness'].default_value=.7; L.new(tc.outputs['Position'],nz.inputs['Vector'])
        mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=noise[1]; mr.inputs['To Max'].default_value=noise[2]; L.new(nz.outputs['Fac'],mr.inputs['Value'])
        mx=N.new('ShaderNodeVectorMath'); mx.operation='SCALE'; L.new(at.outputs['Vector'],mx.inputs[0]); L.new(mr.outputs[0],mx.inputs['Scale'])
        nm=N.new('ShaderNodeVectorMath'); nm.operation='MULTIPLY_ADD'; nm.inputs[1].default_value=(.5,.5,.5); nm.inputs[2].default_value=(.5,.5,.5); L.new(tc.outputs['Normal'],nm.inputs[0])
        sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Position'],sx.inputs[0]); hz=N.new('ShaderNodeMapRange'); hz.inputs['From Min'].default_value=-4; hz.inputs['From Max'].default_value=8; L.new(sx.outputs['Z'],hz.inputs['Value'])
        s.M[name]=dict(m=m,out=out,em=em,df=df,alb=mx.outputs[0],nrm=nm.outputs[0],hgt=hz.outputs[0]); return m
    def build(s,H0,basecol,mb_noise=(1.7,.62,1.45),over=1.25,base_sub=1):
        """basecol: (ny,nx,3) or a triple"""
        mi=s.mat('inst','inst'); mb=s.mat('base','geo',mb_noise)
        for k,(ci,pos,sca,eul,col,vi) in enumerate(s.inst): gn(s.colls[ci][0],pos,sca,eul,col,vi,f'pts{k}',mi)
        nx=int(s.nx*over); ny=int(s.ny*over); ax=(np.arange(nx)-(nx-1)/2)*s.csx; ay=(np.arange(ny)-(ny-1)/2)*s.csy; X,Y=np.meshgrid(ax,ay,indexing='ij'); Z=s.at(X,Y,H0)
        o=mesh_obj('base',np.stack([X,Y,Z],-1).reshape(-1,3),grid(nx,ny),mat=mb); c=np.tile(np.array([basecol],np.float32),(nx*ny,1)) if np.ndim(basecol)==1 else np.stack([s.at(X,Y,basecol[...,k]) for k in range(3)],-1).reshape(-1,3); attr(o,'c',c,'FLOAT_VECTOR')
        if s.V: r=mesh_obj('tubes',np.concatenate(s.V),np.concatenate(s.F),mat=mb); attr(r,'c',np.concatenate(s.C),'FLOAT_VECTOR')
        log('built')
    def passes(s,name,res,spp,only,gray=.32):
        sc=bpy.context.scene; cam_ortho(s.W,s.Ht,res); sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=3; bg=sc.world.node_tree.nodes['Background']
        def mode(kind):
            for d in s.M.values():
                L=d['m'].node_tree.links
                for l in list(d['out'].inputs['Surface'].links)+list(d['em'].inputs['Color'].links): L.remove(l)
                if kind in('alb','nrm','hgt'): L.new(d[kind],d['em'].inputs['Color']); L.new(d['em'].outputs[0],d['out'].inputs['Surface'])
                else: d['df'].inputs['Color'].default_value=(gray,gray,gray,1); L.new(d['df'].outputs[0],d['out'].inputs['Surface'])
        if 'alb' in only: mode('alb'); render(f'{O}/{name}_alb.png',max(16,spp//3),depth='16')
        if 'nrm' in only: mode('nrm'); render(f'{O}/{name}_nrm.png',max(16,spp//3),depth='16')
        if 'hgt' in only: mode('hgt'); render(f'{O}/{name}_hgt.png',max(16,spp//4),depth='16')
        if 'sky' in only: mode('lit'); bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=1; render(f'{O}/{name}_sky.png',spp,depth='16'); bg.inputs[1].default_value=0
        if 'dir' in only: mode('lit'); [sun((-.70,.52,.49),math.pi,5,(1,0,0)),sun((0,.87,.49),math.pi,5,(0,1,0)),sun((.70,.52,.49),math.pi,5,(0,0,1))]; render(f'{O}/{name}_dir.png',spp,depth='16')
def gn(coll,pos,sca,eul,col,vi,name,mat):
    me=bpy.data.meshes.new(name); me.vertices.add(len(pos)); me.vertices.foreach_set('co',pos.astype(np.float32).ravel()); o=link(bpy.data.objects.new(name,me))
    attr(o,'s',sca,'FLOAT_VECTOR'); attr(o,'e',eul,'FLOAT_VECTOR'); attr(o,'c',col,'FLOAT_VECTOR'); attr(o,'vi',vi,'INT')
    ng=bpy.data.node_groups.new(name,'GeometryNodeTree'); ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    N=ng.nodes; L=ng.links; gi=N.new('NodeGroupInput'); go=N.new('NodeGroupOutput'); ip=N.new('GeometryNodeInstanceOnPoints'); ci=N.new('GeometryNodeCollectionInfo'); ci.inputs['Collection'].default_value=coll; ci.inputs['Separate Children'].default_value=True; ci.inputs['Reset Children'].default_value=True
    def na(n,t): a=N.new('GeometryNodeInputNamedAttribute'); a.data_type=t; a.inputs['Name'].default_value=n; return a.outputs['Attribute']
    m2p=N.new('GeometryNodeMeshToPoints'); L.new(gi.outputs[0],m2p.inputs[0]); L.new(m2p.outputs[0],ip.inputs['Points']); L.new(ci.outputs[0],ip.inputs['Instance']); ip.inputs['Pick Instance'].default_value=True
    L.new(na('vi','INT'),ip.inputs['Instance Index']); L.new(na('s','FLOAT_VECTOR'),ip.inputs['Scale']); e2r=N.new('FunctionNodeEulerToRotation'); L.new(na('e','FLOAT_VECTOR'),e2r.inputs[0]); L.new(e2r.outputs[0],ip.inputs['Rotation'])
    L.new(ip.outputs[0],go.inputs[0]); md=o.modifiers.new('gn','NODES'); md.node_group=ng
    for ob in coll.objects: ob.data.materials.clear(); ob.data.materials.append(mat)
    return o
