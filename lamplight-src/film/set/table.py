# the café table: sloped stand with the two tickets, a token, a cup, a candle, rain on dark marble
import bpy,math,random,os
import numpy as np
from mathutils import Vector,Matrix
import kit,dress,mats
from kit import Geo,N,MAT
HERE=os.path.dirname(os.path.abspath(__file__))
YAW=118; C=Vector((-16.40,-17.10,1.00)); f=Vector((math.cos(math.radians(YAW)),math.sin(math.radians(YAW)),0)); r=Vector((f.y,-f.x,0)); up=Vector((0,0,1))
M=Matrix.Identity(4)
for i in range(3): M[i][0]=r[i]; M[i][1]=f[i]; M[i][2]=up[i]; M[i][3]=C[i]          # x right, y away from the lens, z up, origin on the table top
SL=math.radians(54); TW,TH=.118,.118*1980/1500; ST=(.135,.030,.013)                      # stand: slope, ticket size, middle of the lower edge
B=M@Matrix.Translation(ST)@Matrix.Rotation(SL,4,'X')                                     # board plane: x right, y up along the slope, z out of it
TK=[(-.0655,.0118,1.6),(.0655,.0118,-1.3)]                                               # tickets: x of the middle, y of the lower edge, small turn in degrees
CAM=dict(p=tuple(M@Vector((.0,-.560,.152))),yaw=YAW,pit=-1.5,mm=32,sx=0,sy=0,f=.605,N=2.8)
COIN=(-.070,-.004,.0034)                                                                   # where the token rests on the marble
def marble():
    s=N('marble'); p=s.n('TexCoord').outputs['Object']; w=s.noise(5.5,6,.62,vec=p,dist=1.6); v=s.noise(9,8,.60,vec=p,dist=2.4); d=s.math('ABSOLUTE',s.math('SUBTRACT',v,.5)); vein=s.maprange(d,0,.030,1,0); d2=s.math('ABSOLUTE',s.math('SUBTRACT',w,.52)); vein2=s.maprange(d2,0,.016,1,0)
    c=s.mix(s.maprange(w,.35,.70,0,1),(.006,.020,.014),(.020,.050,.034)); c=s.mix(s.math('MULTIPLY',vein,.42),c,(.30,.36,.30)); c=s.mix(s.math('MULTIPLY',vein2,.5),c,(.46,.50,.42)); n=s.noise(60,4,.6,vec=p)
    s.bs(col=c,rough=s.fmix(s.noise(3.2,4,.6,vec=p),.05,.16),nor=s.bump(n,.0002,.15)); s.b.inputs['Coat Weight'].default_value=.6; s.b.inputs['Coat Roughness'].default_value=.02; return s.m
def walnut():
    s=N('stand_wood'); tc=s.n('TexCoord').outputs['Object']; mp=s.n('Mapping'); s.l(tc,mp.inputs[0]); mp.inputs['Scale'].default_value=(3.2,3.2,3.2); t=s.n('TexImage',projection='BOX',projection_blend=.1); t.image=bpy.data.images.load(os.path.join(kit.T,'walnut.jpg'),check_existing=True); s.l(mp.outputs[0],t.inputs[0]); s.bs(col=s.mix(.35,t.outputs[0],(.05,.022,.010)),rough=.34); s.b.inputs['Coat Weight'].default_value=.35; s.b.inputs['Coat Roughness'].default_value=.12; return s.m
def ticket_mat(i):
    s=N('ticket%d'%i); u=s.n('UVMap',uv_map='UVMap').outputs[0]
    def im(n,cs='sRGB',o=0): t=s.n('TexImage',interpolation='Cubic'); t.image=bpy.data.images.load(os.path.join(HERE,n),check_existing=True); t.image.colorspace_settings.name=cs; s.l(u,t.inputs[0]); return t.outputs[o]
    paper=im('ticket%d.jpg'%i); fm=s.n('TexImage',interpolation='Cubic'); fm.image=bpy.data.images.load(os.path.join(HERE,'foilmap.png'),check_existing=True); fm.image.colorspace_settings.name='Non-Color'; s.l(u,fm.inputs[0]); sp=s.n('SeparateColor'); s.l(fm.outputs[0],sp.inputs[0]); on=s.n('Value'); on.name='foil'; on.outputs[0].default_value=1; k=s.math('MULTIPLY',fm.outputs[1],on.outputs[0])
    gui,ink=sp.outputs[0],sp.outputs[1]; n=s.noise(900,2,.5,vec=s.n('TexCoord').outputs['Object']); g=s.mix(gui,(1.0,.60,.19),(.72,.37,.08)); g=s.mix(ink,g,(.26,.008,.022)); s.bs(col=s.mix(k,paper,g),metal=s.math('MULTIPLY',k,s.math('SUBTRACT',.62,s.math('MULTIPLY',ink,.55))),rough=s.fmix(k,.52,s.fmix(ink,s.fmix(n,.24,.36),.34)),nor=s.bump(s.math('ADD',s.math('MULTIPLY',s.math('MULTIPLY',gui,k),-.5),s.math('MULTIPLY',n,.35)),.00016,.5)); return s.m
def build(F):
    K=kit._M; K['marble']=marble(); K['stand_wood']=walnut(); K['porcelain']=dress.pmat('porcelain',(.86,.84,.80),.08,0,1); K['t_brass']=dress.pmat('t_brass',(.80,.50,.19),.18,1); K['t_iron']=dress.pmat('t_iron',(.02,.02,.02),.35,.4); O=[]
    def out(g,n,mw=M): o=g.done(n,0); o.matrix_world=mw; o.lightgroup='shop'; O.append(o); return o
    g=Geo(); R=.41; g.lathe([(1e-5,0),(R-.012,0),(R-.004,-.003),(R-.001,-.008),(R-.001,-.012)],'marble',160,cap=False); out(g,'table_top')
    g=Geo(); g.lathe([(R-.001,-.006),(R+.0015,-.006),(R+.0030,-.008),(R+.0030,-.026),(R+.0010,-.029),(R-.03,-.030),(1e-5,-.030)],'t_brass',160,cap=False); g.lathe([(.030,-.03),(.024,-.10),(.022,-.60),(.034,-.66),(.20,-.72),(.23,-.745),(.23,-.76)],'t_iron',48,cap=False); out(g,'table_leg')
    # stand: sloped board, brass lip, prop behind
    g=Geo(); w,h,t=.142,.192,.0085; pr=[(-w,0),(w,0),(w,h-.020),(w-.020,h),(-w+.020,h),(-w,h-.020)]; e=.0016; n=len(pr); inn=[(x*(1-e/w),(y-h/2)*(1-2*e/h)+h/2) for x,y in pr]
    vs=[(x,y,-e) for x,y in pr]+[(x,y,0) for x,y in inn]+[(x,y,-t) for x,y in pr]; g.add(vs,[tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[((i+1)%n,i,2*n+i,2*n+(i+1)%n) for i in range(n)]+[tuple(range(2*n,3*n))[::-1]],'stand_wood'); out(g,'stand',B)
    g=Geo(); a=[(.0,.0),(.0165,.0),(.0185,.0015),(.0185,.0075),(.0165,.0090),(.0150,.0075),(.0150,.0030),(.0,.0030)]; g.push(Matrix.Translation((0,.0085,0))); vs=[(s*(w-.004),y-.003,z) for s in(-1,1) for z,y in a]; m=len(a); g.add(vs,[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]+[tuple(range(m))[::-1],tuple(range(m,2*m))],'t_brass'); g.pop()
    for x in(-.118,.118): g.push(Matrix.Translation((x,h-.013,0))); g.lathe([(.0042,0),(.0040,.0014),(.0022,.0024),(1e-5,.0026)],'t_brass',20,cap=False); g.pop()
    out(g,'lip',B); g=Geo()
    for x in(-.09,.09): p0=B@Vector((x,.150,-.0085)); p1=M@Vector((x,ST[1]+.165,.002)); g.tube([p0,p1],.0032,'t_brass',10)
    out(g,'prop',Matrix.Identity(4))
    # tickets with toothed edges
    for i,(x,y,a) in enumerate(TK):
        g=Geo(); nt=15; q=[]; w2,h2=TW/2,TH; rr=TH/nt*.26
        for k in range(nt):
            c=(k+.5)*TH/nt; q.append((w2,k*TH/nt)); q+=[(w2-rr*math.sin(v),c-rr*math.cos(v)) for v in np.linspace(0,math.pi,7)]
        q.append((w2,TH)); L=q+[(-px,py) for px,py in q[::-1]]; n=len(L); uv=lambda p:(p[0]/TW+.5,p[1]/TH); T=.0005
        g.add([(px,py,T) for px,py in L],[tuple(range(n))],'tick%d'%i,[[uv(p) for p in L]]) if K.__setitem__('tick%d'%i,ticket_mat(i)) is None else 0
        g.add([(px,py,T) for px,py in L]+[(px,py,0) for px,py in L],[((j+1)%n,j,n+j,n+(j+1)%n) for j in range(n)],'porcelain'); o=g.done('ticket_%d'%i,0,uv=None) ; o.matrix_world=B@Matrix.Translation((x,y,.0006))@Matrix.Rotation(math.radians(a),4,'Z'); o.lightgroup='shop'; O.append(o)
    # cup, saucer, coffee
    Q=Matrix.Translation((-.195,.105,0))@Matrix.Rotation(math.radians(24),4,'Z'); g=Geo(); g.push(Q); g.lathe([(1e-5,.0030),(.030,.0030),(.034,.0042),(.052,.0075),(.066,.0135),(.0685,.0155),(.0690,.0165),(.0680,.0172),(.0655,.0165),(.050,.0100),(.036,.0072),(.030,.0068),(.0285,.0075),(1e-5,.0075)],'porcelain',96,cap=False)
    g.lathe([(.0165,.0076),(.0185,.0085),(.0190,.0115),(.0260,.0200),(.0325,.0340),(.0355,.0500),(.0365,.0600),(.0362,.0612),(.0350,.0612),(.0342,.0600),(.0330,.0500),(.0300,.0345),(.0235,.0215),(.015,.0170),(1e-5,.0165)],'porcelain',96,cap=False)
    q=[(.0150,.0215),(.0235,.0190),(.0315,.0172),(.0425,.0190),(.0520,.0268),(.0552,.0372),(.0510,.0462),(.0430,.0502),(.0345,.0502),(.0250,.0490)]; P=[]      # the handle: grows out of the wall below, comes back to it under the rim
    for i in range(1,len(q)-2):
        for t in (0,.2,.4,.6,.8): P.append(Vector((-sum(c*q[i-1+j][0] for j,c in enumerate((-.5*t+t*t-.5*t**3,1-2.5*t*t+1.5*t**3,.5*t+2*t*t-1.5*t**3,-.5*t*t+.5*t**3))),0,sum(c*q[i-1+j][1] for j,c in enumerate((-.5*t+t*t-.5*t**3,1-2.5*t*t+1.5*t**3,.5*t+2*t*t-1.5*t**3,-.5*t*t+.5*t**3))))))
    P.append(Vector((-q[-2][0],0,q[-2][1]))); g.tube(P,.0031,'porcelain',14); g.lathe([(.0366,.0588),(.0368,.0600),(.0363,.0613),(.0352,.0614)],'t_brass',96,cap=False)
    s=N('coffee'); p=s.n('TexCoord').outputs['Object']; n1=s.noise(70,5,.65,vec=p,dist=.8); s.bs(col=s.mix(s.maprange(n1,.40,.62,0,1),(.060,.020,.006),(.34,.165,.058)),rough=.12); K['coffee']=s.m; g.lathe([(1e-5,.0530),(.0332,.0530)],'coffee',64,cap=False); g.pop(); out(g,'cup')
    # a short candle on a brass dish
    Q=Matrix.Translation((-.345,.300,0)); g=Geo(); g.push(Q); g.lathe([(1e-5,.0030),(.030,.0030),(.040,.0050),(.0485,.0105),(.0500,.0110),(.0500,.0125),(.0480,.0125),(.0395,.0070),(.030,.0052),(1e-5,.0052)],'t_brass',72,cap=False)
    s=N('wax'); s.bs(col=(.96,.89,.80),rough=.42); s.b.inputs['Subsurface Weight'].default_value=.35; s.b.inputs['Subsurface Radius'].default_value=(.020,.015,.010); s.b.inputs['Subsurface Scale'].default_value=.5; K['wax']=s.m; g.lathe([(1e-5,.0050),(.0225,.0050),(.0232,.0080),(.0228,.0560),(.0236,.0600),(.0228,.0628),(.0205,.0618),(.0180,.0580),(.0110,.0562),(1e-5,.0560)],'wax',56,cap=False); g.lathe([(.0009,.0555),(.0008,.0665),(.0003,.0675)],'t_iron',8)
    K['flame']=kit.m_emit('flame',1,.47,.12,52); g.lathe([(1e-5,.0650),(.0030,.0680),(.0046,.0740),(.0043,.0800),(.0027,.0880),(.0011,.0950),(1e-5,.0990)],'flame',20,cap=False); g.pop(); out(g,'candle')
    l=bpy.data.lights.new('candle','POINT'); l.energy=3.25; l.color=(1,.52,.20); l.shadow_soft_size=.006; o=bpy.data.objects.new('candle',l); o.location=M@Vector((-.345,.300,.080)); o.lightgroup='shop'; bpy.context.scene.collection.objects.link(o); F.lights['shop'].append(('lamp',l,l.energy)) if F else 0
    # soft light from the bulbs under the awning
    l=bpy.data.lights.new('awn','AREA'); l.energy=6.0; l.color=(1,.68,.38); l.size=.45; o=bpy.data.objects.new('awn',l); o.location=M@Vector((-.55,-.75,1.05)); o.rotation_euler=(M@Vector((.08,.05,.05))-o.location).to_track_quat('-Z','Y').to_euler(); o.lightgroup='shop'; bpy.context.scene.collection.objects.link(o); F.lights['shop'].append(('lamp',l,l.energy)) if F else 0
    # a wide warm lamp above and behind the lens: it is what the foil and the brass look into
    l=bpy.data.lights.new('awn2','AREA'); l.energy=3.4; l.color=(1,.70,.40); l.size=1.5; o=bpy.data.objects.new('awn2',l); o.location=M@Vector((.12,-.72,1.32)); o.rotation_euler=(M@Vector((.12,.08,.08))-o.location).to_track_quat('-Z','Y').to_euler(); o.lightgroup='shop'; bpy.context.scene.collection.objects.link(o); F.lights['shop'].append(('lamp',l,l.energy)) if F else 0
    # rain on the marble, a few tokens that have found their way here
    bpy.context.view_layer.update(); top=[q for q in O if q.name.startswith('table_top')][0]; bd=dress.drops([top],1500,seed=5,r=(.0006,.0034),up=.2); bd.lightgroup='shop'; O.append(bd)
    import coins; coins.material(); tk=coins.token(); me=tk.data; bpy.data.objects.remove(tk); rnd=random.Random(3)
    for i,(x,y,z,rx,rz) in enumerate(((-.300,.020,.0034,0,.4),(-.262,.000,.0034,0,1.2),(-.284,.006,.0095,3,2.0),(.318,.120,.0034,0,.9),(.335,.190,.0034,0,2.2),(-.120,.235,.0034,0,3.0))):
        o=bpy.data.objects.new('tt%d'%i,me); bpy.context.scene.collection.objects.link(o); o.matrix_world=M@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(.447,4); o.lightgroup='shop'; O.append(o)
    c=bpy.data.objects.new('coin',me); bpy.context.scene.collection.objects.link(c); c.lightgroup='shop'; c.matrix_world=M@Matrix.Translation(COIN)@Matrix.Rotation(.35,4,'Z')@Matrix.Scale(.505,4); O.append(c); return dict(parts=O,coin=c)
def corners():
    """where the foil fields are in space: for the shader"""
    o=[]
    for (x,y,a) in TK:
        T=B@Matrix.Translation((x,y,.0011))@Matrix.Rotation(math.radians(a),4,'Z'); u=lambda px,py:tuple(T@Vector(((px/1500-.5)*TW,(1-py/1980)*TH,0))); o.append([u(110,250),u(1390,250),u(1390,1530),u(110,1530)])
    return o
