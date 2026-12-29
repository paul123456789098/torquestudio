# the window wall: seven windows and a glazed door, a blind behind each with one word on it
import bpy,math,os,json
import numpy as np
from mathutils import Vector,Matrix
import kit
from kit import Geo,N
HERE=os.path.dirname(os.path.abspath(__file__))
WORDS=['Who','What','Why','How many','Exclusives','Integration','Certified','One more?']
# wall frame: x to the right as seen from the square, y up, normal towards the viewer
D=Vector((-math.cos(math.radians(37)),-math.sin(math.radians(37)),0)); R=Vector((D.y,-D.x,0))
ES=.85
def words():
    """blinds as pictures: outside canvas lit from behind, the soft shadow of the window frame, a printed word"""
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    r=json.load(open(os.path.join(HERE,'faq.json')))['w']
    for i,w in enumerate(WORDS):
        x0,x1,z0,z1,_=r[i]; door=i==7; gw,gh=(.80,z1-z0-.72) if door else (x1-x0+.34,z1-z0+.07); W=1000; H=round(W*gh/gw); rng=np.random.default_rng(i); x=(np.arange(W)[None]+.5)/W; y=(np.arange(H)[:,None]+.5)/H
        a=.74+.36*np.exp(-((x-.5)**2/.13+(y-.46)**2/.22)); a=a*(1+.018*np.sin(2*np.pi*(x*2.3+rng.random())+y*2)+.012*np.sin(2*np.pi*(x*5.1+rng.random())))
        sh=Image.new('L',(W,H)); d=ImageDraw.Draw(sh)
        if not door:                                   # the frame behind the canvas
            d.rectangle((W*.455,0,W*.545,H),fill=255)
            for q in((.34,.66) if i in(1,2,3) else (.30,)): d.rectangle((0,H*q-12,W,H*q+12),fill=255)
            d.rectangle((0,0,W*.06,H),fill=255); d.rectangle((W*.94,0,W,H),fill=255)
        m=np.asarray(sh.filter(ImageFilter.GaussianBlur(26))).astype(np.float32)/255; a=a*(1-.30*m); wv=rng.random((H,W)).astype(np.float32); wv=np.asarray(Image.fromarray((wv*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))).astype(np.float32)/255; a*=1+(wv-.5)*.16
        im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); L=w.split(' ') if ' ' in w else [w]; s=640
        while True:
            f=ImageFont.truetype(os.path.join(kit.T,'fonts','kanit-700.ttf'),s)
            if max(d.textlength(q,font=f) for q in L)<W*(.84 if door else .74) and s*.92*len(L)<H*.62: break
            s-=6
        for j,q in enumerate(L): d.text((W/2,H*(.52 if i in(1,2,3) else .5)+(j-(len(L)-1)/2)*s*.92),q,font=f,fill=255,anchor='mm')
        t=np.asarray(im.filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)/255
        c=np.stack([a*(1-t)+t*a*k for k in(.030,.006,.010)],-1); Image.fromarray((np.clip(c/1.15,0,1)**(1/2.2)*255).astype(np.uint8)).save(os.path.join(HERE,'blind%d.png'%i))
def find(F):
    """openings of the wall: glass seen from the place F, one by one"""
    from film import cam,SH
    dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; c=cam('F'); o=Vector(c['p']); s=36/c['mm']; P=[]
    import itertools
    for v in np.arange(.02,.98,.006):
        for u in np.arange(.02,.90,.004):
            d=(D+R*((u-.5+c['sx'])*s)+Vector((0,0,1))*((.5-v)*s*9/16+c['sy']*s)).normalized(); h=sc.ray_cast(dg,o,d,distance=16)
            if h[0]:
                ob=h[4]; m=ob.data.materials[ob.data.polygons[h[3]].material_index].name if ob.data.materials and h[3]<len(ob.data.polygons) else ''
                if ('glass_clean' in m or 'doors' in m or 'curtain' in m) and 'Building' in (ob.get('path') or ''): q=h[1]-o; P.append((q.dot(R),h[1].z,q.dot(D),1 if 'doors' in m else 0))
    P=np.array(P); return P,o
def rects():
    f=os.path.join(HERE,'faq.json'); return json.load(open(f)) if os.path.exists(f) else None
BL=[]
def pane():
    s=N('fq_glass'); s.bs(col=(.02,.02,.02),rough=.02); s.b.inputs['Transmission Weight'].default_value=1; s.b.inputs['IOR'].default_value=1.45; s.b.inputs['Base Color'].default_value=(1,1,1,1); s.b.inputs['Alpha'].default_value=.25; return s.m
def lower(k):
    """k: how far every blind has come down, 0..1. Up means up inside the wall, out of sight"""
    for (L,h),v in zip(BL,k):
        for q in L: q.location.z=h*(1-v); q.hide_render=v<=0
def build(F):
    r=rects()
    if not r: return []
    # the grilles in front of the lower windows go
    import bmesh
    for ob in bpy.data.objects:
        if ob.type=='MESH' and 'Paris_Building_0013' in (ob.get('path') or ''):
            k=[i for i,m in enumerate(ob.data.materials) if m and 'metal_grain_01' in m.name]
            if k:
                b=bmesh.new(); b.from_mesh(ob.data); Mw=ob.matrix_world; o=Vector(r['o']); de=[]
                for f in b.faces:
                    if f.material_index in k:
                        q=Mw@f.calc_center_median()-o; x,z,d=q.dot(R),q.z+o.z,q.dot(D)
                        if any(w[0]-.5<x<w[1]+.5 and w[2]-.5<z<w[3]+.5 for w in r['w']) and d>5: de.append(f)
                bmesh.ops.delete(b,geom=de,context='FACES'); b.to_mesh(ob.data); b.free()
    O=[]; BL.clear(); o=Vector(r['o']); UP=Vector((0,0,1)); pt=lambda x,z,d:o+R*x+D*d+UP*(z-o.z)
    for i,(x0,x1,z0,z1,d) in enumerate(r['w']):
        s=N('blind%d'%i); u=s.n('UVMap',uv_map='UVMap').outputs[0]; t=s.n('TexImage',extension='EXTEND'); t.image=bpy.data.images.load(os.path.join(HERE,'blind%d.png'%i),check_existing=True); s.l(u,t.inputs[0]); m=s.n('Mix',data_type='RGBA',blend_type='MULTIPLY'); m.inputs[0].default_value=1; s.l(t.outputs[0],m.inputs[6]); m.inputs[7].default_value=(1,.60,.27,1); s.bs(col=(.62,.58,.50),rough=.85,emit=m.outputs[2],es=ES)
        g=Geo(); a=.17; box=lambda G,X0,X1,Z0,Z1,d0,d1,mt: G.add([tuple(pt(x,z,q)) for q in(d0,d1) for x,z in((X0,Z0),(X1,Z0),(X1,Z1),(X0,Z1))],[(0,1,2,3),(5,4,7,6),(4,0,3,7),(1,5,6,2),(3,2,6,7),(4,5,1,0)],mt)
        if 'fq_wood' not in kit._M: kit._M['fq_wood']=kit.m_paint('fq_wood',.012,.045,.030,.22,.18)
        kit._M['bl%d'%i]=s.m
        if i==7:
            xm=(x0+x1)/2; k=Geo(); W='fq_wood'
            for X0,X1 in((x0,x0+.07),(xm-.56,xm-.40),(xm+.40,xm+.56),(x1-.07,x1)): box(g,X0,X1,z0,z1,d-.09,d,W)
            for Z0,Z1 in((z0,z0+.56),(z1-.16,z1)): box(g,x0+.07,x1-.07,Z0,Z1,d-.075,d,W)
            for X0,X1 in((x0+.11,xm-.60),(xm-.34,xm+.34),(xm+.60,x1-.11)): box(g,X0,X1,z0+.10,z0+.46,d-.088,d-.07,W)
            w=g.done('fq_door',.004); w.lightgroup='shop'; O.append(w)
            for X0,X1,U0,U1 in((x0+.07,xm-.56,.0,.06),(xm-.40,xm+.40,0,1),(xm+.56,x1-.07,.94,1.)): k.quad(tuple(pt(X0,z0+.56,d-.03)),tuple(pt(X1,z0+.56,d-.03)),tuple(pt(X1,z1-.16,d-.03)),tuple(pt(X0,z1-.16,d-.03)),'bl7',[(U0,0),(U1,0),(U1,1),(U0,1)])
            q=k.done('blind_7',0,uv=None); k=Geo(); k.quad(*[tuple(pt(X,Z,d-.045)) for X,Z in((x0+.05,z0+.5),(x1-.05,z0+.5),(x1-.05,z1-.1),(x0+.05,z1-.1))],'fq_glass'); kit._M['fq_glass']=kit._M.get('fq_glass') or pane(); w=k.done('fq_pane',0); w.lightgroup='shop'; O.append(w)
        else:
            e=d-.13; z=z0+.10; nx=14; sag=lambda u,v: .012*math.sin(math.pi*u)*math.sin(math.pi*min(1,v*1.05)); X=lambda u: x0-a+(x1-x0+2*a)*u; Z=lambda v: z+(z1+.07-z)*v
            for r_ in range(nx):
                for c_ in range(nx):
                    P4=[(c_/nx,r_/nx),((c_+1)/nx,r_/nx),((c_+1)/nx,(r_+1)/nx),(c_/nx,(r_+1)/nx)]; g.quad(*[tuple(pt(X(u),Z(v),e-sag(u,v))) for u,v in P4],'bl%d'%i,P4)
            h=Geo(); box(h,x0-a+.01,x1+a-.01,z-.022,z+.004,e-.012,e+.012,'fq_wood'); hem=h.done('hem%d'%i,.004); hem.lightgroup='shop'; O.append(hem)
            q=g.done('blind_%d'%i,0,uv=None)
            for p in q.data.polygons: p.use_smooth=True
        q.lightgroup='w%d'%i; O.append(q); BL.append(([q]+([hem] if i<7 else []),z1-z0+.12)); F.lights['w%d'%i]=[('mat',s.b.inputs['Emission Strength'],ES)]
    return O
