# a closed cloth-bound book: one-piece case with joints and a rounded spine, text block, endbands, ribbon
import os,sys
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_vera/lib.py')).read(),'lib','exec')); exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_vera/export.py')).read(),'export','exec'))
sc=reset(1100,800,48)
def arc(cx,cz,rx,rz,a0,a1,n): return [(cx+rx*math.cos(a),cz+rz*math.sin(a)) for a in np.linspace(a0,a1,n)]
def smoothp(P,n):
    out=[]; m=len(P)
    for i in range(m-1):
        p0,p1,p2,p3=[np.array(P[max(0,min(m-1,i+k))]) for k in (-1,0,1,2)]
        for t in np.linspace(0,1,n,endpoint=False): out.append(tuple(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)))
    return out+[P[-1]]
def book(W=13.,H=17.5,T=3.2,tb=.28,sq=.34,name='book'):
    """spine at x=0 side, lying flat, height along y; returns case, block, bands"""
    f=W; c=.075
    low=[(1.25,0)]+smoothp([(1.05,.0),(.86,.045),(.66,.125),(.46,.06),(.30,.02),(.10,.10)],4); sp=smoothp([(.10,.10),(-.20,.30),(-.44,.72),(-.55,T/2),(-.44,T-.72),(-.20,T-.30),(.10,T-.10)],6)[1:]
    top=[(x,T-z) for x,z in low[::-1]][1:]
    cor=lambda x,z,a:arc(x,z,c,c,a,a+math.pi/2,5)
    outer=[(x,0) for x in np.linspace(f-c,1.6,14)]+low+sp+top+[(x,T) for x in np.linspace(1.6,f-c,14)]+cor(f-c,T-c,0)[::-1]+cor(f-c,T-tb+c,-math.pi/2)[::-1]
    inner=[(x,T-tb) for x in np.linspace(f-c-.3,.5,12)]+smoothp([(.36,T-tb-.01),(.02,T-.42),(-.26,T-.80),(-.36,T/2),(-.26,.80),(.02,.42),(.36,tb+.01)],5)+[(x,tb) for x in np.linspace(.5,f-c-.3,12)]
    pts=outer+inner+cor(f-c,tb-c,0)[::-1]+cor(f-c,c,-math.pi/2)[::-1][:-1]
    # drop duplicates
    q=[pts[0]]
    for p in pts[1:]:
        if math.dist(p,q[-1])>1e-3: q.append(p)
    if math.dist(q[0],q[-1])<1e-3: q.pop()
    pts=q; ys=[-H/2+c*(1-math.cos(a)) for a in np.linspace(0,math.pi/2,4)]; n=len(pts); ys=[-H/2+k for k in (0,.02,.05,.10,.35,1.)]+list(np.linspace(-H/2+2,H/2-2,12))+[H/2-k for k in (1.,.35,.10,.05,.02,0)]
    # end rounding: shrink the profile towards its own medial line near the ends
    P=np.array(pts); N_=np.zeros_like(P); d1=np.roll(P,-1,0)-P; d1/=np.linalg.norm(d1,axis=1,keepdims=True); nn=np.stack([d1[:,1],-d1[:,0]],1); N_=nn+np.roll(nn,1,0); N_/=np.linalg.norm(N_,axis=1,keepdims=True)+1e-9
    k_=int(np.argmin(np.hypot(P[:,0]+.55,P[:,1]-T/2))); print('SPINE u mid',float(np.sum(np.linalg.norm(np.diff(P[:k_+1],axis=0),axis=1))),'peri',float(np.sum(np.linalg.norm(np.roll(P,-1,0)-P,axis=1))))
    A=.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]); N_*=(-1 if A>0 else 1)  # inward
    peri=np.concatenate([[0],np.cumsum(np.linalg.norm(np.roll(P,-1,0)-P,axis=1))])
    V=[];F=[];UV=[]
    for y in ys:
        e=min(y+H/2,H/2-y); k=max(0.,1-e/.10); off=.07*(1-math.sqrt(max(0.,1-k*k))); Q=P+N_*off; V+=[(float(a),y,float(b)) for a,b in Q]
    m=len(ys)
    for j in range(m-1):
        for i in range(n): k=(i+1)%n; F.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i)); u0,u1=peri[i],peri[i+1]; UV.append([(u0,ys[j]),(u1,ys[j]),(u1,ys[j+1]),(u0,ys[j+1])])
    tri=tessellate_polygon([[Vector((p[0],p[1],0)) for p in pts]])
    for j,fl in ((0,0),(m-1,1)):
        for t in tri: q=t if fl else t[::-1]; F.append(tuple(j*n+i for i in q)); UV.append([(pts[i][0],pts[i][1]) for i in q])
    def mk(nm,V,F,UV,mat,ang=40):
        me=bpy.data.meshes.new(nm); me.from_pydata(V,[],F); uv=me.uv_layers.new(name='uv'); uv.data.foreach_set('uv',np.array([c for f in UV for p in f for c in p],np.float32)); me.materials.append(mat); me.validate(); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new(nm,me)); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang)); return o
    case=mk(name+'_case',V,F,UV,MC)
    # text block: rounded back, hollow fore edge, faces kept apart so that the edges stay crisp
    zz=np.linspace(tb+.004,T-tb-.004,15); mid=T/2; hh=(T-2*tb)/2; bx=lambda z:.34-.42*(1-((z-mid)/hh)**2); fx=lambda z:W-sq-.22*(1-((z-mid)/hh)**2); y0,y1=-H/2+sq,H/2-sq; V=[];F=[];UV=[]
    def grid(fn,nu,nv,uvf):
        b=len(V)
        for j in range(nv+1):
            for i in range(nu+1): V.append(fn(i/nu,j/nv))
        for j in range(nv):
            for i in range(nu): q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]; F.append(tuple(b+a+c_*(nu+1) for a,c_ in q)); UV.append([uvf(a/nu,c_/nv) for a,c_ in q])
    zt=lambda v:tb+.004+(T-2*tb-.008)*v
    grid(lambda u,v:(fx(zt(v)),y0+(y1-y0)*u,zt(v)),20,14,lambda u,v:((y1-y0)*u,zt(v)))
    for yy in (y0,y1): grid(lambda u,v:(bx(zt(v))+(fx(zt(v))-bx(zt(v)))*u,yy,zt(v)),16,14,lambda u,v:(W*u+30,zt(v)))
    block=mk(name+'_block',V,F,UV,MP,10)
    bands=[]
    for sg in (-1,1):
        V=[];F=[];UV=[]; r=.10; pth=[(bx(z)-.02,z) for z in np.linspace(tb+.05,T-tb-.05,40)]
        yb=sg*(H/2-sq+.05)
        def ring(i,j,n=10): a=2*math.pi*j/n; x,z=pth[i]; return (x+r*math.cos(a)*.9,yb+r*math.sin(a),z)
        for i in range(40):
            for j in range(10): V.append(ring(i,j))
        for i in range(39):
            for j in range(10): k=(j+1)%10; F.append((i*10+j,i*10+k,(i+1)*10+k,(i+1)*10+j)); UV.append([(j/10,pth[i][1])]*2+[(j/10,pth[i+1][1])]*2)
        bands.append(mk(name+'_band',V,F,UV,MB))
    return case,block,bands
def ribbon(path,w=.62,th=.03,name='ribbon',cut=.45,twist=0.,across=(1.,0,0)):
    S=smoothp(path,14); S=np.array(S); V=[];F=[];UV=[]; L=0
    n=len(S); acc=[0.]
    for i in range(1,n): acc.append(acc[-1]+float(np.linalg.norm(S[i]-S[i-1])))
    for i in range(n):
        t=S[min(n-1,i+1)]-S[max(0,i-1)]; t/=np.linalg.norm(t); side=np.array(across,float); side-=t*(side@t); side/=np.linalg.norm(side); a=twist*math.sin(acc[i]*.9); side=side*math.cos(a)+np.cross(t,side)*math.sin(a); nr=np.cross(side,t); nr/=np.linalg.norm(nr)
        for j in range(9):
            s=(j/8-.5); c=S[i]+side*s*w+t*((abs(s)*2-1)*-cut if i==n-1 else 0)
            V.append(tuple(c+nr*th/2)); 
        for j in range(9):
            s=(j/8-.5); c=S[i]+side*s*w+t*((abs(s)*2-1)*-cut if i==n-1 else 0); V.append(tuple(c-nr*th/2))
    for i in range(n-1):
        for j in range(8):
            a=i*18+j; b=(i+1)*18+j; uv=[(acc[i],j/8*w),(acc[i],(j+1)/8*w),(acc[i+1],(j+1)/8*w),(acc[i+1],j/8*w)]; F.append((a,a+1,b+1,b)); UV.append(uv); F.append((a+9,b+9,b+10,a+10)); UV.append([uv[0],uv[3],uv[2],uv[1]])
        for j in (0,8): a=i*18+j; b=(i+1)*18+j; F.append((a,b,b+9,a+9)); UV.append([(acc[i],0)]*4)
    for j in range(8): a=(n-1)*18+j; F.append((a,a+1,a+10,a+9)); UV.append([(acc[-1],0)]*4)
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); uv=me.uv_layers.new(name='uv'); uv.data.foreach_set('uv',np.array([c for f in UV for p in f for c in p],np.float32)); me.materials.append(MR); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new(name,me)); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(50)); return o
MC=mat_cloth(CLOTH[0],'cloth',uvname='uv'); MP=mat_plain('pages',(.80,.735,.60),.9); MB=mat_plain('band',srgb('#e9e2cf'),.7); MR=mat_plain('ribbon',srgb('#2ab4e8'),.45); MS=mat_plain('steel',(.62,.64,.67),.22,1.)
IDS={'cloth':0,'pages':1,'steel':2,'band':3,'ribbon':4}
if __name__=='__main__':
    T=3.2; case,block,bands=book(T=T); obs=[case,block]+bands
    # centre the book on the turntable, spine to the back
    for o in obs: o.rotation_euler=(0,0,-math.pi/2); o.location=(0,6.3,0)
    rb=ribbon([(-4.6,-3.,1.85),(-4.6,-5.7,1.84),(-4.6,-6.5,1.74),(-4.6,-6.98,1.05),(-4.62,-7.2,.30),(-4.68,-7.55,.05),(-4.9,-8.5,.035),(-5.3,-9.7,.05),(-5.5,-10.5,.03)],w=.72,twist=.10); 
    bpy.context.view_layer.update()
    # rod and foot
    bpy.ops.mesh.primitive_cylinder_add(radius=.20,depth=4.6,location=(0,0,T+2.3),vertices=48); rod=bpy.context.object; rod.data.materials.append(MS); bpy.ops.object.shade_smooth_by_angle(angle=.6)
    m=48; prof=[(0,.20),(.60,.20),(.655,.185),(.68,.15),(.68,.03),(.665,.0)]; V=[(r*math.cos(2*math.pi*i/m),r*math.sin(2*math.pi*i/m),T+z) for r,z in prof for i in range(m)]; F=[(j*m+i,(j+1)*m+i,(j+1)*m+(i+1)%m,j*m+(i+1)%m) for j in range(len(prof)-1) for i in range(m)]; me=bpy.data.meshes.new('foot'); me.from_pydata(V,[],F); me.materials.append(MS); ft=link(bpy.data.objects.new('foot',me)); bpy.ops.object.select_all(action='DESELECT'); ft.select_set(True); bpy.context.view_layer.objects.active=ft; bpy.ops.object.shade_smooth_by_angle(angle=.8)
    for o in (rod,ft): o.data.uv_layers.new(name='uv') if not o.data.uv_layers else None
    bpy.context.view_layer.update(); D=os.environ.get('DST',OUT); export(obs+[rb,rod,ft],D+'/book.bin',IDS)
    if os.environ.get('LOOK','1')=='1':
        fl=mat_plain('fl',srgb('#8fb0cc'),.55,0,.35); bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.data.materials.append(fl)
        area((-34,-34,36),(0,0,4),(24,24),30000,(1.,.95,.88)); area((40,-26,16),(0,0,4),(20,30),6000,(.86,.93,1.)); area((0,0,60),(0,0,0),(70,60),16000,(.95,.98,1.))
        camera((-16,-44,18),(0,-1,2.),fov=24); render(OUT+'/book_a.png'); camera((-26,30,14),(0,1,2.),fov=26); render(OUT+'/book_b.png')
