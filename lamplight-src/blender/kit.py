# geometry and material kit for the Lamplight quarter (Blender 5.x, Cycles)
import bpy, math, random, os, sys, json
import numpy as np
from mathutils import Vector, Matrix
A=os.path.dirname(os.path.abspath(globals().get('__file__','') or bpy.path.abspath('//'))) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_lamplight')
T=os.path.join(A,'tex')
SQ=[]  # collected emissive bulbs etc.

# ---------------------------------------------------------------- mesh builder
class Geo:
    """Collects faces of many materials, then writes one mesh. Local space: x to the viewer's right along the facade, y into the wall, z up."""
    def __init__(s): s.V=[]; s.F=[]; s.M=[]; s.U=[]; s.S=[]; s.n=0; s.mats=[]; s.T=Matrix(); s.stack=[]
    def push(s,m): s.stack.append(s.T.copy()); s.T=s.T@m; return s
    def pop(s): s.T=s.stack.pop(); return s
    def mi(s,mat):
        if mat not in s.mats: s.mats.append(mat)
        return s.mats.index(mat)
    def add(s,vs,fs,mat,uvs=None,smooth=False):
        b=s.n; T=s.T
        for v in vs: s.V.append(tuple(T@Vector(v)))
        s.n+=len(vs); k=s.mi(mat)
        for i,f in enumerate(fs):
            s.F.append([b+j for j in f]); s.M.append(k); s.S.append(smooth)
            s.U.append(uvs[i] if uvs else None)
        return s
    def quad(s,a,b,c,d,mat,uv=None): return s.add([a,b,c,d],[(0,1,2,3)],mat,[uv] if uv else None)
    def box(s,x0,x1,y0,y1,z0,z1,mat,skip=''):
        v=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        F={'f':(2,3,7,6),'b':(0,1,5,4),'l':(3,0,4,7),'r':(1,2,6,5),'t':(4,5,6,7),'d':(3,2,1,0)}
        return s.add(v,[f for k,f in F.items() if k not in skip],mat)
    def wall(s,W,H,holes,mat,x0=0,z0=0,y=0,rev=.12,revmat=None):
        """front plane at y with rectangular holes [(x,z,w,h)], reveals go back by rev"""
        xs=sorted({x0,x0+W}|{h[0] for h in holes}|{h[0]+h[2] for h in holes}); zs=sorted({z0,z0+H}|{h[1] for h in holes}|{h[1]+h[3] for h in holes})
        for i in range(len(xs)-1):
            for j in range(len(zs)-1):
                cx=(xs[i]+xs[i+1])/2; cz=(zs[j]+zs[j+1])/2
                if any(h[0]<cx<h[0]+h[2] and h[1]<cz<h[1]+h[3] for h in holes): continue
                s.quad((xs[i],y,zs[j]),(xs[i+1],y,zs[j]),(xs[i+1],y,zs[j+1]),(xs[i],y,zs[j+1]),mat)
        rm=revmat or mat
        for q in holes:
            x,z,w,h=q[:4]; r=q[4] if len(q)>4 else rev; yb=y+r
            s.quad((x,y,z),(x,y,z+h),(x,yb,z+h),(x,yb,z),rm); s.quad((x+w,yb,z),(x+w,yb,z+h),(x+w,y,z+h),(x+w,y,z),rm)
            s.quad((x,y,z+h),(x+w,y,z+h),(x+w,yb,z+h),(x,yb,z+h),rm); s.quad((x,yb,z),(x+w,yb,z),(x+w,y,z),(x,y,z),rm)
        return s
    def lathe(s,prof,mat,seg=32,smooth=True,cap=True):
        n=len(prof); vs=[]; fs=[]
        for (r,z) in prof:
            for k in range(seg): a=2*math.pi*k/seg; vs.append((r*math.cos(a),r*math.sin(a),z))
        for i in range(n-1):
            for k in range(seg): k2=(k+1)%seg; fs.append((i*seg+k,i*seg+k2,(i+1)*seg+k2,(i+1)*seg+k))
        s.add(vs,fs,mat,None,smooth)
        if cap:
            if prof[-1][0]>1e-4: s.add([v for v in vs[-seg:]],[tuple(range(seg))],mat)
            if prof[0][0]>1e-4: s.add([v for v in vs[:seg]],[tuple(range(seg))[::-1]],mat)
        return s
    def sweep(s,prof,path,mat,closed=False,up=(0,0,1),smooth=True,cap=True,scale=None):
        """sweep a closed 2D profile [(a,b)] along a 3D path"""
        P=[Vector(p) for p in path]; m=len(prof); vs=[]; N=len(P); up=Vector(up)
        prevN=None
        for i,p in enumerate(P):
            if closed: t=(P[(i+1)%N]-P[i-1]).normalized()
            else: t=((P[min(i+1,N-1)]-P[max(i-1,0)])).normalized()
            if prevN is None:
                nrm=t.cross(up); 
                if nrm.length<1e-4: nrm=t.cross(Vector((1,0,0)))
                nrm.normalize()
            else:
                nrm=(prevN-t*prevN.dot(t)); nrm.normalize()
            prevN=nrm; bn=nrm.cross(t).normalized(); k=scale[i] if scale else 1
            for (a,b) in prof: vs.append(tuple(p+nrm*a*k+bn*b*k))
        fs=[]
        R=N if closed else N-1
        for i in range(R):
            i2=(i+1)%N
            for j in range(m): j2=(j+1)%m; fs.append((i*m+j,i*m+j2,i2*m+j2,i2*m+j))
        s.add(vs,fs,mat,None,smooth)
        if cap and not closed:
            s.add(vs[:m],[tuple(range(m))],mat); s.add(vs[-m:],[tuple(range(m))[::-1]],mat)
        return s
    def tube(s,path,r,mat,seg=10,closed=False,cap=True): 
        return s.sweep([(r*math.cos(2*math.pi*k/seg),r*math.sin(2*math.pi*k/seg)) for k in range(seg)],path,mat,closed,cap=cap)
    def extr(s,prof,x0,x1,mat,y=0):
        """moulding: profile [(out,z)] bottom to top, sticks out of plane y towards the viewer, runs along x"""
        n=len(prof); vs=[(x0,y-o,z) for o,z in prof]+[(x1,y-o,z) for o,z in prof]
        s.add(vs,[(i,i+n,i+1+n,i+1) for i in range(n-1)],mat)
        s.add([(x0,y,prof[0][1])]+[(x0,y-o,z) for o,z in prof]+[(x0,y,prof[-1][1])],[tuple(range(n+2))],mat)
        s.add([(x1,y,prof[0][1])]+[(x1,y-o,z) for o,z in prof]+[(x1,y,prof[-1][1])],[tuple(range(n+2))[::-1]],mat); return s
    def done(s,name,bevel=.004,seg=2,uv='box',coll=None):
        me=bpy.data.meshes.new(name); me.from_pydata(s.V,[],s.F)
        for m in s.mats: me.materials.append(MAT(m) if isinstance(m,str) else m)
        me.polygons.foreach_set('material_index',s.M); me.polygons.foreach_set('use_smooth',s.S)
        ul=me.uv_layers.new(name='UVMap'); buf=np.zeros(len(me.loops)*2,np.float32); li=0
        V=s.V
        for fi,f in enumerate(s.F):
            uv_=s.U[fi]
            if uv_:
                for (u,v) in uv_: buf[li*2]=u; buf[li*2+1]=v; li+=1
            else:
                p=me.polygons[fi].normal; ax,ay,az=abs(p.x),abs(p.y),abs(p.z)
                for vi in f:
                    x,y,z=V[vi]
                    if az>.75: u,v=x,y
                    else:
                        # run along the wall: horizontal tangent
                        L=math.hypot(p.x,p.y) or 1; u=(-p.y*x+p.x*y)/L; v=z
                    buf[li*2]=u; buf[li*2+1]=v; li+=1
        ul.data.foreach_set('uv',buf)
        o=bpy.data.objects.new(name,me); (coll or bpy.context.scene.collection).objects.link(o)
        if bevel:
            md=o.modifiers.new('bev','BEVEL'); md.width=bevel; md.segments=seg; md.limit_method='ANGLE'; md.angle_limit=math.radians(38); md.harden_normals=False
        return o

def text_mesh(body,font,size,depth,mat,bevel=.0,align='CENTER',name='txt',space=1.0,res=6):
    cu=bpy.data.curves.new(name,'FONT'); cu.body=body; cu.font=bpy.data.fonts.load(os.path.join(T,'fonts',font+'.ttf'),check_existing=True); cu.size=size; cu.extrude=depth/2; cu.bevel_depth=bevel; cu.bevel_resolution=2
    cu.align_x=align; cu.align_y='BOTTOM_BASELINE'; cu.space_character=space; cu.resolution_u=res
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o)
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    me.materials.clear(); me.materials.append(MAT(mat) if isinstance(mat,str) else mat)
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob); return ob
def place(o,T_,loc=(0,0,0),rx=90,rz=0):
    """text lies in XY: stand it up so that it reads from local -y"""
    o.matrix_world=T_@Matrix.Translation(loc)@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X'); return o

# ---------------------------------------------------------------- materials
_M={}
def MAT(name):
    if name in _M: return _M[name]
    m=DEFS[name.split('|')[0]](name,*[float(x) if x.replace('.','',1).replace('-','',1).isdigit() else x for x in name.split('|')[1:]]); _M[name]=m; return m
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.o=s.t.nodes['Material Output']
    def n(s,ty,**k):
        nd=s.t.nodes.new('ShaderNode'+ty)
        for a,v in k.items(): setattr(nd,a,v)
        return nd
    def l(s,a,b): s.t.links.new(a,b)
    def set(s,sock,v):
        if hasattr(v,'is_output') or isinstance(v,bpy.types.NodeSocket): s.l(v,sock)
        elif isinstance(v,(tuple,list)) and len(v)==3 and sock.type=='RGBA': sock.default_value=(*v,1)
        else: sock.default_value=v
    def bs(s,**k):
        nm=dict(col='Base Color',rough='Roughness',metal='Metallic',nor='Normal',coat='Coat Weight',coatr='Coat Roughness',spec='Specular IOR Level',ior='IOR',trans='Transmission Weight',emit='Emission Color',es='Emission Strength',sheen='Sheen Weight',alpha='Alpha',aniso='Anisotropic',sub='Subsurface Weight')
        for a,v in k.items(): s.set(s.b.inputs[nm[a]],v)
        return s
    def math(s,op,a,b=None,c=None,clamp=False):
        nd=s.n('Math',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is not None: s.set(nd.inputs[i],v)
        return nd.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        nd=s.n('Mix',data_type='RGBA',blend_type=mode); s.set(nd.inputs[0],f); s.set(nd.inputs[6],a); s.set(nd.inputs[7],b); return nd.outputs[2]
    def fmix(s,f,a,b):
        nd=s.n('Mix',data_type='FLOAT'); s.set(nd.inputs[0],f); s.set(nd.inputs[2],a); s.set(nd.inputs[3],b); return nd.outputs[0]
    def ramp(s,f,stops,interp='LINEAR'):
        nd=s.n('ValToRGB'); r=nd.color_ramp; r.interpolation=interp
        while len(r.elements)<len(stops): r.elements.new(.5)
        for e,(p,c) in zip(r.elements,stops): e.position=p; e.color=(*c,1) if isinstance(c,(tuple,list)) else (c,c,c,1)
        s.set(nd.inputs[0],f); return nd.outputs[0]
    def pos(s):
        if not hasattr(s,'_p'): s._p=s.n('NewGeometry').outputs['Position']
        return s._p
    def noise(s,scale,detail=4,rough=.55,vec=None,dist=0,out=0,stretch=None):
        nd=s.n('TexNoise'); nd.inputs['Scale'].default_value=scale; nd.inputs['Detail'].default_value=detail; nd.inputs['Roughness'].default_value=rough; nd.inputs['Distortion'].default_value=dist
        v=vec if vec is not None else s.pos()
        if stretch: mp=s.n('Mapping'); mp.inputs['Scale'].default_value=stretch; s.l(v,mp.inputs[0]); v=mp.outputs[0]
        s.l(v,nd.inputs['Vector']); return nd.outputs[out]
    def uv(s,sx=1,sy=1,ox=0,oy=0,rot=0):
        u=s.n('UVMap',uv_map='UVMap'); mp=s.n('Mapping'); mp.inputs['Scale'].default_value=(sx,sy,1); mp.inputs['Location'].default_value=(ox,oy,0); mp.inputs['Rotation'].default_value=(0,0,rot); s.l(u.outputs[0],mp.inputs[0]); return mp.outputs[0]
    def img(s,file,vec,cs='sRGB',ext='REPEAT',out=0):
        im=bpy.data.images.load(os.path.join(T,file),check_existing=True); im.colorspace_settings.name=cs
        nd=s.n('TexImage',extension=ext); nd.image=im; s.l(vec,nd.inputs[0]); return nd.outputs[out]
    def hsv(s,c,h=.5,sa=1,v=1):
        nd=s.n('HueSaturation'); s.set(nd.inputs['Hue'],h); s.set(nd.inputs['Saturation'],sa); s.set(nd.inputs['Value'],v); s.set(nd.inputs['Color'],c); return nd.outputs[0]
    def bump(s,h,dist,strength=1,nor=None):
        nd=s.n('Bump'); nd.inputs['Strength'].default_value=strength; nd.inputs['Distance'].default_value=dist; s.set(nd.inputs['Height'],h)
        if nor is not None: s.l(nor,nd.inputs['Normal'])
        return nd.outputs[0]
    def sep(s,v,i): nd=s.n('SeparateXYZ'); s.l(v,nd.inputs[0]); return nd.outputs[i]
    def maprange(s,v,a,b,c,d):
        nd=s.n('MapRange',clamp=True); s.set(nd.inputs[0],v)
        for i,x in enumerate((a,b,c,d)): s.set(nd.inputs[i+1],x)
        return nd.outputs[0]

def m_brick(name,tone='red',soot=.55,wet=.5,ghost=None):
    s=N(name); v=s.uv(1/4.05,1/4.2); c=s.img('brick_col.jpg',v); h=s.img('brick_h.jpg',v,'Non-Color'); r=s.img('brick_r.jpg',v,'Non-Color')
    if tone=='stock': c=s.mix(.62,s.hsv(c,.525,.62,1.12),(.50,.39,.22),'MULTIPLY') if False else s.hsv(c,.545,.60,1.18)
    elif tone=='dark': c=s.hsv(c,.495,.62,.52)
    elif tone=='plum': c=s.hsv(c,.488,.85,.72)
    big=s.noise(.35,5,.6); mid=s.noise(1.7,5,.6); st=s.noise(1.0,4,.6,stretch=(2.2,2.2,.12))
    k=s.math('MULTIPLY',s.maprange(big,.35,.7,0,1),s.maprange(st,.4,.7,.35,1),clamp=True)
    dirt=s.math('MULTIPLY',k,soot,clamp=True)
    c=s.mix(dirt,c,(.028,.022,.022))
    c=s.mix(s.maprange(mid,.3,.75,0,.32),c,(.30,.27,.25),'MULTIPLY')
    z=s.sep(s.pos(),2); damp=s.math('ADD',s.maprange(z,0,1.1,.75,0),s.maprange(st,.52,.72,0,wet),clamp=True)
    c=s.mix(damp,c,s.mix(1.0,c,(.42,.40,.40),'MULTIPLY'))
    if ghost: 
        pass
    ro=s.fmix(damp,s.math('MULTIPLY',r,.96),s.math('MULTIPLY',r,.42))
    n=s.bump(h,.011,1.0); n=s.bump(s.noise(60,3,.6),.0012,.5,n)
    s.bs(col=c,rough=ro,nor=n,spec=.45); return s.m
def m_whitebrick(name,r=.62,g=.57,b=.50,peel=.5,soot=.5):
    """old limewashed brick: paint over the courses, worn through in patches, rain streaks, soot"""
    s=N(name); v=s.uv(1/4.05,1/4.2); c0=s.img('brick_col.jpg',v); h=s.img('brick_h.jpg',v,'Non-Color')
    big=s.noise(.42,6,.62); mid=s.noise(2.6,7,.68,dist=.5); fine=s.noise(16,5,.7); st=s.noise(1.0,6,.62,stretch=(2.6,2.6,.10))
    lum=s.n('RGBToBW'); s.l(c0,lum.inputs[0])
    p=s.math('ADD',s.math('MULTIPLY',big,.55),s.math('ADD',s.math('MULTIPLY',mid,.40),s.math('MULTIPLY',fine,.16)))      # paint thickness
    cut=.395+.075*peel; gone=s.maprange(p,cut-.012,cut+.018,1,0); thin=s.maprange(p,cut,cut+.10,.55,0)
    pc=s.mix(1,(r,g,b),s.mix(.55,(1,1,1),s.hsv(c0,.5,.12,2.1)),'MULTIPLY'); pc=s.mix(s.maprange(s.noise(7,5,.6),.35,.7,0,.30),pc,(r*.70,g*.66,b*.60))
    c=s.mix(thin,pc,s.mix(1,c0,(1.15,1.05,1.0),'MULTIPLY')); c=s.mix(gone,c,s.hsv(c0,.5,.9,.85))
    d=s.math('MULTIPLY',s.maprange(st,.46,.70,0,1),soot,clamp=True); c=s.mix(d,c,(.050,.042,.040))
    z=s.sep(s.pos(),2); low=s.math('MULTIPLY',s.maprange(z,0,1.6,1,0),s.maprange(mid,.3,.6,.55,1.1),clamp=True); c=s.mix(s.math('MULTIPLY',low,.80),c,(.060,.052,.045))
    hh=s.math('SUBTRACT',s.math('MULTIPLY',h,s.fmix(gone,.62,1.0)),s.math('MULTIPLY',gone,.16)); n=s.bump(hh,.011,1.0); n=s.bump(fine,.0018,.6,n)
    s.bs(col=c,rough=s.fmix(low,.80,.45),nor=n,spec=.4); return s.m
def m_stone(name,r=.42,g=.37,b=.31,wet=.35):
    s=N(name); v=s.uv(.55,.55); t=s.img('sand_col.jpg',v); h=s.img('sand_h.jpg',v,'Non-Color')
    c=s.mix(1,s.hsv(t,.5,.35,1.25),(r*1.9,g*1.9,b*1.9),'MULTIPLY')
    st=s.noise(1.3,5,.62,stretch=(3,3,.16)); big=s.noise(.8,4,.6)
    d=s.math('MULTIPLY',s.maprange(st,.42,.70,0,1),s.maprange(big,.3,.65,.25,1),clamp=True); c=s.mix(s.math('MULTIPLY',d,.82),c,(.030,.026,.026))
    ao=s.n('AmbientOcclusion',samples=6); ao.inputs['Distance'].default_value=.18; c=s.mix(s.maprange(ao.outputs['AO'],.35,.95,.7,0),c,(.03,.026,.024))
    s.bs(col=c,rough=s.fmix(d,.78,.45),nor=s.bump(h,.006,.7),spec=.4); return s.m
def m_stucco(name,r=.5,g=.42,b=.34,age=.6):
    s=N(name); v=s.uv(.5,.5); t=s.img('plaster.jpg',v); g_=s.n('RGBToBW'); s.l(t,g_.inputs[0])
    c=s.mix(1,(r,g,b),s.mix(.75,(1,1,1),s.hsv(t,.5,.5,1.28)),'MULTIPLY')
    st=s.noise(.9,6,.62,stretch=(2.4,2.4,.10)); big=s.noise(.4,5,.62)
    d=s.math('MULTIPLY',s.maprange(st,.45,.72,0,1),age,clamp=True); c=s.mix(d,c,(.045,.036,.034))
    pe=s.maprange(s.noise(1.1,7,.66,dist=.6),.615,.63,0,1); pe=s.math('MULTIPLY',pe,s.maprange(big,.45,.6,0,1)); bv=s.uv(1/4.05,1/4.2)
    c=s.mix(pe,c,s.mix(1,s.img('brick_col.jpg',bv),(.75,.7,.7),'MULTIPLY'))
    z=s.sep(s.pos(),2); damp=s.maprange(z,0,1.3,.8,0); c=s.mix(damp,c,s.mix(1,c,(.4,.38,.38),'MULTIPLY'))
    hh=s.math('ADD',s.math('MULTIPLY',g_.outputs[0],.35),s.math('MULTIPLY',pe,-1.2))
    s.bs(col=c,rough=s.fmix(damp,.82,.4),nor=s.bump(hh,.008,.8),spec=.4); return s.m
def m_paint(name,r=.05,g=.06,b=.05,rough=.28,wear=.25,scale=1.0):
    """gloss paint on timber or iron: slight orange peel, chipped edges, grime in corners, rain on it"""
    s=N(name); v=s.uv(1.0*scale,1.0*scale); wn=s.img('wood_n.jpg',v,'Non-Color')
    c=(r,g,b); n1=s.noise(1.7,3,.5); c=s.mix(s.maprange(n1,.3,.7,0,.22),c,(r*.62,g*.62,b*.62))
    ao=s.n('AmbientOcclusion',samples=6); ao.inputs['Distance'].default_value=.06; c=s.mix(s.maprange(ao.outputs['AO'],.3,.9,.65,0),c,(.018,.014,.012))
    bv=s.n('Bevel',samples=4); bv.inputs['Radius'].default_value=.007; dp=s.n('VectorMath',operation='DOT_PRODUCT'); s.l(bv.outputs[0],dp.inputs[0]); s.l(s.n('NewGeometry').outputs['True Normal'],dp.inputs[1]); ed=s.math('MULTIPLY',s.maprange(dp.outputs['Value'],.985,.86,0,1),s.maprange(s.noise(22,5,.7),.42,.58,0,1),clamp=True); ed=s.math('MULTIPLY',ed,wear*2.4,clamp=True)
    c=s.mix(ed,c,(.20,.15,.11))
    drops=s.noise(140,2,.5); dr=s.maprange(drops,.60,.66,0,1)
    g_=s.n('RGBToBW'); s.l(wn,g_.inputs[0])
    n=s.bump(g_.outputs[0],.0010,.6); n=s.bump(s.noise(38,3,.5),.0007,.5,n); n=s.bump(dr,.0016,.55,n)
    s.bs(col=c,rough=s.fmix(dr,s.fmix(s.maprange(n1,.35,.7,0,1),rough,rough*1.22),.06),nor=n,spec=.5); return s.m
def m_enamel(name,r=.02,g=.05,b=.04,rough=.22):
    """old gloss enamel laid with a brush over boards; rain sits on it in separate drops"""
    s=N(name); uv=s.uv(); wn=s.img('wood_n.jpg',s.uv(1.3,1.3),'Non-Color')
    br=s.noise(1.0,4,.55,uv,stretch=(11,.9,1)); big=s.noise(1.3,3,.5); c=s.mix(s.maprange(br,.32,.68,0,.20),(r,g,b),(r*.60,g*.64,b*.62)); c=s.mix(s.maprange(big,.35,.70,0,.22),c,(r*1.35,g*1.18,b*1.10))
    ao=s.n('AmbientOcclusion',samples=6); ao.inputs['Distance'].default_value=.07; c=s.mix(s.maprange(ao.outputs['AO'],.3,.9,.62,0),c,(.018,.014,.012))
    bv=s.n('Bevel',samples=4); bv.inputs['Radius'].default_value=.006; dp=s.n('VectorMath',operation='DOT_PRODUCT'); s.l(bv.outputs[0],dp.inputs[0]); s.l(s.n('NewGeometry').outputs['True Normal'],dp.inputs[1]); ed=s.math('MULTIPLY',s.maprange(dp.outputs['Value'],.985,.86,0,1),s.maprange(s.noise(26,5,.7),.47,.60,0,.55),clamp=True); c=s.mix(ed,c,(.20,.15,.11))
    def drops(scale,lo,hi,share):
        v=s.n('TexVoronoi',voronoi_dimensions='2D',feature='F1'); v.inputs['Scale'].default_value=scale; s.l(uv,v.inputs['Vector']); q=v.outputs['Color']; rad=s.maprange(s.sep(q,0),0,1,lo,hi); t=s.math('DIVIDE',v.outputs['Distance'],rad); h=s.math('POWER',s.math('SUBTRACT',1,s.math('MULTIPLY',t,t),clamp=True),.5); on=s.math('GREATER_THAN',s.sep(q,1),1-share); return s.math('MULTIPLY',h,on)
    d1=drops(46,.12,.30,.30); d2=drops(118,.14,.30,.34); film=s.maprange(s.noise(1.0,3,.6,uv,stretch=(17,.55,1)),.56,.66,0,1)
    g_=s.n('RGBToBW'); s.l(wn,g_.inputs[0]); n=s.bump(g_.outputs[0],.0010,.30); n=s.bump(s.noise(1.0,3,.5,uv,stretch=(150,3,1)),.0005,.35,n); n=s.bump(d2,.0010,.85,n); n=s.bump(d1,.0024,.95,n)
    wet=s.math('MAXIMUM',s.math('GREATER_THAN',d1,.02),s.math('GREATER_THAN',d2,.02)); s.bs(col=s.mix(s.math('MULTIPLY',wet,.35),c,(r*.55,g*.55,b*.55)),rough=s.fmix(wet,s.fmix(film,rough*1.25,rough*.72),.05),nor=n,spec=.5); return s.m
def m_iron(name,r=.018,g=.017,b=.018,rough=.36):
    s=N(name); n1=s.noise(9,5,.6); n2=s.noise(45,4,.6); dr=s.maprange(s.noise(120,2,.5),.60,.655,0,1)
    pt=s.n('NewGeometry').outputs['Pointiness']; ed=s.math('MULTIPLY',s.maprange(pt,.52,.60,0,1),s.maprange(s.noise(16,5,.7),.45,.62,0,1),clamp=True)
    c=s.mix(ed,s.mix(s.maprange(n1,.45,.75,0,.5),(r,g,b),(.055,.030,.018)),(.13,.115,.10))
    n=s.bump(n2,.0011,.6); n=s.bump(s.noise(9,3,.5),.003,.35,n); n=s.bump(dr,.0018,.6,n)
    s.bs(col=c,metal=s.math('MULTIPLY',ed,.8),rough=s.fmix(dr,s.fmix(n1,rough*.8,rough*1.35),.05),nor=n,spec=.55); return s.m
def m_metal(name,r=.72,g=.50,b=.22,rough=.25,tarnish=.5):
    s=N(name); n1=s.noise(6,6,.62); n2=s.noise(60,3,.5); ao=s.n('AmbientOcclusion',samples=6); ao.inputs['Distance'].default_value=.03
    d=s.math('ADD',s.maprange(n1,.42,.72,0,tarnish),s.maprange(ao.outputs['AO'],.35,.95,.7,0),clamp=True)
    s.bs(col=s.mix(d,(r,g,b),(r*.22,g*.17,b*.12)),metal=1,rough=s.fmix(d,rough,.55),nor=s.bump(n2,.0004,.4)); return s.m
def m_glass(name,tint=.92,dirt=.12):
    """thin window glass: reflection plus see-through, no refraction, rain and dust on it"""
    s=N(name); fr=s.n('Fresnel'); fr.inputs[0].default_value=1.5
    dr=s.maprange(s.noise(95,2,.5),.585,.64,0,1); st=s.noise(3,6,.6,stretch=(6,6,.35)); n=s.bump(s.noise(1.6,2,.5),.006,.22); n=s.bump(dr,.0015,.6,n)
    s.set(fr.inputs['Normal'],n)
    gl=s.n('BsdfGlossy'); gl.inputs['Roughness'].default_value=.02; s.l(n,gl.inputs['Normal'])
    tr=s.n('BsdfTransparent'); tr.inputs[0].default_value=(tint,tint,tint*.98,1)
    df=s.n('BsdfDiffuse'); df.inputs[0].default_value=(.35,.33,.31,1)
    m1=s.n('MixShader'); s.set(m1.inputs[0],s.maprange(st,.45,.8,0,dirt)); s.l(tr.outputs[0],m1.inputs[1]); s.l(df.outputs[0],m1.inputs[2])
    m2=s.n('MixShader'); s.set(m2.inputs[0],s.math('MULTIPLY',fr.outputs[0],1.25,clamp=True)); s.l(m1.outputs[0],m2.inputs[1]); s.l(gl.outputs[0],m2.inputs[2]); s.l(m2.outputs[0],s.o.inputs[0]); return s.m
def m_emit(name,r=1,g=.6,b=.3,e=5):
    s=N(name); em=s.n('Emission'); em.inputs[0].default_value=(r,g,b,1); em.inputs[1].default_value=e; s.l(em.outputs[0],s.o.inputs[0]); return s.m
def m_room(name,r=1,g=.7,b=.4):
    """surface of a lit room: the light on it is worked out beforehand and comes in as uv.x"""
    s=N(name); em=s.n('Emission'); em.inputs[0].default_value=(r,g,b,1); s.l(s.sep(s.uv(),0),em.inputs[1]); s.l(em.outputs[0],s.o.inputs[0]); s.m.cycles.emission_sampling='NONE'; return s.m
def m_glow(name,r=1,g=.7,b=.4,e=1):
    m=m_emit(name,r,g,b,e); m.cycles.emission_sampling='NONE'; return m
def m_flat(name,r=.1,g=.1,b=.1,rough=.7):
    s=N(name); s.bs(col=(r,g,b),rough=rough,nor=s.bump(s.noise(14,5,.6),.003,.5)); return s.m
def m_img(name,file='',e=1.0,gloss=.2):
    """picture lit from behind (0..1 uv)"""
    s=N(name); v=s.uv(); c=s.img(file,v,ext='EXTEND'); s.bs(col=(.02,.02,.02),rough=gloss,emit=c,es=e); return s.m
def m_poster(name,file='',rough=.55):
    s=N(name); v=s.uv(); c=s.img(file,v,ext='EXTEND'); w=s.noise(3,5,.6); s.bs(col=s.mix(s.maprange(w,.4,.75,0,.35),c,(.10,.085,.075)),rough=rough,nor=s.bump(s.noise(2.2,4,.6),.01,.5)); return s.m
def m_blind(name,r=1,g=.63,b=.30,e=4,kind=0):
    """curtain or blind lit from inside the room; uv 0..1 over the window"""
    s=N(name); u=s.uv(); x=s.sep(u,0); y=s.sep(u,1)
    if kind<1:   # curtains, folds
        w=s.n('TexWave',wave_type='BANDS',bands_direction='X'); w.inputs['Scale'].default_value=2.6; w.inputs['Distortion'].default_value=1.6; w.inputs['Detail'].default_value=2; s.l(u,w.inputs[0]); f=s.maprange(w.outputs[1],0,1,.28,1)
        mid=s.math('ABSOLUTE',s.math('SUBTRACT',x,.5)); gap=s.maprange(mid,.02,.05,1.7,1); f=s.math('MULTIPLY',f,gap)
    else:        # roller blind, plain cloth
        f=s.maprange(s.noise(40,2,.5,vec=u),.3,.7,.92,1.05)
    gy=s.maprange(y,0,1,.55,1.05); c=s.math('MULTIPLY',f,gy)
    s.bs(col=(.25,.18,.12),rough=.9,emit=s.mix(s.maprange(y,0,1,0,.35),(r,g*.86,b*.62),(r,g,b)),es=s.math('MULTIPLY',c,e)); return s.m
def m_sett(name,wet=.7):
    s=N(name); v=s.n('TexCoord').outputs['Object'] if False else s.uv(1,1)
    at=s.n('Attribute',attribute_name='rnd'); r=at.outputs['Fac']; rv=at.outputs['Color']
    t=s.img('rock_col.jpg',v); c=s.hsv(t,.5,.32,1.0); c=s.mix(1,c,s.ramp(r,[(0,(.42,.40,.42)),(.35,(.62,.58,.56)),(.65,(.78,.70,.64)),(.85,(.55,.55,.62)),(1,(.95,.84,.74))]),'MULTIPLY')
    big=s.noise(.5,4,.6); w=s.maprange(big,.36,.60,.45,1)
    c=s.mix(s.math('MULTIPLY',w,wet),c,s.mix(1,c,(.36,.35,.36),'MULTIPLY'))
    h=s.img('rock_h.jpg',v,'Non-Color'); n=s.bump(h,.006,.55); n=s.bump(s.noise(26,4,.6),.004,.35,n)
    s.bs(col=c,rough=s.fmix(w,.44,.17),nor=n,spec=.55); return s.m
def m_grit(name):
    s=N(name); n=s.noise(45,5,.7); s.bs(col=s.mix(n,(.020,.018,.017),(.062,.054,.048)),rough=.5,nor=s.bump(n,.006,.8)); return s.m
def m_water(name):
    s=N(name); n=s.bump(s.noise(5.5,2,.5),.0022,.25); s.bs(col=(.012,.010,.010),rough=.015,nor=n,spec=.5,ior=1.33,coat=0); return s.m
def m_slab(name,wet=.6):
    s=N(name); at=s.n('Attribute',attribute_name='rnd'); r=at.outputs['Fac']; v=s.uv(.45,.45); t=s.img('sand_col.jpg',v); c=s.hsv(t,.5,.22,.95)
    c=s.mix(1,c,s.ramp(r,[(0,(.42,.40,.39)),(.5,(.60,.56,.52)),(1,(.74,.68,.62))]),'MULTIPLY'); big=s.noise(.7,5,.6); w=s.maprange(big,.38,.62,.35,1)
    c=s.mix(s.math('MULTIPLY',w,wet),c,s.mix(1,c,(.38,.37,.37),'MULTIPLY')); h=s.img('sand_h.jpg',v,'Non-Color'); n=s.bump(h,.004,.6); n=s.bump(s.noise(18,4,.6),.003,.3,n)
    s.bs(col=c,rough=s.fmix(w,.5,.16),nor=n,spec=.5); return s.m
def m_slate(name):
    s=N(name); n=s.noise(3,5,.6); s.bs(col=s.mix(n,(.020,.021,.026),(.055,.052,.058)),rough=.32,nor=s.bump(s.noise(20,4,.6),.004,.6)); return s.m
def m_wood(name,r=.32,g=.18,b=.10,rough=.35):
    s=N(name); v=s.uv(.8,.8); c=s.mix(1,s.img('wood_col.jpg',v),(r*4,g*4,b*4),'MULTIPLY'); g_=s.n('RGBToBW'); s.l(s.img('wood_n.jpg',v,'Non-Color'),g_.inputs[0]); s.bs(col=c,rough=rough,nor=s.bump(g_.outputs[0],.002,.5)); return s.m
def m_planks(name,rough=.42):
    s=N(name); v=s.uv(.72,.72); t=s.img('green.jpg',v); g_=s.n('RGBToBW'); s.l(t,g_.inputs[0]); s.bs(col=s.hsv(t,.5,1.0,.62),rough=rough,nor=s.bump(g_.outputs[0],.004,.6),spec=.5); return s.m
def m_cloth(name,file='awning.jpg',sc=.5,v=.7):
    s=N(name); u=s.uv(sc,sc); t=s.img(file,u); s.bs(col=s.hsv(t,.5,1,v),rough=.75,nor=s.bump(s.noise(60,3,.6),.002,.5)); return s.m
def m_neon(name,r=1,g=.2,b=.4,e=18):
    s=N(name); em=s.n('Emission'); lw=s.n('LayerWeight'); lw.inputs[0].default_value=.35; c=s.mix(lw.outputs['Facing'],(min(1,r*.78+.22),min(1,g*.78+.20),min(1,b*.78+.20)),(r,g,b)); s.l(c,em.inputs[0]); em.inputs[1].default_value=e; s.l(em.outputs[0],s.o.inputs[0]); return s.m
def m_paper(name,r=1,g=.1,b=.03,e=2):
    """paper lantern lit from inside: hot in the middle, ribs darker"""
    s=N(name); lw=s.n('LayerWeight'); lw.inputs[0].default_value=.45; f=s.math('SUBTRACT',1,lw.outputs['Facing']); f=s.math('POWER',f,1.4)
    c=s.mix(f,(r*.62,g*.40,b*.35),(r,min(1,g*1.55),min(1,b*1.1))); s.bs(col=(.30,.02,.012),rough=.7,emit=c,es=s.math('MULTIPLY',s.maprange(f,0,1,.30,1.45),e)); return s.m
def m_dark(name): 
    s=N(name); s.bs(col=(.004,.004,.005),rough=.9); return s.m
DEFS=dict(enamel=m_enamel,brick=m_brick,whitebrick=m_whitebrick,stone=m_stone,stucco=m_stucco,paint=m_paint,iron=m_iron,metal=m_metal,glass=m_glass,emit=m_emit,flat=m_flat,room=m_room,glow=m_glow,img=m_img,poster=m_poster,blind=m_blind,sett=m_sett,grit=m_grit,water=m_water,slab=m_slab,slate=m_slate,wood=m_wood,planks=m_planks,cloth=m_cloth,neon=m_neon,dark=m_dark,paper=m_paper)
