# big old sign letters: steel channel, red enamel, a row of bulbs. Same kit makes the light boxes.
import bpy,math,numpy as np
from mathutils import Vector,Matrix
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,MultiPolygon,Point,LineString
from shapely import affinity,prepare,contains_xy
from fx import *
FONT='/home/claude/work/boom/assets/fonts/Lato-900.ttf'
import os
if not os.path.exists(FONT): FONT=TEX+'Lato-900.ttf'
_f=None
def glyph(ch,res=24):
    """outline of a capital, cap height 1, left edge at 0"""
    global _f
    if _f is None: _f=TTFont(FONT)
    gs=_f.getGlyphSet();pen=DecomposingRecordingPen(gs);gs[_f.getBestCmap()[ord(ch)]].draw(pen);cap=_f['OS/2'].sCapHeight;C=[];c=[]
    for op,a in pen.value:
        if op=='moveTo': c=[a[0]]
        elif op=='lineTo': c.append(a[0])
        elif op=='qCurveTo':
            p=list(a);q0=c[-1]
            for i in range(len(p)-1):
                e=p[-1] if i==len(p)-2 else ((p[i][0]+p[i+1][0])/2,(p[i][1]+p[i+1][1])/2)
                for k in range(1,res+1): t=k/res;c.append(((1-t)**2*q0[0]+2*t*(1-t)*p[i][0]+t*t*e[0],(1-t)**2*q0[1]+2*t*(1-t)*p[i][1]+t*t*e[1]))
                q0=e
        elif op=='curveTo':
            p0=c[-1];p1,p2,p3=a
            for k in range(1,res+1): t=k/res;c.append(tuple((1-t)**3*p0[j]+3*t*(1-t)**2*p1[j]+3*t*t*(1-t)*p2[j]+t**3*p3[j] for j in(0,1)))
        elif op in('closePath','endPath'): C.append(c)
    P=[Polygon([(x/cap,y/cap) for x,y in c]).buffer(0) for c in C];P.sort(key=lambda p:-p.area);o=P[0]
    for p in P[1:]: o=o.difference(p) if o.contains(p.representative_point()) else o.union(p)
    x0=o.bounds[0];return affinity.translate(o,-x0,0)
def soft(p,r=.022): # corners as a sheet metal worker bends them
    return p.buffer(-r,quad_segs=12).buffer(2*r,quad_segs=12).buffer(-r,quad_segs=12)
def rings(p,step=.008):
    out=[]
    for g in(p.geoms if isinstance(p,MultiPolygon) else [p]):
        for r in[g.exterior,*g.interiors]:
            n=max(8,int(r.length/step));out.append(np.array([r.interpolate(i/n,normalized=True).coords[0] for i in range(n)]))
    return out
def extr(name,polys,depth,bevel,mats,y0,seg=2,step=.008,sharp=40):
    """flat shapes (x,z) pushed along y from y0 to y0+depth; several contours, even-odd fill"""
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=max(1e-5,depth/2-bevel);cu.bevel_depth=bevel;cu.bevel_resolution=seg;cu.offset=-bevel
    for p in polys:
        for r in rings(p,step):
            s=cu.splines.new('POLY');s.points.add(len(r)-1);s.points.foreach_set('co',np.c_[r,np.zeros(len(r)),np.ones(len(r))].astype(np.float32).ravel());s.use_cyclic_u=True
    t=bpy.data.objects.new(name,cu);bpy.context.scene.collection.objects.link(t);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(t);bpy.data.curves.remove(cu)
    me.transform(Matrix.Translation((0,y0+depth/2,0))@Matrix.Rotation(math.pi/2,4,'X'));me.materials.clear()
    for m in(mats if isinstance(mats,(list,tuple)) else [mats]): me.materials.append(m)
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool));me.set_sharp_from_angle(angle=sharp*D);return me
def tris(me):
    me.calc_loop_triangles();n=len(me.vertices);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);t=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',t);return co.reshape(-1,3),t.reshape(-1,3)
def midline(poly,gap,prune=.62):
    """points along the middle of the strokes, evenly spaced"""
    from skimage.morphology import skeletonize
    from skimage.draw import polygon2mask
    import networkx as nx,cv2
    K=360;x0,y0,x1,y1=poly.bounds;W=int((x1-x0)*K)+20;H=int((y1-y0)*K)+20;yy,xx=np.mgrid[0:H,0:W];m=contains_xy(poly,(xx-10)/K+x0,(yy-10)/K+y0);dt=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)/K;sk=skeletonize(m);pts=np.argwhere(sk);idx={tuple(p):i for i,p in enumerate(pts)};G=nx.Graph()
    for(a,b),i in idx.items():
        for da,db in((0,1),(1,0),(1,1),(1,-1)):
            j=idx.get((a+da,b+db))
            if j is not None: G.add_edge(i,j,w=math.hypot(da,db)/K)
    half=np.median(dt[sk])
    # corners send thin branches: eat them back
    for _ in range(int(half*prune*K*1.9)):
        e=[n for n in G if G.degree(n)==1 and dt[tuple(pts[n])]<half*.93]
        if not e: break
        G.remove_nodes_from(e)
    key=[n for n in G if G.degree(n)!=2]
    # merge clusters of junction pixels
    cl=[];used=set()
    for n in key:
        if n in used: continue
        s=[q for q in key if q not in used and np.abs(pts[q]-pts[n]).max()<K*.05];used.update(s);cl.append(s)
    P=lambda n:np.array([(pts[n][1]-10)/K+x0,(pts[n][0]-10)/K+y0]);out=[];nodes=set(key);H2=G.copy();H2.remove_nodes_from(nodes);C=[np.mean([P(n) for n in s],0) for s in cl]
    ends=[len([1 for n in s for q in G[n] if q in H2]) for s in cl];placed=[]
    for i,c in enumerate(C): placed.append(c)
    for comp in nx.connected_components(H2):
        S=H2.subgraph(comp);en=[n for n in S if S.degree(n)<=1]
        if len(comp)<K*.03: continue
        if not en: # closed loop
            o=[next(iter(comp))];pr=None
            while True:
                nb=[q for q in S[o[-1]] if q!=pr and q not in o[-3:]];
                if not nb or nb[0]==o[0]: break
                pr=o[-1];o.append(nb[0])
            L=np.array([P(n) for n in o]);L=np.vstack([L,L[:1]]);loop=True
        else:
            o=nx.shortest_path(S,en[0],en[-1]);L=np.array([P(n) for n in o]);loop=False
            near=lambda p:min(range(len(C)),key=lambda i:np.hypot(*(C[i]-p))) if C else None
            a,b=near(L[0]),near(L[-1]);L=np.vstack([C[a][None],L,C[b][None]])
        k=9;Lp=L.copy()
        for i in range(k,len(L)-k): Lp[i]=L[i-k:i+k+1].mean(0)
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(Lp,axis=0).T))];n=max(1,round(s[-1]/gap));t=np.arange(0 if loop else 1,n)*s[-1]/n;out+=[np.array([np.interp(q,s,Lp[:,0]),np.interp(q,s,Lp[:,1])]) for q in t]
    A=placed+out;keep=[]
    for p in A:
        if all(np.hypot(*(p-q))>gap*.55 for q in keep): keep.append(p)
    return np.array(keep),half
# ---------------------------------------------------------------- bulbs
_bulb={}
def filament(name,K,k):
    m=M(name);e=m.n('ShaderNodeEmission');bb=m.n('ShaderNodeBlackbody');bb.inputs[0].default_value=K;m.t.links.new(bb.outputs[0],e.inputs[0]);oi=m.n('ShaderNodeObjectInfo');m.set(e.inputs[1],E(m.t,oi.outputs['Alpha'])*k);r=m.done(e);r.cycles.emission_sampling='NONE';return r
def bulbglass(name='bulbglass'):
    """thin blown glass: a skin that mirrors the street and lets the wire through, a little dust and bloom from its own light"""
    m=M(name);o=m.coord('Object');fr=m.n('ShaderNodeFresnel');fr.inputs['IOR'].default_value=1.75;gl=m.n('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;tr=m.n('ShaderNodeBsdfTransparent');tr.inputs['Color'].default_value=(.94,.90,.84,1);df=m.n('ShaderNodeBsdfTranslucent');df.inputs['Color'].default_value=(.9,.8,.66,1);mx0=m.n('ShaderNodeMixShader');m.set(mx0.inputs[0],m.noise(o,30,4).step(.35,.8)*.07+.07);m.t.links.new(tr.outputs[0],mx0.inputs[1]);m.t.links.new(df.outputs[0],mx0.inputs[2]);mx=m.n('ShaderNodeMixShader');gb=m.n('ShaderNodeNewGeometry');m.set(mx.inputs[0],E(m.t,fr.outputs[0])*(1.-E(m.t,gb.outputs['Backfacing'])*.7));m.t.links.new(mx0.outputs[0],mx.inputs[1]);m.t.links.new(gl.outputs[0],mx.inputs[2]);return m.done(mx)
def lathe(name,prof,seg,mat,closed=False):
    a=np.arange(seg)/seg*2*np.pi;pr=np.array(prof,float);n=len(pr);P=np.array([[r*math.cos(t),-h,r*math.sin(t)] for r,h in pr for t in a]);I=[]
    for i in range(n-1):
        for j in range(seg): A=i*seg+j;B=i*seg+(j+1)%seg;I+=[[A,A+seg,B+seg],[A,B+seg,B]]
    me=raw_mesh(name,P,np.array(I));me.materials.append(mat);me.set_sharp_from_angle(angle=45*D);return me
def bulbkit(r=.034):
    """socket ring, globe and wire, looking down -y"""
    if r in _bulb: return _bulb[r]
    br=M('brass');o=br.coord('Object');nn=br.noise(o,60,5,.6);sock=br.done(br.principled(Base_Color=br.mix(nn.step(.35,.7),(.42,.30,.16,1),(.10,.065,.045,1)),Metallic=1.,Roughness=nn*.3+.28))
    s=lathe('socket',[(r*.98,0),(r*.98,r*.22),(r*.86,r*.34),(r*.62,r*.36),(r*.56,r*.30)],20,sock)
    pr=[(r*.50,r*.25),(r*.55,r*.45)];c=r*1.36;n=9
    for i in range(n+1): t=-.95+(math.pi/2+.95)*i/n;pr.append((max(1e-4,r*math.cos(t)),c+r*math.sin(t)))
    g=lathe('globe',pr,20,bulbglass());c2=c+r*.12
    cu=bpy.data.curves.new('wire','CURVE');cu.dimensions='3D';cu.bevel_depth=r*.045;cu.bevel_resolution=1
    pts=[(-.42,.78),(-.40,1.25),(-.24,1.62),(-.10,1.24),(0,1.66),(.10,1.24),(.24,1.62),(.40,1.25),(.42,.78)];sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for q,(x,h) in zip(sp.points,pts): q.co=(x*r,-h*r,0,1)
    _bulb[r]=(s,g,cu,c2);return _bulb[r]
def bulb(at,wire,group,k=1.,e=1.,col=(1.,.64,.35),r=.034,parent=None,rot=0.,rz=0.,cam=True):
    """one lamp at a point of the face; k brightness 0..1"""
    s,g,cu,c=bulbkit(r);Mx=Matrix.Translation(at)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rot,4,'Y')
    for me in(s,g): o=link(bpy.data.objects.new(me.name,me));o.matrix_world=Mx;o.visible_shadow=me is s
    c2=cu.copy() if False else cu;o=link(bpy.data.objects.new('wire',c2));o.matrix_world=Mx
    if not cu.materials: cu.materials.append(wire)
    o.color=(1,1,1,max(.0,k));o.visible_diffuse=False;o.visible_glossy=False;o.visible_shadow=False
    if group: o.lightgroup=group
    if k>.02:
        p=point(tuple(Mx@Vector((0,-c,0))),col,e*k,r*.42,'lamp',group);p.visible_glossy=True;p.visible_transmission=False
# ---------------------------------------------------------------- letters
DEP=.36;WALL=.017;TRAY=.115
def sign_letter(ch,mats,at,ry=0.,s=1.,seed=0,gap=.108,group=None,lamp=1.,dead=()):
    """mats: outside, inside, wire. Returns the list of solid parts and the lamp places"""
    out,ins,wire=mats;g=soft(glyph(ch),.016);inn=g.buffer(-WALL,join_style='round',quad_segs=6);mid=g.buffer(-WALL*.5);O=[]
    Mw=Matrix.Translation(at)@Matrix.Rotation(ry,4,'Z')@Matrix.Scale(s,4)
    w=extr('wall_'+ch,[g,inn],DEP,.0052,[out,ins],-DEP/2,2);prepare(mid);co,_=tris(w);c=np.empty(len(w.polygons)*3,np.float32);w.polygons.foreach_get('center',c);c=c.reshape(-1,3);n=np.empty(len(w.polygons)*3,np.float32);w.polygons.foreach_get('normal',n);n=n.reshape(-1,3)
    side=contains_xy(mid,c[:,0],c[:,2]);w.polygons.foreach_set('material_index',np.where(side&(c[:,1]<-DEP/2+TRAY+.02),1,0).astype(np.int32));O.append(w)
    f=extr('face_'+ch,[g.buffer(-WALL*.7)],.012,.001,[ins],-DEP/2+TRAY,1,.02);O.append(f);b=extr('back_'+ch,[g.buffer(-WALL*.6)],.012,.001,[out],DEP/2-.03,1,.02);O.append(b)
    R=[]
    for me in O: o=link(bpy.data.objects.new(me.name,me));o.matrix_world=Mw;R.append(o)
    pts,half=midline(g.buffer(-WALL),gap);rg=np.random.default_rng(seed);order=np.lexsort((pts[:,0],-pts[:,1]))
    for i in order:
        x,z=pts[i];k=0. if i in dead else (.80+.32*rg.random());bulb(Mw@Vector((x,-DEP/2+TRAY,z)),wire,group,k,lamp,rot=rg.random()*6.28,rz=ry,r=.034*s)
    # screws that hold the face
    return R,pts
