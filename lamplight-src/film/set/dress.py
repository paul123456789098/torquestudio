# what I bring to the street: the light sign with bulbs, the stone foot of the machine, rain on the metal
import json,math,random,os,sys
import numpy as np, bpy
from mathutils import Vector,Matrix
import kit; from kit import Geo,N,MAT
import mats
HERE=os.path.dirname(os.path.abspath(__file__))
def pmat(name,col,rough=.4,metal=0,coat=0,**k):
    s=N(name); s.bs(col=col,rough=rough,metal=metal,coat=coat); return s.m
def scan(name,colf,norf,scale=1.0,tint=(1,1,1),rough=.6,wet=.35,metal=0,strength=1.0,bright=1.0):
    """box projected scan in object space"""
    s=N(name); tc=s.n('TexCoord'); mp=s.n('Mapping'); s.l(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(scale,)*3
    def t(f,nc=False):
        q=s.n('TexImage',projection='BOX',projection_blend=.25); q.image=mats.img(f,nc); s.l(mp.outputs[0],q.inputs[0]); return q.outputs[0]
    c=t(colf); mx=s.n('Mix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=1; s.l(c,mx.inputs[6]); mx.inputs[7].default_value=(*[v*bright for v in tint],1)
    b=s.b; s.l(mx.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if norf: n=s.n('NormalMap'); s.l(t(norf,True),n.inputs['Color']); n.inputs['Strength'].default_value=strength; s.l(n.outputs[0],b.inputs['Normal'])
    b.inputs['Coat Weight'].default_value=wet; b.inputs['Coat IOR'].default_value=1.33; b.inputs['Coat Roughness'].default_value=.10; return s.m
def contours(ch,em):
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f=contours.f=getattr(contours,'f',None) or TTFont(os.path.join(kit.T,'fonts','kanit-700.ttf')); u=f['head'].unitsPerEm; gs=f.getGlyphSet(); g=f.getBestCmap()[ord(ch)]; p=DecomposingRecordingPen(gs); gs[g].draw(p); L=[]; cur=None
    for op,a in p.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op=='qCurveTo':
            pts=[cur[-1]]+list(a); q=[]
            for i in range(1,len(pts)-1): c=pts[i]; e=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2); s0=cur[-1]; [cur.append(((1-t)**2*s0[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*s0[1]+2*t*(1-t)*c[1]+t*t*e[1])) for t in (.2,.4,.6,.8,1)]
        elif op=='curveTo':
            s0=cur[-1]; [cur.append(tuple((1-t)**3*s0[k]+3*t*(1-t)**2*a[0][k]+3*t*t*(1-t)*a[1][k]+t**3*a[2][k] for k in(0,1))) for t in (.17,.33,.5,.67,.83,1)]
        elif op in('closePath','endPath'):
            if len(cur)>1 and math.dist(cur[0],cur[-1])<1e-6: cur.pop()
            L.append([(x/u*em,y/u*em) for x,y in cur])
    return L,f['hmtx'][g][0]/u*em
def sign(center,normal,z0,align='C',L=60,leading=1.60,depth=.17):
    """center: xy of the middle, normal: xy towards the reader"""
    D=json.load(open(os.path.join(HERE,'sign.json'))); n=Vector((normal[0],normal[1],0)).normalized(); x=Vector((-n.y,n.x,0)); M=Matrix.Identity(4)
    for i in range(3): M[i][0]=x[i]; M[i][1]=-n[i]; M[i][2]=(0,0,1)[i]; M[i][3]=(center[0],center[1],0)[i]
    s=N('sign_white'); p=s.n('TexCoord').outputs['Object']; q=s.noise(3.2,6,.6,vec=p); r=s.noise(40,3,.6,vec=p); s.bs(col=s.mix(s.maprange(q,.52,.72,0,.8),(.80,.74,.64),(.42,.33,.24)),rough=s.fmix(r,.22,.42),nor=s.bump(r,.001,.3)); kit._M['sign_white']=s.m
    s=N('sign_gold'); p=s.n('TexCoord').outputs['Object']; q=s.noise(3.2,6,.6,vec=p); r=s.noise(40,3,.6,vec=p); s.bs(col=s.mix(s.maprange(q,.52,.72,0,.8),(.86,.50,.055),(.40,.20,.04)),rough=s.fmix(r,.22,.42),nor=s.bump(r,.001,.3)); kit._M['sign_gold']=s.m
    kit._M['sign_steel']=pmat('sign_steel',(.34,.35,.36),.38,1); kit._M['sign_side']=pmat('sign_side',(.045,.042,.040),.45,.3); kit._M['sign_sock']=pmat('sign_sock',(.03,.03,.03),.4)
    out=[]; W=max(D['a']['w'],D['b']['w']); lev={'a':z0+leading,'b':z0}
    for k in 'ab':
        d=D[k]; w=d['w']; x0=-w/2 if align=='C' else -W/2; X=x0; g=Geo(); b=Geo(); m='sign_white' if k=='a' else 'sign_gold'
        for ch in d['txt']:
            C,adv=contours(ch,d['em'])
            if C:
                cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='2D'; cu.fill_mode='FRONT'
                for lp in C:
                    sp=cu.splines.new('POLY'); sp.points.add(len(lp)-1); sp.use_cyclic_u=True
                    for pt,(a,c) in zip(sp.points,lp): pt.co=(a,c,0,1)
                o=bpy.data.objects.new('c',cu); bpy.context.scene.collection.objects.link(o); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
                g.add([(X+v.co.x,0,lev[k]+v.co.y) for v in me.vertices],[tuple(f.vertices) for f in me.polygons],m)
                for lp in C:
                    n_=len(lp); nr=[]
                    for i in range(n_):
                        a,c,e=Vector(lp[i-1]),Vector(lp[i]),Vector(lp[(i+1)%n_]); d1=(c-a).normalized(); d2=(e-c).normalized(); r1=Vector((d1.y,-d1.x)); r2=Vector((d2.y,-d2.x)); q=(r1+r2); q=q/max(.35,q.length_squared/2) if q.length>1e-6 else r1; nr.append(q)
                    t=.010; P=[(X+a,lev[k]+c) for a,c in lp]; Q=[(X+a+nr[i].x*t,lev[k]+c+nr[i].y*t) for i,(a,c) in enumerate(lp)]
                    vs=[(a,.004,c) for a,c in P]+[(a,-depth,c) for a,c in P]+[(a,-depth,c) for a,c in Q]+[(a,0,c) for a,c in Q]; f1=[];f2=[]
                    for i in range(n_): j=(i+1)%n_; f1+=[(i,j,n_+j,n_+i),(n_+i,n_+j,2*n_+j,2*n_+i)]; f2.append((2*n_+i,2*n_+j,3*n_+j,3*n_+i))
                    g.add(vs,f1,'sign_side'); g.add(vs,f2,m)
            X+=adv
        for i,(bx,bz,_) in enumerate(d['bulbs']):
            g.push(Matrix.Translation((x0+bx,0,lev[k]+bz))@Matrix.Rotation(math.pi/2,4,'X')); g.lathe([(.021,0),(.021,.012),(.015,.018),(.015,.050)],'sign_sock',10); g.pop()
        o=g.done('sign_'+k,0); o.matrix_world=M; out.append(o)
        # bulbs: one mesh, the number of each one is kept
        bm=bpy.data.meshes.new('bulbs_'+k); import bmesh; B=bmesh.new(); lay=B.faces.layers.int.new('bulb')
        for i,(bx,bz,_) in enumerate(d['bulbs']):
            r=bmesh.ops.create_uvsphere(B,u_segments=12,v_segments=8,radius=.031,matrix=Matrix.Translation((x0+bx,-.082,lev[k]+bz)))
            for f in {f for v in r['verts'] for f in v.link_faces}: f[lay]=i; f.smooth=True
        B.to_mesh(bm); B.free(); q=N('bulb_'+k); q.bs(col=(.9,.8,.7),rough=.1,emit=(1,.64,.30) if k=='a' else (1,.60,.24),es=L); bm.materials.append(q.m); ob=bpy.data.objects.new('bulbs_'+k,bm); bpy.context.scene.collection.objects.link(ob); ob.matrix_world=M; ob.lightgroup='sign'; out.append(ob)
    # the frame that carries it, ropes to the houses
    g=Geo(); a=W/2+.35; zt=lev['a']+1.36; zb=z0-.42; tube=lambda P,r=.021: g.tube(P,r,'sign_steel',10)
    for z in(zb,zt): tube([(-a,.08,z),(a,.08,z)]); tube([(-a,.30,z),(a,.30,z)]); 
    for z in(z0+.10,z0+1.02,lev['a']+.10,lev['a']+1.02): tube([(-a,.05,z),(a,.05,z)],.014)
    m_=12
    for i in range(m_+1):
        X=-a+2*a*i/m_; tube([(X,.08,zb),(X,.08,zt)],.017)
        for z in(zb,zt): tube([(X,.08,z),(X,.30,z)],.012); 
        if i<m_:
            X2=X+2*a/m_
            for z in(zb,zt): tube([(X,.08,z),(X2,.30,z)],.010)
    for s_ in(-1,1):
        for z,dz in((zt,.9),(zb,.35)): g.tube([(s_*a,.19,z),(s_*(a+6),.19,z+dz+.55)],.006,'sign_steel',6)
    # feed cable with a belly
    P=[(-a-6+12*i/24*.5,.34,zt+.9-1.1*math.sin(math.pi*i/24)*(1-i/48)) for i in range(25)]; g.tube(P,.011,'sign_sock',8)
    o=g.done('sign_frame',0); o.matrix_world=M; out.append(o); return out
def foot(loc,r=1.02,h=.46):
    """two worn stone steps with an iron ring for the machine"""
    kit._M['foot_stone']=scan('foot_stone','textures__shared__tiling__concrete_smooth_02__concrete_smooth_02_diff','textures__shared__tiling__concrete_smooth_02__concrete_smooth_02_ddna',.55,(.62,.56,.48),.55,.55)
    random.seed(4); g=Geo(); oc=lambda R,n=8,a0=math.pi/8:[(R*math.cos(a0+2*math.pi*i/n),R*math.sin(a0+2*math.pi*i/n)) for i in range(n)]
    def ring(R0,R1,z0,z1,n=8):
        """stones of one step, with joints and rounded edges"""
        for i in range(n):
            a0=2*math.pi*i/n+.006/R0*1.2; a1=2*math.pi*(i+1)/n-.006/R0*1.2; k=7; P=[]
            dz=random.uniform(-.003,.003)
            prof=[(R0,z0),(R0,z1-.030),(R0-.006,z1-.013),(R0-.016,z1-.004),(R0-.032,z1),(R1,z1)]
            vs=[]; fs=[]
            for j in range(k+1):
                a=a0+(a1-a0)*j/k
                for r_,z in prof: vs.append((r_*math.cos(a),r_*math.sin(a),z+dz))
            m=len(prof)
            for j in range(k):
                for q in range(m-1): fs.append((j*m+q,(j+1)*m+q,(j+1)*m+q+1,j*m+q+1))
            g.add(vs,fs,'foot_stone',None,True); g.add(vs[:m]+[(vs[0][0]*.6,vs[0][1]*.6,z0)],[tuple(range(m+1))[::-1]],'foot_stone'); g.add(vs[-m:]+[(vs[-1][0]*.6,vs[-1][1]*.6,z0)],[tuple(range(m+1))],'foot_stone')
    ring(r,r*.70,-.02,h*.42,10); ring(r*.76,r*.30,h*.42-.004,h,8); g.lathe([(r*.34,h-.01),(r*.34,h+.001)],'foot_stone',48)
    o=g.done('foot',0); o.location=loc; return o
def drops(objs,n=6000,seed=1,r=(.0012,.0042),up=.15,scale=1.0):
    """rain on the machine: flat beads on whatever looks up or stands"""
    import bmesh; rnd=random.Random(seed); rng=np.random.default_rng(seed); me=bpy.data.meshes.new('bead'); B=bmesh.new(); bmesh.ops.create_uvsphere(B,u_segments=12,v_segments=8,radius=1); bmesh.ops.scale(B,vec=(1,1,.55),verts=B.verts); [setattr(f,'smooth',True) for f in B.faces]; B.to_mesh(me); B.free()
    s=N('water_bead'); b=s.b; b.inputs['Base Color'].default_value=(1,1,1,1); b.inputs['Roughness'].default_value=0; b.inputs['IOR'].default_value=1.33; b.inputs['Transmission Weight'].default_value=1; me.materials.append(s.m)
    T=[];A=[]
    for o in objs:
        m=o.data; m.calc_loop_triangles(); k=len(m.loop_triangles); vi=np.empty(k*3,np.int32); m.loop_triangles.foreach_get('vertices',vi); v=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',v); v=v.reshape(-1,3); R=np.array(o.matrix_world); v=v@R[:3,:3].T+R[:3,3]; t=v[vi.reshape(-1,3)]; T.append(t)
    T=np.concatenate(T); c=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); ar=np.linalg.norm(c,axis=1)/2; nr=c/np.maximum(1e-12,2*ar[:,None]); w=ar*np.clip(nr[:,2]*1.2+up+.25,0,1.3); w/=w.sum(); i=rng.choice(len(T),n,p=w); u=rng.random((n,2)); f=u.sum(1)>1; u[f]=1-u[f]; P=T[i,0]+(T[i,1]-T[i,0])*u[:,:1]+(T[i,2]-T[i,0])*u[:,1:]; Nn=nr[i]
    C=bpy.data.collections.new('beads'); 
    # one mesh with all beads (instances cost more than triangles here)
    bv=np.array([q.co for q in me.vertices]); bf=[tuple(p.vertices) for p in me.polygons]; rr=(r[0]+(r[1]-r[0])*rng.random(n)**3)*scale; V=np.empty((n*len(bv),3),np.float32)
    for j in range(n):
        z=Nn[j]; a=np.array([1,0,0]) if abs(z[0])<.9 else np.array([0,1,0]); x=np.cross(a,z); x/=np.linalg.norm(x); y=np.cross(z,x); sx=1+.35*rng.random(); V[j*len(bv):(j+1)*len(bv)]=P[j]+rr[j]*(bv[:,:1]*x*sx+bv[:,1:2]*y+bv[:,2:]*z*.9)
    F=[tuple(q+j*len(bv) for q in f) for j in range(n) for f in bf]; M2=bpy.data.meshes.new('beads'); M2.from_pydata(V.tolist(),[],F); M2.polygons.foreach_set('use_smooth',np.ones(len(M2.polygons),bool)); M2.materials.append(s.m); ob=bpy.data.objects.new('beads',M2); bpy.context.scene.collection.objects.link(ob); return ob
