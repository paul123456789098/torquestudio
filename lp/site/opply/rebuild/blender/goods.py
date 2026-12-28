from oplib import *
def carton(w=1.5,h=2.15,d=.55,name='carton'):
    """tuck-top board box: slightly bowed panels, crease lines, raw board edge at the tuck"""
    n=28; v=[];f=[];uv=[]
    bow=.012
    def face(ax,sgn):
        base=len(v); nu=nv=n
        for j in range(nv+1):
            for i in range(nu+1):
                a=i/nu*2-1; b=j/nv*2-1; k=(1-a*a)**.7*(1-b*b)**.7*bow
                if ax=='y': v.append((a*w/2*(1 if sgn<0 else -1),sgn*(d/2+k),b*h/2+h/2))
                if ax=='x': v.append((sgn*(w/2+k*.4),a*d/2*sgn,b*h/2+h/2))
                if ax=='z': v.append((a*w/2,b*d/2*(1 if sgn>0 else -1),(h if sgn>0 else 0)+(k*.25*sgn if sgn>0 else 0)))
        for j in range(nv):
            for i in range(nu):
                q=base+j*(nu+1)+i; f.append((q,q+1,q+nu+2,q+nu+1)); uv.extend([(i/nu,j/nv),((i+1)/nu,j/nv),((i+1)/nu,(j+1)/nv),(i/nu,(j+1)/nv)])
    face('y',-1);face('y',1);face('x',1);face('x',-1);face('z',1);face('z',-1)
    o=mesh_obj(name,v,f,uv)
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004); bm.to_mesh(o.data); bm.free()
    md=o.modifiers.new('b','BEVEL'); md.width=.011; md.segments=3; md.limit_method='ANGLE'; md.angle_limit=math.radians(50)
    for p in o.data.polygons: p.use_smooth=True
    # tuck flap: thin board line at the top front
    fl=rbox(name+'_flap',(w-.10,.006,.10),.002,None,(0,-d/2+.004,h-.045)); 
    return o,fl
def bar(w=.77,l=1.66,t=.115,name='bar',seed=0):
    """chocolate bar in a thin board box: crisp folds, slightly bowed top, tucked end flap facing the shopper.
    uv: top face v .0778..1, front end v .00556...0667, other walls plain colour"""
    v=[];f=[];uv=[]; nx,ny=14,26
    def grid(P,U,nu,nv):
        base=len(v)
        for j in range(nv+1):
            for i in range(nu+1): v.append(P(i/nu,j/nv))
        for j in range(nv):
            for i in range(nu):
                q=base+j*(nu+1)+i; f.append((q,q+1,q+nu+2,q+nu+1)); uv.extend([U(i/nu,j/nv),U((i+1)/nu,j/nv),U((i+1)/nu,(j+1)/nv),U(i/nu,(j+1)/nv)])
    bow=lambda a,b:.0045*(1-(2*a-1)**2)**.8*(1-(2*b-1)**2)**.8+.0010*noise.noise(Vector((a*5+seed,b*9,1)))*min(1,8*min(a,1-a,b,1-b))
    plain=lambda a,b:(.5,.0025)
    T=lambda a,b:(a,.0778+b*.9222); E=lambda a,b:(a,.00556+b*.06111)
    grid(lambda a,b:((a-.5)*w,(b-.5)*l,t+bow(a,b)),T,nx,ny)
    grid(lambda a,b:((a-.5)*w,(.5-b)*l,0),plain,nx,ny)
    grid(lambda a,b:((a-.5)*w,-l/2,b*t),E,nx,2); grid(lambda a,b:((.5-a)*w,l/2,b*t),plain,nx,2)
    grid(lambda a,b:(w/2,(a-.5)*l,b*t),plain,ny,2); grid(lambda a,b:(-w/2,(.5-a)*l,b*t),plain,ny,2)
    o=mesh_obj(name,v,f,uv); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0003); bm.to_mesh(o.data); bm.free()
    sel(o); md=o.modifiers.new('b','BEVEL'); md.width=.0065; md.segments=3; md.limit_method='ANGLE'; md.angle_limit=math.radians(50); bpy.ops.object.modifier_apply(modifier='b')
    # the end flap sits a hair in front and leaves a thin dark slot under the lid of the box
    m=0.010; x0=w/2-m; z0,z1=.010,t-.0125; y=-l/2-.0022; V=[];F=[];Q=[]; n=16
    for j in range(2):
        for i in range(n+1): V.append((-x0+2*x0*i/n,y-.0016*(1-(2*i/n-1)**2),z0 if j==0 else z1))
    for i in range(n): F.append((i,i+1,n+2+i,n+1+i)); Q+=[E(.5+V[k][0]/w,V[k][2]/t) for k in (i,i+1,n+2+i,n+1+i)]
    fl=mesh_obj('flap',V,F,Q); sel(fl); so=fl.modifiers.new('s','SOLIDIFY'); so.thickness=.0022; so.offset=-1; bpy.ops.object.modifier_apply(modifier='s'); bv=fl.modifiers.new('b','BEVEL'); bv.width=.0010; bv.segments=2; bpy.ops.object.modifier_apply(modifier='b')
    o=join([o,fl],name)
    for p in o.data.polygons: p.use_smooth=True
    return wnormals(o)
def nut(seed=0,n=48):
    """hazelnut kernel in skin"""
    v=[];f=[];uv=[]; nr=n//2
    for j in range(nr+1):
        t=math.pi*j/nr
        for i in range(n):
            a=2*math.pi*i/n; z=math.cos(t); r=math.sin(t); x=r*math.sin(a); y=-r*math.cos(a)
            zz=z*1.03+(.16*math.exp(-((1-z)/.10)) if z>0 else 0)-(.05 if z<-.9 else 0)
            k=1+.022*math.sin(a*9+3*noise.noise(Vector((x*2,y*2,z+seed))))*r+.05*noise.noise(Vector((x*1.6+seed*7,y*1.6,z*1.6)))
            v.append((x*k*.075,y*k*.072,zz*k*.074))
    for j in range(nr):
        for i in range(n):
            i2=(i+1)%n; f.append((j*n+i,(j+1)*n+i,(j+1)*n+i2,j*n+i2)); uv+=[(i/n,1-j/nr),(i/n,1-(j+1)/nr),((i+1)/n,1-(j+1)/nr),((i+1)/n,1-j/nr)]
    return mesh_obj('nut',v,f,uv)
