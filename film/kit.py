import math, os, numpy as np, bpy
from lib import *
RI,TR,SP=.42,.80,.52; BZ=.665+.165*math.sin(math.radians(80))+.004*math.cos(math.radians(80))
def build(s):
    rg=np.random.default_rng(5)
    # ---------------------------------------------------------------- materials
    def plastic(name,base,faded,rough=.4,grain=1,dirt=1.0,run=(95,95,2.6),pan=False):
        m=M(name); v=m.inst(); r1,r2,r3=m.sep(v); o=m.co(); n=m.nor(); nx,ny,nz=m.sep(n); ox,oy,oz=m.sep(o)
        sh=m.vadd(o,m.scl(v,(31,17,53)))
        big=m.noise(sh,4.5,4,.55); mid=m.noise(sh,21,5,.62); fine=m.noise(sh,210,3,.62)
        fade=m.math('ADD',m.mul(m.pw(r1,2.2),.55),m.mul(m.rng(big,.40,.74),.20),clamp=True)
        c=m.mix(fade,base,faded); c=m.mix(m.mul(r2,.22),c,tuple(x*.55 for x in base))
        # old rain: every drop has dried into a small ring of dust
        def drops(scale,off,th):
            x=m.n('TexVoronoi',{'Vector':m.vadd(sh,off),'Scale':scale,'Randomness':1}); d=x.outputs['Distance']; cr,cg,cb=m.sep(x.outputs['Color']); rad=m.rng(cr,0,1,.10,.33); ring=m.math('SUBTRACT',1,m.math('DIVIDE',m.math('ABSOLUTE',m.sub(d,rad)),.050),clamp=True)
            return m.mul(m.math('GREATER_THAN',cg,th),m.add(m.mul(ring,.80),m.mul(m.math('LESS_THAN',d,rad),m.mul(cb,.26))))
        up=m.rng(nz,-.35,.55,.18,1,True); dr=m.mul(m.math('MAXIMUM',drops(58,(0,0,0),.55),drops(104,(5,3,1),.66)),m.mul(up,m.rng(big,.34,.62,.25,1)))
        speck=m.mul(m.rng(fine,.56,.74),m.rng(mid,.38,.66,.10,1)); st=m.noise(m.scl(sh,run),1,4,.6); str_=m.mul(m.rng(st,.55,.76),m.rng(mid,.36,.64)); gr=0.
        if pan:
            # dirt stays along the inner edge of the recess, the rim is rubbed pale
            q=m.math('MAXIMUM',m.sub(m.math('ABSOLUTE',ox),.156),m.sub(m.math('ABSOLUTE',m.add(oy,.195)),.136)); gr=m.mul(m.rng(m.math('ABSOLUTE',m.add(q,.003)),.0,.0075,1,0,True),m.rng(m.noise(sh,15,5,.7),.47,.68)); e=m.math('MAXIMUM',m.sub(m.math('ABSOLUTE',ox),.218),m.sub(m.math('ABSOLUTE',m.add(oy,.195)),.2075)); c=m.mix(m.mul(m.rng(e,-.004,.006),m.rng(m.noise(sh,30,4,.7),.42,.66,0,.55)),c,tuple(x*1.25 for x in faded))
        dm=m.math('MULTIPLY',m.add(m.add(m.mul(dr,.55),m.mul(speck,.50)),m.add(m.mul(str_,.20),m.mul(gr,.34))),m.mul(dirt,m.rng(r3,0,1,.45,1.15)),clamp=True)
        c=m.mix(dm,c,(.29,.262,.225))
        # keys, zips and shoes: hairlines in every direction
        def hair(a,k,off): r=m.n('VectorRotate',{'Vector':m.vadd(sh,off),'Axis':(0,0,1) if pan else (0,1,0),'Angle':a}).outputs[0]; return m.rng(m.noise(m.scl(r,k),1,1,.4),.735,.765)
        hr=m.math('MAXIMUM',m.math('MAXIMUM',hair(.5,(760,9,760),(0,0,0)),hair(-.9,(820,7,820),(3,1,2))),hair(1.7,(700,11,700),(7,5,1))); hr=m.mul(hr,m.rng(m.noise(sh,11,3,.6),.44,.62)); c=m.mix(m.mul(hr,.42),c,(.24,.29,.38))
        ro=m.math('ADD',m.rng(m.add(m.mul(big,.6),m.mul(mid,.4)),.3,.7,rough-.12,rough+.10),m.add(m.mul(dm,.42),m.mul(hr,.16)),clamp=True)
        h=m.add(m.add(m.mul(m.noise(sh,900*grain,2,.5),.5),m.mul(m.noise(sh,34,3,.5),1.9)),m.mul(hr,-.8))
        m.pbr(Base_Color=c,Roughness=ro,Specular_IOR_Level=.5,Normal=m.bump(h,.00022,.9)); return m.m
    navy=plastic('navy',(.0075,.022,.083),(.050,.092,.205)); navyU=plastic('navyU',(.0085,.025,.092),(.055,.10,.215),.36,run=(95,2.6,95),pan=True)
    def vinyl():
        m=M('coral'); v=m.inst(); r1,r2,r3=m.sep(v); o=m.co(); sh=m.vadd(o,m.scl(v,(13,7,29))); big=m.noise(sh,6,5,.6)
        c=m.mix(m.mul(m.pw(r1,1.6),.6),(.80,.112,.062),(.86,.235,.155)); c=m.mix(m.rng(big,.45,.8,0,.35),c,(.50,.075,.045)); c=m.mix(m.rng(m.noise(m.scl(sh,(30,30,3)),1,5,.6),.55,.85,0,.22),c,(.34,.22,.17))
        vo=m.voro(sh,420,'SMOOTH_F1'); m.pbr(Base_Color=c,Roughness=m.rng(big,.3,.7,.40,.62),Specular_IOR_Level=.4,Normal=m.bump(m.add(vo,m.mul(m.noise(sh,40,3),1.2)),.0005,.7),Sheen_Weight=.05); return m.m
    coral=vinyl()
    def metal(name,base,rough,rust=0,bumpk=1):
        m=M(name); o=m.pos(); a=m.noise(o,7,6,.65); b=m.noise(o,46,4,.6); c=m.mix(m.rng(a,.35,.7),base,tuple(x*.6 for x in base)); 
        met=1.0
        if rust: k=m.rng(m.add(a,m.mul(b,.35)),.74,.92,0,1); c=m.mix(k,c,(.14,.048,.016)); met=m.sub(1,k)
        m.pbr(Base_Color=c,Metallic=met,Roughness=m.rng(m.add(m.mul(a,.5),m.mul(b,.5)),.3,.7,rough-.1,rough+.18),Normal=m.bump(m.noise(o,160,4,.6),.0003*bumpk,.6)); return m.m
    galv=metal('galv',(.46,.47,.47),.42,1); black=metal('black',(.03,.032,.036),.45,1)
    def concrete(name='concrete',tone=(.235,.215,.19),paint=None):
        m=M(name); p=m.pos(); x,y,z=m.sep(p); nx,ny,nz=m.sep(m.nor()); up=m.rng(nz,.5,.9)
        a=m.noise(p,.55,7,.62); b=m.noise(p,3.4,8,.68); f=m.noise(p,42,5,.7); g=m.noise(p,260,3,.6)
        c=m.mix(m.rng(a,.32,.7),tuple(t*.62 for t in tone),tuple(t*1.22 for t in tone)); c=m.mix(m.rng(b,.4,.72,0,.55),c,tuple(t*.48 for t in tone)); c=m.mix(m.rng(f,.42,.72,0,.35),c,tuple(t*1.5 for t in tone))
        # rain runs down the risers, dirt gathers in the inner corner of every step
        st=m.noise(m.com(m.mul(x,9),m.mul(y,.6),m.mul(z,.8)),1,6,.62); c=m.mix(m.mul(m.sub(1,up),m.rng(st,.46,.74,0,.7)),c,(.045,.042,.038))
        fy=m.math('FRACT',m.math('DIVIDE',y,TR)); cor=m.mul(up,m.rng(fy,.74,1.0,0,1,True)); c=m.mix(m.mul(cor,m.rng(b,.3,.6,.35,.8)),c,(.05,.045,.038))
        cr=m.rng(m.voro(m.vadd(p,m.scl(m.n('TexNoise',{'Vector':p,'Scale':1.7,'Detail':6}).outputs[1],(.55,.55,.55))),.42,'DISTANCE_TO_EDGE'),0,.006,1,0); c=m.mix(m.mul(cr,.7),c,(.03,.028,.025))
        e=m.edge(.012); c=m.mix(m.rng(m.mul(e,m.rng(b,.35,.65,.5,1.6)),.05,.35,0,.6),c,tuple(t*1.75 for t in tone))
        wet=m.mul(up,m.rng(m.noise(p,.8,5,.55),.60,.68)); c=m.mix(m.mul(wet,.62),c,(.02,.018,.016))
        if paint:
            k=m.mul(m.rng(m.add(b,m.mul(f,.5)),.86,.66,0,1),.95); c=m.mix(k,c,paint)
        h=m.add(m.add(m.mul(f,1.0),m.mul(g,.35)),m.mul(cr,-3)); ro=m.mixf(wet,m.rng(b,.3,.7,.72,.95),.07)
        m.pbr(Base_Color=c,Roughness=ro,Specular_IOR_Level=.4,Normal=m.bump(m.mixf(wet,h,0),.0022,.9,m.bevel(.012))); return m.m
    conc=concrete(); yel=concrete('yellow',paint=(.62,.36,.045))
    # ---------------------------------------------------------------- one seat
    def fb(x,y): return .024*(x/.2275)**2-.010*math.cos(math.pi*y/.40)
    back=shell('back',rrect(.455,.40,(.105,.05),20),fb,9,(.007,.020),.004,navy)
    def fpad(x,y):
        q=max(0,1-abs(x/.178)**5)*max(0,1-abs((y+.018)/.150)**5); return fb(x,y)+.004+.019*q**.6-.007*sum(math.exp(-((y+.018-k)/.0065)**2) for k in(-.05,.05))
    pad=shell('pad',rrect(.352,.296,.055,18)+np.array([0,-.018]),fpad,14,(.005,.012),.003,coral,back=False)
    badge=shell('badge',rrect(.058,.030,.0149,8)+np.array([0,.165]),lambda x,y:fb(x,y)+.0035,3,(.001,.003),.001,None,back=False)
    mb=M('badge'); oo=mb.co(); bx,by,bz=mb.sep(oo); wx=mb.sep(mb.pos())[0]; no=mb.math('FLOORED_MODULO',mb.math('FLOOR',mb.math('DIVIDE',mb.add(wx,41.45+SP/2),SP)),30); cu=mb.math('FLOORED_MODULO',no,6); cv_=mb.math('FLOOR',mb.math('DIVIDE',no,6)); lx=mb.math('ADD',mb.math('DIVIDE',bx,.058),.5); ly=mb.math('ADD',mb.math('DIVIDE',mb.sub(bz,BZ),.030),.5)
    im_=bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'num.png')); im_.colorspace_settings.name='Non-Color'; tx_=mb.n('TexImage',{'Vector':mb.com(mb.math('DIVIDE',mb.add(cu,lx),6),mb.math('DIVIDE',mb.add(mb.sub(4,cv_),ly),5),0)},image=im_,extension='CLIP'); dg=mb.sep(tx_.outputs[0])[0]; wn=mb.noise(oo,160,4,.65); dg=mb.mul(dg,mb.rng(wn,.36,.46,.35,1)); mb.pbr(Base_Color=mb.mix(mb.mul(dg,.94),mb.mix(mb.rng(wn,.45,.75,0,.5),(.60,.60,.56),(.36,.33,.28)),(.012,.018,.045)),Roughness=.38,Normal=mb.bump(mb.noise(oo,60,3,.5),.0004,.5)); badge.data.materials.append(mb.m)
    for q in (back,pad,badge): q.rotation_euler=(math.radians(80),0,0); q.location=(0,.065,.665)
    bpy.context.view_layer.update()
    arms=[box('arm',(.007,.115,.105),(sx*.242,.035,.445),.003,2,black) for sx in(-1,1)]+[box('foot',(.03,.07,.30),(sx*.242,.085,.30),.004,2,black) for sx in(-1,1)]+[box('br',(.05,.012,.16),(sx*.12,.100,.52),.003,2,black) for sx in(-1,1)]
    bolts=[]
    for sx in(-1,1):
        for zz in(.60,.735):
            bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.009,depth=.006,location=(sx*.198,.0445 if zz<.65 else .068,zz),rotation=(math.radians(80),0,0)); b=bpy.context.object; b.data.materials.append(galv); bolts.append(b)
    bpy.context.view_layer.update(); seat=join([back,pad,badge]+arms+bolts,'seat')
    def fp(x,y): return -.013*(1-(x/.22)**2)*(1-((y+.19)/.23)**2)-.034*max(0,(-y-.29)/.11)**2
    top=shell('ptop',rrect(.436,.415,(.05,.075),20)+np.array([0,-.195]),fp,9,(.008,.024),.004,navy,back=False)
    def fu(x,y):
        q=min(1,max(0,(.165-abs(x))/.018))*min(1,max(0,(.145-abs(y))/.018)); q=q*q*(3-2*q); g=min(1,max(0,(.030-abs(x))/.006))*min(1,max(0,(.105-abs(y))/.006)); return .004-.0085*q+.0045*g*g*(3-2*g)
    und=shell('pund',rrect(.436,.415,(.075,.05),20),fu,16,(.007,.018),.004,navyU,back=False); und.rotation_euler=(math.pi,0,0); und.location=(0,-.195,-.030)
    hg=[box('hg',(.02,.05,.03),(sx*.205,-.012,-.018),.004,2,black) for sx in(-1,1)]
    bpy.context.view_layer.update(); pan=join([top,und]+hg,'pan')

    return dict(navy=navy,navyU=navyU,coral=coral,galv=galv,black=black,conc=conc,yel=yel,seat=seat,pan=pan,concrete=concrete,metal=metal,plastic=plastic)
